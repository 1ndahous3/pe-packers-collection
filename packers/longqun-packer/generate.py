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
TOOL = BIN / "Packer.exe"
CASES = [("x86", "exe")]


def pack(tool, fixture):
    output = fixture.with_name(fixture.stem + "_Pack.exe")

    def main_window():
        for window in gui.windows(proc.pid):
            items = gui.controls(window)
            if (1002, "Button") in items and (1001, "Edit") in items:
                return window, items

    def success_dialog():
        for window in gui.windows(proc.pid):
            if window == owner or gui.class_name(window) != "#32770":
                continue
            items = gui.controls(window)
            if gui.caption(window) != "Packer" or (2, "Button") not in items:
                continue
            text = [gui.caption(h) for (_, cls), h in items.items() if cls == "Static"]
            if "\u52a0\u58f3\u6210\u529f" in text:
                return items[2, "Button"]

    with checks.ISOLATED.running([tool], cwd=tool.parent, startupinfo=gui.startup_info(),
                                  stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                  stderr=subprocess.DEVNULL) as proc:
        owner, items = gui.wait_for(proc, main_window, "main dialog")
        gui.u.PostMessageW(items[1002, "Button"], 0xF5, 0, 0)
        gui.choose_file(proc, fixture)
        gui.wait_for(proc, lambda: gui.caption(items[1001, "Edit"]) == str(fixture), "selected input")
        gui.u.PostMessageW(items[1, "Button"], 0xF5, 0, 0)
        button = gui.wait_for(proc, success_dialog, "successful completion")
        gui.u.PostMessageW(button, 0xF5, 0, 0)
        gui.wait_for(proc, lambda: gui.u.IsWindowEnabled(owner), "main dialog returning")
        gui.u.PostMessageW(owner, 0x10, 0, 0)
        proc.wait(timeout=5)
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--output", type=Path)
    modes.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    for arch, kind in CASES:
        case = Path(VERSION) / f"fixture-{arch}-{kind}" / f"packed.{kind}"
        source, _ = checks.reference(arch, kind)
        with tempfile.TemporaryDirectory(prefix=HERE.name + "-") as folder:
            if args.verify_only:
                path = HERE / "packed-fixtures" / case
            else:
                fixture = Path(folder) / source.name
                shutil.copyfile(source, fixture)
                for name in ("Packer.exe", "Stub.dll"):
                    shutil.copyfile(BIN / name, Path(folder) / name)
                path = pack(Path(folder) / TOOL.name, fixture)
            checks.require(path.read_bytes() != source.read_bytes(), "Unchanged fixture")
            checks.verify(path, arch, kind)
            if not args.verify_only:
                checks.publish(path.read_bytes(), args.output / case)


if __name__ == "__main__":
    main()
