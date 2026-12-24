# Onepack

[Source](https://github.com/betterlua/onepack) · [Tested revision](https://github.com/betterlua/onepack/tree/bec7807717db767938c3d3b5fd9a453918f57dc3)

Onepack stores the entry filename in the launcher and appends a gzip-compressed tar archive. Each launch refreshes the extracted application in the local Onepack cache.

## Versions and fixtures

| Build | x86 | amd64 | ARM64 |
| --- | --- | --- | --- |
| [0.1.0, local ARM64 port](tools/0.1.0/bin/) | [EXE and application](packed-fixtures/0.1.0/fixture-x86-exe/) | [EXE and application](packed-fixtures/0.1.0/fixture-amd64-exe/) | [EXE and application](packed-fixtures/0.1.0/fixture-arm64-exe/) |

`packed.exe` starts the shared EXE. `bundle.exe` starts a host with the shared DLL as a dependency. Both passed normal launch, wait, marker checksums and byte-for-byte recovery on all three architectures.

## Building and packing

The [build helper](build.py) compiles one Windows runtime per CLI from a temporary source copy. It uses `LOCALAPPDATA` for the private test cache and `opt-level = 0` for `onepack_runtime`. The optimized ARM64 build failed to read `basic.exe` from the filename field (`InteriorNul`).

Install the matching Rust MSVC target and run the helper with `--arch x86`, `--arch amd64` or `--arch arm64`. Copy the results into [the tool directory](tools/0.1.0/bin/) as `onepack_bundler-x86.exe`, `onepack_bundler-amd64.exe` and `onepack_bundler.exe` respectively.

```powershell
python packers/onepack/build.py C:/src/onepack C:/Temp/onepack_bundler-x86.exe --arch x86
```

Use native 64-bit Python on Windows x64 for x86 and amd64, or on Windows ARM64 for ARM64. Generation also needs MSVC and the Windows SDK. The [generator](generate.py) selects the matching CLI and runtime.

```powershell
python packers/onepack/generate.py --output C:/Temp/onepack-cases
python packers/onepack/generate.py --verify-only
```
