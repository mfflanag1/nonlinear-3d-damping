"""Check the release #29 v2 draft locally. Only a pre-seal recording writes outputs."""
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
JOBS = ("continuity", "algebra", "controls", "invariants", "windows", "response",
        "geometry", "strips", "kernel", "exponents")
THREADS = ("OMP_NUM_THREADS", "OMP_THREAD_LIMIT", "OPENBLAS_NUM_THREADS",
           "BLIS_NUM_THREADS", "GOTO_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
           "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS", "RAYON_NUM_THREADS")
for variable in THREADS:
    os.environ[variable] = "1"

# Exclude just the informational infwarerr package banner, not pdfTeX's
# "warning (dest): ..." or messages where the colon is on the next line.
ISSUE = re.compile(r"(?i)\bwarnings?\b|overfull|underfull|missing character|\bundefined\b|^!")

def issues(text):
    return [line for line in text.splitlines()
            if ISSUE.search(line.replace("info/warning/error messages (HO)", ""))]

def check_filter():
    for sample in ("pdfTeX warning (dest): name{x} has been referenced but does not exist",
                   "pdfTeX WaRnInG (ext4): duplicate identifier",
                   "LaTeX Warning: Label(s) may have changed", "Package example Warning",
                   "Overfull " + r"\hbox", "Underfull " + r"\vbox", "Missing character:",
                   "Reference x undefined", "! Undefined control sequence."):
        assert issues(sample) == [sample]
    assert not issues("Package: infwarerr v1.5 Providing info/warning/error messages (HO)")
    print("PASS warning filter, including pdfTeX warning (dest)", flush=True)

# V1 destinations, in equation order. The letters A and B use unnumbered environments.
EQUATIONS = """sphere headline gap defB static stat energy orth input rad sharp joint tails
cas smallJ diff linfty rot poly det list strict range operators phys deficit fast strongVP
launch prepared variance angle Preg mod modbound log weak linear err exact costprim
adbound axiswindow sub actual actualtest axrate moll blockfield block swap commcost
smoothfield loglift powtrack twoextra clip clipfield band crit uniform axex""".split()
THEOREMS = dict(main="1.1", physical="1.2", smooth="3.1", strong="4.1", unique="4.2",
                top="5.1", stab="5.2", curve="6.1", bare="6.2", classify="6.3",
                sat="7.1", inv="8.1", modcoer="8.2", adiabatic="9.1",
                principal="9.2", times="10.1")

def labels(aux):
    assert len(EQUATIONS) == 62
    for kind, expected in (("equation", {k:str(i) for i,k in enumerate(EQUATIONS,1)}),
                           ("theorem", THEOREMS)):
        rows = [line for line in aux.splitlines()
                if line.startswith(r"\newlabel{") and f"{{{kind}." in line]
        assert len(rows) == len(expected)
        for key, number in expected.items():
            assert any(line.startswith(r"\newlabel{" + key + "}{{" + number + "}")
                       and f"{{{kind}.{number}}}" in line for line in rows), (key, number)
    print("PASS all 62 equation and 16 theorem, proposition and lemma destinations", flush=True)

def digest(data):
    return sha256(data).hexdigest()

