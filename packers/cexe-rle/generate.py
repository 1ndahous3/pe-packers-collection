"""Generate or check the x86 RLE-compressed CEXE fixture on Windows."""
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
TOOL = HERE / "tools/0/bin/cexe.exe"


def verify(path):
    info = checks.PE.inspect_pe(path)
    checks.require(any(s["name"] == ".cexe" for s in info["sections"]), "Missing .cexe section")
    checks.verify(path, "x86", "exe")


def generate(output):
    source, _ = checks.reference("x86", "exe")
    with tempfile.TemporaryDirectory(prefix="cexe-rle-") as directory:
        work = Path(directory)
        shutil.copyfile(source, work / "fixture.exe")
        packed = work / "packed.exe"
        result = checks.run([TOOL, "-f", "fixture.exe", "-o", packed.name], work)
        checks.require(result.returncode == 0 and packed.is_file(), f"CEXE failed: {result}")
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
