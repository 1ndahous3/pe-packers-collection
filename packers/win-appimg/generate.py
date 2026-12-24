"""Generate or verify Windows application packages with Python 3."""
from pathlib import Path
import platform
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks
import win_gui as gui

VERSION = "0.0.4"
ARM = platform.machine().lower() == "arm64"
TARGET = "arm64" if ARM else "x64"
TOOL = HERE / "tools" / VERSION / "bin" / f"win-appimg-cli-windows-{TARGET}.exe"


def pack(inputs, name, output):
    result = checks.run([TOOL, inputs, output, "--no-depend", "--show-console", "--", name],
                        inputs.parent)
    checks.require(result.returncode == 0 and output.exists(), f"WinAppImg failed: {result}")


def compatibility(process):
    """Decline dependency installation. Select built-in temporary extraction."""
    def dialog(title):
        for hwnd in gui.windows(process.pid):
            if gui.class_name(hwnd) == "#32770" and gui.caption(hwnd) == title:
                return hwnd

    # Release v0.0.4 ships a launcher that still identifies itself as v0.0.3.
    install = "Install dependency - win-appimg v0.0.3"
    fallback = "Compatibility mode - win-appimg v0.0.3"
    prompt = gui.wait_for(process, lambda: dialog(install), install)
    cancel = gui.controls(prompt)[0, "Button"]
    checks.require(gui.caption(cancel) == "Cancel", "Missing install cancellation button")
    gui.u.PostMessageW(cancel, 0xF5, 0, 0)  # BM_CLICK
    prompt = gui.wait_for(process, lambda: dialog(fallback), fallback)
    gui.u.PostMessageW(prompt, 0x466, 1, 0)  # TDM_CLICK_BUTTON, IDOK


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, arches=("arm64",) if ARM else ("x86", "amd64"),
                 machine="0xaa64" if ARM else "0x8664", on_start=compatibility)
