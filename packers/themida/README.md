# Themida

[Downloads](https://www.oreans.com/downloads.php) · [Themida demo ZIP](https://www.oreans.com/Release/ThemidaDemo32_64.zip) · [Shared inputs](../../fixtures/README.md)

| Demo | Input | EXE | DLL |
| --- | --- | --- | --- |
| 3.2.4.34 | x86 | [Passed](packed-fixtures/3.2.4.34/fixture-x86-exe/) | [Passed](packed-fixtures/3.2.4.34/fixture-x86-dll/) |
| 3.2.4.34 | amd64 | [Passed](packed-fixtures/3.2.4.34/fixture-amd64-exe/) | [Passed](packed-fixtures/3.2.4.34/fixture-amd64-dll/) |
| 3.2.4.34 | ARM64 | No native edition found | No native edition found |

## Building and packing

The download page labels the demo 3.2.4.0. Both programs report build 3.2.4.34. Use `Themida.exe` for x86 and `Themida64.exe` for amd64. In a new project select a copy of the input and a separate output file. Use **Protect** with defaults and confirm the demo notice. These cases use the unmodified shared binaries without SDK macros.

Click the EXE splash or press **OK** in the DLL notice on every load. Start timing wait mode after the success line. Both architectures passed normal and wait checks on Windows x64, including marker checksums. No complete markers were visible on disk. Both DLLs retained all four exports and both callbacks worked by name and ordinal.

The results apply to Themida only. WinLicense was not tested.
