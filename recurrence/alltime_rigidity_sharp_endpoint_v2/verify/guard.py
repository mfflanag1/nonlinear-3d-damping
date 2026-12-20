"""Check the local package, the original statements, and a fresh TeX build."""
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
# Baselines from the pinned Release 31 v1 TeX and its byte-identical rebuild.
V1_STATEMENTS = "362182e3a3a839bc259087ead3223175680b5a1f047e9bccb08e7d9acad1950c"
V1_EQUATIONS_EXCEPT_EDGE = "2190b3e681c8a98107edb4010781a213f774e30bd5227aff0a66c19ebb74b352"
V1_NUMBERING = "bf9386094be4c2e3e156efb4773e3e0bf29c98644d56c4d2b9c0b1b3038555e2"
V2_EDGE = "cf2d6a2b026b88615d7f301b3bcfce247d4e236e973ce50761c0e152e50f31de"

def require(test, reason):
    if not test:
        raise ValueError(reason)

def digest(strings):
    return sha256("\n".join(strings).encode()).hexdigest()

def blocks(tex, choices):
    pattern = r"\\begin\{("+choices+r")\}.*?\\end\{\1\}"
    return [m.group() for m in re.finditer(pattern, tex, re.S)]

def manuscript():
    tex = (ROOT/"paper/main.tex").read_text(encoding="utf-8")
    statements = blocks(tex,"theorem|proposition|corollary|lemma")
    require(len(statements)==15 and digest(statements)==V1_STATEMENTS, "v1 statement changed")
    equations = blocks(tex,"align|equation")
    original = [b for b in equations if "eq:edgeint" not in b]
    edge = [b for b in equations if "eq:edgeint" in b]
    require(len(original)==29 and digest(original)==V1_EQUATIONS_EXCEPT_EDGE,
            "numbered math changed outside (7.3)")
    require(len(edge)==1 and digest(edge)==V2_EDGE and "w(a,b_e(a)-x)" in edge[0],
            "weighted (7.3) missing or changed")
    required = [
        r"xM_x &=", r"-\int_0^1(1-2s)F(z+sx)", r"xM_z &=",
        r"\partial_v\iota(R\cos t,z)", r"even in signed $R$", r"xM\in C^{2,\beta}",
        r"\frac{319}{315}", "u_c<315/319<1", r"d_e s(a)^{-1/2}",
        r"\cite{ASreview}", r"\cite[Proposition 7]{AS}", r"REVIEW\_ALLTIME\_SHELL.md",
        r"\cite[eqs.~(3.7), (6.8)--(6.14)]{AS}", r"\cite[Section 6.4]{AS}",
        r"\sigma-\lambda<\theta/12", r"\int_0^C x^{k-3}", r"Every $C^2$ cluster point",
        "Christ--Kiselev", "Mollify", "sends null sets to null sets",
        r"integrated Hilbert--Schmidt error", r"2/|z|", r"\cite[Theorem 1.1]{RE}",
    ]
    for term in required:
        require(term in tex,"missing revision or dependency: "+term)
    assertion = next(line for line in tex.splitlines() if line.startswith("For $k>2$ in our range"))
    require(assertion in (ROOT/"STATUS.md").read_text(encoding="utf-8"),
            "Theorem 10 converse wording differs from STATUS.md")
    print("All 15 result statements and all original numbered math except (7.3) match v1.")
    print("Weighted (7.3), revision markers, AS references and identical converse wording verified.")

BAD = re.compile(r"\bwarnings?\b|overfull|underfull|missing character|undefined|"
                 r"multiply defined|^!|(?:latex|package|pdftex).*?\berror\b", re.I)
def diagnostic(line):
    if line.startswith("Package: infwarerr ") and line.endswith("Providing info/warning/error messages (HO)"):
        return False
    return bool(BAD.search(line))

def build(work):
    for bad in ("pdfTeX warning (dest): name{x} has been referenced",
                "LaTeX Warning: Reference undefined", "Overfull \\hbox",
                "Underfull \\vbox", "Missing character: x", "! Undefined control sequence"):
        require(diagnostic(bad), "warning scanner failed a countercheck")
    problems = [s for s in (work/"main.log").read_text().splitlines() if diagnostic(s)]
    require(not problems, "\n".join(problems))
    aux = (work/"main.aux").read_text()
    labels = re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{(\d+)\}",aux)
    require(len(labels)==58 and digest(k+"="+v for k,v,_ in labels)==V1_NUMBERING,
            "compiled numbering differs from v1")
    require(sum(k.startswith("eq:") for k,_,_ in labels)==33, "missing equation")
    require(re.findall(r"\\bibcite\{([^}]+)\}\{(\d+)\}",aux) ==
            [(k,str(i)) for i,k in enumerate(["AS","P3","RE","GK","ASreview"],1)],
            "bibliography changed")
    text = (work/"main.txt").read_text(encoding="utf-8")
    require("??" not in text and "\ufffd" not in text, "unresolved PDF text")
    pages = [p for p in text.split("\f") if p.strip()]
    require(len(pages)==23 and min(len(p.strip()) for p in pages)>800,"unexpected pagination")
    for k,v,n in labels:
        if k.startswith("eq:"):
            require("("+v+")" in pages[int(n)-1],"equation missing from PDF: "+v)
    require((work/"main.pdf").read_bytes()==(ROOT/"paper/main.pdf").read_bytes(),
            "PDF bytes differ. See the pinned toolchain in verify/AUDIT.md.")
    print("58 matching labels including 33 equations. 23 pages, 0 warnings or bad boxes, byte-identical PDF.")

def package():
    entries = {}
    for row in (ROOT/"PACKAGE.sha256").read_text().splitlines():
        checksum,name = row.split("  ",1)
        require(name not in entries and re.fullmatch("[0-9a-f]{64}",checksum),"invalid manifest line")
        entries[name] = checksum
    files = set()
    for p in ROOT.rglob("*"):
        require(not p.is_symlink(), "unexpected symlink")
        if p.is_file() and p != ROOT/"PACKAGE.sha256":
            files.add(p.relative_to(ROOT).as_posix())
    require(files==entries.keys(),"manifest inventory difference "+str(files ^ entries.keys()))
    for name,expected in entries.items():
        require(sha256((ROOT/name).read_bytes()).hexdigest()==expected,"digest changed: "+name)
    data = json.loads((ROOT/"milestone.json").read_text(encoding="utf-8"))
    require("unfiled local proposal" in data["note"].lower() and data["review"]["status"]=="pending",
            "unexpected review or filing status")
    # Evidence can be checked in a copy without opening any recorded absolute path.
    recorded = Path(data["patch"]["main_manuscript_path"]).parents[1]
    require(recorded.name=="alltime_rigidity_sharp_endpoint_v2","wrong evidence location")
    refs = {Path(e["path"]).relative_to(recorded).as_posix():e["sha256"] for e in data["evidence"]}
    require(refs=={k:v for k,v in entries.items() if k!="milestone.json"},"evidence mismatch")
    print(f"Verified all {len(files)} manifest entries and the local receipt.")

if __name__ == "__main__":
    if sys.argv[1:]==["package"]:
        package()
    elif len(sys.argv)==3 and sys.argv[1]=="build":
        manuscript()
        build(Path(sys.argv[2]))
    else:
        raise SystemExit("usage: guard.py package | build WORK")
