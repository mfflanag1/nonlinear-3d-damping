"""Local evidence checks, independent rebuild and negative controls."""
import hashlib
import json
import os
import platform
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path.cwd().resolve()
DIGEST = ROOT / "PACKAGE.sha256"

def require(ok, message):
    if not ok:
        raise ValueError(message)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def fingerprint(p):
    return digest(p.read_bytes())

def inventory(path):
    entries = {}
    for line in path.read_text().splitlines():
        hexd, name = line.split("  ",1)
        require(re.fullmatch("[a-f0-9]{64}",hexd) and name not in entries, "bad record")
        entries[name] = hexd
    return entries

def package():
    items = inventory(DIGEST)
    observed = set()
    for p in ROOT.rglob("*"):
        require(not p.is_symlink(), "unexpected symlink inside package")
        if p.is_file() and p!=DIGEST:
            observed.add(p.relative_to(ROOT).as_posix())
    require(observed==set(items), "inventory mismatch "+repr(observed^set(items)))
    for name, hexd in items.items():
        require(fingerprint(ROOT/name)==hexd,"digest mismatch "+name)
    receipt = json.loads((ROOT/"milestone.json").read_text())
    require(receipt["unfiled"] and receipt["review"]["status"]=="pending","receipt scope")
    main_path = Path(receipt["patch"]["main_manuscript_path"])
    base = main_path.parents[1]
    require(main_path.is_absolute() and main_path==base/"paper/main.pdf" and
            base.name=="alltime_rigidity_sub_beta3_v3","receipt path")
    bound = {Path(item["path"]).relative_to(base).as_posix():item["sha256"]
             for item in receipt["evidence"]}
    require({"paper/main.tex","paper/main.pdf","STATUS.md","HANDOFF.md",
             "verify/AUDIT.md"} <= set(bound),"incomplete receipt")
    require(len(bound)==len(receipt["evidence"]) and
            all(items[n]==x for n,x in bound.items()),"unbound evidence")
    require(set(bound)|{"milestone.json"}==set(items), "receipt coverage")
    print(f"Inventory and receipt agree ({len(items)} files).",flush=True)

def check_inputs():
    items = inventory(ROOT/"verify/INPUTS.sha256")
    require(len(items)==85,"read-only inventory size")
    for name,h in items.items():
        p = (ROOT/name).resolve()
        require(p.is_relative_to(ROOT.parent) and not p.is_relative_to(ROOT),
                "unexpected input path")
        require(fingerprint(p)==h,"upstream changed "+name)
    old = ROOT.parent/"alltime_rigidity_sub_beta3"
    old_names = inventory(old/"PACKAGE.sha256")
    for name, h in old_names.items():
        require(items[f"../{old.name}/{name}"]==h, "v1 inventory " + name)
    pattern = r"\\label\{((?:eq|le|th|co):[^}]+)\}"
    before = re.findall(pattern, (old/"paper/main.tex").read_text())
    after = re.findall(pattern, (ROOT/"paper/main.tex").read_text())
    require(len(before)==73 and after==before, "v1 numbered label order")
    v2 = ROOT.parent/"alltime_rigidity_sub_beta3_v2"
    v2_items = inventory(v2/"PACKAGE.sha256")
    require(len(v2_items)==21, "v2 package size")
    for name, h in v2_items.items():
        require(items[f"../{v2.name}/{name}"]==h, "v2 inventory " + name)
    require(all(items[name]==h for name,h in inventory(v2/"verify/INPUTS.sha256").items()),
            "inherited context")
    v2_tex = (v2/"paper/main.tex").read_text()
    new_tex = (ROOT/"paper/main.tex").read_text()
    require(re.findall(pattern,v2_tex)==after, "v2 numbered label order")
    for env in ("theorem","corollary"):
        rx = r"\\begin\{" + env + r"\}.*?\\end\{" + env + r"\}"
        require(re.findall(rx, v2_tex, re.S)==re.findall(rx, new_tex, re.S),env+" text")
    v2_build = json.loads((v2/"verify/build.log").read_text())
    new_build = json.loads((ROOT/"verify/build.log").read_text())
    require(list(v2_build["numbers"].items())==list(new_build["numbers"].items()),
            "v2 number map")
    require(v2_build["pdf_sha256"]==v2_items["paper/main.pdf"] and
            v2_build["source_sha256"]==v2_items["paper/main.tex"], "v2 build identity")
    print(f"Read-only context agrees ({len(items)} files). v1/v2 order, 73 v2 numbers, "
          "Theorem 1 and Corollary 12 statements match.",flush=True)


def byte_check(reference,actual,subject):
    require(len(reference)>1 and reference==actual,"replay mismatch "+subject)
    bad = bytes([1^actual[0]])+actual[1:]
    require(digest(bad)!=digest(reference),"mutation undetected "+subject)
    print(f"{subject} byte match, digest sanity check passed.",flush=True)

def toolchain():
    out = {"python": platform.python_version()}
    for command in ("pdflatex", "pdfinfo", "pdftotext"):
        option = "--version" if command=="pdflatex" else "-v"
        version = subprocess.run([command, option], stdout=subprocess.PIPE,
                                 stderr=subprocess.STDOUT, text=True, check=True)
        out[command] = version.stdout.splitlines()[0]
    return out


def record(tmp):
    entries = re.findall(
        r"\\newlabel\{((?:eq|le|th|co):[^}]+)\}\{\{([0-9.]+)\}",
        (tmp/"main.aux").read_text())
    require(len(entries)==len(dict(entries))==73, "numbered label inventory")
    result = {
        "source_sha256": fingerprint(ROOT/"paper/main.tex"),
        "pdf_sha256": fingerprint(tmp/"main.pdf"),
        "toolchain": toolchain(),
        "source_date_epoch": 1797681600,
        "passes": 3,
        "pages": int(re.search(r"(?m)^Pages:\s*(\d+)",(tmp/"info.txt").read_text())[1]),
        "numbers": dict(entries),
    }
    for page in (2,3):
        log = (tmp/f"pass{page}.txt").read_text()
        result[f"pass{page}_warnings"] = len(re.findall(r"(?im)(?:^|\s)warning(?:\s|:|$)",log))
    return result


