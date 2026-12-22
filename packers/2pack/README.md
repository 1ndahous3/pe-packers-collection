# 2pack

[Source](https://github.com/alternat0r/2pack) · [Windows release](https://github.com/alternat0r/2pack/releases/tag/v1.35.0)

2pack uses LZMA with an optional branch conversion filter (BCJ) and separate x86 and amd64 launchers.

## Versions and fixtures

| Build | x86 EXE | amd64 EXE | x86 / amd64 DLL |
| --- | --- | --- | --- |
| [1.35.0](tools/1.35.0/bin/) | [Both profiles](packed-fixtures/1.35.0/fixture-x86-exe/) | [Both profiles](packed-fixtures/1.35.0/fixture-amd64-exe/) | Produces EXE wrappers for both inputs |

`packed.exe` uses the default BCJ filter. `no-bcj.exe` uses plain LZMA. All four EXEs pass normal launch, wait and marker checksums. No complete marker is visible on disk. Both profiles yield the same aligned file size for a given architecture. The final section name varies between runs.

## Building and packing

Keep `2pack.exe`, `stub32.exe` and `stub64.exe` from the same release together. The [generator](generate.py) runs `2pack.exe fixture.exe -o packed.exe`, then repeats with `--no-bcj` and a separate output.

```powershell
python packers/2pack/generate.py --output C:/Temp/2pack-cases
python packers/2pack/generate.py --verify-only
```
