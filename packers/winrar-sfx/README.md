# WinRAR SFX

[Official downloads](https://www.rarlab.com/download.htm) · [WinRAR 7.30 x64](https://www.rarlab.com/rar/winrar-x64-730.exe) · [SFX command line](https://techshelps.github.io/WinRAR/html/HELPGUISFXCmd.htm)

These packages use the WinRAR GUI SFX module to start a native application from a temporary directory. `TempMode` removes the extracted files after the application exits.

## Versions and fixtures

| Build | Source | Launcher | Archive | Inputs |
| --- | --- | --- | --- | --- |
| [7.30](tools/7.30/bin/arm64/) | [RARLAB](https://www.rarlab.com/rar/winrar-arm64-730.exe) | ARM64 | RAR 5 and ZIP | [ARM64](packed-fixtures/7.30/fixture-arm64-exe/) |
| [7.30](tools/7.30/bin/) | [RARLAB](https://www.rarlab.com/rar/winrar-x64-730.exe) | amd64 | RAR 5 and ZIP | [x86](packed-fixtures/7.30/fixture-x86-exe/) · [amd64](packed-fixtures/7.30/fixture-amd64-exe/) |
| [5.91](tools/5.91/bin/) | [RARLAB archive](https://web.archive.org/web/20200812134030id_/https://www.rarlab.com/rar/wrar591.exe) | x86 | RAR 5 | [x86](packed-fixtures/5.91/fixture-x86-exe/) · [amd64](packed-fixtures/5.91/fixture-amd64-exe/) · [ARM64](packed-fixtures/5.91/fixture-arm64-exe/) |
| [5.01](tools/5.01/bin/) | [RARLAB archive](https://web.archive.org/web/20140112185056id_/http://www.rarlab.com/rar/wrar501.exe) | x86 | RAR 4 | [x86](packed-fixtures/5.01/fixture-x86-exe/) · [amd64](packed-fixtures/5.01/fixture-amd64-exe/) · [ARM64](packed-fixtures/5.01/fixture-arm64-exe/) |
| [4.20](tools/4.20/bin/) | [RARLAB archive](https://web.archive.org/web/20130222162253id_/http://rarlab.com/rar/wrar420.exe) | x86 | RAR 4 | [x86](packed-fixtures/4.20/fixture-x86-exe/) · [amd64](packed-fixtures/4.20/fixture-amd64-exe/) · [ARM64](packed-fixtures/4.20/fixture-arm64-exe/) |

The RAR cases use the default archive format of each release. Build 5.01 still generated RAR 4. `packed.exe` contains the stock EXE. `bundle.exe` includes the shared DLL and its host. The 7.30 `zip-` files cover the same inputs in ZIP format. All listed builds passed normal launch, wait and byte-for-byte recovery checks. Use `-sp--wait` to wait inside the EXE or `-sp--dll-wait` to wait inside the DLL in `bundle.exe`.

## Building and packing

Use native Python on Windows x64 for x86 and amd64 inputs, or Windows ARM64 for ARM64 inputs. Builds 4.20 through 5.91 use the x86 `Rar.exe` and `Default.SFX` for all three architectures. On ARM64 the older launchers run under emulation.

For 7.30 use the amd64 `Rar.exe`, `Default.SFX` and `Zip.SFX` on x64. On ARM64 place `Rar.exe`, `DefaultArm64.SFX` and `ZipArm64.SFX` in `tools/7.30/bin/arm64/`. The ARM64 distribution also includes amd64 modules with unsuffixed names. The ZIP cases use Python's `zipfile` to append the deflated files to the selected ZIP module and set the setup commands in the archive comment.

The [generator](generate.py) creates a temporary SFX comment with `TempMode` and `Setup=report.exe`. The [console test host](../../tools/bundle_report.c) records the output and exit status for the [bundle checks](../../tools/README.md#native-application-bundles).

```powershell
python packers/winrar-sfx/generate.py --output C:/Temp/winrar-sfx-cases
python packers/winrar-sfx/generate.py --verify-only
```
