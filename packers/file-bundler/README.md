# File Bundler

[Source](https://github.com/LesFarrell/File-Bundler) · [Release](https://github.com/LesFarrell/File-Bundler/releases/tag/V1.0%2C3) · [Windows ZIP](https://github.com/LesFarrell/File-Bundler/releases/download/V1.0%2C3/File_Bundler.zip)

File Bundler appends compressed files and a manifest to a native Windows launcher. The launcher extracts the application and waits for its startup EXE to finish.

## Versions and fixtures

| Build | x86 payload | amd64 payload | DLL support |
| --- | --- | --- | --- |
| [1.0.3](tools/1.0.3/bin/) | [EXE and application](packed-fixtures/1.0.3/fixture-x86-exe/) | [EXE and application](packed-fixtures/1.0.3/fixture-amd64-exe/) | Loaded by the application, requires an EXE entry point |

The release tag is `V1.0,3`. Both architectures use an amd64 wrapper. `packed.exe` contains the stock EXE. `bundle.exe` includes the shared DLL and its test host. The original inputs were recovered byte for byte.

## Building and packing

The [generator](generate.py) selects **Best** compression and temporary extraction. Use a Windows x64 desktop with the [bundle check prerequisites](../../tools/README.md#native-application-bundles).

The GUI launcher drops the child's standard handles and exit status. Both packages therefore include a small [console test host](../../tools/bundle_report.c) as their startup EXE. During checks it records the fixture output and successful exit in a private temporary file. Normal launch, EXE wait and DLL wait passed.

```powershell
python packers/file-bundler/generate.py --output C:/Temp/file-bundler-cases
python packers/file-bundler/generate.py --verify-only
```
