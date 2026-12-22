# Chilkat ZIP 2 Secure EXE

[Vendor and command reference](https://www.chilkatsoft.com/chilkatsfx.asp) · [Download](https://chilkatdownload.com/chilkatzipse.zip) · [Archived vendor ZIP](https://web.archive.org/web/20250702113423id_/https://chilkatdownload.com/chilkatzipse.zip)

Chilkat wraps a ZIP in a Windows self-extractor. These packages use ordinary Deflate compression without a password. The launcher is x86 on both input architectures.

## Versions and fixtures

| Build | x86 inputs | amd64 inputs |
| --- | --- | --- |
| [14.5.0](tools/14.5.0/bin/) | [EXE and application](packed-fixtures/14.5.0/fixture-x86-exe/) | [EXE and application](packed-fixtures/14.5.0/fixture-amd64-exe/) |

`packed.exe` contains the shared EXE. `bundle.exe` contains the application host and its DLL. Both passed normal execution, wait modes, marker checksums and byte comparison of extracted inputs. No complete marker appeared in the packages.

## Building and packing

Extract `ChilkatZipSE.exe` from the linked archive. The built-in help identifies 14.5.0. The [generator](generate.py) adds the [test reporter](../../tools/bundle_report.c) to the ZIP and calls `ChilkatZipSE.exe -autotemp -run report.exe package.zip`.

For manual runs press **Unzip** and close the window when **Finished!** appears. Pass `-ap "--wait"` or, for the bundled DLL, `-ap "--dll-wait"`. The generator checks the temporary extraction path before pressing **Unzip** and closes the normal run automatically. Generation requires Python 3, MSVC and the Windows SDK.

```powershell
python packers/chilkat-zip-sfx/generate.py --output C:/Temp/chilkat-sfx
python packers/chilkat-zip-sfx/generate.py --verify-only
```
