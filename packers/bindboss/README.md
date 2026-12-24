# Bindboss

[Project](https://github.com/grug-group420/Bindboss) · [Tested revision](https://github.com/grug-group420/Bindboss/tree/434ddc54feb4d2c70ca17cef7d586393189eb950)

Bindboss builds a Go launcher for the selected target and appends a gzip-compressed tar archive with a configuration file. These cases use temporary extraction and run the selected EXE with the caller's arguments.

## Versions and fixtures

| Build | x86 | amd64 | ARM64 |
| --- | --- | --- | --- |
| [Unversioned source](tools/0/bin/) | [EXE and application](packed-fixtures/0/fixture-x86-exe/) | [EXE and application](packed-fixtures/0/fixture-amd64-exe/) | [EXE and application](packed-fixtures/0/fixture-arm64-exe/) |

`packed.exe` contains the shared EXE. `bundle.exe` contains the DLL and its host. Both passed normal execution, wait, marker checksums and byte comparison of the extracted files on all three architectures.

## Building and packing

Use the linked checkout with Go on PATH (tested with 1.27.5). To rebuild the CLI, run `go build -trimpath -buildvcs=false -ldflags="-s -w" -o bindboss.exe .` in the checkout. The [tool directory](tools/0/bin/) holds `bindboss-amd64.exe` for Windows x64 and `bindboss.exe` for ARM64.

The [generator](generate.py) invokes `pack` from the checkout because Bindboss compiles `./stub` per package. Set `$env:BINDBOSS_SOURCE = 'C:\src\Bindboss'` before generation. The Windows Go targets are `386`, `amd64` and `arm64`. Verification alone does not require the checkout or Go.

Use native 64-bit Python on Windows x64 for x86 and amd64, or on Windows ARM64 for ARM64. Generation also needs MSVC and the Windows SDK.

```powershell
python packers/bindboss/generate.py --output C:/Temp/bindboss-cases
python packers/bindboss/generate.py --verify-only
```
