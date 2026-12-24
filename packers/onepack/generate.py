"""Build or verify Onepack application bundles on Windows."""
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "0.1.0"
TOOLS = HERE / "tools" / VERSION / "bin"


def pack(inputs, name, output):
    arch = bundles.input_arch(inputs / name)
    suffix = "" if arch == "arm64" else "-" + arch
    tool = TOOLS / f"onepack_bundler{suffix}.exe"
    result = checks.run([tool, "bin", "-a", f"windows-{arch}", "-i", inputs, "-e", name,
                         "-o", output], inputs.parent)
    checks.require(result.returncode == 0 and output.is_file(), f"Onepack failed: {result}")


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, arches=checks.host_arches())
