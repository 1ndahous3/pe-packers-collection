"""Build the Onepack CLI with just the native Windows ARM64 runtime."""
import argparse
import os
from pathlib import Path
import platform
import shutil
import subprocess
import tempfile


def adapt(file, changes):
    data = file.read_text(encoding="utf-8")
    for old, new in changes:
        if data.count(old) != 1:
            raise ValueError(f"Unexpected Onepack source in {file}")
        data = data.replace(old, new)
    file.write_text(data, encoding="utf-8")


def build(source, destination):
    if platform.machine().lower() != "arm64" or os.name != "nt":
        raise RuntimeError("Run from native Python on Windows ARM64")
    if destination.exists():
        raise FileExistsError(destination)
    with tempfile.TemporaryDirectory(prefix="onepack-build-") as directory:
        root = Path(directory)
        shutil.copyfile(source / "Cargo.toml", root / "Cargo.toml")
        shutil.copytree(source / "crates", root / "crates", ignore=shutil.ignore_patterns("runtimes"))
        # The bundler replaces the filename after compilation. With optimizations
        # rustc can keep the placeholder's NUL position for the shorter filename.
        with (root / "Cargo.toml").open("a", encoding="utf-8") as manifest:
            manifest.write("\n[profile.release.package.onepack_runtime]\nopt-level = 0\n")
        runtime = root / "crates/onepack_runtime/src/lib.rs"
        bundler = root / "crates/onepack_bundler/src"
        # Respect the private LOCALAPPDATA of each test instead of the real Known Folder.
        adapt(runtime, [("dirs::data_local_dir()", 'std::env::var_os("LOCALAPPDATA").map(PathBuf::from)')])
        adapt(bundler / "lib.rs", [
            ('const RUNNER_LINUX_X64: &[u8] =\n    include_bytes!("runtimes/onepack_runtime_linux");\n', ''),
            ('        m.insert("linux-x64", RUNNER_LINUX_X64);\n', ''),
            ('"windows-x64"', '"windows-arm64"'),
        ])
        env = dict(os.environ, CARGO_PROFILE_RELEASE_STRIP="symbols")
        env["RUSTFLAGS"] = (env.get("RUSTFLAGS", "") + f" --remap-path-prefix={root}=source").strip()

        def cargo(package):
            subprocess.run(["cargo", "build", "--release", "-p", package], cwd=root,
                           env=env, check=True)
            result = root / "target/release" / (package + ".exe")
            data = result.read_bytes()
            offset = int.from_bytes(data[60:64], "little")
            if data[offset:offset+6] != b"PE\0\0\x64\xaa":
                raise ValueError(f"Expected ARM64 {package}")
            return result

        (bundler / "runtimes").mkdir()
        shutil.copyfile(cargo("onepack_runtime"), bundler / "runtimes/onepack_runtime_windows.exe")
        binary = cargo("onepack_bundler")
        with destination.open("xb") as out:
            out.write(binary.read_bytes())


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    build(args.source, args.destination)
