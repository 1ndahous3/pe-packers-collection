# Alloy

[PGWARE overview](https://web.archive.org/web/20090327032854id_/http://www.pgware.com:80/products/alloy/?info=overview) · [Archived installer](https://web.archive.org/web/20130818151420id_/http://www.pgware.com/downloads/alloy.exe) · [Shared inputs](../../fixtures/README.md)

## Building and packing

Extract the signed installer with [innoextract](https://constexpr.org/innoextract/) and open `Alloy.exe` 4.8.7.2011. Select a temporary `basic.exe` and separate output in **Main EXE**. Add the matching `basic.dll` in **Other Files** to enable **Build EXE**. Compression is disabled in this edition.

The manual specifies Win32 EXEs. The GUI also produced amd64 and ARM64 files. Each kept the input machine type and embedded the matching DLL byte-for-byte. This is a dependency bundle and does not provide a standalone DLL case.

In clean directories, all three EXEs exited with `0xc0000005` before printing the success line in both normal and wait modes. x86 and amd64 ran on Windows x64, ARM64 on Windows ARM64. No outputs were retained.
