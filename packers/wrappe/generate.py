"""Generate or verify Windows application packages with Python 3."""
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "1.0.7"
TOOL = HERE / "tools" / VERSION / "bin" / "wrappe.exe"


def pack(inputs, name, output):
    result = checks.run([TOOL, "--unpack-target", "temp", "--show-information", "none",
                         inputs, inputs / name, output], inputs.parent)
    checks.require(result.returncode == 0 and output.exists(), f"wrappe failed: {result}")


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, machine="0x8664")
