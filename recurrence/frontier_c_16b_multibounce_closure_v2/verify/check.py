"""Mechanical checks only. Run serially with reproduce.sh."""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def need(ok, why):
    if not ok:
        raise SystemExit("FAIL " + str(why))


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_list(name, local):
    rows = {}
    for row in (ROOT / name).read_text().splitlines():
        obj = re.fullmatch(r"([a-f0-9]{64})  (\S+)", row)
        need(obj, "malformed row " + row)
        sha, path = obj.groups()
        target = ROOT / path
        need(not Path(path).is_absolute() and path not in rows, "path " + path)
        need(target.is_file() and not target.is_symlink(), path)
        need(target.resolve().is_relative_to(ROOT) == local, path)
        if not local:
            need(target.resolve().is_relative_to(ROOT.parent), "outside recurrence")
        need(digest(target) == sha, path)
        rows[path] = sha
    need(rows, "empty manifest")
    return rows


def inherited_inputs():
    # Two fixed predecessors, both read-only. Their input lists already
    # use paths relative to peer directories at this same depth.
    result = {}
    for peer in ("../frontier_c_16b_multibounce_closure",
                 "../frontier_c_d5_sign_and_beyond_bounce_v2"):
        manifest = peer + "/PACKAGE.sha256"
        result[manifest] = digest(ROOT / manifest)
        for row in (ROOT / manifest).read_text().splitlines():
            sha, name = row.split("  ")
            result[peer + "/" + name] = sha
        for row in (ROOT / peer / "verify/INPUTS.sha256").read_text().splitlines():
            sha, name = row.split("  ")
            need(result.setdefault(name, sha) == sha, "inconsistent pins for " + name)
    review = ("../independent_audit_frontier_c_17b_multibounce_gemini_20261219/"
              "REVIEW_FRONTIER_C_17B_MULTIBOUNCE.md")
    result[review] = digest(ROOT / review)
    return result


def compact_tex(text):
    return "".join(re.sub(r"(?<!\\)%.*", "", text).split())


def check_interpolation(inputs):
    # Couple both occurrences in the window argument to the spatial
    # inequality. Arithmetic and the shell scaling are tested separately.
    source = compact_tex((ROOT / "paper/spectrum.tex").read_text())
    spatial = r"(r')^{17/20}|F|\lesssimA^{13/20}D_F^{7/20}"
    velocity = r"r_x^{17/20}\nabla\Omega\cdotY"
    mixed = r"A^{13/20}(H^{-1/2}d_I)^{7/20}"
    window = r"H^{73/40}A=c^{73/40}\varepsilon^{7/40-\delta}=o_c(1)"

    def matches(text):
        return (spatial in text and velocity in text and text.count(mixed) == 2
                and window in text and r"H^{9/5}" not in text and r"A^{3/5}" not in text)

    need(matches(source), "repaired radial estimates")
    for field, wrong in ((spatial, spatial.replace("17/20", "7/10")),
                         (velocity, velocity.replace("17/20", "7/10")),
                         (mixed, r"A^{3/5}(H^{-1/2}d_I)^{2/5}"),
                         (window, r"H^{9/5}A=o_c(1)")):
        need(not matches(source.replace(field, wrong, 1)), "altered source accepted")
    print("PASS radial formulas in (3.9) and (3.13) | REJECT four stale variants")
    if inputs:
        peer = ROOT / "../frontier_c_d5_sign_and_beyond_bounce_v2/paper/bounce.tex"
        comparison = compact_tex(peer.read_text())
        need(comparison.count(mixed.replace("H^", "H_*^")) == 2 and
             r"H_*^{73/40}A" in comparison and
             r"(r')^{17/20}|F_R(r')|" in comparison, "16B v2 agreement")
        print("PASS agreement with the 16B v2 radial and window powers")


def inventory(run, inputs):
    stated = check_list("PACKAGE.sha256", True)
    actual = set()
    for path in ROOT.rglob("*"):
        if path.is_relative_to(run):
            continue
        need(not path.is_symlink(), path)
        if path.is_file():
            actual.add(path.relative_to(ROOT).as_posix())
    need(actual == set(stated) | {"PACKAGE.sha256"}, "manifest coverage")
    receipt = json.loads((ROOT / "milestone.json").read_text())
    need(receipt["unfiled"] and receipt["review"]["status"] == "pending", "receipt status")
    expected = set(stated) - {"milestone.json"}
    manuscript = Path(receipt["patch"]["main_manuscript_path"])
    base = manuscript.parents[1]
    need(base.name == "frontier_c_16b_multibounce_closure_v2" and
         manuscript == base / "paper/main.pdf", "selected manuscript")
    for item in receipt["patch"]["sources"]:
        need(Path(item["path"]).relative_to(base).as_posix() in expected, "source path")
    bindings = {}
    for item in receipt["evidence"]:
        key = Path(item["path"]).relative_to(base).as_posix()
        need(key not in bindings, "duplicate evidence")
        bindings[key] = item["sha256"]
    need(bindings == {p: stated[p] for p in expected}, "evidence map")
    print(f"PASS {len(stated)} package hashes and {len(expected)} evidence bindings")
    if inputs:
        pins = check_list("verify/INPUTS.sha256", False)
        need(pins == inherited_inputs(), "input coverage")
        contract = "../angle_time/notes/CONTRACT.md"
        need(contract in pins, "contract pin")
        line = (ROOT / contract).read_text().splitlines()[2]
        for path in ("paper/main.tex", "STATUS.md", "HANDOFF.md"):
            need((ROOT / path).read_text().splitlines().count(line) == 1,
                 "verbatim contract line 3 in " + path)
        print(f"PASS {len(pins)} read-only input hashes and verbatim contract")


