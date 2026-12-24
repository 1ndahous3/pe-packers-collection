# Shared Tools

Reusable PE analysis utilities and collection checks:

- [check_links.py](check_links.py) — check local Markdown links and heading anchors. Run `python tools/check_links.py`; external URLs are skipped.
- [compare_pe.py](compare_pe.py) — compare PE headers, sections, imports, exports and relocations. Usage is in its docstring and `--help`.
- [fixture_checks.py](fixture_checks.py) — shared manifest, execution, wait, marker and publication checks for packer generators. Successful runs also require a [clean Windows event check](../fixtures/README.md#checking-dll-unload).
- [win_gui.py](win_gui.py) — bounded Win32 messages and PID-owned window enumeration used by packer GUI drivers.

Baseline build and verification helpers live in [fixtures/scripts](../fixtures/scripts); packer-specific helpers stay in their packer directories. Document each utility's dependencies, arguments and examples in its docstring and `--help`.

Run the [event check](../fixtures/tests/test_application_errors.py) and [fixture matrix tests](../fixtures/tests/test_fixture_matrix.py) with `python -B -m unittest discover -s fixtures/tests` on Windows.

## Native fixture matrix

Run [fixture_matrix.py](fixture_matrix.py) from the collection root. It reads the outer PE machine without executing files. Columns identify the shared inputs. Cells show the outer architecture and an optional file count. A dash means no retained file. Check the packer README for test results. [CLR inputs](../fixtures/clr/) are separate.

```powershell
python tools/fixture_matrix.py --gaps --variants
python tools/fixture_matrix.py winrar-sfx 7zs
```

`--gaps` compares filenames within one version and input kind before grouping them. It only lists profiles present on at least one architecture. Different filenames can represent deliberately different settings.

## Native application bundles

[bundle_checks.py](bundle_checks.py) supports packer-specific generators on Windows x64 and native ARM64. The default `main()` matrix follows `fixture_checks.host_arches()`. Native Python on x64 checks x86 and amd64, and native Python on ARM64 checks ARM64. Specify `arches` explicitly for a narrower release. Generation uses Python 3, Visual Studio with matching MSVC tools and a Windows 10 or later SDK. Verification uses Python and built-in Windows tools. Run the commands in each packer's README.

Each architecture has a stock EXE and an additional host built from the [DLL control](../packers/pebundle/bundle/dynamic.c) and the shared EXE sources. The control must fail without `basic.dll` and print both success lines with the DLL. The generator tests fresh output copies in temporary profiles, checks `--wait` and `--dll-wait`, and compares extracted inputs to the originals. [ExeWrap](../packers/exewrap/) checks instead that no extracted input appears in the test directory during the wait. Verification checks runtime behavior without rebuilding the host. For bundles that extract files, it also compares the stock EXE and DLL bytes and checks the host architecture.

Launchers that discard standard output use a [console test host](bundle_report.c) to record the fixture output and exit status in the private test directory. For detached launchers such as [Touchify SFX](../packers/touchify-sfx/), wait checks also verify that the host keeps the file open for writing.

A short-lived reporter can finish before Windows Terminal connects. After a successful normal run, [the window check](check_report_window.ps1) uses Windows PowerShell to log and close a single-tab, single-pane Terminal window only if its title and English error message identify the current run's reporter and `0x800700E8`. The title must contain the full path even if the message uses `.\report.exe`. The check confirms that the Win32 window handle is gone and warns if the window persists. Other windows and Terminal settings are left alone.
