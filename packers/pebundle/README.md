# PEBundle

[Bitsum overview](https://bitsum.com/pebundle.htm) · [Archived trial](https://web.archive.org/web/20060116215518id_/http://www.bitsum.com/files/pebsetup.zip) · [Original ZIP](tools/3.20-trial/pebsetup.zip) · [SUN DVD catalog](https://archive.org/details/cracklb-2010)

PEBundle combines a host EXE with one or more files. The DLL in each test is a dependency or bundled file, never a standalone output.

## Versions and fixtures

| Build | x86 EXE + DLL | amd64 EXE + DLL |
| --- | --- | --- |
| [3.20 trial](tools/3.20-trial/bin/) | Expired evaluation, exit 10 | Expired evaluation, exit 10 |
| [3.20 modified (SUN DVD)](tools/3.20-modified/bin/) | [In-memory bundles pass](packed-fixtures/3.20-modified/fixture-x86-exe/) | Both generated wrappers failed with `0xc0000005` |

**The SUN DVD build is unofficial and labeled as cracked.** Its two CLI executables differ from the Bitsum trial. The three DLLs are unchanged copies from the trial. The modified tools and their outputs were tested only in offline ReactOS guests under QEMU with no shared folders.

- `basic.exe` bundles the shared DLL with the stock EXE. The EXE does not call the DLL.
- `dynamic.exe` loads `basic.dll` by name and checks the callback names against ordinals 3 and 4.
- `import.exe` links against the shared `basic.lib` and calls the DLL through its imports.

All three passed normal and `--wait` runs without an external DLL. Both dependent hosts also passed `--dll-wait`. Each marker occurs twice in the packed bytes.

## Building and packing

The [host sources](bundle/) reuse the shared EXE code and markers. See the [test notes](internals.md) for the build, controls, packing procedure and limitations.
