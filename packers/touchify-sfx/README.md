# Touchify SFX

[Source](https://github.com/touchifyapp/sfx) · [Release](https://github.com/touchifyapp/sfx/releases/tag/1.0.3) · [Windows ZIP](https://github.com/touchifyapp/sfx/releases/download/1.0.3/sfx-x64.zip) · [1.0.2 download](https://github.com/touchifyapp/sfx/releases/download/v1.0.2/sfx-x64.zip)

Touchify SFX appends an application directory to an executable bootstrapper. It caches the extracted files under the package ID in the temporary directory and starts the entry EXE.

## Versions and fixtures

| Build | x86 payload | amd64 payload | ARM64 payload |
| --- | --- | --- | --- |
| [1.0.2](tools/1.0.2/bin/) | [EXE and application](packed-fixtures/1.0.2/fixture-x86-exe/) | [EXE and application](packed-fixtures/1.0.2/fixture-amd64-exe/) | [EXE and application](packed-fixtures/1.0.2/fixture-arm64-exe/) |
| [1.0.3](tools/1.0.3/bin/) | [EXE and application](packed-fixtures/1.0.3/fixture-x86-exe/) | [EXE and application](packed-fixtures/1.0.3/fixture-amd64-exe/) | [EXE and application](packed-fixtures/1.0.3/fixture-arm64-exe/) |

The launcher exits as soon as it starts the child. Both `packed.exe` (shared EXE) and `bundle.exe` (DLL plus host) include a [console test host](../../tools/bundle_report.c). It records fixture output and successful exit during verification. All listed packages passed normal launch, wait and byte-for-byte recovery. The DLL is an application dependency.

## Building and packing

The 1.0.0 launcher dropped `--wait` and exited normally. [1.0.2](https://github.com/touchifyapp/sfx/releases/tag/v1.0.2) introduced argument forwarding.

On x64 Windows the generator uses the released amd64 launchers for both releases. Native Python on ARM64 uses each release's amd64 `bundler.exe` with the [shared ARM64 launcher](tools/1.0.3/bin/sfx-arm64.exe). Both tags have the same Go source.

To rebuild the ARM64 launcher, put the [1.0.3 source](https://github.com/touchifyapp/sfx/tree/1.0.3) under `$env:GOPATH\src\github.com\touchifyapp\sfx` and build there with Go for Windows ARM64 (tested with 1.26.12). This gives the package a stable import path. The optional version resource is omitted.

```powershell
$env:GO111MODULE = 'off'
go build -trimpath -ldflags "-s -w -H windowsgui" -o sfx-arm64.exe ./base
```

The [generator](generate.py) appends the input directory to a copy of the launcher at compression level 9. The [bundle checks](../../tools/README.md#native-application-bundles) use fresh extraction directories and observe the child after the launcher exits. Running a wait case manually leaves the extracted application running.

```powershell
python packers/touchify-sfx/generate.py --output C:/Temp/touchify-sfx-cases
python packers/touchify-sfx/generate.py --verify-only
```
