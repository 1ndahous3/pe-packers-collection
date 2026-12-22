# Petite

[2.4 official download](https://www.un4seen.com/files/petite24.zip) · [Website](https://www.un4seen.com/petite/) · [DiE rule](https://github.com/horsicq/Detect-It-Easy/blob/0b5454f21eea920a4444ae5d513da969555a221a/db/PE/packer_Petite.2.sg)

Petite is a free native Win32 EXE/DLL compressor with console and GUI frontends. This inventory uses the console version and the shared [PE fixtures](../../fixtures/README.md).

## Versions and fixtures

| Version / binary | Distribution | x86 fixtures | amd64 fixtures | Profile / notes |
| --- | --- | --- | --- | --- |
| [1.2](tools/1.2/bin/petite.exe) | [Archived ZIP](https://web.archive.org/web/20060218052400id_/http://www.exetools.com/files/compressors/win/petite12.zip) | [EXE](packed-fixtures/1.2/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/1.2/fixture-x86-dll/packed.dll) | Both rejected on relocations | Both passed normal execution, wait and marker checksums. Only the ASCII marker remained visible. |
| [2.2](tools/2.2/bin/petite.exe) | [Official ZIP](https://www.un4seen.com/petite/petite22.zip), [mirror](https://ftpmirror.infania.net/pub/pc/pack/petite22.zip) | No verified files: raw EXE fails execution; DLL packing probes fail | No verified files | Banner confirms 2.2. Retained for compatibility research; no packed fixtures published. |
| [2.4](tools/2.4/bin/petite.exe) | Official ZIP linked above; only the console executable is retained | [EXE](packed-fixtures/2.4/fixture-x86-exe/packed.exe), [DLL](packed-fixtures/2.4/fixture-x86-dll/packed.dll) | EXE and DLL explicitly rejected as non-x86 | Level 9, relocations retained; default import mangling and integrity check. |

The two 2.4 packed files use unchanged input copies and passed normal execution, wait-mode checks and all four secret checks on Windows x64 build 26100 under WOW64. No full secret marker remains visible. DLL exports, ASLR/NX flags and a relocation directory remain present.

The PE64 rejection returns exit code zero without producing a file; the generator checks the diagnostic and output explicitly. Packing is not byte-deterministic on the tested host; use a fresh output directory for reproduction. Petite has no native disk decompressor.

The 2.2 console matches the official ZIP and public mirror byte-for-byte; only the executable is retained. Its failures are observations on the current host, not a claim that Petite 2.2 never worked.

The [1.3](https://web.archive.org/web/20060218052406id_/http://www.exetools.com/files/compressors/win/petite13.zip) and [1.4](https://web.archive.org/web/20060218052412id_/http://www.exetools.com/files/compressors/win/petite14.zip) x86 outputs timed out on normal EXE and DLL launch, including with all sections retained. Neither version produced amd64 outputs. No files from these probes are retained.

## Building and packing

Use a fresh destination with the console version under `tools/<version>/bin/`. Both commands also support 2.4.

```powershell
python packers/petite/generate.py --version 1.2 --output C:/Temp/petite-1.2
python packers/petite/generate.py --version 1.2 --verify-only
```

## Auxiliary files

- [generate.py](generate.py) — acquisition, packing commands, matrix verification and alternate profiles; see its docstring and `--help`.
- [internals.md](internals.md) — loader behavior, compatibility and recovery considerations.
