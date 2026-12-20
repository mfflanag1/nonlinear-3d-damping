"""Offline consistency checks for Shot 11A. These checks do not audit proofs."""
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys


def require(ok, reason):
    if not ok:
        raise SystemExit(reason)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def inventory():
    root = Path.cwd()
    rows = [r.split("  ", 1) for r in Path("PACKAGE.sha256").read_text().splitlines()]
    actual = {p for p in root.rglob('*') if p.is_file()
              and not p.relative_to(root).parts[0].startswith(".replay.")
              and p != root/"PACKAGE.sha256"}
    paths = {root/name for _,name in rows}
    require(len(paths)==len(rows) and paths==actual, "local inventory changed")
    require(all(p.resolve()==p for p in paths), "unexpected symlink")
    note = json.loads(Path("milestone.json").read_text())
    require(note["review"]["status"]=="pending" and note["unfiled"] is True,
            "unexpected receipt disposition")
    evidence = set()
    for row in note["evidence"]:
        src = Path(row["path"])
        require(src.is_absolute() and root.name in src.parts, "nonlocal evidence")
        item = root.joinpath(*src.parts[src.parts.index(root.name)+1:])
        require(item in paths and digest(item)==row["sha256"], "stale evidence "+str(item))
        evidence.add(item)
    require(evidence==paths-{root/"milestone.json"}, "receipt inventory")
    context = Path("verify/INPUTS.sha256").read_text().splitlines()
    require(len(context)==8 and len(set(context))==8, "read-only inputs changed")
    for doc in ("STATUS.md","HANDOFF.md","verify/AUDIT.md"):
        content = Path(doc).read_text()
        require("Rung 7" in content and "OPEN" in content, "scope "+doc)
        for url in re.findall(r'\]\(([^)#]+)(?:#[^)]*)?\)', content):
            if url.startswith('https://'):
                continue
            target = (root/Path(doc).parent/url).resolve()
            if target.is_relative_to(root):
                require(target in paths or target==root/"PACKAGE.sha256", "broken link "+url)
    print("PASS local inventory, links and unfiled pending evidence")


def build(directory):
    tex = Path("paper/main.tex").read_text()
    log = (directory/"main.log").read_text()
    aux = (directory/"main.aux").read_text()
    pdf = directory/"main.pdf"
    bad = [line for line in log.splitlines() if re.search(
        r'(?<!/)\bwarning\b|overfull|underfull|missing character|^!|undefined references|multiply defined|'
        r'fatal error|LaTeX Error|rerun to get|output loop', line, re.I)]
    require(not bad,"\n".join(bad))
    ids = re.findall(r'\\label\{([^}]+)\}',tex)
    refs = re.findall(r'\\(?:eq)?ref\{([^}]+)\}',tex)
    labels = re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{(\d+)\}',aux)
    require(len(ids)==len(set(ids)) and set(refs)<=set(ids), "source references")
    require(ids==[k for k,num,page in labels], "compiled labels")
    eqs = [num for tag,num,page in labels if tag.startswith('eq:')]
    require(eqs==[f"{s}.{i}" for s,n in enumerate([2,7,2,15,16,7],1)
                  for i in range(1,n+1)],"equation sequence")
    tags = ("th:gap prop:kick th:surface th:weights th:rim th:frozen prop:focus th:wave "
            "lem:buffer lem:project lem:fiber lem:weak lem:compact th:weak cor:core cor:arc").split()
    page_numbers = [2,4,5,8,9,10,11,13,14,15,16,18,19,20,21,21]
    results = [(tag,int(num),int(page)) for tag,num,page in labels if not tag.startswith('eq:')]
    require(results==[(key,n+1,page_numbers[n]) for n,key in enumerate(tags)],"result locations")
    require(re.search(r"Output written on .*?main\.pdf\s*\(23 pages,", log, re.S),
            "incomplete TeX run")
    text = subprocess.check_output(["pdftotext","-layout",str(pdf),"-"]).decode()
    pages = [p.strip() for p in text.split("\f") if p.strip()]
    require(len(pages)==23 and min(map(len,pages))>1200, "page count or empty extraction")
    require('??' not in text and 'Rung 7 remains open' in text and
            "References" in pages[-1], "unresolved text")
    require(set(eqs)<=set(re.findall(r'\((\d+\.\d+)\)',text)), "missing equation tags")
    for tag,num,page in results:
        kind = dict(th="Theorem",prop="Proposition",lem="Lemma",cor="Corollary")[tag.split(":")[0]]
        require(f'{kind} {num} (' in pages[page-1], "heading missing "+tag)
    print(log.splitlines()[0].split(' (preloaded')[0])
    print("PASS final TeX pass free of warnings, bad boxes and missing characters")
    print(f"PASS {len(pages)} PDF pages, {len(tags)} results, {len(eqs)} numbered equations")
    print("PDF SHA256",digest(pdf))


if len(sys.argv)!=2:
    raise SystemExit("usage: check.py --package | BUILD_DIRECTORY")
if sys.argv[1]=="--package":
    inventory()
else:
    build(Path(sys.argv[1]))

