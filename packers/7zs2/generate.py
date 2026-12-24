"""Generate or verify the shared Windows application bundles with Python 3."""
from functools import partial
from pathlib import Path
import platform
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "26.06"
BIN = HERE / "tools" / VERSION / "bin"
ARCHIVER = HERE.parent / "7z-sfx" / "tools" / "1.5.2712" / "bin" / "7zr.exe"
MODULES = ("7zS2con", "7zS2")


def pack(module, inputs, name, output):
    bundles.build_reporter(inputs, name)
    # The compact launchers choose run.exe by name. This is the test reporter.
    (inputs / "report.exe").rename(inputs / "run.exe")
    archive = inputs.parent / "fixture.7z"
    result = checks.run([ARCHIVER, "a", "-t7z", "-m0=lzma2", archive, "*"], inputs)
    checks.require(result.returncode == 0 and archive.is_file(), f"7zr failed: {result}")
    arch = bundles.input_arch(inputs / name)
    stub = BIN / f"{module}-{arch}.sfx"
    output.write_bytes(stub.read_bytes() + archive.read_bytes())


if __name__ == "__main__":
    arches = ("arm64",) if platform.machine().lower() == "arm64" else ("x86", "amd64")
    for module in MODULES:
        print(module, flush=True)
        bundles.main(HERE, VERSION, partial(pack, module), max_processes=3,
                     report=True, arches=arches, file_prefix=module.lower() + "-")