def run(*argv):
    p = subprocess.run(argv, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    if p.returncode:
        print(p.stdout)
        raise RuntimeError("failed: "+str(argv[0]))
    return p.stdout

def compare(name, data):
    path = Path(name)
    if record:
        path.write_bytes(data)
    if path.read_bytes() != data:
        raise ValueError(f"{name} differs from the recorded build. Check toolchain and source.")
    print("MATCH", name, digest(data), flush=True)

def manifest():
    seen = set()
    for row in Path("PACKAGE.sha256").read_text().splitlines():
        expected, name = row.split("  ",1)
        p = Path(name)
        assert name not in seen and p.is_file() and ROOT in p.resolve().parents
        assert digest(p.read_bytes()) == expected, name
        seen.add(name)
    required = {"paper/main.tex","paper/main.pdf","verify/replay.py","verify/reproduce.sh",
                "verify/AUDIT.md","verify/build.log","DIFF_V1_TO_V2.md","STATUS.md","HANDOFF.md"}
    expected = required | {"milestone.json"}
    for job in JOBS:
        expected.update((f"verify/{job}.py",f"verify/{job}.log"))
    assert seen == expected, seen ^ expected
    actual = set()
    for p in Path(".").rglob("*"):
        assert not p.is_symlink(), p
        if p.is_file() and p != Path("PACKAGE.sha256"):
            actual.add(str(p))
    assert actual == seen, actual ^ seen
    receipt = json.loads(Path("milestone.json").read_text())
    assert receipt["review"]["status"] == "pending"
    assert "unfiled local proposal" in receipt["summary"].lower()
    marker = "/recurrence/track_b_slow_drift_v2/"
    evidence = set()
    for item in receipt["evidence"]:
        _, sep, local = item["path"].rpartition(marker)
        assert sep and local in seen and local not in evidence
        assert digest(Path(local).read_bytes()) == item["sha256"]
        evidence.add(local)
    assert evidence == required
    assert all(item["path"] in {e["path"] for e in receipt["evidence"]}
               for item in receipt["patch"]["sources"])
    print("PASS", len(seen), "file digests, exact inventory and", len(evidence),
          "unfiled receipt references", flush=True)

def build(d):
    for _ in range(3):
        console = run("pdflatex", "-no-shell-escape", "-halt-on-error",
                      "-interaction=nonstopmode", "-output-directory="+str(d), "paper/main.tex")
    problems = issues((d/"main.log").read_text()) + issues(console)
    assert not problems, problems
    labels((d/"main.aux").read_text())
    pdf = d/"main.pdf"
    n = int(re.search(r"Pages:\s+(\d+)",run("pdfinfo", pdf))[1])
    body = run("pdftotext", pdf, "-")
    assert "??" not in body and n >= 28
    for heading in ("Theorem 6.3","Theorem 9.2","Theorem 10.1","Lemma A","Lemma B",
                    "How the exponents depend on one another","References"):
        assert heading in body, heading
    run("pdftoppm", "-scale-to", "640", "-gray", pdf, d/"raster")
    pages = sorted(d.glob("raster-*.pgm"))
    assert len(pages) == n
    for page in pages:
        pixels = page.read_bytes().split(b"\n",3)[3]
        assert sum(x<180 for x in pixels)>500, page
    report = run("pdflatex","--version").splitlines()[0]+"\n"
    report += run("pdfinfo","-v").splitlines()[0]+"\n"
    report += "Three passes, shell escape disabled. Final log and console: 0 warnings or box issues.\n"
    report += f"{n} pages, all rendered. V1 numbering preserved (62 equations, 16 results).\n"
    report += "PDF SHA256 "+digest(pdf.read_bytes())+"\n"
    print(report,end="")
    compare("paper/main.pdf", pdf.read_bytes())
    compare("verify/build.log", report.encode())

if not __debug__:
    sys.exit("Assertions required")
args = sys.argv[1:]
if args not in ([], ["--pdf"], ["--record"]):
    sys.exit("usage: sh verify/reproduce.sh [--pdf]")
record = args == ["--record"]
if record and Path("PACKAGE.sha256").exists():
    sys.exit("Recording is disabled on the sealed package.")
if not record:
    manifest()
check_filter()
with TemporaryDirectory(prefix=".replay-",dir=ROOT) as scratch:
    d = Path(scratch)
    os.environ.update(TMPDIR=scratch, TEMP=scratch, TMP=scratch, XDG_CACHE_HOME=scratch,
                      TEXMFVAR=str(d/"texvar"), TEXMFCONFIG=str(d/"texconfig"),
                      SOURCE_DATE_EPOCH="1797595200", FORCE_SOURCE_DATE="1")
    if args != ["--pdf"]:
        import sympy
        print("Sequential exact checks, Python", sys.version.split()[0], "SymPy",
              sympy.__version__, flush=True)
        for job in JOBS:
            output = run(sys.executable, "-I", "-B", "verify/"+job+".py")
            assert "PASS" in output
            compare("verify/"+job+".log",output.encode())
    build(d)
if not record:
    manifest()
print("PASS offline replay. Exact checks supplement the analytic proofs.")
