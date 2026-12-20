"""Closed local package and PDF checks. Adapted from the cutoff draft replay."""
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
RECEIPT = "milestone.json"
PACKAGE = "PACKAGE.sha256"
PINS = "verify/INPUTS.sha256"
CONTRACT = "../angle_time/notes/CONTRACT.md"
INPUT_COUNT = 32
INPUT_DIGEST = "69287cf4dc51ec3faba1437e0fdff5b646d14e9c17a7397641fb6f47112a842e"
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
    table = {}
    for row in (ROOT / name).read_text().splitlines():
        pair = re.fullmatch(r"([0-9a-f]{64})  (\S+)", row)
        require(pair is not None, name + " invalid line")
        checksum, path = pair.groups()
        require(path not in table and not Path(path).is_absolute(), "bad path " + path)
        table[path] = checksum
    require(list(table) == sorted(table), name + " order")
    return table


def inventory(work, external):
    files = set()
    for path in ROOT.rglob("*"):
        if path == work or work in path.parents:
            continue
        require(not path.is_symlink(), "symlink " + str(path))
        if path.is_dir():
            continue
        require(path.is_file(), "unexpected object " + str(path))
        files.add(path.relative_to(ROOT).as_posix())
    table = manifest(PACKAGE)
    require(PACKAGE not in table and files == set(table) | {PACKAGE}, "closed membership")
    for name, h in table.items():
        require(digest(ROOT / name) == h, name + " hash mismatch")
    data = json.loads((ROOT / RECEIPT).read_text())
    require(data["unfiled"] is True and data["review"]["status"] == "pending",
            "receipt state")
    pdf = Path(data["patch"]["main_manuscript_path"])
    original = pdf.parents[1]
    require(original.is_absolute() and original.name == "frontier_c_modulated_well_global_damping_v2"
            and pdf == original / "paper/main.pdf", "receipt paths")
    require(data["evidence"] == [
        {"path": str(original / name), "sha256": h} for name, h in table.items()
        if name != RECEIPT], "receipt evidence coverage")
    require(digest(ROOT / PINS) == INPUT_DIGEST, "input list changed")
    pins = manifest(PINS)
    require(len(pins) == INPUT_COUNT and CONTRACT in pins, "input inventory")
    print("PASS package files", len(table), "receipt evidence", len(data["evidence"]))
    if external:
        for name, h in pins.items():
            require(digest(ROOT / name) == h, name + " predecessor drift")
        third = (ROOT / CONTRACT).read_text().splitlines()[2]
        for name in ("STATUS.md", "HANDOFF.md", "paper/main.tex"):
            require(third in (ROOT / name).read_text().splitlines(), name + " contract line 3")
        print("PASS read-only input hashes", len(pins), "and verbatim contract")
    else:
        print("Local replay, predecessor files omitted")


def run(*args):
    job = subprocess.run(args, stdin=subprocess.DEVNULL, capture_output=True, check=True)
    require(not job.stderr, repr(job.stderr[:500]))
    return job.stdout


def source():
    seen = set()
    def read(stem):
        require(stem not in seen, "duplicate TeX module " + stem)
        seen.add(stem)
        content = (ROOT / "paper" / (stem + ".tex")).read_text()
        return re.sub(r"\\input\{([A-Za-z0-9_-]+)(?:\.tex)?\}", lambda m: read(m[1]), content)
    tex = read("main")
    require(seen == {p.stem for p in (ROOT / "paper").glob("*.tex")}, "unused module")
    return tex


def build(work):
    log = (work / "main.log").read_text(errors="replace")
    hit = BAD_LOG.search(log)
    require(hit is None, "TeX diagnostic " + (hit[0] if hit else ""))
    require("Output written on" in log, "incomplete final pass")
    for fault in ["LaTeX Warning: test", "Overfull \\hbox", "Underfull \\vbox",
                  "! error", "Missing character: test", "pdfTeX warning (x)"]:
        require(BAD_LOG.search(fault), "ineffective log control")
    tex = source()
    aux = (work / "main.aux").read_text()
    labels = re.findall(r"^\\newlabel\{([^}]+)\}\{\{([^}]*)\}\{(\d+)\}", aux, re.M)
    src = re.findall(r"\\label\{([^}]+)\}", tex)
    require(len(src) == len(set(src)) == len(labels) and
            set(src) == {k for k, _, _ in labels}, "label inventory")
    require(set(re.findall(r"\\(?:eq)?ref\{([^}]+)\}", tex)) <= set(src), "reference")
    used = set(",".join(re.findall(r"\\citation\{([^}]+)\}", aux)).split(","))
    require(used == set(re.findall(r"\\bibcite\{([^}]+)\}", aux)), "citation inventory")
    statements = re.findall(r"\\begin\{(theorem|proposition|corollary|lemma)\}", tex)
    numbers = list(map(int, re.findall(r"\{theorem\.(\d+)\}\{\}\}", aux)))
    require(numbers == list(range(1, 1+len(statements))), "statement numbering")
    equations = re.findall(r"\{equation\.(\d+)\.(\d+)\}\{\}\}", aux)
    require(equations, "equations")
    for section in set(s for s, _ in equations):
        items = [int(k) for s, k in equations if s == section]
        require(items == list(range(1, 1+len(items))), "equation numbering "+section)
    pdf = work / "main.pdf"
    n = int(re.search(rb"^Pages:\s+(\d+)", run("pdfinfo", pdf), re.M)[1])
    require(all(0 < int(page) <= n for k, v, page in labels), "bad page anchor")
    pages = run("pdftotext", "-layout", pdf, "-").decode().rstrip("\f").split("\f")
    require(len(pages) == n and all(len(s.strip()) > 140 and "??" not in s
            for s in pages), "PDF text or reference")
    frames = run("pdftoppm", "-scale-to", "220", "-gray", pdf)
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
    print("PASS PDF pages", n, "text and grayscale raster")
    print("PASS labels", len(src), "cited items", len(used))
    print("Numbered statements", len(statements), "equations", len(equations))
    for kind in sorted(set(statements)):
        print(" ", kind, statements.count(kind))
    print("SHA256", digest(pdf), "paper/main.pdf")


