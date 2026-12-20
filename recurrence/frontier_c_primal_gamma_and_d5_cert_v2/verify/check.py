"""Verify the closed evidence sets. Only cleanup writes, within a replay tree."""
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


def manifest(index, external):
    seen = {}
    for line in Path(index).read_text().splitlines():
        h, name = line.split("  ", 1)
        f = Path(name)
        if (not re.fullmatch("[0-9a-f]{64}", h) or f in seen or f.is_absolute()
                or str(f) != name or not f.parts or f.parts.count("..") != int(external)
                or external and f.parts[0] != ".."):
            raise ValueError(name)
        seen[f] = h
    return seen


def verify(index, external):
    entries = manifest(index, external)
    for f, h in entries.items():
        if f.is_symlink() or digest(f) != h:
            raise ValueError(f)
    print("PASS", index, len(entries), flush=True)
    return entries


if flags:
    old = Path("../frontier_c_primal_gamma_and_d5_cert")
    report = Path("../independent_audit_primal_gamma_d5_gemini_20261219/REVIEW_PRIMAL_GAMMA_D5.md")
    inputs = verify("verify/INPUTS.sha256", True)
    inherited = manifest(old/"verify/INPUTS.sha256", True)
    parent = {old/f: h for f, h in manifest(old/"PACKAGE.sha256", False).items()}
    expected = {**inherited, **parent, old/"PACKAGE.sha256": digest(old/"PACKAGE.sha256"),
                report: digest(report)}
    if len(inherited) != 397 or len(inputs) != 432 or inputs != expected:
        raise ValueError("input closure")
    for leaf in ("f.dat", "cheb84.dat"):
        arc = Path("../frontier_c_d5_sign_and_beyond_bounce/native", leaf)
        if Path("native", leaf).read_bytes() != arc.read_bytes():
            raise ValueError("arc data")
    original = (old/"verify/caps.log").read_bytes().splitlines()
    current = Path("verify/caps.log").read_bytes().splitlines()
    if [s for s in original if s.startswith(b"Computed ")] != [s for s in current if s.startswith(b"Computed ")]:
        raise ValueError("changed outward endpoints")
    line = Path("../angle_time/notes/CONTRACT.md").read_bytes().splitlines()[2]
    status = Path("STATUS.md").read_bytes().splitlines()
    if not line or status.count(line) != 1 or b"Rung 7 remains OPEN" not in b"\n".join(status):
        raise ValueError("campaign scope")
    print("PASS input closure, 16B file bytes, v1 outward endpoints and campaign contract", flush=True)
if task == "package":
    files = {p for p in Path(".").rglob("*") if (p.is_file() or p.is_symlink())
             and p.parts[0] != work.name and str(p) != "PACKAGE.sha256"}
    package = verify("PACKAGE.sha256", False)
    if files != set(package):
        raise ValueError(f"inventory mismatch {files ^ set(package)}")
    receipt = json.loads(Path("milestone.json").read_text())
    if receipt["unfiled"] is not True or receipt["review"]["status"] != "pending":
        raise ValueError("receipt status")
    evidence = {}
    for entry in receipt["evidence"]:
        local = Path(entry["path"]).relative_to(receipt["package_root"])
        if local in evidence or local not in package or entry["sha256"] != package[local]:
            raise ValueError(local)
        evidence[local] = entry["sha256"]
    if set(evidence) != files - {Path("milestone.json")}:
        raise ValueError("receipt closure")
    print("PASS unfiled local receipt, pending review,", len(evidence), "evidence hashes", flush=True)
elif task != "inputs":
    raise ValueError(task)
