# uSFX

[Source](https://github.com/sekzerd/uSFX) · [Tested revision](https://github.com/sekzerd/uSFX/tree/33809c9963b0cae9102874ed2b7984812242cd19) · [Build rules](https://github.com/sekzerd/uSFX/blob/33809c9963b0cae9102874ed2b7984812242cd19/xmake.lua)

uPack combines a native C++ launcher, an entry program name and a ZIP archive. uSFX extracts the folder, runs the entry program and waits for it to exit. The same author's [rSFX](../rsfx/) is a separate Rust implementation.

## Versions and fixtures

| Build | x86 | amd64 | ARM64 |
| --- | --- | --- | --- |
| [2.0.0 with test arguments](tools/2.0.0-wait/bin/) | [EXE and application](packed-fixtures/2.0.0-wait/fixture-x86-exe/) | [EXE and application](packed-fixtures/2.0.0-wait/fixture-amd64-exe/) | [EXE and application](packed-fixtures/2.0.0-wait/fixture-arm64-exe/) |

**Modified launcher.** Stock uSFX rejects unknown arguments. The [test change](fixture-args.patch) forwards only `--wait` and `--dll-wait` to the [reporter](../../tools/bundle_report.c). uPack is unchanged.

`packed.exe` contains the shared EXE. `bundle.exe` contains the matching host and DLL. All packages passed normal output, wait modes, marker checksums and byte comparison of extracted inputs. No complete marker was visible in the packages.

## Building and packing

Use the linked checkout and apply `fixture-args.patch` at its root with `git apply`. Build uPack for x64 and uSFX for each target using the source lists in `xmake.lua`, including the bundled zlib and minizip. The tested build used MSVC 14.51, C17, C++17 and `/MT /O2`. Name each module `uSFX-<arch>.exe`.

For ARM64 use the x64-hosted ARM64 compiler (`Hostx64/arm64`). The native ARM64 compiler in MSVC 14.51.36231 failed with C1001 while compiling `ufsx_archive.cpp`.

The [generator](generate.py) selects ARM64 with native Python on Windows ARM64 and x86 plus amd64 on x64 Windows. Generation requires MSVC and the Windows SDK. Verification uses `-q` to omit the progress messages.

```powershell
python packers/usfx/generate.py --output C:/Temp/usfx
python packers/usfx/generate.py --verify-only
```
