"""Generate or check both SimplePack 1.3 methods on Windows with Python 3."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import fixture_checks as checks
import win_gui as gui

VERSION = "1.3"
CASE = Path(VERSION) / "fixture-x86-exe"
CASES = {"m1.exe": 401, "m2.exe": 402}


def verify(path, name):
    sections = checks.PE.inspect_pe(path)["sections"]
    names = [section["name"] for section in sections]
    if name == "m1.exe":
        checks.require(names[-1:] == [".spack"], "Missing Method 1 loader")
    else:
        checks.require(names == [""], "Expected one unnamed Method 2 section")
    checks.verify(path, "x86", "exe")


def pack(tool, target, method):
    with checks.ISOLATED.running([tool], cwd=target.parent, startupinfo=gui.startup_info(),
                                 stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                 stderr=subprocess.DEVNULL) as process:
        def find_controls():
            for window in gui.windows(process.pid):
                items = gui.controls(window)
                if (method, "Button") in items and (201, "Edit") in items:
                    return items

        items = gui.wait_for(process, find_controls, "SimplePack controls")
        gui.message(items[method, "Button"], 0xF5)
        checks.require(gui.message(items[method, "Button"], 0xF0) == 1, "Method selection failed")
        gui.u.PostMessageW(items[101, "Button"], 0xF5, 0, 0)
        gui.choose_file(process, target)
        edit = items[201, "Edit"]
        gui.wait_for(process, lambda: gui.caption(edit) == str(target), "the selected fixture")
        gui.u.PostMessageW(items[102, "Button"], 0xF5, 0, 0)
        gui.wait_for(process, lambda: not gui.caption(edit), "SimplePack finishing")


def generate(output):
    source, _ = checks.reference("x86", "exe")
    for name, method in CASES.items():
        with tempfile.TemporaryDirectory(prefix="simplepack-") as tmp:
            work = Path(tmp)
            tool = work / "spack.exe"
            shutil.copyfile(HERE / "tools" / VERSION / "bin" / tool.name, tool)
            target = work / "fixture.exe"
            shutil.copyfile(source, target)
            pack(tool, target, method)
            verify(target, name)
            checks.publish(target.read_bytes(), output / CASE / name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path, help="write verified cases under this directory")
    mode.add_argument("--verify-only", action="store_true", help="check the retained cases")
    args = parser.parse_args()
    if args.verify_only:
        for name in CASES:
            verify(HERE / "packed-fixtures" / CASE / name, name)
    else:
        generate(args.output)


if __name__ == "__main__":
    main()
