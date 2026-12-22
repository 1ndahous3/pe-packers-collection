# xsfx

[Source and file format](https://github.com/ratushnyi-labs/xsfx) · [Release](https://github.com/ratushnyi-labs/xsfx/releases/tag/v0.2.0) · [Windows x64 ZIP](https://github.com/ratushnyi-labs/xsfx/releases/download/v0.2.0/xsfx-x86_64-pc-windows-msvc.zip)

xsfx appends an XZ stream with the original executable to a platform-specific launcher. The Windows amd64 launcher in this release carries UPX section names and a UPX signature.

## Versions and fixtures

| Build | x86 EXE | amd64 EXE | x86 / amd64 DLL |
| --- | --- | --- | --- |
| [0.2.0](tools/0.2.0/bin/) | amd64 wrapper reports `SFX stub error` | [Passed](packed-fixtures/0.2.0/fixture-amd64-exe/) | Both outputs are amd64 EXEs |

Both EXE inputs can be recovered byte for byte from the XZ stream. Only the amd64 case also passed normal launch, `--wait` and marker checksums. No complete marker is visible in the packed file.

## Building and packing

Extract the Windows x64 release and pass the input and output filenames to the CLI. The [generator](generate.py) uses the default Windows x64 target. It reads the compressed length from the footer and checks the XZ payload against the original before testing execution.

```powershell
python packers/xsfx/generate.py --output C:/Temp/xsfx-cases
python packers/xsfx/generate.py --verify-only
```
