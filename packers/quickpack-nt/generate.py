"""Generate or check the QuickPack NT 0.1 alpha x86 EXE on Windows with Python 3."""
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

VERSION = "0.1-alpha"
CASE = Path(VERSION) / "fixture-x86-exe" / "packed.exe"


def verify(path):
    sections = checks.PE.inspect_pe(path)["sections"]
    checks.require([s["name"] for s in sections] == [""], "Expected one unnamed section")
    checks.verify(path, "x86", "exe")


def generate(output):
    source, _ = checks.reference("x86", "exe")
    with tempfile.TemporaryDirectory(prefix="quickpack-") as tmp:
        work = Path(tmp)
        tool = work / "qpack.exe"
        shutil.copyfile(HERE / "tools" / VERSION / "bin" / tool.name, tool)
        target = work / "fixture.exe"
        shutil.copyfile(source, target)
        with checks.ISOLATED.running([tool], cwd=work, startupinfo=gui.startup_info(),
                                     stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                     stderr=subprocess.DEVNULL) as process:
            def find_controls():
                for window in gui.windows(process.pid):
                    items = gui.controls(window)
                    if (102, "Button") in items and (201, "Edit") in items:
                        return items

            items = gui.wait_for(process, find_controls, "QuickPack NT controls")
            gui.u.PostMessageW(items[101, "Button"], 0xF5, 0, 0)
            gui.choose_file(process, target)
            edit = items[201, "Edit"]
            gui.wait_for(process, lambda: gui.caption(edit) == str(target), "the selected fixture")
            gui.u.PostMessageW(items[102, "Button"], 0xF5, 0, 0)
            gui.wait_for(process, lambda: not gui.caption(edit), "QuickPack NT finishing")
        verify(target)
        checks.publish(target.read_bytes(), output / CASE)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path, help="write verified cases under this directory")
    mode.add_argument("--verify-only", action="store_true", help="check the retained cases")
    args = parser.parse_args()
    if args.verify_only:
        verify(HERE / "packed-fixtures" / CASE)
    else:
        generate(args.output)


if __name__ == "__main__":
    main()
