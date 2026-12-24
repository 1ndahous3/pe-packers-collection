"""Build and check native application bundles on Windows. Python standard library only.

Generators supply a pack function taking (input_dir, exe_name, output_file).
Only packages made from this collection's own EXE/DLL inputs are supported.
Verification uses fresh directories and a bounded Windows job for each launch.
"""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import time

import fixture_checks as checks

EXE = b"pe-fixture:basic-exe:ok\n"
DLL = b"pe-fixture:basic-dll:ok\n"


def host_bin(platform):
    return "bin/Hostarm64" if platform == "arm64" else "bin/Hostx64"


def input_arch(path):
    machine = checks.PE.inspect_pe(path)["machine"]
    return {"0x014c": "x86", "0x8664": "amd64", "0xaa64": "arm64"}[machine]


def msvc(arch):
    """Locate the native compiler and matching Windows SDK for the test hosts."""
    import winreg
    vswhere = Path(os.environ["ProgramFiles(x86)"]) / "Microsoft Visual Studio/Installer/vswhere.exe"
    locations = subprocess.check_output(
        [vswhere, "-all", "-prerelease", "-products", "*", "-property", "installationPath", "-utf8"]
    ).decode("utf-8-sig").splitlines()
    checks.require_host(arch)
    platform = {"amd64": "x64", "x86": "x86", "arm64": "arm64"}[arch]
    with winreg.OpenKey(winreg.HKEY_LOCAL_MACHINE, r"SOFTWARE\Microsoft\Windows Kits\Installed Roots") as key:
        sdk = Path(winreg.QueryValueEx(key, "KitsRoot10")[0])
    def latest(paths):
        return max(paths, key=lambda p: tuple(int(n) for n in p.name.split(".")))
    vc = latest(p for base in locations for p in (Path(base) / "VC/Tools/MSVC").glob("*")
                if (p / host_bin(platform) / platform / "cl.exe").is_file())
    inc = latest(p for p in (sdk / "Include").glob("10.*")
                 if (p / "um/windows.h").is_file() and (sdk / "Lib" / p.name / "um" / platform / "kernel32.lib").is_file())
    return vc, sdk, inc, platform


def build_host(arch, work):
    """Compile the shared LoadLibrary control with MSVC, without changing the baseline."""
    vc, sdk, inc, platform = msvc(arch)
    src = checks.ROOT / "fixtures/src"
    host = checks.ROOT / "packers/pebundle/bundle/dynamic.c"
    entry = "BundleEntry@0" if arch == "x86" else "BundleEntry"
    includes = [vc / "include", inc / "um", inc / "shared", inc / "ucrt"]
    command = [vc / host_bin(platform) / platform / "cl.exe", "/nologo", "/std:c11", "/W4", "/WX",
               "/utf-8", "/Od", "/Ob0", "/DNDEBUG", "/GS-", "/Zl", "/Oi-",
               *["/I" + str(p) for p in includes], host, src / "basic_exe.c", src / "secrets.c",
               "/Fe:host.exe", "/link", "/NODEFAULTLIB", "/INCREMENTAL:NO", "/DYNAMICBASE",
               "/NXCOMPAT", "/FIXED:NO", "/MANIFEST:NO", "/OPT:NOREF", "/OPT:NOICF",
               "/MERGE:.markx=.text", "/IGNORE:4254", "/ENTRY:" + entry, "/SUBSYSTEM:CONSOLE",
               sdk / "Lib" / inc.name / "um" / platform / "kernel32.lib"]
    result = checks.run(command, work, timeout=60, max_processes=12)
    checks.require(result.returncode == 0, (result.stdout + result.stderr).decode(errors="replace"))
    exe = work / "host.exe"
    missing = checks.run([exe], work)
    checks.require(missing.returncode == 10 and not missing.stdout, "Missing DLL control failed")
    return exe


def build_reporter(inputs, name):
    arch = input_arch(inputs / name)
    vc, sdk, inc, platform = msvc(arch)
    includes = [vc / "include", inc / "um", inc / "shared", inc / "ucrt"]
    libs = [vc / "lib" / platform, sdk / "Lib" / inc.name / "um" / platform,
            sdk / "Lib" / inc.name / "ucrt" / platform]
    args = [vc / host_bin(platform) / platform / "cl.exe", "/nologo", "/W4", "/WX", "/O1",
            "/std:c11", "/MT", *["/I" + str(p) for p in includes]]
    if name == "host.exe":
        args.append("/DWITH_DLL")
    args.extend([Path(__file__).with_name("bundle_report.c"), "/Fe:report.exe", "/link", *["/LIBPATH:" + str(p) for p in libs]])
    work = inputs.parent
    result = checks.run(args, work, max_processes=12, timeout=60)
    checks.require(result.returncode == 0, f"Could not compile the test host: {result}")
    shutil.copyfile(work / "report.exe", inputs / "report.exe")


