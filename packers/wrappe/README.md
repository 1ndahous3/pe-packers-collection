# wrappe

[Repository](https://github.com/Systemcluster/wrappe) · [Release](https://github.com/Systemcluster/wrappe/releases/tag/v1.0.7) · [Windows download](https://github.com/Systemcluster/wrappe/releases/download/v1.0.7/wrappe.exe) · [1.0.0 download](https://github.com/Systemcluster/wrappe/releases/download/v1.0.0/wrappe.exe)

wrappe compresses an application directory with Zstandard. Its runner extracts the files into a versioned directory before starting the application.

## Versions and fixtures

| Build | x86 payload | amd64 payload | ARM64 payload | DLL as main program |
| --- | --- | --- | --- | --- |
| [1.0.0](tools/1.0.0/bin/) | [Stock and bundled EXEs](packed-fixtures/1.0.0/fixture-x86-exe/) | [Stock and bundled EXEs](packed-fixtures/1.0.0/fixture-amd64-exe/) | [Stock and bundled EXEs](packed-fixtures/1.0.0/fixture-arm64-exe/) | Not tested as the main program |
| [1.0.7](tools/1.0.7/bin/) | [Stock and bundled EXEs](packed-fixtures/1.0.7/fixture-x86-exe/) | [Stock and bundled EXEs](packed-fixtures/1.0.7/fixture-amd64-exe/) | [Stock and bundled EXEs](packed-fixtures/1.0.7/fixture-arm64-exe/) | x86 and amd64 report Windows error 193 |

Stock builds use amd64 runners for x86 and amd64 inputs. Local ARM64 builds use native runners. Each `packed.exe` starts the shared EXE. Each `bundle.exe` also exercises the extracted DLL. All retained packages passed the normal and wait checks, including byte-for-byte recovery of the inputs in a clean profile.

## Windows ARM64

Build the CLI from [v1.0.0](https://github.com/Systemcluster/wrappe/tree/v1.0.0) or [v1.0.7](https://github.com/Systemcluster/wrappe/tree/v1.0.7) with Rust and MSVC on Windows ARM64. For 1.0.0 the local build used `$env:CARGO_PROFILE_RELEASE_LTO = "false"`. Run `cargo build --release -p wrappe` at the source root. For local builds, set `--remap-path-prefix` for the checkout and Cargo cache in both `RUSTFLAGS` and `WRAPPE_TARGET_RUSTFLAGS_aarch64-pc-windows-msvc`. The nested runner build uses its own flags. The `--list-runners` output should include `aarch64-pc-windows-msvc`. Keep the result as `wrappe-arm64.exe` next to the stock CLI.

## Building and packing

With native Python on Windows ARM64 the generator selects the corresponding native build for both versions. On Windows x64 it covers both stock releases. Direct DLL launch was not tested on ARM64.

The [generator](generate.py) uses the default compression level and temporary extraction. It suppresses the runner's informational output so the [bundle checks](../../tools/README.md#native-application-bundles) can compare the fixture's console output directly.

```powershell
python packers/wrappe/generate.py --output C:/Temp/wrappe-cases
python packers/wrappe/generate.py --verify-only
```
