# dePack

[SUN DVD](https://archive.org/details/cracklb-2010) · [Original distribution](tools/0/dePACK%20%2B%20SRC.rar)

This Delphi packer compresses PE sections with aPLib. The distribution identifies aPLib as 0.20 and gives no release number for dePack itself.

## Versions and fixtures

| Version | x86 EXE | x86 DLL | amd64 EXE and DLL |
| --- | --- | --- | --- |
| [Unknown (0)](tools/0/bin/) | [Fixed-base copy passes](packed-fixtures/0/fixture-x86-exe/) | DLL initialization failed in rundll32 | Import directory points outside the stored section data. Execution skipped. |

The stock x86 EXE failed with `0xc0000005` after packing. dePack removes base relocations and uses addresses calculated from the preferred image base. The retained EXE passes normal execution, `--wait` and all marker checks. Only the ASCII marker in `.rdata` remains intact on disk. A fixed base did not resolve DLL initialization.

## Building and packing

The DVD archive under `ANALYZE_L@B/Packers/` includes `depack.exe` and the Delphi project `SRC/depack.dpr`. The [generator](generate.py) clears `DYNAMIC_BASE` on a temporary x86 EXE copy, verifies it, clicks Pack and selects that copy. dePack replaces the selected file and creates a backup. Only the verified EXE is retained.

```powershell
python packers/depack/generate.py --output C:/Temp/depack-cases
python packers/depack/generate.py --verify-only
```
