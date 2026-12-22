# UPX

[Releases and downloads](https://github.com/upx/upx/releases) · [Website](https://upx.github.io/) · [Repository](https://github.com/upx/upx) · [Release history](https://raw.githubusercontent.com/upx/upx/devel/NEWS)

UPX compresses executable files. This inventory uses the shared [PE fixtures](../../fixtures/README.md); the results below apply to those inputs and the recorded packing options.

## Versions and fixtures

All listed packages passed normal and wait-mode checks. Native PE recovery is available from 0.90. For 3.91–3.96 use UPX 5.3.0 to restore EXEs. See [the comparison](internals.md#upx-39x-native-recovery).

| Version / binary | Source | x86 fixtures | amd64 fixtures | Packing options | Notes |
| --- | --- | --- | --- | --- | --- |
| [5.3.1](tools/5.3.1/bin/upx.exe) | [Official ZIP](https://github.com/upx/upx/releases/download/v5.3.1/upx-5.3.1-win64.zip) | [EXE](packed-fixtures/5.3.1/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/5.3.1/fixture-x86-dll/packed.dll) | [EXE](packed-fixtures/5.3.1/fixture-amd64-exe/packed.exe), [DLL](packed-fixtures/5.3.1/fixture-amd64-dll/packed.dll) | `-9 --strip-relocs=0` | Same-version restore passed. |
| [5.3.0](tools/5.3.0/bin/upx.exe) | [Official ZIP](https://github.com/upx/upx/releases/download/v5.3.0/upx-5.3.0-win64.zip) | [EXE](packed-fixtures/5.3.0/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/5.3.0/fixture-x86-dll/packed.dll) | [EXE](packed-fixtures/5.3.0/fixture-amd64-exe/packed.exe), [DLL](packed-fixtures/5.3.0/fixture-amd64-dll/packed.dll) | `-9 --strip-relocs=0` | Native restore passes; restored files are not byte-identical. |
| [4.2.0](tools/4.2.0/bin/upx.exe) | [Official ZIP](https://github.com/upx/upx/releases/download/v4.2.0/upx-4.2.0-win64.zip) | [EXE](packed-fixtures/4.2.0/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/4.2.0/fixture-x86-dll/packed.dll) | [EXE](packed-fixtures/4.2.0/fixture-amd64-exe/packed.exe), [DLL](packed-fixtures/4.2.0/fixture-amd64-dll/packed.dll) | `-9 --strip-relocs=0` | Same-version restore passed. |
| [4.0.0](tools/4.0.0/bin/upx.exe) | [Official ZIP](https://github.com/upx/upx/releases/download/v4.0.0/upx-4.0.0-win64.zip) | [EXE](packed-fixtures/4.0.0/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/4.0.0/fixture-x86-dll/packed.dll) | [EXE](packed-fixtures/4.0.0/fixture-amd64-exe/packed.exe), [DLL](packed-fixtures/4.0.0/fixture-amd64-dll/packed.dll) | `-9 --strip-relocs=0` | Same-version restore passed. |
| [3.96](tools/3.96/bin/upx.exe) | [Official ZIP](https://github.com/upx/upx/releases/download/v3.96/upx-3.96-win64.zip) | [EXE](packed-fixtures/3.96/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/3.96/fixture-x86-dll/packed.dll) | [EXE](packed-fixtures/3.96/fixture-amd64-exe/packed.exe), [DLL](packed-fixtures/3.96/fixture-amd64-dll/packed.dll) | `-9 --strip-relocs=0` | Use `--restore-version 5.3.0` for EXE recovery. |
| [3.93](tools/3.93/bin/upx.exe) | [Official ZIP](https://github.com/upx/upx/releases/download/v3.93/upx393w.zip) | [EXE](packed-fixtures/3.93/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/3.93/fixture-x86-dll/packed.dll) | [EXE](packed-fixtures/3.93/fixture-amd64-exe/packed.exe), [DLL](packed-fixtures/3.93/fixture-amd64-dll/packed.dll) | `-9 --strip-relocs=0` | Use `--restore-version 5.3.0` for EXE recovery. |
| [3.92](tools/3.92/bin/upx.exe) | [Official ZIP](https://github.com/upx/upx/releases/download/v3.92/upx392w.zip) | [EXE](packed-fixtures/3.92/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/3.92/fixture-x86-dll/packed.dll) | [EXE](packed-fixtures/3.92/fixture-amd64-exe/packed.exe), [DLL](packed-fixtures/3.92/fixture-amd64-dll/packed.dll) | `-9 --strip-relocs=0` | Use `--restore-version 5.3.0` for EXE recovery. |
| [3.91](tools/3.91/bin/upx.exe) | [Official ZIP](https://github.com/upx/upx/releases/download/v3.91/upx391w.zip) | [EXE](packed-fixtures/3.91/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/3.91/fixture-x86-dll/packed.dll) | [EXE](packed-fixtures/3.91/fixture-amd64-exe/packed.exe), [DLL](packed-fixtures/3.91/fixture-amd64-dll/packed.dll) | `-9 --strip-relocs=0` | Use `--restore-version 5.3.0` for EXE recovery. |
| [3.04](tools/3.04/bin/upx.exe) | [SourceForge ZIP](https://upx.sourceforge.net/download/00-OLD-VERSIONS/upx304w.zip) | [EXE](packed-fixtures/3.04/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/3.04/fixture-x86-dll/packed.dll) | Rejected | `-9 --strip-relocs=0` | Native test/restore and all markers pass; restored bytes differ. |
| [2.03](tools/2.03/bin/upx.exe) | [SourceForge](https://sourceforge.net/projects/upx/files/upx/2.03/upx203w.zip/download) · [SAC mirror](https://www.sac.sk/download/pack/upx203w.zip) | [EXE](packed-fixtures/2.03/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/2.03/fixture-x86-dll/packed.dll) | Rejected | `-9 --strip-relocs=0` | Same-version restore passed. |
| [1.25](tools/1.25/bin/upx.exe) | [SourceForge ZIP](https://sourceforge.net/projects/upx/files/upx/1.25/upx125w.zip/download) | [EXE](packed-fixtures/1.25/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/1.25/fixture-x86-dll/packed.dll) | Rejected | `-9 --strip-relocs=0` | Native test/restore and all markers pass; restored bytes differ. |
| [0.90](tools/0.90/bin/upx.exe) | [CHIP ISO](https://archive.org/details/CCD0705) | [EXE](packed-fixtures/0.90/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/0.90/fixture-x86-dll/packed.dll) | Unsupported | `-9` | Native restore passes; header and relocation differences remain. |
| [0.83](tools/0.83/bin/upx.exe) | [CHIP ISO](https://archive.org/details/CCD0705) | [EXE](packed-fixtures/0.83/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/0.83/fixture-x86-dll/packed.dll) | Unsupported | `-9` | No native PE restore; original section names are lost. |
| [0.82](tools/0.82/bin/upx.exe) | [ZIP mirror](https://www.digiater.nl/openvms/decus/vmslt99b/net/upx082w.zip), [CHIP ISO](https://archive.org/details/CCD0705) | [EXE](packed-fixtures/0.82/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/0.82/fixture-x86-dll/packed.dll) | Unsupported | `-9` | No native PE restore; mirror and ISO binaries match. |
| [0.80](tools/0.80/bin/upx.exe) | [CHIP ISO](https://archive.org/details/CCD0705) | [EXE](packed-fixtures/0.80/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/0.80/fixture-x86-dll/packed.dll) | Unsupported | `-9 --force-compress` | Force is required for these x86 inputs; no native PE restore. |

Only packed PEs are kept under `packed-fixtures/`. No imported samples are present. Rare tools and the [0.82 distribution archive](tools/0.82/upx082w.zip) are preserved locally.

## Auxiliary files

- [generate.py](generate.py) — fixture generation and verification.
- [internals.md](internals.md) — technical observations and reproduction notes.

Usage and examples are in each script's docstring and `--help`.
