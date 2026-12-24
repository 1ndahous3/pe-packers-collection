# File Bundler

[Source](https://github.com/LesFarrell/File-Bundler) · [Release](https://github.com/LesFarrell/File-Bundler/releases/tag/V1.0%2C3) · [Windows ZIP](https://github.com/LesFarrell/File-Bundler/releases/download/V1.0%2C3/File_Bundler.zip)

File Bundler appends compressed files and a manifest to a native Windows launcher. The launcher extracts the application and waits for its startup EXE to finish.

## Versions and fixtures

| Build | x86 payload | amd64 payload | ARM64 payload | DLL support |
| --- | --- | --- | --- | --- |
| [1.0.3](tools/1.0.3/bin/) | [EXE and application](packed-fixtures/1.0.3/fixture-x86-exe/) | [EXE and application](packed-fixtures/1.0.3/fixture-amd64-exe/) | [EXE and application](packed-fixtures/1.0.3/fixture-arm64-exe/) | Loaded by the application, requires an EXE entry point |

The release tag is `V1.0,3`. The release wraps both x86 and amd64 inputs in an amd64 EXE. The ARM64 build produces a native ARM64 wrapper. `packed.exe` contains the stock EXE. `bundle.exe` includes the shared DLL and its test host. The original inputs were recovered byte for byte.

## Building and packing

The [generator](generate.py) selects **Best** compression and temporary extraction. Use native Python on x64 or ARM64 Windows with the [bundle check prerequisites](../../tools/README.md#native-application-bundles). On ARM64 the generator uses `FileBundler-arm64.exe`.

The [tagged source](https://github.com/LesFarrell/File-Bundler/tree/e3db8973d87a91c82009a034517837e4ccfdf99f) omits `app.manifest`. Extract resource 1 (RT_MANIFEST) from the official `FileBundler.exe`. Its architecture is `*`. In an ARM64 MSVC developer shell, run in the source directory with the release EXE alongside the sources.

```powershell
mt.exe "-inputresource:FileBundler.exe;#1" -out:app.manifest
rc.exe application.rc
cl.exe /std:c11 /utf-8 /DNDEBUG /DUNICODE /D_UNICODE /MT /O2 filebundler.c /Fe:FileBundler-arm64.exe /link /SUBSYSTEM:WINDOWS /MANIFEST:NO application.res cabinet.lib user32.lib shell32.lib comctl32.lib comdlg32.lib gdi32.lib ole32.lib advapi32.lib uuid.lib
```

The GUI launcher drops the child's standard handles and exit status. Both packages therefore include a small [console test host](../../tools/bundle_report.c) as their startup EXE. During checks it records the fixture output and successful exit in a private temporary file. Normal launch, EXE wait and DLL wait passed.

```powershell
python packers/file-bundler/generate.py --output C:/Temp/file-bundler-cases
python packers/file-bundler/generate.py --verify-only
```
