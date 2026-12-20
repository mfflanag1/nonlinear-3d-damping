"""Package integrity and diagnostics. Adapted from the 17B checker. Run serially with reproduce.sh."""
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
    need(rows and list(rows) == sorted(rows), "empty or unsorted manifest")
    return rows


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
    need(receipt["unfiled"] is True and receipt["review"] == {"status": "pending"}
         and receipt["patch"]["status"] == "development"
         and not receipt.get("add_to_publication_queue"), "receipt status")
    expected = set(stated) - {"milestone.json"}
    pdf = Path(receipt["patch"]["main_manuscript_path"])
    need(pdf.is_absolute() and pdf.parts[-3:] == (
        "frontier_c_edge_condition_e_and_turnover_v2", "paper", "main.pdf"), "v2 manuscript")
    base = pdf.parents[1]
    bindings = {}
    for item in receipt["evidence"]:
        key = Path(item["path"]).relative_to(base).as_posix()
        need(key not in bindings, "duplicate evidence")
        bindings[key] = item["sha256"]
    need(bindings == {p: stated[p] for p in expected}, "evidence map")
    print(f"PASS {len(stated)} package hashes and {len(expected)} evidence bindings")
    for guide in ("STATUS.md", "HANDOFF.md", "verify/AUDIT.md", "milestone.json"):
        need("Rung 7 remains open" in (ROOT / guide).read_text(), "decision in " + guide)
    if inputs:
        pins = check_list("verify/INPUTS.sha256", False)
        contract = "../angle_time/notes/CONTRACT.md"
        need(contract in pins, "contract pin")
        for source in ("frontier_c_d5_sign_and_beyond_bounce", "frontier_c_16b_multibounce_closure"):
            need(f"../{source}_v2/paper/main.pdf" in pins and
                 not any(p.startswith(f"../{source}/") for p in pins), "upstream revision " + source)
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
    for key in ("OMP_NUM_THREADS", "OMP_THREAD_LIMIT", "OPENBLAS_NUM_THREADS",
                "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS",
                "NUMEXPR_NUM_THREADS"):
        out[key] = "1"
    out["CLANG_MODULE_CACHE_PATH"] = str(run / "module-cache")
    return out


def inspect_build(folder, env):
    pdf = folder / "main.pdf"
    log = (folder / "main.log").read_text(errors="replace")
    errors = re.findall(r"^.*(?:(?<!info/)warning|overfull|underfull|missing character|undefined references|^!).*$",
                        log, re.MULTILINE | re.IGNORECASE)
    need(not errors, "\n".join(errors))
    need("Output written on" in log and "multiply defined" not in log, "final TeX pass")
    aux = (folder / "main.aux").read_text()
    labels = re.findall(r"^\\newlabel\{([^}]+)", aux, re.MULTILINE)
    cites = re.findall(r"^\\bibcite\{([^}]+)", aux, re.MULTILINE)
    need(len(labels) == len(set(labels)) and len(labels) > 5 and cites, "labels or citations")

    used = set(",".join(re.findall(r"^\\citation\{([^}]+)", aux, re.MULTILINE)).split(","))
    need(set(cites) == used, "citation coverage")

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


def check_wave(run, env):
    share = run / "wave"
    share.mkdir()
    subprocess.run(["sh", "wave/replay.sh", str(share)], cwd=ROOT, env=env, check=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--with-inputs", action="store_true")
    parser.add_argument("--higher", action="store_true")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(dir=ROOT, prefix=".replay.") as work:
        run = Path(work)
        env = environment(run)
        inventory(run, args.with_inputs)
        flags = ["--higher"] if args.higher else []
        subprocess.run([sys.executable, "-IB", "-W", "error", "native/check.py", str(run), *flags],
                       env=env, cwd=ROOT, check=True)
        if args.with_inputs:
            check_wave(run, env)
        else:
            subprocess.run([sys.executable, "-IB", "wave/start.py", "wave/start.dat"],
                           cwd=ROOT, env=env, check=True)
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
