"""Generate or check the x86 Uchiha EXE on Windows with Python 3."""
import argparse
from pathlib import Path
import shutil
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import fixture_checks as checks

CASE = Path("0/fixture-x86-exe/packed.exe")
BIN = HERE / "tools/0/bin"


def verify(path):
    info = checks.PE.inspect_pe(path)
    checks.require({s["name"] for s in info["sections"]} == {".Uchiha"},
                   "Unexpected packed section names")
    checks.verify(path, "x86", "exe")


def generate(output):
    source, _ = checks.reference("x86", "exe")
    with tempfile.TemporaryDirectory(prefix="uchiha-") as directory:
        work = Path(directory)
        for name in ("Uchiha_Packer.exe", "packer.dll", "aplib.dll"):
            shutil.copyfile(BIN / name, work / name)
        shutil.copyfile(source, work / "fixture.exe")
        packed = work / "packed.exe"
        result = checks.run([work / "Uchiha_Packer.exe", "fixture.exe", packed.name], work)
        checks.require(result.returncode == 0 and b"Packed Size" in result.stdout
                       and packed.is_file(), f"Uchiha failed: {result}")
        verify(packed)
        checks.publish(packed.read_bytes(), output / CASE)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path, help="directory for verified cases")
    mode.add_argument("--verify-only", action="store_true", help="check the retained files")
    args = parser.parse_args()
    if args.verify_only:
        verify(HERE / "packed-fixtures" / CASE)
    else:
        generate(args.output)


if __name__ == "__main__":
    main()
