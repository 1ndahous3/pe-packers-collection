"""Build or verify 7-Zip SFXSetup cases on Windows."""
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "26.06"
MODULES = HERE / "tools" / VERSION / "bin"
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
    arch = bundles.input_arch(inputs / name)
    module = MODULES / f"7zS-{arch}.sfx"
    checks.require(bundles.input_arch(module) == arch, f"Expected a {arch} SFX module")
    output.write_bytes(module.read_bytes() + CONFIG + archive.read_bytes())


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, arches=checks.host_arches(), max_processes=3, report=True)
