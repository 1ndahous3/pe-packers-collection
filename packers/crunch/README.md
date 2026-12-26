# Crunch

[BitArts product](https://web.archive.org/web/20010624023046id_/http://www.bit-arts.com:80/crunch.html) · [Archived installer](https://web.archive.org/web/20011031204151id_/http://www.bit-arts.com:80/download/crunch.exe) · [Shared inputs](../../fixtures/README.md)

## Building and packing

The InstallWrap package contains Crunch 2.0.0.4 and `Crunch.chm`. The manual's *Restrictions and Points To Note* limits Crunch to Win32 executables and says that it ignores files smaller than 20 KB.

Both the EXE and DLL for each of x86, amd64 and ARM64 are below that threshold. The size check alone rules out the current inputs. No padding was added and no packed output was tested.
