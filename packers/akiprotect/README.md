# AkiProtect

[Windows builds](https://www.aki-protector.com/windows.php) · [SHA-256](https://www.aki-protector.com/downloads/SHA256SUMS) · [Manual](https://www.aki-protector.com/docs.php) · [Demo](https://www.aki-protector.com/demo.php)

| Release | Input | EXE | Standalone DLL | Host |
| --- | --- | --- | --- | --- |
| 0.34.0 | x86 | Build blocked | Build blocked | Windows x64 (WOW64) |
| 0.34.0 | amd64 | Build blocked | Build blocked | Windows x64 |
| 0.34.0 | ARM64 | Build blocked | Build blocked | Windows ARM64 |

All three ZIPs matched the vendor checksums. The builders exited with code 1 before writing any output. Each required a local `aki.aksl` builder license file. The archives include `keys/demo.pub` but no builder license. The [demo form](https://www.aki-protector.com/demo.php) offers a serial. Whether it also provisions the builder file is unconfirmed.

## Building and packing

Use the [shared inputs](../../fixtures/README.md#use-in-a-packer-case) with the matching builder from the extracted ZIP. The tests used the LZ4 profile from `BETA_README.txt` and requested DLL output for DLL inputs. No runtime tests were possible.

The bundled `COMPATIBILITY.md` describes DLL loading and optional calls to no-argument exports. Our standalone DLL case requires the original exports, ordinals and `rundll32` callbacks. A successful load alone would not satisfy it.
