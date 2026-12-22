# StosanPack

[Source](https://github.com/JannickStorme/StosanPack) · [Release](https://github.com/JannickStorme/StosanPack/releases/tag/v1.0.0) · [Windows ZIP](https://github.com/JannickStorme/StosanPack/releases/download/v1.0.0/StosanPack-ba42b40-x64.zip)

StosanPack compresses native x64 PE sections with LZMA. PackEngine can leave individual sections uncompressed if they would grow.

## Versions and fixtures

| Build | x86 EXE / DLL | amd64 EXE | amd64 DLL |
| --- | --- | --- | --- |
| [1.0.0](tools/1.0.0/bin/) | Explicitly rejected | [Passed](packed-fixtures/1.0.0/fixture-amd64-exe/) | [Passed](packed-fixtures/1.0.0/fixture-amd64-dll/) |

Both outputs pass normal launch, wait and marker checksums. The DLL preserves the original named and ordinal exports. The loader makes both fixtures larger. The writable string, code marker and repeated block remain visible on disk. Both packed headers have `DYNAMIC_BASE` clear and `NX_COMPAT` set.

## Building and packing

Extract `packengine.exe` from the release ZIP. The [generator](generate.py) uses `packengine.exe <input> <output>` with default settings. The retained files are direct PackEngine outputs.

```powershell
python packers/stosanpack/generate.py --output C:/Temp/stosanpack-cases
python packers/stosanpack/generate.py --verify-only
```
