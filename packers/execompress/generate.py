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

VERSION = "0.1.0-wait"
TOOL = HERE / "tools" / VERSION / "bin" / "execompress.exe"


def pack(inputs, name, output):
    # The upstream CLI cleans and rebuilds stub_loader for every invocation.
    # Give it a new working tree and its own Cargo target directory.
    work = inputs.parent / "execompress"
    stub = work / "stub_loader"
    source = Path(os.environ["EXECOMPRESS_SOURCE"]) / "stub_loader"
    shutil.copytree(source / "src", stub / "src")
    for filename in ("Cargo.toml", "build.rs"):
        shutil.copyfile(source / filename, stub / filename)
    main = stub / "src" / "main.rs"
    text = main.read_text(encoding="utf-8")
    before = ".current_dir(original_exe_dir)"
    checks.require(text.count(before) == 1, "Expected the documented launcher revision")
    # Upstream drops all arguments. Only the two fixture wait modes are needed.
    option = '.args(std::env::args().skip(1).filter(|s| s == "--wait" || s == "--dll-wait"))'
    main.write_text(text.replace(before, before + "\n        " + option), encoding="utf-8")
    built = work / name
    cmd = [TOOL, "-i", inputs / name, "-o", built, "--zstd", "--cleanup"]
    if name == "host.exe":
        extra = work / "extra"
        extra.mkdir()
        shutil.copyfile(inputs / "basic.dll", extra / "basic.dll")
        cmd.extend(["-e", extra])
    env = dict(os.environ, CARGO_BUILD_JOBS="4", CARGO_TARGET_DIR=str(stub / "target"))
    subprocess.run(cmd, check=True, timeout=360, env=env, cwd=work,
                   creationflags=subprocess.CREATE_NO_WINDOW)
    shutil.copyfile(built, output)


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, machine="0x8664")
