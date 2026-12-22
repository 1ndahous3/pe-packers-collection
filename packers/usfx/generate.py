"""Generate or verify the shared Windows application bundles with Python 3."""
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "2.0.0-wait"
BIN = HERE / "tools" / VERSION / "bin"


def pack(inputs, name, output):
    bundles.build_reporter(inputs, name)
    arch = "x86" if checks.PE.inspect_pe(inputs / name)["machine"] == "0x014c" else "amd64"
    stub = BIN / f"uSFX-{arch}.exe"
    result = checks.run([BIN / "uPack.exe", "--sfx", stub, "--entry", "report.exe",
                         output, inputs], inputs.parent)
    checks.require(result.returncode == 0 and output.is_file(), f"uPack failed: {result}")


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, max_processes=3, report=True, launcher_args=("-q",))
