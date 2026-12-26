"""Verify or regenerate the shared Code Virtualizer fixtures for this Windows host."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import fixture_checks as checks

VERSION = "4.0.2.0"
# MachineId values from the demo's custom_vms/public/dolphin*_black.vm files.
PROFILES = {
    "x86": ("DOLPHIN32", 0x3AFA520A),
    "amd64": ("DOLPHIN64", 0x2C27C00A),
    "arm64": ("DOLPHIN64 ARM", 0x4B0D650A),
}


def maps(work, arch):
    # Rebuild for linker symbols only. Both inputs to the demo are retained originals.
    src = checks.ROOT / "fixtures"
    build = work / "cmake"
    subprocess.run(["cmake", "--preset", arch, "-B", build,
                    "-DPython3_EXECUTABLE=" + sys.executable,
                    "-DCMAKE_EXE_LINKER_FLAGS=/MAP:" + str(work / "exe.map"),
                    "-DCMAKE_SHARED_LINKER_FLAGS=/MAP:" + str(work / "dll.map")],
                   cwd=src, check=True, timeout=180)
    subprocess.run(["cmake", "--build", build, "--config", "Release"],
                   cwd=src, check=True, timeout=240)
    return build / "bin" / "Release"


def relink(work, arch, linker):
    """Reuse the original CMake objects if the reference compiler is no longer installed."""
    src = checks.ROOT / "fixtures"
    build = src / "build" / arch
    meta = json.loads((src / "bin" / arch / "manifest.json").read_text(encoding="utf-8"))["build"]
    sdk = Path(os.environ.get("WindowsSdkDir") or Path(os.environ["ProgramFiles(x86)"]) / "Windows Kits/10")
    target = "x64" if arch == "amd64" else arch
    lib = sdk / "Lib" / meta["windows_sdk"] / "um" / target / "kernel32.lib"
    for kind in ("exe", "dll"):
        obj = build / f"basic_{kind}.dir" / "Release"
        flags = ["/NOLOGO", "/SUBSYSTEM:CONSOLE", "/MACHINE:" + target,
                 "/OUT:basic." + kind, "/MAP:" + kind + ".map",
                 "/ENTRY:" + meta[kind + "_entry_symbol"], *meta["fixture_link_options"]]
        if kind == "dll":
            flags.extend(["/DLL", "/DEF:" + str(build / "basic_dll.def")])
        subprocess.run([linker, *flags, obj / f"basic_{kind}.obj", obj / "secrets.obj", lib],
                       cwd=work, check=True, timeout=60)
    return work


def code(path):
    info = checks.PE.inspect_pe(path)
    section = next(s for s in info["sections"] if s["name"] == ".text")
    start = section["raw_offset"]
    return section["rva"], path.read_bytes()[start:start + section["raw_size"]]


def generate(tool, arch, source, packed, symbols, map_file):
    checks.require(code(symbols / source.name) == code(source),
                   "Rebuilt code differs. Use the reference compiler and SDK.")
    work = packed.parent
    profile, machine_id = PROFILES[arch]
    symbol = "_FixtureSecretsValid" if arch == "x86" else "FixtureSecretsValid"
    template = (HERE / "basic.cv.in").read_text(encoding="ascii")
    project = template.format(profile=profile, machine_id=machine_id, symbol=symbol)
    (work / "basic.cv").write_bytes(project.encode("ascii"))
    shutil.copyfile(map_file, work / "basic.map")
    shutil.copyfile(source, work / source.name)
    result = checks.run([tool, "--protect", "basic.cv", "--inputfile", source.name,
                         "--outputfile", packed.name], work, timeout=300, max_processes=4)
    log = result.stdout + result.stderr
    expected = f'[OK] Virtualize Function "{symbol}"'.encode()
    checks.require(result.returncode == 0 and VERSION.encode() in log and expected in log,
                   f"Expected the fixture checksum function: {log[-600:]!r}")
    checks.require(checks.run([tool, "--check-protected", packed.name], work, timeout=300).returncode == 0,
                   "Vendor check failed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--verify-only", action="store_true")
    mode.add_argument("--output", type=Path)
    parser.add_argument("--tool", type=Path, help="Path to the matching demo console executable")
    parser.add_argument("--relink", type=Path, metavar="LINK.EXE", help="Reuse fixtures/build objects")
    args = parser.parse_args()
    if args.output and not args.tool:
        parser.error("Generation requires --tool")
    if args.verify_only and (args.tool or args.relink):
        parser.error("--tool and --relink are only used with --output")
    for arch in checks.host_arches():
        with tempfile.TemporaryDirectory(prefix="cv-test-") as tmp:
            base = Path(tmp)
            if args.output:
                tool = args.tool.resolve(strict=True)
                symbols = relink(base, arch, args.relink.resolve(strict=True)) if args.relink else maps(base, arch)
            for kind in ("exe", "dll"):
                case = Path(VERSION) / f"fixture-{arch}-{kind}" / f"packed.{kind}"
                print(case, flush=True)
                work = base / kind
                work.mkdir()
                packed = work / case.name
                if args.verify_only:
                    shutil.copyfile(HERE / "packed-fixtures" / case, packed)
                else:
                    source, _ = checks.reference(arch, kind)
                    generate(tool, arch, source, packed, symbols, base / (kind + ".map"))
                checks.verify(packed, arch, kind)
                if args.output:
                    checks.publish(packed.read_bytes(), args.output / case)


if __name__ == "__main__":
    main()
