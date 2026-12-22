# Enigma Virtual Box

[Official site](https://www.enigmaprotector.com/en/aboutvb.html), [download](https://www.enigmaprotector.com/en/downloads.html), [installer](https://www.enigmaprotector.com/assets/files/enigmavb.exe).

Free application bundler with file/registry virtualization. Its native loader emulates embedded files; this is distinct from the instruction VM in Enigma Protector.

## Inventory

| Console | Distribution | EXE | DLL |
| --- | --- | --- | --- |
| [11.30](tools/11.30/bin/) | [Vendor](https://www.enigmaprotector.com/assets/files/enigmavb.exe) | [Both passed](packed-fixtures/11.30/) | Both passed |
| [10.60](tools/10.60/bin/) | [Vendor archive](https://web.archive.org/web/20240111172229id_/https://enigmaprotector.com/assets/files/enigmavb.exe) | [Both passed](packed-fixtures/10.60/) | Both passed |
| [10.50](tools/10.50/bin/) | [Vendor archive](https://web.archive.org/web/20231202020315id_/http://enigmaprotector.com/assets/files/enigmavb.exe) | [Both passed](packed-fixtures/10.50/) | Both failed in `rundll32` |
| [10.30](tools/10.30/bin/) | [Vendor archive](https://web.archive.org/web/20230321193859id_/https://enigmaprotector.com/assets/files/enigmavb.exe) | [Both passed](packed-fixtures/10.30/) | Both failed in `rundll32` |
| [10.20](tools/10.20/bin/) | [Vendor archive](https://web.archive.org/web/20230204232023id_/https://enigmaprotector.com/assets/files/enigmavb.exe) | [Both passed](packed-fixtures/10.20/) | Both failed in `rundll32` |
| [9.60](tools/9.60/bin/) | [Vendor archive](https://web.archive.org/web/20210615150304id_/https://enigmaprotector.com/assets/files/enigmavb.exe) | [Both passed](packed-fixtures/9.60/) | Both failed in `rundll32` |
| [6.70](tools/6.70/bin/) | [Vendor archive](https://web.archive.org/web/20130819064621id_/http://enigmaprotector.com/assets/files/enigmavb.exe) | [Both passed](packed-fixtures/6.70/) | Both failed in `rundll32` |
| [3.90](tools/3.90/bin/) | [Vendor archive](https://web.archive.org/web/20120120090634id_/http://enigmaprotector.com/assets/files/enigmavb.exe) | [Both passed](packed-fixtures/3.90/) | Both failed in `rundll32` |
| [1.30](tools/1.30/bin/) | [Vendor archive](https://web.archive.org/web/20101122035454id_/http://enigmaprotector.com/assets/files/enigmavb.exe) | [x86 passed, amd64 failed](packed-fixtures/1.30/) | Both failed in `rundll32` |

Only passing PE files are retained. The standalone profiles use unchanged inputs and keep the main image's markers visible. All linked cases passed normal execution, wait mode and runtime checksums. See [runtime failures](internals.md#standalone-compatibility) for the other inputs.

11.30 also covers x86 and amd64 EXEs with a bundled DLL and data file, stored or compressed. These cases check DLL callbacks, ordinals, wait mode and data reads both alone and with invalid external namesakes. Only the compressed bundles omit the complete embedded files from the package bytes.

## Building and packing

Extract `enigmavbconsole.exe` from the linked installer. Use `--version` to select the passing profiles for a release. The default is 11.30. Add `--verify-only` to test existing files. The helper creates projects with extraction, temporary mapping, child sharing and registry/storage features disabled. The 11.30 bundle build uses MSVC/CMake and reuses the [existing bundle entry](../molebox/bundle/bundle.c) with unchanged shared fixture sources.

## Auxiliary files

- [Generation, build commands and verification](generate.py)
- [Project generation](project.py)
- [Bundle CMake project](bundle/CMakeLists.txt)
- [Technical notes](internals.md)
