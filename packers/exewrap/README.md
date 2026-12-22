# ExeWrap (Apptimate)

[Website](https://exewrap.com/) · [Windows download](https://exewrap.com/download.php)

ExeWrap packages an application and its DLLs into a single native executable. The Windows x64 builder selects a matching launcher for each input architecture.

## Versions and fixtures

| Build | x86 | amd64 | DLL as main program |
| --- | --- | --- | --- |
| [1.1 demo](tools/1.1-demo/bin/) | [Stock and bundled EXEs](packed-fixtures/1.1-demo/fixture-x86-exe/) | [Stock and bundled EXEs](packed-fixtures/1.1-demo/fixture-amd64-exe/) | Explicitly rejected |

`packed.exe` starts the stock EXE. `bundle.exe` exercises the embedded DLL. All four passed normal launch, wait and marker checksums. No loose input files appeared in the test directory during the waits. The demo writes a 128-byte notice to redirected stderr, which the verifier checks separately from the fixture output.

## Building and packing

Extract `app/ExeWrap.exe` from the official installer. The [generator](generate.py) uses `ExeWrap.exe basic.exe -o packed.exe` or `ExeWrap.exe host.exe basic.dll -o bundle.exe`. The [bundle checks](../../tools/README.md#native-application-bundles) run each package alone in a fresh directory with a one-process limit.

```powershell
python packers/exewrap/generate.py --output C:/Temp/exewrap-cases
python packers/exewrap/generate.py --verify-only
```
