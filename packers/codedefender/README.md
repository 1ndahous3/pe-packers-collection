# CodeDefender

[Product and workflow](https://codedefender.io/) · [Supported binaries](https://codedefender.io/faq/) · [Vendor repositories](https://github.com/codedefender-io)

| Native input | EXE | Standalone DLL |
| --- | --- | --- |
| x86 | Unsupported | Unsupported |
| amd64 | Untested | Untested |
| ARM64 | Untested | Untested |

CodeDefender documents Windows x86-64 and ARM64 PE support for executables and DLLs. Its x86-64 target is the collection's amd64 input.

## Building and packing

The documented workflow submits a compiled PE to the service and returns a transformed file. A PDB is optional. The vendor also lists CLI and SDK clients. No public standalone processor was found. No fixtures were uploaded or generated.
