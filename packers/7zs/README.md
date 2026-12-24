# 7zS

[7-Zip 26.06 source](https://github.com/ip7z/7zip/tree/26.06/CPP/7zip/Bundles/SFXSetup) · [7-Zip releases](https://github.com/ip7z/7zip/releases/tag/26.06)

7zS is the official C++ SFXSetup module. It reads a UTF-8 configuration block, extracts a 7z archive to a temporary directory and starts the program named by `RunProgram`. The compact [7zS2](../7zs2/) and extended [7z SFX](../7z-sfx/) modules have separate cases.

## Versions and fixtures

| Version | ARM64 | Module |
| --- | --- | --- |
| [26.06](tools/26.06/bin/) | [EXE and application with DLL](packed-fixtures/26.06/fixture-arm64-exe/) | Local MSVC build from unmodified source |

`packed.exe` runs the shared EXE. `bundle.exe` runs a host with the shared DLL as a dependency. Both passed normal execution, wait, marker checksums and byte-for-byte recovery on Windows ARM64.

## Building and packing

From `CPP/7zip/Bundles/SFXSetup` in the 26.06 source tree, run the following in an x64-hosted MSVC prompt targeting ARM64. Copy `host64/7zS.sfx` to [the module directory](tools/26.06/bin/) as `7zS-arm64.sfx`.

```powershell
nmake /nologo PLATFORM=arm64 NO_ASM=1 O=host64 MP_NPROC=3
```

From the collection root, use native ARM64 Python, MSVC and the Windows SDK. The [generator](generate.py) uses the shared [7zr.exe](../7z-sfx/tools/1.5.2712/bin/7zr.exe) for LZMA2 compression and the [reporter](../../tools/bundle_report.c) to capture the console output.

```powershell
python packers/7zs/generate.py --output C:/Temp/7zs-cases
python packers/7zs/generate.py --verify-only
```