def check_build(tmp):
    log = (tmp/"main.log").read_text()
    pattern = r"(?im)(?:^|\s)warning(?:\s|:|$)|overfull|underfull|missing character|^!"
    require(not re.search(pattern,log),"TeX warning")
    for stage in ("pass2.txt","pass3.txt"):
        require(not re.search(pattern,(tmp/stage).read_text()),"warning in "+stage)
    for msg in ["LaTeX Warning: broken","Overfull \\hbox","Underfull \\vbox",
                "Missing character: bad glyph","! Failed"]:
        require(re.search(pattern,log+"\n"+msg),"missed warning control")
    aux = (tmp/"main.aux").read_text()
    ids = re.findall(r"\\newlabel\{[^}]+\}\{\{(\d+)\}.*?\{theorem\.\d+\}",aux)
    require([int(i) for i in ids]==list(range(1,13)), "numbered result audit")
    require(len(re.findall(r"\\newlabel.*?\{equation\.",aux))==61,"equation audit")
    pages = (tmp/"pages.txt").read_text().split("\f")
    pages = [p for p in pages if p.strip()]
    require(len(pages)==29 and all(len(p)>1800 for p in pages),"PDF text audit")
    require("??" not in "".join(pages),"unresolved cross-reference")
    for page, phrase in [(1,"Frequency windows and all-time rigidity"),
                         (1,"Size of the threshold"),(4,"normalized angle"),
                         (4,"Poisson regularity of the projection"),
                         (8,"Two nested-orbit estimates"),
                         (9,"Continuity in the terminal time"),
                         (12,"A quarter power on a large change"),
                         (12,"The normalized derivative"),
                         (13,"An elementary matrix bound"),(15,"Transfer bounds"),
                         (16,"Induction on the partial sums"),
                         (18,"Backward estimates for the partial sums"),
                         (19,"Depth margin"),(20,"The unique diameter balance"),
                         (21,"The projected mass"),(24,"The remaining double pole"),
                         (26,"One time and one shift"),(27,"Conclusion of the proof"),
                         (28,"Corollary 12."),(29,"Translation margins"),
                         (29,"Rung 7 question remain open"),
                         (4,"lower semicontinuous"),(7,"parts outside the overlap"),
                         (11,"On every unit band"),(18,"Fix any continuation history"),
                         (27,"Close the positive term below")]:
        require(phrase in " ".join(pages[page-1].split()), "page anchor "+phrase)
    labels = re.findall(r"\\newlabel\{([^}]+)\}",aux)
    require(len(labels)==len(set(labels)), "duplicate label")
    source=(ROOT/"paper/main.tex").read_text()
    refs = set(re.findall(r"\\(?:eqref|ref)\{([^}]+)\}",source))
    require(refs<=set(labels), "bad reference")
    pdf = (ROOT/"paper/main.pdf").read_bytes()
    byte_check(pdf,(tmp/"main.pdf").read_bytes(),"PDF")
    built = record(tmp)
    expected = json.loads((ROOT/"verify/build.log").read_text())
    # Interpreter versions may differ. The artifact and all checks must agree.
    if expected["toolchain"]!=built["toolchain"]:
        print("Toolchain differs from the original build",built["toolchain"])
    require(set(expected.pop("toolchain"))==set(built.pop("toolchain")), "toolchain record")
    require(expected==built, "build record mismatch")
    print("Five warning controls rejected. 29 pages, 12 results, 61 equations.")
    print("PDF SHA256",digest(pdf))

def main():
    require(sys.argv[1:] in ([],["--with-inputs"]),"usage: sh verify/reproduce.sh [--with-inputs]")
    require((ROOT/"verify/replay.py").resolve()==Path(__file__).resolve(),"wrong root")
    for key in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","VECLIB_MAXIMUM_THREADS",
                "VECLIB_NUM_THREADS","MKL_NUM_THREADS","NUMEXPR_NUM_THREADS"):
        require(os.environ.get(key)=="1","thread setting "+key)
    require("SOURCE_DATE_EPOCH=1797681600 FORCE_SOURCE_DATE=1" in
            (ROOT/"verify/build.sh").read_text(), "reproducible epoch")
    package()
    if sys.argv[1:]:
        check_inputs()
    with tempfile.TemporaryDirectory(dir=ROOT,prefix=".replay.") as wd:
        tmp = Path(wd)
        require(re.fullmatch(r"\.replay\.[a-z0-9_]{8}",tmp.name),"unexpected scratch name")
        env = os.environ.copy()
        for key in ("HOME","TMP","TMPDIR","TEMP","XDG_CACHE_HOME"):
            env[key] = wd
        for script in ("ledger","windows","chain","matrix","intervals"):
            out = subprocess.run([sys.executable,"-I","-B","-W","error",
                                  "verify/"+script+".py"],env=env,check=True,
                                  stdout=subprocess.PIPE).stdout
            byte_check((ROOT/"verify"/(script+".log")).read_bytes(),out,script)
            print(out.decode(),end="",flush=True)
        subprocess.run(["sh","verify/build.sh",wd],env=env,check=True)
        check_build(tmp)
    package()
    if sys.argv[1:]:
        check_inputs()
    print("Offline serial replay complete. 49 mathematical controls rejected. No numerical proof inputs.")

if __name__=="__main__":
    main()
