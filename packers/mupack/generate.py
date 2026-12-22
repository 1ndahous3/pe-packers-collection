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

VERSION = "0"
TOOL = HERE / "tools" / VERSION / "bin/mupack.exe"
CASES = [("x86", "exe"), ("x86", "dll")]


def pack(tool, fixture):
    startup = subprocess.STARTUPINFO()
    startup.dwFlags = subprocess.STARTF_USESHOWWINDOW
    startup.wShowWindow = 0
    result = checks.ISOLATED.run(
        [str(tool), fixture.name], cwd=fixture.parent, timeout=30,
        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
        startupinfo=startup, creationflags=subprocess.CREATE_NEW_CONSOLE)
    output = fixture.with_name(fixture.name + ".packed" + fixture.suffix)
    checks.require(result.returncode == 0 and output.is_file(), f"mupack failed: {result}")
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
                path = pack(TOOL, fixture)
            checks.require(path.read_bytes() != source.read_bytes(), "Unchanged fixture")
            checks.verify(path, arch, kind)
            if kind == "dll":
                checks.normal(path, arch, kind, entry="#3")
            if not args.verify_only:
                checks.publish(path.read_bytes(), args.output / case)


if __name__ == "__main__":
    main()
