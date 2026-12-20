"""Generate and verify CExe 1.0a cases on Windows with Python 3."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import fixture_checks as checks

VERSION = "1.0a"
EXPECTED = b"pe-fixture:basic-exe:ok\n"


def verify(path, original, ref):
    data = path.read_bytes()
    info = checks.PE.inspect_pe(path)
    checks.require((info["machine"], info["kind"]) == ("0x014c", "EXE"),
                   "Expected a Win32 CExe wrapper")
    checks.require(b"SZDD\x88\xf0\x27\x33" in data, "Missing LZ resource")
    with tempfile.TemporaryDirectory(prefix="cexe-check-") as tmp:
        work = Path(tmp)
        wrapper = work / "packed.exe"
        wrapper.write_bytes(data)
        result = checks.run([wrapper], work, timeout=10, max_processes=2)
        checks.require(result.returncode == 0 and not result.stderr and
                       result.stdout.replace(b"\r\n", b"\n") == EXPECTED,
                       f"Normal execution failed: {result}")
        # The wrapper waits for its child. Closing the job terminates both.
        with checks.ISOLATED.running([wrapper, "--wait"], cwd=work, max_processes=2,
                                     stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                     stderr=subprocess.PIPE) as process:
            try:
                process.communicate(timeout=2.25)
            except subprocess.TimeoutExpired:
                checks.require(process.poll() is None, "Wrapper exited during --wait")
                children = list(work.glob("sxe*.tmp"))
                checks.require(len(children) == 1 and children[0].read_bytes() == original,
                               "Extracted EXE differs from the prepared input")
            else:
                raise RuntimeError("Wait mode exited early")
        stdout, stderr = process.communicate(timeout=5)
        checks.require(stdout.replace(b"\r\n", b"\n") == EXPECTED and not stderr,
                       "Wait mode did not reach readiness")
        checks.require(wrapper.read_bytes() == data, "Execution changed the wrapper")
    visible = [m["id"] for m in ref["secrets"] if bytes.fromhex(m["hex"]) in data]
    print(f"{path}: PASS normal, wait, markers and byte recovery; disk markers={visible}")


def run(arch, output):
    source, ref = checks.reference(arch, "exe")
    original = source.read_bytes() + bytes(16384)
    case = Path(VERSION) / f"fixture-{arch}-exe" / "packed.exe"
    if output is None:
        verify(HERE / "packed-fixtures" / case, original, ref)
        return
    with tempfile.TemporaryDirectory(prefix="cexe-") as tmp:
        work = Path(tmp)
        tool = work / "compress.exe"
        shutil.copyfile(HERE / "tools" / VERSION / "bin" / tool.name, tool)
        target = work / "fixture.exe"
        target.write_bytes(original)
        packed = work / "packed.exe"
        result = checks.run([tool, target, packed], work, timeout=20, max_processes=3)
        checks.require(result.returncode == 0 and b"bytes compressed to" in result.stdout
                       and packed.is_file(), f"CExe did not compress the input: {result}")
        verify(packed, original, ref)
        checks.publish(packed.read_bytes(), output / case)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--output", type=Path, help="write verified cases under this directory")
    mode.add_argument("--verify-only", action="store_true", help="check the retained cases")
    args = parser.parse_args()
    for arch in ("x86", "amd64"):
        run(arch, args.output)


if __name__ == "__main__":
    main()
