"""Build or verify 7-Zip SFXSetup cases on Windows ARM64."""
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "26.06"
MODULE = HERE / "tools" / VERSION / "bin/7zS-arm64.sfx"
ARCHIVER = HERE.parent / "7z-sfx/tools/1.5.2712/bin/7zr.exe"
CONFIG = (
    ';!@Install@!UTF-8!\n'
    'Title="PE fixture"\n'
    'RunProgram="report.exe"\n'
    ';!@InstallEnd@!\n'
).encode("utf-8")


def pack(inputs, name, output):
    bundles.build_reporter(inputs, name)
    archive = inputs.parent / "fixture.7z"
    result = checks.run([ARCHIVER, "a", "-t7z", "-m0=lzma2", archive, "*"], inputs)
    checks.require(result.returncode == 0 and archive.is_file(), f"7zr failed: {result}")
    checks.require(bundles.input_arch(MODULE) == "arm64", "Expected an ARM64 SFX module")
    output.write_bytes(MODULE.read_bytes() + CONFIG + archive.read_bytes())


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, arches=("arm64",), max_processes=3, report=True)
