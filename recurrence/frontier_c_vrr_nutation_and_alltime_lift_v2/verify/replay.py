"""Offline integrity, diagnostics, rendering and byte-for-byte comparisons."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PINS = set("""../angle_time/notes/CONTRACT.md
../frontier_c_nonradial_3d_echo_and_modulation/STATUS.md
../frontier_c_nonradial_3d_echo_and_modulation/HANDOFF.md
../frontier_c_nonradial_3d_echo_and_modulation/paper/main.tex
../frontier_c_nonradial_3d_echo_and_modulation/paper/jeans.tex
../frontier_c_nonradial_3d_echo_and_modulation/paper/moving.tex
../frontier_c_nonradial_3d_echo_and_modulation/paper/general.tex
../frontier_c_nonradial_3d_echo_and_modulation/paper/strongerr.tex
../frontier_c_nonradial_3d_echo_and_modulation/paper/main.pdf
../frontier_c_smooth_target_3d_beats_past_delta2/paper/main.tex""".splitlines())
TEX = "main planes rotor reduced auxiliary prepared transfer radial interior".split()
TESTS = ("exact", "numerical")
FILES = set("""STATUS.md HANDOFF.md milestone.json paper/main.pdf
verify/AUDIT.md verify/INPUTS.sha256 verify/reproduce.sh verify/build.sh
verify/replay.py verify/build.log""".split())
FILES.update("paper/"+s+".tex" for s in TEX)
FILES.update("verify/"+s+e for s in TESTS for e in (".py",".log"))


def require(ok, explanation):
    if not ok:
        raise SystemExit("FAIL "+str(explanation))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def manifest(path, required, check=True):
    rows = {}
    text = (ROOT/path).read_text(encoding="ascii")
    require(text.endswith("\n"), "manifest newline")
    for line in text.splitlines():
        m = re.fullmatch(r"([0-9a-f]{64})  ([a-zA-Z0-9_./-]+)", line)
        require(m and m[2] not in rows, "manifest syntax or duplicate")
        rows[m[2]] = m[1]
    require(set(rows)==required, "membership "+str(required ^ set(rows)))
    require(list(rows)==sorted(required), "manifest order")
    if check:
        for key, digest in rows.items():
            entry = ROOT/key
            require(entry.is_file() and not entry.is_symlink() and sha(entry)==digest, key)
    return rows


def inventory(verify_inputs):
    seen = set()
    for path in ROOT.rglob("*"):
        key = path.relative_to(ROOT).as_posix()
        require(not path.is_symlink(), key)
        if path.is_dir():
            require(key in ("paper","verify"), "unexpected directory "+key)
        else:
            require(path.is_file(), key)
            seen.add(key)
    require(seen==FILES|{"PACKAGE.sha256"}, "inventory "+str(seen ^ (FILES|{"PACKAGE.sha256"})))
    hashes = manifest("PACKAGE.sha256", FILES)
    manifest("verify/INPUTS.sha256", PINS, verify_inputs)
    data = json.loads((ROOT/"milestone.json").read_text(encoding="utf-8"))
    require(data["unfiled"] is True and data["review"]=={"status":"pending"} and
            data["base_revision"]==0 and not data.get("add_to_publication_queue") and
            data["lane_id"]=="astrophysics-nonlinear-3d-damping", "local pending receipt")
    patch = data["patch"]
    require(patch["main_manuscript_path"]=="paper/main.pdf", "receipt manuscript")
    require([item["path"] for item in patch["sources"]]==
            ["paper/main.pdf", "paper/main.tex", "STATUS.md", "HANDOFF.md",
             "verify/AUDIT.md", "verify/build.log"], "receipt sources")
    # Require exact package-relative paths and reject aliases and duplicate rows.
    evidence = data["evidence"]
    target = {name:val for name,val in hashes.items() if name!="milestone.json"}
    require(len(evidence)==len(target) and
            {row["path"]:row["sha256"] for row in evidence}==target, "receipt evidence")
    includes = []
    for stem in TEX:
        src = (ROOT/"paper"/(stem+".tex")).read_text(encoding="utf-8")
        includes.extend(item.removesuffix(".tex") for item in re.findall(r"\\input\{([^}]+)\}", src))
    require(sorted(includes)==sorted(set(TEX)-{"main"}), "TeX modules")
    if verify_inputs:
        contract = (ROOT/"../angle_time/notes/CONTRACT.md").read_text(encoding="utf-8").splitlines()[2]
        for name in ("STATUS.md","HANDOFF.md","paper/main.tex"):
            require(contract in (ROOT/name).read_text(encoding="utf-8").splitlines(), "contract line 3 "+name)
    print("PASS",len(hashes),"payload files, pending local receipt,",len(PINS),
          "verified inputs and contract" if verify_inputs else "listed pins",flush=True)


def render_report(folder):
    info = (folder/"info").read_text(encoding="utf-8")
    count = int(re.search(r"Pages:\s+(\d+)",info)[1])
    pages = [q.strip() for q in (folder/"text").read_text(encoding="utf-8").split("\f") if q.strip()]
    require(len(pages)==count and min(map(len,pages))>350, "short or missing page")
    body = " ".join(" ".join(pages).split()).lower()
    require("target checkpoint" not in body and "handoff/codex.md" not in body,
            "project metadata in rendered paper")
    require("rung 7 remains open" in body and "??" not in body,"scope or unresolved references")
    scans = sorted(folder.glob("page-*.pgm"))
    require(len(scans)==count,"rendered page count")
    for pg in scans:
        r = pg.read_bytes()
        require(r.startswith(b"P5") and sum(x<200 for x in r[50:])>600, "render ink "+pg.name)
    aux = (folder/"main.aux").read_text(encoding="utf-8")
    rows = re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{(\d+)\}.*?\{(theorem|equation)\.",aux)
    require(len({record[0] for record in rows})==len(rows), "duplicate labels")
    results = [(key,int(num),int(page)) for key,num,page,kind in rows if kind=="theorem"]
    require([num for _,num,_ in results]==list(range(1,14)),
            "result numbering")
    eqns = [n for _,n,_,kind in rows if kind=="equation"]
    require(eqns == [f"{section}.{j}" for section, size in enumerate((2,4,3,1,3,9,3,1),1)
                     for j in range(1,size+1)], "equation numbering")
    lines = ["Three pdfLaTeX passes, stable references, zero final warnings, bad boxes or missing glyphs.",
             f"{count} pages extracted and rendered. {len(results)} labeled results and {len(eqns)} labeled equations.",
             "PDF SHA256 "+sha(folder/"main.pdf")]
    lines.extend(f"Result {num:2}  page {page:2}  {key}" for key,num,page in results)
    lines.append("Equation labels "+" ".join(eqns))
    return ("\n".join(lines)+"\n").encode("utf-8")


def main():
    require(sys.argv[1:] in ([],["--with-inputs"]), "sh verify/reproduce.sh [--with-inputs]")
    pins = len(sys.argv)>1
    inventory(pins)
    for test in TESTS:
        p = subprocess.run([sys.executable,"-I","-B","-W","error","verify/"+test+".py"],
                           capture_output=True,cwd=ROOT,check=True)
        require(not p.stderr and p.stdout==(ROOT/"verify"/(test+".log")).read_bytes(),
                test+" diagnostic output")
        print("PASS",test,"diagnostics including altered controls",flush=True)
    with tempfile.TemporaryDirectory(dir=ROOT,prefix=".replay.") as temp:
        for sub in ("one","two"):
            out = Path(temp)/sub
            out.mkdir()
            subprocess.run(["sh","verify/build.sh",str(out)],cwd=ROOT,check=True)
            require(render_report(out)==(ROOT/"verify/build.log").read_bytes(), "render report")
            require((out/"main.pdf").read_bytes()==(ROOT/"paper/main.pdf").read_bytes(), "PDF bytes")
            print("PASS clean build",sub,"identical PDF and report",flush=True)
    inventory(pins)
    print("PASS serial offline replay. Independent mathematical review is pending.")


if __name__=="__main__":
    main()
