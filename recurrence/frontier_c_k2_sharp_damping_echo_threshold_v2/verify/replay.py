"""Serial offline verifier. Rebuilds only inside this package."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
TEX = "main echo".split()
EXPECTED = set("""
HANDOFF.md STATUS.md milestone.json
paper/main.pdf diagnostics/exact.py diagnostics/numeric.py
verify/build.sh verify/replay.py verify/reproduce.sh verify/AUDIT.md
verify/INPUTS.sha256 verify/exact.log verify/numeric.log verify/build.log
""".split()) | {"paper/" + f + ".tex" for f in TEX}
PINS = set("""../angle_time/notes/CONTRACT.md
../frontier_c_echo_cancellation_vs_cascade/HANDOFF.md
../frontier_c_echo_cancellation_vs_cascade/STATUS.md
../frontier_c_echo_cancellation_vs_cascade/paper/closure.tex
../frontier_c_echo_cancellation_vs_cascade/paper/echo.tex
../frontier_c_echo_cancellation_vs_cascade/paper/main.tex
../frontier_c_echo_cancellation_vs_cascade/paper/short.tex
../frontier_c_gemini_gevrey_echo_barrier_k2/HANDOFF.md
../frontier_c_gemini_gevrey_echo_barrier_k2/STATUS.md
../frontier_c_gemini_gevrey_echo_barrier_k2/paper/edge.tex
../frontier_c_gemini_gevrey_echo_barrier_k2/paper/horizons.tex
../frontier_c_gemini_gevrey_echo_barrier_k2/paper/interior.tex
../frontier_c_gemini_gevrey_echo_barrier_k2/paper/main.tex
../frontier_c_modulated_well_global_damping/HANDOFF.md
../frontier_c_modulated_well_global_damping/STATUS.md
../frontier_c_modulated_well_global_damping/paper/main.tex
../frontier_c_modulated_well_global_damping/paper/packet.tex
../frontier_c_nonradial_3d_damping_k2/HANDOFF.md
../frontier_c_nonradial_3d_damping_k2/STATUS.md
../frontier_c_nonradial_3d_damping_k2/paper/causal.tex
../frontier_c_nonradial_3d_damping_k2/paper/cubic.tex
../frontier_c_nonradial_3d_damping_k2/paper/echo.tex
../frontier_c_nonradial_3d_damping_k2/paper/forward.tex
../frontier_c_nonradial_3d_damping_k2/paper/launch.tex
../frontier_c_nonradial_3d_damping_k2/paper/main.tex
../frontier_c_nonradial_3d_damping_k2/paper/radius.tex
../frontier_c_nonradial_3d_damping_k2/paper/trace.tex
../frontier_c_nonradial_3d_echo_and_modulation/HANDOFF.md
../frontier_c_nonradial_3d_echo_and_modulation/STATUS.md
../frontier_c_nonradial_3d_echo_and_modulation/paper/cascade.tex
../frontier_c_nonradial_3d_echo_and_modulation/paper/general.tex
../frontier_c_nonradial_3d_echo_and_modulation/paper/jeans.tex
../frontier_c_nonradial_3d_echo_and_modulation/paper/long.tex
../frontier_c_nonradial_3d_echo_and_modulation/paper/main.tex
../frontier_c_nonradial_3d_echo_and_modulation/paper/moving.tex
../frontier_c_nonradial_3d_echo_and_modulation/paper/rough.tex
../frontier_c_nonradial_3d_echo_and_modulation/paper/slices.tex
../frontier_c_nonradial_3d_echo_and_modulation/paper/strongerr.tex
../frontier_c_spherical_cutoff_damping/HANDOFF.md
../frontier_c_spherical_cutoff_damping/STATUS.md
../frontier_c_spherical_cutoff_damping/paper/closure.tex
../frontier_c_spherical_cutoff_damping/paper/current.tex
../frontier_c_spherical_cutoff_damping/paper/lag.tex
../frontier_c_spherical_cutoff_damping/paper/main.tex
../frontier_c_spherical_cutoff_damping/paper/precision.tex
../frontier_c_spherical_cutoff_damping/paper/result.tex
../frontier_c_spherical_cutoff_damping/paper/tube.tex""".splitlines())
CONTRACT = "../angle_time/notes/CONTRACT.md"


def require(ok, label):
    if not ok:
        raise ValueError(label)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse(data, keys):
    rows = {}
    require(data.endswith("\n"), "missing manifest newline")
    for line in data.splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (\S+)", line)
        require(match, "malformed manifest")
        digest, name = match.groups()
        require(name in keys and name not in rows, "unknown or duplicate path " + name)
        rows[name] = digest
    require(set(rows) == keys, f"missing entries {keys - set(rows)}")
    require(list(rows) == sorted(keys), "manifest order")
    return rows


def check_manifest(name, keys, verify_contents=True):
    rows = parse((ROOT / name).read_text(encoding="ascii"), keys)
    if verify_contents:
        for item, value in rows.items():
            path = ROOT / item
            require(path.is_file() and not path.is_symlink(), item)
            require(sha(path) == value, "SHA-256 mismatch " + item)
    return rows


def closed():
    files, dirs = set(), set()
    for path in ROOT.rglob("*"):
        require(not path.is_symlink(), "link " + str(path))
        name = path.relative_to(ROOT).as_posix()
        if path.is_dir():
            dirs.add(name)
        else:
            require(path.is_file(), name)
            files.add(name)
    require(dirs == {"diagnostics", "verify", "paper"}, f"unexpected directories {dirs}")
    require(files == EXPECTED | {"PACKAGE.sha256"}, f"inventory mismatch {files ^ (EXPECTED | {'PACKAGE.sha256'})}")
    return check_manifest("PACKAGE.sha256", EXPECTED)


def internal_controls():
    sample = "0"*64 + "  good\n"
    for data in (sample * 2, sample.replace("good", "../stray"), "", sample.replace("0", "X")):
        try:
            parse(data, {"good"})
        except ValueError:
            continue
        raise ValueError("malformed manifest passed")


def receipt(rows):
    obj = json.loads((ROOT / "milestone.json").read_text(encoding="utf-8"))
    require(obj["unfiled"] is True and obj["review"] == {"status": "pending"}
            and obj["base_revision"] == 0 and not obj.get("add_to_publication_queue")
            and obj["lane_id"] == "astrophysics-nonlinear-3d-damping", "receipt scope")
    patch = obj["patch"]
    require(patch["main_manuscript_path"] == "paper/main.pdf", "receipt manuscript")
    require([s["path"] for s in patch["sources"]] ==
            ["paper/main.pdf", "STATUS.md", "verify/AUDIT.md"], "receipt sources")
    # Compare literal paths to the closed, package-relative manifest. No rebasing.
    expected = {k: v for k, v in rows.items() if k != "milestone.json"}
    evidence = obj["evidence"]
    require(len(evidence) == len(expected) and
            {e["path"]: e["sha256"] for e in evidence} == expected, "receipt evidence")


def raster(stage):
    env = dict(os.environ, HOME=str(stage), TMPDIR=str(stage), XDG_CACHE_HOME=str(stage))
    subprocess.run(["pdftoppm", "-scale-to", "640", "-gray", str(stage/"main.pdf"),
                    str(stage/"page")], env=env, check=True)
    body = " ".join((stage/"text").read_text(encoding="utf-8").split())
    require("Rung 7 remains open" in body, "missing scope in PDF")
    pages = sorted(stage.glob("page-*.pgm"))
    info = (stage/"info").read_text(encoding="ascii")
    count = int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))
    require(len(pages) == count and count > 1, "page count")
    for page in pages:
        header, dimensions, white, pixels = page.read_bytes().split(b"\n", 3)
        width, height = map(int, dimensions.split())
        require(header == b"P5" and white == b"255" and len(pixels) == width*height, "raster")
        ink = [k for k, pixel in enumerate(pixels) if pixel < 200]
        require(len(ink) > 700, "empty page " + page.name)
        left = min(k % width for k in ink)
        right = max(k % width for k in ink)
        require(left > 20 and width-right > 20 and ink[0]//width > 15
                and height-ink[-1]//width > 15, "page margins " + page.name)
    return count


def rebuild():
    records = []
    with tempfile.TemporaryDirectory(dir=ROOT, prefix=".replay-") as tmp:
        for label in ("one", "two"):
            stage = Path(tmp)/label
            stage.mkdir()
            proc = subprocess.run(["sh", "verify/build.sh", str(stage)],
                                  cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            require(proc.returncode == 0, proc.stdout.decode(errors="replace"))
            require((stage/"main.pdf").read_bytes() == (ROOT/"paper/main.pdf").read_bytes(),
                    label + " is not byte-identical to paper/main.pdf")
            count = raster(stage)
            records.append(proc.stdout.decode("ascii") + f"PASS {count} rendered pages and margins\n")
    require(records[0] == records[1], "build log mismatch between rebuilds")
    message = records[0] + "PASS two fresh serial builds identical to distributed PDF\n"
    message += "SHA256 " + sha(ROOT/"paper/main.pdf") + "  paper/main.pdf\n"
    require(message.encode() == (ROOT/"verify/build.log").read_bytes(), "build log mismatch")
    print(message, end="")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--with-inputs", action="store_true")
    args = parser.parse_args()
    require(__debug__, "assertions are required")
    require(Path.cwd().resolve() == ROOT, "working directory")
    internal_controls()
    rows = closed()
    receipt(rows)
    print(f"PASS closed inventory of {len(rows)} files plus manifest, evidence and malformed-input controls")
    check_manifest("verify/INPUTS.sha256", PINS, args.with_inputs)
    if args.with_inputs:
        line = (ROOT/CONTRACT).read_text(encoding="utf-8").splitlines()[2]
        for name in ("STATUS.md", "HANDOFF.md"):
            require((ROOT/name).read_text(encoding="utf-8").splitlines().count(line) == 1, "contract in " + name)
        print(f"PASS {len(PINS)} pinned read-only inputs and verbatim contract")
    for test in ("exact", "numeric"):
        proc = subprocess.run([sys.executable, "-I", "-B", "-W", "error",
                               "diagnostics/" + test + ".py"], cwd=ROOT,
                              capture_output=True, check=True)
        require(not proc.stderr and proc.stdout == (ROOT/"verify"/(test+".log")).read_bytes(),
                "diagnostic log " + test)
        print(proc.stdout.decode("ascii"), end="")
    rebuild()
    require(closed() == rows, "package changed during replay")
    check_manifest("verify/INPUTS.sha256", PINS, args.with_inputs)
    print("PASS serial offline replay. Mathematical review remains pending.")


if __name__ == "__main__":
    main()
