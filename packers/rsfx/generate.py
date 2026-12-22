"""Generate or verify Windows application packages with Python 3."""
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "0.1.3"
TOOL = HERE / "tools" / VERSION / "bin/rsfx-tool.exe"


def pack(inputs, name, output):
    config = inputs.parent / "config.ini"
    config.write_text(f"[app]\nentry = {name}\nmode = staticfile\nconsole = true\n", encoding="utf-8")
    command = [TOOL, "-c", config, "-dir", inputs, "-o", output]
    result = checks.run(command, inputs.parent)
    checks.require(result.returncode == 0 and output.exists(), f"rSFX failed: {result}")


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, machine="0x8664", launcher_args=("-q",))
