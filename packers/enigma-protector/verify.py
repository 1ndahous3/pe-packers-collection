"""Run the retained Enigma Protector demo fixtures on Windows x64 with WOW64."""
import ctypes
from ctypes import wintypes
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import threading
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import fixture_checks as checks
import win_gui as gui


def acknowledge(process):
    def notice():
        for h in gui.windows(process.pid):
            if gui.class_name(h) not in ("TEnigmaProtectorLoaderFormNAG.UnicodeClass", "Window"):
                continue
            rect = wintypes.RECT()
            if gui.u.GetWindowRect(wintypes.HWND(h), ctypes.byref(rect)):
                if (rect.right - rect.left, rect.bottom - rect.top) == (502, 252):
                    return h
    h = gui.wait_for(process, notice, "Enigma demo notice", timeout=15)
    # Acknowledge the prompt on its "Click on the window" line.
    pt = (220 << 16) | 235
    for _ in range(16):
        time.sleep(1.0)
        if process.poll() is not None or h != notice():
            return
        gui.u.PostMessageW(h, 0x0200, 0, pt)
        gui.u.PostMessageW(h, 0x0201, 1, pt)
        time.sleep(0.08)
        if h == notice():
            gui.u.PostMessageW(h, 0x0202, 0, pt)
    raise TimeoutError("Enigma demo window did not close")


def execution(path, arch, kind, wait, entry):
    command = checks.command(path, arch, kind, entry)
    if wait and kind == "exe":
        command.append("--wait")
    expected = f"pe-fixture:basic-{kind}:ok\n".encode("ascii")
    with checks.ISOLATED.running(command, cwd=path.parent, stdin=subprocess.DEVNULL,
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                 creationflags=subprocess.CREATE_NO_WINDOW) as p:
        acknowledge(p)
        if wait:
            lines = []
            reader = threading.Thread(target=lambda: lines.append(p.stdout.readline()), daemon=True)
            reader.start()
            reader.join(10)
            checks.require(lines and lines[0].replace(b"\r\n", b"\n") == expected,
                           f"{entry} did not signal readiness: {lines!r}")
            try:
                p.wait(timeout=2.25)
            except subprocess.TimeoutExpired:
                p.kill()
            else:
                raise RuntimeError(f"Wait mode exited early: {p.returncode:#x}")
            p.wait(timeout=5)
            with p.stdout, p.stderr:
                output, error = lines[0] + p.stdout.read(), p.stderr.read()
        else:
            output, error = p.communicate(timeout=10)
            checks.require(p.returncode == 0, f"{entry} exited with {p.returncode:#x}")
        checks.require(output.replace(b"\r\n", b"\n") == expected and not error,
                       f"Unexpected stdout={output[:120]!r}, stderr={error[:120]!r}")


def verify(path, arch, kind):
    path = Path(path).resolve()
    source, ref = checks.reference(arch, kind)
    data = path.read_bytes()
    checks.require_packed(data, source)
    info = checks.PE.inspect_pe(path)
    for field in ("machine", "optional_header", "kind", "exports"):
        checks.require(info[field] == ref["pe"][field], f"Packed PE differs in {field}")
    cases = [(False, "RunFixture"), (True, "WaitFixture")]
    if kind == "dll":
        cases.extend([(False, "#3"), (True, "#4")])
    for wait, entry in cases:
        execution(path, arch, kind, wait, entry)
    checks.require(data == path.read_bytes(), "Execution changed the fixture")
    visible = [m["id"] for m in ref["secrets"] if bytes.fromhex(m["hex"]) in data]
    print(f"{arch} {kind}: PASS normal, wait and checksums, disk markers={visible}", flush=True)


def main():
    checks.require(checks.host_arches() == ("x86", "amd64"), "Use Windows x64 with WOW64")
    for arch in checks.host_arches():
        for kind in ("exe", "dll"):
            case = HERE / "packed-fixtures" / "7.80" / f"fixture-{arch}-{kind}"
            with tempfile.TemporaryDirectory(prefix="enigma-test-") as tmp:
                path = Path(tmp) / f"packed.{kind}"
                shutil.copyfile(case / path.name, path)
                verify(path, arch, kind)


if __name__ == "__main__":
    main()
