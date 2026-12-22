# Fatpack research notes

## Storage modes in 1.5.2

The resource profile stores the LZMA-compressed input as RCDATA and maps the decompressed PE into allocated memory. The section profile appends `.fpack`, rebases the outer loader and reserves enough section space for the restored image. It avoids a separate allocation for the image and clears the outer loader's DYNAMIC_BASE flag. The upstream code labels this mode experimental.

The packer includes separate console/GUI stubs for each mode. ResourceAdder embeds all four into the packer at build time; the generated tool needs no adjacent stub files. Our baseline EXE selects the console variants. Both profiles hide the complete markers on disk and recover all runtime checksums and wait behavior without changing inputs or patching outputs.

## Validation limits

Version 1.5.2 checks for native amd64 input but accepts the DLL flag. It rejects x86 inputs without writing a file. Version 1.0.0 instead produces amd64 executables from both x86 inputs. Both versions turn the amd64 DLL into an EXE without its exports. These mismatched outputs were inspected and discarded without running them. A zero exit code alone does not establish success.

TLS support is implemented by the author's manual mapper, alongside relocation, import, delayed-import and exception handling. These paths require richer fixtures to validate; the baseline contains no TLS or C++ initialization. Behavioral success here does not establish a byte-identical dump or general loader equivalence.

Use `--probe-failed` for the unsupported matrix cells. The generator docstring pins the source revision and records the successful build recipe. No native unpack-to-disk mode was established.
