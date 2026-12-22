# Crinkler

[Repository](https://github.com/runestubbe/Crinkler) · [3.0b binary](https://github.com/runestubbe/Crinkler/releases/download/v3.0b/crinkler30b.zip) · [Manual](https://github.com/runestubbe/Crinkler/blob/v3.0b/doc/manual.txt)

An open-source compressing linker for small x86 Windows executables. It consumes COFF objects and libraries, rather than an already linked PE, and does not virtualize application code.

## Versions and fixtures

| Version / tool | x86 EXE | DLL / amd64 | Notes |
| --- | --- | --- | --- |
| [2.0](tools/2.0/bin/) | [FAST profile](packed-fixtures/2.0/fixture-x86-exe/) | Unsupported targets | [Win32 release](https://archive.scene.org/pub/resources/tools/crinkler20.zip). [2.0a](https://archive.scene.org/pub/resources/tools/crinkler20a.zip) produced the same bytes. |
| [2.3](tools/2.3/bin/) | [FAST profile](packed-fixtures/2.3/fixture-x86-exe/) | Unsupported targets | [Official Win64 release](https://github.com/runestubbe/Crinkler/releases/download/v2.3/crinkler23.zip), x86 output. |
| [3.0b](tools/3.0b/bin/) | [FAST profile](packed-fixtures/3.0b/fixture-x86-exe/) | Unsupported targets | Official Win64 host binary; output remains x86. Requires SSE4.2. |

All three packed EXEs pass normal execution, wait mode and all secret checksums on Windows 11 x64. Complete markers are absent on disk. The adapter compiles the shared C sources directly. The published `basic.exe` is never an input. A baseline linked from the same objects also passed. All three compressed outputs lack ASLR and DEP flags. No compatibility patch is applied.

## Building and packing

The default profile uses Crinkler 3.0b with the Visual Studio 2022 CMake generator. All three versions also built with NMake, MSVC 14.51 and Windows SDK 10.0.26100.0 in an x86 developer shell. The 3.0b NMake output matched the retained EXE byte for byte.

```powershell
python packers/crinkler/generate.py --output C:/Temp/crinkler-new
python packers/crinkler/generate.py --verify-only
python packers/crinkler/generate.py --version 2.3 --generator "NMake Makefiles" --output C:/Temp/crinkler23
python packers/crinkler/generate.py --version 2.3 --verify-only
```

## Auxiliary files

- [generate.py](generate.py): acquisition, prerequisites, generation and negative probes.
- [adapter/CMakeLists.txt](adapter/CMakeLists.txt): source-derived fixture build.
- [internals.md](internals.md): linking model, entry-point handling and test limits.
