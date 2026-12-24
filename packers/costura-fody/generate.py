"""Embed MarkerLib.dll into prebuilt Framework executables with Costura.Fody."""
import shutil
import struct
import zlib
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import clr_cases as cases


VERSION = "6.2.0"


def pack(work, version, arch, files):
    shutil.copyfile(HERE / "Bundle.csproj", work / "Bundle.csproj")
    (work / "FodyWeavers.xml").write_text("<Weavers><Costura /></Weavers>\n", encoding="utf-8")
    cases.tool(["dotnet", "msbuild", "Bundle.csproj", "-restore", "-target:PackFixture",
                "-p:PlatformTarget=" + cases.clr.CPU[arch], "-verbosity:minimal",
                "-noLogo", "-nr:false"], work, timeout=300)
    return work / "bundle.exe"


def inspect(data, source, files):
    cases.clr.require(b"costura.markerlib.dll.compressed" in data, "Missing Costura resource")
    library = (source / "MarkerLib.dll").read_bytes()
    # CLR resource blobs have a little-endian length followed by their contents.
    for offset in range(len(data) - 4):
        size, = struct.unpack_from("<I", data, offset)
        start = offset + 4
        if not 0 < size <= len(data) - start:
            continue
        try:
            stream = zlib.decompressobj(-15)
            raw = stream.decompress(data[start:start + size], len(library) + 1)
        except zlib.error:
            continue
        if stream.eof and not stream.unused_data and raw == library:
            return
    raise ValueError("Embedded MarkerLib.dll differs from the reference")


if __name__ == "__main__":
    cases.main(HERE, {VERSION: {arch: ("bundle.exe",) for arch in cases.clr.FRAMEWORK}},
               pack, inspect)
