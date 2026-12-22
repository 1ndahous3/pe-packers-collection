# jpaxa

[Source](https://github.com/jbangdev/jpaxa) · [Early access](https://github.com/jbangdev/jpaxa/releases/tag/early-access) · [JAR](https://github.com/jbangdev/jpaxa/releases/download/early-access/jpaxa.jar)

jpaxa combines a native launcher and an application directory. On Windows the launcher extracts the application into a cache and starts the configured command.

## Versions and fixtures

| Build | x86 payload | amd64 payload | DLL as main program |
| --- | --- | --- | --- |
| [999-SNAPSHOT](tools/999-SNAPSHOT/bin/) | [Stock and bundled EXEs](packed-fixtures/999-SNAPSHOT/fixture-x86-exe/) | [Stock and bundled EXEs](packed-fixtures/999-SNAPSHOT/fixture-amd64-exe/) | Both wrappers fail with Windows error 193 |

The Windows launcher is amd64. `packed.exe` starts the stock EXE. `bundle.exe` starts a host that loads the shared DLL. Both passed normal execution, wait and byte-for-byte recovery in fresh profiles.

## Building and packing

The early-access tag moves. The retained JAR matches the copy shipped inside the tested Windows CLI. The [generator](generate.py) needs [Java 17 or newer](https://adoptium.net/temurin/releases/) on `PATH` or in `JAVA_HOME`, plus the [bundle prerequisites](../../tools/README.md#native-application-bundles). It selects `windows-x86_64` and uses `{{app}}` to locate the entry EXE. The packaged fixtures and verification do not require Java.

```powershell
python packers/jpaxa/generate.py --output C:/Temp/jpaxa-cases
python packers/jpaxa/generate.py --verify-only
```
