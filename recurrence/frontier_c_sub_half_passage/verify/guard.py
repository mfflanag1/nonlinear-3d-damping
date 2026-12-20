"""Check a local packet and clean up files in a private replay directory."""
from pathlib import Path
import hashlib
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
FILES = set("""
STATUS.md HANDOFF.md milestone.json
paper/main.tex paper/main.pdf
verify/INPUTS.sha256 verify/AUDIT.md verify/identities.py verify/falsify.py
verify/identities.log verify/falsify.log verify/reproduce.sh verify/build.sh
verify/guard.py verify/build.log
""".split())


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def digest_map(path):
    seen = {}
    for line in path.read_text().splitlines():
        item = re.fullmatch(r"([a-f0-9]{64})  (.+)", line)
        require(item, f"Invalid hash record in {path}")
        name = item[2]
        require(name not in seen, f"Duplicate digest for {name}")
        seen[name] = item[1]
    return seen


def package():
    paths = list(ROOT.rglob("*"))
    require(all(not p.is_symlink() for p in paths), "Package symlink")
    require({str(p.relative_to(ROOT)) for p in paths} ==
            FILES | {"PACKAGE.sha256", "paper", "verify"}, "Unexpected inventory")
    data = digest_map(ROOT/"PACKAGE.sha256")
    require(set(data) == FILES, "Incomplete manifest")
    for name, value in data.items():
        f = ROOT/name
        require(f.is_file() and sha(f) == value, f"Changed artifact {name}")
    note = json.loads((ROOT/"milestone.json").read_text())
    require(note["unfiled"] and note["review"]["status"] == "pending",
            "Local receipt status changed")
    original = Path(note["patch"]["main_manuscript_path"]).parents[1]
    require(original.name == "frontier_c_sub_half_passage" and len(note["evidence"]) == 14,
            "Expected Shot 9 evidence paths")
    bound = {str(Path(x["path"]).relative_to(original)): x["sha256"] for x in note["evidence"]}
    require(bound == {name: value for name, value in data.items() if name != "milestone.json"},
            "Receipt and package disagree")
    for name, total in [("identities", 230), ("falsify", 70)]:
        lines = (ROOT/f"verify/{name}.log").read_text().splitlines()
        require(len(lines) == total + 1 and len(set(lines)) == total + 1, "Diagnostic count")
        require(all(s.startswith("PASS ") for s in lines[:-1]), "Missing paired check")
    print(f"Verified {len(data)} artifacts, local receipt and full inventory.")


def inputs():
    data = digest_map(ROOT/"verify/INPUTS.sha256")
    require(len(data) == 21, "Unexpected source count")
    for name, value in data.items():
        p = (ROOT/name).resolve()
        require(p.is_relative_to(ROOT.parent) and not p.is_relative_to(ROOT), "Bad source path")
        require(p.is_file() and sha(p) == value, f"Changed read-only source {name}")
    source = (ROOT/"paper/main.tex").read_text()
    base=(ROOT.parent/"frontier_c_complete_cubic_echo_v2/paper/main.tex").read_text()
    for a,b in [
        (r"\section{A positive comparison potential}",r"\section{Why a limiting action law"),
        (r"\section{Why a limiting action law",r"\section{The signed term"),
        ("For a spatial input $g$ the angular coefficient",r"For the extra gain in \eqref{dual}"),
        (r"\subsection{Discarding the high spatial frequencies}",r"\subsection{Transport relative"),
        (r"\begin{lemma}[Regularity in the labels]", "In the rest of the argument"),
        ("Here the time support permits sampling", "Restoring at most"),
        (r"\begin{proposition}[Twist can disappear",r"\begin{theorem}[A curve"),
        (r"\appendix",r"\end{document}")]:
        start = base.index(a)
        require(base[start:base.index(b,start)].strip() in source, f"Changed foundation {a}")
    print("Matched eight common proof passages against Shot 8 v2.")
    print(f"Matched {len(data)} read-only inputs.")


