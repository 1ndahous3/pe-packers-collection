# ACProtect

[Product](https://web.archive.org/web/20031125140655id_/http://www.ultraprotect.com:80/product.htm) · [Archived installer](https://web.archive.org/web/20031125140655id_/http://www.ultraprotect.com/acprotect.exe) · [Shared inputs](../../fixtures/README.md)

## Building and packing

[innoextract](https://constexpr.org/innoextract/) identifies the package as ACProtect 1.09f. The extracted `app/` directory includes `ACProtect.exe`, its libraries, language files and WinHelp manual.

The startup check on Windows x64 recorded a process ID but ended before it could confirm a usable window or collect an exit code. The cause is undetermined. EXE and DLL generation remains untested on x86, amd64 and ARM64.
