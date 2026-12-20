"""Fail closed on changed labels, TeX diagnostics, bad PDF extraction or stale evidence."""
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
import sys


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def build(directory):
    tex = Path("paper/main.tex").read_text()
    log = (directory/"main.log").read_text()
    aux = (directory/"main.aux").read_text()
    pdf = directory/"main.pdf"
    errors = [line for line in log.splitlines()
              if re.search(r"Warning:|Overfull|Underfull|Missing character|^!|"
                           r"undefined references|multiply defined|pdfTeX warning|"
                           r"Fatal error|LaTeX Error|Rerun to get", line, flags=re.I)]
    require(not errors, "\n".join(errors))
    labels = re.findall(r"\\label\{([^}]+)\}", tex)
    compiled = re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]+)\}\{(\d+)\}", aux)
    require(len(labels) == len(set(labels)), "repeated source label")
    require(labels == [tag for tag, _, _ in compiled], "compiled labels differ")
    for ref in re.findall(r"\\(?:eq)?ref\{([^}]+)\}", tex):
        require(ref in labels, "unknown reference " + ref)
    results = [(name, number, page) for name, number, page in compiled
               if not name.startswith("eq:")]
    result_keys = ("lem:gap prop:stable th:escape lem:flow lem:prefix th:pulse th:box "
                   "lem:trace th:wave lem:res lem:rearrange lem:project lem:contact "
                   "lem:response lem:direction th:contact cor:arc").split()
    result_pages = (2, 3, 4, 5, 7, 8, 9, 10, 11, 14, 16, 17, 20, 21, 23, 23, 24)
    expected = [(key, str(i+1), str(result_pages[i])) for i, key in enumerate(result_keys)]
    require(results == expected, "result numbers or page map changed")
    equations = [num for name, num, _ in compiled if name.startswith("eq:")]
    by_section = (4, 7, 7, 5, 6, 9, 9, 9, 6)
    require(equations == ["%d.%d" % (s, i) for s, n in enumerate(by_section, 1)
                          for i in range(1, n+1)], "equation numbers changed")
    require(re.search(r"Output written on .*?main\.pdf\s*\(25 pages,", log, re.S),
            "unexpected page count or incomplete run")
    body = subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"]).decode()
    pages = [s.strip() for s in body.split("\f") if s.strip()]
    require(len(pages) == 25 and all(len(p)>500 for p in pages), "empty page")
    require("??" not in body and "Rung 7 remains open" in body, "check PDF text")
    found = Counter(re.findall(r"\((\d+\.\d+)\)", body))
    require(set(equations) <= set(found), "unreadable equation tags")
    for key, num, page in results:
        title = {"th": "Theorem", "lem": "Lemma", "prop": "Proposition",
                 "cor": "Corollary"}[key.split(":")[0]]
        require(title+" "+num+" (" in pages[int(page)-1], "missing result " + key)
    print(log.splitlines()[0].split(" (preloaded")[0])
    print("Final pass clean. No warnings, bad boxes, missing characters or unresolved references.")
    print("PDF text OK. %d pages, %d numbered results and %d numbered equations."
          % (len(pages), len(results), len(equations)))
    print("PDF SHA256", digest(pdf))


def package():
    root = Path.cwd()
    receipt = json.loads(Path("milestone.json").read_text())
    require(receipt["unfiled"] and receipt["review"]["status"] == "pending",
            "receipt must be unfiled and pending")
    exact = set()
    for row in receipt["evidence"]:
        parts = Path(row["path"]).parts
        name = "frontier_c_selfconsistent_poisson_and_wall3"
        require(name in parts, "evidence outside packet")
        local = Path(*parts[parts.index(name)+1:])
        require((root/local).resolve().is_relative_to(root), "evidence escapes packet")
        require(digest(local) == row["sha256"], "receipt mismatch " + str(local))
        exact.add(local.as_posix())
    require({"paper/main.pdf", "paper/main.tex", "STATUS.md", "HANDOFF.md",
             "verify/AUDIT.md", "verify/INPUTS.sha256"} <= exact, "incomplete receipt")
    for md in ["STATUS.md", "HANDOFF.md", "verify/AUDIT.md"]:
        doc = Path(md)
        require("Rung 7" in doc.read_text() and "OPEN" in doc.read_text(), md)
        for path in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", doc.read_text()):
            if not path.startswith("http"):
                target = (doc.parent/path).resolve()
                if target.is_relative_to(root):
                    require(target.is_file(), "broken internal link " + path)
    require(len(Path("verify/INPUTS.sha256").read_text().splitlines()) == 5, "input count")
    print("Local evidence and unfiled pending receipt OK.")


if __name__ == "__main__":
    if sys.argv[1:] == ["--package"]:
        package()
    elif len(sys.argv) == 2:
        build(Path(sys.argv[1]))
    else:
        raise SystemExit("check.py BUILD_DIRECTORY | --package")
