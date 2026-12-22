"""Generate Enigma Virtual Box cases on Windows x64/WOW64.

Official download: https://www.enigmaprotector.com/assets/files/enigmavb.exe
Extract it without installing, using https://constexpr.org/innoextract/ :
  innoextract -e -d extracted enigmavb.exe
For earlier versions, use the matching vendor archive linked in README.md.
Copy only app/enigmavbconsole.exe into tools/<version>/bin. No runtime DLL is needed.
The console banner says 11.30 Build 20250428; setup metadata says Build 20250429.
No source build is available. The public installer and GUI are not retained.

  python packers/enigma-virtual-box/generate.py --output C:/Temp/evb-new
  python packers/enigma-virtual-box/generate.py --verify-only
  enigmavbconsole.exe project.evb

project.py creates explicit settings: embedded-file virtualization, optional
compression; no registry/storage, temporary mapping, virtual EXE launch or child
sharing. The plain matrix uses no embedded files. All inputs unchanged.
Use --version to reproduce the passing cases for a specific release. The
default remains 11.30. Earlier releases use the plain profile only. The first
two console versions print usage text even after creating a valid output.
  python packers/enigma-virtual-box/generate.py --version 1.30 --verify-only
  python packers/enigma-virtual-box/generate.py --version 10.60 --output C:/Temp/evb-1060
The 11.30 bundle cases reuse ../molebox/bundle/bundle.c with the adjacent CMake project:
  cmake -S packers/enigma-virtual-box/bundle -B C:/Temp/evb-build -G "Visual Studio 17 2022" -A x64 -DCMAKE_SYSTEM_VERSION=10.0.26100.0
  cmake --build C:/Temp/evb-build --config Release
Use -A Win32 for x86. VS 2022 v143 and SDK 10.0.26100.0 are used here.

The adapter wraps unchanged shared EXE/secrets code, loads a byte-identical shared
DLL by name, verifies callbacks by their original ordinals, and validates DATA
below via Win32 file reads. --wait enters the EXE loop; --dll-wait enters the DLL
loop. Missing DLL and corrupt data fail before packing. Bundles are checked alone
in a fresh directory and with corrupt external namesakes. Runtime checks cover
all EXE/DLL secrets, both loops, data and no files left beside the EXE. They are
not a system-wide disk-write trace. Main-PE markers remain visible in both modes;
stored embedded bytes are visible, compressed embedded DLL/data are not verbatim.

Only passing output PEs are published. Build/project files remain temporary.
All runtime tests use one-process jobs; CMake permits bounded build children.
"""
import argparse
import importlib.util
from pathlib import Path
import shutil
import sys
import tempfile
sys.dont_write_bytecode = True
PACKER = Path(__file__).resolve().parent
ROOT = PACKER.parents[1]
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
    return module
CHECK = load('checks', ROOT / 'tools/fixture_checks.py')
PROJECT = load('evb_project', PACKER / 'project.py')
TOOL_HASHES = {
    '1.30': 'd371fb9cbf384441eced14df2df3d7aa39656c652ed1647d3d326aabc95abc8e',
    '3.90': 'b731b0351622210030ff79027eaf7a16315357896bb2945fe4ca83862f3f12ae',
    '6.70': '4584b610ee31dbe21e6dfce5fe49b76447cff531e3f6383d6b485e8a15e1a5c2',
    '9.60': 'fbccd85c9cc571391f11e63a1bb1cf3bce57b45857946e854462982b00f4da9f',
    '10.20': '7daa34fec2b25a109e786c018888e2c8d2023a9b739d1a883cc09f1f866256df',
    '10.30': '1be01cb1cfb9b5a4fc5034ccf0935f7ce2c3421c726d9e2867e1eadca8a161da',
    '10.50': 'fb4a49cad131985384281505ff0917456ef66122ba741fce501b894bf0e8e84d',
    '10.60': '45f769ef208dc32468522106f922a7c638a0f2de46f20f7b434a50fce8980a72',
    '11.30': 'f9be58dea8b070357c4b0b9e5d0caa85fc18842357a5e19f7b2810e22d1ec1b3',
}
FULL_MATRIX = {'10.60', '11.30'}
# Same payload checked by the reused bundle entry; its original case name is intentional.
DATA = b'pe-fixture:molebox:virtual-data:v1\n' + bytes(range(256)) * 16
EXPECTED = 'pe-fixture:basic-dll:ok\npe-fixture:basic-exe:ok'


def check_run(path, code=0, output=None):
    result = CHECK.run([path], path.parent, 10)
    CHECK.require(result.returncode == code and not result.stderr,
                  f'Bundle failed: exit={result.returncode:#x}, stdout={result.stdout!r}, stderr={result.stderr!r}')
    if output is not None:
        CHECK.require(result.stdout.replace(b'\r\n', b'\n') == output, 'Unexpected bundle output')


def check_bundle(path, arch):
    before = path.read_bytes(); info = CHECK.PE.inspect_pe(path)
    _, ref = CHECK.reference(arch, 'exe')
    CHECK.require(info['machine'] == ref['pe']['machine'] and info['kind'] == 'EXE', 'Invalid bundle PE')
    check_run(path, output=(EXPECTED + '\n').encode())
    CHECK.WAIT.check_wait(path, '--wait', EXPECTED, path.parent)
    CHECK.WAIT.check_wait(path, '--dll-wait', 'pe-fixture:basic-dll:ok', path.parent)
    CHECK.require(path.read_bytes() == before, 'Bundle changed on execution')
    CHECK.require(all(bytes.fromhex(s['hex']) in before for s in ref['secrets']), 'Main-PE markers changed')
    print(f'{arch}/{path.name}: PASS EXE/DLL secret checks, data, both waits; main-PE markers visible', flush=True)


