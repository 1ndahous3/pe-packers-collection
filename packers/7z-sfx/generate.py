"""Generate or verify Windows application packages with Python 3."""
from functools import partial
from pathlib import Path
import platform
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSIONS = ("1.5.2712", "1.9.0.4111")
ARCHIVER = HERE / "tools" / "1.5.2712" / "bin" / "7zr.exe"


def pack(modules, inputs, name, output):
    bundles.build_reporter(inputs, name)
    archive = inputs.parent / "files.7z"
    arch = checks.PE.inspect_pe(inputs / name)["machine"]
    suffix = {"0x014c": "", "0x8664": "_x64", "0xaa64": "_arm64"}[arch]
    if arch == "0xaa64" and modules.parent.name == "1.5.2712":
        suffix = "_x64"
    module = f"7zsd_LZMA2{suffix}.sfx"
    # Next has no decoder for 7-Zip's automatic ARM64 branch filter.
    filters = ["-mf=off"] if arch == "0xaa64" else []
    result = checks.run([ARCHIVER, "a", "-t7z", "-m0=lzma2", *filters, archive, "*"], inputs)
    checks.require(result.returncode == 0 and archive.exists(), f"7zr failed: {result}")
    config = (';!@Install@!UTF-8!\n'
              'Title="PE fixture"\n'
              'RunProgram="report.exe"\n'
              ';!@InstallEnd@!\n').encode("utf-8")
    output.write_bytes((modules / module).read_bytes() + config + archive.read_bytes())
    checks.require(checks.PE.inspect_pe(output)["machine"] == checks.PE.inspect_pe(modules / module)["machine"], "Wrong SFX module")


if __name__ == "__main__":
    arm = platform.machine().lower() == "arm64"
    for version in VERSIONS:
        modules = HERE / "tools" / version / "bin"
        print(f"7z SFX {version}")
        bundles.main(HERE, version, partial(pack, modules), max_processes=3, report=True,
                     machine="0x8664" if arm and version == "1.5.2712" else None,
                     arches=checks.host_arches())
