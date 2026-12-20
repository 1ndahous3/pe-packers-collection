# SimplePack

[SUN DVD](https://archive.org/details/cracklb-2010) · [Original distribution](tools/1.3/SimplePack%201.3%20Final.rar)

SimplePack 1.3 Final is a Win32 EXE compressor with two packing methods.

## Versions and fixtures

| Version | x86 EXE | x86 DLL | amd64 EXE | amd64 DLL |
| --- | --- | --- | --- | --- |
| [1.3 Final](tools/1.3/bin/) | [Both methods pass](packed-fixtures/1.3/fixture-x86-exe/) | DLL unsupported | Rejected as an invalid Win32 image | DLL unsupported |

Method 1 (`m1.exe`) adds a `.spack` section. Method 2 (`m2.exe`) produces one unnamed section. Both pass normal execution, `--wait` and all four marker checks. Neither contains a complete plaintext marker on disk. Rejections were checked with the default Method 2.

## Building and packing

The DVD archive under `ANALYZE_L@B/Packers/` includes `sources/spack.asm` and the ready-to-run `spack.exe`. The [generator](generate.py) opens a fresh copy of the shared x86 EXE for each method, leaves the other options at their defaults and clicks Pack.

```powershell
python packers/simplepack/generate.py --output C:/Temp/simplepack-cases
python packers/simplepack/generate.py --verify-only
```
