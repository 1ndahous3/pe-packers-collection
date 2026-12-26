# Enigma Protector

[Downloads](https://www.enigmaprotector.com/en/downloads.html) · [x86 demo](https://www.enigmaprotector.com/assets/files/enigma_en_demo.exe) · [x64 demo](https://www.enigmaprotector.com/assets/files/enigma64_en_demo.exe) · [Shared inputs](../../fixtures/README.md)

| Demo | Input | EXE | DLL |
| --- | --- | --- | --- |
| 7.80 build 20250205 | x86 | [Passed](packed-fixtures/7.80/fixture-x86-exe/) | [Passed](packed-fixtures/7.80/fixture-x86-dll/) |
| 7.80 build 20250205 | amd64 | [Passed](packed-fixtures/7.80/fixture-amd64-exe/) | [Passed](packed-fixtures/7.80/fixture-amd64-dll/) |
| 7.80 | ARM64 | No native edition found | No native edition found |

**Interactive startup.** Wait for the demo notice and click the prompt to continue. This also applies to DLL loads and wait mode.

On Windows x64, all four images passed normal and wait checks with the expected marker checksums. Neither complete strings nor binary markers were visible on disk. Both DLLs retained all four exports and ordinals. The two callbacks worked by name and ordinal.

## Building and packing

Extract each demo with [innoextract](https://constexpr.org/innoextract/). The x86 and amd64 cases use the matching `enigma32.exe` and `enigma64.exe` consoles from `app/`. Use temporary copies of the manifest-verified `basic.exe` and `basic.dll`. The console project is an empty `<EnigmaProject Version="1.60"/>` XML document named `basic.enigma` or `basic.enigma64`. Set the input and separate output names with the console's input and output arguments. These cases use default settings, with no functions selected for virtualization.

On a Windows x64 desktop with WOW64, run `python -B packers/enigma-protector/verify.py`. The [verifier](verify.py) clicks only the test process's 502 × 252 demo window and measures wait duration after the success line.
