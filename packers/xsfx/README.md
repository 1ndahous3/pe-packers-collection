# xsfx

[Source and file format](https://github.com/ratushnyi-labs/xsfx) · [Release](https://github.com/ratushnyi-labs/xsfx/releases/tag/v0.2.0) · [Windows x64 ZIP](https://github.com/ratushnyi-labs/xsfx/releases/download/v0.2.0/xsfx-x86_64-pc-windows-msvc.zip)

xsfx appends an XZ stream with the original executable to a platform-specific launcher. The Windows amd64 launcher in this release carries UPX section names and a UPX signature.

## Versions and fixtures

| Build | x86 EXE | amd64 EXE | x86 / amd64 DLL |
| --- | --- | --- | --- |
| [0.2.0](tools/0.2.0/bin/) | amd64 wrapper reports `SFX stub error` | [Passed](packed-fixtures/0.2.0/fixture-amd64-exe/) | Both outputs are amd64 EXEs |

Both EXE inputs can be recovered byte for byte from the XZ stream. Only the amd64 case also passed normal launch, `--wait` and marker checksums. No complete marker is visible in the packed file.

## Windows ARM64

On Windows ARM64 build 22631 the [native fixture](../../fixtures/bin/arm64/basic.exe) passed. The x64 CLI targeting `aarch64-pc-windows-msvc` produced an ARM64 EXE whose XZ payload matched the original byte for byte. The launcher returned 1 with `SFX stub error` before any fixture output.

The [release workflow](https://github.com/ratushnyi-labs/xsfx/blob/v0.2.0/.github/workflows/release.yml#L188-L233) packs the CLI itself. With no arguments on the same host, the official x64 CLI printed usage while the [ARM64 CLI](https://github.com/ratushnyi-labs/xsfx/releases/download/v0.2.0/xsfx-aarch64-pc-windows-msvc.zip) reproduced the error. Both returned 1. Both ZIP hashes matched the release metadata. The ARM64 CLI's XZ stream decoded completely and both PE headers reported ARM64.

The failure reproduces independently of the fixture. The [launcher](https://github.com/ratushnyi-labs/xsfx/blob/v0.2.0/src/bin/stub.rs#L10-L14) reports the same message for all startup errors. The exact cause remains unconfirmed. No ARM64 output is retained.

## Building and packing

Extract the Windows x64 release and pass the input and output filenames to the CLI. The [generator](generate.py) uses the default Windows x64 target. It reads the compressed length from the footer and checks the XZ payload against the original before testing execution.

```powershell
python packers/xsfx/generate.py --output C:/Temp/xsfx-cases
python packers/xsfx/generate.py --verify-only
```