def environment(run):
    out = dict(os.environ, LC_ALL="C", TZ="UTC", SOURCE_DATE_EPOCH="1797638400",
               FORCE_SOURCE_DATE="1", MKTEXPK="0", MKTEXTFM="0", MKTEXFMT="0")
    for k in ("TEXINPUTS", "TEXMFOUTPUT", "TEXFORMATS"):
        out.pop(k, None)
    for k in ("TMP", "TEMP", "TMPDIR", "HOME", "TEXMFVAR", "TEXMFCONFIG",
              "VARTEXFONTS", "TEXMFHOME", "TEXMFCACHE", "XDG_CACHE_HOME"):
        path = run / k
        path.mkdir(exist_ok=True)
        out[k] = str(path)
    return out


def inspect_build(folder, env):
    pdf = folder / "main.pdf"
    log = (folder / "main.log").read_text(errors="replace")
    errors = re.findall(r"^.*(?:(?<!info/)warning|overfull|underfull|missing character|undefined references|^!).*$",
                        log, re.MULTILINE | re.IGNORECASE)
    need(not errors, "\n".join(errors))
    aux = (folder / "main.aux").read_text()
    labels = re.findall(r"^\\newlabel\{([^}]+)", aux, re.MULTILINE)
    cites = re.findall(r"^\\bibcite\{([^}]+)", aux, re.MULTILINE)
    need(len(labels) == len(set(labels)) and len(labels) > 5 and cites, "labels or citations")

    def capture(*command):
        return subprocess.check_output(command, cwd=folder, env=env)

    meta = capture("pdfinfo", str(pdf)).decode()
    count = int(re.search(r"^Pages:\s+(\d+)", meta, re.MULTILINE).group(1))
    parts = capture("pdftotext", "-layout", str(pdf), "-").decode().split("\f")
    need(len(parts) >= count and count > 1, "PDF page count")
    text = "\n".join(parts)
    need("??" not in text and "Rung 7 remains open" in " ".join(text.split()),
         "PDF references or decision")
    capture("pdftoppm", "-gray", "-scale-to", "640", str(pdf), "page")
    pages = sorted(folder.glob("page-*.pgm"))
    need(len(pages) == count, "raster count")
    for page, content in zip(pages, parts):
        need(len(content.strip()) > 160, "insufficient extracted text on " + page.name)
        pgm = page.read_bytes()
        m = re.match(rb"P5\s+(\d+)\s+(\d+)\s+255\n", pgm)
        need(m, "PGM header")
        width, height = map(int, m.groups())
        pixels = pgm[m.end():]
        need(len(pixels) == width * height and pixels.count(255) < len(pixels) * .995,
             "blank raster on " + page.name)
        for i in range(height):
            row = pixels[i*width:(i+1)*width]
            edge = row if min(i, height-1-i) < 8 else row[:8] + row[-8:]
            need(min(edge) > 245, "ink at trim edge on " + page.name)
    return (f"PASS final TeX log with zero warnings, bad boxes or missing characters\n"
            f"PASS {count} pages with text, raster ink and clear trim margins\n"
            f"PASS {len(labels)} distinct TeX labels and {len(cites)} bibliography entries\n"
            f"SHA256 {digest(pdf)}  paper/main.pdf\n")


def compile_tex(folder, env):
    folder.mkdir(exist_ok=True)
    for i in range(1, 4):
        cmd = ["pdflatex", "-no-shell-escape", "-interaction=nonstopmode",
               "-halt-on-error", "-file-line-error", "-output-directory=" + str(folder), "main.tex"]
        result = subprocess.run(cmd, cwd=ROOT / "paper", env=env, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT)
        need(result.returncode == 0, result.stdout[-2500:].decode(errors="replace"))
        if i == 2:
            second = (folder / "main.aux").read_bytes()
    need(second == (folder / "main.aux").read_bytes(), "unstable auxiliary file")
    return inspect_build(folder, env)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--with-inputs", action="store_true")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(dir=ROOT, prefix=".replay.") as work:
        run = Path(work)
        env = environment(run)
        inventory(run, args.with_inputs)
        check_interpolation(args.with_inputs)
        for source in sorted((ROOT / "diagnostics").glob("*.py")):
            output = subprocess.check_output([sys.executable, "-IB", "-W", "error", str(source)],
                                             cwd=run, env=env)
            need(output == source.with_suffix(".log").read_bytes(), str(source))
            need(b"REJECT" in output and b"PASS" in output, "paired controls")
            print(output.decode().strip())
        for name in ("first", "second"):
            target = run / name
            report = compile_tex(target, env)
            need(report == (ROOT / "verify/build.log").read_text(), "build record")
            need((target / "main.pdf").read_bytes() == (ROOT / "paper/main.pdf").read_bytes(),
                 "PDF byte comparison")
            print("PASS independent clean build " + name + " matches archived PDF byte for byte")
        print(report.strip())
        inventory(run, args.with_inputs)
    print("PASS serial offline replay")


if __name__ == "__main__":
    main()
