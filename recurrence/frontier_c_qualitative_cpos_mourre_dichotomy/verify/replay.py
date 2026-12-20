"""Offline verification. Reads only distributed content and the toolchain."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PINS = "verify/INPUTS.sha256"
MANIFEST = "PACKAGE.sha256"
PIN_DIGEST = "28b0b919b4a8c8ed501ee15927d0bceac18c07d0fef9aea0d930b55853d4bef8"
CONTRACT = "verify/inputs/angle_time/notes/CONTRACT.md"
MAIN = "paper/main.tex"
PDF = "paper/main.pdf"
RECORD = "verify/build.log"
CORE = {MAIN, PDF, "STATUS.md", "HANDOFF.md", "diagnostics/check.py", "diagnostics/check.log",
        PINS, RECORD, "verify/AUDIT.md", "verify/replay.py", "verify/reproduce.sh", "milestone.json"}
RESULTS = ("stability weak mourre escape twist angular pair alternatives projection selection "
           "fulllimit obscriterion early smooth shell holder").split()
NUMBERS = [2, 6, 8, 4, 8, 6, 10, 12]


def need(condition, reason):
    if not condition:
        raise ValueError(reason)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def unpack(filename, folder=ROOT):
    raw = (folder / filename).read_bytes()
    if filename == PINS:
        need(sha(raw) == PIN_DIGEST, "input manifest changed")
    parsed = {}
    for row in raw.decode("ascii").splitlines():
        m = re.fullmatch(r"([0-9a-f]{64})  ([a-zA-Z0-9._/-]+)", row)
        need(m, f"bad digest line in {filename}")
        digest, path = m.groups()
        need(not path.startswith("/") and all(x not in ("", ".", "..") for x in path.split("/")),
             "unsafe manifest path")
        need(path not in parsed and path != filename, "duplicate or self hash")
        parsed[path] = digest
    need(list(parsed) == sorted(parsed), f"manifest order in {filename}")
    return parsed


def inventory(folder=ROOT):
    pins = unpack(PINS, folder)
    package = unpack(MANIFEST, folder)
    need(len(pins) == 47 and all(p.startswith("verify/inputs/") for p in pins), "input set")
    need(set(package) == CORE.union(pins), "manifest membership")
    actual = set()
    dirs = set()
    for path in folder.rglob("*"):
        need(not path.is_symlink(), f"symlink {path.name}")
        rel = path.relative_to(folder).as_posix()
        if path.is_dir():
            dirs.add(rel)
        else:
            need(path.is_file(), "nonregular file")
            actual.add(rel)
    need(actual == set(package) | {MANIFEST}, "tree membership")
    expected_dirs = {d.as_posix() for x in actual for d in Path(x).parents if str(d) != "."}
    need(dirs == expected_dirs, "directory membership")
    for name, digest in package.items():
        need(sha((folder / name).read_bytes()) == digest, f"package hash {name}")
        if name in pins:
            need(pins[name] == digest, f"input hash {name}")
    return package


def source_scope(folder=ROOT):
    quote = (folder / CONTRACT).read_text(encoding="utf-8").splitlines()[2]
    for name in ("STATUS.md", "HANDOFF.md", MAIN):
        content = (folder / name).read_text(encoding="utf-8")
        need(content.splitlines().count(quote) == 1, f"contract line in {name}")
        need("Rung 7 remains open" in content, f"decision in {name}")
        if name != MAIN:
            clauses = re.findall(r"^\| ([1-7])\. ", content, re.M)
            need(clauses == list("1234567"), f"seven clauses in {name}")
            for link in re.findall(r"\]\(([^()#\s]+)(?:#[^)]+)?\)", content):
                need(not Path(link).is_absolute() and ".." not in Path(link).parts
                     and (folder / link).exists(), f"broken link {link}")
    tex = (folder / MAIN).read_text(encoding="utf-8")
    section = tex.split(r"\paragraph{Assessment.}")[-1].split(r"\end{enumerate}")[0]
    need(section.count(r"\item") == 7, "seven paper clauses")
    for label in ("positive", "twopos", "osc", "quiet", "linear", "summable",
                  "tailprice", "forceonly", "reverse", "earlyprice", "smoothinput", "holderprice", "slicebound",
                  "dressed", "twoscales"):
        need(tex.count(r"\label{" + label + "}") == 1, f"missing label {label}")
    need("independent review" in (folder / "verify/AUDIT.md").read_text(encoding="utf-8").lower(),
         "review boundary")


def receipt(folder=ROOT):
    obj = json.loads((folder / "milestone.json").read_text(encoding="utf-8"))
    need(obj["unfiled"] is True and obj["review"] == {"status": "pending"}
         and obj["base_revision"] == 0 and obj["patch"]["status"] == "development"
         and obj.get("add_to_publication_queue", False) is False, "receipt disposition")
    need(obj["lane_id"] == obj["patch"]["id"] == "astrophysics-nonlinear-3d-damping", "lane")
    archive_base = Path(obj["patch"]["main_manuscript_path"]).parents[1]
    need(archive_base.is_absolute() and archive_base.name == "frontier_c_qualitative_cpos_mourre_dichotomy",
         "receipt origin")
    mapped = set()
    for item in obj["evidence"]:
        rel = Path(item["path"]).relative_to(archive_base).as_posix()
        need(rel in CORE and rel not in mapped, "receipt evidence name")
        need(sha((folder / rel).read_bytes()) == item["sha256"], f"receipt evidence {rel}")
        mapped.add(rel)
    need(mapped == CORE - {"milestone.json"}, "receipt coverage")


def sources():
    pins = unpack(PINS)
    for filename, digest in pins.items():
        data = (ROOT / filename).read_bytes()
        need(sha(data) == digest, f"archived input {filename}")
    checks = {
        "frontier_c_17a_virial_recurrence_test/paper/main.tex": r"\label{eq:interp}",
        "frontier_c_infinite_echo_train_cneg/paper/transfer.tex": r"\label{eq:observe}",
        "angle_time/paper/main.tex": r"\label{approx}",
        "frontier_c_modulated_well_global_damping_v2/paper/main.tex": r"\label{variation}",
        "frontier_c_k2_modulated_equilibrium_sharpness/paper/residual.tex": r"\label{budget}",
        "frontier_c_k2_modulated_equilibrium_sharpness/paper/selection.tex": r"\label{energy}",
        "frontier_c_k2_modulated_equilibrium_sharpness/paper/transfer.tex": r"\label{transfer:stop}",
        "frontier_c_pure_star_launch_to_relaxation/paper/main.tex": r"\label{eq:blocks}",
        "frontier_c_delayed_echo_closure_v2/paper/main.tex": r"\label{family}",
        "general_k_analytic_stability_v2/paper/geometry.tex": r"\label{Te}",
        "alltime_rigidity_sub_beta3_v3/paper/main.tex": "100000",
    }
    for name, anchor in checks.items():
        path = ROOT / "verify/inputs" / name
        need(anchor in path.read_text(encoding="utf-8"), f"input anchor {anchor} in {name}")
    print(f"PASS {len(pins)} archived input hashes and {len(checks)} source anchors")


def execute(cmd, folder, env=None):
    run = subprocess.run(cmd, cwd=folder, env=env, capture_output=True, timeout=90)
    need(run.returncode == 0, f"{cmd[0]} failed {(run.stdout+run.stderr)[-1300:]!r}")
    need(not run.stderr, f"{cmd[0]} unexpected stderr {run.stderr[-500:]!r}")
    return run.stdout


def log_check(data):
    data = data.replace(b"Providing info/warning/error messages (HO)", b"")
    bad = re.search(rb"warning|overfull|underfull|missing character|undefined (references|citations)|^!", data, re.I | re.M)
    need(not bad, f"TeX log {bad.group() if bad else ''}")


def raster(folder, pages, env):
    execute(["pdftoppm", "-q", "-r", "48", "-gray", "main.pdf", "sheet"], folder, env)
    files = sorted(folder.glob("sheet-*.pgm"))
    need(len(files) == pages, "raster count")
    for p in files:
        data = p.read_bytes()
        match = re.match(rb"P5\s+(\d+)\s+(\d+)\s+255\n", data)
        need(match, "PGM format")
        w, h = map(int, match.groups())
        pix = data[match.end():]
        need(len(pix) == w*h and (w, h) == (408, 528), "page dimensions")
        rows = [pix[y*w:(y+1)*w] for y in range(h)]
        need(sum(min(row) < 220 for row in rows) > 75, "sparse raster")
        need(min(pix[:10*w] + pix[-10*w:]) > 245 and
             min(min(row[:16]+row[-16:]) for row in rows) > 245, "page boundary")


def build(folder):
    folder.mkdir()
    shutil.copyfile(ROOT / MAIN, folder / "main.tex")
    env = {"PATH": os.environ["PATH"], "TZ": "UTC", "LC_ALL": "C",
           "SOURCE_DATE_EPOCH": "1797724800", "FORCE_SOURCE_DATE": "1",
           "HOME": str(folder), "TMPDIR": str(folder), "TEMP": str(folder), "TMP": str(folder),
           "TEXMFVAR": str(folder / "texvar"), "TEXMFCONFIG": str(folder / "texconfig"),
           "TEXMFCACHE": str(folder / "cache"), "XDG_CACHE_HOME": str(folder / "cache")}
    snapshots = []
    for n in range(3):
        execute(["pdflatex", "-no-shell-escape", "-halt-on-error", "-interaction=nonstopmode", "main.tex"],
                folder, env)
        snapshots.append(tuple((folder / ("main."+x)).read_bytes() for x in ("aux", "out")))
    need(snapshots[1] == snapshots[2], "TeX references moving")
    log = (folder / "main.log").read_bytes()
    log_check(log)
    aux = snapshots[2][0].decode("utf-8")
    labels = re.findall(r"\\newlabel\{(\w+)\}\{\{([\d.]+)\}\{(\d+)\}.*?\{(theorem|equation)\.", aux)
    res = [(key, number, page) for key, number, page, kind in labels if kind == "theorem"]
    eqs = [number for key, number, page, kind in labels if kind == "equation"]
    need([(key, nr) for key, nr, _ in res] == [(x, str(i+1)) for i, x in enumerate(RESULTS)],
         "result ledger")
    need(eqs == [f"{s}.{i}" for s, n in enumerate(NUMBERS, 1) for i in range(1, n+1)], "equation ledger")
    pages = int(re.search(rb"Output written on main.pdf \((\d+) pages", log).group(1))
    textpages = execute(["pdftotext", "-layout", "main.pdf", "-"], folder, env).decode("utf-8").split("\f")
    need(pages == 25 and len(textpages) == pages+1 and all("??" not in x for x in textpages), "PDF text")
    for k, nr, page in res:
        need(re.search(r"\b(?:Corollary|Theorem|Lemma) "+nr+r" \(", textpages[int(page)-1]), f"result page {k}")
    raster(folder, pages, env)
    payload = (folder / "main.pdf").read_bytes()
    summary = [
        "PASS two clean serial builds of three pdflatex passes each",
        "PASS pass 2 and 3 auxiliary and outline bytes identical in each build",
        "PASS zero final warnings, bad boxes, missing characters and unresolved references",
        f"PASS {pages} pages in both builds with text and raster boundary checks",
        f"PASS {len(res)} results and {len(eqs)} equations",
        "PASS two builds and distributed PDF identical",
        f"{sha(payload)}  paper/main.pdf",
    ] + [f"{nr:>2}  {key:<15} page {page}" for key, nr, page in res]
    return payload, ("\n".join(summary)+"\n").encode("ascii")


def fresh_pair():
    with tempfile.TemporaryDirectory(prefix=".24a-", dir=ROOT) as workspace:
        a = build(Path(workspace) / "a")
        b = build(Path(workspace) / "b")
        need(a == b, "independent build mismatch")
        return a


def main():
    args = sys.argv[1:]
    need(args in ([], ["--with-inputs"]), "usage: sh verify/reproduce.sh [--with-inputs]")
    before = inventory()
    source_scope()
    receipt()
    print(f"PASS {len(before)} package entries, contract, scope and local pending receipt")
    if args:
        sources()
    diag = execute([sys.executable, "-I", "-B", "-W", "error", "diagnostics/check.py"], ROOT)
    need(diag == (ROOT / "diagnostics/check.log").read_bytes(), "diagnostic replay")
    print(diag.decode().splitlines()[-1])
    pdf, summary = fresh_pair()
    need(pdf == (ROOT / PDF).read_bytes(), "distributed PDF mismatch")
    need(summary == (ROOT / RECORD).read_bytes(), "build record mismatch")
    need(before == inventory(), "post-replay inventory")
    print(summary.decode(), end="")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, subprocess.SubprocessError) as exc:
        sys.exit(f"FAIL {exc}")
