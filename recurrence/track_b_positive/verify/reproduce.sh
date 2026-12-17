#!/bin/sh
# Run from any directory. All transient files live under this packet.
set -eu
cd "$(dirname "$0")/.."
export PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export SOURCE_DATE_EPOCH=1797508800 FORCE_SOURCE_DATE=1
py="${TRACK_PYTHON:-/Users/maxf/miniforge3/bin/python3}"
if ! command -v "$py" >/dev/null 2>&1; then py=python3; fi
"$py" -B -W error - <<'PY'
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

root = Path.cwd()
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def integrity():
    seen = set()
    for line in (root / "PACKAGE.sha256").read_text().splitlines():
        digest, rel = line.split("  ", 1)
        path = root / rel
        if rel in seen or path.resolve().parent not in [root, root/"paper", root/"verify"]:
            raise SystemExit("Invalid member " + rel)
        if sha(path) != digest:
            raise SystemExit("Mismatch in " + rel)
        seen.add(rel)
    required = {"STATUS.md","HANDOFF.md","paper/main.tex","paper/main.pdf","milestone.json",
                "verify/reproduce.sh","verify/AUDIT.md","verify/REPLAY.log","verify/requirements.txt"}
    for name in ("orbits","impulse","identities"):
        required.update({"verify/"+name+".py","verify/"+name+".log"})
    if seen != required:
        raise SystemExit("Missing or unexpected package members")
    receipt=json.loads((root / "milestone.json").read_text())
    for item in receipt["evidence"]:
        rel=item["path"].split("/track_b_positive/")[-1]
        if rel not in seen or sha(root/rel)!=item["sha256"]:
            raise SystemExit("Evidence mismatch in "+rel)
    if receipt["review"]["status"] != "pending":
        raise SystemExit("Expected unreviewed research packet")
    print("PASS manifest and local receipt")

integrity()
with tempfile.TemporaryDirectory(dir=root, prefix=".replay-") as scratch:
    build=Path(scratch)
    os.environ["TMPDIR"]=scratch
    def run(*args):
        return subprocess.check_output(args,cwd=build)
    for name in ("identities","orbits","impulse"):
        out=run(sys.executable,"-B","-W","error",root/"verify"/(name+".py"))
        if out != (root/"verify"/(name+".log")).read_bytes():
            sys.stdout.buffer.write(out)
            raise SystemExit("Diagnostic output mismatch for "+name)
        if b"REJECT" not in out or b"PASS" not in out:
            raise SystemExit("Missing negative or positive controls")
        print("PASS byte-exact "+name+" with negative controls")
    shipped=root/"paper"/"main.pdf"
    shutil.copyfile(root/"paper"/"main.tex",build/"main.tex")
    for _ in range(3):
        try:
            run("pdflatex","-halt-on-error","-no-shell-escape","-interaction=nonstopmode","main.tex")
        except subprocess.CalledProcessError as exc:
            sys.stdout.buffer.write(exc.output[-3000:])
            raise
    log=(build/"main.log").read_text(errors="replace")
    bad=re.compile(r"(^|\s)warning([ :]|$)|Overfull|Underfull|Missing character|undefined references|^!",re.I)
    issues=[line for line in log.splitlines() if bad.search(line)]
    if issues:
        raise SystemExit("\n".join(issues))
    rebuilt=build/"main.pdf"
    if run("pdftotext","-layout",rebuilt,"-") != run("pdftotext","-layout",shipped,"-"):
        raise SystemExit("PDF text mismatch")
    for tag,doc in [("new",rebuilt),("delivered",shipped)]:
        run("pdftoppm","-scale-to","680","-png",doc,tag)
    views=lambda tag: [sha(path) for path in sorted(build.glob(tag+"-*.png"))]
    if not (len(views("new"))==15 and views("new")==views("delivered")):
        raise SystemExit("PDF rendering mismatch")
    print("PASS clean final TeX pass, 15 pages, identical PDF text and page renders")
integrity()
print("PASS Track B Positive local replay")
PY
