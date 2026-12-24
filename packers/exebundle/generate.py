"""Generate or verify Windows application packages with Python 3."""
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "0.94"
TOOL = HERE / "tools" / VERSION / "bin" / "ExeBundle.exe"


def pack(inputs, name, output):
    command = [TOOL, "--exe", inputs / name, "--out", output, "--auto", "--extract", "temp"]
    result = checks.run(command, inputs.parent)
    checks.require(result.returncode == 0 and output.exists(), f"ExeBundle failed: {result}")
    # The bundle verifier checks the launcher and the recovered input separately.


if __name__ == "__main__":
    arches = checks.host_arches()
    bundles.main(HERE, VERSION, pack, arches=arches,
                 machine="0x8664" if arches == ("arm64",) else None)
