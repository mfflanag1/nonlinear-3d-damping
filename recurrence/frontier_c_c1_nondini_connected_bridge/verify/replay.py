"""Offline, read-only payload checks and two independent temporary builds."""
from pathlib import Path
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PINS = "613618d5564a8219789cc2aa90b6e11ede0d74c74c0dce4026b5c5b8868a6b4b"
QUOTE = "d72a3de65e0625d4aa1f70654181f255039b2efe2fd716576a13374f876d7a74"
REQUIRED = "main tag steady modes linear line flow nonlin step vacuum sharp neck torque return ordered".split()
TEX = "main equilibria poles inverse motion bridge geometry".split()
def need(test, msg):
    if not test:
        raise ValueError(msg)

def sha(data):
    return hashlib.sha256(data).hexdigest()

def digest(path):
    return sha(path.read_bytes())

def parse(path):
    result = {}
    for line in path.read_text().splitlines():
        m = re.fullmatch(r"([0-9a-f]{64})  ([a-zA-Z0-9_./-]+)",line)
        need(m is not None, "manifest syntax")
        code, name = m.groups()
        need(not name.startswith("/") and ".." not in Path(name).parts and
             Path(name).as_posix() == name and name not in result, "manifest path")
        result[name] = code
    need(list(result) == sorted(result) and result, "manifest order")
    return result

def inventory(root):
    entries = parse(root/"PACKAGE.sha256")
    paths = list(root.rglob("*"))
    need(all(not p.is_symlink() and (p.is_file() or p.is_dir()) for p in paths), "special path")
    actual = {p.relative_to(root).as_posix() for p in paths if p.is_file()}
    need(actual == set(entries)|{"PACKAGE.sha256"} and "PACKAGE.sha256" not in entries, "file set")
    dirs = {p.relative_to(root).as_posix() for p in paths if p.is_dir()}
    need(dirs == {d.as_posix() for p in actual for d in Path(p).parents if d!=Path(".")}, "directory set")
    for name, code in entries.items():
        need(digest(root/name) == code, "payload "+name)
    return entries

def inputs(root, external):
    pins = root/"verify/INPUTS.sha256"
    need(digest(pins)==PINS,"changed pins")
    entries = parse(pins)
    bundle = root/"verify/inputs"
    need({p.relative_to(bundle).as_posix() for p in bundle.rglob("*") if p.is_file()}==set(entries),"snapshot set")
    for name, code in entries.items():
        need(digest(bundle/name)==code,"snapshot "+name)
    text = (bundle/"angle_time/notes/CONTRACT.md").read_bytes().splitlines(keepends=True)[2]
    need(sha(text)==QUOTE,"contract anchor")
    for name in ("STATUS.md","HANDOFF.md","paper/main.tex"):
        raw = (root/name).read_bytes().splitlines(keepends=True)
        need(raw.count(text)==1, "contract quote "+name)
        need(b"Rung 7 remains open" in b"".join(raw),"scope "+name)
    # A standalone copy has no source tree. A partial source tree does not count as standalone.
    live = external and any((root.parent/Path(name).parts[0]).exists() for name in entries)
    if live:
        for name, code in entries.items():
            src = root.parent/name
            need(src.is_file() and not src.is_symlink() and digest(src)==code, "sibling "+name)
    return f"{len(entries)} bundled inputs" + (" and all live siblings" if live else " (standalone)")

def receipt(root,entries):
    data = json.loads((root/"milestone.json").read_text())
    need(data["unfiled"] is True and data["review"]=={"status":"pending"}, "review state")
    need(data["lane_id"]=="astrophysics-nonlinear-3d-damping" and data["base_revision"]==0,"lane")
    prefix = data["origin_root"]+"/"
    need(Path(prefix).is_absolute() and prefix.endswith("/frontier_c_c1_nondini_connected_bridge/"),"receipt origin")
    need(data["patch"]["main_manuscript_path"]==prefix+"paper/main.pdf","selected paper")
    need("Rung 7 remains open" in data["summary"],"receipt scope")
    # Absolute provenance is metadata only. Never follow the original path.
    linked = {}
    for row in data["evidence"]:
        name = row["path"].removeprefix(prefix)
        need(prefix+name==row["path"] and name not in linked,"receipt path")
        linked[name]=row["sha256"]
    need(linked == {k:v for k,v in entries.items() if k!="milestone.json"},"receipt evidence")

def run(argv,cwd,env=None):
    p=subprocess.run(argv,cwd=cwd,env=env,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=120)
    need(p.returncode==0 and not p.stderr, "command "+str(argv[0])+" "+(p.stdout[-1200:]+p.stderr).decode(errors="replace"))
    return p.stdout

