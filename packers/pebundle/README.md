# PEBundle

[Bitsum overview](https://bitsum.com/pebundle.htm) · [Archived 3.20 trial](https://web.archive.org/web/20060116215518id_/http://www.bitsum.com/files/pebsetup.zip) · [Original ZIP](tools/3.20-trial/pebsetup.zip)

PEBundle attaches files to a host EXE. The two command-line tools support extraction to disk and in-memory DLL bundling. A DLL serves as a module in these tests.

## Versions and fixtures

| Version | x86 EXE + DLL | amd64 EXE + DLL |
| --- | --- | --- |
| [3.20 trial](tools/3.20-trial/bin/) | Both tools stopped before bundling | Both tools stopped before bundling |

Both tools reported an expired evaluation and returned exit code 10. The host and module stayed byte-identical to their inputs. Architecture support and bundled execution remain unverified.

An additional x86 [bundle control](../molebox/bundle/) passed normal execution, data and marker checks, `--wait` and `--dll-wait` with its external files. Both tools stopped at the same check with that host. No packed files were retained.

## Building and packing

The archived ZIP contains `pebsetup.msi`. The two console tools and their local dependencies were extracted without system installation. See `PEBUNDLE.CHM` in the MSI for command-line usage.

Run each command on a fresh pair of temporary copies of the shared EXE and DLL of the same architecture. The first argument is the host to modify.

```text
pebc.exe fixture.exe fixture.dll
pebmemc.exe fixture.exe fixture.dll
```
