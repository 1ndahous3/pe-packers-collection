# Shared Tools

Reusable PE analysis utilities and collection checks:

- [check_links.py](check_links.py) — check local Markdown links and heading anchors. Run `python tools/check_links.py`; external URLs are skipped.
- [compare_pe.py](compare_pe.py) — compare PE headers, sections, imports, exports and relocations. Usage is in its docstring and `--help`.
- [fixture_checks.py](fixture_checks.py) — shared manifest, execution, wait, marker and publication checks for packer generators. Successful runs also require a [clean Windows event check](../fixtures/README.md#checking-dll-unload).
- [win_gui.py](win_gui.py) — bounded Win32 messages and PID-owned window enumeration used by packer GUI drivers.

Baseline build and verification helpers live in [fixtures/scripts](../fixtures/scripts); packer-specific helpers stay in their packer directories. Document each utility's dependencies, arguments and examples in its docstring and `--help`.

Run the [event check tests](../fixtures/tests/test_application_errors.py) with `python -B -m unittest discover -s fixtures/tests` on Windows.

## Native application bundles

[bundle_checks.py](bundle_checks.py) supports packer-specific generators on Windows x64. Generation uses Python 3, Visual Studio with MSVC x86/x64 tools and a Windows 10 or later SDK. Verification of retained outputs only needs Python. Run the commands in each packer's README.

Each architecture has a stock EXE and an additional host built from the [DLL control](../packers/pebundle/bundle/dynamic.c) and the shared EXE sources. The control must fail without `basic.dll` and print both success lines with the DLL. The generator tests fresh output copies in temporary profiles, checks `--wait` and `--dll-wait`, and compares extracted inputs to the originals. [ExeWrap](../packers/exewrap/) checks instead that no extracted input appears in the test directory during the wait. Verification checks runtime behavior without rebuilding the host. For bundles that extract files, it also compares the stock EXE and DLL bytes and checks the host architecture.

[Console test host](bundle_report.c) is used by [File Bundler](../packers/file-bundler/), [Touchify SFX](../packers/touchify-sfx/), [7z SFX](../packers/7z-sfx/) and [WinRAR SFX](../packers/winrar-sfx/). Their launchers do not pass through the fixture output. The host captures the original fixture output and reports successful completion to a private file. The detached Touchify launcher exits early, so wait checks also verify that the host keeps the file open for writing.
