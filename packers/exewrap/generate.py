"""Generate or verify Windows application packages with Python 3."""
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "1.1-demo"
TOOL = HERE / "tools" / VERSION / "bin/ExeWrap.exe"
# The trial writes precisely 128 bytes to redirected stderr, including a partial last line.
NOTICE = (b"\n*** ExeWrap evaluation build ***\r\n"
          b"This application was packaged with an UNLICENSED (evaluation) build of ExeWrap.\n\n"
          b"It is not li")


def pack(inputs, name, output):
    command = [TOOL, inputs / name]
    if name == "host.exe":
        command.append(inputs / "basic.dll")
    result = checks.run([*command, "-o", output], inputs.parent)
    checks.require(result.returncode == 0 and output.exists(), f"ExeWrap failed: {result}")


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, arches=("x86", "amd64"),
                 max_processes=1, extracts=False, expected_stderr=NOTICE)
