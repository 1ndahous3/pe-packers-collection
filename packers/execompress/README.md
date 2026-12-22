# ExeCompress

[Project](https://github.com/sorainnosia/execompress) · [Tested revision](https://github.com/sorainnosia/execompress/tree/257c076ee19d35a549f55931e570063d816bc954) · [Original launcher](https://github.com/sorainnosia/execompress/blob/257c076ee19d35a549f55931e570063d816bc954/stub_loader/src/main.rs)

ExeCompress builds a Rust launcher for each package. It extracts the selected EXE and any extra files into a temporary directory, starts the EXE and waits for it.

## Versions and fixtures

| Build | x86 input | amd64 input |
| --- | --- | --- |
| [0.1.0 with test argument forwarding](tools/0.1.0-wait/bin/) | [EXE and application](packed-fixtures/0.1.0-wait/fixture-x86-exe/) | [EXE and application](packed-fixtures/0.1.0-wait/fixture-amd64-exe/) |

**Modified launcher.** The upstream launcher drops all arguments. The [generator](generate.py) adds forwarding of only `--wait` and `--dll-wait` in a temporary source copy. The CLI and shared inputs are unchanged.

All wrappers are amd64. `packed.exe` contains the shared EXE and `bundle.exe` includes the matching host and DLL. Normal output, wait modes, marker checksums and byte comparison of extracted inputs passed. No complete marker was visible on disk in the packages.

## Building and packing

Use the linked checkout, Python 3 and an amd64 Rust MSVC toolchain with the Windows SDK. Set both variables below before building the CLI and generating cases to remap the user profile in Rust and C diagnostics. In the upstream checkout run `cargo build --release --locked`. The generator rebuilds the launcher in a fresh directory for each case, selects Zstandard and requests temporary file cleanup.

```powershell
$env:CARGO_ENCODED_RUSTFLAGS = "--remap-path-prefix=$HOME=."
$env:CFLAGS_x86_64_pc_windows_msvc = "/experimental:deterministic /pathmap:$HOME=."
$env:EXECOMPRESS_SOURCE = 'C:\src\execompress'
python packers/execompress/generate.py --output C:/Temp/execompress
python packers/execompress/generate.py --verify-only
```
