"""Generate or check the xsfx samples on Windows."""
import argparse
import lzma
from pathlib import Path
import shutil
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import fixture_checks as checks


VERSION = "0.2.0"
TOOL = HERE / "tools" / VERSION / "bin" / "xsfx-x86_64-pc-windows-msvc.exe"
CASES = [("amd64", "exe")]


def pack(fixture, packed):
    result = checks.run([TOOL, fixture.name, packed.name], fixture.parent)
    checks.require(result.returncode == 0 and packed.is_file(), f"xsfx failed: {result}")


def verify(path, arch, kind):
    info = checks.PE.inspect_pe(path)
    checks.require(any(s["name"] == "UPX0" for s in info["sections"]), "Missing UPX0 section")
    original, _ = checks.reference(arch, kind)
    data = path.read_bytes()
    checks.require(data.endswith(b"!AMZLXFS"), "Missing xsfx footer")
    size = int.from_bytes(data[-16:-8], "little")
    checks.require(0 < size < len(data) - 16, "Invalid XZ size")
    decoder = lzma.LZMADecompressor(format=lzma.FORMAT_XZ)
    payload = decoder.decompress(data[-16 - size:-16], max_length=original.stat().st_size + 1)
    checks.require(decoder.eof and not decoder.unused_data and payload == original.read_bytes(),
                   "Extracted EXE differs from the original")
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
