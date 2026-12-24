"""Show native fixture inputs and actual wrapper machines without running any PE.

Examples:
    python tools/fixture_matrix.py --gaps
    python tools/fixture_matrix.py winrar-sfx 7zs --variants

A dash means no retained file, not a claim about product support. Architecture
columns come from the input directory. Values come from the outer PE header.
An EXE with a bundled DLL stays an EXE. CLR fixtures have their own matrix.
"""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
import re
import struct
import sys

PACKERS = Path(__file__).resolve().parents[1] / "packers"
ARCHES = ("x86", "amd64", "arm64")
MACHINES = {0x014C: "x86", 0x8664: "amd64", 0xAA64: "arm64"}
CASE = re.compile(r"fixture-(x86|amd64|arm64)-(exe|dll)")
MANAGED = re.compile(r"fixture-net[\d.]+-(?:x86|amd64|arm64|anycpu)-(?:exe|dll)")


def outer_machine(path):
    with path.open("rb") as stream:
        dos = stream.read(64)
        if len(dos) != 64 or dos[:2] != b"MZ":
            raise ValueError(f"{path}: invalid DOS header")
        stream.seek(struct.unpack_from("<I", dos, 60)[0])
        header = stream.read(24)
        if len(header) != 24 or header[:4] != b"PE\0\0":
            raise ValueError(f"{path}: invalid PE header")
    machine = struct.unpack_from("<H", header, 4)[0]
    return MACHINES.get(machine, f"0x{machine:04x}")


def inventory(folders):
    rows = defaultdict(dict)
    for folder in folders:
        base = folder / "packed-fixtures"
        for path in base.rglob("*"):
            if not path.is_file() or path.suffix.lower() not in (".exe", ".dll"):
                continue
            parts = path.relative_to(base).parts
            if len(parts) < 3:
                raise ValueError(f"{path}: expected a version and fixture directory")
            version, case = parts[:2]
            if MANAGED.fullmatch(case):
                continue
            match = CASE.fullmatch(case)
            if not match:
                raise ValueError(f"{path}: unknown fixture directory")
            arch, kind = match.groups()
            variant = "/".join(parts[2:])
            rows[folder.name, version, kind, variant][arch] = outer_machine(path)
    return rows


def render(rows, variants=False, gaps=False):
    # Filter by filename first. Equal totals can hide different missing variants.
    groups = defaultdict(lambda: defaultdict(Counter))
    for (name, version, kind, variant), machines in sorted(rows.items()):
        if gaps and len(machines) == len(ARCHES):
            continue
        key = (name, version, kind, variant) if variants else (name, version, kind)
        for arch, machine in machines.items():
            groups[key][arch][machine] += 1
    header = ["Packer", "Version", "Input"]
    if variants:
        header.append("Variant")
    yield "\t".join([*header, *ARCHES])
    for key, columns in groups.items():
        values = []
        for arch in ARCHES:
            machines = columns[arch]
            values.append(", ".join(f"{machine}*{n}" if n > 1 else machine
                                    for machine, n in sorted(machines.items())) or "-")
        yield "\t".join([*key, *values])


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("packers", nargs="*", help="packer directory names (default: all)")
    parser.add_argument("--variants", action="store_true", help="split rows by relative filename")
    parser.add_argument("--gaps", action="store_true", help="only variants missing from at least one architecture")
    args = parser.parse_args()
    folders = {p.name: p for p in PACKERS.iterdir() if p.is_dir()}
    unknown = set(args.packers) - folders.keys()
    if unknown:
        parser.error("unknown packers: " + ", ".join(sorted(unknown)))
    selected = args.packers or sorted(folders)
    rows = inventory(folders[name] for name in selected)
    for line in render(rows, args.variants, args.gaps):
        print(line)
    present = {key[0] for key in rows}
    for name in sorted(set(selected) - present):
        print(f"{name}: no retained native fixtures", file=sys.stderr)


if __name__ == "__main__":
    main()
