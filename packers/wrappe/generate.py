"""Generate or verify Windows application packages with Python 3."""
from functools import partial
from pathlib import Path
import platform
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSIONS = ("1.0.0", "1.0.7")


def pack(tool, inputs, name, output):
    result = checks.run([tool, "--unpack-target", "temp", "--show-information", "none",
                         inputs, inputs / name, output], inputs.parent)
    checks.require(result.returncode == 0 and output.exists(), f"wrappe failed: {result}")


if __name__ == "__main__":
    arm = platform.machine().lower() == "arm64"
    for version in (("1.0.7",) if arm else VERSIONS):
        print(f"{HERE.name} {version}", flush=True)
        bindir = HERE / "tools" / version / "bin"
        tool = bindir / ("wrappe-arm64.exe" if arm else "wrappe.exe")
        bundles.main(HERE, version, partial(pack, tool),
                     arches=("arm64",) if arm else ("x86", "amd64"),
                     machine="0xaa64" if arm else "0x8664")
