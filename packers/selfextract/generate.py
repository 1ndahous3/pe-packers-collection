"""Build or verify Selfextract application bundles on Windows."""
import os
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "0"
TOOLS = HERE / "tools" / VERSION / "bin"
ENTRY = "selfextract_startup.exe"


def pack(inputs, name, output):
    arch = bundles.input_arch(inputs / name)
    suffix = "" if arch == "arm64" else "-" + arch
    tool = TOOLS / f"selfextract{suffix}.exe"
    (inputs / name).rename(inputs / ENTRY)
    result = checks.run([tool, "-f", output, "-C", inputs, "."], inputs.parent)
    checks.require(result.returncode == 0 and output.is_file(), f"Selfextract failed: {result}")


if __name__ == "__main__":
    # Keep extraction within the private test profile and use the default startup file.
    for key in ("DIR", "STARTUP", "EXTRACT_ONLY", "VERBOSE"):
        os.environ.pop("SELFEXTRACT_" + key, None)
    bundles.main(HERE, VERSION, pack, arches=checks.host_arches(), extracted_name=ENTRY)
