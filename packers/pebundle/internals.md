# PEBundle test notes

## Inputs

Use the [shared x86 EXE and DLL](../../fixtures/bin/x86/). Build the two additional hosts from the repository root in an x86 MSVC developer shell with CMake and Ninja.

```powershell
cmake -S packers/pebundle/bundle -B C:/Temp/pebundle-hosts -G Ninja -DCMAKE_BUILD_TYPE=Release
cmake --build C:/Temp/pebundle-hosts
```

With `basic.dll` beside each host, the normal output is the DLL success line followed by the EXE success line. With the DLL removed, both hosts fail before reporting success. This control distinguishes DLL recovery from a host that runs independently.

## Packing and verification

The original ZIP contains `pebsetup.msi` and the manual `PEBUNDLE.CHM`. On Windows, both trial tools returned 10 before changing any input. The [Woodmann archive](https://archive.org/details/woodmann.com-Collaborative-Tools-Archive) contains the same ZIP byte for byte.

The [modified tool directory](tools/3.20-modified/bin/) contains both CLI executables and the three DLLs used in the tests. Copy the directory as a unit into a disposable offline x86 guest. The original tests used QEMU without shared folders and fresh x86 and amd64 guests for the corresponding outputs. Both original EXEs passed normal and wait checks.

All retained fixtures were generated with the modified `pebmemc.exe` and default settings. The first argument is a disposable copy of the host and the second is the unchanged `basic.dll`. Test each result in a clean guest without the packer or an external DLL.

- Normal execution must return zero and print the expected success lines.
- `--wait` must print those same lines and stay active. On the additional hosts, `--dll-wait` must print only the DLL success line and stay active. The test stopped waiting processes after 3.4 seconds.
- Loading the DLL by absolute path with `LoadLibraryW` failed in the bundled host. Loading by filename with `LoadLibraryA` worked. These tests changed both the API and path form, so they do not isolate the cause.

The disk extraction tool `pebc.exe` failed with `0xc0000005` on x86 hosts with and without module compression. One amd64 disk bundle completed. That output and the amd64 in-memory bundle both failed with `0xc0000005` before printing a success line in either mode.
