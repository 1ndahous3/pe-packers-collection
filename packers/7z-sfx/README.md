# 7z SFX (Oleg Scherbakov) and 7zSD-SFX-Next

[Project](https://github.com/OlegScherbakov/7zSFX) · [Downloads](https://olegscherbakov.github.io/7zSFX/download.html) · [Module archive](https://olegscherbakov.github.io/7zSFX/files/7zsd_extra_150_2712.7z) · [LZMA SDK](https://github.com/ip7z/7zip/releases/download/26.06/lzma2606.7z) · [7zSD-SFX-Next](https://github.com/CryptoNickSoft/7zSD-SFX-Next) · [Next modules](https://github.com/CryptoNickSoft/7zSD-SFX-Next/releases/download/v1.9.0.4111/7zSD-SFX-Next-1.9.0.4111-en.7z)

Each of these related 7-Zip SFX modules packages a Windows application as a native launcher, a UTF-8 configuration block and a 7z archive. The launcher extracts the application into a temporary directory and forwards its arguments.

## Versions and fixtures

| Module build | x86 | amd64 | DLL support |
| --- | --- | --- | --- |
| [1.5 build 2712](tools/1.5.2712/bin/) | [EXE and application](packed-fixtures/1.5.2712/fixture-x86-exe/) | [EXE and application](packed-fixtures/1.5.2712/fixture-amd64-exe/) | As an application dependency |
| [Next 1.9.0.4111](tools/1.9.0.4111/bin/) | [EXE and application](packed-fixtures/1.9.0.4111/fixture-x86-exe/) | [EXE and application](packed-fixtures/1.9.0.4111/fixture-amd64-exe/) | As an application dependency |

Each architecture uses its matching LZMA2 module. `packed.exe` includes the shared EXE. `bundle.exe` includes the DLL and dependency host. Both cases passed normal execution, wait and byte-for-byte recovery.

The [stock 7zSD module](https://github.com/ip7z/7zip/tree/26.06/CPP/7zip/Bundles/SFXSetup) in LZMA SDK 26.06 is a different launcher. Its x86 test package requested elevation (Windows error 740), so it is excluded. The [compact 7zS2 modules](../7zs2/) have separate cases.

## Building and packing

Use the x86 and x64 LZMA2 modules from each linked release. Both versions share `7zr.exe` from LZMA SDK 26.06 in the 1.5.2712 directory. The [generator](generate.py) creates the archive and configures `RunProgram` to start the [console test host](../../tools/bundle_report.c). This preserves the fixture output for the [bundle checks](../../tools/README.md#native-application-bundles) despite the GUI launcher's separate console.

```powershell
python packers/7z-sfx/generate.py --output C:/Temp/7z-sfx-cases
python packers/7z-sfx/generate.py --verify-only
```
