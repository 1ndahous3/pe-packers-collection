# Costura.Fody

[Project](https://github.com/Fody/Costura) · [NuGet](https://www.nuget.org/packages/Costura.Fody/6.2.0) · [CLR inputs](../../fixtures/clr/)

Costura.Fody rewrites the prebuilt .NET Framework 4.0 `app.exe` and embeds `MarkerLib.dll` as a compressed manifest resource. The entry assembly remains managed.

| Version | AnyCPU | x86 | amd64 |
| --- | --- | --- | --- |
| 6.2.0 | [Passed](packed-fixtures/6.2.0/fixture-net40-anycpu-exe/) | [Passed](packed-fixtures/6.2.0/fixture-net40-x86-exe/) | [Passed](packed-fixtures/6.2.0/fixture-net40-amd64-exe/) |

Each `bundle.exe` ran alone on x64 Windows. The embedded library matched the original byte for byte. Normal launch, both wait modes and all marker and architecture checks passed.

## Building and packing

Run the [generator](generate.py) with the .NET 10 SDK and NuGet access. [Bundle.csproj](Bundle.csproj) restores Fody 6.9.3 and Costura.Fody 6.2.0. Its `PackFixture` target copies the reference EXE to the intermediate assembly path and runs the Fody weaver. Verification needs only Python and .NET Framework 4.x.

```powershell
python packers/costura-fody/generate.py --output C:/Temp/costura-fody
python packers/costura-fody/generate.py --verify-only
```
