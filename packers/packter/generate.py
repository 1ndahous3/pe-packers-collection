"""Generate or check the Packter samples on Windows."""
import argparse
from pathlib import Path
import shutil
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import fixture_checks as checks


VERSION = "1"
TOOL = HERE / "tools" / VERSION / "bin" / "Packter.exe"
CASES = [("amd64", "exe")]


def pack(fixture, packed):
    result = checks.run([TOOL, fixture.name, TOOL.with_name("stub.bin"), packed.name], fixture.parent)
    checks.require(result.returncode == 0 and packed.is_file(), f"Packter failed: {result}")


def verify(path, arch, kind):
    info = checks.PE.inspect_pe(path)
    names = {s["name"] for s in info["sections"]}
    checks.require({".pack", ".stub"} <= names, "Missing Packter sections")
    checks.verify(path, arch, kind)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path, help="directory for verified cases")
    mode.add_argument("--verify-only", action="store_true", help="check the retained files")
    args = parser.parse_args()
    for arch, kind in CASES:
        case = Path(VERSION) / f"fixture-{arch}-{kind}" / f"packed.{kind}"
        if args.verify_only:
            verify(HERE / "packed-fixtures" / case, arch, kind)
            continue
        source, _ = checks.reference(arch, kind)
        with tempfile.TemporaryDirectory(prefix=HERE.name + "-") as directory:
            work = Path(directory)
            fixture = work / f"fixture.{kind}"
            shutil.copyfile(source, fixture)
            packed = work / case.name
            pack(fixture, packed)
            verify(packed, arch, kind)
            checks.publish(packed.read_bytes(), args.output / case)


if __name__ == "__main__":
    main()
