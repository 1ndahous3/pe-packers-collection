# ExeBundle

[Repository](https://github.com/fmuecke/ExeBundle) · [Release](https://github.com/fmuecke/ExeBundle/releases/tag/v0.94) · [Windows download](https://github.com/fmuecke/ExeBundle/releases/download/v0.94/ExeBundle.exe)

ExeBundle compresses the entry EXE and its companion files into a Windows application bundle. Automatic selection uses a matching launcher for x86 and amd64. For ARM64 inputs it produces an amd64 launcher that runs under emulation on Windows ARM64.

## Versions and fixtures

| Build | x86 | amd64 | ARM64 | DLL as main program |
| --- | --- | --- | --- | --- |
| [0.94 Community](tools/0.94/bin/) | [Stock and bundled EXEs](packed-fixtures/0.94/fixture-x86-exe/) | [Stock and bundled EXEs](packed-fixtures/0.94/fixture-amd64-exe/) | [Stock and bundled EXEs](packed-fixtures/0.94/fixture-arm64-exe/) | x86 and amd64 exit with `Failed to create process` |

`packed.exe` starts the shared EXE. `bundle.exe` starts a host that loads the shared DLL. Both cases passed normal execution, wait mode and exact recovery of the original files on all three architectures.

## Building and packing

The [generator](generate.py) runs the Windows CLI with `--auto --extract temp` and the default balanced compression. Each input directory contains only the intended files. The [bundle checks](../../tools/README.md#native-application-bundles) verify the extracted files while the fixture is waiting.

Use native 64-bit Python on Windows ARM64 for ARM64 inputs and Windows x64 for x86 and amd64. Direct DLL launch was not tested on ARM64.

```powershell
python packers/exebundle/generate.py --output C:/Temp/exebundle-cases
python packers/exebundle/generate.py --verify-only
```
