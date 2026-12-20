"""Verify closed 21A inventory, run all checks serially, rebuild twice."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
NAME = "frontier_c_exact_timeperiodic_two_shell_3d_v2"
TEX = "main frequency work crossing profiles scattering limits".split()
TESTS = {"exact": 5, "constraints": 5, "orbits": 15, "passage": 10}
DIRS = {"paper", "diagnostics", "verify"}
ITEMS = set("""STATUS.md HANDOFF.md milestone.json paper/main.pdf
verify/INPUTS.sha256 verify/AUDIT.md verify/build.log verify/reproduce.sh
verify/build.sh verify/replay.py""".split())
ITEMS.update(f"paper/{name}.tex" for name in TEX)
ITEMS.update(f"diagnostics/{name}.{ext}" for name in TESTS for ext in ("py", "log"))
PINS = set("""../angle_time/notes/CONTRACT.md
../frontier_c_17d_single_orbit_diagonalization/STATUS.md
../alltime_rigidity_sub_beta3_v3/STATUS.md
../alltime_rigidity_sub_beta3_v3/paper/main.tex
../alltime_rigidity_sharp_endpoint_v2/STATUS.md
../alltime_rigidity_sharp_endpoint_v2/paper/main.tex
../fable_existence/phase2/STATUS.md
../fable_existence/phase2/periodic/main.tex
../frontier_c_gap_mode_multiharmonic_closure/STATUS.md
../frontier_c_vrr_nutation_and_alltime_lift/STATUS.md
../frontier_c_vrr_nutation_and_alltime_lift/HANDOFF.md""".split())
PINS.update({"../frontier_c_exact_timeperiodic_two_shell_3d/PACKAGE.sha256",
             "../frontier_c_exact_timeperiodic_two_shell_3d/paper/main.pdf",
             "../independent_audit_frontier_c_21a_periodic_3d_gemini_20261219/REVIEW_FRONTIER_C_21A_PERIODIC_3D.md"})
PINS.update("../frontier_c_vrr_nutation_and_alltime_lift/paper/" + k + ".tex"
            for k in "main planes reduced rotor auxiliary radial transfer interior".split())
RESULTS = "main range fgr jacobi cross tilt launch poisson sources fast scatter even stream edge".split()


def require(ok, msg):
    if not ok:
        raise SystemExit("FAIL " + str(msg))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def manifest(key, allowed, check):
    hashes = {}
    for line in (ROOT / key).read_text(encoding="utf-8").splitlines():
        match = re.fullmatch(r"([a-f0-9]{64})  ([A-Za-z0-9_./-]+)", line)
        require(match and match[2] not in hashes, "manifest syntax or duplicate " + key)
        hashes[match[2]] = match[1]
    require(hashes.keys() == allowed, f"manifest membership {hashes.keys() ^ allowed}")
    if check:
        for item, value in hashes.items():
            path = ROOT / item
            require(path.resolve() == (ROOT.parent / item[3:] if item.startswith("../")
                                        else ROOT / item), "redirected path " + item)
            require(path.is_file() and digest(path) == value, "hash " + item)
    return hashes


def inventory(inputs):
    files, dirs = set(), set()
    for path in ROOT.rglob("*"):
        key = path.relative_to(ROOT).as_posix()
        require(not path.is_symlink(), "symlink " + key)
        if path.is_dir():
            dirs.add(key)
        else:
            require(path.is_file(), "special file " + key)
            files.add(key)
    require(dirs == DIRS, "directory membership " + str(dirs ^ DIRS))
    expected = ITEMS | {"PACKAGE.sha256"}
    require(files == expected, "file membership " + str(files ^ expected))
    hashes = manifest("PACKAGE.sha256", ITEMS, True)
    manifest("verify/INPUTS.sha256", PINS, inputs)
    data = json.loads((ROOT / "milestone.json").read_text(encoding="utf-8"))
    require(data["unfiled"] is True and data["review"] == {"status": "pending"} and
            data["lane_id"] == "astrophysics-nonlinear-3d-damping" and
            data["patch"]["status"] == "development" and
            data["base_revision"] == 0 and not data.get("add_to_publication_queue"),
            "pending receipt scope")
    pdf = Path(data["patch"]["main_manuscript_path"])
    require(pdf.is_absolute() and pdf.parts[-3:] == (NAME, "paper", "main.pdf"), "receipt PDF")
    evidence = {str(pdf.parents[1] / k): v for k, v in hashes.items() if k != "milestone.json"}
    recorded = data["evidence"]
    require(len(recorded) == len(evidence) and
            {r["path"]: r["sha256"] for r in recorded} == evidence, "receipt evidence")
    includes = []
    for stem in TEX:
        src = (ROOT / "paper" / (stem + ".tex")).read_text(encoding="utf-8")
        includes += re.findall(r"\\input\{([^}]+)\}", src)
    require(sorted(includes) == sorted(TEX[1:]), "TeX module membership")
    if inputs:
        quote = (ROOT / "../angle_time/notes/CONTRACT.md").read_bytes().splitlines()[2]
        for name in ("STATUS.md", "HANDOFF.md", "paper/limits.tex"):
            require((ROOT / name).read_bytes().splitlines().count(quote) == 1,
                    "contract line 3 " + name)
    print("PASS", len(hashes), "closed payload hashes and", len(evidence), "receipt hashes,",
          len(PINS), "input hashes and contract" if inputs else "input names only", flush=True)


def diagnostics():
    for stem, number in TESTS.items():
        script = ROOT / "diagnostics" / (stem + ".py")
        result = subprocess.run([sys.executable, "-I", "-B", "-W", "error", str(script)],
                                cwd=ROOT, stdout=subprocess.PIPE, check=True)
        require(result.stdout == script.with_suffix(".log").read_bytes(), stem + " log")
        lines = result.stdout.decode("ascii").splitlines()
        pairs = [line for line in lines if line.startswith("PASS ")]
        require(len(pairs) == number and all(s.count("   REJECT ") == 1 for s in pairs),
                stem + " pair count")
        print("PASS", stem, number, "checks and", number, "rejected controls", flush=True)


def report(out):
    pdf = out / "main.pdf"
    info = (out / "info").read_text(encoding="utf-8")
    count = int(re.search(r"Pages:\s+(\d+)", info)[1])
    pages = [p.strip() for p in (out / "text").read_text(encoding="utf-8").split("\f") if p.strip()]
    require(len(pages) == count == 21 and min(map(len, pages)) > 1000, "page extraction")
    text = " ".join(" ".join(pages).lower().split())
    require("rung 7 remains open" in text and "??" not in text and
            "the forward decision" in text and "necessary radial streaming" in text,
            "scope statements")
    renders = sorted(out.glob("page-*.pgm"))
    require(len(renders) == count, "page rendering count")
    for path in renders:
        raw = path.read_bytes()
        require(raw.startswith(b"P5") and sum(x < 190 for x in raw[50:]) > 1400, path)
    aux = (out / "main.aux").read_text(encoding="utf-8")
    rows = re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{(\d+)\}.*?\{(theorem|equation)\.", aux)
    require(len({r[0] for r in rows}) == len(rows), "duplicate TeX label")
    results = [(key, int(n), page) for key, n, page, kind in rows if kind == "theorem"]
    require([(key, n) for key, n, _ in results] == list(zip(RESULTS, range(1, 15), strict=True)),
            "statement numbering")
    equations = [n for _, n, _, kind in rows if kind == "equation"]
    require(len(equations) == len(set(equations)) == 35, "equation numbering")
    lines = ["Two clean output directories, three pdfLaTeX passes each, stable auxiliary files.",
             "No final TeX warnings, missing characters, overfull or underfull boxes.",
             f"{count} pages extracted and rendered. {len(results)} statements, {len(equations)} equations.",
             "PDF SHA256 " + digest(pdf)]
    lines += [f"{number:02}  {key:12}  page {page}" for key, number, page in results]
    lines += ["Equation sequence  " + " ".join(equations)]
    return ("\n".join(lines) + "\n").encode("ascii")


def fresh_builds():
    with tempfile.TemporaryDirectory(prefix=".replay.", dir=ROOT) as tmp:
        outputs = []
        for name in ("one", "two"):
            out = Path(tmp) / name
            out.mkdir()
            print("Fresh build", name, flush=True)
            subprocess.run(["sh", "verify/build.sh", str(out)], cwd=ROOT, check=True)
            outputs.append(((out / "main.pdf").read_bytes(), report(out)))
        require(outputs[0] == outputs[1], "fresh PDF bytes or report differs")
        return outputs[0]


def main():
    require(sys.argv[1:] in ([], ["--with-inputs"]), "usage  sh verify/reproduce.sh [--with-inputs]")
    check_inputs = len(sys.argv) == 2
    inventory(check_inputs)
    diagnostics()
    pdf, record = fresh_builds()
    require(pdf == (ROOT / "paper/main.pdf").read_bytes(), "packaged PDF bytes")
    require(record == (ROOT / "verify/build.log").read_bytes(), "build record")
    inventory(check_inputs)
    print("PASS both fresh PDFs equal paper/main.pdf. All checks completed offline.")


if __name__ == "__main__":
    main()
