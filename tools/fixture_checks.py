"""Shared checks for packer generators; Windows, Python standard library only.

Import this module with importlib.util. reference(arch, kind) verifies the shared
binary hash and all complete markers and returns (path, manifest_record).
verify(path, arch, kind) requires exact success output, exit zero, empty stderr,
a clean Application log for the process, matching PE architecture/kind/exports,
wait readiness and liveness (DLL name and ordinal 4). Success output covers
all runtime marker checksums. On-disk marker visibility is reported separately.
This does not establish byte-exact memory recovery or disk reconstruction.

run() and verify() default to one-process Windows jobs. An explicit max_processes
permits a bounded helper plus its child (for example, a GUI worker). publish() refuses
to replace different artifacts. This module does not acquire or execute imported
samples. Helpers may call command() for the same bounded fixture invocation.
"""
import hashlib
import importlib.util
import json
import os
import platform
from pathlib import Path
import subprocess
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[1]


def load(name, relative):
    spec = importlib.util.spec_from_file_location(name, ROOT / relative)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


ISOLATED = load("fixture_process", "fixtures/scripts/isolated_process.py")
WAIT = load("fixture_wait", "fixtures/scripts/check_wait.py")
PE = load("fixture_pe", "fixtures/scripts/manifest.py")


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def host_arches():
    """Native fixture inputs tested on this Windows host, including x86 via WOW64."""
    if platform.system() == "Windows":
        machine = platform.machine().lower()
        if machine == "arm64":
            return ("arm64",)
        if machine in ("amd64", "x86_64"):
            return ("x86", "amd64")
    raise RuntimeError("Use native 64-bit Python on Windows x64 or ARM64")


def require_host(arch):
    if arch == "arm64":
        require(platform.system() == "Windows" and platform.machine().lower() == "arm64",
                "Use native Python on Windows ARM64")


def reference(arch, kind):
    manifest = ROOT / "fixtures/bin" / arch / "manifest.json"
    ref = next(a for a in json.loads(manifest.read_text(encoding="utf-8"))["artifacts"]
               if a["id"] == f"basic-{kind}-{arch}")
    path = manifest.parent / ref["path"]
    require(sha256(path) == ref["sha256"], f"Shared fixture hash mismatch: {path}")
    require(all(bytes.fromhex(m["hex"]) in path.read_bytes() for m in ref["secrets"]),
            "Shared fixture marker missing")
    return path, ref


def run(command, cwd, timeout=30, max_processes=1):
    process = None
    try:
        with ISOLATED.running([str(x) for x in command], cwd=cwd, max_processes=max_processes,
                              stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE) as process:
            output, error = process.communicate(timeout=timeout)
            return subprocess.CompletedProcess(command, process.returncode, output, error)
    finally:
        # A timeout traceback can retain Popen after the job has killed its child.
        # Release its handle explicitly so the terminated image is not left locked.
        if process is not None and process.poll() is not None:
            try:
                process.communicate(timeout=5)
            finally:
                if process.stdout:
                    process.stdout.close()
                if process.stderr:
                    process.stderr.close()
                process._handle.Close()


def command(path, arch, kind, entry="RunFixture"):
    require_host(arch)
    path = Path(path).resolve()
    if kind == "exe":
        return [str(path)]
    windows = Path(os.environ["WINDIR"])
    native = "Sysnative" if (windows / "Sysnative/rundll32.exe").exists() else "System32"
    return [str(windows / ("SysWOW64" if arch == "x86" else native) / "rundll32.exe"),
            "./" + path.name + "," + entry]


def normal(path, arch, kind, entry="RunFixture", timeout=10):
    result = run(command(path, arch, kind, entry), Path(path).parent, timeout)
    require(result.returncode == 0 and
            result.stdout.replace(b"\r\n", b"\n") == f"pe-fixture:basic-{kind}:ok\n".encode()
            and not result.stderr,
            f"Runtime failed: exit={result.returncode:#x}, stdout={result.stdout!r}, "
            f"stderr={result.stderr!r}")


def require_packed(data, source):
    """Reject the original with or without an appended payload before running it."""
    require(not data.startswith(source.read_bytes()),
            "Output starts with the complete original PE. Windows would run the original.")


def verify(path, arch, kind):
    path = Path(path).resolve()
    source, ref = reference(arch, kind)
    before = path.read_bytes()
    require_packed(before, source)
    info = PE.inspect_pe(path)
    for field in ("machine", "optional_header", "kind", "exports"):
        require(info[field] == ref["pe"][field], f"Packed PE differs in {field}")
    normal(path, arch, kind)
    WAIT.check_fixture(path, arch, kind)
    require(path.read_bytes() == before, "Execution modified packed bytes")
    visible = [m["id"] for m in ref["secrets"] if bytes.fromhex(m["hex"]) in before]
    print(f"{path.name}: PASS normal/wait/secret checksums; full disk markers={visible}; "
          f"ASLR={info['dynamic_base']}, DEP={info['nx_compatible']}", flush=True)
    return info


def publish(data, path):
    path = Path(path)
    require(not path.exists() or path.read_bytes() == data,
            f"Refusing to overwrite different output: {path}")
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists():
        with path.open("xb") as stream:
            stream.write(data)
