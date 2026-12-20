"""Offline serial replay. All temporary output stays under the package."""
from pathlib import Path
import hashlib,json,os,re,subprocess,sys,tempfile

root = Path.cwd()
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def manifest(directory,name):
    paths = list(directory.rglob("*"))
    if any(p.is_symlink() or not (p.is_dir() or p.is_file()) for p in paths):
        raise SystemExit("nonregular entry")
    files = sorted(p for p in paths if p.is_file() and p != name)
    expected = "".join(f"{digest(p)}  {p}\n" for p in files)
    if not files or name.read_bytes() != expected.encode():
        raise SystemExit(f"closed inventory mismatch in {name}")
    print(name,len(files),"files OK",flush=True)

if sys.argv[1:] not in ([],["--with-inputs"]):
    raise SystemExit("usage: verify/reproduce.sh [--with-inputs]")
manifest(Path("."),Path("PACKAGE.sha256"))
if sys.argv[1:]:
    manifest(Path("verify/inputs"),Path("verify/INPUTS.sha256"))
    contract = Path("verify/inputs/CONTRACT.md").read_text().splitlines()[2]
    assert contract in Path("STATUS.md").read_text().splitlines()
receipt = json.loads(Path("milestone.json").read_text())
assert receipt["unfiled"] is True and receipt["review"]["status"] == "pending"
for item in receipt["evidence"]:
    assert digest(Path(item["path"])) == item["sha256"]
import flint
assert flint.__version__ == "0.9.0"
python = [sys.executable,"-I","-B","-W","error"]
for script in sorted(Path("diagnostics").glob("*.py")):
    subprocess.run(python+[str(script)],check=True)

# Only the named rejection counts. Mutations live in child memory.
for file,old,new,error in [
    ("index2","C**4*P.A(C)<9","C**4*P.A(C)<1","ArithmeticError: stellar bounds"),
    ("index2","direct != bulk-trace","direct != bulk","ArithmeticError: ("),
    ("index150","assert cost(F(99,100),F(1),F(2)) < 0",
     "assert cost(F(99,100),F(1),F(2)) > 0","AssertionError"),
    ("index150","F(75,32)","F(2,1)","AssertionError")]:
    path = Path("diagnostics",file+".py")
    src = path.read_text()
    assert src.count(old)==1
    code = "__file__="+repr(str(path.resolve()))+"\n"+src.replace(old,new)
    result = subprocess.run(python+["-c",code],capture_output=True,text=True)
    assert result.returncode == 1 and result.stderr.splitlines()[-1].startswith(error), result.stderr
    print("expected failure:",new,flush=True)

with tempfile.TemporaryDirectory(dir=root) as tmp:
    copies = []
    for run in ("first","second"):
        out = Path(tmp,run)
        out.mkdir()
        (out/"main.tex").write_bytes(Path("paper/main.tex").read_bytes())
        env = dict(os.environ,TMPDIR=str(out),TEXMFOUTPUT=str(out),
                   TEXMFVAR=str(out/"var"),TEXMFCONFIG=str(out/"config"),
                   TEXMFHOME=str(out/"home"),SOURCE_DATE_EPOCH="1700000000")
        for step in range(3):
            subprocess.run(["pdflatex","-no-shell-escape","-interaction=nonstopmode",
                            "-halt-on-error","main.tex"],cwd=out,env=env,check=True,
                            stdout=subprocess.DEVNULL)
            log = (out/"main.log").read_text(errors="replace")
            problems = re.findall(r"^.*(?:Warning|Underfull|Overfull|Missing character).*$",log,re.M|re.I)
            if problems:
                raise SystemExit(problems)
        copies.append((out/"main.pdf").read_bytes())
        print(run,"three clean passes",digest(out/"main.pdf"),flush=True)
    assert copies[0] == copies[1] == Path("paper/main.pdf").read_bytes()
manifest(Path("."),Path("PACKAGE.sha256"))
print("PASS. Spectral premise (R) remains an input.")
