# Promon SHIELD for Windows

[Windows 5.0 announcement](https://promon.io/security-news/windows-app-protection-native-arm-support) · [Desktop](https://promon.io/products/shield-desktop) · [Integration methods, p. 14](https://promon.io/hubfs/Product%20brochures/promon_shield_desktop-product-brochure.pdf#page=14)

| Release | Native input | EXE | Standalone DLL |
| --- | --- | --- | --- |
| 5.0 | x86 | Unsupported | Unsupported |
| 5.0 | amd64 | Untested | Undocumented |
| 5.0 | ARM64 | Untested | Undocumented |

Version 5.0 introduced native Windows 11 ARM64 support and removed the 32-bit SDK, x86 Application Shielder and WOW64 support. Promon identifies 4.2 LTS as the separate legacy x86 release.

## Building and packing

Application Shielder wraps a compiled EXE in a launcher containing the application and the protection module. The SDK also supports a developer-built launcher. Neither workflow documents a standalone DLL preserving the original exports.

No public 5.0 Shielder distribution was found on the product or release pages. No fixtures were generated.
