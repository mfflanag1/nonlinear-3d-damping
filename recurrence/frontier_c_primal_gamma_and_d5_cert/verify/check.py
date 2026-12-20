"""Read-only digest checks, and narrowly scoped removal of our scratch tree."""
from pathlib import Path
from hashlib import sha256
import json
import re
import shutil
import sys

root = Path.cwd().resolve()
task, where, *flags = sys.argv[1:]
work = Path(where).resolve()
if (root != Path(__file__).resolve().parents[1] or work.parent != root
        or not re.fullmatch(r"\.replay\.[a-zA-Z0-9]{8}", work.name)
        or work != Path(where) or flags not in ([], ["--with-inputs"])):
    raise ValueError("unexpected command")
if task == "cleanup":
    shutil.rmtree(work)
    sys.exit(0)

def digest(f):
    return sha256(f.read_bytes()).hexdigest()

def verify(index, external):
    seen = set()
    for line in Path(index).read_text().splitlines():
        h, name = line.split("  ", 1)
        f = Path(name)
        if f in seen or f.is_absolute() or (".." in f.parts) != external or digest(f) != h:
            raise ValueError(name)
        seen.add(f)
    print("PASS", index, len(seen), flush=True)
    return seen

if flags:
    if len(verify("verify/INPUTS.sha256", True)) != 397:
        raise ValueError("input count")
    for leaf in ("f.dat", "cheb84.dat"):
        if digest(Path("native", leaf)) != digest(Path("../frontier_c_d5_sign_and_beyond_bounce/native", leaf)):
            raise ValueError("arc data")
if task == "package":
    actual = {p for p in Path(".").rglob("*") if p.is_file() and
              not p.parts[0].startswith(".") and str(p) != "PACKAGE.sha256"}
    if actual != verify("PACKAGE.sha256", False):
        raise ValueError("inventory mismatch")
    receipt = json.loads(Path("milestone.json").read_text())
    if not receipt["unfiled"] or receipt["review"]["status"] != "pending":
        raise ValueError("receipt status")
    for entry in receipt["evidence"]:
        local = Path(entry["path"]).relative_to(receipt["package_root"])
        if digest(local) != entry["sha256"]:
            raise ValueError(local)
elif task != "inputs":
    raise ValueError(task)
