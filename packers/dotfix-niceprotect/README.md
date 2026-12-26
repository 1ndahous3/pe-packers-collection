# DotFix NiceProtect

[Download](https://www.niceprotect.com/download.htm) · [Demo ZIP](https://www.niceprotect.com/files/nice_protect_trial.zip) · [Shared inputs](../../fixtures/README.md)

| 27.0 demo | EXE | DLL |
| --- | --- | --- |
| x86 | [Passed](packed-fixtures/27.0/fixture-x86-exe/) | [Passed](packed-fixtures/27.0/fixture-x86-dll/) |
| amd64 | Requests an x64 upgrade | Range check error on import |
| ARM64 | Rejected as an invalid PE | Rejected as an invalid PE |

## Building and packing

Extract the demo with [innounp](https://www.rathlev-home.de/tools/download/innounp.htm). Open `DotFixNiceProtectDemo.exe`, choose **Evaluate Demo**, select a copy of the input and set a separate output filename. Use the default project. The demo reports that virtualization is unavailable.

Press **OK** in the demo notice on every launch or DLL load. Both x86 outputs passed normal execution, wait mode and checksum checks on Windows x64. The UTF-16 data marker and the repeating section marker are visible on disk.

The static fixture reader cannot resolve the DLL's export table on disk. After `LoadLibrary`, `GetProcAddress` returned matching addresses by name and ordinal for all four exports. Both callbacks passed through `rundll32` by name and ordinal, including normal unload.
