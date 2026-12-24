# 7zS

[7-Zip 26.06 source](https://github.com/ip7z/7zip/tree/26.06/CPP/7zip/Bundles/SFXSetup) · [7-Zip releases](https://github.com/ip7z/7zip/releases/tag/26.06)

7zS is the official C++ SFXSetup module. It reads a UTF-8 configuration block, extracts a 7z archive to a temporary directory and starts the program named by `RunProgram`. The compact [7zS2](../7zs2/) and extended [7z SFX](../7z-sfx/) modules have separate cases.

## Versions and fixtures

| Build | x86 | amd64 | ARM64 |
| --- | --- | --- | --- |
| [26.06](tools/26.06/bin/) | [EXE and application](packed-fixtures/26.06/fixture-x86-exe/) | [EXE and application](packed-fixtures/26.06/fixture-amd64-exe/) | [EXE and application](packed-fixtures/26.06/fixture-arm64-exe/) |

`packed.exe` runs the shared EXE. `bundle.exe` runs a host with the shared DLL as a dependency. Both passed normal execution, wait, marker checksums and byte-for-byte recovery on all three architectures.

## Building and packing

Build in `CPP/7zip/Bundles/SFXSetup` from the unmodified 26.06 source tree. Use an x64-hosted MSVC prompt targeting `x86`, `x64` or `arm64` and set `PLATFORM` accordingly. Use a separate output directory per architecture. On x86 only, set `$env:LINK = '/MANIFEST:EMBED'` for the build. Without the standard user manifest the x86 package requested elevation (Windows error 740).

```powershell
nmake /nologo PLATFORM=x64 NO_ASM=1 O=out-amd64 MP_NPROC=4
```

Copy `7zS.sfx` to [the tool directory](tools/26.06/bin/) as `7zS-x86.sfx`, `7zS-amd64.sfx` or `7zS-arm64.sfx`. The [generator](generate.py) uses the shared [7zr.exe](../7z-sfx/tools/1.5.2712/bin/7zr.exe) for LZMA2 compression and the [reporter](../../tools/bundle_report.c) for console output.

Use native 64-bit Python on Windows x64 for x86 and amd64, or on Windows ARM64 for ARM64. Generation also needs MSVC and the Windows SDK.

```powershell
python packers/7zs/generate.py --output C:/Temp/7zs-cases
python packers/7zs/generate.py --verify-only
```
