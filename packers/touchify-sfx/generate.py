"""Generate or verify Windows application packages with Python 3."""
import platform
import shutil
from functools import partial
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSIONS = ("1.0.2", "1.0.3")


def pack(bindir, inputs, name, output):
    bundles.build_reporter(inputs, name)
    stub = bindir / ("sfx-arm64.exe" if bundles.input_arch(inputs / name) == "arm64" else "sfx.exe")
    shutil.copyfile(stub, output)
    ident = "pe-fixture-" + checks.sha256(inputs / name)[:16]
    result = checks.run([bindir / "bundler.exe", "-exe", output, "-dir", inputs, "-run", "report.exe",
                         "-compress", "9", "-id", ident], inputs.parent)
    checks.require(result.returncode == 0 and output.stat().st_size > stub.stat().st_size,
                   f"Touchify SFX failed: {result}")


if __name__ == "__main__":
    arm = platform.machine().lower() == "arm64"
    for version in (("1.0.3",) if arm else VERSIONS):
        print(f"{HERE.name} {version}", flush=True)
        bindir = HERE / "tools" / version / "bin"
        bundles.main(HERE, version, partial(pack, bindir),
                     arches=("arm64",) if arm else ("x86", "amd64"),
                     machine="0xaa64" if arm else "0x8664",
                     max_processes=3, report=True, detached=True)