def controls(work, external):
    """Exercise the seven audit mutations and three earlier checker tests on copies."""
    mirror = work / "controls"
    packet = mirror / "tree/recurrence/packet"
    scratch = packet / ".replay.Controls"
    scratch.mkdir(parents=True)
    inputs = manifest(PINS) if external else {}
    for name in [PACKAGE, *manifest(PACKAGE), *inputs]:
        copy = (packet / name).resolve()
        require(mirror in copy.parents, "control path " + name)
        copy.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / name, copy)
    for name in ("main.aux", "main.log", "main.pdf"):
        shutil.copyfile(work / "first" / name, scratch / name)
    inv = ["verify/check.py", "inventory", scratch]
    if external:
        inv.append("--with-inputs")
    pdf = ["verify/check.py", "build", scratch]

    def test(args, tag="", reason=""):
        job = subprocess.run([sys.executable, "-IB", "-W", "error", *args],
                             cwd=packet, capture_output=True, text=True)
        if not tag:
            require(job.returncode == 0 and not job.stderr, "control baseline " + job.stderr)
            return
        require(job.returncode == 1 and job.stderr.startswith("FAIL " + reason),
                "unexpected result for " + tag + " " + job.stderr)
        print("REJECT", tag, reason)

    def change(tag, path, old, new, args, reason):
        data = path.read_bytes()
        require(data.count(old) == 1, "mutation target " + tag)
        path.write_bytes(data.replace(old, new))
        test(args, tag, reason)
        path.write_bytes(data)

    test(inv)
    test(pdf)
    change("M1", packet / "verify/exact.py", b"F(3, 2000)", b"F(1, 1000)",
           ["verify/exact.py"], "largest phase loss")
    change("M2", packet / "verify/numerical.py", b"echo(2*lag), 2., echo(3*lag)",
           b"echo(3*lag), 2., echo(2*lag)", ["verify/numerical.py"], "delayed pulse")
    source = packet / "paper/main.tex"
    change("M3", source, rb"\begin{document}", rb"\begin{document} ",
           inv, "paper/main.tex hash mismatch")
    extra = packet / "extra"
    extra.write_bytes(b"x")
    test(inv, "M4", "closed membership")
    extra.unlink()
    if external:
        copy = (packet / CONTRACT).resolve()
        before = copy.read_bytes()
        change("M5", copy, before, before + b"x", inv, CONTRACT + " predecessor drift")
    log, aux = scratch / "main.log", scratch / "main.aux"
    change("M6", log, b"Output written on", b"Overfull \\hbox\nOutput written on",
           pdf, "TeX diagnostic Overfull")
    change("M7", source, rb"\label{price}", b"", pdf, "label inventory")
    change("M8", log, b"Output written on", b"LaTeX Warning: test\nOutput written on",
           pdf, "TeX diagnostic Warning")
    change("M9", aux, b"{theorem.8}{}", b"{theorem.9}{}", pdf, "statement numbering")
    change("M10", aux, b"{equation.5.2}{}", b"{equation.5.9}{}", pdf, "equation numbering")
    test(inv)
    test(pdf)
    print("PASS scratch controls", 10 if external else 9, "and clean baselines")


if __name__ == "__main__":
    require(Path.cwd() == ROOT, "run from packet root")
    mode, location, *options = sys.argv[1:]
    work = Path(location).resolve()
    if mode == "build" and not options:
        build(work)
    else:
        require(work.parent == ROOT and re.fullmatch(r"\.replay\.[A-Za-z0-9]{8}", work.name),
                "unexpected scratch location")
        if mode == "cleanup" and not options:
            shutil.rmtree(work)
        elif mode == "inventory" and options in ([], ["--with-inputs"]):
            inventory(work, bool(options))
        elif mode == "controls" and options in ([], ["--with-inputs"]):
            controls(work, bool(options))
        else:
            raise SystemExit("unknown check mode")
