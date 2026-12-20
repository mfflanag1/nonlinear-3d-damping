"""Closed local package and PDF checks. Adapted from the 15A replay."""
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
INPUT_COUNT = 99
PREDECESSOR = "../frontier_c_d5_sign_and_beyond_bounce/"
INPUT_DIGEST = "9ebcbd77e62adffc85d1d3144ebdd67aec0d26fae8282d2913a38280b7c1c31f"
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
    original = Path(data["patch"]["main_manuscript_path"]).parents[1]
    require(original.is_absolute() and original.name == "frontier_c_d5_sign_and_beyond_bounce_v2"
            and Path(data["patch"]["main_manuscript_path"]) == original / "paper/main.pdf",
            "receipt paths")
    require(data["evidence"] == [
        {"path": str(original / name), "sha256": h} for name, h in table.items()
        if name != RECEIPT], "receipt evidence coverage")
    require(digest(ROOT / PINS) == INPUT_DIGEST, "input list changed")
    pins = manifest(PINS)
    require(len(pins) == INPUT_COUNT and CONTRACT in pins, "input inventory")
    require(all(key.startswith("../") and key.count("../") == 1 for key in pins),
            "non-sibling input")
    for name in ("native/sign.c", "native/balls.h", "native/orbits.h",
                 "native/f.dat", "native/cheb84.dat", "results/sign.log"):
        require(pins[PREDECESSOR + name] == table[name], "v1 certificate drift " + name)
    print("PASS package files", len(table), "receipt evidence", len(data["evidence"]))
    if external:
        for name, h in pins.items():
            require(digest(ROOT / name) == h, name + " predecessor drift")
        prior = manifest(PREDECESSOR + PACKAGE)
        inherited = manifest(PREDECESSOR + PINS)
        require(len(prior) == 29 and len(inherited) == 68
                and all(pins[PREDECESSOR + key] == h for key, h in prior.items())
                and all(pins[key] == h for key, h in inherited.items()),
                "incomplete v1 pin coverage")
        ref = ROOT.parent / "frontier_c_fgr_gamma_positive_v3" / "verify"
        for header in ("balls.h", "orbits.h"):
            require(digest(ref/header) == digest(ROOT/"native"/header), "arithmetic header")
        require((ref/"models.dat").read_text().splitlines()[5].split() ==
                (ROOT/"native/f.dat").read_text().split(), "arc coefficients")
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
        content = re.sub(r"(?<!\\)%[^\n]*", "", content)
        return re.sub(r"\\input\{([A-Za-z0-9_-]+)(?:\.tex)?\}", lambda m: read(m[1]), content)
    tex = read("main")
    require(seen == {p.stem for p in (ROOT / "paper").glob("*.tex")}, "unused module")
    return tex


def repaired(tex):
    compact = "".join(tex.split())
    return (compact.count(r"A^{13/20}(H_*^{-1/2}d_I)^{7/20}") == 2
            and r"(r')^{17/20}|F_R(r')|\lesssimA^{13/20}(\|KR\|_X+\epsA)^{7/20}" in compact
            and r"H_*^{73/40}A=c^{73/40}\eps^{7/40-\delta}" in compact
            and r"\cite[Prop.~6]{14A}" in tex
            and "Prop.~onthewholetrain" not in compact)


def build(work):
    log = (work / "main.log").read_text(errors="replace")
    hit = BAD_LOG.search(log)
    require(hit is None, "TeX diagnostic " + (hit[0] if hit else ""))
    require("Output written on" in log, "incomplete final pass")
    for fault in ["LaTeX Warning: test", "Overfull \\hbox", "Underfull \\vbox",
                  "! error", "Missing character: test", "pdfTeX warning (x)"]:
        require(BAD_LOG.search(fault), "ineffective log control")
    tex = source()
    require(repaired(tex), "radial estimate, absorption or citation changed")
    for bad in (tex.replace("13/20", "3/5", 1), tex.replace("73/40", "9/5"),
                tex.replace("Prop.~6", "Prop.~on the whole train")):
        require(not repaired(bad), "ineffective manuscript regression control")
    aux = (work / "main.aux").read_text()
    labels = re.findall(r"^\\newlabel\{([^}]+)\}\{\{(\{?[^{}]*\}?)\}\{(\d+)\}", aux, re.M)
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
        else:
            raise SystemExit("unknown check mode")
