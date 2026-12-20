"""Authenticate the serial capture and compare native stdout with the strip certificate."""
from collections import defaultdict
from datetime import datetime, timedelta
import csv
import json
from pathlib import Path
import runpy
from struct import unpack_from
import sys


def require(condition, item):
    if not condition:
        raise ValueError(item)


def utc(text):
    stamp = datetime.fromisoformat(text)
    require(stamp.utcoffset() == timedelta(0), text)
    return stamp


def energy_upper(table, i, j):
    """Binary64 endpoint of Geom::h at one native lower corner, in 1/4096 units."""
    def padded(x, direction):
        return x + direction * (abs(x) * 2**-51 + 2**-280)

    _, wi_hi, lower = unpack_from("<ddd", table, 128 + 64*i)
    if j > i:
        wj_lo, = unpack_from("<d", table, 128 + 64*j)
        diff = padded(wj_lo - wi_hi, -1)
        delta = (j-i)*(j+i) / 2**24
        # The minimum product uses the upper reciprocal for a negative numerator.
        side = 1 if diff >= 0 else -1
        reciprocal = padded(1 / padded(delta, side), -side)
        lower = max(lower, padded(diff * reciprocal, -1))
    return padded(-lower * 0.5, 1)


work = Path(sys.argv[1])
native = runpy.run_path("verify/native.py")
digest = native["digest"]
jobs = list(native["jobs"]())
archive = Path("results/native")
fresh = work / "native"
builds = json.loads((archive / "builds.json").read_text())
if fresh.exists():
    actual = json.loads((fresh / "builds.json").read_text())
else:
    actual = native["compile_scans"](work)
require(actual == builds, "native build, headers, flags, executable hashes, nm or otool changed")
runtime = set("""
Unwind_Resume cxa_allocate_exception cxa_atexit cxa_begin_catch cxa_end_catch cxa_free_exception
cxa_throw gxx_personality_v0 stack_chk_fail stack_chk_guard stderrp abort atof atoi bzero exit
fclose feclearexcept fegetround fetestexcept fopen fprintf fscanf fwrite memcpy memmove memset printf
pthread_create pthread_setspecific strcmp strlen strtok
""".split())
for pkg, build in builds.items():
    libs = [Path(line.split()[0]).name for line in build["otool"]]
    require(sorted(libs) == ["libSystem.B.dylib", "libc++.1.dylib"], libs)
    for symbol in build["nm"]:
        require(symbol.startswith("__Z") or symbol.lstrip("_") in runtime, (pkg, symbol))
print("PASS three identical native C++ builds, nm -u and otool -L, direct libm imports=0")

cert = defaultdict(list)
with Path("results/strips.tsv").open() as f:
    for row in csv.DictReader(f, delimiter="\t"):
        name = "{config}_{star}_{bits}.log".format(**row)
        cert[name].append(row)
expected = {name for name, _, _ in jobs}
require(set(cert) == expected and len(expected) == 40, "native inventory")
for directory in ([archive, fresh] if fresh.exists() else [archive]):
    names = expected | {"builds.json"}
    require({p.name for p in directory.iterdir()} == names | {"TRACES.sha256"}, directory)
    hashes = "".join(f"{digest(directory / name)}  {name}\n" for name in sorted(names))
    require((directory / "TRACES.sha256").read_text() == hashes, "native digests")
    previous = None
    nrows = nboxes = 0
    for name, pkg, args in jobs:
        lines = (directory / name).read_bytes().splitlines(keepends=True)
        header, footer = json.loads(lines[0]), json.loads(lines[-1])
        start, end = utc(header.pop("start_utc")), utc(footer.pop("end_utc"))
        require(start < end and (previous is None or previous <= start), (name, "serial UTC"))
        previous = end
        require(footer == {"exit": 0} and header == dict(
            name=name, package=pkg, executable=builds[pkg]["executable"], argv=args,
            table=digest(work / args[3])), (name, "provenance"))
        if directory == fresh:
            stored = (archive / name).read_bytes().splitlines(keepends=True)
            require(stored[1:-1] == lines[1:-1], (name, "fresh native stdout"))
        _, star, bits, _, da, db, nt, pn, threads, *_ = args
        table = (work / args[3]).read_bytes()
        rows = cert[name]
        require(lines[1].decode() == f"native {star} {bits} {da} {db} {nt} {pn} 1 {len(rows)}\n"
                and threads == "1", name)
        count = 0
        for r, (line, row) in enumerate(zip(lines[2:-2], rows, strict=True)):
            word, index, a, A, b, B, cells, reject, last, negative = line.decode().split()
            coords = [row[key] for key in ("strip","a0","a1","b0","b1","cells","step")]
            require(word == "row" and [index,a,A,b,B,cells,db] == coords, (name,r,"row"))
            require(int(index) == r and 0 <= float.fromhex(last) < 2, (name,r,"retained"))
            h = float.fromhex(negative)
            require((row["stop"] == "R" and reject == "-1" and h == 0) or
                    (row["stop"] == "h<0" and reject == B and -2 < h < 0), (name,r,"stop"))
            require(float.fromhex(last) == energy_upper(table, int(a), int(B)-int(db)),
                    (name,r,"last h.h"))
            if reject != "-1":
                require(h == energy_upper(table, int(a), int(B)), (name,r,"rejected h.h"))
            count += int(cells)
        summary = f"scan key={star} DA={da} DB={db} NT={nt} PN={pn} rows={len(rows)} boxes={count}\n"
        require(lines[-2].decode() == summary, (name,"scan"))
        nrows += len(rows)
        nboxes += count
    require((nrows, nboxes) == (13124, 5620276), "native totals")
    tag = "fresh" if directory == fresh else "archived"
    print(f"PASS {tag} 40/40 timestamped native traces, {nrows} strips, {nboxes} boxes")
