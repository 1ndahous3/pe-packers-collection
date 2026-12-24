# Code Virtualizer

[ARM64 demo](https://www.oreans.com/Release/VirtualizerArm64Demo.zip) · [Downloads](https://www.oreans.com/downloads.php) · [Project](basic.cv) · [Inputs](../../fixtures/bin/arm64/)

| Demo | Native platform | EXE | DLL |
| --- | --- | --- | --- |
| 4.0.2.0 | Windows x86 and amd64 | Not tested | Not tested |
| 4.0.2.0 | Windows ARM64 | [Passed](packed-fixtures/4.0.2.0/fixture-arm64-exe/) | [Passed](packed-fixtures/4.0.2.0/fixture-arm64-dll/) |

[Oreans](https://www.oreans.com/CodeVirtualizer.php) lists x86 and x64 support. The retained cases and generator use only the ARM64 edition.

The ARM64 demo virtualized the single `FixtureSecretsValid` function. All four data markers remain visible. Both images passed ordinary launch and wait checks on Windows ARM64. The DLL retained all four named exports and ordinals.

## Building and packing

Extract the demo ZIP. Use native Python and the [ARM64 build prerequisites](../../fixtures/README.md#build-and-verification). The [generator](generate.py) rebuilds the project with linker maps and matches the code section to the reference before using the symbol. It always passes the original EXE and DLL to the vendor tool. Verification alone needs neither MSVC nor the demo.

```powershell
python packers/code-virtualizer/generate.py --tool C:/Tools/CV/VirtualizerArm64_console.exe --output C:/Temp/cv
python packers/code-virtualizer/generate.py --verify-only
```
