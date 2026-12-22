# Packer (viennadd)

[Repository](https://github.com/viennadd/packer) · [Tested revision](https://github.com/viennadd/packer/tree/bc027a35f0588a0ae145fb7fa07f7de220e766e0) · [WTL headers](https://github.com/Win32-WTL/WTL/tree/065ef5597383c1231bd4892cf8e94331b29bdb97)

A Win32 GUI compressor that uses aPLib and adds a `.stub` section. The author lists DLLs, resources and TLS callbacks as limitations.

## Versions and fixtures

| Build | x86 EXE | x86 DLL and both amd64 inputs |
| --- | --- | --- |
| [Unversioned source](tools/0/bin/) | [Passed](packed-fixtures/0/fixture-x86-exe/) | Output written, invalid file mappings reported by the PE parser |

The x86 EXE passed normal execution, wait and marker checksums. No complete marker was visible on disk. The other three outputs were neither run nor retained.

## Building and packing

The retained GUI is a local build of the unmodified `UIEXE` sources. Keep the upstream `UIEXE/stub.dll` next to it. We used MSVC 14.51 for x86, ATL 14.44, the linked WTL Include directory and the repository's `aplib.lib`. In an x86 developer shell with those headers and libraries on the search path, run both commands from `UIEXE`.

```bat
rc /nologo /dNDEBUG /dUNICODE /d_UNICODE /c936 UIEXE.rc
cl /O2 /MT /EHsc /source-charset:.936 /execution-charset:utf-8 /DWIN32 /D_WINDOWS /DSTRICT /DNDEBUG /DUNICODE /D_UNICODE *.cpp UIEXE.res /Fe:UIEXE.exe /link /subsystem:windows user32.lib gdi32.lib comdlg32.lib comctl32.lib shell32.lib kernel32.lib winspool.lib advapi32.lib ole32.lib oleaut32.lib uuid.lib shlwapi.lib
```

The [generator](generate.py) opens the x86 EXE through the file dialog, presses **Go** and checks the resulting `.packed.exe`. Generation needs an interactive Windows desktop.

```powershell
python packers/viennadd-packer/generate.py --output C:/Temp/viennadd
python packers/viennadd-packer/generate.py --verify-only
```
