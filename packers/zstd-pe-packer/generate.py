"""Generate or check the amd64 ZSTD-PE-Packer fixture on Windows."""
import argparse
from pathlib import Path
import shutil
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import fixture_checks as checks


CASE = Path("1.0.2/fixture-amd64-exe/packed.exe")
TOOL = HERE / "tools/1.0.2/bin/zpp.exe"


def verify(path):
    path = path.resolve()
    _, ref = checks.reference("amd64", "exe")
    before = path.read_bytes()
    info = checks.PE.inspect_pe(path)
    for field in ("machine", "optional_header", "kind"):
        checks.require(info[field] == ref["pe"][field], f"Packed PE differs in {field}")
    # The stock EXE has no exports. The 1.0.2 launcher adds these three.
    expected = [{"name": name, "ordinal": i} for i, name in enumerate(("calloc", "free", "malloc"), 1)]
    checks.require(not ref["pe"]["exports"] and info["exports"] == expected, "Unexpected ZPP exports")
    checks.require(any(s["name"] == ".zpp" for s in info["sections"]), "Missing .zpp section")
    checks.normal(path, "amd64", "exe")
    checks.WAIT.check_fixture(path, "amd64", "exe")
    checks.require(path.read_bytes() == before, "Execution modified packed bytes")
    visible = [m["id"] for m in ref["secrets"] if bytes.fromhex(m["hex"]) in before]
    print(f"{path.name}: PASS normal, wait, exports, checksums; disk markers={visible}")


def generate(output):
    source, _ = checks.reference("amd64", "exe")
    with tempfile.TemporaryDirectory(prefix="zpp-") as directory:
        work = Path(directory)
        shutil.copyfile(source, work / "fixture.exe")
        packed = work / "packed.exe"
        result = checks.run([TOOL, "fixture.exe", "-o", packed.name], work)
        checks.require(result.returncode == 0 and packed.is_file(), f"zpp failed: {result}")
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
