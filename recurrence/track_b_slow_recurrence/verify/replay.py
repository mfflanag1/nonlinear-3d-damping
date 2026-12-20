"""Offline replay of this manuscript and the scalar diagnostics."""
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
os.chdir(ROOT)
mode = sys.argv[1:]
assert mode in ([],["--pdf"],["--record"],["--seal"]), "Unknown option"
if not __debug__:
    sys.exit("Assertions required.")
jobs = ("falsify","beats","controls")
sha = Path("PACKAGE.sha256")
record = mode == ["--record"]


def digest(data):
    return sha256(data).hexdigest()


def run(*args):
    p = subprocess.run(args,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    if p.returncode:
        print(p.stdout)
        sys.exit("Failure in "+str(args[0]))
    return p.stdout


def member(filename, data):
    f = Path(filename)
    if record:
        f.write_bytes(data)
    assert f.read_bytes()==data, "Content mismatch in "+filename
    print("MATCH",filename,digest(data))


def manifest():
    files = {Path(p) for p in ("STATUS.md","HANDOFF.md","paper/main.pdf","paper/main.tex",
             "verify/AUDIT.md","verify/replay.py","verify/reproduce.sh","verify/build.log")}
    for j in jobs:
        files.update((Path("verify/"+j+".py"),Path("verify/"+j+".log")))
    receipt = Path("milestone.json")
    if receipt.is_file():
        files.add(receipt)
        for entry in json.loads(receipt.read_text()).get("evidence",[]):
            local = Path(entry["path"].split("/recurrence/track_b_slow_recurrence/")[-1])
            assert local in files and digest(local.read_bytes())==entry["sha256"]
    actual = {p for p in Path(".").rglob("*") if p.is_file() and p!=sha and
              not any(part.startswith(".") for part in p.parts)}
    files.update(actual)
    rows = []
    for p in sorted(files):
        assert p.is_file() and ROOT in p.resolve().parents and not p.is_symlink(), str(p)
        rows.append(digest(p.read_bytes())+"  "+str(p)+"\n")
    entries = "".join(rows)
    if mode == ["--seal"]:
        sha.write_text(entries)
    assert sha.read_text()==entries, "Manifest mismatch."
    print("PASS",len(files),"recorded digests")


if not record:
    manifest()
if mode == ["--seal"]:
    sys.exit(0)
with TemporaryDirectory(dir=ROOT,prefix=".replay-") as scratch:
    d = Path(scratch)
    os.environ.update(TMPDIR=scratch,TMP=scratch,TEMP=scratch,XDG_CACHE_HOME=scratch,
                     TEXMFVAR=str(d/"texvar"), TEXMFCONFIG=str(d/"texconfig"),
                     SOURCE_DATE_EPOCH="1797595200", FORCE_SOURCE_DATE="1")
    if mode != ["--pdf"]:
        for j in jobs:
            output = run(sys.executable,"-I","-B","verify/"+j+".py")
            assert "PASS" in output
            member("verify/"+j+".log",output.encode())
    for _ in range(3):
        run("pdflatex","-no-shell-escape","-interaction=nonstopmode","-halt-on-error",
            "-output-directory="+scratch,"paper/main.tex")
    log = (d/"main.log").read_text()
    issues = re.findall(r"(?im)^.*(?:warning[: ]|overfull|underfull|missing character|undefined references|^!).*$",log)
    assert not issues,issues
    pdf = d/"main.pdf"
    info = run("pdfinfo",pdf)
    n = int(re.search(r"Pages:\s+(\d+)",info)[1])
    body = run("pdftotext",pdf,"-")
    assert "??" not in body and n>=10
    for text in ("Theorem 1.1","Theorem 1.2","References"):
        assert text in body,text
    run("pdftoppm","-scale-to","620","-gray",pdf,d/"raster")
    pages = sorted(d.glob("raster-*.pgm"))
    assert len(pages)==n
    for page in pages:
        pix = page.read_bytes().split(b"\n",3)[3]
        assert sum(x<190 for x in pix)>350,page
    report = run("pdflatex","--version").splitlines()[0]+"\n"
    report += run("pdfinfo","-v").splitlines()[0]+"\n"
    report += "Three passes, shell escape disabled. Final log clean.\n"
    report += str(n)+" pages. Text extraction and grayscale rendering passed.\n"
    report += "PDF SHA256 "+digest(pdf.read_bytes())+"\n"
    print(report,end="")
    member("paper/main.pdf",pdf.read_bytes())
    member("verify/build.log",report.encode())
print("PASS offline build. The diagnostics provide no proof inputs.")