def build(work):
    require(work.parent == ROOT and work.name.startswith((".replay.", ".work")), "Bad output path")
    log = (work/"main.log").read_text()
    aux = (work/"main.aux").read_text()
    txt = (work/"main.txt").read_text()
    info = (work/"info").read_text()
    tex = (ROOT/"paper/main.tex").read_text()
    require(not re.search(r"(?i)(?:^|\s)warning(?:\s|:|$)|overfull|underfull|missing character|undefined references|^!", log, re.M), "TeX issue")
    require("??" not in txt and "\ufffd" not in txt, "Unresolved extracted text")
    require(re.search(r"^Pages:\s+35\s*$", info, re.M) and txt.count("\f") == 35,
            "Unexpected page count")
    results = re.findall(r"\\begin\{(theorem|lemma|proposition|corollary)\}.*?\\label\{([^}]+)\}", tex)
    require(len(results) == 19 and aux.count("{theorem.") == 19, "Result count")
    for i, (kind, label) in enumerate(results, 1):
        require(f"{kind.title()} {i} (" in txt and
                r"\newlabel{" + label + "}{{" + str(i) + "}{" in aux, f"Missing result {i}")
    eq = re.findall(r"\\newlabel\{([^}]+)\}\{\{([A0-9]+\.\d+)\}.*?\{equation\.", aux)
    require(len(eq) == len(set(eq)) == 64, "Equation count")
    # Ordered local theorem kinds and label names, plus every (equation label, number).
    mapping = json.dumps([results, eq], separators=(",", ":")).encode()
    require(hashlib.sha256(mapping).hexdigest() ==
            "9adcfe6a32f90e739e0551f7f4b6e9cc261b75325d2e75b5679c19ad89dc6b0f",
            "Result order or equation numbering differs from the ledger")
    print("Matched the Shot 9 result and equation maps.")
    for label, nr in eq:
        require("("+nr+")" in txt, f"Missing equation {label}")
    require(r"T=\int_0^1 Q^{-1/2}\frac{\dd u}{\sqrt{u(1-u)}}" in tex, "Radial period")
    require(len(set(nr for label,nr in eq))==len(eq),"Duplicated equation number")
    for label,nr in eq:
        row = next(line for line in aux.splitlines() if line.startswith(r"\newlabel{"+label+"}"))
        require("{equation."+nr+"}" in row, "Number and anchor mismatch")
    for needle in [r"(1+X|r-r'|/\nu)^{-2}", r"\nu^{p+3/2}X^{-1/2}",
                   r"\pa_\zeta F_\lambda",r"\sum_{\nu\le1}\nu^{1/2}",
                   r"\operatorname{dist}_r",r"\sqrt{A e_L/u}",r"D^{-1/6}",
                   r"(1,1,4)", r"(3/2,3,0)",r"\ell_R^{-4}", r"\ell_R^3",
                   r"\mathfrak L(Q^{-5/2})",r"\tfrac53 p Q^{-3/2}",
                   r"\nu\gtrsim X^{-1}", r"\mathcal H(P_1)\cap\mathcal H(P_2)",
                   r"\one_{R_c<r}",r"h_0^3+h_1^{3/2}",r"\tfrac32\pa_l",
                   r"\rho^M+\rho/K+K^{-2}", "Rung 7 remains open",
                   "The pulses are imposed externally"]:
        require(needle in tex, f"Missing proof or qualification {needle}")
    require(not re.search(r"\\(?:cite|input|include|includegraphics|bibliography)\b", tex),
            "Unexpected document dependency")
    require((work/"main.pdf").read_bytes() == (ROOT/"paper/main.pdf").read_bytes(),
            "PDF byte mismatch")
    print("35 pages, 19 results, 64 labeled equations, 0 final warnings or box issues.")
    print(f"Byte-identical PDF {sha(work/'main.pdf')}")


def cleanup(work):
    require(work.parent == ROOT and re.fullmatch(r"\.replay\.[A-Za-z0-9]{8}", work.name)
            and work.is_dir() and not work.is_symlink(), "Bad scratch path")
    for path in sorted(work.rglob("*"), key=lambda x: -len(x.parts)):
        require(not path.is_symlink(), "Unexpected scratch symlink")
        if path.is_file():
            path.unlink()
        elif path.is_dir():
            path.rmdir()
    work.rmdir()


if __name__ == "__main__":
    require(Path.cwd() == ROOT, "Run from package root")
    if sys.argv[1:] == ["package"]:
        package()
    elif sys.argv[1:] == ["inputs"]:
        inputs()
    elif len(sys.argv) == 3 and sys.argv[1] == "build":
        build(Path(sys.argv[2]).resolve())
    elif len(sys.argv) == 3 and sys.argv[1] == "cleanup":
        cleanup(Path(sys.argv[2]))
    else:
        raise SystemExit("Unknown mode")

