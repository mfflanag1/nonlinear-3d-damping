"""Re-enact the nine reported probes and exercise the new source guards.

All changes are to disposable private copies. No --plant hooks are used.
"""
from fractions import Fraction
from pathlib import Path
from struct import unpack_from
import os
import shutil
import subprocess
import sys

work = Path(sys.argv[1]).resolve()
mirror = work / "mirror"
case = mirror / "verifier"
case.mkdir(parents=True)
for line in Path("verify/INPUTS.sha256").read_text().splitlines():
    source = Path(line.split("  ")[1])
    if source.suffix in {".h", ".cpp", ".tex", ".txt", ".tsv"}:
        target = mirror / source.relative_to("..")
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
shutil.copytree("results/native", case / "results/native")
shutil.copytree("src", case / "src")
for bits in ("160", "224"):
    shutil.copytree(work / bits, case / bits)

D = mirror / "dipole_embedded_exclusion_v2"
Q = mirror / "quadrupole_embedded_exclusion"
H = mirror / "high_degree_cutoff_sharpening"
native = case / "results/native"
coverage = work / "coverage"


def trial(label, exe, code, reason):
    proc = subprocess.run([exe, case, label + ".tsv"], cwd=case, capture_output=True)
    message = proc.stderr.decode().strip()
    if proc.returncode != code or reason not in message:
        raise ValueError((label, proc.returncode, message))
    if code == 0:
        if message or proc.stdout != Path("results/coverage.log").read_bytes() or (
                case / (label + ".tsv")).read_bytes() != Path("results/strips.tsv").read_bytes():
            raise ValueError("baseline")
        print("PASS private baseline, byte-identical coverage and strips")
    else:
        if code == 1 and not message.startswith("REJECT 0 " + reason + " "):
            raise ValueError("wrong detector")
        print(label, "exit=" + str(proc.returncode), message)


def mutate(label, path, change, code, reason, compile_copy=False):
    if not path.resolve().is_relative_to(mirror):
        raise ValueError("mutation outside mirror")
    clean = path.read_bytes()
    altered = change(clean)
    if altered == clean:
        raise ValueError("ineffective change " + label)
    try:
        path.write_bytes(altered)
        exe = coverage
        if compile_copy:
            exe = case / label
            subprocess.run([os.environ.get("CC", "cc"), "-std=c11", "-Wall", "-Wextra", "-Werror",
                            "-O2", "-fno-fast-math", "-ffp-contract=off",
                            "-I" + sys.argv[2] + "/include", *sorted(Path("src").glob("*.c")),
                            "-L" + sys.argv[2] + "/lib", "-lflint", "-o", exe], cwd=case, check=True)
        trial(label, exe, code, reason)
    finally:
        path.write_bytes(clean)


def replace(old, new):
    def perform(data):
        if data.count(old.encode()) != 1:
            raise ValueError(old)
        return data.replace(old.encode(), new.encode())
    return perform


def strip_change(index, shorten=False):
    def perform(data):
        lines = data.decode().splitlines()
        header, summary = lines[1].split(), lines[-2].split()
        row = lines[2 + index].split()
        if row[:2] != ["row", str(index)]:
            raise ValueError(row)
        removed = int(row[6])
        if shorten:
            # Stop one full cell early, keeping the trace structurally valid.
            removed = 1
            row[5] = row[7] = str(int(row[5]) - int(header[4]))
            row[6] = str(int(row[6]) - 1)
            lines[2 + index] = " ".join(row)
        else:
            del lines[2 + index]
            header[-1] = str(int(header[-1]) - 1)
            summary[-2] = "rows=" + header[-1]
        summary[-1] = "boxes=" + str(int(summary[-1].split("=")[1]) - removed)
        lines[1], lines[-2] = " ".join(header), " ".join(summary)
        return ("\n".join(lines) + "\n").encode()
    return perform


def collapse_w(data):
    pos = 16 * (8 + 4 * 32 * 200)
    return data[:pos+8] + data[pos:pos+8] + data[pos+16:]


def remove_cell(data):
    rows = data.splitlines(keepends=True)
    del rows[1636]
    return b"".join(rows)


trial("baseline", coverage, 0, "")
mutate("M1", native / "H_200_224.log", strip_change(200, True), 1, "orbit-suffix")
mutate("M2a", native / "C_200_224.log", strip_change(50), 1, "strip-gap")
mutate("M2b", native / "B_200_224.log", strip_change(312), 1, "J-max")
mutate("M4", case / "src/spectra.c", replace(
    "    if (plant==5)", "    if (pop->star==200 && pop->bits==224) --v[1636].hi;\n    if (plant==5)"),
    1, "frequency-gap", True)
mutate("M5", case / "src/high.c", replace(
    "        spectrum(cover,n);", """        if (ell==7 && p->star==200 && p->bits==224) {
            --n;
            memmove(cover+10,cover+11,(n-10)*sizeof *cover);
        }
        spectrum(cover,n);"""), 1, "frequency-gap", True)
mutate("M6", case / "224/200.bin", collapse_w, 2, "Arb knot not strictly inside source interval")
mutate("M8", D / "paper/main.tex", replace(r"Fix $\omega\ge24$", r"Fix $\omega\ge25$"), 2, "D joins")
mutate("M9", Q / "verify/logs/224/cells200.tsv", remove_cell, 2, "Q ledger")
# P1 shortens an empty overhang. The baseline has checked the enclosures
# at both knots. On this interior segment |W'| <= 34 in squared radius.
row = (native / "H_200_224.log").read_text().splitlines()[202].split()
i, j = int(row[2]), int(row[5])
table = (case / "224/200.bin").read_bytes()
lo_j, = unpack_from("<d", table, 128+64*j)
hi_i, = unpack_from("<d", table, 136+64*i)
if (i,j) != (12800,27584) or Fraction(lo_j)-Fraction(hi_i) <= Fraction(1,1000):
    raise ValueError("P1 no-hole witness")
print("P1 empty overhang, W difference > 1/1000 > 34*20/10^15")
mutate("P1", case / "src/orbits.c", replace(
    "            row_union(p,v,m,i,da);",
    """            if (k==7 && star==200 && bits==224 && r==200) --v[m-1].B;
            row_union(p,v,m,i,da);"""), 1, "orbit-suffix", True)

# Force the lexical guards to act without a digest failure masking them.
for label, path, old, new in [
    ("axis", D/"verify/geometry.h", "i==NT?I(1)", "i==NT?I(.99)"),
    ("Q-count", Q/"verify/degree.cpp", "constexpr int bins=256;", "constexpr int bins=255;"),
    ("Q-edge", Q/"verify/degree.cpp", "o.h.h>=double(t)/bins", "o.h.h>double(t)/bins"),
    ("H-count", H/"verify/mesh.h", "constexpr int HN=512;", "constexpr int HN=511;"),
    ("H-clamp", H/"verify/mesh.h", "ir=min(HN-1,int(h*HN))", "ir=min(HN-2,int(h*HN))"),
]:
    mutate(label, path, replace(old, new), 2, "missing ")
print("PASS 9/9 audit probes and 5/5 source mutations rejected")
