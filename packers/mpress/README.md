# MPRESS

[2.19 download mirror](https://raw.githubusercontent.com/requaos/mPress/d743977fabb820bb292b6ec41e9c15afa6ec97c8/mpress.exe) · [Archived 0.92 download](https://web.archive.org/web/20130324025912id_/http://www.matcode.com/mpress.092.zip) · [Archived vendor website](https://web.archive.org/web/20150305181805/http://www.matcode.com/mpress.htm) · [Vendor history](https://github.com/requaos/mPress/blob/d743977fabb820bb292b6ec41e9c15afa6ec97c8/History.txt)

MPRESS compresses native PE32/PE32+ executables and libraries and .NET Framework executables. The [shared inputs](../../fixtures/README.md) cover both families.

## Native versions and fixtures

| Version / binary | Distribution | x86 fixtures | amd64 fixtures | Profile / notes |
| --- | --- | --- | --- | --- |
| [2.19](tools/2.19/bin/mpress.exe) | Public mirror; binary matches the [vendor ZIP](https://web.archive.org/web/20120806124233id_/http://www.matcode.com/mpress.219.zip) | [EXE](packed-fixtures/2.19/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/2.19/fixture-x86-dll/packed.dll) | [EXE](packed-fixtures/2.19/fixture-amd64-exe/packed.exe), [DLL](packed-fixtures/2.19/fixture-amd64-dll/packed.dll) | Latest published release located. Clears `DYNAMIC_BASE`. |
| [2.18](tools/2.18/bin/mpress.exe) | [Vendor ZIP](https://web.archive.org/web/20110714045341id_/http://www.matcode.com/mpress.218.zip) · [Local copy](tools/2.18/mpress.218.zip) | [EXE](packed-fixtures/2.18/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/2.18/fixture-x86-dll/packed.dll) | Failed at runtime | Clears `DYNAMIC_BASE`. |
| [2.17](tools/2.17/bin/mpress.exe) | [Vendor ZIP](https://web.archive.org/web/20110714045347id_/http://www.matcode.com/mpress.217.zip) · [Local copy](tools/2.17/mpress.217.zip) | [EXE](packed-fixtures/2.17/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/2.17/fixture-x86-dll/packed.dll) | Failed at runtime | Clears `DYNAMIC_BASE`. |
| [2.15](tools/2.15/bin/mpress.exe) | [Vendor ZIP](https://web.archive.org/web/20120806100245id_/http://www.matcode.com/mpress.215.zip) · [Local copy](tools/2.15/mpress.215.zip) | [EXE](packed-fixtures/2.15/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/2.15/fixture-x86-dll/packed.dll) | Failed at runtime | Clears `DYNAMIC_BASE`. |
| [2.12](tools/2.12/bin/mpress.exe) | [Vendor ZIP](https://web.archive.org/web/20130424122349id_/http://www.matcode.com/mpress.212.zip) · [Local copy](tools/2.12/mpress.212.zip) | [EXE](packed-fixtures/2.12/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/2.12/fixture-x86-dll/packed.dll) | Failed at runtime | Clears `DYNAMIC_BASE`. |
| [1.27](tools/1.27/bin/mpress.exe) | [Vendor ZIP](https://web.archive.org/web/20110714045321id_/http://www.matcode.com/mpress.127.zip) · [Local copy](tools/1.27/mpress.127.zip) | [EXE](packed-fixtures/1.27/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/1.27/fixture-x86-dll/packed.dll) | Failed at runtime | Retains `DYNAMIC_BASE`. |
| [1.25](tools/1.25/bin/mpress.exe) | [Vendor ZIP](https://web.archive.org/web/20141112131327id_/http://www.matcode.com/mpress.125.zip) · [Local copy](tools/1.25/mpress.125.zip) | [EXE](packed-fixtures/1.25/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/1.25/fixture-x86-dll/packed.dll) | Failed at runtime | Retains `DYNAMIC_BASE`. |
| [1.21](tools/1.21/bin/mpress.exe) | [Vendor ZIP](https://web.archive.org/web/20130314223544id_/http://www.matcode.com/mpress.121.zip) · [Local copy](tools/1.21/mpress.121.zip) | [EXE](packed-fixtures/1.21/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/1.21/fixture-x86-dll/packed.dll) | [EXE](packed-fixtures/1.21/fixture-amd64-exe/packed.exe), [DLL](packed-fixtures/1.21/fixture-amd64-dll/packed.dll) | Retains `DYNAMIC_BASE`. |
| [1.07](tools/1.07/bin/mpress.exe) | [Vendor ZIP](https://web.archive.org/web/20130314223555id_/http://www.matcode.com/mpress.107.zip) · [Local copy](tools/1.07/mpress.107.zip) | [EXE](packed-fixtures/1.07/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/1.07/fixture-x86-dll/packed.dll) | [EXE](packed-fixtures/1.07/fixture-amd64-exe/packed.exe), [DLL](packed-fixtures/1.07/fixture-amd64-dll/packed.dll) | Retains `DYNAMIC_BASE`. |
| [0.99](tools/0.99/bin/mpress.exe) | [Vendor ZIP](https://web.archive.org/web/20130316021345id_/http://www.matcode.com/mpress.099.zip) · [Local copy](tools/0.99/mpress.099.zip) | [EXE](packed-fixtures/0.99/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/0.99/fixture-x86-dll/packed.dll) | [EXE](packed-fixtures/0.99/fixture-amd64-exe/packed.exe), [DLL](packed-fixtures/0.99/fixture-amd64-dll/packed.dll) | Retains `DYNAMIC_BASE`. |
| [0.92](tools/0.92/bin/mpress.exe) | [Preserved original ZIP](tools/0.92/mpress.092.zip) | [EXE](packed-fixtures/0.92/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/0.92/fixture-x86-dll/packed.dll) | [EXE](packed-fixtures/0.92/fixture-amd64-exe/packed.exe), [DLL](packed-fixtures/0.92/fixture-amd64-dll/packed.dll) | Earliest distribution recovered. LZMAT, retains `DYNAMIC_BASE`. |

All releases use `-i` and the default codec selection. For rows with only x86 results, add `--arch x86` to reproduce the retained cases. [2.01 and the failed amd64 tests](internals.md#compatibility-across-releases) are documented separately.

The vendor history starts at **0.71a** (test) and **0.72b** (first stable); earlier binaries than 0.92 were not recovered.

All linked native PEs use unchanged input copies and passed normal execution, wait-mode checks and all four secret checks on Windows x64 build 26100. Full secret markers are absent from packed bytes. DLL exports and `NX_COMPAT` survive; standard relocation directories do not. A retained ASLR flag alone does not establish working rebasing.

MPRESS has no native disk decompression command. External unpackers and recovered dumps have not been tested.

## .NET Framework 4.0

| MPRESS | AnyCPU EXE | x86 EXE | amd64 EXE |
| --- | --- | --- | --- |
| 0.92 through 2.17 | Passed | Ran as x64 | Passed with PE32 outer assembly |
| 2.18 and 2.19 | Passed | Ran as x64 | Blocked on a `File is invalid.` dialog |

The rows cover the releases listed above. Only cases that preserved the expected process architecture, output, markers and wait behavior are retained. The [CLR generator](generate_clr.py) uses the standalone [Framework EXE](../../fixtures/clr/) and the same `-i` option. MPRESS 2.19 explicitly rejected all three managed DLL inputs. No byte-for-byte recovery is claimed.

```powershell
python packers/mpress/generate_clr.py --output C:/Temp/mpress-clr
python packers/mpress/generate_clr.py --verify-only
```

## Auxiliary files

- [generate.py](generate.py) — acquisition, packing commands and matrix verification; see its docstring and `--help`.
- [internals.md](internals.md) — codec selection, PE transformations, version identification and recovery considerations.
