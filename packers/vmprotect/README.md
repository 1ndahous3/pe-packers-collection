# VMProtect

[Windows demo](https://www.vmpsoft.com/files) · [Product documentation](https://www.vmpsoft.com/vmprotect/user-manual) · [Demo portability](https://forum.vmpsoft.com/t/license-expiry-bypass-via-system-clock-rollback/1359)

| Release | Platform | EXE | DLL |
| --- | --- | --- | --- |
| Ultimate Demo 3.12.0 build 2903 | Windows ARM64 | Passed locally | Passed locally |

The console applied its default whole-file packing to the [original inputs](../../fixtures/bin/arm64/). No functions were selected for virtualization. Both outputs remained native ARM64. Normal launches, marker checks, waits and DLL exports passed on the build machine. The vendor documents hardware binding for demo outputs. Generate these cases locally on the test machine. They are excluded from the portable inventory.

## Building and packing

Use the console from the Windows demo with native ARM64 Python. The [generator](generate.py) tests temporary copies and checks the Application log. Supply an output directory outside this repository to keep local results.

```powershell
python packers/vmprotect/generate.py --tool C:/Tools/VMProtect/VMProtect_Con.exe --output C:/Temp/vmprotect
```
