# upxz

[Windows x64 download](https://github.com/ljh-sh/upxz/releases/download/v0.4.0/upxz-x86_64-pc-windows-msvc.tar.xz) · [Source](https://github.com/ljh-sh/upxz/tree/v0.4.0) · [Windows launcher](https://github.com/ljh-sh/upxz/tree/v0.4.0/winstub)

upxz packages one executable. Its Windows launcher writes the original PE to a temporary file, passes the arguments to it and waits for it to exit.

## Versions and fixtures

| Version | x86 input | amd64 input | DLL |
| --- | --- | --- | --- |
| [0.4.0](tools/0.4.0/bin/) | [Zstandard and gzip](packed-fixtures/0.4.0/fixture-x86-exe/) | [Zstandard and gzip](packed-fixtures/0.4.0/fixture-amd64-exe/) | No library output |

Both directories refer to the **input** architecture. All launchers are amd64, including those that run the x86 EXE. Normal and wait modes, marker checksums and byte comparison of the extracted EXE passed for both codecs. No complete marker appeared in the packages.

## Building and packing

Extract `upxz.exe` from the official release. Use `upxz -c basic.exe -o zstd.exe` for the default codec or `upxz -c --gz basic.exe -o gzip.exe` for gzip. The [generator](generate.py) runs both commands and checks the temporary EXE during `--wait`.

```powershell
python packers/upxz/generate.py --output C:/Temp/upxz
python packers/upxz/generate.py --verify-only
```
