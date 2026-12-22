"""Generate or verify Windows application packages with Python 3."""
import shutil
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "1.0.3"
BIN = HERE / "tools" / VERSION / "bin"


def pack(inputs, name, output):
    bundles.build_reporter(inputs, name)
    shutil.copyfile(BIN / "sfx.exe", output)
    ident = "pe-fixture-" + checks.sha256(inputs / name)[:16]
    result = checks.run([BIN / "bundler.exe", "-exe", output, "-dir", inputs, "-run", "report.exe",
                         "-compress", "9", "-id", ident], inputs.parent)
    checks.require(result.returncode == 0 and output.stat().st_size > (BIN / "sfx.exe").stat().st_size,
                   f"Touchify SFX failed: {result}")


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, machine="0x8664", max_processes=3, report=True, detached=True)
