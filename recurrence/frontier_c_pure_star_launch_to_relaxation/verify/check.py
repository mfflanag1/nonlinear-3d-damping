"""Offline inventory, numbering, text-layer and converged TeX checks."""
from pathlib import Path
from hashlib import sha256
import json
import re
import subprocess
import sys

root=Path.cwd()
names=("HANDOFF.md STATUS.md milestone.json paper/main.pdf paper/main.tex "
       "verify/AUDIT.md verify/INPUTS.sha256 verify/build.log verify/check.py "
       "verify/exact.py verify/exact.log verify/numerical.py verify/numerical.log "
       "verify/reproduce.sh").split()
anchors=("lem:price th:core prop:budget lem:energy lem:low lem:res prop:benchmark th:gap "
         "lem:input th:realize th:early th:pure th:cluster prop:pulses cor:sharp th:criterion cor:force").split()
places=[2,2,4,5,7,8,9,10,11,12,13,14,17,18,18,20,22]


def need(ok,msg):
    if not ok:
        raise SystemExit(msg)


def digest(p):
    return sha256(Path(p).read_bytes()).hexdigest()


def rows(name):
    parsed=[]
    for line in Path(name).read_text().splitlines():
        m=re.fullmatch(r"([a-f0-9]{64})  ([^ \t]+)",line)
        need(m,"invalid manifest row")
        parsed.append(m.groups())
    need(len(set(r[1] for r in parsed))==len(parsed),"duplicate manifest name")
    return parsed


def inventory():
    files={str(p) for p in Path(".").rglob("*") if not p.is_dir() and
           not p.parts[0].startswith(".replay.")}
    need(files==set(names)|{"PACKAGE.sha256"},"untracked, stale or missing package file")
    local=rows("PACKAGE.sha256")
    need(set(n for _,n in local)==set(names),"wrong package inventory")
    for h,n in local:
        need((root/n).resolve()==root/n and digest(n)==h,"changed local file "+n)
    inp=rows("verify/INPUTS.sha256")
    need(len(inp)==17,"wrong input count")
    for h,n in inp:
        need(n.startswith("../") and ".." not in Path(n).parts[1:] and
             Path(n).suffix in {".md",".tex"},"input escaped read-only source tree")
    note=json.loads(Path("milestone.json").read_text())
    need(note.get("unfiled") is True and note["review"]["status"]=="pending","receipt disposition")
    seen=set()
    origin=Path(note["patch"]["main_manuscript_path"]).parent.parent
    for row in note["evidence"]:
        f=Path(row["path"])
        need(origin.is_absolute() and f.is_relative_to(origin),"evidence root")
        k=str(f.relative_to(origin))
        need(k in names and k not in seen and digest(k)==row["sha256"],"invalid evidence "+k)
        seen.add(k)
    need(seen==set(names)-{"milestone.json"},"partial receipt")
    need(note["patch"]["main_manuscript_path"].endswith("/paper/main.pdf"),"bound PDF")
    for doc in ("STATUS.md","HANDOFF.md","verify/AUDIT.md"):
        raw=Path(doc).read_text()
        need("Rung 7" in raw and "OPEN" in raw,"contract flag")
        for link,number in re.findall(r"\]\(([^)#]+)(?:#page=(\d+))?\)",raw):
            target=(Path(doc).parent/link).resolve()
            if target.is_relative_to(root):
                need(str(target.relative_to(root)) in files,"broken link "+link)
                if number:
                    need(1<=int(number)<=24 and target.suffix==".pdf","invalid PDF anchor")
            else:
                need(target in {(root/n).resolve() for _,n in inp},"unrecorded context link")
    print("PASS closed inventory, read-only source paths, document links and pending local receipt")


def build(path):
    raw=Path("paper/main.tex").read_text()
    log=(path/"main.log").read_text()
    aux=(path/"main.aux").read_text()
    bad=re.compile(r"(?<!/)\bwarning\b|overfull|underfull|missing character|^!|undefined references|"
                   r"multiply defined|fatal error|LaTeX Error|rerun to get|output loop",re.I|re.M)
    for mutant in ["Underfull \\vbox","LaTeX Warning: changed","Overfull \\hbox",
                   "Missing character: x","! bad","Rerun to get cross-references right"]:
        need(bad.search(mutant),"failed warning control")
    need(not bad.search(log),"\n".join(line for line in log.splitlines() if bad.search(line)))
    labels=re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{(\d+)\}',aux)
    ids=re.findall(r'\\label\{([^}]+)\}',raw)
    need(ids==[key for key,num,page in labels] and len(ids)==len(set(ids)),"label mismatch")
    need(set(re.findall(r'\\(?:eq)?ref\{([^}]+)\}',raw))<=set(ids),"source references")
    eqs=[num for key,num,page in labels if key.startswith("eq:")]
    need(eqs==[f"{s}.{n}" for s,c in enumerate([4,5,8,2,8,9,3,10],1)
               for n in range(1,c+1)],"equation sequence")
    results=[(key,int(num),int(page)) for key,num,page in labels if not key.startswith("eq:")]
    need(results==list(zip(anchors,range(1,18),places)),"result sequence")
    refs=set(re.findall(r'\\bibitem\[[^]]+\]\{([^}]+)\}',raw))
    cites=set(re.findall(r'\\cite(?:\[[^]]+\])?\{([^}]+)\}',raw))
    need(refs==cites and len(refs)==12,"incomplete citations")
    pdf=path/"main.pdf"
    rendered=subprocess.check_output(["pdftotext","-layout",str(pdf),"-"]).decode()
    pages=[p.strip() for p in rendered.split("\f") if p.strip()]
    need(len(pages)==24 and min(map(len,pages))>=1500,"page inventory")
    need("??" not in rendered and "Rung 7 remains open" in pages[-1] and
         "References" in pages[-1],"missing final text")
    need(set(eqs)<=set(re.findall(r'\((\d+\.\d+)\)',rendered)),"missing equation tags")
    for tag,num,page in results:
        typ=dict(th="Theorem",prop="Proposition",lem="Lemma",cor="Corollary")[tag.split(":")[0]]
        need(f"{typ} {num} (" in pages[page-1],"heading missing "+tag)
    print(log.splitlines()[0].split(" (preloaded")[0])
    print("PASS final TeX pass free of warnings, bad boxes and missing characters")
    print("PASS 24 pages, 17 results, 49 numbered equations and 12 references")
    print("Source SHA256",digest("paper/main.tex"))
    print("PDF SHA256",digest(pdf))
    for tag,num,page in results:
        print(f"{tag:18s} {num:2d}  p. {page:2d}")


if len(sys.argv)!=2:
    raise SystemExit("usage: python3 -IB verify/check.py --package | build-directory")
if sys.argv[1]=="--package":
    inventory()
else:
    build(Path(sys.argv[1]))
