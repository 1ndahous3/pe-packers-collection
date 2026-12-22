"""Generate or verify Windows application packages with Python 3."""
from functools import partial
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSIONS = ("1.0.0", "1.0.7")


def pack(bindir, inputs, name, output):
    result = checks.run([bindir / "wrappe.exe", "--unpack-target", "temp", "--show-information", "none",
                         inputs, inputs / name, output], inputs.parent)
    checks.require(result.returncode == 0 and output.exists(), f"wrappe failed: {result}")


if __name__ == "__main__":
    for version in VERSIONS:
        print(f"{HERE.name} {version}", flush=True)
        bindir = HERE / "tools" / version / "bin"
        bundles.main(HERE, version, partial(pack, bindir),
                     machine="0x8664")
