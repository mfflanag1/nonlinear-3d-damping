"""Build and audit the standalone sign implication. Run from the package root."""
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
    require({"arb_mul", "arb_hypgeom_legendre_p_ui_root",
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

    caps = (ROOT / "results/sign.log").read_bytes()
    prefix = Path(env.get("FLINT_PREFIX", "/opt/homebrew")).resolve()
    previous = None
    for bits in ([128, 192] if sys.argv[2:] else [128]):
        path = work / f"sign-{bits}"
        command("cc", "-std=c11", "-O3", "-Wall", "-Wextra", "-Werror", "-Wno-unused-function",
                "-ftrapv", "-fno-modules", "-fno-fast-math", f"-DBITS={bits}",
                f"-I{prefix / 'include'}", f"-L{prefix / 'lib'}", "-o", str(path),
                "native/sign.c", "-lflint")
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
        if previous is None:
            print(data.decode("ascii"), end="", flush=True)
        else:
            require(data == previous, "precision disagreement")
            print("128-bit and 192-bit outward interval logs are byte-identical.", flush=True)
        previous = data


if __name__ == "__main__":
    main()
