"""Closed, offline replay from the root of an isolated copy."""
from argparse import ArgumentParser
from hashlib import sha256
import json
import os
from pathlib import Path
import re
from subprocess import run, PIPE, STDOUT
import sys
from tempfile import TemporaryDirectory

CONTRACT = "verify/inputs/angle_time/notes/CONTRACT.md"
TEX = {f"paper/{name}.tex" for name in
       "main angular chain range stability planes criterion scope".split()}
UPSTREAM = {
    "frontier_c_echo_cancellation_vs_cascade": "closure echo main short",
    "frontier_c_k2_gevrey_past_delta1": "gevrey main material projection quadratic real rough tail",
    "frontier_c_k2_modulated_equilibrium_sharpness": "amplification comparison linear main residual returns selection transfer",
    "frontier_c_k2_sharp_damping_echo_threshold_v2": "echo main",
    "frontier_c_modulated_well_global_damping_v2": "main packet",
    "frontier_c_nonradial_3d_damping_k2": "causal cubic echo forward launch main radius trace",
    "frontier_c_nonradial_3d_echo_and_modulation": "cascade general jeans long main moving rough slices strongerr",
    "frontier_c_spherical_cutoff_damping_v2": "closure current lag main precision result tube",
    "frontier_c_vrr_nutation_and_alltime_lift_v2": "auxiliary interior main planes prepared radial reduced rotor transfer",
    "general_k_analytic_stability_v2": "explicit geometry limits main thresholds",
}
INPUTS = {CONTRACT}
for slug, stems in UPSTREAM.items():
    INPUTS.update(f"verify/inputs/{slug}/paper/{stem}.tex" for stem in stems.split())
OWN = TEX | set("""STATUS.md HANDOFF.md milestone.json paper/main.pdf
diagnostics/exact.py diagnostics/numeric.py verify/reproduce.sh verify/replay.py
verify/INPUTS.sha256 verify/AUDIT.md verify/build.log verify/exact.log verify/numeric.log""".split())
MANIFEST = "PACKAGE.sha256"
ALLOWED = OWN | INPUTS | {MANIFEST}
DIRS = {str(d) for name in ALLOWED for d in Path(name).parents} - {"."}
BAD = re.compile(rb"(?im)(?:^!|(?:^|\s)warning(?:[:\s]|$)|overfull|underfull|"
                 rb"missing character|undefined references?|multiply defined|fatal error)")


def check(condition, reason):
    if not condition:
        raise ValueError(reason)


def digest(name):
    return sha256(Path(name).read_bytes()).hexdigest()


def parse(body, expected):
    result = {}
    check(body.endswith("\n"), "missing final newline")
    for line in body.splitlines():
        m = re.fullmatch(r"([a-f0-9]{64})  ([A-Za-z0-9._/-]+)", line)
        check(m and m[2] in expected and m[2] not in result, f"invalid entry {line}")
        result[m[2]] = m[1]
    check(list(result) == sorted(expected), "manifest keys or ordering")
    return result


def hashes(path, expected):
    records = parse(Path(path).read_bytes().decode("ascii"), expected)
    for name, value in records.items():
        check(digest(name) == value, "hash mismatch "+name)
    return records


def closed():
    files, dirs = set(), set()
    for p in Path(".").rglob("*"):
        check(not p.is_symlink(), "link "+str(p))
        if p.is_dir():
            dirs.add(str(p))
        else:
            check(p.is_file(), "non-regular "+str(p))
            files.add(str(p))
    check(files == ALLOWED, f"inventory discrepancy {files ^ ALLOWED}")
    check(dirs == DIRS, f"directory discrepancy {dirs ^ DIRS}")
    return hashes(MANIFEST, ALLOWED - {MANIFEST})


def verify_receipt(rows):
    data = json.loads(Path("milestone.json").read_bytes())
    check(data["unfiled"] is True and data["review"] == {"status": "pending"}
          and data["base_revision"] == 0 and data["lane_id"] == "astrophysics-nonlinear-3d-damping"
          and not data.get("add_to_publication_queue"), "receipt status")
    check(data["patch"]["main_manuscript_path"] == "paper/main.pdf", "manuscript path")
    actual = data["evidence"]
    expected = [{"path": k, "sha256": rows[k]} for k in sorted(OWN - {"milestone.json"})]
    check(expected == actual, "receipt evidence")


def verbatim():
    line = Path(CONTRACT).read_bytes().splitlines()[2]
    check(line.startswith(b"Started 15 December 2026"), "contract identifier")
    for p in ("STATUS.md", "HANDOFF.md", "paper/main.tex"):
        check(Path(p).read_bytes().splitlines().count(line) == 1, "contract line "+p)


def controls():
    ok = "0"*64+"  a\n"
    for bad in (ok*2, ok.replace("  a", "  ../a"), ok.rstrip(), "", ok.replace("0", "z"),
                ok.replace("  a", "  /a"), ok+"1"*64+"  extra\n"):
        try:
            parse(bad, {"a"})
        except ValueError:
            continue
        raise ValueError("manifest control accepted")
    for message in (b"LaTeX Warning: issue", b"Overfull \\hbox", b"Underfull \\vbox",
                    b"Missing character:", b"pdfTeX warning (ext4)", b"! Error"):
        check(BAD.search(message), "log guard accepted simulated defect")


def command(argv, **kwargs):
    result = run(argv, stdout=PIPE, stderr=STDOUT, stdin=None, **kwargs)
    check(result.returncode == 0, result.stdout[-3400:].decode(errors="replace"))
    return result.stdout


