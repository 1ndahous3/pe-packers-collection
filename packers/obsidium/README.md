# Obsidium

[Evaluation builds](https://www.obsidium.de/product/sps/download) · [Features](https://www.obsidium.de/product/sps/features) · [Shared inputs](../../fixtures/README.md)

| Edition | Input | EXE | DLL |
| --- | --- | --- | --- |
| 1.9.0.10 | x86 | Internal error 00000002 | Internal error 00000002 |
| 1.9.1.3 | amd64 | Passed locally | Passed locally |
| Both | ARM64 | No native edition found | No native edition found |

## Building and packing

Use the matching GUI demo. The evaluation CLI declines to run. Create a new project, select a separate output directory under **Protect**, add one input under **Executables** and use **Protect all** with the defaults.

Both x86 runs stopped while writing protection code. The partial files had no sections. They were discarded without execution.

For amd64, acknowledge the demo notice on each launch. Both images passed normal and wait checks on Windows x64. All marker checksums passed and no complete markers were visible on disk. DLL exports matched the original and both callbacks worked by name and ordinal. These cases are for local reproduction only.
