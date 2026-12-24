"""Generate or verify Windows application packages with Python 3."""
from functools import partial
from pathlib import Path
import platform
import zipfile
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
    arm = tool.parent.name == "arm64"
    if output.name.startswith("zip-"):
        output.write_bytes(tool.with_name("ZipArm64.SFX" if arm else "Zip.SFX").read_bytes())
        with zipfile.ZipFile(output, "a", zipfile.ZIP_DEFLATED) as archive:
            archive.comment = config.read_bytes()
            for item in sorted(inputs.iterdir()):
                archive.write(item, item.name)
        return
    module = "-sfxDefaultArm64.SFX" if arm else "-sfx"
    result = checks.run([tool, "a", "-cfg-", module, "-z" + str(config), output, "*"], inputs)
    checks.require(result.returncode == 0 and output.exists(), f"RAR failed: {result}")


if __name__ == "__main__":
    arm = platform.machine().lower() == "arm64"
    versions = dict(VERSIONS, **{"7.30": "0xaa64"}) if arm else VERSIONS
    for version, machine in versions.items():
        print(f"WinRAR SFX {version}", flush=True)
        folder = HERE / "tools" / version / "bin"
        rar = folder / "arm64/Rar.exe" if arm and version == "7.30" else folder / "Rar.exe"
        for prefix in (("", "zip-") if version == "7.30" else ("",)):
            bundles.main(HERE, version, partial(pack, rar), machine=machine,
                         arches=checks.host_arches(),
                         file_prefix=prefix, max_processes=3, report=True, argument_prefix="-sp")
