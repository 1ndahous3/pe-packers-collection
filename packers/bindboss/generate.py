"""Build or verify Bindboss application bundles on Windows."""
import os
import subprocess
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "0"
TOOLS = HERE / "tools" / VERSION / "bin"


def pack(inputs, name, output):
    arch = bundles.input_arch(inputs / name)
    suffix = "" if arch == "arm64" else "-amd64"
    tool = TOOLS / f"bindboss{suffix}.exe"
    source = Path(os.environ["BINDBOSS_SOURCE"]).resolve()
    checks.require((source / "stub/stub.go").is_file(), "Expected the Bindboss source root")
    # Bindboss calls go build for the launcher from its own source tree.
    env = dict(os.environ, GOFLAGS="-trimpath -buildvcs=false -mod=readonly", GOMAXPROCS="4")
    subprocess.run([tool, "pack", inputs, output, "--target=windows/" + ("386" if arch == "x86" else arch), "--run=./" + name],
                   cwd=source, env=env, check=True, timeout=360,
                   creationflags=subprocess.CREATE_NO_WINDOW)
    checks.require(output.is_file(), "Bindboss did not write the package")


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, arches=checks.host_arches())
