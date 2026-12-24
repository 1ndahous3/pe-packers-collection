"""Build the CLR profiles with the .NET SDK, or check them on Windows with Python 3."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import struct
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
import isolated_process as jobs

FRAMEWORK = ("anycpu", "x86", "amd64")
MODERN = ("x86", "amd64", "arm64")
MACHINE = {"x86": 0x14c, "amd64": 0x8664, "arm64": 0xaa64}
CPU = {"anycpu": "AnyCPU", "x86": "x86", "amd64": "x64", "arm64": "arm64"}
MARKERS = json.loads((HERE / "markers.json").read_text("utf-8"))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def publish(src, dest):
    for path in sorted(src.rglob("*")):
        if path.is_file():
            target = dest / path.relative_to(src)
            require(not target.exists() or digest(target) == digest(path),
                    f"Refusing to overwrite {target}")
    for path in src.rglob("*"):
        if path.is_file():
            target = dest / path.relative_to(src)
            target.parent.mkdir(parents=True, exist_ok=True)
            if not target.exists():
                with target.open("xb") as f:
                    f.write(path.read_bytes())


def machine(path):
    data = path.read_bytes()
    pe = struct.unpack_from("<I", data, 60)[0]
    require(data[:2] == b"MZ" and data[pe:pe+4] == b"PE\0\0", f"Not a PE: {path}")
    return struct.unpack_from("<H", data, pe + 4)[0]


def markers(path, kind):
    data = path.read_bytes()
    return [k for k, v in MARKERS[kind].items() if bytes.fromhex(v) in data]


def reference(profile, arch, directory=HERE / "bin"):
    case = directory / profile / arch
    index = json.loads((directory / "manifest.json").read_text("utf-8"))
    files = index["files"][profile + "/" + arch]
    for name, checksum in files.items():
        p = case / name
        require(digest(p) == checksum, f"Hash mismatch: {p}")
    for name in ("app.exe", "basic.exe") if profile == "net40" else ("app.dll",):
        require(len(markers(case / name, "exe")) == 3, f"Missing markers: {case / name}")
    require(len(markers(case / "MarkerLib.dll", "lib")) == 3, f"Missing DLL markers: {case}")
    require(machine(case / "app.exe") == MACHINE.get(arch, MACHINE["x86"]), f"Wrong machine: {case}")
    return case


def verify(exe, arch, library=True):
    """Use a fresh one-process job for every invocation and verify both wait paths."""
    host = platform.machine().lower()
    require((host == "amd64" and arch in FRAMEWORK) or (host == arch == "arm64"),
            f"Use the matching Windows host for {arch} (current: {host})")
    dll = b"pe-fixture:clr-dll:ok\n"
    expected = (dll if library else b"") + b"pe-fixture:clr-exe:ok:" + (
        "x64" if arch == "anycpu" else CPU[arch]).encode() + b"\n"
    before = digest(exe)
    for arg in (["", "--wait", "--dll-wait"] if library else ["", "--wait"]):
        wanted = dll if arg == "--dll-wait" else expected
        with tempfile.TemporaryDirectory(prefix="clr-log-") as logdir:
            out, err = (Path(logdir) / name for name in ("out", "err"))

            def output():
                return out.read_bytes().replace(b"\r\n", b"\n")

            with out.open("wb") as stdout, err.open("wb") as stderr:
                cmd = [str(exe.resolve())] + ([arg] if arg else [])
                with jobs.running(cmd, cwd=exe.parent, stdin=subprocess.DEVNULL,
                                  stdout=stdout, stderr=stderr,
                                  creationflags=subprocess.CREATE_NO_WINDOW) as p:
                    if arg:
                        until = time.monotonic() + 20
                        while p.poll() is None and output() != wanted and time.monotonic() < until:
                            time.sleep(0.05)
                        require(output() == wanted, f"{arg} readiness failed: {output()!r}, exit={p.poll()}")
                        try:
                            p.wait(timeout=2.25)
                        except subprocess.TimeoutExpired:
                            pass
                        else:
                            raise ValueError(f"{arg} exited early: {p.returncode}")
                    else:
                        status = p.wait(timeout=30)
                        require(status == 0, f"{exe.name} exit {status:#x}: {err.read_bytes()[:400]!r}")
                    require(output() == wanted and not err.stat().st_size,
                            f"Unexpected {arg} output: {output()[:240]!r}, {err.read_bytes()[:240]!r}")
    require(digest(exe) == before, f"{exe} changed on disk")
    print(f"{arch}/{exe.name} PASS normal, wait" + (", dll-wait" if library else ""), flush=True)


def build_app(work, dest, profile, arch, library=True, extra=(), self_contained=False):
    project = work / "src"
    shutil.copytree(HERE / "src", project)
    args = ["dotnet", "publish", "Fixture.csproj", "-c", "Release", "-o", str(dest.resolve()),
            "-p:FixtureTarget=" + profile, "-p:WithLibrary=" + str(library).lower(),
            "--nologo", "--disable-build-servers", "-v:q"]
    if profile == "net40":
        args += ["-p:PlatformTarget=" + CPU[arch]]
    else:
        args += ["-r", "win-" + CPU[arch], "--self-contained", str(self_contained).lower()]
    subprocess.run([*args, *extra], cwd=project, check=True, timeout=360)


def build(directory):
    with tempfile.TemporaryDirectory(prefix="clr-build-") as tmp:
        base = Path(tmp)
        stage = base / "out"
        sdk = subprocess.check_output(["dotnet", "--version"], cwd=base, text=True).strip()
        index = {"sdk": sdk, "files": {}}
        for profile, arches in [("net40", FRAMEWORK), ("net10.0", MODERN)]:
            for arch in arches:
                name = profile + "/" + arch
                dest = stage / name
                print("Building", name, flush=True)
                build_app(base / name / "app", dest, profile, arch)
                if profile == "net40":
                    build_app(base / name / "basic", dest, profile, arch, library=False)
                index["files"][name] = {f.name: digest(f) for f in sorted(dest.iterdir())}
        (stage / "manifest.json").write_bytes((json.dumps(index, indent=2) + "\n").encode())
        for name in index["files"]:
            reference(*name.split("/"), stage)
        publish(stage, directory)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", action="store_true", help="Build all profiles, including cross targets")
    parser.add_argument("--bin", type=Path, default=HERE / "bin", help="Output or verification root")
    parser.add_argument("--arch", choices=(*FRAMEWORK, "arm64"))
    parser.add_argument("--profile", choices=("net40", "net10.0"))
    args = parser.parse_args()
    if args.build:
        require(not args.arch and not args.profile, "Build produces the complete matrix")
        build(args.bin)
        return
    checked = 0
    arm = platform.machine().lower() == "arm64"
    for profile, arches in [("net40", FRAMEWORK), ("net10.0", MODERN)]:
        for arch in arches:
            if args.profile and args.profile != profile:
                continue
            if (arch != args.arch if args.arch else (arch == "arm64") != arm):
                continue
            print("Checking", profile, arch, flush=True)
            case = reference(profile, arch, args.bin)
            with tempfile.TemporaryDirectory(prefix="clr-run-") as tmp:
                copy = Path(tmp) / "app"
                shutil.copytree(case, copy)
                verify(copy / "app.exe", arch)
                if profile == "net40":
                    verify(copy / "basic.exe", arch, library=False)
            checked += 1
    require(checked, "No matching CLR profile")


if __name__ == "__main__":
    main()
