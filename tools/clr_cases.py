"""Common checks for the collection's .NET Framework 4.0 console fixtures."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "fixtures" / "clr"))
import fixture as clr


def tool(command, work, timeout=90):
    result = subprocess.run(command, cwd=work, stdin=subprocess.DEVNULL, capture_output=True,
                            timeout=timeout, creationflags=subprocess.CREATE_NO_WINDOW)
    clr.require(result.returncode == 0,
                f"Build failed ({result.returncode}): {(result.stdout + result.stderr)[-800:]!r}")
    return result.stdout


def main(here, versions, pack, inspect=None, outer=None):
    """versions maps release labels to {architecture: tuple of output filenames}."""
    parser = argparse.ArgumentParser(description="Generate or verify managed test applications")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--verify-only", action="store_true")
    mode.add_argument("--output", type=Path, help="Root for new release directories")
    parser.add_argument("--version", choices=list(versions))
    parser.add_argument("--arch", choices=clr.FRAMEWORK)
    args = parser.parse_args()
    count = 0
    with tempfile.TemporaryDirectory(prefix="clr-cases-") as tmp:
        base = Path(tmp)
        stage = base / "outputs"
        for version, targets in versions.items():
            if args.version and version != args.version:
                continue
            for arch, names in targets.items():
                if args.arch and arch != args.arch:
                    continue
                source = clr.reference("net40", arch)
                for name in names:
                    app = name == "bundle.exe"
                    files = ("app.exe", "MarkerLib.dll") if app else ("basic.exe",)
                    case = Path(version) / f"fixture-net40-{arch}-exe" / name
                    work = base / "build" / case
                    work.mkdir(parents=True)
                    if args.verify_only:
                        output = here / "packed-fixtures" / case
                    else:
                        for f in files:
                            shutil.copyfile(source / f, work / f)
                        output = pack(work, version, arch, files)
                    data = output.read_bytes()
                    clr.require(not data.startswith((source / files[0]).read_bytes()),
                                f"Unchanged input: {case}")
                    expected_machine = clr.MACHINE[outer or ("amd64" if arch == "amd64" else "x86")]
                    clr.require(clr.machine(output) == expected_machine, f"Wrong machine: {case}")
                    if inspect:
                        inspect(data, source, files)
                    # Only the output is present, so a loose dependency cannot mask a broken bundle.
                    isolated = base / "run" / name / case
                    isolated.parent.mkdir(parents=True)
                    isolated.write_bytes(data)
                    print(version, arch, name, flush=True)
                    clr.verify(isolated, arch, library=app)
                    if not args.verify_only:
                        dest = stage / case
                        dest.parent.mkdir(parents=True, exist_ok=True)
                        dest.write_bytes(data)
                    count += 1
        clr.require(count, "No retained cases match this selection")
        if not args.verify_only:
            clr.publish(stage, args.output)
