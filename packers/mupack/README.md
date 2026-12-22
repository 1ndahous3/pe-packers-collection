# mupack

[Repository](https://github.com/mlcodewerks/mudpack) · [Tested source](https://github.com/mlcodewerks/mudpack/tree/56c5c51e3fab0cf687b7dd2e98d00674e377f483) · [WTL headers](https://github.com/mlcodewerks/mudpack/tree/dc48520c7ed5748636474d22c87ca28469caa6a9/wtl)

Mudlord's public Win32 executable compressor. The repository is named `mudpack`. The two retained files add a `.ML!` section.

## Versions and fixtures

| Source | x86 EXE | x86 DLL | amd64 |
| --- | --- | --- | --- |
| [56c5c51](tools/0/bin/) | [Passed](packed-fixtures/0/fixture-x86-exe/) | [Passed](packed-fixtures/0/fixture-x86-dll/) | Both inputs explicitly refused with exit code zero |
| [dc48520](https://github.com/mlcodewerks/mudpack/tree/dc48520c7ed5748636474d22c87ca28469caa6a9) | Access violation | No success line before timeout | Win32 tool refused both inputs |

Only the earlier build is stored. Normal and wait checks passed with all marker checksums. The DLL also passed by ordinal, including a clean event check after the call. Neither file contains a complete marker on disk.

## Building and packing

The retained executable is a local build of the unmodified earlier source. Use the x86 Release source list in [exepacker.vcxproj](https://github.com/mlcodewerks/mudpack/blob/56c5c51e3fab0cf687b7dd2e98d00674e377f483/exepacker.vcxproj), the linked WTL headers, ATL, MSVC and MASM. We used MSVC 14.51 with ATL 14.44, the multibyte configuration, `/MT /Ox /Os /Oy /Oi /Gz`, both MASM files and the supplied resources. The default C calling convention did not work in the newer build.

The [generator](generate.py) runs `mupack.exe basic.exe` or `mupack.exe basic.dll` in a temporary directory. It requires a new output file and checks the result independently of the tool's return code.

```powershell
python packers/mupack/generate.py --output C:/Temp/mupack-cases
python packers/mupack/generate.py --verify-only
```
