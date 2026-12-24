# Selfextract

[Project](https://github.com/synthesio/selfextract) · [Tested revision](https://github.com/synthesio/selfextract/tree/337a9cebfd86d92fc072f9dd985b6a0e51182a23)

Selfextract uses one Go executable as both archiver and launcher. It extracts a Zstandard-compressed tar archive into a temporary directory, starts the default entry program and forwards the command line.

## Versions and fixtures

| Build | ARM64 |
| --- | --- |
| [Unversioned source](tools/0/bin/) | [EXE and application with DLL](packed-fixtures/0/fixture-arm64-exe/) |

The [generator](generate.py) names the shared EXE (`packed.exe`) or the DLL host (`bundle.exe`) `selfextract_startup.exe` inside the archive. The DLL keeps its name. Both cases passed normal launch, wait, marker checksums and byte comparison of the extracted files on Windows ARM64.

## Building and packing

From the linked checkout on Windows ARM64, run `go build -trimpath -buildvcs=false -ldflags="-s -w" -o selfextract.exe .` with Go 1.27.5. Copy the executable to [the tool directory](tools/0/bin/).

From the collection root use native ARM64 Python, MSVC and the Windows SDK. The generator clears Selfextract's extraction and startup overrides for the test process.

```powershell
python packers/selfextract/generate.py --output C:/Temp/selfextract-cases
python packers/selfextract/generate.py --verify-only
```
