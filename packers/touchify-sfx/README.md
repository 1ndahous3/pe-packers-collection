# Touchify SFX

[Source](https://github.com/touchifyapp/sfx) · [Release](https://github.com/touchifyapp/sfx/releases/tag/1.0.3) · [Windows ZIP](https://github.com/touchifyapp/sfx/releases/download/1.0.3/sfx-x64.zip) · [1.0.2 download](https://github.com/touchifyapp/sfx/releases/download/v1.0.2/sfx-x64.zip)

Touchify SFX appends an application directory to an executable bootstrapper. It caches the extracted files under the package ID in the temporary directory and starts the entry EXE.

## Versions and fixtures

| Build | x86 payload | amd64 payload | DLL support |
| --- | --- | --- | --- |
| [1.0.2](tools/1.0.2/bin/) | [EXE and application](packed-fixtures/1.0.2/fixture-x86-exe/) | [EXE and application](packed-fixtures/1.0.2/fixture-amd64-exe/) | As an application dependency |
| [1.0.3](tools/1.0.3/bin/) | [EXE and application](packed-fixtures/1.0.3/fixture-x86-exe/) | [EXE and application](packed-fixtures/1.0.3/fixture-amd64-exe/) | As an application dependency |

The amd64 launcher exits as soon as it starts the child. Both `packed.exe` (shared EXE) and `bundle.exe` (DLL plus host) include a [console test host](../../tools/bundle_report.c). It records fixture output and successful exit during verification. Both architectures passed normal launch, wait and byte-for-byte recovery.

## Building and packing

The generator covers both releases in one run. The 1.0.0 launcher dropped `--wait` and exited normally. [1.0.2](https://github.com/touchifyapp/sfx/releases/tag/v1.0.2) introduced argument forwarding.

Keep `bundler.exe` and `sfx.exe` together. The [generator](generate.py) appends the input directory to a copy of the launcher at compression level 9. The [bundle checks](../../tools/README.md#native-application-bundles) use fresh extraction directories and observe the child after the launcher exits. Running a wait case manually leaves the extracted application running.

```powershell
python packers/touchify-sfx/generate.py --output C:/Temp/touchify-sfx-cases
python packers/touchify-sfx/generate.py --verify-only
```
