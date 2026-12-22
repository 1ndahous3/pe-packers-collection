# WinRAR SFX

[Official downloads](https://www.rarlab.com/download.htm) · [WinRAR 7.30 x64](https://www.rarlab.com/rar/winrar-x64-730.exe) · [SFX command line](https://techshelps.github.io/WinRAR/html/HELPGUISFXCmd.htm)

These packages use the WinRAR GUI SFX module to start a native application from a temporary directory. `TempMode` removes the extracted files after the application exits.

## Versions and fixtures

| Build | Source | Launcher | Archive | Inputs |
| --- | --- | --- | --- | --- |
| [7.30](tools/7.30/bin/) | [RARLAB](https://www.rarlab.com/rar/winrar-x64-730.exe) | amd64 | RAR 5 | [x86](packed-fixtures/7.30/fixture-x86-exe/) · [amd64](packed-fixtures/7.30/fixture-amd64-exe/) |
| [5.91](tools/5.91/bin/) | [RARLAB archive](https://web.archive.org/web/20200812134030id_/https://www.rarlab.com/rar/wrar591.exe) | x86 | RAR 5 | [x86](packed-fixtures/5.91/fixture-x86-exe/) · [amd64](packed-fixtures/5.91/fixture-amd64-exe/) |
| [5.01](tools/5.01/bin/) | [RARLAB archive](https://web.archive.org/web/20140112185056id_/http://www.rarlab.com/rar/wrar501.exe) | x86 | RAR 4 | [x86](packed-fixtures/5.01/fixture-x86-exe/) · [amd64](packed-fixtures/5.01/fixture-amd64-exe/) |
| [4.20](tools/4.20/bin/) | [RARLAB archive](https://web.archive.org/web/20130222162253id_/http://rarlab.com/rar/wrar420.exe) | x86 | RAR 4 | [x86](packed-fixtures/4.20/fixture-x86-exe/) · [amd64](packed-fixtures/4.20/fixture-amd64-exe/) |

The archive column records the actual format produced with the default settings. Build 5.01 still generated RAR 4. `packed.exe` contains the stock EXE. `bundle.exe` includes the shared DLL and its host. All listed builds passed normal launch, wait and byte-for-byte recovery checks. Use `-sp--wait` to wait inside the EXE or `-sp--dll-wait` to wait inside the DLL in `bundle.exe`.

## Building and packing

Extract `Rar.exe` and `Default.SFX` from the official Windows distribution. The [generator](generate.py) creates a temporary SFX comment with `TempMode` and `Setup=report.exe`. The [console test host](../../tools/bundle_report.c) records the output and exit status for the [bundle checks](../../tools/README.md#native-application-bundles).

```powershell
python packers/winrar-sfx/generate.py --output C:/Temp/winrar-sfx-cases
python packers/winrar-sfx/generate.py --verify-only
```
