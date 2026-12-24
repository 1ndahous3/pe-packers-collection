# upxz

[Windows x64 download](https://github.com/ljh-sh/upxz/releases/download/v0.4.0/upxz-x86_64-pc-windows-msvc.tar.xz) · [Source](https://github.com/ljh-sh/upxz/tree/v0.4.0) · [Windows launcher](https://github.com/ljh-sh/upxz/tree/v0.4.0/winstub)

upxz packages one executable. Its Windows launcher writes the original PE to a temporary file, passes the arguments to it and waits for it to exit.

## Versions and fixtures

| Version | x86 input | amd64 input | ARM64 input | DLL |
| --- | --- | --- | --- | --- |
| [0.4.0](tools/0.4.0/bin/) | [Zstandard and gzip](packed-fixtures/0.4.0/fixture-x86-exe/) | [Zstandard and gzip](packed-fixtures/0.4.0/fixture-amd64-exe/) | [Zstandard and gzip](packed-fixtures/0.4.0/fixture-arm64-exe/) | No library output |

The x86 and amd64 inputs use an amd64 launcher. The ARM64 input uses a native ARM64 launcher. Normal and wait modes, marker checksums and byte comparison of the extracted EXE passed for both codecs. No complete marker appeared in the packages.

## Building and packing

On x64 Windows use the release `upxz.exe`. On Windows ARM64 the generator uses `upxz-arm64.exe`, built from the unmodified tag with Rust 1.95.0 and MSVC. Run these commands in the source checkout to rebuild it, then rename `target/release/upxz.exe`.

```powershell
$env:RUSTFLAGS = "--remap-path-prefix=$HOME=home --remap-path-prefix=$PWD=build"
$env:CFLAGS_aarch64_pc_windows_msvc = "/experimental:deterministic /pathmap:$HOME=home"
cargo build --locked --release -p upxz
```

From the CLI, use `upxz -c basic.exe -o zstd.exe` for the default codec or `upxz -c --gz basic.exe -o gzip.exe` for gzip. The [generator](generate.py) runs both commands and checks the temporary EXE during `--wait`.

```powershell
python packers/upxz/generate.py --output C:/Temp/upxz
python packers/upxz/generate.py --verify-only
```
