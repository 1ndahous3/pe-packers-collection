"""Verify the collection's two ARM64 cases, or regenerate them with the demo."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import fixture_checks as checks

VERSION = "4.0.2.0"


def maps(work):
    # Rebuild for linker symbols only. Both inputs to the demo are retained originals.
    src = checks.ROOT / "fixtures"
    build = work / "cmake"
    subprocess.run(["cmake", "--preset", "arm64", "-B", build,
                    "-DPython3_EXECUTABLE=" + sys.executable,
                    "-DCMAKE_EXE_LINKER_FLAGS=/MAP:" + str(work / "exe.map"),
                    "-DCMAKE_SHARED_LINKER_FLAGS=/MAP:" + str(work / "dll.map")],
                   cwd=src, check=True, timeout=180)
    subprocess.run(["cmake", "--build", build, "--config", "Release"],
                   cwd=src, check=True, timeout=240)
    return build / "bin" / "Release"


def code(path):
    info = checks.PE.inspect_pe(path)
    section = next(s for s in info["sections"] if s["name"] == ".text")
    start = section["raw_offset"]
    return section["rva"], path.read_bytes()[start:start + section["raw_size"]]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--verify-only", action="store_true")
    mode.add_argument("--output", type=Path)
    parser.add_argument("--tool", type=Path, help="VirtualizerArm64_console.exe")
    args = parser.parse_args()
    checks.require_host("arm64")
    if args.output and not args.tool:
        parser.error("Generation requires --tool")
    with tempfile.TemporaryDirectory(prefix="cv-test-") as tmp:
        base = Path(tmp)
        if args.output:
            tool = args.tool.resolve(strict=True)
            symbols = maps(base)
        for kind in ("exe", "dll"):
            source, _ = checks.reference("arm64", kind)
            case = Path(VERSION) / f"fixture-arm64-{kind}" / f"packed.{kind}"
            work = base / kind
            work.mkdir()
            packed = work / case.name
            if args.verify_only:
                shutil.copyfile(HERE / "packed-fixtures" / case, packed)
            else:
                checks.require(code(symbols / source.name) == code(source),
                               "Rebuilt code differs. Use the reference compiler and SDK.")
                shutil.copyfile(base / (kind + ".map"), work / "basic.map")
                shutil.copyfile(source, work / source.name)
                shutil.copyfile(HERE / "basic.cv", work / "basic.cv")
                result = checks.run([tool, "--protect", "basic.cv", "--inputfile", source.name,
                                     "--outputfile", packed.name], work, timeout=300, max_processes=4)
                log = result.stdout + result.stderr
                checks.require(result.returncode == 0 and VERSION.encode() in log and
                               b'[OK] Virtualize Function "FixtureSecretsValid"' in log,
                               f"Expected the fixture checksum function: {log[-600:]!r}")
                checks.require(checks.run([tool, "--check-protected", packed.name], work, timeout=300).returncode == 0,
                               "Vendor check failed")
            checks.verify(packed, "arm64", kind)
            if args.output:
                checks.publish(packed.read_bytes(), args.output / case)


if __name__ == "__main__":
    main()
