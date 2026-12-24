# Warp

[Repository](https://github.com/dgiagio/warp) · [Windows CLI](https://github.com/dgiagio/warp/releases/download/v0.3.0/windows-x64.warp-packer.exe) · [Tagged source](https://github.com/dgiagio/warp/tree/v0.3.0)

Warp compresses a directory and embeds it in a runner. On Windows the runner extracts into the local application data cache and starts the selected executable.

## Versions and fixtures

| Build | x86 payload | amd64 payload | ARM64 payload |
| --- | --- | --- | --- |
| [0.3.0](tools/0.3.0/bin/) | [Both EXEs pass](packed-fixtures/0.3.0/fixture-x86-exe/) | [Both EXEs pass](packed-fixtures/0.3.0/fixture-amd64-exe/) | [Both EXEs pass](packed-fixtures/0.3.0/fixture-arm64-exe/) |

The release uses an amd64 wrapper for x86 and amd64 inputs. ARM64 cases use a native ARM64 runner. A DLL as the main program failed with Windows error 193 on x86 and amd64. This mode was not tested on ARM64. `packed.exe` contains the stock EXE. `bundle.exe` loads the bundled DLL and exercises its exports. Both pass normal and wait checks in fresh profiles. Extracted inputs match byte for byte and no complete marker is visible in the wrappers.

[0.1.0](https://github.com/dgiagio/warp/releases/tag/v0.1.0) fetches a separate runner when the local cache is empty. The first attempt to package the x86 EXE timed out after 30 seconds.

## Building and packing

The [generator](generate.py) uses the release CLI on x64 Windows. Native Python on Windows ARM64 selects `windows-arm64.warp-packer.exe` and `--arch windows-arm64`. The [ARM64 build patch](windows-arm64.patch) makes the CLI embed only the native runner and drops two unused CLI dependencies. The runner source is unchanged.

Apply the patch at the root of v0.3.0. With Rust 1.95.0 for Windows ARM64, the optimized runner failed to read `basic.exe` with `InteriorNul`. Building just the runner at optimization level 0 fixed both cases. Rename `target/release/warp-packer.exe` to `windows-arm64.warp-packer.exe` after building.

```powershell
$env:RUSTFLAGS = "--remap-path-prefix=$HOME=home --remap-path-prefix=$PWD=build"
$env:CARGO_PROFILE_RELEASE_STRIP = "symbols"
cargo build --release --config profile.release.package.warp-runner.opt-level=0 -p warp-runner
cargo build --release --locked --config profile.release.package.warp-runner.opt-level=0 -p warp-packer
```

See the [shared bundle checks](../../tools/README.md) for build prerequisites and verification.

```powershell
python packers/warp/generate.py --output C:/Temp/warp-cases
python packers/warp/generate.py --verify-only
```
