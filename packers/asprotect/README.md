# ASProtect

[Product](https://www.aspack.com/asprotect32.html) · [Archived downloads](https://web.archive.org/web/20170601000000id_/http://www.aspack.com/downloads.html) · [Shared inputs](../../fixtures/README.md)

| Target | Archived packages | EXE and DLL |
| --- | --- | --- |
| x86 | [2.76](https://web.archive.org/web/20170601000000id_/http://www.aspack.com/files/asprotect32.zip) · [2.78](https://web.archive.org/web/20240208000000id_/http://aspack.com/files/asprotect32.zip) | Trial stopped before project creation |
| amd64 | [2017.1](https://web.archive.org/web/20170601000000id_/http://www.aspack.com/files/asprotect64.zip) · [2018.2](https://web.archive.org/web/20240208000000id_/http://aspack.com/files/asprotect64.zip) | Server workflow untested |
| ARM64 | No native edition found | Untested |

## Building and packing

For ASProtect 32, extract `setup.exe` with [innoextract](https://constexpr.org/innoextract/), run `ASProtect.exe` and select **Trial period**. Both builds reported invalid system time on the Windows x64 test host. No fixture reached the packer.

For ASProtect 64, the versions above come from the release history in each ZIP. Both readmes direct Protection Studio to a protection server. No local-only workflow was identified and no files were submitted.
