# WinAppImg

[Repository](https://github.com/TRSSo/win-appimg) · [Release](https://github.com/TRSSo/win-appimg/releases/tag/v0.0.4) · [Windows download](https://github.com/TRSSo/win-appimg/releases/download/v0.0.4/win-appimg-cli-windows-x64.exe)

WinAppImg wraps a DwarFS image in a Windows executable. The normal launcher uses WinFsp. These cases exercise its built-in compatibility mode, which extracts the files to a temporary directory.

## Versions and fixtures

| Release | x86 payload | amd64 payload | DLL as main program |
| --- | --- | --- | --- |
| [0.0.4](tools/0.0.4/bin/) | [Stock and bundled EXEs](packed-fixtures/0.0.4/fixture-x86-exe/) | [Stock and bundled EXEs](packed-fixtures/0.0.4/fixture-amd64-exe/) | Both show a launch error |

Both the CLI and the amd64 launcher from this release report `v0.0.3`. Each `packed.exe` starts the stock EXE. Each `bundle.exe` also exercises the matching DLL. All passed normal and wait checks with exact recovery of the original files.

## Building and packing

Use a Windows x64 test machine without the WinAppImg runtime. When launching a sample manually, choose **Cancel** at **Install dependency**, then **OK** at **Compatibility mode**. The [generator](generate.py) handles these two English dialogs only in the test process. It passes `--no-depend --show-console` and uses the [bundle checks](../../tools/README.md#native-application-bundles). Mounting through WinFsp was not tested.

```powershell
python packers/win-appimg/generate.py --output C:/Temp/win-appimg-cases
python packers/win-appimg/generate.py --verify-only
```
