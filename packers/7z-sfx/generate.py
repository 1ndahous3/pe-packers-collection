"""Generate or verify Windows application packages with Python 3."""
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "1.5.2712"
BIN = HERE / "tools" / VERSION / "bin"


def pack(inputs, name, output):
    bundles.build_reporter(inputs, name)
    archive = inputs.parent / "files.7z"
    arch = checks.PE.inspect_pe(inputs / name)["machine"]
    module = "7zsd_LZMA2.sfx" if arch == "0x014c" else "7zsd_LZMA2_x64.sfx"
    result = checks.run([BIN / "7zr.exe", "a", "-t7z", "-m0=lzma2", archive, "*"], inputs)
    checks.require(result.returncode == 0 and archive.exists(), f"7zr failed: {result}")
    config = (';!@Install@!UTF-8!\n'
              'Title="PE fixture"\n'
              'RunProgram="report.exe"\n'
              ';!@InstallEnd@!\n').encode("utf-8")
    output.write_bytes((BIN / module).read_bytes() + config + archive.read_bytes())
    checks.require(checks.PE.inspect_pe(output)["machine"] == arch, "Wrong SFX module")


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, max_processes=3, report=True)
