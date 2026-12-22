# HNx App

[Repository](https://github.com/hydranix/HNxApp) · [Release](https://github.com/hydranix/HNxApp/releases/tag/v0.1.0) · [Windows download](https://github.com/hydranix/HNxApp/releases/download/v0.1.0/hnxpack.exe)

HNx App stores an application directory in a single EXE. The launcher extracts the application into a cache. Its architecture matches the selected entry point.

## Versions and fixtures

| Build | x86 | amd64 | DLL as main program |
| --- | --- | --- | --- |
| [0.1.0](tools/0.1.0/bin/) | [Stock and bundled EXEs](packed-fixtures/0.1.0/fixture-x86-exe/) | [Stock and bundled EXEs](packed-fixtures/0.1.0/fixture-amd64-exe/) | Both builds exit with code 1 at launch |

`packed.exe` contains the stock EXE. `bundle.exe` runs the dependency test with the matching DLL. All four passed normal launch, argument forwarding, wait and byte-for-byte recovery checks in fresh profiles.

## Building and packing

The [generator](generate.py) uses the CLI's default Zstandard codec and checks each package with `hnxpack verify`. Its temporary JSON config enables argument forwarding and waits for the application. The [bundle checks](../../tools/README.md#native-application-bundles) redirect the cache under a fresh `%TEMP%` for each run.

```powershell
python packers/hnxapp/generate.py --output C:/Temp/hnxapp-cases
python packers/hnxapp/generate.py --verify-only
```
