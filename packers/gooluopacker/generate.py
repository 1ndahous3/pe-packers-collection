"""Generate or verify the shared Windows application bundles with Python 3."""
import os
import shutil
import subprocess
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "0"
CONFIG = """package main

import "os"

const EXE_TO_RUN = "report.exe"
const COMMAND_TO_RUN = ""
const KEEP_TEMP_DIR = false

var EXE_ARGS = os.Args[1:]
var TempDir string
"""


def pack(inputs, name, output):
    src = Path(os.environ["GOOLUO_SOURCE"]) / "packer"
    build = inputs.parent / "gooluo"
    build.mkdir()
    for path in [*src.glob("*.go"), src / "go.mod", src / "go.sum"]:
        shutil.copyfile(path, build / path.name)
    shutil.copytree(src / "utils", build / "utils")
    (build / "config.go").write_text(CONFIG, encoding="utf-8")
    bundles.build_reporter(inputs, name)
    shutil.copytree(inputs, build / "src")
    machine = checks.PE.inspect_pe(inputs / name)["machine"]
    arch = "386" if machine == "0x014c" else "amd64"
    env = dict(os.environ, GOOS="windows", GOARCH=arch, CGO_ENABLED="0", GOMAXPROCS="4")
    subprocess.run(["go", "build", "-mod=readonly", "-trimpath", "-ldflags", "-s -w",
                    "-o", output, "."], cwd=build, env=env, check=True, timeout=180,
                   creationflags=subprocess.CREATE_NO_WINDOW)


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, max_processes=3, report=True)
