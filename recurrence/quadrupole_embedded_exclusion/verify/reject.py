"""Damage isolated scratch copies only. Check rejection with optimization flags enabled."""

import shutil, subprocess, sys
from pathlib import Path
from check_sums import check, require

run = Path(sys.argv[1]).resolve()
for bits in (160, 224):
    src = run / str(bits)
    dst = run / f"damaged{bits}"
    dst.mkdir()
    for file in list(src.glob("*.txt")) + list(src.glob("*.tsv")):
        shutil.copyfile(file, dst / file.name)
    for k in (150, 200):
        check(dst, k, bits)
        for part, row, col, delta in (
            ("cells", 0, 0, 1),
            ("cells", 1536, 6, -1),
            ("cells", 2595, 1, 1),
            ("slow", 0, -1, 2**36),
            ("low", 0, -1, -1),
            ("kin", 0, -1, -1),
            ("kin", 1, 1, 1),
            ("trace", 11, 3, 1),
            ("far", 2, 2, 1),
            ("inf", 2, 10, 2**30),
            ("degree", 1, 3, 1),
            ("tail", 0, 1, -1),
            ("tail", 0, 2, 1),
            ("tail", 0, -1, -1),
            ("tail", 4, 0, -1),
            ("tail", 4, 1, -1),
            ("tail", 4, 2, 1),
        ):
            suffix = "tsv" if part in ("tail", "cells") else "txt"
            p = dst / f"{part}{k}.{suffix}"
            old = p.read_bytes()
            a = [line.split() for line in old.decode().splitlines()]
            a[row][col] = str(int(a[row][col]) + delta)
            p.write_text("".join(" ".join(r) + "\n" for r in a))
            try:
                check(dst, k, bits)
            except ValueError as msg:
                print("REJECT", bits, k, part, row, col, msg)
            else:
                raise RuntimeError("certificate corruption accepted")
            finally:
                p.write_bytes(old)
        for part in ("cells", "tail"):
            p = dst / f"{part}{k}.tsv"
            old = p.read_bytes()
            p.write_bytes(b"".join(old.splitlines(keepends=True)[:-1]))
            try:
                check(dst, k, bits)
            except ValueError as msg:
                print("REJECT", bits, k, "truncated", part, msg)
            else:
                raise RuntimeError("accepted a truncated ledger")
            finally:
                p.write_bytes(old)
        # A malformed Arb input must fail in the -DNDEBUG executable.
        bad = dst / "empty.bin"
        bad.write_bytes(b"")
        r = subprocess.run(
            [run / "infinite", str(k), str(bits), bad, "1", dst / "never.txt"],
            capture_output=True,
        )
        require(r.returncode != 0 and b"bad input" in r.stderr, "inactive input guard")
        print("REJECT invalid binary table", k, bits)
print("PASS damaged certificates and runtime guards")
