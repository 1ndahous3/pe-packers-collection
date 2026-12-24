"""Generate or verify the shared Windows application bundles with Python 3."""
from pathlib import Path
import sys
import zipfile

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks
import win_gui as gui

VERSION = "14.5.0"
TOOL = HERE / "tools" / VERSION / "bin" / "ChilkatZipSE.exe"


def start(proc):
    def locate():
        for window in gui.windows(proc.pid):
            if (gui.class_name(window) == "#32770" and
                    gui.caption(window) == "Chilkat Zip Self-Extractor"):
                return window

    dialog = gui.wait_for(proc, locate, "Chilkat extraction dialog")
    controls = gui.controls(dialog)
    button = controls[1001, "Button"]
    work = Path(proc.args[0]).resolve().parent
    target = Path(gui.caption(controls[1003, "Edit"])).resolve()
    checks.require(target.parent == work and target.name.lower().startswith("ckz_"),
                   "Unexpected temporary extraction directory")
    checks.require(gui.caption(button) == "Unzip", "Unexpected extraction dialog")
    gui.u.PostMessageW(button, 0xF5, 0, 0)
    if len(proc.args) > 1:
        return

    def finished():
        try:
            return any(gui.caption(h) == "Finished!" for (_, cls), h in controls.items()
                       if cls == "Static")
        except TimeoutError:
            return False

    gui.wait_for(proc, finished, "Chilkat completion", timeout=22)
    close = controls[2, "Button"]
    checks.require(gui.caption(close) == "Close", "Unexpected completion dialog")
    gui.u.PostMessageW(close, 0xF5, 0, 0)


def pack(inputs, name, output):
    bundles.build_reporter(inputs, name)
    archive = output.with_suffix(".zip")
    with zipfile.ZipFile(archive, "x", compression=zipfile.ZIP_DEFLATED) as z:
        for path in sorted(inputs.iterdir()):
            if path.is_file():
                z.write(path, path.name)
    result = checks.run([TOOL, "-autotemp", "-run", "report.exe", archive.name], archive.parent)
    checks.require(result.returncode == 0 and output.is_file(), f"Chilkat failed: {result}")


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, arches=checks.host_arches(), machine="0x014c", max_processes=3,
                 report=True, on_start=start, wait_args=("-ap",))
