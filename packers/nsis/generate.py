"""Generate or verify the shared Windows application bundles with Python 3."""
import os
import shutil
import subprocess
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "3.0.5.0"

SCRIPT = r"""
Unicode true
Name "PE fixture"
OutFile "launcher.exe"
RequestExecutionLevel user
SilentInstall silent
SetCompressor /SOLID lzma
!include "FileFunc.nsh"

Section
    InitPluginsDir
    SetOutPath "$PLUGINSDIR"
    File "report.exe"
!ifdef WITH_DLL
    File "host.exe"
    File "basic.dll"
!else
    File "basic.exe"
!endif
    ${GetParameters} $0
    StrCmp $0 "" run
    StrCmp $0 "--wait" run
!ifdef WITH_DLL
    StrCmp $0 "--dll-wait" run
!endif
    SetErrorLevel 2
    Quit
run:
    ExecWait '"$PLUGINSDIR\report.exe" $0' $1
    SetErrorLevel $1
SectionEnd
"""


def pack(inputs, name, output):
    bundles.build_reporter(inputs, name)
    script = inputs / "fixture.nsi"
    script.write_text(SCRIPT, encoding="ascii")
    compiler = os.environ.get("MAKENSIS", "makensis.exe")
    cmd = [compiler, "/V2", "/NOCONFIG"]
    if name == "host.exe":
        cmd.append("/DWITH_DLL")
    subprocess.run([*cmd, script.name], cwd=inputs, timeout=60, check=True,
                   creationflags=subprocess.CREATE_NO_WINDOW)
    shutil.copyfile(inputs / "launcher.exe", output)


if __name__ == "__main__":
    bundles.main(HERE, VERSION, pack, arches=checks.host_arches(), machine="0x014c", max_processes=3, report=True)
