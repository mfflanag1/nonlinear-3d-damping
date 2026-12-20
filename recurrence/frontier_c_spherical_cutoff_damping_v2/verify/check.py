"""Offline integrity, typesetting and rendering checks. No proof by computation."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parent.parent
PAPER = ROOT / "paper"
MANIFEST = "PACKAGE.sha256"
RECEIPT = "milestone.json"
CONTRACT = "../angle_time/notes/CONTRACT.md"
PINS = set([
    "../angle_time/notes/CONTRACT.md",
    "../frontier_c_pure_star_launch_to_relaxation/HANDOFF.md",
    "../frontier_c_pure_star_launch_to_relaxation/STATUS.md",
    "../frontier_c_pure_star_launch_to_relaxation/paper/main.tex",
    "../frontier_c_delayed_echo_closure_v2/STATUS.md",
    "../frontier_c_delayed_echo_closure_v2/paper/main.tex",
    "../frontier_c_spherical_cutoff_damping/PACKAGE.sha256",
    "../independent_audit_spherical_cutoff_damping_20261219/REVIEW_SPHERICAL_CUTOFF_DAMPING.md",
    "../radial_embedded_exclusion/STATUS.md",
    "../radial_embedded_exclusion/paper/main.tex",
    "../../../nonlinear_radial_damping/STATUS.md",
    "../../../nonlinear_radial_damping/paper/main.tex",
    "../../../paper_smooth_rates/main.tex"
])
RESULTS = 16
BAD_LOG = re.compile(
    r"(?<!/)\bwarning(s)?\b|overfull|underfull|missing character|"
    r"^!|^.*:\d+: .*error|fatal error|emergency stop|"
    r"undefined (?:references|citations)|multiply defined|rerun to get",
    re.I | re.M)


def require(condition, message):
    if not condition:
        raise SystemExit("FAIL " + message)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def manifest(name):
    lines = (ROOT / name).read_text().splitlines()
    out = {}
    for row in lines:
        match = re.fullmatch(r"([a-f0-9]{64})  (\S+)", row)
        require(match is not None, name + " malformed row")
        checksum, rel = match.groups()
        require(rel not in out, name + " duplicate " + rel)
        out[rel] = checksum
    require(list(out) == sorted(out), name + " ordering")
    return out


def inventory(work, with_inputs):
    require(work.parent == ROOT and re.fullmatch(r"\.replay\.[A-Za-z0-9]{8}", work.name),
            "unexpected scratch location")
    files = set()
    for p in ROOT.rglob("*"):
        if p == work or work in p.parents:
            continue
        require(not p.is_symlink(), "symlink " + str(p))
        if p.is_dir():
            continue
        require(p.is_file(), "unexpected object " + str(p))
        files.add(p.relative_to(ROOT).as_posix())
    table = manifest(MANIFEST)
    require(files == set(table) | {MANIFEST} and MANIFEST not in table,
            "package membership " + str(files ^ (set(table) | {MANIFEST})))
    for name, h in table.items():
        require(digest(ROOT / name) == h, name + " changed")
    data = json.loads((ROOT / RECEIPT).read_text())
    require(data["unfiled"] is True and data["review"]["status"] == "pending",
            "unexpected milestone status")
    # Check the original absolute evidence paths also when replaying a copy.
    original = Path(data["patch"]["main_manuscript_path"]).parents[1]
    require(original.is_absolute(), "relative evidence root")
    require(original.name == "frontier_c_spherical_cutoff_damping_v2" and
            str(original / "paper/main.pdf") == data["patch"]["main_manuscript_path"],
            "wrong manuscript edition")
    expected = [{"path": str(original / name), "sha256": h}
                for name, h in table.items() if name != RECEIPT]
    require(data["evidence"] == expected, "evidence coverage")
    require(all(s["path"] in {r["path"] for r in expected}
                for s in data["patch"]["sources"]), "receipt source")
    pins = manifest("verify/INPUTS.sha256")
    require(set(pins) == PINS, "predecessor list")
    if with_inputs:
        for name, h in pins.items():
            require(digest(ROOT / name) == h, name + " input drift")
        third = (ROOT / CONTRACT).read_text().splitlines()[2]
        require("> " + third in (ROOT / "STATUS.md").read_text().splitlines(),
                "contract line 3")
    print("PASS package files", len(table), "and local evidence", len(expected))
    print("PASS input fingerprints", len(pins)) if with_inputs else print("Local replay only")


def run(*args):
    job = subprocess.run(args, stdin=subprocess.DEVNULL, capture_output=True, check=True)
    require(not job.stderr, repr(job.stderr[:500]))
    return job.stdout


def source():
    seen = set()

    def read(stem):
        require(stem not in seen, "duplicate TeX module " + stem)
        seen.add(stem)
        content = (PAPER / (stem + ".tex")).read_text()
        return re.sub(r"\\input\{([A-Za-z0-9_-]+)\}", lambda m: read(m[1]), content)

    tex = read("main")
    require(seen == {p.stem for p in PAPER.glob("*.tex")}, "unused TeX module")
    return tex


def build(work):
    log = (work / "main.log").read_text(errors="replace")
    hit = BAD_LOG.search(log)
    require(hit is None, "TeX diagnostic " + (hit[0] if hit else ""))
    require("Output written on" in log, "incomplete final log")
    for fault in ["LaTeX Warning: test", "Overfull \\hbox", "Underfull \\vbox",
                  "! error", "Missing character: test", "pdfTeX warning (x)"]:
        require(BAD_LOG.search(fault), "ineffective diagnostic control")
    aux = (work / "main.aux").read_text()
    tex = source()
    src = re.findall(r"\\label\{([^}]+)\}", tex)
    labels = re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{(\d+)\}", aux, re.M)
    require(len(src) == len(set(src)) == len(labels) and
            set(src) == {k for k, _, _ in labels}, "label inventory")
    refs = re.findall(r"\\(?:eq)?ref\{([^}]+)\}", tex)
    require(set(refs) <= set(src), "unresolved reference")
    require(set(src) <= set(refs), "unused labels " + str(sorted(set(src) - set(refs))))
    cites = set(",".join(re.findall(r"\\citation\{([^}]+)\}", aux)).split(","))
    require(cites == set(re.findall(r"\\bibcite\{([^}]+)\}", aux)), "citation inventory")
    results = [(k, int(v), int(p)) for k, v, p in labels
               if k.split(":")[0] in {"lem", "th", "prop", "pr", "cor"}]
    require([v for k, v, p in results] == list(range(1, RESULTS + 1)), "numbered results")
    require(len(re.findall(r"\\begin\{(?:lemma|theorem|proposition|corollary)\}", tex))
            == RESULTS, "result environments")
    eq = [v for k, v, _ in labels if k.startswith("eq:")]
    require((len(src), len(eq), len(cites)) == (83, 60, 7), "reference counts")
    for section in sorted({v.split(".")[0] for v in eq}):
        numbers = [int(v.split(".")[1]) for v in eq if v.startswith(section + ".")]
        require(numbers == list(range(1, len(numbers)+1)), "equation sequence " + section)
    pdf = work / "main.pdf"
    n = int(re.search(rb"^Pages:\s+(\d+)", run("pdfinfo", pdf), re.M)[1])
    require(all(0 < int(p) <= n for k, v, p in labels), "out-of-range anchor")
    pages = run("pdftotext", "-layout", pdf, "-").decode().rstrip("\f").split("\f")
    require(len(pages) == n and all(len(s.strip()) > 150 and "??" not in s
                                    for s in pages), "PDF text or reference")
    frames = run("pdftoppm", "-scale-to", "160", "-gray", pdf)
    offset = 0
    for i in range(n):
        header = re.match(rb"P5\s+(\d+)\s+(\d+)\s+255\n", frames[offset:])
        require(header, "raster header")
        size = int(header[1])*int(header[2])
        offset += header.end()
        pixels = frames[offset:offset+size]
        require(len(pixels) == size and sum(x < 245 for x in pixels) > 100,
                "empty raster " + str(i+1))
        offset += size
    require(offset == len(frames), "raster page count")
    print("PASS zero final TeX warnings, missing characters and bad boxes")
    print("PASS PDF pages", n, "text and low-resolution render")
    print("PASS labels", len(src), "equation numbers", len(eq), "cited items", len(cites))
    print("PASS all labels referenced", len(set(refs)))
    print("PASS numbered statements", len(results))
    for k, v, p in results:
        print(f"{v:2}  p{p:02}  {k}")
    print("SHA256", digest(pdf), "paper/main.pdf")


if __name__ == "__main__":
    require(Path.cwd() == ROOT, "run from package root")
    mode, out, *flags = sys.argv[1:]
    work = Path(out).resolve()
    if mode == "cleanup" and not flags:
        require(work.parent == ROOT and re.fullmatch(r"\.replay\.[A-Za-z0-9]{8}", work.name),
                "unexpected scratch location")
        for temp in sorted(work.rglob("*"), key=lambda p: len(p.parts), reverse=True):
            if temp.is_symlink() or temp.is_file():
                temp.unlink()
            else:
                temp.rmdir()
        work.rmdir()
    elif mode == "inventory" and flags in ([], ["--with-inputs"]):
        inventory(work, bool(flags))
    elif mode == "build" and not flags:
        build(work)
    else:
        raise SystemExit("unknown check mode")
