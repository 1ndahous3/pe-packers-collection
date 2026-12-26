# SDProtector

[Archived downloads](https://web.archive.org/web/20040603185124id_/http://www.sdprotector.com:80/download.htm) · [Standard](https://web.archive.org/web/20040603185124id_/http://www.sdprotector.com:80/std_setup.exe) · [Pro](https://web.archive.org/web/20040603185124id_/http://www.sdprotector.com:80/pro_setup.exe) · [Shared inputs](../../fixtures/README.md)

| Input | Standard and Pro EXE | Standalone DLL |
| --- | --- | --- |
| x86 | Exited with `0x4000001e` in normal and wait modes | Unsupported per bundled FAQ |
| amd64 and ARM64 | Unexpected PE header warning | Unsupported per bundled FAQ |

## Building and packing

Extract the installers with [innoextract](https://constexpr.org/innoextract/). Both file versions are 1.0.0.1. Identify the edition by `SDProtectorStd.exe` or `SDProtectorPro.exe` since both windows say Professional Edition.

Select a copy of the input and a separate output on **Project**. Keep defaults and use **Protect**. Both x86 outputs exited without writing the expected success line on Windows x64. Both PE32+ runs per edition left intermediate files before asking to force processing. None were forced, executed or retained.
