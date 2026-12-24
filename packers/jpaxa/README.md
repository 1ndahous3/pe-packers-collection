# jpaxa

[Source](https://github.com/jbangdev/jpaxa) · [Early access](https://github.com/jbangdev/jpaxa/releases/tag/early-access) · [JAR](https://github.com/jbangdev/jpaxa/releases/download/early-access/jpaxa.jar)

jpaxa combines a native launcher and an application directory. On Windows the launcher extracts the application into a cache and starts the configured command.

## Versions and fixtures

| Build | x86 payload | amd64 payload | ARM64 payload |
| --- | --- | --- | --- |
| [999-SNAPSHOT](tools/999-SNAPSHOT/bin/) | [Stock and bundled EXEs](packed-fixtures/999-SNAPSHOT/fixture-x86-exe/) | [Stock and bundled EXEs](packed-fixtures/999-SNAPSHOT/fixture-amd64-exe/) | [Stock and bundled EXEs](packed-fixtures/999-SNAPSHOT/fixture-arm64-exe/) |

The JAR supplies the amd64 launcher for x86 and amd64 inputs. ARM64 cases use a native launcher. A DLL as the main program failed with Windows error 193 on x86 and amd64. This mode was not tested on ARM64. `packed.exe` starts the stock EXE. `bundle.exe` starts a host that loads the shared DLL. Both passed normal execution, wait and byte-for-byte recovery in fresh profiles.

## Building and packing

The early-access tag moves. The retained JAR matches the copy shipped inside the tested Windows CLI. The [generator](generate.py) needs [Java 17 or newer](https://adoptium.net/temurin/releases/) on `PATH` or in `JAVA_HOME`, plus the [bundle prerequisites](../../tools/README.md#native-application-bundles). It selects `windows-x86_64` on x64 Windows and `windows-aarch_64` with native Python on Windows ARM64. Both use `{{app}}` to locate the entry EXE. The packaged fixtures and verification do not require Java.

For ARM64, pass the external launcher via `--stub`. Build the [unmodified Go source](https://github.com/jbangdev/jpaxa/blob/289775ba829474d13ec7a91a8ba53e0820301425/stub.go) on Windows ARM64 and append the [release separator](https://github.com/jbangdev/jpaxa/blob/289775ba829474d13ec7a91a8ba53e0820301425/jreleaser.yml) with LF endings. The launcher cannot find the archive without it. Place the resulting file beside `jpaxa.jar`. Tested with Go 1.26.12 and Temurin 21.

```powershell
go build -trimpath -ldflags "-s -w" -o stub-windows-aarch_64.exe stub.go
[IO.File]::AppendAllText((Resolve-Path .\stub-windows-aarch_64.exe).Path, "`nJPAXAJPAXAJPAXA`n", [Text.Encoding]::ASCII)
```

```powershell
python packers/jpaxa/generate.py --output C:/Temp/jpaxa-cases
python packers/jpaxa/generate.py --verify-only
```
