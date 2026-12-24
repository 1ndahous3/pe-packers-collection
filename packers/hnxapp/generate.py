"""Generate or verify Windows application packages with Python 3."""
import json
import platform
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "0.1.0"
TOOL = HERE / "tools" / VERSION / "bin" / "hnxpack.exe"


def pack(inputs, name, output):
    config = inputs.parent / "app.json"
    machine = checks.PE.inspect_pe(inputs / name)["machine"]
    app_id = "fixture-" + ("dll" if name == "host.exe" else "exe") + "-" + machine
    settings = dict(schemaVersion=1, appId=app_id, appName="PE fixture", appVersion="1",
                    targetDir=r"%TEMP%\hnx-%APPID%", exec=name, workDir="%TARGET%",
                    waitMode="wait", argPassthrough=True, ui="silent")
    config.write_text(json.dumps(settings), encoding="utf-8")
    command = [TOOL, "build", "--src", inputs, "--out", output, "--config", config, "--threads", "1"]
    if bundles.input_arch(inputs / name) == "arm64":
        command.extend(["--stub", TOOL.with_name("hnxstub-arm64.exe")])
    result = checks.run(command, inputs.parent)
    checks.require(result.returncode == 0 and output.exists(), f"Package build failed: {result}")
    result = checks.run([TOOL, "verify", output], inputs.parent)
    checks.require(result.returncode == 0, f"Package verification failed: {result}")
    wrapper = checks.PE.inspect_pe(output)
    checks.require(wrapper["machine"] == machine, "Launcher architecture changed")


if __name__ == "__main__":
    arches = ("arm64",) if platform.machine().lower() == "arm64" else ("x86", "amd64")
    bundles.main(HERE, VERSION, pack, arches=arches)
