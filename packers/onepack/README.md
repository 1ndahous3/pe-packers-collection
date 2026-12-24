# Onepack

[Source](https://github.com/betterlua/onepack) · [Tested revision](https://github.com/betterlua/onepack/tree/bec7807717db767938c3d3b5fd9a453918f57dc3)

Onepack stores the entry filename in the launcher and appends a gzip-compressed tar archive. Each launch refreshes the extracted application in the local Onepack cache.

## Versions and fixtures

| Build | ARM64 |
| --- | --- |
| [0.1.0, local ARM64 port](tools/0.1.0/bin/) | [EXE and application with DLL](packed-fixtures/0.1.0/fixture-arm64-exe/) |

`packed.exe` starts the shared EXE. `bundle.exe` starts a host with the shared DLL as a dependency. Both passed normal launch, wait, marker checksums and byte-for-byte recovery on Windows ARM64.

## Building and packing

The [build helper](build_arm64.py) compiles the Rust runtime from source, registers it as the sole `windows-arm64` target and makes the runtime respect the test profile's `LOCALAPPDATA`. The optimized runtime failed to read `basic.exe` from its fixed filename field (`InteriorNul`). Setting `opt-level = 0` only for `onepack_runtime` fixed both cases. The helper works on a temporary copy of the linked checkout. Use Rust for ARM64 MSVC, native ARM64 Python, MSVC and the Windows SDK.

```powershell
python packers/onepack/build_arm64.py C:/src/onepack C:/Temp/onepack_bundler.exe
```

Copy the result to [the tool directory](tools/0.1.0/bin/). The [generator](generate.py) uses a fresh profile for each launch.

```powershell
python packers/onepack/generate.py --output C:/Temp/onepack-cases
python packers/onepack/generate.py --verify-only
```
