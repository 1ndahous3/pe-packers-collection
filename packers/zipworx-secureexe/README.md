# ZipWorx SecureEXE

[Archived installer](https://web.archive.org/web/20060221231624id_/http://www.zipworx.com:80/downloads/ZipWorxSecureEXESetup.exe) · [innoextract](https://constexpr.org/innoextract/) · [Shared inputs](../../fixtures/README.md)

The installer and help identify v3.0. The file version of `ZipWorxSecureEXE.exe` is 3.1.0.1.

| Inputs | EXE | DLL |
| --- | --- | --- |
| x86 | Access violation on normal launch and with `--wait` | Initialization failed in `rundll32` |
| amd64, ARM64 | Rejected as non-Win32 | Rejected as non-Win32 |

Both x86 outputs contained a `.neolit` section. The DLL retained all four exports and ordinals, but Windows logged Application Error 1000 with exception `0xc0000005` in the DLL. No output passed verification.

## Building and packing

Extract the installer with innoextract. Run the application from the extracted `app` directory. Select **Later** at the purchase reminders. In General Settings, use a temporary copy of the input, set a separate output name and choose **Secure EXE!** with the defaults. **Force Executable Compression** produced identical x86 files.

Choose **No** in the generated EXE's demo prompt to continue. The EXE then exited with `0xc0000005` before printing the success line.
