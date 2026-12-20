"""Build and audit the edge enclosure. Adapted from 16B. Run from the package root."""
from fractions import Fraction as F
from pathlib import Path
import os
import re
import subprocess
import sys

ROOT = Path.cwd().resolve()
ALLOW = set("""chkstk_darwin stack_chk_guard stack_chk_fail stderrp stdoutp
divti3 udivti3 exit fclose fflush fopen fprintf fscanf printf putchar puts
setbuf strcmp memset memcpy memmove bzero""".split())


def require(value, message):
    if not value:
        raise RuntimeError(message)


def inspect_imports(symbols, links):
    names = {line.split()[-1].lstrip("_") for line in symbols.splitlines() if line.strip()}
    require({"arb_mul", "arb_atanh", "arb_sin_pi", "fmpz_poly_derivative",
             "flint_get_num_threads", "flint_set_num_threads"} <= names, "missing Arb/FLINT calls")
    bad = {n for n in names if n not in ALLOW and
           not n.startswith(("flint_", "arb_", "arf_", "fmpz_", "mpfr_", "gmp"))}
    require(not bad, f"unexpected direct imports {bad}")
    libs = [line.strip().split()[0].rsplit("/", 1)[-1]
            for line in links.splitlines()[1:] if line.strip()]
    require(len(libs) == 2 and "libSystem.B.dylib" in libs and
            any(re.fullmatch(r"libflint(?:\.\d+)*\.dylib", lib) for lib in libs),
            f"unexpected direct libraries {libs}")
    return len(names), libs


def rational_checks():
    """Independent exact fixtures for the turn and cell formulas."""
    a, b, t = F(1, 7), F(7, 5), F(2, 3)
    s = a + (b - a) * t
    def w(r):
        return r**2 - r**3 / 10 + r**4 / 100

    def wp(r):
        return 2*r - 3*r**2/10 + r**3/25

    def sec(x, y):
        return (w(y) - w(x))/(y-x)

    def left(x, y):
        return (sec(x, y) - wp(x))/(y-x)

    def right(x, y):
        return (wp(y) - sec(x, y))/(y-x)

    q = (sec(s, b)-sec(a, s))/(b-a)
    q_middle = (left(s, b)-right(a, s))/(b-a)
    qa = (q-left(a, s))/(b-a) + (1-t)*q_middle
    qb = (right(s, b)-q)/(b-a) + t*q_middle
    def grad(x):
        return -F(1, 10) + (a+b+s+x)/100
    require(qa == grad(a)+(1-t)*grad(s) and qb == grad(b)+t*grad(s),
            "moving middle-node derivatives")
    require(qb != (right(s, b)-q)/(b-a), "omitted-node control")
    lo, hi = left(a, b), right(a, b)
    require((-lo/2)*(a*hi)-(-hi/2)*(b*lo) == (b-a)*lo*hi/2, "turn determinant")

    # Degree-two mass matrix, checked independently by exact Simpson.
    for i in (2, 111, 1363):
        delta = F(1, 256)
        u, v, m, p = F(2, 5), -F(3, 7), F(11, 9), F(5, 3)
        def cell(z):
            return m*(u*(1-z)+v*z-delta*(i+z)*p)**2
        simpson = delta*(cell(0)+4*cell(F(1, 2))+cell(1))/6
        assembly = m*delta/3 * (u*u+u*v+v*v - delta*p*((3*i+1)*u+(3*i+2)*v)
                                 + delta**2*p*p*(3*i*i+3*i+1))
        require(simpson == assembly, "radial nodal and border factors")
        require(simpson != assembly - m*delta*u*v/3, "off-diagonal control")
    print("PASS independent rational turn and radial moment checks; "
          "omitted-node and off-diagonal controls rejected.", flush=True)


def main():
    require(ROOT == Path(__file__).resolve().parents[1], "run in package root")
    require(len(sys.argv) >= 2 and sys.argv[2:] in ([], ["--higher"]),
            "usage: python3 -I -B native/check.py package-scratch [--higher]")
    work = Path(sys.argv[1]).resolve()
    require(work != ROOT and work.is_relative_to(ROOT) and work.is_dir(),
            "supply a package-local scratch directory")
    env = os.environ.copy()
    for key in ("HOME", "TMP", "TEMP", "TMPDIR", "XDG_CACHE_HOME", "CLANG_MODULE_CACHE_PATH"):
        env[key] = str(work)
    for key in ("OMP_NUM_THREADS", "OMP_THREAD_LIMIT", "OPENBLAS_NUM_THREADS",
                "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS", "MKL_NUM_THREADS"):
        env[key] = "1"

    def command(*args):
        return subprocess.run(args, check=True, env=env, stdout=subprocess.PIPE).stdout

    caps = (ROOT / "native/edge.log").read_bytes()
    rational_checks()
    previous = None
    for bits in ([128, 192] if sys.argv[2:] else [128]):
        path = work / f"edge-{bits}"
        command("cc", "-std=c11", "-O3", "-Wall", "-Wextra", "-Werror", "-Wno-unused-function",
                "-ftrapv", "-fno-modules", "-fno-fast-math", f"-DBITS={bits}",
                "-I/opt/homebrew/include", "-L/opt/homebrew/lib", "-o", str(path),
                "native/edge.c", "-lflint")
        symbols = command("nm", "-u", str(path)).decode()
        links = command("otool", "-L", str(path)).decode()
        n, libs = inspect_imports(symbols, links)
        for altered in ((symbols + "\n_sin\n", links),
                        (symbols, links + "\n\t/usr/lib/libm.dylib\n")):
            try:
                inspect_imports(*altered)
            except RuntimeError:
                continue
            raise RuntimeError("symbol or library control escaped inspection")
        print(f"{bits} bits, nm -u checked {n} imports, otool -L found {libs}, "
              "zero direct libm symbols or libraries.", flush=True)
        data = command(str(path))
        require(data == caps, f"native threshold disagreement at {bits} bits")
        for flag, failure, evidence in (
            ("--tight-profile", b"fmpz_sgn(row)", b""),
            ("--excess-slope", b"excess>=0", b"counterexample at squared turns (2,20.75)"),
            ("--tight-index", b"count==MOM+1", b"negative pivots=5"),
        ):
            result = subprocess.run([str(path), flag], env=env, capture_output=True)
            require(result.returncode == 2 and failure in result.stderr
                    and evidence in result.stdout, f"bad rejection of {flag} at {bits}")
            print(f"REJECT {flag} at {bits} bits at the required check", flush=True)
        if previous is None:
            print(data.decode("ascii"), end="", flush=True)
        else:
            require(data == previous, "precision disagreement")
            print("128-bit and 192-bit outward interval logs are byte-identical.", flush=True)
        previous = data


if __name__ == "__main__":
    main()
