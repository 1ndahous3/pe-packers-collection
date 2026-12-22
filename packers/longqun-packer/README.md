# Packer (longqun)

[Repository](https://github.com/longqun/Packer) · [Tested source](https://github.com/longqun/Packer/tree/127b570782d649d52539f76537c85b9cf712d5bb) · [Author's screenshots](https://github.com/longqun/Packer/tree/127b570782d649d52539f76537c85b9cf712d5bb/ScreenShot)

A Win32 MFC compressor using aPLib. The author documents EXE support and a limit of 16 input sections.

## Versions and fixtures

| Build | x86 EXE | DLL and amd64 |
| --- | --- | --- |
| [Unversioned source](tools/0/bin/) | [Passed](packed-fixtures/0/fixture-x86-exe/) | Outside the tool's 32-bit EXE profile, not run |

The output passed normal execution, wait and marker checksums. No complete marker remained visible in the packed file. The result is larger than this small input.

## Building and packing

Keep the supplied `Packer/Stub.dll` with the locally built GUI. The tested build uses unmodified sources, x86 MSVC 14.51 and static MFC 14.44. Compile all C++ files in `Packer` in multibyte Release mode with `/MT /O2 /EHsc /source-charset:.936 /execution-charset:.936`. Include `stdafx.h` first for `util.cpp` with `/FIstdafx.h`. Compile `Packer.rc` using code page 936 and link the resources and supplied `aplib.lib` into a Windows application.

The [generator](generate.py) opens the shared EXE on an interactive Windows desktop, uses the default options and verifies `basic_Pack.exe`.

```powershell
python packers/longqun-packer/generate.py --output C:/Temp/longqun
python packers/longqun-packer/generate.py --verify-only
```
