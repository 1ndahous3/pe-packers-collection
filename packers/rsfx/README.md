# rSFX

[Source](https://github.com/sekzerd/rSFX) · [Release](https://github.com/sekzerd/rSFX/releases/tag/v0.1.3) · [Windows ZIP](https://github.com/sekzerd/rSFX/releases/download/v0.1.3/rSFX-v0.1.3-win64.zip) · [0.1.0 download](https://github.com/sekzerd/rSFX/releases/download/v0.1.0/rSFX-v0.1.0-win64.zip)

rSFX packages a native application directory in a single amd64 executable. These cases use the console launcher and `staticfile` mode, which extracts the application under `%TEMP%`.

## Versions and fixtures

| Release | x86 payload | amd64 payload | ARM64 payload | DLL as main program |
| --- | --- | --- | --- | --- |
| [0.1.0](tools/0.1.0/bin/) | [Stock and bundled EXEs](packed-fixtures/0.1.0/fixture-x86-exe/) | [Stock and bundled EXEs](packed-fixtures/0.1.0/fixture-amd64-exe/) | [Stock and bundled EXEs](packed-fixtures/0.1.0/fixture-arm64-exe/) | Not tested as the main program |
| [0.1.3](tools/0.1.3/bin/) | [Stock and bundled EXEs](packed-fixtures/0.1.3/fixture-x86-exe/) | [Stock and bundled EXEs](packed-fixtures/0.1.3/fixture-amd64-exe/) | [Stock and bundled EXEs](packed-fixtures/0.1.3/fixture-arm64-exe/) | x86 and amd64 fail with Windows error 193 |

The packer and launcher in 0.1.3 report `0.1.2`. Each `packed.exe` contains the stock EXE. Each `bundle.exe` also exercises the original DLL. All retained packages passed normal launch, wait and byte-for-byte recovery checks.

## Building and packing

The generator covers both releases. The amd64 launcher runs under emulation on Windows ARM64 and starts the extracted ARM64 application.

Keep `rsfx-tool.exe` and `rsfx.exe` together. The [generator](generate.py) creates a temporary INI with the entry filename, `mode = staticfile` and `console = true`. The [bundle checks](../../tools/README.md#native-application-bundles) pass `-q` to omit the launcher's banner and compare the fixture's exact output.

Use native 64-bit Python on Windows ARM64 for ARM64 inputs and Windows x64 for x86 and amd64. Direct DLL launch was not tested on ARM64.

```powershell
python packers/rsfx/generate.py --output C:/Temp/rsfx-cases
python packers/rsfx/generate.py --verify-only
```
