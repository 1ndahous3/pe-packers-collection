"""Package our Framework app and one dependency as an embedded LibZ container."""
import zlib
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import clr_cases as cases


VERSION = "1.2.0"


def pack(work, version, arch, files):
    tool = HERE / "tools" / version / "bin" / "libz.exe"
    cases.tool([tool, "add", "-l", "deps.libz", "-i", "MarkerLib.dll"], work)
    cases.tool([tool, "inject-libz", "-a", "app.exe", "-l", "deps.libz"], work)
    cases.tool([tool, "instrument", "-a", "app.exe", "--libz-resources"], work)
    return work / "app.exe"


def inspect(data, source, files):
    # These v103 containers hold one Deflate stream immediately after the version.
    magic = b"LibZContainer103"
    cases.clr.require(data.count(magic) == 2, "Expected one embedded LibZ container")
    start = data.index(magic) + len(magic)
    end = data.rindex(magic)
    cases.clr.require(int.from_bytes(data[start:start + 4], "little") == 103, "Wrong LibZ version")
    library = (source / "MarkerLib.dll").read_bytes()
    stream = zlib.decompressobj(-15)
    raw = stream.decompress(data[start + 4:end], len(library) + 1)
    cases.clr.require(stream.eof and raw == library, "Embedded DLL differs from the reference")


if __name__ == "__main__":
    cases.main(HERE, {VERSION: {arch: ("bundle.exe",) for arch in cases.clr.FRAMEWORK}},
               pack, inspect)
