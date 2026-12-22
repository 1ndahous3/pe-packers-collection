# ExeBundle

[Repository](https://github.com/fmuecke/ExeBundle) · [Release](https://github.com/fmuecke/ExeBundle/releases/tag/v0.94) · [Windows download](https://github.com/fmuecke/ExeBundle/releases/download/v0.94/ExeBundle.exe)

ExeBundle compresses the entry EXE and its companion files into a Windows application bundle. The default loader selection matches both native EXE architectures.

## Versions and fixtures

| Build | x86 | amd64 | DLL as main program |
| --- | --- | --- | --- |
| [0.94 Community](tools/0.94/bin/) | [Stock and bundled EXEs](packed-fixtures/0.94/fixture-x86-exe/) | [Stock and bundled EXEs](packed-fixtures/0.94/fixture-amd64-exe/) | Both wrappers exit with `Failed to create process` |

`packed.exe` starts the shared EXE. `bundle.exe` starts a host that loads the shared DLL. Both cases passed normal execution, wait mode and exact recovery of the original files on both architectures.

## Building and packing

The [generator](generate.py) runs the Windows CLI with `--auto --extract temp` and the default balanced compression. Each input directory contains only the intended files. The [bundle checks](../../tools/README.md#native-application-bundles) verify the extracted files while the fixture is waiting.

```powershell
python packers/exebundle/generate.py --output C:/Temp/exebundle-cases
python packers/exebundle/generate.py --verify-only
```
