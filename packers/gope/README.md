# GoPE

[Project](https://github.com/ghink/gope) · [v1.0.0](https://github.com/ghink/gope/tree/v1.0.0) · [Build rules](https://github.com/ghink/gope/blob/v1.0.0/Makefile)

GoPE compresses a single executable and builds a Go launcher. The Windows launcher extracts the original EXE into a temporary directory on each run and forwards the command line and console streams.

## Versions and fixtures

| Version | x86 EXE | amd64 EXE | ARM64 EXE | DLL |
| --- | --- | --- | --- | --- |
| [1.0.0](tools/1.0.0/bin/) | [Passed](packed-fixtures/1.0.0/fixture-x86-exe/) | [Passed](packed-fixtures/1.0.0/fixture-amd64-exe/) | [Passed](packed-fixtures/1.0.0/fixture-arm64-exe/) | No library output |

All launchers used Zstandard level 3 without UPX. Normal output, wait, marker checksums and byte comparison of the extracted EXE passed. The packages exceed the small inputs in size and contain no complete marker.

## Building and packing

Use Python 3 and Go 1.26.5 or later on PATH. The included CLI was built on Windows with Go 1.26.12. To rebuild from the tag, follow the Makefile's `GEN_EMBED` step before `go build` so the launcher module template and checksums are embedded. The tested build used `-trimpath` and `-ldflags "-s -w -X gope/internal/meta.Version=1.0.0"`.

With native Python on Windows ARM64 the [generator](generate.py) uses the included amd64 CLI and Go for Windows ARM64 to produce a native ARM64 launcher. On x64 Windows it builds the x86 and amd64 cases. First use may download Go modules. Verification alone does not require Go.

```powershell
python packers/gope/generate.py --output C:/Temp/gope
python packers/gope/generate.py --verify-only
```
