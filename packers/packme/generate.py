"""Generate or check the shared PE fixtures on Windows."""
import argparse
import shutil
import tempfile
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import fixture_checks as checks

TOOLS = {
    "0.1.0": "packme-windows-x64.exe",
    "1.0.0": "packer.exe",
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path)
    mode.add_argument("--verify-only", action="store_true")
    parser.add_argument("--version", choices=TOOLS)
    args = parser.parse_args()
    source, _ = checks.reference("amd64", "exe")
    for version in [args.version] if args.version else TOOLS:
        case = Path(version) / "fixture-amd64-exe" / "packed.exe"
        print(f"Packme {version}", flush=True)
        if args.verify_only:
            checks.verify(HERE / "packed-fixtures" / case, "amd64", "exe")
            continue
        with tempfile.TemporaryDirectory(prefix="packme-") as directory:
            work = Path(directory)
            tool = HERE / "tools" / version / "bin" / TOOLS[version]
            shutil.copyfile(source, work / source.name)
            result = checks.run([tool, "-i", source.name], work)
            checks.require(result.returncode == 0, f"Packme failed: {result}")
            output = work / "packed.exe"
            checks.verify(output, "amd64", "exe")
            checks.publish(output.read_bytes(), args.output / case)


if __name__ == "__main__":
    main()
