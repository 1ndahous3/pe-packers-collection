# Packter

[Source](https://github.com/arsium/Packter) · [Release](https://github.com/arsium/Packter/releases/tag/1) · [Windows ZIP](https://github.com/arsium/Packter/releases/download/1/Packter.zip)

Packter applies LZMA compression to the `.text` section. It adds `.pack` and `.stub` to the input PE.

## Versions and fixtures

| Release | x86 EXE | amd64 EXE | x86 / amd64 DLL |
| --- | --- | --- | --- |
| [1](tools/1/bin/) | Exits with `0xc0000005` | [Passed](packed-fixtures/1/fixture-amd64-exe/) | RunDLL reports DLL initialization failure |

Packter writes all four outputs. Only the amd64 EXE passed normal execution, `--wait` and marker checksums. Its code marker disappears from the file while the three markers outside `.text` remain intact.

## Building and packing

Extract both files from `win-x64` in the release ZIP. The [generator](generate.py) runs `Packter.exe fixture.exe stub.bin packed.exe` with the supplied stub and verifies the result before saving.

```powershell
python packers/packter/generate.py --output C:/Temp/packter-cases
python packers/packter/generate.py --verify-only
```
