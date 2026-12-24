# Selfextract

[Project](https://github.com/synthesio/selfextract) · [Tested revision](https://github.com/synthesio/selfextract/tree/337a9cebfd86d92fc072f9dd985b6a0e51182a23)

Selfextract uses one Go executable as both archiver and launcher. It extracts a Zstandard-compressed tar archive into a temporary directory, starts the default entry program and forwards the command line.

## Versions and fixtures

| Build | x86 | amd64 | ARM64 |
| --- | --- | --- | --- |
| [Unversioned source](tools/0/bin/) | [EXE and application](packed-fixtures/0/fixture-x86-exe/) | [EXE and application](packed-fixtures/0/fixture-amd64-exe/) | [EXE and application](packed-fixtures/0/fixture-arm64-exe/) |

The [generator](generate.py) names the shared EXE (`packed.exe`) or the DLL host (`bundle.exe`) `selfextract_startup.exe` inside the archive. The DLL keeps its name. Both cases passed normal launch, wait, marker checksums and byte comparison of the extracted files on all three architectures.

## Building and packing

Build from the linked checkout with Go 1.27.5. Set `$env:GOARCH` to `386`, `amd64` or `arm64` and run `go build -trimpath -buildvcs=false -ldflags="-s -w" -o selfextract.exe .`. Store the results as `selfextract-x86.exe`, `selfextract-amd64.exe` and `selfextract.exe` respectively in [the tool directory](tools/0/bin/).

Use native 64-bit Python on Windows x64 for x86 and amd64, or on Windows ARM64 for ARM64. Generation also needs MSVC and the Windows SDK. The generator clears Selfextract's extraction and startup overrides for the test process.

```powershell
python packers/selfextract/generate.py --output C:/Temp/selfextract-cases
python packers/selfextract/generate.py --verify-only
```
