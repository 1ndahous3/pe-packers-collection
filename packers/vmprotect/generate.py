"""Evaluate the two shared native fixtures with the Windows VMProtect demo."""
import argparse
from pathlib import Path
import shutil
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import fixture_checks as checks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tool", type=Path, required=True, help="Path to VMProtect_Con.exe")
    parser.add_argument("--output", type=Path, help="Optional machine-local directory outside Git")
    args = parser.parse_args()
    checks.require_host("arm64")
    tool = args.tool.resolve(strict=True)
    if args.output:
        root = checks.ROOT.resolve()
        dest = args.output.resolve()
        checks.require(dest != root and root not in dest.parents, "Keep these demo cases outside Git")
    with tempfile.TemporaryDirectory(prefix="vmprotect-test-") as tmp:
        for kind in ("exe", "dll"):
            source, _ = checks.reference("arm64", kind)
            work = Path(tmp) / kind
            work.mkdir()
            shutil.copyfile(source, work / source.name)
            target = work / ("packed." + kind)
            result = checks.run([tool, source.name, target.name], work, timeout=180, max_processes=3)
            checks.require(result.returncode == 0 and target.is_file() and
                           b"Demo Version" in result.stdout and b"Packing..." in result.stdout,
                           f"Expected demo packing, got {result}")
            checks.verify(target, "arm64", kind)
            if args.output:
                checks.publish(target.read_bytes(), dest / f"fixture-arm64-{kind}" / target.name)


if __name__ == "__main__":
    main()
