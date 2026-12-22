# wrappe

[Repository](https://github.com/Systemcluster/wrappe) · [Release](https://github.com/Systemcluster/wrappe/releases/tag/v1.0.7) · [Windows download](https://github.com/Systemcluster/wrappe/releases/download/v1.0.7/wrappe.exe) · [1.0.0 download](https://github.com/Systemcluster/wrappe/releases/download/v1.0.0/wrappe.exe)

wrappe compresses an application directory with Zstandard. Its runner extracts the files into a versioned directory before starting the application.

## Versions and fixtures

| Build | x86 payload | amd64 payload | DLL as main program |
| --- | --- | --- | --- |
| [1.0.0](tools/1.0.0/bin/) | [Stock and bundled EXEs](packed-fixtures/1.0.0/fixture-x86-exe/) | [Stock and bundled EXEs](packed-fixtures/1.0.0/fixture-amd64-exe/) | Not tested as the main program |
| [1.0.7](tools/1.0.7/bin/) | [Stock and bundled EXEs](packed-fixtures/1.0.7/fixture-x86-exe/) | [Stock and bundled EXEs](packed-fixtures/1.0.7/fixture-amd64-exe/) | Both wrappers report Windows error 193 |

The Windows runner is amd64 for both architectures. Each `packed.exe` starts the shared EXE. Each `bundle.exe` also exercises the extracted DLL. All retained packages passed the normal and wait checks, including byte-for-byte recovery of the inputs in a clean profile.

## Building and packing

The generator covers both releases in one run.

The [generator](generate.py) uses the default compression level and temporary extraction. It suppresses the runner's informational output so the [bundle checks](../../tools/README.md#native-application-bundles) can compare the fixture's console output directly.

```powershell
python packers/wrappe/generate.py --output C:/Temp/wrappe-cases
python packers/wrappe/generate.py --verify-only
```
