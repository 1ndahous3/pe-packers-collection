# LibZ

[Project](https://github.com/MiloszKrajewski/LibZ) · [NuGet](https://www.nuget.org/packages/LibZ.Tool/1.2.0) · [Package](https://api.nuget.org/v3-flatcontainer/libz.tool/1.2.0/libz.tool.1.2.0.nupkg) · [CLR inputs](../../fixtures/clr/)

LibZ packs `MarkerLib.dll` into a Deflate-compressed `.libz` container. The .NET Framework 4.0 `app.exe` carries that container and registers it at startup.

| Version | AnyCPU | x86 | amd64 |
| --- | --- | --- | --- |
| [1.2.0](tools/1.2.0/bin/) | [Passed](packed-fixtures/1.2.0/fixture-net40-anycpu-exe/) | [Passed](packed-fixtures/1.2.0/fixture-net40-x86-exe/) | [Passed](packed-fixtures/1.2.0/fixture-net40-amd64-exe/) |

Each `bundle.exe` ran alone on x64 Windows. The embedded library matched the original byte for byte. Normal launch, both wait modes and all marker and architecture checks passed.

## Building and packing

Run the [generator](generate.py) with Python and .NET Framework 4.x on x64 Windows. It uses `tools/libz.exe` from the NuGet package. The `add`, `inject-libz` and `instrument --libz-resources` steps run on temporary copies. Only the resulting EXE is needed to run the application.

```powershell
python packers/libz/generate.py --output C:/Temp/libz
python packers/libz/generate.py --verify-only
```
