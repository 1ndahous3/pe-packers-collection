"""Generate or check the 2pack LZMA fixtures on Windows."""
import argparse
from pathlib import Path
import shutil
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import fixture_checks as checks


VERSION = "1.35.0"
TOOL = HERE / "tools" / VERSION / "bin/2pack.exe"
PROFILES = {"packed.exe": (), "no-bcj.exe": ("--no-bcj",)}


def verify(path, arch):
    source, _ = checks.reference(arch, "exe")
    checks.require(path.read_bytes() != source.read_bytes(), "Unchanged EXE")
    checks.verify(path, arch, "exe")


def generate(output, arch, name, flags):
    source, _ = checks.reference(arch, "exe")
    with tempfile.TemporaryDirectory(prefix="2pack-") as directory:
        work = Path(directory)
        shutil.copyfile(source, work / "fixture.exe")
        result = checks.run([TOOL, "fixture.exe", "-o", name, *flags], work)
        packed = work / name
        method = b"bcj=no" if flags else b"bcj=yes"
        log = result.stdout + result.stderr
        checks.require(result.returncode == 0 and packed.is_file() and method in log,
                       f"2pack failed: {result}")
        verify(packed, arch)
        checks.publish(packed.read_bytes(), output)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path, help="directory for verified cases")
    mode.add_argument("--verify-only", action="store_true", help="check the retained files")
    args = parser.parse_args()
    for arch in ("x86", "amd64"):
        for name, flags in PROFILES.items():
            case = Path(VERSION) / f"fixture-{arch}-exe" / name
            if args.verify_only:
                verify(HERE / "packed-fixtures" / case, arch)
            else:
                generate(args.output / case, arch, name, flags)


if __name__ == "__main__":
    main()
