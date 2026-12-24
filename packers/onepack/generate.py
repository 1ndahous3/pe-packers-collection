"""Build or verify Onepack application bundles on Windows ARM64."""
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "0.1.0"
TOOL = HERE / "tools" / VERSION / "bin/onepack_bundler.exe"


def pack(inputs, name, output):
    result = checks.run([TOOL, "bin", "-a", "windows-arm64", "-i", inputs, "-e", name,
                         "-o", output], inputs.parent)
    checks.require(result.returncode == 0 and output.is_file(), f"Onepack failed: {result}")


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, arches=("arm64",))