def reject_log(log):
    bad = re.search(r"(?im)(?:^!|warning(?:\s|\(|:)|overfull|underfull|missing character|undefined (?:references|citations)|rerun to get|multiply defined|fatal error)",log)
    need(bad is None,"TeX final log "+(bad.group(0) if bad else ""))

def build(root,folder):
    folder.mkdir()
    home=folder/"local"
    home.mkdir()
    env=os.environ.copy()
    env.update(HOME=str(home),TMPDIR=str(home),TEMP=str(home),TMP=str(home),TZ="UTC",LC_ALL="C",
               TEXMFVAR=str(home/"var"),TEXMFCONFIG=str(home/"config"),TEXMFCACHE=str(home/"cache"),
               XDG_CACHE_HOME=str(home),SOURCE_DATE_EPOCH="1797724800",FORCE_SOURCE_DATE="1")
    for key in ("TEXINPUTS","TEXMFOUTPUT","TEXMFHOME","TEXFORMATS","TEXMFCNF","TEXMF"):
        env.pop(key,None)
    for name in TEX:
        shutil.copyfile(root/("paper/"+name+".tex"),folder/(name+".tex"))
    aux=[]
    for _ in range(3):
        out=run(["pdflatex","-no-shell-escape","-halt-on-error","-file-line-error","-interaction=nonstopmode","-recorder","main.tex"],folder,env)
        aux.append((folder/"main.aux").read_bytes())
    need(aux[1]==aux[2],"unstable aux")
    log=(folder/"main.log").read_text(errors="replace")
    reject_log(log)
    reject_log(out.decode(errors="replace"))
    fls=(folder/"main.fls").read_text()
    need(all("INPUT ./"+s+".tex" in fls or "INPUT "+s+".tex" in fls for s in TEX),"local TeX graph")
    labels=re.findall(r"\\newlabel\{([^}]*)\}\{\{([^}]*)\}\{(\d+)\}\{[^}]*\}\{([^}]*)\}",aux[2].decode())
    need(len(labels)==aux[2].count(b"\\newlabel{") and len(labels)==len(set(r[0] for r in labels)),"labels")
    results=[(k,v) for k,v,_,t in labels if t.startswith("theorem.")]
    need(results==[(k,str(i)) for i,k in enumerate(REQUIRED,1)],"result numbers")
    equations=[(k,v) for k,v,_,t in labels if t.startswith("equation.")]
    need([v for k,v in equations]==[f"{s}.{j}" for s,n in enumerate([2,6,6,2,4,4],1) for j in range(1,n+1)],"equation numbers")
    info=run(["pdfinfo","main.pdf"],folder,env).decode()
    pages=int(re.search(r"Pages:\s+(\d+)",info).group(1))
    need(pages>0 and "CreationDate:" not in info and "ModDate:" not in info,"PDF dates")
    text=run(["pdftotext","-layout","main.pdf","-"],folder,env).decode()
    parts=text.rstrip("\f\n").split("\f")
    need(len(parts)==pages and "??" not in text and "Rung 7 remains open" in text, "PDF text")
    run(["pdftoppm","-gray","-r","48","main.pdf","raster"],folder,env)
    images=sorted(folder.glob("raster-*.pgm"))
    need(len(images)==pages,"render count")
    for i,(page,path) in enumerate(zip(parts,images),1):
        need(len(page.strip())>400 and page.strip().endswith(str(i)),"page text "+str(i))
        tag,wh,level,data=path.read_bytes().split(b"\n",3)
        w,h=map(int,wh.split())
        need(tag==b"P5" and level==b"255" and w*h==len(data),"raster format")
        ink=[k for k,x in enumerate(data) if x<205]
        need(len(ink)>600 and all(10<k%w<w-10 and 10<k//w<h-10 for k in ink),"page raster "+str(i))
    pdf=(folder/"main.pdf").read_bytes()
    report="\n".join(["23C | clean pdfLaTeX build",log.splitlines()[0].split(" (preloaded")[0],
                      "Passes 3 | passes 2 and 3 have identical aux | final warnings and bad boxes 0",
                      f"Pages {pages} | text and grayscale render checks on all pages",
                      f"PDF SHA256 {sha(pdf)}",f"Aux SHA256 {sha(aux[2])}",
                      f"Results {len(results)} | equations {len(equations)}",
                      *[f"{k} {n} page {p} {t}" for k,n,p,t in labels]])+"\n"
    return pdf,report.encode()

def compare(root,built):
    pdf,report=built
    need(pdf==(root/"paper/main.pdf").read_bytes(),"rebuilt PDF")
    need(report==(root/"verify/build.log").read_bytes(),"build ledger")

def controls(root,temp,built):
    # Disposable, independent fixtures with a local sibling tree.
    base=temp/"fixtures"
    pkg=base/"copy"
    pkg.mkdir(parents=True)
    for name in ("STATUS.md","HANDOFF.md","paper","diagnostics","verify","PACKAGE.sha256","milestone.json"):
        if (root/name).is_dir():
            shutil.copytree(root/name,pkg/name)
        else:
            shutil.copyfile(root/name,pkg/name)
    original=inventory(pkg)
    inputs(pkg,True)
    receipt(pkg,original)
    compare(pkg,built)
    shutil.copytree(pkg/"verify/inputs",base,dirs_exist_ok=True)
    inputs(pkg,True)
    seen=[]
    def reject(expected,call):
        try:
            call()
        except ValueError as exc:
            need(str(exc).startswith(expected),"wrong failure "+str(exc))
            seen.append(expected)
        else:
            raise ValueError("surviving control "+expected)
    def alter(file,data,expected,call):
        old=file.read_bytes()
        try:
            file.write_bytes(data)
            reject(expected,call)
        finally:
            file.write_bytes(old)
    pdf=pkg/"paper/main.pdf"
    alter(pdf,pdf.read_bytes()+b"x","payload paper/main.pdf",lambda: inventory(pkg))
    (pkg/"extra").write_bytes(b"extra")
    reject("file set",lambda: inventory(pkg))
    (pkg/"extra").unlink()
    bad=json.loads((pkg/"milestone.json").read_text())
    for key,value in (("unfiled",False),("review",{"status":"verified"})):
        alter(pkg/"milestone.json",json.dumps({**bad,key:value}).encode(),"review state",lambda: receipt(pkg,original))
    alter(pkg/"milestone.json",json.dumps({**bad,"evidence":bad["evidence"][1:]}).encode(),"receipt evidence",lambda: receipt(pkg,original))
    for name in ("paper/main.tex","HANDOFF.md","STATUS.md"):
        f=pkg/name
        alter(f,f.read_bytes().replace(b"absolute positive",b"positive"),"contract quote",lambda: inputs(pkg,False))
    contract="angle_time/notes/CONTRACT.md"
    alter(pkg/"verify/inputs"/contract,b"x","snapshot "+contract,lambda: inputs(pkg,False))
    alter(base/contract,b"x","sibling "+contract,lambda: inputs(pkg,True))
    alter(pkg/"verify/INPUTS.sha256",b"x","changed pins",lambda: inputs(pkg,True))
    alter(pdf,pdf.read_bytes()+b"y","rebuilt PDF",lambda: compare(pkg,built))
    alter(pkg/"verify/build.log",b"changed","build ledger",lambda: compare(pkg,built))
    for item in ("LaTeX Warning: test","Overfull \\hbox","Underfull \\vbox","Missing character: ?"):
        reject("TeX final log",lambda: reject_log(item))
    need(inventory(pkg)==original,"fixture restoration")
    inputs(pkg,True)
    return len(seen)

def main():
    need(sys.argv[1:] in ([],["--with-inputs"]),"usage: verify/reproduce.sh [--with-inputs]")
    external=bool(sys.argv[1:])
    first=inventory(ROOT)
    state=inputs(ROOT,external)
    receipt(ROOT,first)
    print(f"{len(first)} payloads | {state} | contract and pending local receipt OK",flush=True)
    with tempfile.TemporaryDirectory(prefix=".23C-",dir=ROOT) as tmp:
        temp=Path(tmp)
        tested=run([sys.executable,"-I","-B","-W","error","diagnostics/check.py"],ROOT)
        need(tested==(ROOT/"diagnostics/tests.log").read_bytes(),"diagnostic log")
        print(tested.decode().splitlines()[-2],flush=True)
        one=build(ROOT,temp/"first")
        two=build(ROOT,temp/"second")
        need(one==two,"distinct clean builds")
        compare(ROOT,one)
        print(one[1].decode().strip().split("main 1 page")[0].strip(),flush=True)
        print("Two independent builds agree with the shipped PDF and ledger.",flush=True)
        count=controls(ROOT,temp,one)
        print(f"{count} package controls rejected with the expected failures.",flush=True)
    need(inventory(ROOT)==first and inputs(ROOT,external)==state,"postcheck")
    receipt(ROOT,first)
    print("PASS | no persistent writes | pending independent review")

if __name__=="__main__":
    main()
