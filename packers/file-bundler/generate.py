"""Generate or verify Windows application packages with Python 3."""
import ctypes
import shutil
import subprocess
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

import win_gui as gui

VERSION = "1.0.3"
TOOL = HERE / "tools" / VERSION / "bin/FileBundler.exe"


def build_reporter(inputs, name):
    arch = "x86" if checks.PE.inspect_pe(inputs / name)["machine"] == "0x014c" else "amd64"
    vc, sdk, inc, platform = bundles.msvc(arch)
    includes = [vc / "include", inc / "um", inc / "shared", inc / "ucrt"]
    libs = [vc / "lib" / platform, sdk / "Lib" / inc.name / "um" / platform,
            sdk / "Lib" / inc.name / "ucrt" / platform]
    args = [vc / "bin/Hostx64" / platform / "cl.exe", "/nologo", "/W4", "/WX", "/O1",
            "/std:c11", "/MT", *["/I" + str(p) for p in includes]]
    if name == "host.exe":
        args.append("/DWITH_DLL")
    args.extend([HERE / "report.c", "/Fe:report.exe", "/link", *["/LIBPATH:" + str(p) for p in libs]])
    work = inputs.parent
    result = checks.run(args, work, max_processes=12, timeout=60)
    checks.require(result.returncode == 0, f"Could not compile the test host: {result}")
    shutil.copyfile(work / "report.exe", inputs / "report.exe")


def pack(inputs, name, output):
    build_reporter(inputs, name)
    work = inputs.parent
    exe = work / TOOL.name
    shutil.copyfile(TOOL, exe)  # Keep the builder's adjacent INI in the temporary directory.
    with checks.ISOLATED.running([str(exe)], cwd=work, startupinfo=gui.startup_info(),
                                 stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                 stderr=subprocess.DEVNULL) as proc:
        def builder():
            for hwnd in gui.windows(proc.pid):
                controls = gui.controls(hwnd)
                if (1015, "Button") in controls and gui.caption(hwnd) == "File Bundler":
                    return controls

        controls = gui.wait_for(proc, builder, "File Bundler")
        for field, value in [(1001, inputs), (1003, "report.exe"), (1005, work), (1007, output.stem)]:
            control = controls[field, "Edit"]
            text = ctypes.create_unicode_buffer(str(value))
            gui.message(control, 0x0C, 0, ctypes.addressof(text))
            checks.require(gui.caption(control) == text.value, f"Could not set field {field}")
        # Remove after exit, extract to a temporary directory, use Best compression.
        for field, wanted in [(1010, 0), (1011, 1), (1014, 1)]:
            button = controls[field, "Button"]
            if gui.message(button, 0xF0) != wanted:
                gui.u.PostMessageW(button, 0xF5, 0, 0)
                gui.wait_for(proc, lambda: gui.message(button, 0xF0) == wanted, f"option {field}")
        gui.u.PostMessageW(controls[1015, "Button"], 0xF5, 0, 0)
        gui.wait_for(proc, lambda: output.is_file() and output.read_bytes()[-20:-12] == b"BUNDLE01",
                     "completed bundle footer", timeout=30)


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, machine="0x8664", max_processes=3, report=True)