def raster(cwd, env):
    def execute(*argv):
        return command(list(argv), cwd=cwd, env=env)
    meta = execute("pdfinfo", "main.pdf")
    count = int(re.search(rb"(?m)^Pages:\s+([0-9]+)", meta)[1])
    check(count == 30, "truncated manuscript")
    fonts = execute("pdffonts", "main.pdf")
    check(b"Type 3" not in fonts, "bitmap fonts")
    body = b" ".join(execute("pdftotext", "-layout", "main.pdf", "-").split())
    check(b"Rung 7 remains open" in body and b"??" not in body, "scope or references")
    check(all(x in body for x in (b"Lemma 1 (Alternating magnetic sectors)",
          b"Theorem 2 (Nonradial amplification)", b"Lemma 3.", b"An axisymmetric chain",
          b"Theorem 4 (Infinite-dimensional range)", b"Theorem 5 (A nonsymmetric neighborhood)",
          b"Lemma 6.", b"A launch test with matching time power", b"Theorem 7 (Uniform windows",
          b"Theorem 8 (Spatial energy tests)", b"Proposition 9 (A concentration test",
          b"Forward contract and audit boundary")), "section coverage")
    check(not execute("pdftoppm", "-gray", "-scale-to", "640", "main.pdf", "proof"), "renderer")
    pages = list(cwd.glob("proof-*.pgm"))
    check(len(pages) == count, "page count mismatch")
    for page in pages:
        magic, extent, white, pixels = page.read_bytes().split(b"\n", 3)
        w, h = map(int, extent.split())
        check((magic, white, len(pixels)) == (b"P5", b"255", w*h), "raster format")
        ink = [k for k,value in enumerate(pixels) if value < 200]
        check(len(ink) > 1600, "empty page "+page.name)
        check(min(i % w for i in ink) > 24 and max(i % w for i in ink) < w-24
              and ink[0]//w > 15 and ink[-1]//w < h-15, "margin "+page.name)
    return count


def build(cwd):
    cwd.mkdir()
    for name in TEX:
        (cwd/Path(name).name).write_bytes(Path(name).read_bytes())
    env = dict(os.environ)
    for key in ("TEXINPUTS", "TEXMFOUTPUT", "TEXFORMATS", "TEXMFCNF", "TEXMF"):
        env.pop(key, None)
    for key in ("HOME", "TMPDIR", "TMP", "TEMP", "XDG_CACHE_HOME", "TEXMFVAR",
                "TEXMFCONFIG", "TEXMFHOME", "TEXMFCACHE", "VARTEXFONTS"):
        env[key] = "."
    env.update(SOURCE_DATE_EPOCH="1797724800", FORCE_SOURCE_DATE="1", TZ="UTC", LC_ALL="C",
               MKTEXPK="0", MKTEXTFM="0", MKTEXFMT="0")
    aux = []
    for i in range(3):
        command(["pdflatex", "-halt-on-error", "-file-line-error", "-interaction=nonstopmode",
                 "-no-shell-escape", "main.tex"], cwd=cwd, env=env)
        aux.append((cwd/"main.aux").read_bytes())
    check(aux[1] == aux[2], "third pass changed auxiliary data")
    log = (cwd/"main.log").read_bytes()
    failure = BAD.search(log)
    check(not failure, "TeX log defect "+str(failure))
    count = raster(cwd, env)
    return (cwd/"main.pdf").read_bytes(), count


def rebuild():
    with TemporaryDirectory(prefix=".serial-", dir=".") as tmp:
        first, n1 = build(Path(tmp)/"one")
        second, n2 = build(Path(tmp)/"two")
        check(first == second and n1 == n2, "fresh builds disagree")
        check(first == Path("paper/main.pdf").read_bytes(), "distributed PDF differs")
    return ("PASS two independent serial pdflatex builds, three passes each, stable auxiliary files\n"
            "PASS zero final warnings, bad boxes, missing glyphs and unresolved references\n"
            f"PASS raster count and margins for {n1} pages in each build\n"
            "PASS byte equality with distributed PDF\n"
            f"{sha256(first).hexdigest()}  paper/main.pdf\n")


def main():
    parser = ArgumentParser()
    parser.add_argument("--with-inputs", action="store_true")
    args = parser.parse_args()
    controls()
    initial = closed()
    verify_receipt(initial)
    print("PASS closed package, local receipt, seven manifest and six log controls")
    if args.with_inputs:
        pins = hashes("verify/INPUTS.sha256", INPUTS)
        check(all(initial[k] == v for k,v in pins.items()), "input binding")
        print(f"PASS {len(pins)} bundled upstream files")
    verbatim()
    print("PASS verbatim contract line 3 in status, handoff and manuscript")
    for test in ("exact", "numeric"):
        output = command([sys.executable, "-I", "-B", "-W", "error", "diagnostics/"+test+".py"])
        check(output == Path("verify/"+test+".log").read_bytes(), test+" log mismatch")
        print(output.decode("ascii"), end="")
        changes = ("vrr", "phase", "time", "work", "zonal", "drift") if test == "exact" else ("angular", "trace", "turn")
        for name in changes:
            rejected = run([sys.executable, "-I", "-B", "-W", "error", "diagnostics/"+test+".py",
                            "--corrupt", name], stdout=PIPE, stderr=STDOUT)
            check(rejected.returncode == 7 and rejected.stdout == ("REJECT "+name+"\n").encode("ascii"),
                  "bad negative control "+name)
            print("PASS rejected deliberate defect "+name+" (exit 7)")
    message = rebuild()
    check(message.encode("ascii") == Path("verify/build.log").read_bytes(), "build record")
    print(message, end="")
    check(initial == closed(), "package changed during replay")
    print("PASS serial offline replay. Independent mathematical review remains pending.")


if __name__ == "__main__":
    main()
