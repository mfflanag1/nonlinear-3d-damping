"""Damage temporary copies of the certificates under the replay root."""

from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copyfile
import sys
from check_sums import verify
from dipole_control import exercise


def corrupt(folder, k, filename, line, column, delta, expected):
    with TemporaryDirectory(dir=folder) as tmp:
        p = Path(tmp) / folder.name
        p.mkdir()
        for original in folder.glob(f"*{k}.*"):
            if original.suffix in {".tsv", ".txt"}:
                copyfile(original, p / original.name)
        f = p / f"{filename}{k}.txt"
        rows = f.read_text().splitlines()
        fields = list(map(int, rows[line].split()))
        fields[column] = delta if filename == "rc" else fields[column] + delta
        rows[line] = " ".join(map(str, fields))
        f.write_text("\n".join(rows) + "\n")
        try:
            verify(p, k)
        except ArithmeticError as e:
            if expected not in str(e):
                raise
            print("REJECT", folder.name, k, filename, line, column, fields[column], expected)
        else:
            raise ArithmeticError("defective certificate accepted")


def run(root):
    exercise()
    for prec in [160, 224]:
        folder = Path(root) / str(prec)
        for k in [150, 200]:
            for count in (1, 256):
                corrupt(folder, k, "rc", 1, 1, count, "trace")
            corrupt(folder, k, "signed", 2, 0, 1, "gap")
            corrupt(folder, k, "kinetic", 2, 2, 1 << 39, "strict upper")
            corrupt(folder, k, "far", 3, 1, 1, "coarea")
            corrupt(folder, k, "inf", 5, 5, 1 << 38, "infinite test")


if __name__ == "__main__":
    run(sys.argv[1])
