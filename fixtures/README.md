# Shared PE fixtures

See [managed PE fixtures](clr/) for .NET Framework and .NET 10, including Windows ARM64.

## Native fixtures

Small, benign, unpacked programs used as common inputs for static, dynamic and emulated unpacking tests. The matrix is **x86 / amd64 / ARM64 × EXE / DLL**, with shared C sources and behavior.

The fixtures exercise basic loading, imports, relocations, entry points, data and DLL exports without CRT startup. Advanced scenarios such as TLS callbacks, C++ initialization and exception handling are outside this baseline.

Published originals: [x86](bin/x86/), [amd64](bin/amd64/) and [ARM64](bin/arm64/). Sources: [EXE](src/basic_exe.c), [DLL](src/basic_dll.c) and [CMake project](CMakeLists.txt).

## Synthetic secrets

[secrets.c](src/secrets.c) embeds public test markers whose expected bytes are defined in [secrets.json](src/secrets.json). They are identical across the matrix, allowing comparisons of packing, visibility and recovery.

| Section | Purpose |
| --- | --- |
| `.rdata` | An ASCII string in read-only data. |
| `.data` | A UTF-16 string in writable data. |
| `.text` | Binary data in an executable section; the marker itself is never executed. |
| `.secret` | A repeated block that provides easily compressible input. |

Runtime checks verify the marker bytes through checksums. Static checks verify their placement and section permissions. Compare full marker values in packed and recovered files against the original manifest; memory dumps may use different layouts. Marker recovery alone does not prove that the entire PE was restored correctly.

## Build and verification

Use native PowerShell, Python 3.8+, the matching MSVC C++ tools, a Windows SDK and CMake with CTest.

| Host | Presets | Generator |
| --- | --- | --- |
| Windows x64 with WOW64 | x86, amd64 | Visual Studio 2022, CMake 3.24+ |
| Windows ARM64 | arm64 | Visual Studio 2026, CMake 4.2+ |

From the collection root:

```powershell
.\fixtures\scripts\build.ps1
```

The helper builds and tests the host presets, publishes originals to `fixtures/bin/`, and generates manifests after PE and marker validation. Use `-Architecture x86`, `-Architecture amd64` or `-Architecture arm64` to select one architecture, or `-Python PATH` to select Python. Build configuration is defined by the [CMake presets](CMakePresets.json).

To repeat runtime checks without rebuilding, run the matching presets from `fixtures/` on the same host.

```powershell
ctest --preset x86
ctest --preset amd64
# On Windows ARM64
ctest --preset arm64
```

CTest checks normal execution, exact argument matching and continued execution in wait mode. Wait tests require the success line and terminate only their own processes. Use the build helper to refresh published originals and manifests together. The [x86](bin/x86/manifest.json), [amd64](bin/amd64/manifest.json) and [ARM64](bin/arm64/manifest.json) manifests hold build metadata and references for the actual binaries and markers.

## Manual runtime checks

From the collection root in **64-bit PowerShell** on x64 Windows. On Windows ARM64, use the amd64 commands with `arm64` in the path and the native System32 loader.

```powershell
.\fixtures\bin\x86\basic.exe
.\fixtures\bin\amd64\basic.exe

Push-Location .\fixtures\bin\x86
try { & "$env:WINDIR\SysWOW64\rundll32.exe" '.\basic.dll,RunFixture' | Out-Host }
finally { Pop-Location }

Push-Location .\fixtures\bin\amd64
try { & "$env:WINDIR\System32\rundll32.exe" '.\basic.dll,RunFixture' | Out-Host }
finally { Pop-Location }
```

Each EXE must print `pe-fixture:basic-exe:ok`; each DLL must print `pe-fixture:basic-dll:ok`. Require exit code zero (`$LASTEXITCODE`) and no stderr. A successful `rundll32` exit alone does not prove the callback ran. The pipeline waits for the host and displays its output.

For a packed or restored DLL, run the matching command from its directory and substitute its filename, keeping `,RunFixture`.

## Checking DLL unload

The [runner](scripts/isolated_process.py) checks the Windows Application log after each run. It requires read access via `wevtutil`. An `Application Error` event 1000 with the launched process ID and exact creation time fails the test, even with correct output and exit code zero. The query runs 250 ms after cleanup and covers the launched process only. Later events and separately launched child processes can be missed.

To isolate a DLL unload failure, use a test host matching the DLL architecture. Compare `LoadLibrary` followed directly by `FreeLibrary` against the same sequence with `RunFixture` in between. Observe first-chance access violations during unload. A wait test ends by terminating the process and does not exercise ordinary unload.

## Waiting for a dump or debugger

Run an EXE with `--wait`, or use the DLL export `WaitFixture` instead of `RunFixture` in the commands above. Both modes perform the usual checks, print the same success line once, then loop indefinitely with `Sleep(1000)`. Terminate the process when finished.

```powershell
.\fixtures\bin\x86\basic.exe --wait
.\fixtures\bin\amd64\basic.exe --wait
```

The EXE recognizes `--wait` as its sole argument (also quoted); other arguments keep the normal behavior. `WaitFixture` has the `rundll32` callback ABI and ordinal 4; the existing exports retain their ordinals. The loop runs outside DLL initialization.

Packer generators verify this mode before saving packed files: `--wait` for EXEs, and `WaitFixture` by name and ordinal 4 for DLLs. The shared [process runner](scripts/isolated_process.py) can place a fixture in a Windows job before execution, limiting it to one process and cleaning up on timeout. This prevents recursive host relaunches observed with a failed legacy DLL probe. The [wait checker](scripts/check_wait.py) uses this runner and requires the success line and continued execution, then terminates only its test process.

## Use in a packer case

Use `bin/<arch>/basic.exe` or `basic.dll` as the input for `fixture-<arch>-exe/` or `fixture-<arch>-dll/` in the [packer layout](../templates/README.md). Give the packer a temporary copy of the original verified against its manifest, then compare execution and marker recovery with the baseline above.

See the [template guide](../templates/README.md) for storage and research-note conventions and [CONTRIBUTING](../CONTRIBUTING.md) for verification criteria.
