"""Generate and verify the dePack x86 EXE on Windows with Python 3."""
import argparse
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import fixture_checks as checks
import win_gui as gui

VERSION = "0"  # No release number in the distribution.


def pack(tool, target):
    with checks.ISOLATED.running([tool], cwd=target.parent, startupinfo=gui.startup_info(),
                                 stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                 stderr=subprocess.DEVNULL) as process:
        def form():
            return next((h for h in gui.windows(process.pid) if gui.class_name(h) == "TForm1"
                         and gui.caption(h) == "dePACK"), None)

        window = gui.wait_for(process, form, "the dePACK form")
        # Pack is a windowless Delphi label. Use its client coordinates in Unit1.dfm.
        point = (77 << 16) | 50
        gui.u.PostMessageW(window, 0x201, 1, point)
        gui.u.PostMessageW(window, 0x202, 0, point)
        gui.choose_file(process, target)
        backup = target.with_suffix(".bak")
        gui.wait_for(process, lambda: backup.exists() and target.exists()
                     and not target.with_suffix(".out").exists(), "dePack replacing its input")


def verify(path):
    info = checks.PE.inspect_pe(path)
    checks.require(info["sections"][-1]["name"] == ".depack", "Missing dePack section")
    checks.require(not info["dynamic_base"] and info["nx_compatible"], "Unexpected PE flags")
    checks.verify(path, "x86", "exe")


def run(output):
    case = Path(VERSION) / "fixture-x86-exe" / "packed.exe"
    if output is None:
        verify(HERE / "packed-fixtures" / case)
        return
    source, _ = checks.reference("x86", "exe")
    with tempfile.TemporaryDirectory(prefix="depack-") as tmp:
        work = Path(tmp)
        tool = work / "depack.exe"
        shutil.copyfile(HERE / "tools" / VERSION / "bin" / tool.name, tool)
        data = bytearray(source.read_bytes())
        pe = struct.unpack_from("<I", data, 0x3C)[0]
        data[pe + 24 + 70] &= ~0x40  # dePack drops relocations and uses a fixed base.
        target = work / "fixture.exe"
        target.write_bytes(data)
        checks.verify(target, "x86", "exe")
        pack(tool, target)
        verify(target)
        checks.publish(target.read_bytes(), output / case)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path, help="write verified cases under this directory")
    mode.add_argument("--verify-only", action="store_true", help="check the retained cases")
    args = parser.parse_args()
    run(args.output)


if __name__ == "__main__":
    main()
