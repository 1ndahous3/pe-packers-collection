# 7zS2

[LZMA SDK 26.06](https://github.com/ip7z/7zip/releases/download/26.06/lzma2606.7z) · [C source and makefile](https://github.com/ip7z/7zip/tree/26.06/C/Util/SfxSetup)

The official 7-Zip compact self-extractors unpack a 7z archive to a temporary directory, run an entry program and wait for it. The [extended configuration modules](../7z-sfx/) belong to a separate project.

## Versions and fixtures

| SDK | x86 | amd64 | ARM64 |
| --- | --- | --- | --- |
| [26.06](tools/26.06/bin/) | [GUI and console](packed-fixtures/26.06/fixture-x86-exe/) | [GUI and console](packed-fixtures/26.06/fixture-amd64-exe/) | [GUI and console](packed-fixtures/26.06/fixture-arm64-exe/) |

Each architecture has a GUI (`7zs2-`) and console (`7zs2con-`) launcher. Each `packed.exe` variant runs the shared EXE. Each `bundle.exe` variant also contains a DLL loaded by that EXE. Normal and wait modes, marker checksums and byte comparison of extracted inputs passed for both launchers. No complete marker appeared in the packages.

## Building and packing

The stock console module requested elevation on the test machine. These modules use the unmodified SDK C sources with the standard MSVC user manifest. Build in an x86, x64 or ARM64 MSVC environment using the objects from `C/Util/SfxSetup/makefile`, `7zCrc.c`, `7zCrcOpt.c` and the local `resource.rc`. Use `/MT /O2 /DNDEBUG /DZ7_EXTRACT_ONLY /DUNICODE /D_UNICODE`, link with `/MANIFEST:EMBED` and define `_CONSOLE` for the console target.

The [generator](generate.py) uses the SDK's [7zr.exe](../7z-sfx/tools/1.5.2712/bin/7zr.exe) to create an LZMA2 archive and appends it to the matching module. It names the [reporter](../../tools/bundle_report.c) `run.exe` because `setup.exe` also triggered an elevation request. Generation needs Python 3, MSVC and the Windows SDK. On Windows ARM64 use native Python to select both ARM64 launchers and the ARM64 DLL host. The x64 host continues to test the x86 and amd64 launchers.

```powershell
python packers/7zs2/generate.py --output C:/Temp/7zs2
python packers/7zs2/generate.py --verify-only
```
