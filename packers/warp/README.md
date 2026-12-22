# Warp

[Repository](https://github.com/dgiagio/warp) · [Windows CLI](https://github.com/dgiagio/warp/releases/download/v0.3.0/windows-x64.warp-packer.exe) · [Tagged source](https://github.com/dgiagio/warp/tree/v0.3.0)

Warp compresses a directory and embeds it in a runner. On Windows the runner extracts into the local application data cache and starts the selected executable.

## Versions and fixtures

| Build | x86 payload | amd64 payload | DLL as main program |
| --- | --- | --- | --- |
| [0.3.0](tools/0.3.0/bin/) | [Both EXEs pass](packed-fixtures/0.3.0/fixture-x86-exe/) | [Both EXEs pass](packed-fixtures/0.3.0/fixture-amd64-exe/) | Both wrappers fail with Windows error 193 |

All wrappers are amd64. The directory identifies the input architecture. `packed.exe` contains the stock EXE. `bundle.exe` loads the bundled DLL and exercises its exports. Both pass normal and wait checks in fresh profiles. Extracted inputs match byte for byte and no complete marker is visible in the wrappers.

## Building and packing

The [generator](generate.py) uses `windows-x64` for both inputs. See the [shared bundle checks](../../tools/README.md) for build prerequisites and verification.

```powershell
python packers/warp/generate.py --output C:/Temp/warp-cases
python packers/warp/generate.py --verify-only
```
