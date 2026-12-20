#!/bin/sh
# Serial replay. All paths in the two inventories start at the package root.
set -eu
CDPATH='' cd -P "$(dirname "$0")/.."
export TMPDIR="$PWD" TMP="$PWD" TEMP="$PWD" HOME="$PWD" XDG_CACHE_HOME="$PWD"
export LC_ALL=C TZ=UTC PYTHONDONTWRITEBYTECODE=1
exec python3 -I -B -W error - "$@" <<'PY'
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile


def require(ok, message):
    if not ok:
        raise SystemExit("FAIL " + message)


require(sys.argv[1:] in ([], ["--with-inputs"]), "usage: sh verify/reproduce.sh [--with-inputs]")
PACKAGE = "PACKAGE.sha256"
INPUTS = "verify/INPUTS.sha256"
CONTRACT = "verify/inputs/angle_time/notes/CONTRACT.md"
CONTRACT_HASH = "f31d724937b789deb5df63529ae0b5436f79e3fc815dcb8a41f3671f468f5f45"
TESTS = ("exact", "numerical")
REQUIRED = {
    "STATUS.md", "HANDOFF.md", "paper/main.tex", "paper/main.pdf",
    "verify/reproduce.sh", "verify/AUDIT.md", "milestone.json", INPUTS, CONTRACT,
} | {"diagnostics/" + name + ext for name in TESTS for ext in (".py", ".log")}


def files(directory):
    entries = list(directory.iterdir())
    require(entries, "empty directory " + str(directory))
    for path in entries:
        require(not path.is_symlink(), "symlink " + str(path))
        if path.is_dir():
            yield from files(path)
        else:
            require(path.is_file(), "non-regular entry " + str(path))
            yield path.as_posix()


def read_list(filename):
    rows = {}
    for line in Path(filename).read_bytes().decode("utf-8").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  ([^\x00-\x1f\\]+)", line)
        require(match, "malformed line in " + filename)
        digest, name = match.groups()
        path = Path(name)
        require(not path.is_absolute() and ".." not in path.parts and
                name == path.as_posix() and name not in rows,
                "unsafe or duplicate path " + name)
        rows[name] = digest
    return rows


def inventory():
    seen = set(files(Path(".")))
    require(REQUIRED | {PACKAGE} <= seen, "required files missing")
    package = read_list(PACKAGE)
    diff = set(package) ^ (seen - {PACKAGE})
    require(not diff, "unlisted or missing files " + repr(sorted(diff)))
    for name, digest in package.items():
        require(hashlib.sha256(Path(name).read_bytes()).hexdigest() == digest, "SHA256 " + name)
    inputs = read_list(INPUTS)
    require(inputs == {n: h for n, h in package.items() if n.startswith("verify/inputs/")},
            "input inventory does not equal the archived input subtree")
    require(inputs[CONTRACT] == CONTRACT_HASH, "original contract digest")
    prefix = "verify/inputs/edition1/"
    prior = prefix + PACKAGE
    require(inputs.get(prior) ==
            "43a50b3d180123cd2b09ce8f2008becd8b1638e26bc9ef720f9cc86106881a28",
            "edition 1 manifest digest")
    archived = read_list(prior)
    require(archived == {n[len(prefix):]: h for n, h in inputs.items()
                         if n.startswith(prefix) and n != prior},
            "edition 1 subtree differs from its own manifest")
    for n, h in inputs.items():
        if not n.startswith(prefix):
            require(archived.get(n) == h, "context snapshot drift " + n)
    line = Path(CONTRACT).read_bytes().split(b"\n")[2]
    require(line and line in Path("STATUS.md").read_bytes().split(b"\n"),
            "contract line 3 must appear verbatim in STATUS.md")
    receipt = json.loads(Path("milestone.json").read_bytes())
    require(receipt["unfiled"] is True and receipt["review"]["status"] == "pending",
            "local pending receipt")
    evidence = receipt["evidence"]
    require(isinstance(evidence, list) and evidence, "missing receipt evidence")
    listed = set()
    for row in evidence:
        name = row["path"]
        require(name in package and name not in listed and package[name] == row["sha256"],
                "receipt evidence " + str(name))
        listed.add(name)
    return package, inputs


