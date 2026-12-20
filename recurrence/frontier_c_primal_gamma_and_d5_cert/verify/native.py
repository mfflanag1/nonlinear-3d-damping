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
    import shutil
    import time
    run = Path(sys.argv[1]).resolve()
    require(ROOT == Path(__file__).resolve().parents[1] and run.parent == ROOT, "scratch location")
    require(sys.argv[2:] in ([], ["--higher"]), "usage")
    cc = ["cc", "-std=c11", "-O3", "-Wall", "-Wextra", "-Werror", "-Wno-unused-function",
          "-ftrapv", "-fno-modules", "-fno-fast-math", "-I/opt/homebrew/include",
          "-L/opt/homebrew/lib"]
    def build(folder, name, bits):
        path = run / name
        subprocess.run(cc + [f"-DBITS={bits}", "-o", path, folder/"main.c",
                             folder/"arc/sign.c", "-lflint"], check=True)
        return path
    log = Path("verify/caps.log").read_bytes()
    first = None
    for bits in ([128, 192] if sys.argv[2:] else [128]):
        path = build(Path("native"), f"primal{bits}", bits)
        symbols = subprocess.check_output(["nm", "-u", path]).decode()
        links = subprocess.check_output(["otool", "-L", path]).decode()
        n, libs = inspect_imports(symbols, links)
        print(f"{bits} bits. Checked {n} direct imports with nm -u, {libs} with otool -L. Zero direct libm.", flush=True)
        start = time.monotonic()
        data = subprocess.check_output([path])
        require(data == log, f"cap disagreement at {bits} bits")
        print(f"Passed {bits} bits in {time.monotonic()-start:.1f} s", flush=True)
        if first is None:
            print(data.decode("ascii"), end="", flush=True)
            first = data
        else:
            require(data == first, "precision mismatch")
            print("Identical cap bytes at both precisions.", flush=True)
    # Compile separate negative controls, narrowing the driver to the tested kernel.
    local = run/"negative"
    shutil.copytree("native", local)
    prefix = (local/"main.c").read_text().split("int main(")[0]
    drivers = {
        "tail": "setup();readfields();curve_init();tail_test();transfer();finish();",
        "arc": "return signed_arc();",
        "fit": "setup();readfields();curve_init();profiles();params(3);fit();residual(9);limits(3);clearfit();finish();"
    }
    for group, driver in drivers.items():
        (local/"main.c").write_text(prefix+"int main(void){"+driver+"}\n")
        def mutate(file, old, new, expected):
            src = local/file
            original = src.read_text()
            require(original.count(old)==1, "ambiguous control")
            src.write_text(original.replace(old, new))
            trial = subprocess.run([build(local, "test", 128)], capture_output=True)
            src.write_text(original)
            require(trial.returncode == 2 and b"Rejected " in trial.stderr and
                    expected.encode() in trial.stderr, f"bad negative control {old}, {trial.stderr!r}")
            print(f"Rejected {group}, {old} -> {new} (exit 2)", flush=True)
        subprocess.run([build(local, "test", 128)], stdout=subprocess.DEVNULL, check=True)
        if group == "tail":
            mutate("thresholds.h", 'd("3.751")', 'd("7.502")', "proj.h")
            mutate("main.c", 'c=d(".22")', 'c=d(".12")', 'd(".300")')
        elif group == "arc":
            mutate("arc/sign.c", "plus(v.re,v.bare)", "minus(v.re,v.bare)", "arb_gt(v,dec(a))")
            mutate("arc/sign.c", 'eps=dec(".35")', 'eps=dec(".40")', "arb_gt(v,dec(a))")
        else:
            mutate("pencil.h", "g[i][NCOL-1]=q;", "g[i][NCOL-1]=neg(q);", "proj.h")
            mutate("pencil.h", "scale(3,times(h,terms[3]))", "scale(2,times(h,terms[3]))", "proj.h")
if __name__ == "__main__":
    main()
