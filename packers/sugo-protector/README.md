# Sugo Protector

[Windows PE support](https://sugo.meowstack.com/en/wiki/technical/native/windows-pe) · [Installation](https://sugo.meowstack.com/en/wiki/usage/install) · [Trial](https://sugo.meowstack.com/en/products/trial)

| Edition | Native inputs | EXE | Standalone DLL |
| --- | --- | --- | --- |
| [PE-X86](https://sugo.meowstack.com/en/products/pe-x86) | x86, amd64 | Untested | Untested |
| [PE-ARM](https://sugo.meowstack.com/en/products/pe-arm) | ARM64 | Untested | Untested |

The Windows PE guide lists EXEs and DLLs for all three architectures. The vendor offers a 30-day trial, but files produced by the trial expire **seven days after generation**. They cannot serve as permanent regression fixtures.

## Building and packing

The installation guide directs users to the account download center for `SGProtect-Setup-windows-x64.exe`. The GUI and `sgprotect_con` console share the same account and activation. No anonymous build was available for testing. The installer architecture is independent of the target PE architecture.
