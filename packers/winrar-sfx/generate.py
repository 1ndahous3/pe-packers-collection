"""Generate or verify Windows application packages with Python 3."""
from functools import partial
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSIONS = {
    "4.20": "0x014c",
    "5.01": "0x014c",
    "5.91": "0x014c",
    "7.30": "0x8664",
}


def pack(tool, inputs, name, output):
    bundles.build_reporter(inputs, name)
    config = inputs.parent / "config.txt"
    config.write_text("TempMode\nSetup=report.exe\n", encoding="ascii")
    result = checks.run([tool, "a", "-cfg-", "-sfx", "-z" + str(config), output, "*"], inputs)
    checks.require(result.returncode == 0 and output.exists(), f"RAR failed: {result}")


if __name__ == "__main__":
    for version, machine in VERSIONS.items():
        print(f"WinRAR SFX {version}", flush=True)
        rar = HERE / "tools" / version / "bin/Rar.exe"
        bundles.main(HERE, version, partial(pack, rar), machine=machine,
                     max_processes=3, report=True, argument_prefix="-sp")
