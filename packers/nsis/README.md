# NSIS

[Project](https://nsis.sourceforge.io/) · [Scripting reference](https://nsis.sourceforge.io/Docs/Chapter4.html) · [Electron Builder distribution](https://github.com/electron-userland/electron-builder-binaries/releases/download/nsis-3.0.5.0/nsis-3.0.5.0.7z)

This portable launcher uses NSIS to bundle an existing native application. It runs the fixture in a temporary directory with user privileges. It creates no permanent installation, registry entries or shortcuts.

## Versions and fixtures

| Distribution | x86 input | amd64 input | ARM64 input |
| --- | --- | --- | --- |
| 3.0.5.0 (compiler v3.05) | [EXE and application](packed-fixtures/3.0.5.0/fixture-x86-exe/) | [EXE and application](packed-fixtures/3.0.5.0/fixture-amd64-exe/) | [EXE and application](packed-fixtures/3.0.5.0/fixture-arm64-exe/) |

The Unicode x86 module uses solid LZMA for all three input architectures. `packed.exe` contains the shared EXE. `bundle.exe` contains the matching host and DLL. All cases passed normal output, wait, marker checksums and byte comparison of the extracted inputs. No complete marker was visible in the launchers.

## Building and packing

Extract the linked compiler distribution, including its stubs and headers. The [generator](generate.py) uses Python 3, MSVC and the Windows SDK. Its embedded NSIS script runs the [reporter](../../tools/bundle_report.c) and accepts only the fixture modes. Verification alone does not require the compiler.

Use native 64-bit Python on Windows ARM64 for ARM64 inputs and Windows x64 for x86 and amd64.

```powershell
$env:MAKENSIS = 'C:\Tools\NSIS\Bin\makensis.exe'
python packers/nsis/generate.py --output C:/Temp/nsis
python packers/nsis/generate.py --verify-only
```
