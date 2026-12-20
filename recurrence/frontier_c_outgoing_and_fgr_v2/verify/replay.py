"""Local evidence checks, independent rebuild and negative controls."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path.cwd().resolve()
DIGEST = ROOT / "PACKAGE.sha256"
# Ordered labels from the audited v1 auxiliary file. Compare names and numbers.
RESULTS = "budget flight late control ret trial sign dense boundlem border rad pole".split()
EQUATIONS = (
    "pop past",
    "don exact donated tail size cas coerc antonov",
    "leg par radforce work volume vir diam",
    "minus boost positive tube",
    "retlim action pair",
    "turn measure ray trialq dualtrial",
    "mz real dress eliminate signformula dual bound sine",
    "exponent approx refine modulus det series",
    "forced rate super res imag compress poisson quadratic",
)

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
        if p.is_dir():
            require(p in (ROOT/"paper", ROOT/"verify"), "unexpected directory")
            continue
        require(p.is_file(), "unexpected package entry")
        if p.is_file() and p!=DIGEST:
            observed.add(p.relative_to(ROOT).as_posix())
    require(observed==set(items), "inventory mismatch "+repr(observed^set(items)))
    for name, hexd in items.items():
        require(fingerprint(ROOT/name)==hexd,"digest mismatch "+name)
    receipt = json.loads((ROOT/"milestone.json").read_text())
    require(receipt["unfiled"] is True and receipt["review"]["status"]=="pending","receipt scope")
    base = Path(receipt["patch"]["main_manuscript_path"]).parents[1]
    require(base.is_absolute() and base.name=="frontier_c_outgoing_and_fgr_v2"
            and str(base/"paper/main.pdf")==receipt["patch"]["main_manuscript_path"],
            "receipt manuscript")
    bound = {Path(item["path"]).relative_to(base).as_posix():item["sha256"]
             for item in receipt["evidence"]}
    require(set(items)-{"milestone.json"}==set(bound)
            and len(bound)==len(receipt["evidence"]), "incomplete receipt")
    require(all(items[n]==x for n,x in bound.items()),"unbound evidence")
    print(f"Inventory and receipt agree ({len(items)} files).",flush=True)

def check_inputs():
    items = inventory(ROOT/"verify/INPUTS.sha256")
    predecessor = "../frontier_c_outgoing_and_fgr/"
    audit = "../independent_audit_frontier_c_shot3_20261218/REVIEW_FRONTIER_C_SHOT3.md"
    required = {predecessor+n for n in inventory(ROOT/predecessor/"PACKAGE.sha256")}
    required |= {predecessor+"PACKAGE.sha256",audit}
    required |= set(inventory(ROOT/predecessor/"verify/INPUTS.sha256"))
    require(set(items)==required and len(items)==31, "context inventory")
    for name,h in items.items():
        p = (ROOT/name).resolve()
        require(p.is_relative_to(ROOT.parent) and not p.is_relative_to(ROOT),
                "unexpected input path")
        require(fingerprint(p)==h,"upstream changed "+name)
    contract=(ROOT/"../angle_time/notes/CONTRACT.md").read_text().splitlines()[2]
    operative=contract[contract.index("The forward decision"):]
    tex=(ROOT/"paper/main.tex").read_text()
    require(operative.replace("–","--") in tex, "operative contract text")
    print(f"Read-only context agrees ({len(items)} files). Contract text matches.",flush=True)

def byte_check(reference,actual,subject):
    require(len(reference)>1 and reference==actual,"replay mismatch "+subject)
    bad = bytes([1^actual[0]])+actual[1:]
    require(digest(bad)!=digest(reference),"mutation undetected "+subject)
    print(f"{subject} byte match, one-byte mutation rejected.",flush=True)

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
    def census(kind):
        return re.findall(r"\\newlabel\{([^}]+)\}\{\{([\d.]+)\}.*?\{"+kind+r"\.\2\}",aux)
    require(census("thm")==[(key,str(i)) for i,key in enumerate(RESULTS,1)],
            "numbered result audit")
    require(census("equation")==[(key,f"{i}.{j}") for i,row in enumerate(EQUATIONS,1)
                                  for j,key in enumerate(row.split(),1)],"equation audit")
    pages = (tmp/"pages.txt").read_text().split("\f")
    pages = [p for p in pages if p.strip()]
    require(len(pages)==23 and all(len(p)>400 for p in pages),"PDF text audit")
    require("??" not in "".join(pages),"unresolved cross-reference")
    for index, phrase in [(0,"Outgoing orbits"),(6,"Initially bound escape"),
                          (12,"Real formula"),(16,"The singular numerator"),
                          (17,"Principal value in trace norm"),(17,"Bordered determinant"),
                          (18,"Radiation, cancellation"),(22,"Contract audit")]:
        require(phrase in pages[index], "page anchor "+phrase)
    pdf = (ROOT/"paper/main.pdf").read_bytes()
    byte_check(pdf,(tmp/"main.pdf").read_bytes(),"PDF")
    print("Five warning controls rejected. 23 pages, 12 results, 51 equations with v1 labels.")
    print("PDF SHA256",digest(pdf))

def main():
    require(sys.argv[1:] in ([],["--with-inputs"]),"usage: sh verify/reproduce.sh [--with-inputs]")
    require((ROOT/"verify/replay.py").resolve()==Path(__file__).resolve(),"wrong root")
    package()
    if sys.argv[1:]:
        check_inputs()
    with tempfile.TemporaryDirectory(dir=ROOT,prefix=".replay.") as wd:
        tmp = Path(wd)
        require(re.fullmatch(r"\.replay\.[a-z0-9_]{8}",tmp.name),"unexpected scratch name")
        env = os.environ.copy()
        for key in ("HOME","TMP","TMPDIR","TEMP","XDG_CACHE_HOME"):
            env[key] = wd
        for script in ("identities","response"):
            out = subprocess.run([sys.executable,"-I","-B","-W","error",
                                  "verify/"+script+".py"],env=env,check=True,
                                  stdout=subprocess.PIPE).stdout
            byte_check((ROOT/"verify"/(script+".log")).read_bytes(),out,script)
            print(out.decode(),end="",flush=True)
        subprocess.run(["sh","verify/build.sh",wd],env=env,check=True)
        check_build(tmp)
    package()
    print("Offline serial replay complete. No numerical proof inputs.")

if __name__=="__main__":
    main()
