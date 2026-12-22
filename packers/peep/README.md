# PE Enhanced Packer (PEEP)

[Repository](https://github.com/moligarch/PEEP) · [Tested revision](https://github.com/moligarch/PEEP/tree/f961ffade7581471928069b05c3a7f161ceec8d8)

PEEP stores the input in a new `.packed` section of an amd64 executable. The same program serves as the command-line compressor and the runtime loader.

## Versions and fixtures

| Build | x86 EXE and DLL | amd64 EXE | amd64 DLL |
| --- | --- | --- | --- |
| [Source build (0)](tools/0/bin/) | Rejected as non-AMD64 | [Normal and wait pass](packed-fixtures/0/fixture-amd64-exe/) | Rejected as a DLL |

The packed EXE passes all four marker checks. No complete marker remains visible on disk. The unsupported inputs return exit code 2 without producing files.

## Building and packing

The repository has no numbered release for this build. We used unmodified sources, x64 MSVC 14.51, C++20, the static runtime and `NOMINMAX` to avoid Windows SDK macro conflicts. Compile `packer/main.cc` and the sources under `packer-lib/src` with `packer-lib/include` on the include path. Link with Cabinet, Bcrypt and User32.

The [generator](generate.py) runs `Packer.exe input.exe output.exe` and checks all three rejection paths before saving the working EXE.

```powershell
python packers/peep/generate.py --output C:/Temp/peep-cases
python packers/peep/generate.py --verify-only
```
