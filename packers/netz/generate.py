"""Use the .NET 4 build of .NETZ 0.4.8, extracted from netz-bin-40.zip."""
import re
import zlib
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import clr_cases as cases


VERSION = "0.4.8"


def pack(work, version, arch, files):
    exe = HERE / "tools" / version / "bin" / "netz.exe"
    args = [exe, "-c", "-pl", cases.clr.CPU[arch], "-z"]
    if len(files) > 1:
        args.append("-s")
    banner = cases.tool([*args, *files], work)
    cases.clr.require(version.encode() in banner, "Unexpected .NETZ version")
    return work / (files[0] + ".netz") / files[0]


def check_assemblies(data, source, files):
    # The default provider stores zlib streams. Match known inputs only.
    expected = {(source / f).read_bytes() for f in files}
    limit = max(map(len, expected)) + 1
    for hit in re.finditer(rb"\x78[\x01\x5e\x9c\xda]", data):
        stream = zlib.decompressobj()
        try:
            restored = stream.decompress(data[hit.start():], limit)
        except zlib.error:
            continue
        if stream.eof:
            expected.discard(restored)
    cases.clr.require(not expected, "Original assembly bytes missing from .NETZ output")


if __name__ == "__main__":
    matrix = {arch: ("packed.exe", "bundle.exe") for arch in cases.clr.FRAMEWORK}
    cases.main(HERE, {VERSION: matrix}, pack, check_assemblies)
