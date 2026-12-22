# WinRAR SFX

[Official downloads](https://www.rarlab.com/download.htm) · [WinRAR 7.30 x64](https://www.rarlab.com/rar/winrar-x64-730.exe) · [SFX command line](https://techshelps.github.io/WinRAR/html/HELPGUISFXCmd.htm)

These packages use the WinRAR GUI SFX module to start a native application from a temporary directory. `TempMode` removes the extracted files after the application exits.

## Versions and fixtures

| Build | x86 payload | amd64 payload | DLL support |
| --- | --- | --- | --- |
| [7.30](tools/7.30/bin/) | [EXE and application](packed-fixtures/7.30/fixture-x86-exe/) | [EXE and application](packed-fixtures/7.30/fixture-amd64-exe/) | As an application dependency |

The wrapper is amd64. `packed.exe` contains the stock EXE. `bundle.exe` includes the shared DLL and its host. All four passed normal launch, wait and byte-for-byte recovery checks. Use `-sp--wait` to wait inside the EXE or `-sp--dll-wait` to wait inside the DLL in `bundle.exe`.

## Building and packing

Extract `Rar.exe` and `Default.SFX` from the official Windows distribution. The [generator](generate.py) creates a temporary SFX comment with `TempMode` and `Setup=report.exe`. The [console test host](../../tools/bundle_report.c) records the output and exit status for the [bundle checks](../../tools/README.md#native-application-bundles).

```powershell
python packers/winrar-sfx/generate.py --output C:/Temp/winrar-sfx-cases
python packers/winrar-sfx/generate.py --verify-only
```