def environment(work):
    """Keep extraction and caches away from the user's existing application data."""
    local = work / "AppData/Local"
    roaming = work / "AppData/Roaming"
    for folder in (local, roaming):
        folder.mkdir(parents=True, exist_ok=True)
    return dict(os.environ, USERPROFILE=str(work), APPDATA=str(roaming), LOCALAPPDATA=str(local),
                TEMP=str(work), TMP=str(work))


def reporter_active(path):
    """The reporter holds its output open for writing while waiting for the fixture."""
    import ctypes
    from ctypes import wintypes
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    open_file = kernel.CreateFileW
    open_file.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, ctypes.c_void_p,
                          wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
    open_file.restype = wintypes.HANDLE
    # Request a read handle that cannot coexist with an active writer.
    handle = open_file(str(path), 0x80000000, 1, None, 3, 0, None)
    if handle == wintypes.HANDLE(-1).value:
        if ctypes.get_last_error() == 32:  # ERROR_SHARING_VIOLATION
            return True
        raise ctypes.WinError(ctypes.get_last_error())
    kernel.CloseHandle(wintypes.HANDLE(handle))
    return False


def report_window(work):
    """Match the random extraction directory even while Terminal initializes UI Automation."""
    import ctypes
    from ctypes import wintypes
    import win_gui

    result = []
    get_title = win_gui.u.GetWindowTextW
    get_title.argtypes = [wintypes.HWND, wintypes.LPWSTR, ctypes.c_int]
    get_title.restype = ctypes.c_int

    @win_gui.CB
    def visit(hwnd, _):
        if win_gui.class_name(hwnd) == "CASCADIA_HOSTING_WINDOW_CLASS":
            title = ctypes.create_unicode_buffer(1024)
            get_title(hwnd, title, len(title))
            path = Path(title.value)
            if path.parent.parent == work and path.name.lower() in ("report.exe", "run.exe"):
                result.append(hwnd)
        return True

    win_gui.u.EnumWindows(visit, 0)
    return result[0] if len(result) == 1 else None


def check_report_window(work):
    """Allow a cold Terminal startup and confirm window removal independently."""
    import win_gui

    shell = Path(os.environ["SystemRoot"]) / "System32/WindowsPowerShell/v1.0/powershell.exe"
    script = Path(__file__).with_name("check_report_window.ps1")
    deadline = time.monotonic() + 2
    hwnd = report_window(work)
    while not hwnd and time.monotonic() < deadline:
        time.sleep(0.1)
        hwnd = report_window(work)
    if not hwnd:
        return
    try:
        for _ in range(3):
            command = [shell, "-NoProfile", "-NonInteractive", "-File", script,
                       "-Work", work, "-WindowHandle", str(hwnd)]
            result = subprocess.run(command, stdout=subprocess.PIPE, stdin=subprocess.DEVNULL,
                                    creationflags=subprocess.CREATE_NO_WINDOW, check=True, timeout=8)
            time.sleep(0.25)
            if not win_gui.u.IsWindow(hwnd):
                if result.stdout.strip() == b"dismissed":
                    print(f"Closed Windows Terminal error 0x800700E8 after reporter exit ({work})", flush=True)
                return
            if report_window(work) != hwnd:
                break
        print(f"Warning: reporter window still open for {work}", flush=True)
    except (OSError, subprocess.SubprocessError) as error:
        print(f"Warning: could not check the reporter window: {error}", flush=True)


def exercise(package, argument, expected, inspect=None, max_processes=2, on_start=None, report=False,
             launcher_args=(), detached=False, argument_prefix="", expected_stderr=b"",
             wait_args=()):
    with tempfile.TemporaryDirectory(prefix="bundle-run-") as directory:
        work = Path(directory)
        app = work / "package.exe"
        shutil.copyfile(package, app)
        options = dict(cwd=work, env=environment(work), max_processes=max_processes,
                       stdin=subprocess.DEVNULL)
        command = [str(app), *launcher_args]
        if argument:
            command.extend([*wait_args, argument_prefix + argument])
        stdout, stderr = work / "out.txt", work / "err.txt"
        capture = stdout
        if report:
            # A GUI launcher may discard its child's output and exit status.
            capture = work / "fixture.log"
            options["env"]["PE_FIXTURE_CAPTURE"] = str(capture)
            if not argument:
                expected += b"exit=0\n"

        reported = False

        def read_output():
            return capture.read_bytes().replace(b"\r\n", b"\n") if capture.exists() else b""

        try:
            with stdout.open("wb") as out, stderr.open("wb") as err:
                with checks.ISOLATED.running(command, stdout=out, stderr=err, **options) as proc:
                    if on_start:
                        on_start(proc)
                    if detached:
                        checks.require(report, "Detached packages require an exit report")
                        checks.require(proc.wait(timeout=15) == 0, "Failed to start the application")
                        deadline = time.monotonic() + 15
                        while time.monotonic() < deadline and read_output() != expected:
                            time.sleep(0.05)
                    if not argument:
                        status = proc.wait(timeout=25)
                        output = read_output()
                        checks.require(status == 0 and stderr.read_bytes() == expected_stderr and output == expected,
                                       f"Normal run failed: {status}, {output!r}, {stderr.read_bytes()!r}")
                        reported = report
                        return
                    deadline = time.monotonic() + 20
                    while proc.poll() is None and time.monotonic() < deadline:
                        if read_output() == expected:
                            break
                        time.sleep(0.05)
                    checks.require(read_output() == expected,
                                   f"Missing readiness for {argument}: {read_output()!r}")
                    if detached:
                        checks.require(reporter_active(capture), "Test process already exited")
                        time.sleep(2.25)
                        checks.require(reporter_active(capture), "Test process exited during wait")
                    else:
                        try:
                            proc.wait(timeout=2.25)
                        except subprocess.TimeoutExpired:
                            pass
                        else:
                            raise ValueError(f"{argument} exited early: {proc.returncode}")
                    checks.require(stderr.read_bytes() == expected_stderr and
                                   read_output() == expected,
                                   f"Unexpected output for {argument}")
                    if inspect:
                        inspect(work)
        finally:
            # Windows can hold the launcher's image after job termination.
            # Retry removal of this private copy only, never the application run.
            deadline = time.monotonic() + 10
            time.sleep(0.35)
            while app.exists():
                try:
                    app.unlink()
                    break
                except PermissionError:
                    if time.monotonic() >= deadline:
                        raise
                    time.sleep(0.25)
            if reported:
                check_report_window(work)


