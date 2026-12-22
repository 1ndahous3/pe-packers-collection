"""Generate or check the shared PE fixtures on Windows."""
import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import fixture_checks as checks

import win_gui as gui

VERSION = "0"
BIN = HERE / "tools" / VERSION / "bin"


def pack(tool, fixture):
    output = fixture.with_name(fixture.name + ".packed.exe")

    def main_window():
        for window in gui.windows(proc.pid):
            items = gui.controls(window)
            if (1004, "Button") in items and (1001, "Button") in items:
                return window, items

    with checks.ISOLATED.running([tool], cwd=tool.parent, startupinfo=gui.startup_info(),
                                  stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                  stderr=subprocess.DEVNULL) as proc:
        window, items = gui.wait_for(proc, main_window, "main dialog")
        gui.u.PostMessageW(items[1004, "Button"], 0xF5, 0, 0)
        gui.choose_file(proc, fixture)
        gui.wait_for(proc, lambda: gui.caption(items[1000, "Edit"]) == str(fixture), "selected input")
        gui.u.PostMessageW(items[1001, "Button"], 0xF5, 0, 0)
        gui.wait_for(proc, lambda: output.is_file() and output.stat().st_size, "packed file")
        gui.message(window, 0)
        gui.u.PostMessageW(window, 0x10, 0, 0)
        proc.wait(timeout=5)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path)
    mode.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    case = Path(VERSION) / "fixture-x86-exe/packed.exe"
    source, _ = checks.reference("x86", "exe")
    with tempfile.TemporaryDirectory(prefix="viennadd-") as directory:
        work = Path(directory)
        if args.verify_only:
            path = HERE / "packed-fixtures" / case
        else:
            for name in ("UIEXE.exe", "stub.dll"):
                shutil.copyfile(BIN / name, work / name)
            fixture = work / "basic.exe"
            shutil.copyfile(source, fixture)
            path = pack(work / "UIEXE.exe", fixture)
        checks.require(path.read_bytes() != source.read_bytes(), "Input was not packed")
        info = checks.PE.inspect_pe(path)
        checks.require(any(s["name"] == ".stub" for s in info["sections"]), "Missing .stub")
        checks.verify(path, "x86", "exe")
        if not args.verify_only:
            checks.publish(path.read_bytes(), args.output / case)


if __name__ == "__main__":
    main()
