# BoxedApp Packer

[Vendor](https://www.softanics.com/boxedapp/packer) · [Archived 2.3.5.0 demo](https://web.archive.org/web/20111004222909id_/http://boxedapp.com/download/BoxedAppPackerDemoSetup_2_3_5_0.exe) · [Product comparison](https://www.softanics.com/boxedapp/docs/product-comparison)

BoxedApp packages native applications with a virtual file system. For the dependency test the host expects `basic.dll` next to its executable. Each package is tested alone in a clean directory.

## Versions and fixtures

| Build | x86 | amd64 |
| --- | --- | --- |
| [2.3.5.0 demo](tools/2.3.5.0-demo/bin/) | [EXE and application](packed-fixtures/2.3.5.0-demo/fixture-x86-exe/) | [EXE and application](packed-fixtures/2.3.5.0-demo/fixture-amd64-exe/) |

`packed.exe` wraps the shared EXE. `bundle.exe` includes the matching host and virtual DLL. Normal output, wait modes and marker checksums passed. All four markers remain visible in the packages. No separate input files were observed in the test directory during the wait checks.

**Demo prompt.** Each launch asks whether to open the purchase page. Choose **No**. The [generator](generate.py) does this only for the matching prompt owned by the test process.

## Building and packing

Extract `BoxedAppPackerConsole.exe` and `EXEPacker.dll` from the demo's `app` directory with [innoextract](https://constexpr.org/innoextract/). The generator writes a disposable project for each shared fixture. Use Python 3 on an interactive Windows desktop with MSVC and the Windows SDK for the dependency hosts.

```powershell
python packers/boxedapp-packer/generate.py --output C:/Temp/boxedapp
python packers/boxedapp-packer/generate.py --verify-only
```