def isolated_bundle(path, arch, compressed, directory):
    directory.mkdir(); sample = directory / path.name; shutil.copyfile(path, sample)
    dll, _ = CHECK.reference(arch, 'dll'); data = sample.read_bytes()
    CHECK.require((DATA in data) == (not compressed) and (dll.read_bytes() in data) == (not compressed),
                  'Unexpected embedded-file visibility')
    check_bundle(sample, arch)
    CHECK.require(list(directory.iterdir()) == [sample], 'Bundle left files beside its EXE')
    (directory / 'fixture-bundle.dll').write_bytes(b'Invalid external DLL')
    (directory / 'fixture-data.bin').write_bytes(b'Invalid external data')
    check_bundle(sample, arch)
    CHECK.require((directory / 'fixture-bundle.dll').read_bytes() == b'Invalid external DLL'
                  and (directory / 'fixture-data.bin').read_bytes() == b'Invalid external data',
                  'External namesakes were modified')


def pack(tool, source, output, compressed=False, extras=()):
    project = PROJECT.write(source, output, compressed, extras)
    result = CHECK.run([tool, project], output.parent, 30)
    old_cli = tool.parents[1].name in ('1.30', '3.90')
    message = b'Usage: enigmavbconsole project.evb' if old_cli else b'File successfully saved'
    CHECK.require(result.returncode == 0 and not result.stderr and message in result.stdout
                  and output.is_file(), 'Packing failed: ' + repr(result.stdout))
    CHECK.require_packed(output.read_bytes(), source)


def build(command, work):
    result = CHECK.run(command, work, 180, max_processes=16)
    CHECK.require(result.returncode == 0, result.stdout.decode(errors='replace') + result.stderr.decode(errors='replace'))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--version', choices=TOOL_HASHES, default='11.30')
    parser.add_argument('--output', type=Path)
    parser.add_argument('--verify-only', action='store_true')
    args = parser.parse_args()
    tool = PACKER / 'tools' / args.version / 'bin/enigmavbconsole.exe'
    CHECK.require(CHECK.sha256(tool) == TOOL_HASHES[args.version], 'Unexpected tool')
    output = (args.output or PACKER / 'packed-fixtures' / args.version).resolve()
    saved = {}
    with tempfile.TemporaryDirectory(prefix='pe-enigmavb-') as temp:
        work = Path(temp)
        for arch, platform in [('x86', 'Win32'), ('amd64', 'x64')]:
            if args.version == '1.30' and arch == 'amd64':
                continue
            kinds = ('exe', 'dll') if args.version in FULL_MATRIX else ('exe',)
            for kind in kinds:
                source, _ = CHECK.reference(arch, kind)
                target = output / f'fixture-{arch}-{kind}/default.{kind}'
                if args.verify_only:
                    CHECK.verify(target, arch, kind); continue
                CHECK.require(not target.exists(), 'Use --verify-only or a fresh --output')
                sample = work / f'{arch}-default.{kind}'
                pack(tool, source, sample)
                CHECK.verify(sample, arch, kind)
                saved[target] = sample.read_bytes()
                CHECK.reference(arch, kind)
            if args.version != '11.30':
                continue
            if not args.verify_only:
                directory = work / f'build-{arch}'
                build(['cmake', '-S', PACKER / 'bundle', '-B', directory, '-G', 'Visual Studio 17 2022',
                       '-A', platform, '-DCMAKE_SYSTEM_VERSION=10.0.26100.0'], work)
                build(['cmake', '--build', directory, '--config', 'Release'], work)
                bundle = directory / 'Release/bundle.exe'; dll, _ = CHECK.reference(arch, 'dll')
                shutil.copyfile(dll, bundle.parent / 'fixture-bundle.dll')
                (bundle.parent / 'fixture-data.bin').write_bytes(DATA); check_bundle(bundle, arch)
                negative = work / f'missing-{arch}'; negative.mkdir(); shutil.copyfile(bundle, negative / 'bundle.exe')
                check_run(negative / 'bundle.exe', code=10, output=b'')
                shutil.copyfile(dll, negative / 'fixture-bundle.dll'); (negative / 'fixture-data.bin').write_bytes(b'Corrupt')
                check_run(negative / 'bundle.exe', code=11, output=b'')
            for compressed, profile in [(False, 'store'), (True, 'compressed')]:
                target = output / f'fixture-{arch}-exe/bundle-{profile}.exe'
                if args.verify_only:
                    isolated_bundle(target, arch, compressed, work / f'{arch}-{profile}'); continue
                CHECK.require(not target.exists(), 'Use --verify-only or a fresh --output')
                sample = work / f'{arch}-bundle-{profile}.exe'
                pack(tool, bundle, sample, compressed, [bundle.parent / 'fixture-bundle.dll', bundle.parent / 'fixture-data.bin'])
                isolated_bundle(sample, arch, compressed, work / f'{arch}-{profile}'); saved[target] = sample.read_bytes()
            CHECK.reference(arch, 'exe'); CHECK.reference(arch, 'dll')
        for target, data in saved.items():
            CHECK.publish(data, target)


if __name__ == '__main__':
    main()
