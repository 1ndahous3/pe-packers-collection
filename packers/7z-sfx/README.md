# 7z SFX (Oleg Scherbakov) and 7zSD-SFX-Next

[Project](https://github.com/OlegScherbakov/7zSFX) · [Downloads](https://olegscherbakov.github.io/7zSFX/download.html) · [Module archive](https://olegscherbakov.github.io/7zSFX/files/7zsd_extra_150_2712.7z) · [LZMA SDK](https://github.com/ip7z/7zip/releases/download/26.06/lzma2606.7z) · [7zSD-SFX-Next](https://github.com/CryptoNickSoft/7zSD-SFX-Next) · [Next modules](https://github.com/CryptoNickSoft/7zSD-SFX-Next/releases/download/v1.9.0.4111/7zSD-SFX-Next-1.9.0.4111-en.7z)

Each of these related 7-Zip SFX modules packages a Windows application as a native launcher, a UTF-8 configuration block and a 7z archive. The launcher extracts the application into a temporary directory and forwards its arguments.

## Versions and fixtures

| Module build | x86 | amd64 | ARM64 |
| --- | --- | --- | --- |
| [1.5 build 2712](tools/1.5.2712/bin/) | [EXE and application](packed-fixtures/1.5.2712/fixture-x86-exe/) | [EXE and application](packed-fixtures/1.5.2712/fixture-amd64-exe/) | [EXE and application](packed-fixtures/1.5.2712/fixture-arm64-exe/) |
| [Next 1.9.0.4111](tools/1.9.0.4111/bin/) | [EXE and application](packed-fixtures/1.9.0.4111/fixture-x86-exe/) | [EXE and application](packed-fixtures/1.9.0.4111/fixture-amd64-exe/) | [EXE and application](packed-fixtures/1.9.0.4111/fixture-arm64-exe/) |

For ARM64 inputs, 1.5 uses the stock amd64 launcher under emulation and Next uses the native ARM64 port. The x86 and amd64 inputs use matching modules. `packed.exe` includes the shared EXE. `bundle.exe` includes the DLL and dependency host. Both cases passed normal execution, wait, marker checksums and byte-for-byte recovery.

The [stock 7zSD module](https://github.com/ip7z/7zip/tree/26.06/CPP/7zip/Bundles/SFXSetup) in LZMA SDK 26.06 is a different launcher. Its x86 test package requested elevation (Windows error 740), so it is excluded. The [official C++ 7zS](../7zs/) and [compact C 7zS2](../7zs2/) modules have separate cases.

## Building and packing

Use the x86 and x64 LZMA2 modules from each linked release. Both versions share `7zr.exe` from LZMA SDK 26.06 in the 1.5.2712 directory. The [generator](generate.py) creates the archive and configures `RunProgram` to start the [console test host](../../tools/bundle_report.c). This preserves the fixture output for the [bundle checks](../../tools/README.md#native-application-bundles) despite the GUI launcher's separate console.

The ARM64 module is a local port of [Next 1.9.0.4111](https://github.com/CryptoNickSoft/7zSD-SFX-Next/tree/v1.9.0.4111). The [build helper](build_arm64.py) adapts a temporary source copy for ARM64, uses the SDK C implementations and accepts unqualified commands. To rebuild with x64-hosted MSVC targeting ARM64, point the helper at the extracted source tree and choose a new output file.

```powershell
python packers/7z-sfx/build_arm64.py C:/Temp/7zSD-SFX-Next-1.9.0.4111 C:/Temp/7zsd_LZMA2_arm64.sfx
```

Native ARM64 Python checks both versions and selects the [local Next module](tools/1.9.0.4111/bin/7zsd_LZMA2_arm64.sfx). For both ARM64 profiles the generator sets `-mf=off` because the default `ARM64 LZMA2` filter chain produced `7-Zip: Unsupported method`. Plain LZMA2 worked. On Windows x64 the generator checks both releases for x86 and amd64.

```powershell
python packers/7z-sfx/generate.py --output C:/Temp/7z-sfx-cases
python packers/7z-sfx/generate.py --verify-only
```
