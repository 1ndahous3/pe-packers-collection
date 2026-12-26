# EXECryptor

[StrongBit](https://web.archive.org/web/20030807091844id_/http://www.strongbit.com:80/execryptor.asp) · [Evaluation ZIP](https://web.archive.org/web/20030807091844id_/http://www.softcomplete.com/download/execryptor.zip) · [Shared inputs](../../fixtures/README.md)

## Building and packing

Extract `EXECryptorSetup.exe` from the ZIP and use 7-Zip to unpack the installer. Both the bundled readme and history identify version 2.1.17.

On Windows x64, `EXECryptor.exe` reported runtime error 216 before the project window opened and exited with `0xc0000005`. The console client `EXECrypt.exe` exited with `0xc0000096` when launched without arguments.

The vendor lists 32-bit PE inputs including EXE and DLL. Neither x86 case reached generation. No amd64 or ARM64 support is documented for this release.
