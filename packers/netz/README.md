# .NETZ

[Source](https://github.com/madebits/msnet-netz-compressor) · [Framework 4 release](https://github.com/madebits/msnet-netz-compressor/releases/download/v0.4.8/netz-bin-40.zip) · [CLR inputs](../../fixtures/clr/)

.NETZ wraps a managed EXE and optionally embeds its dependencies. The retained .NET Framework 4.0 cases use the default compression provider.

| Version | AnyCPU | x86 | amd64 |
| --- | --- | --- | --- |
| [0.4.8](tools/0.4.8/bin/) | [Both](packed-fixtures/0.4.8/fixture-net40-anycpu-exe/) | [Both](packed-fixtures/0.4.8/fixture-net40-x86-exe/) | [Both](packed-fixtures/0.4.8/fixture-net40-amd64-exe/) |

`packed.exe` contains the standalone EXE. `bundle.exe` also carries the library. All original assemblies were recovered byte for byte from the compressed resources. Normal launch, marker checks and all applicable waits passed without adjacent DLLs. The tool warned about assembly inspection for amd64 during packing. The resulting programs ran as x64.

## Building and packing

Use the [generator](generate.py) on x64 Windows with .NET Framework 4.x. The `-pl` option selects the platform, `-z` embeds the compression library and `-s` includes the application dependency.

```powershell
python packers/netz/generate.py --output C:/Temp/netz
python packers/netz/generate.py --verify-only
```
