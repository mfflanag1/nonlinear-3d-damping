"""Offline CAP replay and PDF rebuild, following the local Shot 6 packaging convention."""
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
    require(set(bound)==set(items)-{"milestone.json"},"missing receipt file")
    require(all(items[n]==x for n,x in bound.items()),"unbound evidence")
    print(f"Inventory and receipt agree ({len(items)} files).",flush=True)

def check_inputs():
    items = inventory(ROOT/"verify/INPUTS.sha256")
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
    ids = re.findall(r"\\newlabel\{[^}]+\}\{\{(\d+)\}.*?\{thm\.\d+\}",aux)
    require([int(i) for i in ids]==list(range(1,7)), "result counter")
    require(len(re.findall(r"\\newlabel.*?\{equation\.",aux))==34,"equation counter")
    pages = [p for p in (tmp/"pages.txt").read_text().split("\f") if p.strip()]
    require(len(pages)==16 and all(len(p)>1200 for p in pages),"PDF text")
    require("??" not in "".join(pages),"unresolved cross-reference")
    for index,phrase in [(0,"Coercivity at twice"),(5,"trace penalties"),(7,"Geometry and mass"),
                         (10,"through the circular"),(11,"Restriction on small"),
                         (12,"zero-endpoint"),(15,"Contract audit")]:
        require(phrase in pages[index],"page anchor "+phrase)
    pdf=(ROOT/"paper/main.pdf").read_bytes()
    byte_check(pdf,(tmp/"main.pdf").read_bytes(),"PDF")
    print("Five TeX warning controls rejected. 16 pages, six results, 34 equations.")
    print("PDF SHA256",digest(pdf))

def run(argv,env):
    proc=subprocess.run(argv,env=env,check=True,stdout=subprocess.PIPE)
    return proc.stdout

def cap(tmp,env,bits):
    print(f"Recomputing {bits}-bit Arb bounds and dyadic cover serially.",flush=True)
    outputs={}
    for app in ("trial","strip","static","positive","crosscheck"):
        exe=tmp/app
        argv=["cc","-std=c11","-O2","-ftrapv","-fno-modules","-fno-fast-math",
              "-Wall","-Wextra","-Wno-unused-function","-Werror",f"-DBITS={bits}",
              "-I/opt/homebrew/include","-L/opt/homebrew/lib","-o",str(exe),
              f"verify/{app}.c","-lflint","-lm"]
        run(argv,env)
        outputs[app]=run([str(exe)],env)
    output=b''.join(outputs[i] for i in ("trial","strip","static","positive"))
    expected=(ROOT/"verify/cap.log").read_bytes()
    if bits==128:
        byte_check(expected,output,"CAP tables")
        print(output.decode(),end="",flush=True)
    else:
        require(expected.splitlines()[5:]==output.splitlines()[5:],"precision drift in table")
        print("All 14 interval rows identical at higher precision.",flush=True)
    byte_check((ROOT/"verify/crosscheck.log").read_bytes(),outputs["crosscheck"],"Arithmetic diagnostics")
    for app,arg,reason in (("trial","lower-target","arb_is_negative(sum)"),
                           ("strip","inflate-slope","slope>du(1,8)"),
                           ("static","omit-traces","n==RANK")):
        p=subprocess.run([str(tmp/app),arg],env=env,capture_output=True)
        require(p.returncode==2 and reason in p.stderr.decode(),"negative control "+arg)
        print("Rejected",arg,flush=True)

def main():
    flags=sys.argv[1:]
    require(set(flags)<={"--with-inputs","--higher"} and len(set(flags))==len(flags),
            "usage: sh verify/reproduce.sh [--with-inputs] [--higher]")
    require((ROOT/"verify/replay.py").resolve()==Path(__file__).resolve(),"wrong root")
    package()
    if "--with-inputs" in flags:check_inputs()
    with tempfile.TemporaryDirectory(dir=ROOT,prefix=".replay.") as wd:
        tmp=Path(wd)
        require(re.fullmatch(r"\.replay\.[a-z0-9_]{8}",tmp.name),"unexpected scratch name")
        env=os.environ.copy()
        for key in ("HOME","TMP","TMPDIR","TEMP","XDG_CACHE_HOME","CLANG_MODULE_CACHE_PATH"):
            env[key]=wd
        for script in ("multiplier","assembly"):
            data=run([sys.executable,"-I","-B","-W","error","verify/"+script+".py"],env)
            byte_check((ROOT/"verify"/(script+".log")).read_bytes(),data,script)
            print(data.decode(),end="",flush=True)
        cap(tmp,env,128)
        if "--higher" in flags:cap(tmp,env,192)
        subprocess.run(["sh","verify/build.sh",wd],env=env,check=True)
        check_build(tmp)
    package()
    print("Offline replay complete. The forced sign remains open.")

if __name__=="__main__":
    main()
