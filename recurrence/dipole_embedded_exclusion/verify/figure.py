"""Emit a plot of the verified upper endpoints. No proof step uses this plot."""

from math import log
from pathlib import Path
import sys


def load_rows(root, key):
    name = f"cells{key}.tsv"
    body = (root / "160" / name).read_bytes()
    if body != (root / "224" / name).read_bytes():
        raise ArithmeticError("plot input mismatch")
    rows = []
    last = 0
    for line in body.decode("ascii").splitlines():
        left, right, tag, choice, endpoint = line.split()
        a, b, v = map(int, (left, right, endpoint))
        if a != last or b <= a or not 0 < v < 2**36:
            raise ArithmeticError("bad cell")
        rows.append((a / 2048, b / 2048, v / 2**36))
        last = b
    if last != 24 * 2048:
        raise ArithmeticError("incomplete cover")
    return rows


def xp(w, side):
    if side == 0:
        return 77 * w * 16 / 9
    return 84 + 65 * log(w * 16 / 9) / log(24 * 16 / 9)


def yp(u):
    return (u - 0.2) * 38


def point(x, y):
    return f"({x:.4f},{y:.4f})"


def panel(key, color, y, root):
    rows = load_rows(root, key)
    print(r"\begin{scope}[yshift=" + str(y) + "mm]")
    for v in (0.2, 0.4, 0.6, 0.8, 1):
        print(r"\node[left] at " + point(-0.6, yp(v)) + f" {{{v:.1f}}};")
    for side, x1, x2, ticks in (
        (0, 0, 77, [(0, "0"), (.125, "1/8"), (.25, "1/4"), (.375, "3/8"),
                    (.5, "1/2"), (.5625, "9/16")]),
        (1, 84, 149, [(.5625, "9/16"), (1, "1"), (2, "2"), (4, "4"),
                      (8, "8"), (16, "16"), (24, "24")]),
    ):
        for v in (0.2, 0.4, 0.6, 0.8, 1):
            style = "limit,dashed" if v == 1 else "black!16"
            print(r"\draw[" + style + "] " + point(x1, yp(v)) +
                  " -- " + point(x2, yp(v)) + ";")
        for w, label in ticks:
            u = xp(w, side)
            print(r"\draw[black!42] " + point(u, 0) + " -- " + point(u, -0.65) + ";")
            if y == 0:
                align = "below"
                if side == 0 and w == .5625:
                    align = "below left,xshift=2.4mm"
                if side == 1 and w == .5625:
                    align = "below right,xshift=-2.4mm"
                print(r"\node[" + align + "] at " + point(u, -0.6) +
                      r" {$" + label + "$};")
        switches = ([250 / 2048, 288 / 1024] if key == 150 else
                    [180 / 2048, 168 / 1024]) if side == 0 else [2]
        for s in switches:
            print(r"\draw[black!45,densely dotted] " + point(xp(s, side), 0) +
                  " -- " + point(xp(s, side), yp(1)) + ";")
        print(r"\draw[" + color + ",line width=.65pt,line join=round]")
        sep = ""
        for a, b, v in rows:
            if (a >= .5625) != bool(side):
                continue
            print(sep + point(xp(a, side), yp(v)) + " -- " + point(xp(b, side), yp(v)))
            sep = " -- "
        print(";")
    star = "3/2" if key == 150 else "2"
    print(r"\node[right," + color + r",font=\small\bfseries] at (1,4) {$k=" + star + "$};")
    print(r"\end{scope}")


if __name__ == "__main__":
    directory = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("verify/logs")
    print(r"% Generated offline from the two matching integer ledgers by verify/figure.py.")
    print(r"\begin{tikzpicture}[x=1mm,y=1mm,font=\footnotesize]")
    print(r"\definecolor{limit}{HTML}{AD4436}\definecolor{blue}{HTML}{264D93}")
    panel(150, "ink", 36, directory)
    panel(200, "blue", 0, directory)
    print(r"\node at (38.5,-8.5) {Frequency $\omega$ on a linear scale};")
    print(r"\node at (116.5,-8.5) {Frequency $\omega$ on a logarithmic scale};")
    print(r"\end{tikzpicture}")
