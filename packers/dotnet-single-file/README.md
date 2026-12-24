# .NET Single-file

[Single-file deployment](https://learn.microsoft.com/en-us/dotnet/core/deploying/single-file/overview) · [SDK](https://dotnet.microsoft.com/download/dotnet/10.0) · [Bundle format](https://github.com/dotnet/runtime/tree/v10.0.0/src/installer/managed/Microsoft.NET.HostModel/Bundle) · [CLR inputs](../../fixtures/clr/)

The .NET SDK bundles the managed entry point and dependency into a native Windows apphost. Both profiles use the shared .NET 10 source and a version 6 bundle manifest.

| SDK | x86 | amd64 | ARM64 |
| --- | --- | --- | --- |
| 10.0.405 | [Both passed](packed-fixtures/10.0.405/fixture-net10.0-x86-exe/) | [Both passed](packed-fixtures/10.0.405/fixture-net10.0-amd64-exe/) | [Both passed](packed-fixtures/10.0.405/fixture-net10.0-arm64-exe/) |

- `bundle.exe` is framework-dependent. It needs a matching .NET 10 runtime and stores the assemblies uncompressed.
- `compressed.exe` includes the runtime, uses partial trimming and compresses both fixture assemblies. Native components may be extracted at launch.

The [generator](generate.py) checks the apphost machine and compares both `app.dll` and `MarkerLib.dll` to the original files byte for byte. Each EXE ran alone with the expected architecture, marker output and both wait modes. Tests used x64 Windows for x86 and amd64, and Windows ARM64 for ARM64.

## Building and packing

Use SDK 10.0.405 and NuGet access to publish. Verification needs Python 3 and the matching runtimes. Run from the repository root on x64 Windows.

```powershell
python packers/dotnet-single-file/generate.py --output C:/Temp/single
python packers/dotnet-single-file/generate.py --verify-only
python packers/dotnet-single-file/generate.py --arch arm64 --build-only --output C:/Temp/single
```

The cross-build checks file contents only. On Windows ARM64 use native Python and .NET. To check a fresh build, transfer the output tree and add `--input C:/Temp/single` to the command below.

```powershell
python packers/dotnet-single-file/generate.py --arch arm64 --verify-only
```
