# Obsidium

[Evaluation builds](https://www.obsidium.de/product/sps/download) · [Features](https://www.obsidium.de/product/sps/features) · [Shared inputs](../../fixtures/README.md)

| Edition | Input | EXE | DLL |
| --- | --- | --- | --- |
| 1.9.0.10 | x86 | Internal error 00000002 | Internal error 00000002 |
| 1.9.1.3 | amd64 | [Passed](packed-fixtures/1.9.1.3/fixture-amd64-exe/) | [Passed](packed-fixtures/1.9.1.3/fixture-amd64-dll/) |
| Both | ARM64 | No native edition found | No native edition found |

## Building and packing

Use the matching GUI demo. The evaluation CLI declines to run. Create a new project, select a separate output directory under **Protect**, add one input under **Executables** and use **Protect all** with the defaults.

Both x86 runs stopped while writing protection code. The partial files had no sections. They were discarded without execution.

The x64 package and engine report 1.9.1.3. The GUI executable reports 1.9.0.10. Press **OK** in the demo notice on each launch or DLL load. Both images passed normal and wait checks on Windows x64. All marker checksums passed and no complete markers were visible on disk. DLL exports matched the original and both callbacks worked by name and ordinal. These demo outputs are for local evaluation only.
