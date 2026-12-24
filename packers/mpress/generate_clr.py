"""Only supported net40 applications. See README for the architecture checks."""
import re
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import clr_cases as cases


VERSIONS = ("0.92", "0.99", "1.07", "1.21", "1.25", "1.27",
            "2.12", "2.15", "2.17", "2.18", "2.19")


def pack(work, version, arch, files):
    exe = HERE / "tools" / version / "bin" / "mpress.exe"
    packed = work / "packed.exe"
    (work / files[0]).rename(packed)
    log = cases.tool([exe, "-i", packed], exe.parent)
    match = re.search(rb"MPRESS v(\S+)", log)
    cases.clr.require(match and match[1].decode() == version and b".NET" in log,
                      "Unexpected MPRESS version or format")
    return packed


if __name__ == "__main__":
    matrix = {}
    for version in VERSIONS:
        targets = {"anycpu": ("packed.exe",)}
        if version not in ("2.18", "2.19"):
            targets["amd64"] = ("packed.exe",)
        matrix[version] = targets
    # The retained amd64 inputs also have PE32 outer assemblies. Require x64 at runtime.
    cases.main(HERE, matrix, pack, outer="x86")
