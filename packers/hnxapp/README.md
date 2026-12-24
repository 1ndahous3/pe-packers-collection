# HNx App

[Repository](https://github.com/hydranix/HNxApp) · [Release](https://github.com/hydranix/HNxApp/releases/tag/v0.1.0) · [Windows download](https://github.com/hydranix/HNxApp/releases/download/v0.1.0/hnxpack.exe)

HNx App stores an application directory in a single EXE. The launcher extracts the application into a cache. The retained launchers match the entry point architecture.

## Versions and fixtures

| Build | x86 | amd64 | ARM64 |
| --- | --- | --- | --- |
| [0.1.0](tools/0.1.0/bin/) | [Stock and bundled EXEs](packed-fixtures/0.1.0/fixture-x86-exe/) | [Stock and bundled EXEs](packed-fixtures/0.1.0/fixture-amd64-exe/) | [Stock and bundled EXEs](packed-fixtures/0.1.0/fixture-arm64-exe/) |

`packed.exe` contains the stock EXE. `bundle.exe` runs the dependency test with the matching DLL. All listed packages passed normal launch, argument forwarding, wait and byte-for-byte recovery checks in fresh profiles. As a main program, a DLL exited with code 1 on x86 and amd64. That case was not tested on ARM64.

## Building and packing

The release CLI embeds x86 and x64 launchers and [falls back to x64 for ARM64](https://github.com/hydranix/HNxApp/tree/v0.1.0). For a native ARM64 launcher, build the unmodified v0.1.0 source with CMake and MSVC (tested with 4.3.2 and 14.51) and copy `build/src/stub/Release/hnxstub.exe` to `tools/0.1.0/bin/hnxstub-arm64.exe`.

```powershell
cmake -S . -B build -G "Visual Studio 18 2026" -A ARM64 -T host=x64 -DHNX_STUB_ONLY=ON
cmake --build build --config Release --target hnxstub
```

With native Python on Windows ARM64 the [generator](generate.py) passes `--stub hnxstub-arm64.exe` to the original CLI. On x64 Windows it uses the built-in launchers for x86 and amd64. It uses the CLI's default Zstandard codec and checks each package with `hnxpack verify`. Its temporary JSON config enables argument forwarding and waits for the application. The [bundle checks](../../tools/README.md#native-application-bundles) redirect the cache under a fresh `%TEMP%` for each run.

```powershell
python packers/hnxapp/generate.py --output C:/Temp/hnxapp-cases
python packers/hnxapp/generate.py --verify-only
```
