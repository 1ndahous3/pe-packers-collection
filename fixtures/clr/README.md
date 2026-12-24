# Managed PE fixtures

[Shared C# source](src/Fixture.cs) · [Marker bytes](markers.json) · [Reference hashes](bin/manifest.json) · [Build and verification](fixture.py)

| Target | Inputs | Runtime |
| --- | --- | --- |
| [Framework 4.0](bin/net40/) | AnyCPU, x86 and amd64 | .NET Framework 4.x on x64 Windows |
| [.NET 10](bin/net10.0/) | x86, amd64 and ARM64 | Matching Windows .NET 10 runtime |

`basic.exe` is a standalone Framework assembly. `app.exe` calls `MarkerLib.dll` in both profiles. On .NET 10 the EXE is a native apphost and `app.dll` contains the managed entry point. Keep the adjacent runtime and dependency JSON files with the original host. AnyCPU runs as x64 in our Framework checks.

Each managed input verifies its own UTF-16 string, byte array and manifest resource before printing success. The program reports the process architecture. `--wait` pauses after all checks. `--dll-wait` pauses in the library after its check, before the EXE reports success.

## Build and verify

Use the [.NET 10 SDK](https://dotnet.microsoft.com/download/dotnet/10.0) on Windows. The reference build uses SDK 10.0.405. Restore needs NuGet access for the Framework reference assemblies and cross-target hosts. Run from the repository root with Python 3.

```powershell
python fixtures/clr/fixture.py --build --bin C:/Temp/clr-baseline
python fixtures/clr/fixture.py --bin C:/Temp/clr-baseline
python fixtures/clr/fixture.py
python fixtures/clr/fixture.py --profile net40 --arch anycpu
```

Without `--bin`, commands use the retained originals. Builds refuse to overwrite differing files. The x64 host checks Framework and the x86 and amd64 .NET 10 profiles. Run the following on Windows ARM64 with native Python and .NET. A portable runtime can be selected with `DOTNET_ROOT_ARM64`.

```powershell
python fixtures/clr/fixture.py --arch arm64
```

Verification checks hashes, original markers, process output, normal exit, sustained waits and the Windows [Application log](../README.md#checking-dll-unload). The DLL is exercised through its managed caller.
