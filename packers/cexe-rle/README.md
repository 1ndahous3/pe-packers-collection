# CEXE (Nattee Setobol)

[Source](https://github.com/NatteeSetobol/CEXE) · [Tested revision](https://github.com/NatteeSetobol/CEXE/tree/72f86081cad156bf33fc7ead8128d31728db4521)

This PE32 compressor uses run-length encoding and stores the compressed image in a `.cexe` section. [Tinyware CExe](../cexe/) is a separate project.

## Versions and fixtures

| Build | x86 EXE | x86 DLL | amd64 EXE / DLL |
| --- | --- | --- | --- |
| [Unversioned source build](tools/0/bin/) | [Passed](packed-fixtures/0/fixture-x86-exe/) | Produces an EXE | Compressor exits with `0xc0000005` |

The x86 EXE passes normal launch, `--wait` and all marker checksums. The read-only string and the code marker remain visible on disk. The loader makes this small file larger despite the reduction in payload size.

## Building and packing

From the source root, compile the CLI with MinGW-w64 and the project's embedded loaders. Forced standard headers supply missing declarations without editing the sources.

```powershell
g++ -std=c++17 -O2 -static -include cstring -include cstdint -include cstdlib -include cstdio -o cexe.exe Arguments.cpp compression.cpp error_handling.cpp ExeParser.cpp main.cpp utils.cpp
.\cexe.exe -f fixture.exe -o packed.exe
```

From the collection root, the [generator](generate.py) uses a temporary copy of the input.

```powershell
python packers/cexe-rle/generate.py --output C:/Temp/cexe-rle-cases
python packers/cexe-rle/generate.py --verify-only
```
