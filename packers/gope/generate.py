"""Generate or check the shared PE fixtures on Windows."""
import argparse
import os
import platform
import subprocess
import tempfile
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import fixture_checks as checks

import bundle_checks as bundles

VERSION = "1.0.0"
TOOL = HERE / "tools" / VERSION / "bin" / "gope.exe"


def verify(package, arch, original, ref):
    data = package.read_bytes()
    info = checks.PE.inspect_pe(package)
    checks.require(info["kind"] == "EXE" and info["machine"] == ref["pe"]["machine"],
                   "Unexpected launcher type")
    checks.require(data != original.read_bytes(), "Unchanged EXE")

    def inspect(work):
        recovered = list(work.rglob(".gope-exec-*.exe"))
        checks.require(len(recovered) == 1, f"Unexpected extracted files: {recovered}")
        checks.require(recovered[0].read_bytes() == original.read_bytes(), "Changed EXE")

    bundles.exercise(package, "", bundles.EXE)
    bundles.exercise(package, "--wait", bundles.EXE, inspect)
    visible = [m["id"] for m in ref["secrets"] if bytes.fromhex(m["hex"]) in data]
    print(f"{arch}: PASS normal, wait, recovery, checksums; disk markers={visible}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path)
    mode.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    arm = platform.machine().lower() == "arm64"
    targets = (("arm64", "arm64"),) if arm else (("x86", "386"), ("amd64", "amd64"))
    for arch, goarch in targets:
        checks.require_host(arch)
        original, ref = checks.reference(arch, "exe")
        case = Path(VERSION) / f"fixture-{arch}-exe" / "packed.exe"
        if args.verify_only:
            verify(HERE / "packed-fixtures" / case, arch, original, ref)
            continue
        with tempfile.TemporaryDirectory(prefix="gope-build-") as directory:
            output = Path(directory) / "packed.exe"
            subprocess.run([TOOL, "-i", original, "-o", output, "-s", "windows", "-a", goarch,
                            "-m", "zstd", "-l", "3"], cwd=directory, check=True, timeout=180,
                           env=dict(os.environ, GOMAXPROCS="4"), creationflags=subprocess.CREATE_NO_WINDOW)
            verify(output, arch, original, ref)
            checks.publish(output.read_bytes(), args.output / case)


if __name__ == "__main__":
    main()
