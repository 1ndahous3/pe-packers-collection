# QuickPack NT

[SUN DVD](https://archive.org/details/cracklb-2010) · [Original distribution](tools/0.1-alpha/QuickPack%200.1.rar)

QuickPack NT is a Win32 EXE compressor. Its `data/loader3.inc` is byte-identical to `sources/inc/loader3.inc` in [SimplePack 1.3](../simplepack/). Both QuickPack NT and SimplePack Method 2 produce a single unnamed section on this fixture.

## Versions and fixtures

| Version | x86 EXE | x86 DLL | amd64 EXE | amd64 DLL |
| --- | --- | --- | --- | --- |
| [0.1 alpha](tools/0.1-alpha/bin/) | [Normal and wait pass](packed-fixtures/0.1-alpha/fixture-x86-exe/) | DLL unsupported | Rejected as an invalid Win32 image | DLL unsupported |

Two default runs produced different bytes. Both passed all four marker checks at runtime. No complete plaintext marker remains on disk.

## Building and packing

The DVD archive in `ANALYZE_L@B/Packers/` includes `qpack.asm` and `qpack.exe`. The [generator](generate.py) opens a temporary copy of the shared x86 EXE and clicks Pack with the default settings.

```powershell
python packers/quickpack-nt/generate.py --output C:/Temp/quickpack-nt-cases
python packers/quickpack-nt/generate.py --verify-only
```
