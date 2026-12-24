# WinAppImg

[Repository](https://github.com/TRSSo/win-appimg) · [Release](https://github.com/TRSSo/win-appimg/releases/tag/v0.0.4) · [Windows x64 download](https://github.com/TRSSo/win-appimg/releases/download/v0.0.4/win-appimg-cli-windows-x64.exe)

WinAppImg wraps a DwarFS image in a Windows executable. The normal launcher uses WinFsp. These cases exercise its built-in compatibility mode, which extracts the files to a temporary directory.

## Versions and fixtures

| Release | x86 payload | amd64 payload | ARM64 payload |
| --- | --- | --- | --- |
| [0.0.4](tools/0.0.4/bin/) | [Stock and bundled EXEs](packed-fixtures/0.0.4/fixture-x86-exe/) | [Stock and bundled EXEs](packed-fixtures/0.0.4/fixture-amd64-exe/) | [Stock and bundled EXEs](packed-fixtures/0.0.4/fixture-arm64-exe/) |

The release tag is `v0.0.4`, but the project still reports `v0.0.3`. The x86 and amd64 cases use the published x64 launcher. The ARM64 CLI and launcher were built locally. Each `packed.exe` starts the stock EXE. Each `bundle.exe` also exercises the matching DLL. All passed normal and wait checks with exact recovery of the original files. Using the DLL as the main program failed on x86 and amd64 and was not tested on ARM64.

## Building and packing

To rebuild the ARM64 CLI from [v0.0.4](https://github.com/TRSSo/win-appimg/tree/v0.0.4), use ARM64 MSVC Rust (tested with 1.95.0) and `7z` on PATH. The upstream post-build step packages the runtime dependencies into the CLI. The generated fixtures omit them.

```powershell
$env:CARGO_PROFILE_RELEASE_LTO = "false"
$env:CARGO_PROFILE_RELEASE_CODEGEN_UNITS = "16"
$env:CARGO_PROFILE_RELEASE_STRIP = "symbols"
cargo build --locked --release --no-default-features --features launcher,cli,post_build
.\target\release\post_build.exe
```

Copy `target/release/win-appimg-cli.exe` to [the tool directory](tools/0.0.4/bin/) as `win-appimg-cli-windows-arm64.exe`. From the collection root, use native Python on Windows ARM64 for ARM64 or Windows x64 for x86 and amd64.

Use a test machine without the WinAppImg runtime. When launching a sample manually, choose **Cancel** at **Install dependency**, then **OK** at **Compatibility mode**. The [generator](generate.py) handles these two English dialogs only in the test process. It passes `--no-depend --show-console` and uses the [bundle checks](../../tools/README.md#native-application-bundles). Mounting through WinFsp was not tested.

```powershell
python packers/win-appimg/generate.py --output C:/Temp/win-appimg-cases
python packers/win-appimg/generate.py --verify-only
```
