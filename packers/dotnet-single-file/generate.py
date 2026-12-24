"""Publish and verify the collection's .NET 10 single-file fixtures on Windows."""
import argparse
import os
from pathlib import Path
import platform
import shutil
import struct
import subprocess
import sys
import tempfile
import zlib

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "fixtures" / "clr"))
import fixture as clr

SDK = "10.0.405"
SIGNATURE = bytes.fromhex("8b1202b96a612038727b930214d7a03213f5b9e6efae3318ee3b2dce24b36aae")


def check_bundle(exe, arch, source, compressed):
    """Check the two reference assemblies in the SDK's v6 bundle manifest."""
    clr.require(clr.machine(exe) == clr.MACHINE[arch], f"Wrong apphost for {arch}")
    data = exe.read_bytes()
    signature = data.index(SIGNATURE)
    header, = struct.unpack_from("<Q", data, signature - 8)
    major, minor, count, id_size = struct.unpack_from("<IIiB", data, header)
    # The bundle ID and file names in this matrix use one-byte string lengths.
    clr.require((major, minor) == (6, 0) and 0 < count < 256 and id_size < 128,
                "Unexpected bundle manifest")
    pos = header + 13 + id_size + 40  # skip the ID, two JSON locations and flags
    expected = {"app.dll", "MarkerLib.dll"}
    for _ in range(count):
        offset, size, stored, kind, length = struct.unpack_from("<QQQBB", data, pos)
        pos += 26
        clr.require(length < 128 and offset + (stored or size) <= header, "Invalid bundle entry")
        name = data[pos:pos + length].decode("utf-8")
        pos += length
        if name not in expected:
            continue
        original = (source / name).read_bytes()
        clr.require(kind == 1 and size == len(original) and bool(stored) == compressed,
                    f"Unexpected assembly entry: {name}")
        blob = data[offset:offset + (stored or size)]
        if stored:
            stream = zlib.decompressobj(-15)
            blob = stream.decompress(blob, size + 1)
            clr.require(stream.eof and not stream.unused_data, f"Bad Deflate stream: {name}")
        clr.require(blob == original, f"Assembly mismatch: {name}")
        expected.remove(name)
    clr.require(not expected, f"Missing assemblies: {expected}")


def build(work, arch, compressed):
    flags = ["-p:PublishSingleFile=true"]
    if compressed:
        flags += ["-p:PublishTrimmed=true", "-p:TrimMode=partial",
                  "-p:IncludeNativeLibrariesForSelfExtract=true",
                  "-p:EnableCompressionInSingleFile=true"]
    dest = work / "out"
    clr.build_app(work, dest, "net10.0", arch, extra=flags, self_contained=compressed)
    app = dest / "app.exe"
    clr.require(list(dest.iterdir()) == [app], f"Unexpected adjacent files in {dest}")
    return app


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path, help="Root for new release directories")
    mode.add_argument("--verify-only", action="store_true")
    parser.add_argument("--input", type=Path, help="Override packed-fixtures for verification")
    parser.add_argument("--arch", choices=clr.MODERN)
    parser.add_argument("--build-only", action="store_true", help="Cross-build with static checks only")
    args = parser.parse_args()
    clr.require(not args.input or args.verify_only, "--input requires --verify-only")
    clr.require(not args.build_only or (args.output and args.arch), "Specify --output and --arch")
    host = platform.machine().lower()
    local = ("arm64",) if host == "arm64" else ("x86", "amd64")
    with tempfile.TemporaryDirectory(prefix="single-file-") as tmp:
        base = Path(tmp)
        stage = base / "stage"
        if args.output:
            sdk = subprocess.check_output(["dotnet", "--version"], cwd=base, text=True).strip()
            clr.require(sdk == SDK, f"Expected SDK {SDK}, found {sdk}")
        for arch in ((args.arch,) if args.arch else local):
            clr.require(arch in local or args.build_only, "Cross-build with --build-only, then verify natively")
            source = clr.reference("net10.0", arch)
            for name in ("bundle.exe", "compressed.exe"):
                compressed = name == "compressed.exe"
                case = Path(SDK) / f"fixture-net10.0-{arch}-exe" / name
                print(case, flush=True)
                if args.verify_only:
                    exe = (args.input or HERE / "packed-fixtures") / case
                else:
                    exe = build(base / "build" / case, arch, compressed)
                check_bundle(exe, arch, source, compressed)
                if not args.build_only:
                    copy = base / "run" / case
                    copy.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(exe, copy)
                    os.environ["DOTNET_BUNDLE_EXTRACT_BASE_DIR"] = str(base / "extract" / arch)
                    clr.verify(copy, arch)
                else:
                    print("Static checks passed. Native verification pending.", flush=True)
                if args.output:
                    (stage / case).parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(exe, stage / case)
        if args.output:
            clr.publish(stage, args.output)


if __name__ == "__main__":
    main()
