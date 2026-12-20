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
    base = Path(receipt["patch"]["main_manuscript_path"]).parents[1]
    bound = {Path(item["path"]).relative_to(base).as_posix():item["sha256"]
             for item in receipt["evidence"]}
    require({"paper/main.tex","paper/main.pdf","STATUS.md","HANDOFF.md",
             "verify/AUDIT.md"} <= set(bound),"incomplete receipt")
    require(bound=={n:x for n,x in items.items() if n!="milestone.json"},
            "unbound evidence")
    print(f"Inventory and receipt agree ({len(items)} files).",flush=True)

def check_inputs():
    items = inventory(ROOT/"verify/INPUTS.sha256")
    require(len(items)==20, "context inventory")
    for name,h in items.items():
        p = (ROOT/name).resolve()
        require(p.is_relative_to(ROOT.parent) and not p.is_relative_to(ROOT),
                "unexpected input path")
        require(fingerprint(p)==h,"upstream changed "+name)
    contract=(ROOT/"../angle_time/notes/CONTRACT.md").read_text().splitlines()[2]
    operative=contract[contract.index("The forward decision"):]
    tex=(ROOT/"paper/main.tex").read_text()
    require(operative.replace("–","--") in tex, "operative contract text")
    source=(ROOT/"../frontier_c_outgoing_and_fgr/paper/main.tex").read_text()
    require("The time-reversed solutions" in " ".join(source.splitlines()[92:94])
            and "zero late gap" in source.splitlines()[93], "Shot 3 pointer")
    print(f"Read-only context agrees ({len(items)} files). Contract text matches.",flush=True)

def byte_check(reference,actual,subject):
    require(len(reference)>1 and reference==actual,"replay mismatch "+subject)
    bad = bytes([1^actual[0]])+actual[1:]
    require(digest(bad)!=digest(reference),"mutation undetected "+subject)
    print(f"{subject} byte match, one-byte mutation rejected.",flush=True)

def certificate(page):
    # With these two symbol changes undone, the complete table must match v1.
    tex=(ROOT/"paper/main.tex").read_text()
    table=tex.split(r"\midrule",1)[1].split(r"\bottomrule",1)[0]
    canonical=table.replace(r"d_{\rm p}","d").replace(r"B_{\rm t}","B")
    require(digest(canonical.encode())==
            "702741544f8d59ae8a26b34dd779b0780ed7e1f68828ddd6d8834e99fe272ca6",
            "changed polynomial or split")
    # Expand the two grouped rows. Compare all degrees, floors and indices
    # against both the independently evaluated transcript and Poppler text.
    def rows(data):
        result=[]
        for line in data.splitlines():
            values=re.findall(r"\b[0-9]+\([0-9]+\)",line)
            if not values:
                continue
            degree=int(line.split(values[0])[0].split()[-1])
            result.append((degree,values))
        return result

    def expanded(data):
        result=[]
        for i,(degree,values) in enumerate(rows(data)):
            if i in (8,9):
                result.extend((degree,[v]) for v in values)
            else:
                result.append((degree,values))
        return result

    # The split column may contain an interval, so remove it before parsing.
    text_table=page.split("scaled and floored",1)[1].split("For reproducibility",1)[0]
    text_table=re.sub(r"\s+(?:A|B|\[0,\s*2/5\])\s+", " ", text_table)
    source="\n".join(line.split("&")[1]+" "+line.split("&")[3].replace("$","")
                     for line in table.strip().splitlines())
    reference=rows((ROOT/"verify/polynomial.log").read_text())
    require(len(reference)==17 and reference==expanded(source)==expanded(text_table),
            "Bernstein degrees, minima or minimizing indices")
    require(expanded(text_table.replace("1000000(0)","1000000(1)",1))!=reference,
            "mutated minimizing index escaped")
    for needle in [r"\frac{8}{125}<\om_0^2<\frac{12}{125}",r"\Sigma^2>\frac{97}{1000}",
                   r"1<k\le 1+1/10000",r"P_{oo}\ \ge\ (23/588)\,1_{X_o}",
                   r"2\pi^2\mathcal T(a,b)(b-a)",r"H^2-d_{\rm p}H-d_{\rm p}^2/4"]:
        require(needle in tex,"source mismatch "+needle)
    print("All 17 Bernstein rows match the rational replay, source and PDF. Bad index rejected.")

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
    ids = re.findall(r"\\newlabel\{[^}]+\}\{\{(\d+)\}.*?\{thm\.\d+\}",aux)
    require([int(i) for i in ids]==list(range(1,16)), "numbered result audit")
    require(len(re.findall(r"\\newlabel.*?\{equation\.",aux))==39,"equation audit")
    entries = re.findall(r"\\newlabel\{([^}]+)\}\{\{([\dA.]+)\}.*?\{(equation|theorem|thm)\.",aux)
    signature = "\n".join("|".join(x) for x in entries).encode()
    require(digest(signature)=="7d187a3a149dad32ba69649b5970b945c4bd3c75d4b986a1194a283fa697354b",
            "changed v1 numbering")
    pages = (tmp/"pages.txt").read_text().split("\f")
    pages = [p for p in pages if p.strip()]
    require(len(pages)==26 and all(len(p)>400 for p in pages),"PDF text audit")
    require("??" not in "".join(pages),"unresolved cross-reference")
    for number, phrase in [(1,"A radial gap"),(7,"rational polynomial identities"),
                           (8,"Coefficient minima"),(11,"Both signs"),(14,"The actual source"),
                           (16,"Exterior coercivity"),(18,"Signed passage work"),
                           (25,"A test when the norm"),(26,"Contract audit")]:
        require(phrase in pages[number-1], "page anchor "+phrase)
    certificate(pages[7])
    pdf = (ROOT/"paper/main.pdf").read_bytes()
    byte_check(pdf,(tmp/"main.pdf").read_bytes(),"PDF")
    print("Five warning controls rejected. 26 pages, 15 results, 39 equations.")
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
        for script in ("polynomial","identities","response"):
            out = subprocess.run([sys.executable,"-I","-B","-W","error",
                                  "verify/"+script+".py"],env=env,check=True,
                                  stdout=subprocess.PIPE).stdout
            byte_check((ROOT/"verify"/(script+".log")).read_bytes(),out,script)
            print(out.decode(),end="",flush=True)
        subprocess.run(["sh","verify/build.sh",wd],env=env,check=True)
        check_build(tmp)
    if sys.argv[1:]:
        check_inputs()
    package()
    print("Offline serial replay complete. No numerical proof inputs.")

if __name__=="__main__":
    main()
