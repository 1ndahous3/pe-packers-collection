# Uchiha

[Simple-PE32-Packer](https://github.com/z3r0d4y5/Simple-PE32-Packer) · [Tested release directory](https://github.com/z3r0d4y5/Simple-PE32-Packer/tree/f44f02cc46cb7ac70f28511382773bea20708916/Release)

Uchiha uses aPLib to pack PE32 images. The published executables have no numbered release.

## Versions and fixtures

| Build | x86 EXE | x86 DLL | amd64 EXE and DLL |
| --- | --- | --- | --- |
| [Release (0)](tools/0/bin/) | [Normal and wait pass](packed-fixtures/0/fixture-x86-exe/) | All exports missing from packed image | Packing failed with `0xc0000005` |

The x86 EXE grew after packing. All sections are named `.Uchiha`. No complete marker is visible on disk and all four checks pass at runtime.

The built-in `-d` command exited with `0xc0000374` after writing both x86 outputs. Each started with the exact original bytes followed by extra data. Both recovered files passed normal, wait and marker checks. DLL export names and ordinals were restored.

## Building and packing

Keep the three files from `Release` together. The [generator](generate.py) runs `Uchiha_Packer.exe fixture.exe packed.exe` on a temporary copy. It preserves only the working packed EXE.

```powershell
python packers/uchiha/generate.py --output C:/Temp/uchiha-cases
python packers/uchiha/generate.py --verify-only
```
