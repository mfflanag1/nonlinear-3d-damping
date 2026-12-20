"""Run the pinned Release 35 scan serially with row-level instrumentation."""
from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import re
from subprocess import check_output, run
import sys

ROOT = Path("../independent_arb_orbit_verifier_20261218/unblind/p2")
DRIVER = ROOT / "src/geom_dump.cpp"
HEADERS = {
    "dip": Path("../dipole_embedded_exclusion_v2/verify"),
    "quad": Path("../quadrupole_embedded_exclusion/verify"),
    "hd": Path("../high_degree_cutoff_sharpening/verify"),
}
FLAGS = ["-std=c++17", "-O3", "-ffp-model=strict", "-ffp-contract=off",
         "-Wall", "-Wextra", "-Werror", "-DNDEBUG", "-pthread"]


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def now():
    return datetime.now(timezone.utc).isoformat(timespec="microseconds")


def instrument():
    source = DRIVER.read_text()
    edits = [
        ("static int PN;", "\nstatic vector<pair<int,double>> rejected;"),
        ("Geom o(i, j, i + DA, j + DB, PN);",
         '\n    need(o.a*RGRID == i && o.ah*RGRID == min(i+DA,j+DB) && '
         'o.b*RGRID == j && o.bh*RGRID == j+DB, "clipped bounds");\n'
         '    if (o.h.h < 0) rejected.at(i / DA) = {j, o.h.h};'),
        ("vector<vector<Rec>> rows(N);", "\n    rejected.assign(N, {-1, 0.});"),
        ("// per-box C++ margins of the stated global checks (plain double on the C++ bounds; ranking only)",
         "\n" + Path("verify/trace.inc").read_text()),
    ]
    for marker, extra in edits:
        if source.count(marker) != 1:
            raise ValueError(marker)
        source = source.replace(marker, marker + extra)
    return source


def jobs():
    for star in (150, 200):
        for bits in (160, 224):
            for cfg in "ABCDEFGHIJ":
                pkg = "dip" if cfg <= "D" else "quad" if cfg <= "I" else "hd"
                ref = ROOT / f"scan/{pkg}_{cfg}_{star}.scan.txt"
                with ref.open() as f:
                    header = dict(word.split("=") for word in next(f).split()[1:])
                if (int(header["key"]), header["bits"]) != (star, "160"):
                    raise ValueError(ref)
                grid = [header[s] for s in ("DA", "DB", "NT", "PN")]
                args = ["scan", str(star), str(bits), f"{bits}/{star}.bin", *grid, "1",
                        "output", "--omlo", header["omlo"]]
                yield f"{cfg}_{star}_{bits}.log", pkg, args


def compile_scans(work):
    cxx = os.environ.get("CXX", "clang++")
    src = work / "observed.cpp"
    src.write_text(instrument())
    builds = {}
    for pkg, inc in HEADERS.items():
        exe = work / pkg
        flags = FLAGS + (["-DHD"] if pkg == "hd" else []) + ["-I" + str(inc)]
        run([cxx, *flags, str(src), "-o", str(exe)], check=True)
        imports = check_output(["nm", "-u", exe], text=True)
        libs = check_output(["otool", "-L", exe], text=True).splitlines()[1:]
        if re.search(r"^_+(?:sqrt|sin|cos|tan|pow|exp|log|atan|floor|ceil|fabs|fma|hypot)[fl]?$",
                     imports, re.M) or any("libm." in line for line in libs):
            raise ValueError("unexpected math import")
        builds[pkg] = dict(compiler=check_output([cxx, "--version"], text=True).splitlines()[0],
                           flags=flags, driver=digest(DRIVER), instrumented=digest(src),
                           geometry=digest(inc / "geometry.h"), executable=digest(exe),
                           nm=imports.splitlines(), otool=libs)
    return builds


def capture(work, out):
    builds = compile_scans(work)
    out.mkdir()
    (out / "builds.json").write_text(json.dumps(builds, indent=2) + "\n")
    for name, pkg, args in jobs():
        print(now(), name, flush=True)
        info = dict(name=name, package=pkg, executable=builds[pkg]["executable"],
                    argv=args, table=digest(work / args[3]), start_utc=now())
        result = run(["./" + pkg, *args], cwd=work, capture_output=True, check=True)
        end = now()
        if result.stderr or not result.stdout.startswith(b"native "):
            raise ValueError((name, result.stderr))
        with (out / name).open("xb") as f:
            f.write((json.dumps(info, separators=(",", ":")) + "\n").encode())
            f.write(result.stdout)
            f.write((json.dumps(dict(end_utc=end, exit=result.returncode)) + "\n").encode())
    (out / "TRACES.sha256").write_text("".join(
        f"{digest(p)}  {p.name}\n" for p in sorted(out.iterdir())))
    print(now(), "PASS 40 single-worker native scans")


if __name__ == "__main__":
    capture(Path(sys.argv[1]), Path(sys.argv[2]))
