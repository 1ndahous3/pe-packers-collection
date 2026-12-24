# CExe

[Archived ExeTools ZIP](https://web.archive.org/web/20060218051321id_/http://www.exetools.com/files/compressors/win/cexe10a.zip) · [Compression methods](https://www.compression.ru/compression.ru/arctest/self/cexe.htm) · [Original distribution](tools/1.0a/cexe10a.zip)

Tinyware's CExe chooses between LZ and zlib. It wraps the input in a Win32 EXE that extracts the program and starts a child process.

## Versions and fixtures

| Version | x86 EXE input | amd64 EXE input | ARM64 EXE input | x86 and amd64 DLLs |
| --- | --- | --- | --- | --- |
| [1.0a](tools/1.0a/bin/) | [LZ, x86 wrapper](packed-fixtures/1.0a/fixture-x86-exe/) | [LZ, x86 wrapper](packed-fixtures/1.0a/fixture-amd64-exe/) | Launch timed out | Rejected as non-executables |

CExe returns success but copies both stock EXEs unchanged. The retained inputs use a 16 KiB zero overlay on temporary copies so compression saves space. The directory architecture identifies the input. Both wrappers pass normal and wait execution, recover all four markers and extract byte-identical copies of the prepared EXEs. No complete marker is visible in the wrappers.

The x86 wrapper generated from the same padded ARM64 input did not complete a normal run within 35 seconds on Windows ARM64. No ARM64 case is retained.

## Building and packing

The archived `cexe.exe` is itself compressed and requested elevation on this host. The retained `compress.exe` is the original CLI extracted from its zlib resource. It runs without elevation and identifies itself as 1.0a.

The [generator](generate.py) runs `compress.exe fixture.exe packed.exe`. It allows the compressor's helper processes and checks the extracted child during `--wait` in a temporary directory.

```powershell
python packers/cexe/generate.py --output C:/Temp/cexe-cases
python packers/cexe/generate.py --verify-only
```
