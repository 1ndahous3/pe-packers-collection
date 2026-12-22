# Packme

[Source](https://github.com/axxo1337/Packme) · [Releases](https://github.com/axxo1337/Packme/releases)

Packme is a command-line compressor for native amd64 executables. The release binaries include the launcher and need no extra DLLs.

## Versions and fixtures

| Release | amd64 EXE | amd64 DLL | x86 EXE and DLL |
| --- | --- | --- | --- |
| [0.1.0](https://github.com/axxo1337/Packme/releases/download/packme-v0.1.0/packme-windows-x64.exe) | [Passed](packed-fixtures/0.1.0/fixture-amd64-exe/) | Explicitly rejected | Explicitly rejected |
| [1.0.0](https://github.com/axxo1337/Packme/releases/download/packme-v1.0.0/packer.exe) | [Passed](packed-fixtures/1.0.0/fixture-amd64-exe/) | Output is an EXE without exports | Output is an amd64 EXE for both inputs |

Version 1.0.0 reports successful packing even for mismatched outputs. Those were excluded before execution. Both retained files passed normal execution, wait and marker checksums. Neither contains a complete marker. Both are larger than the original.

## Building and packing

Use the linked release CLIs in [tools](tools/) or build the matching tags with Visual Studio and the project's vcpkg manifest. The [generator](generate.py) invokes `-i basic.exe` in a fresh directory for each release. Both write `packed.exe`. Version 0.1.0 rejects the later `-o` option.

```powershell
python packers/packme/generate.py --output C:/Temp/packme
python packers/packme/generate.py --verify-only
```

Add `--version 0.1.0` or `--version 1.0.0` to select one release.
