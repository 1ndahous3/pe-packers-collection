# ExeCompress

[Project](https://github.com/sorainnosia/execompress) · [Tested revision](https://github.com/sorainnosia/execompress/tree/257c076ee19d35a549f55931e570063d816bc954) · [Original launcher](https://github.com/sorainnosia/execompress/blob/257c076ee19d35a549f55931e570063d816bc954/stub_loader/src/main.rs)

ExeCompress builds a Rust launcher for each package. It extracts the selected EXE and any extra files into a temporary directory, starts the EXE and waits for it.

## Versions and fixtures

| Build | x86 input | amd64 input | ARM64 input |
| --- | --- | --- | --- |
| [0.1.0 with test argument forwarding](tools/0.1.0-wait/bin/) | [EXE and application](packed-fixtures/0.1.0-wait/fixture-x86-exe/) | [EXE and application](packed-fixtures/0.1.0-wait/fixture-amd64-exe/) | [EXE and application](packed-fixtures/0.1.0-wait/fixture-arm64-exe/) |

**Modified launcher.** The upstream launcher drops all arguments. The [generator](generate.py) adds forwarding of only `--wait` and `--dll-wait` in a temporary source copy. On ARM64 it also replaces `file.close()` with `drop(file)`. The upstream code ignores the close result, and `close-file` depends on `winapi 0.2.8`, which lacks ARM64 pointer types. The CLI and shared inputs are unchanged.

The x86 and amd64 inputs use an amd64 launcher. ARM64 inputs use a native ARM64 launcher. `packed.exe` contains the shared EXE and `bundle.exe` includes the matching host and DLL. Normal output, wait modes, marker checksums and byte comparison of extracted inputs passed. No complete marker was visible on disk in the packages.

## Building and packing

Use the linked checkout, native Python, the Windows SDK and the Rust MSVC toolchain for the host. The included amd64 CLI runs on both hosts. To rebuild the CLI, run `cargo build --release` in the checkout on x64 Windows. On Windows ARM64 use native Cargo (tested with Rust 1.95.0) to build the launchers. The generator rebuilds the launcher in a fresh directory for each case, selects Zstandard and requests temporary file cleanup.

```powershell
$cargoHome = if ($env:CARGO_HOME) { $env:CARGO_HOME } else { Join-Path $HOME '.cargo' }
$env:CARGO_ENCODED_RUSTFLAGS = "--remap-path-prefix=$HOME=home$([char]31)--remap-path-prefix=$cargoHome=cargo"
$env:CFLAGS_x86_64_pc_windows_msvc = "/experimental:deterministic /pathmap:$HOME=."
$env:CFLAGS_aarch64_pc_windows_msvc = "/experimental:deterministic /pathmap:$cargoHome=cargo"
$env:EXECOMPRESS_SOURCE = 'C:\src\execompress'
python packers/execompress/generate.py --output C:/Temp/execompress
python packers/execompress/generate.py --verify-only
```
