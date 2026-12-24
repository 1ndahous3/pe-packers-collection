"""Generate or check the shared PE fixtures on Windows."""
import argparse
import platform
import tempfile
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "0.4.0"
BIN = HERE / "tools" / VERSION / "bin"


def verify(package, arch, original, ref):
    data = package.read_bytes()
    info = checks.PE.inspect_pe(package)
    machine = "0xaa64" if arch == "arm64" else "0x8664"
    checks.require(info["kind"] == "EXE" and info["machine"] == machine,
                   "Unexpected launcher type")
    checks.require_packed(data, original)

    def inspect(work):
        recovered = list(work.rglob("upxz-*.exe"))
        checks.require(len(recovered) == 1, f"Unexpected extracted files: {recovered}")
        checks.require(recovered[0].read_bytes() == original.read_bytes(), "Changed EXE")

    bundles.exercise(package, "", bundles.EXE)
    bundles.exercise(package, "--wait", bundles.EXE, inspect)
    visible = [m["id"] for m in ref["secrets"] if bytes.fromhex(m["hex"]) in data]
    print(f"{arch}/{package.name}: PASS normal, wait, recovery, checksums; disk markers={visible}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path)
    mode.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    arm = platform.machine().lower() == "arm64"
    tool = BIN / ("upxz-arm64.exe" if arm else "upxz.exe")
    for arch in (("arm64",) if arm else ("x86", "amd64")):
        checks.require_host(arch)
        original, ref = checks.reference(arch, "exe")
        for codec, flags in (("zstd", []), ("gzip", ["--gz"])):
            case = Path(VERSION) / f"fixture-{arch}-exe" / f"{codec}.exe"
            if args.verify_only:
                verify(HERE / "packed-fixtures" / case, arch, original, ref)
                continue
            with tempfile.TemporaryDirectory(prefix="upxz-build-") as directory:
                output = Path(directory) / case.name
                result = checks.run([tool, "-c", *flags, original, "-o", output], directory, timeout=30)
                checks.require(result.returncode == 0 and output.is_file(), f"upxz failed: {result}")
                verify(output, arch, original, ref)
                checks.publish(output.read_bytes(), args.output / case)


if __name__ == "__main__":
    main()
