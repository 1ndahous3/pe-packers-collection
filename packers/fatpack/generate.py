"""Use Fatpack 1.0.0 or 1.5.2 and verify fixtures (Windows, Python standard library).

Source: https://github.com/Fatmike-GH/Fatpack
Pinned revision: 0d04dfa2011a1173dda30b0ff2d6095b6c8261a8
Version 1.0.0 uses the original release binary. Version 1.5.2 was built with
Visual Studio 2022 v143 (14.44.35207), Windows SDK 10.0.26100.0, Release x64.

Build in a fresh temporary checkout from a VS developer shell:
  git clone https://github.com/Fatmike-GH/Fatpack.git
  cd Fatpack
  git checkout 0d04dfa2011a1173dda30b0ff2d6095b6c8261a8
  msbuild Fatpack.sln /t:Rebuild /p:Configuration=Release /p:Platform=x64 /p:WindowsTargetPlatformVersion=10.0.26100.0 /p:PostBuildEventUseInBuild=false /m
Then from build/x64/Release run:
  ResourceAdder.exe Loader_Console_Resource.exe Fatpack.exe 1000
  ResourceAdder.exe Loader_Windows_Resource.exe Fatpack.exe 1001
  ResourceAdder.exe Loader_Console_Section.exe Fatpack.exe 1002
  ResourceAdder.exe Loader_Windows_Section.exe Fatpack.exe 1003
These are the upstream post-build embedding steps, performed synchronously without
its START commands/delays. Keep only the resulting Fatpack.exe in tools/1.5.2/bin;
its four stubs are embedded RCDATA resources. A rebuild can have different bytes;
the hash below identifies the tested retained tool, not a bit-reproducible build.

  python packers/fatpack/generate.py --version 1.0.0 --verify-only
  python packers/fatpack/generate.py
  python packers/fatpack/generate.py --verify-only
  python packers/fatpack/generate.py --probe-failed --output C:/Temp/fatpack-new

1.0.0 uses the default profile. Version 1.5.2 uses the resource or section profile.
Inputs and outputs are unmodified by this helper. Exit zero also occurs on errors,
and WriteConsoleW messages are not available through redirected pipes. Require a
new output plus normal/wait/secret and PE checks. Version 1.5.2 rejects x86 probes.
Version 1.0.0 emits amd64 EXEs for x86 probes. Both turn DLL inputs into
non-callable EXEs or reject them. Invalid outputs are never executed. Only passing amd64 EXEs are published.
Use --output <fresh-directory> to regenerate; no different file is overwritten.
"""
import argparse
import importlib.util
from pathlib import Path
import sys
import tempfile
sys.dont_write_bytecode = True
PACKER = Path(__file__).resolve().parent
ROOT = PACKER.parents[1]
spec = importlib.util.spec_from_file_location('checks', ROOT / 'tools/fixture_checks.py')
CHECK = importlib.util.module_from_spec(spec); spec.loader.exec_module(CHECK)
HASHES = {
    '1.0.0': '81ea0a85baf0030413ce638409948f6d431eae2b0a753d549ec6b33d9ac8a182',
    '1.5.2': '36e9c6e3563e691717b7515b7ac373cbc7513b2da6d23c4ae544e116d0a43aca',
}
PROFILES = {'resource': '-r', 'section': '-s'}


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--output', type=Path)
    parser.add_argument('--verify-only', action='store_true')
    parser.add_argument('--probe-failed', action='store_true')
    parser.add_argument('--version', choices=HASHES, default='1.5.2')
    args = parser.parse_args()
    early = args.version == '1.0.0'
    profiles = {'default': None} if early else PROFILES
    tool = PACKER / 'tools' / args.version / 'bin/Fatpack.exe'
    CHECK.require(CHECK.sha256(tool) == HASHES[args.version], 'Unexpected Fatpack binary')
    output = (args.output or PACKER / 'packed-fixtures' / args.version).resolve()
    cases = [('amd64', 'exe')]
    if args.probe_failed and not args.verify_only:
        cases += [('x86', 'exe'), ('x86', 'dll'), ('amd64', 'dll')]
    for arch, kind in cases:
        source, ref = CHECK.reference(arch, kind)
        for profile, flag in profiles.items():
            target = output / f'fixture-{arch}-{kind}' / f'{profile}.{kind}'
            if args.verify_only:
                CHECK.verify(target, arch, kind); continue
            CHECK.require(not target.exists(), 'Use --verify-only or a fresh --output')
            with tempfile.TemporaryDirectory(prefix='pe-fatpack-') as temp:
                work = Path(temp); sample = work / f'fixture-input.{kind}'; packed = work / f'packed.{kind}'
                sample.write_bytes(source.read_bytes())
                cmd = [tool, sample, packed]
                if flag:
                    cmd.append(flag)
                result = CHECK.run(cmd, work, 30)
                CHECK.require(result.returncode == 0, 'Packer crashed')
                if arch == 'x86' and not early:
                    CHECK.require(not packed.exists(), 'Unexpected x86 output')
                    print(f'{arch}/{kind}/{profile}: no output')
                elif kind == 'dll' or arch == 'x86':
                    info = CHECK.PE.inspect_pe(packed)
                    CHECK.require(info['kind'] == 'EXE' and info['machine'] == '0x8664' and not info['exports'], 'Unexpected output on unsupported input')
                    print(f'{arch}/{kind}/{profile}: EXE wrapper without exports; not executed')
                else:
                    CHECK.verify(packed, arch, kind)
                    CHECK.publish(packed.read_bytes(), target)
                CHECK.require(CHECK.sha256(sample) == ref['sha256'], 'Temporary input changed')
            CHECK.require(CHECK.sha256(source) == ref['sha256'], 'Shared original changed')


if __name__ == '__main__':
    main()
