# wrappe

[Repository](https://github.com/Systemcluster/wrappe) · [Release](https://github.com/Systemcluster/wrappe/releases/tag/v1.0.7) · [Windows download](https://github.com/Systemcluster/wrappe/releases/download/v1.0.7/wrappe.exe) · [1.0.0 download](https://github.com/Systemcluster/wrappe/releases/download/v1.0.0/wrappe.exe)

wrappe compresses an application directory with Zstandard. Its runner extracts the files into a versioned directory before starting the application.

## Versions and fixtures

| Build | x86 payload | amd64 payload | DLL as main program |
| --- | --- | --- | --- |
| [1.0.0](tools/1.0.0/bin/) | [Stock and bundled EXEs](packed-fixtures/1.0.0/fixture-x86-exe/) | [Stock and bundled EXEs](packed-fixtures/1.0.0/fixture-amd64-exe/) | Not tested as the main program |
| [1.0.7](tools/1.0.7/bin/) | [Stock and bundled EXEs](packed-fixtures/1.0.7/fixture-x86-exe/) | [Stock and bundled EXEs](packed-fixtures/1.0.7/fixture-amd64-exe/) | Both wrappers report Windows error 193 |

The stock Windows runner is amd64 for both architectures. Each `packed.exe` starts the shared EXE. Each `bundle.exe` also exercises the extracted DLL. All retained packages passed the normal and wait checks, including byte-for-byte recovery of the inputs in a clean profile.

## Windows ARM64

The [native 1.0.7 build](tools/1.0.7/bin/wrappe-arm64.exe) includes an ARM64 runner. The [standalone and bundled applications](packed-fixtures/1.0.7/fixture-arm64-exe/) passed normal, wait and byte-for-byte recovery checks. The bundled case exercises the native DLL through an ARM64 host.

Build the CLI from [v1.0.7](https://github.com/Systemcluster/wrappe/tree/v1.0.7) with Rust 1.95.0 and MSVC on Windows ARM64. Run `cargo build --release -p wrappe` at the source root. For local builds, set `--remap-path-prefix` for the checkout and Cargo cache in both `RUSTFLAGS` and `WRAPPE_TARGET_RUSTFLAGS_aarch64-pc-windows-msvc`. The nested runner build uses its own flags. The `--list-runners` output should include `aarch64-pc-windows-msvc`. Keep the result as `wrappe-arm64.exe` next to the stock CLI.

## Building and packing

With native Python on Windows ARM64 the generator selects the ARM64 build. On x64 Windows it covers both stock releases.

The [generator](generate.py) uses the default compression level and temporary extraction. It suppresses the runner's informational output so the [bundle checks](../../tools/README.md#native-application-bundles) can compare the fixture's console output directly.

```powershell
python packers/wrappe/generate.py --output C:/Temp/wrappe-cases
python packers/wrappe/generate.py --verify-only
```
