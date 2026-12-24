# Make SFX

[Official download](https://www.revocue.com/download/makesfx.exe) · [Vendor](https://www.revocue.com/en/make-sfx/index.php) · [3.3.27.67 at SAC](https://www.sac.sk/download/pack/makesfx.exe)

Make SFX packages an application directory and runs an entry program after extraction. Both versions use an x86 launcher, including for amd64 and ARM64 applications.

## Versions and fixtures

| Build | x86 inputs | amd64 inputs | ARM64 inputs | File contents |
| --- | --- | --- | --- | --- |
| [5.6.54.164](tools/5.6.54.164/bin/) | [EXE and application](packed-fixtures/5.6.54.164/fixture-x86-exe/) | [EXE and application](packed-fixtures/5.6.54.164/fixture-amd64-exe/) | [EXE and application](packed-fixtures/5.6.54.164/fixture-arm64-exe/) | No complete marker visible |
| [3.3.27.67](tools/3.3.27.67/bin/) | [EXE and application](packed-fixtures/3.3.27.67/fixture-x86-exe/) | [EXE and application](packed-fixtures/3.3.27.67/fixture-amd64-exe/) | [EXE and application](packed-fixtures/3.3.27.67/fixture-arm64-exe/) | All markers visible. Each `packed.exe` contains the complete input EXE. |

`packed.exe` runs the shared EXE. `bundle.exe` runs the matching host with its DLL. Both passed normal execution, wait modes, marker checksums and byte comparison of the extracted inputs.

## Building and packing

Use the standalone `makesfx.exe` from each download. The [generator](generate.py) builds a [reporter](../../tools/bundle_report.c) for the application directory, selects it as the entry point and uses temporary extraction. The older CLI takes the entry name before the output path. The newer one takes the output first and the full entry path last.

Run with Python 3, MSVC and the Windows SDK.

Use native 64-bit Python on Windows ARM64 for ARM64 inputs and Windows x64 for x86 and amd64.

```powershell
python packers/makesfx/generate.py --output C:/Temp/makesfx
python packers/makesfx/generate.py --verify-only
```
