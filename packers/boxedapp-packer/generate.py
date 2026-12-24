"""Generate or verify the shared Windows application bundles with Python 3."""
import shutil
import xml.etree.ElementTree as ET
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

import win_gui as gui

VERSION = "2.3.5.0-demo"
BIN = HERE / "tools" / VERSION / "bin"


def pack(inputs, name, output):
    tool = "BoxedAppPackerConsole.exe"
    for filename in (tool, "EXEPacker.dll"):
        shutil.copyfile(BIN / filename, inputs / filename)
    project = ET.Element("project", project_version="2", src=name, dest="wrapped.exe")
    files = ET.SubElement(project, "files")
    if name == "host.exe":
        folder = ET.SubElement(files, "file", name="<ExeDir>", dir="true", virtual="false")
        contents = ET.SubElement(folder, "files")
        ET.SubElement(contents, "file", name="basic.dll", source_path="basic.dll",
                      dir="false", virtual="true")
    ET.SubElement(project, "registry")
    ET.ElementTree(project).write(inputs / "case.boxedappproj", encoding="utf-8")
    result = checks.run([inputs / tool, "case.boxedappproj"], inputs)
    checks.require(result.returncode == 0 and b"2.3.5.0" in result.stdout + result.stderr,
                   f"BoxedApp Packer failed or unexpected version: {result}")
    shutil.copyfile(inputs / "wrapped.exe", output)


def decline_web_page(proc):
    title = "This EXE is created by the demo version of BoxedApp Packer"

    def find():
        for window in gui.windows(proc.pid):
            if gui.class_name(window) != "#32770" or gui.caption(window) != title:
                continue
            items = gui.controls(window)
            lines = [gui.caption(h) for (_, cls), h in items.items() if cls == "Static"]
            if any("Would you like to open the page?" in line for line in lines):
                return items.get((7, "Button"))

    button = gui.wait_for(proc, find, "BoxedApp demo website prompt")
    gui.u.PostMessageW(button, 0xF5, 0, 0)  # No


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, arches=("x86", "amd64"),
                 extracts=False, on_start=decline_web_page, max_processes=3)
