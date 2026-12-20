"""Two independent fresh TeX builds, deterministic algebra and radial diagnostics.
Run using a Python with NumPy and ReportLab. No network or repository interface.
"""
import hashlib
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
PAPER = HERE.parent / "paper"

def run(args, cwd=HERE):
    proc = subprocess.run(args, cwd=cwd, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, check=False)
    if proc.returncode:
        sys.stderr.buffer.write(proc.stdout)
        raise SystemExit(proc.returncode)
    return proc.stdout

def require(cond, message):
    if not cond:
        raise SystemExit(message)

def digest(blob):
    return hashlib.sha256(blob).hexdigest()

def build():
    with TemporaryDirectory(dir=HERE) as scratch:
        base = Path(scratch)
        for file in PAPER.glob("*.tex"):
            shutil.copyfile(file, base / file.name)
        run([sys.executable, "-I", "-B", str(HERE/"diagram.py"), "energy.pdf"], base)
        snapshots = []
        for _ in range(3):
            run(["pdflatex", "-no-shell-escape", "-interaction=nonstopmode",
                 "-halt-on-error", "main.tex"], base)
            snapshots.append([(base/n).read_bytes() for n in
                              ("main.pdf","main.aux","main.out")])
        log = (base/"main.log").read_text(errors="replace")
        require(not re.search("Warning|Overfull|Underfull|Missing character|^!", log, re.M),
                "unclean final log")
        require(snapshots[-2]==snapshots[-1], "unstable PDF or references")
        raw = run(["pdftotext","-layout","main.pdf","-"],base).decode()
        pages = [p for p in raw.split("\f") if p.strip()]
        require(len(pages)==15 and all(len(p)>1000 for p in pages),"pagination")
        require("??" not in raw and all(f"Theorem {letter}" in raw for letter in "ABCD"),
                "missing theorem or reference")
        require(all(f"({i})" in raw for i in range(1,16)), "missing equation")
        require("We have proved neither" in raw and "screened launch" in pages[-1],
                "scope statement missing")
        return snapshots[-1][0]

def main():
    for script in ("identities.py","radial_check.py"):
        print(run([sys.executable,"-B","-I",script]).decode().rstrip())
    first, second = build(), build()
    require(first==second, "fresh builds differ")
    stored=(PAPER/"main.pdf").read_bytes()
    require(first==stored, "stored PDF differs from replay")
    print("Two clean three-pass builds agree with the stored PDF. Pages = 15.")
    print("PDF SHA256",digest(stored))
    print("These checks do not certify the analytic proofs.")

if __name__=="__main__":
    main()
