"""Generate and check the PEEP amd64 EXE on Windows with Python 3."""
import argparse
from pathlib import Path
import shutil
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import fixture_checks as checks

VERSION = "0"
CASE = Path(VERSION) / "fixture-amd64-exe" / "packed.exe"
TOOL = HERE / "tools" / VERSION / "bin" / "Packer.exe"


def verify(path):
    info = checks.PE.inspect_pe(path)
    checks.require(info["sections"][-1]["name"] == ".packed", "Missing PEEP payload")
    checks.verify(path, "amd64", "exe")


def generate(output):
    with tempfile.TemporaryDirectory(prefix="peep-") as directory:
        work = Path(directory)
        for arch, kind in (("x86", "exe"), ("x86", "dll"), ("amd64", "dll"), ("amd64", "exe")):
            source, _ = checks.reference(arch, kind)
            target = work / f"{arch}-{kind}.{kind}"
            shutil.copyfile(source, target)
            packed = work / f"packed-{arch}-{kind}.{kind}"
            result = checks.run([TOOL, target, packed], work)
            if arch == "x86" or kind == "dll":
                reason = b"only AMD64 images" if arch == "x86" else b"only executable images"
                checks.require(result.returncode == 2 and reason in result.stderr and not packed.exists(),
                               f"Unexpected response for {target.name}: {result}")
                continue
            checks.require(result.returncode == 0 and packed.is_file(), f"PEEP failed: {result}")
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
