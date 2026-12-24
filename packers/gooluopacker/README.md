# GooluoPacker

[Source](https://github.com/Youfysoon/GooluoPacker) · [Tested revision](https://github.com/Youfysoon/GooluoPacker/tree/b5c4897efa0464616997f5507a65af122de7c099/packer)

The Go launcher embeds an application directory and extracts it before starting the selected program. All four fixture markers remain visible in this build.

## Versions and fixtures

| Build | x86 | amd64 | ARM64 |
| --- | --- | --- | --- |
| Unversioned source | [EXE and host with DLL](packed-fixtures/0/fixture-x86-exe/) | [EXE and host with DLL](packed-fixtures/0/fixture-amd64-exe/) | [EXE and host with DLL](packed-fixtures/0/fixture-arm64-exe/) |

All architectures passed normal execution, wait, marker checksums and byte comparison of the extracted fixture. `packed.exe` contains the shared EXE. `bundle.exe` runs the matching host with its DLL.

## Building and packing

Use the linked checkout, Go 1.21 or later (tested with 1.26.12), Python 3, MSVC and the Windows SDK. The [generator](generate.py) creates a disposable build directory per case, sets `config.go` to launch the [reporter](../../tools/bundle_checks.py) with the original arguments, and builds for the fixture architecture. Run with native Python on Windows ARM64 for ARM64 cases or on x64 Windows for x86 and amd64. The reporter records output because the launcher does not inherit console streams. No external compressor is used.

```powershell
$env:GOOLUO_SOURCE = 'C:\src\GooluoPacker'
python packers/gooluopacker/generate.py --output C:/Temp/gooluo
python packers/gooluopacker/generate.py --verify-only
```
