# xsfx

[Source and file format](https://github.com/ratushnyi-labs/xsfx) · [Release](https://github.com/ratushnyi-labs/xsfx/releases/tag/v0.2.0) · [Windows x64 ZIP](https://github.com/ratushnyi-labs/xsfx/releases/download/v0.2.0/xsfx-x86_64-pc-windows-msvc.zip)

xsfx appends an XZ stream with the original executable to a platform-specific launcher. The Windows amd64 launcher in this release carries UPX section names and a UPX signature.

## Versions and fixtures

| Build | x86 EXE | amd64 EXE | x86 / amd64 DLL |
| --- | --- | --- | --- |
| [0.2.0](tools/0.2.0/bin/) | amd64 wrapper reports `SFX stub error` | [Passed](packed-fixtures/0.2.0/fixture-amd64-exe/) | Both outputs are amd64 EXEs |

Both EXE inputs can be recovered byte for byte from the XZ stream. Only the amd64 case also passed normal launch, `--wait` and marker checksums. No complete marker is visible in the packed file.

## Windows ARM64

The x64 CLI targeting `aarch64-pc-windows-msvc` produced an ARM64 EXE. Its XZ payload matched the [original](../../fixtures/bin/arm64/basic.exe) byte for byte. On Windows ARM64 build 22631 the launcher returned 1 with `SFX stub error` before the fixture printed anything. The [native ARM64 CLI](https://github.com/ratushnyi-labs/xsfx/releases/download/v0.2.0/xsfx-aarch64-pc-windows-msvc.zip) itself failed with the same error before packing. Neither run yielded a working case.

## Building and packing

Extract the Windows x64 release and pass the input and output filenames to the CLI. The [generator](generate.py) uses the default Windows x64 target. It reads the compressed length from the footer and checks the XZ payload against the original before testing execution.

```powershell
python packers/xsfx/generate.py --output C:/Temp/xsfx-cases
python packers/xsfx/generate.py --verify-only
```
