"""Summarize archived diagnostic logs. This script is separate from the interval proof."""

from pathlib import Path
from math import isfinite
import sys


def require(c, reason):
    if not c:
        raise ValueError(reason)


def summarize(folder, prefix, key):
    src = folder / f"{prefix}{key}.log"
    lines = src.read_text().splitlines()
    require(lines[2].startswith(f"FP parameters {key} "), "parameters")
    require(lines[4].startswith("omega marker raw_rows "), "format")
    rows = [s.split() for s in lines[5:-1]]
    require(lines[-1].split()[:3] == ["SUMMARY", str(key), str(len(rows))], "incomplete scan")
    require(len(rows) == (960 if key == 150 else 1106) - 8 * (prefix == "initial"), "size")
    require(float(rows[0][0]) == 0 and float(rows[-1][0]) == 24, "range")
    require(all(len(r)==10 and all(isfinite(float(x)) for x in r[2:]) for r in rows), "finite columns")
    print(prefix, key, len(rows), "cases", *lines[2].split()[3:8])
    start = 0.12 if key == 150 else 0.086
    win = [r for r in rows if float(r[0]) >= start]
    require(min(float(r[0]) for r in win) == start, "missing left endpoint")
    for group, active in [("positive", rows[1:]), ("window", win)]:
        for column, select in [(4,max), (5,min), (5,max), (8,max)]:
            item = select(active, key=lambda r: float(r[column]))
            print(group, len(active), select.__name__, lines[4].split()[column], item[column], "at", item[0])
    targets = ["pole", "circle", "orth", "onset", "center"]
    if prefix != "initial":
        targets.append("continuous")
    for label in targets:
        probe = [r for r in rows if r[1] == label]
        require(len(probe)==8,"marker count")
        r = probe[2]
        print(label, r[0], "centered", r[4], "full", r[5], "scalar", r[8])
    return [r for r in rows if r[1] != "continuous"]


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv)>1 else Path("verify/logs")
    for k in [150, 200]:
        original = summarize(target, "initial", k)
        expanded = summarize(target, "scan", k)
        require(original == expanded, "original probes differ")
        summarize(target, "refined", k)
