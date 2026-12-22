# 7z SFX (Oleg Scherbakov)

[Project](https://github.com/OlegScherbakov/7zSFX) · [Downloads](https://olegscherbakov.github.io/7zSFX/download.html) · [Module archive](https://olegscherbakov.github.io/7zSFX/files/7zsd_extra_150_2712.7z) · [LZMA SDK](https://github.com/ip7z/7zip/releases/download/26.06/lzma2606.7z)

This 7-Zip SFX variant packages a Windows application as a native launcher, a UTF-8 configuration block and a 7z archive. The launcher extracts the application into a temporary directory and forwards its arguments.

## Versions and fixtures

| Module build | x86 | amd64 | DLL support |
| --- | --- | --- | --- |
| [1.5 build 2712](tools/1.5.2712/bin/) | [EXE and application](packed-fixtures/1.5.2712/fixture-x86-exe/) | [EXE and application](packed-fixtures/1.5.2712/fixture-amd64-exe/) | As an application dependency |

Each architecture uses its matching LZMA2 module. `packed.exe` includes the shared EXE. `bundle.exe` includes the DLL and dependency host. Both cases passed normal execution, wait and byte-for-byte recovery.

## Building and packing

Extract both LZMA2 modules from the author's extra archive and `bin/7zr.exe` from LZMA SDK 26.06. The [generator](generate.py) creates the archive and configures `RunProgram` to start the [console test host](../../tools/bundle_report.c). This preserves the fixture output for the [bundle checks](../../tools/README.md#native-application-bundles) despite the GUI launcher's separate console.

```powershell
python packers/7z-sfx/generate.py --output C:/Temp/7z-sfx-cases
python packers/7z-sfx/generate.py --verify-only
```
