"""Build the LZMA2 module from 7zSD-SFX-Next v1.9.0.4111 with MSVC for ARM64."""
import argparse
import os
from pathlib import Path
import shutil
import subprocess
import tempfile


def adapt(path, changes):
    # Source files mix code pages. Only edit ASCII lines in the temporary tree.
    data = path.read_bytes()
    newline = b"\r\n" if b"\r\n" in data else b"\n"
    for old, new in changes:
        before = old.encode("ascii").replace(b"\n", newline)
        if data.count(before) != 1:
            raise ValueError(f"Unexpected source revision in {path.name}: {old!r}")
        data = data.replace(before, new.encode("ascii").replace(b"\n", newline))
    path.write_bytes(data)


def prepare(module):
    # The upstream makefile only targets x86 and x64. Keep the 64-bit resource
    # layout, use the SDK C implementations and omit unused NSIS prerequisites.
    adapt(module / "makefile", [
        ("-Oi -Gr", "-Oi"),
        ("LFLAGS = $(LFLAGS) -machine:x86", "LFLAGS = $(LFLAGS) -machine:arm64"),
        (r"$(7ZIP_OBJS_ASM): $(SOURCES_7ZIP)\Asm\x86\$(*B).asm" + "\n\t$(COMPL_ASM)",
         r"$(7ZIP_OBJS_ASM): $(SOURCES_7ZIP)\C\$(*B).c" + "\n\t$(COMPL_C)"),
        (" $(SOURCES_SFX)/res/uninst32.exe $(SOURCES_SFX)/res/uninst64.exe", ""),
        ("MODULE_NAME=$(MODULE_NAME)_x64", "MODULE_NAME=$(MODULE_NAME)_arm64"),
    ])
    sources = module / "sources"
    manifest = sources / "res/manifest64.xml"
    manifest.write_bytes(manifest.read_bytes().replace(b'processorArchitecture="amd64"',
                                                      b'processorArchitecture="arm64"'))
    x64 = "#if defined(_WIN64) && defined(_M_X64)"
    adapt(sources / "7zSfxModInt.h", [(x64, "#if defined(_WIN64)")])
    adapt(sources / "Helpers.cpp", [
        (x64, '#if defined(_M_ARM64)\n\t\tpPlatforms[0] = "arm64";\n'
              '\t\tpPlatforms[1] = NULL;\n\t\tpPlatforms[2] = NULL;\n'
              '\t#elif defined(_WIN64) && defined(_M_X64)'),
    ])
    # The existing x86/x64 command prefixes do not describe an ARM64 command.
    adapt(sources / "execute.cpp", [
        (x64, "#if defined(_M_ARM64)\n\tBOOL SfxPrepareExecute(int platform)\n"
              "\t{\n\t\treturn platform == SFX_EXECUTE_PLATFORM_ANY;\n\t}\n"
              "#elif defined(_WIN64) && defined(_M_X64)"),
    ])


def build(source, destination):
    if destination.exists():
        raise FileExistsError(destination)
    with tempfile.TemporaryDirectory(prefix="sfx-next-") as work:
        root = Path(work)
        for folder in ("7-Zip", "7zSfxMod", "shim"):
            shutil.copytree(source / folder, root / folder)
        module = root / "7zSfxMod"
        prepare(module)
        env = dict(os.environ, INCLUDE=str(root / "shim") + ";" + os.environ["INCLUDE"])
        args = ["nmake", "-nologo", "CPU=arm64", "PLATFORM_BITS=64", "RFLAGS=/d _WIN64",
                "MODULE_SUBNAME=LZMA2", "SFX_CRYPTO=1", "SFX_VOLUMES=1", "_SFX_MAINTAINER=1"]
        args.extend(f"COMPRESS_{name}=1" for name in ("COPY", "BCJ", "BCJ2", "DELTA", "LZMA", "LZMA2"))
        subprocess.run([*args, "build"], cwd=module, env=env, check=True)
        result = root / "output/7zsd_LZMA2_arm64.sfx"
        data = result.read_bytes()
        offset = int.from_bytes(data[60:64], "little")
        if data[offset:offset+6] != b"PE\x00\x00\x64\xaa":
            raise ValueError("Expected an ARM64 SFX module")
        with destination.open("xb") as out:
            out.write(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    build(args.source, args.destination)
