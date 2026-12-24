# Bindboss

[Project](https://github.com/grug-group420/Bindboss) · [Tested revision](https://github.com/grug-group420/Bindboss/tree/434ddc54feb4d2c70ca17cef7d586393189eb950)

Bindboss builds a Go launcher for the selected target and appends a gzip-compressed tar archive with a configuration file. These cases use temporary extraction and run the selected EXE with the caller's arguments.

## Versions and fixtures

| Build | ARM64 |
| --- | --- |
| [Unversioned source](tools/0/bin/) | [EXE and application with DLL](packed-fixtures/0/fixture-arm64-exe/) |

`packed.exe` contains the shared EXE. `bundle.exe` contains the DLL and its host. Both passed normal execution, wait, marker checksums and byte comparison of the extracted files on Windows ARM64.

## Building and packing

Use the linked checkout and Go on PATH (tested with Go 1.27.5). To rebuild the CLI, run `go build -trimpath -buildvcs=false -ldflags="-s -w" -o bindboss.exe .` from the source root and copy it to [the tool directory](tools/0/bin/).

The [generator](generate.py) invokes `pack` from the checkout because Bindboss compiles `./stub` for each package. It selects `windows/arm64` and an explicit relative entry path. From the collection root use native ARM64 Python, MSVC and the Windows SDK. Verification alone does not need the checkout or Go.

```powershell
$env:BINDBOSS_SOURCE = 'C:\src\Bindboss'
python packers/bindboss/generate.py --output C:/Temp/bindboss-cases
python packers/bindboss/generate.py --verify-only
```
