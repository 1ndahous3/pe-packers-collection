# ZSTD-PE-Packer

[Source](https://github.com/mikoto52/zstd-pe-packer) · [Release](https://github.com/mikoto52/zstd-pe-packer/releases/tag/v1.0.2) · [Windows ZIP](https://github.com/mikoto52/zstd-pe-packer/releases/download/v1.0.2/zpp-1.0.2.zip)

ZSTD-PE-Packer (`zpp`) compresses native PE images with Zstandard. The tested launcher stores the payload in a `.zpp` section.

## Versions and fixtures

| Build | x86 EXE | amd64 EXE | x86 / amd64 DLL |
| --- | --- | --- | --- |
| [1.0.1](tools/1.0.1/bin/) | amd64 wrapper, excluded before launch | [Passed](packed-fixtures/1.0.1/fixture-amd64-exe/) | Both outputs are amd64 EXEs |
| [1.0.2](tools/1.0.2/bin/) | amd64 wrapper exits with `0xc0000005` | [Passed](packed-fixtures/1.0.2/fixture-amd64-exe/) | Both outputs are amd64 EXEs |

Both amd64 EXEs pass normal launch, `--wait` and marker checksums. Each launcher exports `calloc`, `free` and `malloc` at ordinals 1–3. The shared input has no exports. The [generator](generate.py) checks this exact difference locally.

## Building and packing

Extract `zpp.exe` from the [1.0.1 ZIP](https://github.com/mikoto52/zstd-pe-packer/releases/download/v1.0.1/zpp-1.0.1.zip) or the 1.0.2 release above. Select `--version 1.0.1` for the older release. The default is 1.0.2. Run `zpp.exe fixture.exe -o packed.exe` with the default compression level, or use the generator from the collection root.

```powershell
python packers/zstd-pe-packer/generate.py --output C:/Temp/zstd-pe-packer-cases
python packers/zstd-pe-packer/generate.py --verify-only
```
