"""Generate or verify Windows application packages with Python 3."""
from pathlib import Path
import platform
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "0.3.0"
ARM = platform.machine().lower() == "arm64"
TARGET = "windows-arm64" if ARM else "windows-x64"
TOOL = HERE / "tools" / VERSION / "bin" / f"{TARGET}.warp-packer.exe"


def pack(inputs, name, output):
    result = checks.run([TOOL, "--arch", TARGET, "--input_dir", inputs,
                         "--exec", name, "--output", output], inputs.parent)
    checks.require(result.returncode == 0 and output.exists(), f"Warp failed: {result}")


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, arches=("arm64",) if ARM else ("x86", "amd64"),
                 machine="0xaa64" if ARM else "0x8664")