def run(command, cwd, env):
    result = subprocess.run(command, cwd=cwd, env=env, stdin=subprocess.DEVNULL,
                            capture_output=True)
    if result.returncode:
        sys.stderr.buffer.write((result.stdout + result.stderr)[-4000:])
        raise SystemExit("FAIL " + " ".join(command))
    return result


def environment(scratch):
    # Redirect user caches and generated fonts as well as normal temporary files.
    env = {k: os.environ[k] for k in ("PATH", "TZ", "LC_ALL", "PYTHONDONTWRITEBYTECODE")}
    home = str(scratch.resolve())
    for key in ("HOME", "TMPDIR", "TMP", "TEMP", "XDG_CACHE_HOME"):
        env[key] = home
    for key in ("TEXMFVAR", "TEXMFCONFIG", "TEXMFHOME", "TEXMFCACHE", "VARTEXFONTS"):
        env[key] = str(scratch.resolve() / key)
    env.update(SOURCE_DATE_EPOCH="1797724800", FORCE_SOURCE_DATE="1",
               MKTEXPK="0", MKTEXTFM="0", MKTEXFMT="0",
               OPENBLAS_NUM_THREADS="1", MKL_NUM_THREADS="1", OMP_NUM_THREADS="1")
    return env


def build(folder):
    paper = folder / "paper"
    paper.mkdir(parents=True)
    shutil.copyfile("paper/main.tex", paper / "main.tex")
    env = environment(folder)
    command = ["pdflatex", "-no-shell-escape", "-file-line-error",
               "-interaction=nonstopmode", "-halt-on-error", "main.tex"]
    for turn in (1, 2, 3):
        result = run(command, paper, env)
        if turn == 2:
            second = (paper / "main.aux").read_bytes()
    require(second == (paper / "main.aux").read_bytes(), "unstable references")
    log = (paper / "main.log").read_bytes() + b"\n" + result.stdout + b"\n" + result.stderr
    # TeX Live describes infwarerr as "Providing info/warning/error messages".
    # Only that package description is informational.
    log = log.replace(b"Providing info/warning/error messages", b"package description")
    bad = re.search(rb"(?im)^.*(?:\bwarning\b|overfull|underfull|missing character|"
                    rb"undefined (?:references?|citations?)|^!).*$", log)
    if bad:
        raise SystemExit("FAIL final TeX pass " + bad.group().decode("utf-8", "replace"))
    print("PASS", folder.name, "three passes, stable aux, clean final log", flush=True)
    return paper / "main.pdf"


before = inventory()
print("PASS", len(before[0]), "files including", len(before[1]),
      "archived inputs, verbatim contract and pending receipt", flush=True)
with tempfile.TemporaryDirectory(prefix=".replay-", dir=".") as directory:
    root = Path(directory)
    env = environment(root)
    for name in TESTS:
        base = "diagnostics/" + name
        result = run([sys.executable, "-I", "-B", "-W", "error", base + ".py"], ".", env)
        require(result.stdout and not result.stderr and result.stdout == Path(base + ".log").read_bytes(),
                name + " diagnostics differ from the archived log")
        print("PASS", name, "diagnostics and paired controls", flush=True)
    one = build(root / "first")
    two = build(root / "second")
    for left, right in ((one, two), (one, "paper/main.pdf"), (two, "paper/main.pdf")):
        run(["cmp", str(left), str(right)], ".", env)
    print("PASS cmp on both fresh PDFs and the archived PDF", flush=True)
require(inventory() == before, "inventory changed during replay")
print("PASS offline serial replay. Mathematical review remains pending.")
PY
