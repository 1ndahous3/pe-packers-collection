"""Generate or verify Windows application packages with Python 3."""
import os
import platform
import shutil
from pathlib import Path
import sys

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "tools"))
import bundle_checks as bundles
import fixture_checks as checks

VERSION = "999-SNAPSHOT"
JAR = HERE / "tools" / VERSION / "bin/jpaxa.jar"


def pack(inputs, name, output):
    home = os.environ.get("JAVA_HOME")
    java = Path(home) / "bin/java.exe" if home else shutil.which("java")
    checks.require(java and Path(java).is_file(), "Set JAVA_HOME to a Java 17+ installation")
    dest = inputs.parent / "result"
    dest.mkdir()
    arm = bundles.input_arch(inputs / name) == "arm64"
    variant = "windows-aarch_64" if arm else "windows-x86_64"
    stub = ["--stub", JAR.with_name("stub-windows-aarch_64.exe")] if arm else []
    result = checks.run([java, "-jar", JAR, "build", f"--variants={variant}", *stub,
                         "--directory", dest, "--output", output.name, inputs,
                         "--", "{{app}}/" + name], inputs.parent, timeout=60, max_processes=4)
    built = dest / f"{output.stem}-{variant}.exe"
    checks.require(result.returncode == 0 and built.is_file(), f"jpaxa needs Java 17+: {result}")
    shutil.copyfile(built, output)


if __name__ == "__main__":
    arm = platform.machine().lower() == "arm64"
    bundles.main(HERE, VERSION, pack, arches=("arm64",) if arm else ("x86", "amd64"),
                 machine="0xaa64" if arm else "0x8664")
