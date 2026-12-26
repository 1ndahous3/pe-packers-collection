# Code Virtualizer

[x86/x64 demo](https://www.oreans.com/Release/VirtualizerDemo.zip) · [ARM64 demo](https://www.oreans.com/Release/VirtualizerArm64Demo.zip) · [Downloads](https://www.oreans.com/downloads.php) · [Project template](basic.cv.in) · [Inputs](../../fixtures/bin/)

| Demo | Input | EXE | DLL | Test host |
| --- | --- | --- | --- | --- |
| 4.0.2.0 | x86 | [Passed](packed-fixtures/4.0.2.0/fixture-x86-exe/) | [Passed](packed-fixtures/4.0.2.0/fixture-x86-dll/) | Windows x64 (WOW64) |
| 4.0.2.0 | amd64 | [Passed](packed-fixtures/4.0.2.0/fixture-amd64-exe/) | [Passed](packed-fixtures/4.0.2.0/fixture-amd64-dll/) | Windows x64 |
| 4.0.2.0 | ARM64 | [Passed](packed-fixtures/4.0.2.0/fixture-arm64-exe/) | [Passed](packed-fixtures/4.0.2.0/fixture-arm64-dll/) | Windows ARM64 |

The demo virtualized only `FixtureSecretsValid` using the matching DOLPHIN (Black) profile. All four markers remain visible on disk. Normal execution and wait mode passed the runtime checksum checks. Each DLL retained all four export names and ordinals.

## Building and packing

Extract the demo for the host. The [generator](generate.py) uses the [shared build presets](../../fixtures/README.md#build-and-verification) to obtain linker maps. It checks the rebuilt `.text` bytes and RVA against each original, then passes the manifest-verified original to the demo.

```powershell
# Windows x64 with WOW64, both x86 and amd64
python packers/code-virtualizer/generate.py --tool C:/Tools/CV/Virtualizer_console.exe --output C:/Temp/cv
# Windows ARM64
python packers/code-virtualizer/generate.py --tool C:/Tools/CV/VirtualizerArm64_console.exe --output C:/Temp/cv
```

For the x86 and amd64 cases we relinked the original Visual Studio 2022 objects because a fresh Visual Studio 2026 build changed the amd64 code. If those objects are still in `fixtures/build/`, append `--relink (Get-Command link.exe).Source` in a Visual Studio Developer PowerShell session.

To check the retained cases for the current host without the demo or MSVC, run `python packers/code-virtualizer/generate.py --verify-only`.