def verify(package, arch, bundle, original=None, machine=None, max_processes=2,
           extracts=True, extracted_name=None, **launch_options):
    source, ref = checks.reference(arch, "exe")
    dll, _ = checks.reference(arch, "dll")
    data = package.read_bytes()
    info = checks.PE.inspect_pe(package)
    checks.require_packed(data, source)
    checks.require(info["kind"] == "EXE", "Expected an EXE wrapper")
    expected_machine = machine or ref["pe"]["machine"]
    checks.require(info["machine"] == expected_machine, "Unexpected wrapper machine")
    def inspect(work):
        files = [p for p in work.rglob("*") if p.is_file()]
        if not extracts:
            names = {"host.exe", "basic.exe", "basic.dll"}
            checks.require(not any(p.name.lower() in names for p in files), "Unexpected extracted input")
            return

        def recovered(name):
            matches = [p for p in files if p.name.lower() == name]
            checks.require(len(matches) == 1, f"Expected one extracted {name}, found {matches}")
            return matches[0]
        if bundle:
            checks.require(recovered("basic.dll").read_bytes() == dll.read_bytes(), "Extracted DLL changed")
            host = recovered(extracted_name or "host.exe")
            checks.require(checks.PE.inspect_pe(host)["machine"] == ref["pe"]["machine"],
                           "Wrong dependency host architecture")
            if original is not None:
                checks.require(host.read_bytes() == original.read_bytes(), "Extracted host changed")
        else:
            checks.require(recovered(extracted_name or "basic.exe").read_bytes() == source.read_bytes(), "Extracted EXE changed")
    expected = DLL + EXE if bundle else EXE
    exercise(package, "", expected, max_processes=max_processes, **launch_options)
    exercise(package, "--wait", expected, inspect, max_processes, **launch_options)
    if bundle:
        exercise(package, "--dll-wait", DLL, inspect, max_processes, **launch_options)
    visible = [m["id"] for m in ref["secrets"] if bytes.fromhex(m["hex"]) in data]
    detail = "recovery" if extracts else "no input files on disk"
    print(f"{arch}/{package.name}: PASS normal, wait, {detail}, checksums; disk markers={visible}", flush=True)


def main(here, version, pack, machine=None, max_processes=2, arches=None,
         file_prefix="", **launch_options):
    parser = argparse.ArgumentParser(description="Build or verify native Windows application bundles")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path, help="directory for verified packages")
    mode.add_argument("--verify-only", action="store_true", help="test the retained packages in fresh profiles")
    args = parser.parse_args()
    if arches is None:
        arches = checks.host_arches()
    for arch in arches:
        checks.require_host(arch)
        for bundle in (False, True):
            name = file_prefix + ("bundle.exe" if bundle else "packed.exe")
            case = Path(version) / f"fixture-{arch}-exe" / name
            if args.verify_only:
                verify(here / "packed-fixtures" / case, arch, bundle, None, machine, max_processes, **launch_options)
                continue
            with tempfile.TemporaryDirectory(prefix="bundle-build-") as directory:
                work = Path(directory)
                inputs = work / "input"
                inputs.mkdir()
                source, _ = checks.reference(arch, "exe")
                if bundle:
                    source = build_host(arch, work)
                    shutil.copyfile(checks.reference(arch, "dll")[0], inputs / "basic.dll")
                shutil.copyfile(source, inputs / source.name)
                if bundle:
                    control = checks.run([inputs / source.name], inputs)
                    checks.require(control.returncode == 0 and control.stdout.replace(b"\r\n", b"\n") == DLL + EXE
                                   and not control.stderr, f"Dependency control failed: {control}")
                package = work / name
                pack(inputs, source.name, package)
                verify(package, arch, bundle, source, machine, max_processes, **launch_options)
                checks.publish(package.read_bytes(), args.output / case)
