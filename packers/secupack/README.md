# SecuPack

[SC-Soft Stuttgart 1.5 archive](https://web.archive.org/web/20060218053057id_/http://www.exetools.com:80/files/compressors/win/secupack15.zip) · [Shared inputs](../../fixtures/README.md)

| Shareware | Input | EXE | DLL |
| --- | --- | --- | --- |
| 1.5 | x86 | Recovered, wait failed | EXE output |
| 1.5 | amd64 | Recovered, wait failed | EXE output |
| 1.5 | ARM64 | Recovered, wait failed | EXE output |

All six outputs were x86 launchers. Each EXE case briefly extracted a byte-identical copy of the input as `Enter.exe`. The launcher returned zero without forwarding the success line. With `--wait`, neither the launcher nor a child remained active. Tests ran on Windows x64 for x86 and amd64, and on Windows ARM64 for ARM64.

DLL inputs produced EXEs without the original exports. None of the cases met the [retention criteria](../../CONTRIBUTING.md#evidence-and-verification).

## Building and packing

Extract `sec15.exe` to an empty working directory. It unpacks the shareware application as `Enter.exe`. Choose **Testen**, select the fixture with **Laden**, specify an output name without its extension and an empty destination directory, then choose **Packen**. Run the package in a separate directory so the extracted file cannot collide with the tool.
