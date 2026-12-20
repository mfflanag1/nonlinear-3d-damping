"""Unpack full source tables. The pre-existing CAPs pin their complete hashes."""
import hashlib
from pathlib import Path
import sys

out = Path(sys.argv[1])
ref = Path("../independent_arb_orbit_verifier_20261218/unblind/radial/tables")
q = Path("../quadrupole_embedded_exclusion/verify/logs/inputs.sha256")
h = Path("../high_degree_cutoff_sharpening/verify/logs/environment.log")
hashes = {name: digest for digest, name in map(str.split, q.read_text().splitlines())}
items = Path("verify/table-bytes.txt").read_text().splitlines()
edits = 0
for star in [150, 200]:
    name = f"{star}.bin"
    table = bytearray((ref / name).read_bytes())
    for bits in [160, 224]:
        if bits == 224:
            last = 0
            for line in items:
                code, offset, old, new = line.split()
                if int(code) != star:
                    continue
                i = int(offset)
                if not last < i <= len(table) or table[i-1] != int(old, 8):
                    raise ValueError("byte mismatch")
                table[i-1] = int(new, 8)
                last = i
                edits += 1
        key = f"{bits}/{name}"
        actual = hashlib.sha256(table).hexdigest()
        if actual != hashes[key] or f"{actual}  work/replay.6O7KiO41/{key}\n" not in h.read_text():
            raise ValueError("unrecognized binary table")
        (out / key).write_bytes(table)
        print(actual, key)
if edits != len(items):
    raise ValueError("unexpected edit")
