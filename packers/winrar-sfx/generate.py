"""Generate or verify Windows application packages with Python 3."""
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "7.30"
TOOL = HERE / "tools" / VERSION / "bin/Rar.exe"


def pack(inputs, name, output):
    bundles.build_reporter(inputs, name)
    config = inputs.parent / "config.txt"
    config.write_text("TempMode\nSetup=report.exe\n", encoding="ascii")
    result = checks.run([TOOL, "a", "-cfg-", "-sfx", "-z" + str(config), output, "*"], inputs)
    checks.require(result.returncode == 0 and output.exists(), f"RAR failed: {result}")


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, machine="0x8664", max_processes=3, report=True,
                 argument_prefix="-sp")
