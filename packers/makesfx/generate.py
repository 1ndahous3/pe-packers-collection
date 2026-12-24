"""Generate or verify the shared Windows application bundles with Python 3."""
from functools import partial
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSIONS = ("3.3.27.67", "5.6.54.164")


def pack(version, inputs, name, output):
    tool = HERE / "tools" / version / "bin" / "makesfx.exe"
    bundles.build_reporter(inputs, name)
    if version == "3.3.27.67":
        command = [tool, "-c", inputs, "report.exe", output]
    else:
        command = [tool, "-mf", "-ft", "-un", "-c", inputs, output, inputs / "report.exe"]
    result = checks.run(command, inputs.parent, timeout=30)
    checks.require(result.returncode == 0 and output.is_file(), f"Make SFX failed: {result}")


if __name__ == "__main__":
    for version in VERSIONS:
        print(f"Make SFX {version}", flush=True)
        bundles.main(HERE, version, partial(pack, version), arches=checks.host_arches(), machine="0x014c",
                     max_processes=3, report=True)
