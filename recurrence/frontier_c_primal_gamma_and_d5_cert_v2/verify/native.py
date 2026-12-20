"""Build and audit the standalone sign implication. Run from the package root."""
from pathlib import Path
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
    exact_controls(run)
    controls(run, build)
    log = Path("verify/caps.log").read_bytes()
    first = None
    for bits in ([128, 192] if sys.argv[2:] else [128]):
        path = build(Path("native"), f"primal{bits}", bits)
        symbols = subprocess.check_output(["nm", "-u", path]).decode()
        links = subprocess.check_output(["otool", "-L", path]).decode()
        n, libs = inspect_imports(symbols, links)
        print(f"{bits} bits. Checked {n} direct imports with nm -u, {libs} with otool -L. Zero direct libm.", flush=True)
        start = time.monotonic()
        parts = []
        with subprocess.Popen([path], stdout=subprocess.PIPE) as process:
            for line in process.stdout:
                parts.append(line)
                if first is None:
                    print(line.decode("ascii"), end="", flush=True)
            require(process.wait() == 0, f"native rejection at {bits} bits")
        data = b"".join(parts)
        require(data == log, f"cap disagreement at {bits} bits")
        print(f"Passed {bits} bits in {time.monotonic()-start:.1f} s", flush=True)
        if first is None:
            first = data
        else:
            require(data == first, "precision mismatch")
            print("Identical cap bytes at both precisions.", flush=True)


def controls(run, build):
    """Run unmodified short drivers first. A wrong assertion or a crash fails."""
    import shutil
    local = run/"negative"
    shutil.copytree("native", local)
    prefix = (local/"main.c").read_text().split("int main(")[0]
    single = "flint_set_num_threads(1);CHECK(flint_get_num_threads()==1);"
    drivers = {
        "tail": "setup();readfields();curve_init();tail_test();transfer();finish();",
        "arc": "CHECK(signed_arc()==0);",
        "fit": "setup();readfields();curve_init();profiles();params(3);fit();residual(9);limits(3);clearfit();finish();",
        "guards": """
    setup();readfields();profiles();field_tests();
    eval(seeds,NSRC,add_error(one,d("1e-20")));
    B sum=integer(0);
    CHECK(tail_bin(sum,add_error(zero,d(".01")),one));
    CHECK(arb_gt(upper(sum),d(".09")));
    arb_zero(sum);tail_excess(sum,add_error(d(".2339"),d(".01")),one);
    CHECK(arb_gt(upper(sum),d(".4")));
    finish();
"""
    }
    for group, driver in drivers.items():
        (local/"main.c").write_text(prefix+"int main(void){"+single+driver+
                                    "CHECK(flint_get_num_threads()==1);"+single+"return 0;}\n")

        def mutate(file, old, new, expected, output=None):
            src = local/file
            original = src.read_text()
            require(original.count(old) == 1, f"ambiguous control {old}")
            try:
                src.write_text(original.replace(old, new))
                trial = subprocess.run([build(local, "test", 128)], capture_output=True)
            finally:
                src.write_text(original)
            require(trial.returncode == 2 and trial.stderr.startswith(b"Rejected ") and
                    expected.encode() in trial.stderr and
                    (output is None or trial.stdout.startswith(output.encode())),
                    f"bad negative control {old}, {trial.stderr!r}, {trial.stdout!r}")
            print(f"Rejected {group}, {old} -> {new} (exit 2)", flush=True)

        subprocess.run([build(local, "test", 128)], stdout=subprocess.DEVNULL, check=True)
        if group == "tail":
            mutate("thresholds.h", 'd("3.751")', 'd("7.502")', "proj.h", "73 ")
            mutate("main.c", 'c=d(".22")', 'c=d(".12")', 'd(".300")')
        elif group == "arc":
            mutate("arc/sign.c", "plus(v.re,v.bare)", "minus(v.re,v.bare)", "arb_gt(v,dec(a))")
            mutate("arc/sign.c", 'eps=dec(".35")', 'eps=dec(".40")', "arb_gt(v,dec(a))")
        elif group == "fit":
            mutate("pencil.h", "g[i][NCOL-1]=q;", "g[i][NCOL-1]=neg(q);", "proj.h", "6e-14 ")
            mutate("pencil.h", "scale(3,times(h,terms[3]))", "scale(2,times(h,terms[3]))",
                   "proj.h", "6e-14 ")
            mutate("thresholds.h", 'd(".545")', 'd(".1")', 'mx[28]')
        else:
            mutate("jets.h", 'd("150")', 'd("1.87")', 'arb_lt(bound,d("1.87"))')
            mutate("main.c", 'add_error(one,d("1e-20"))', 'add_error(one,d("1e-4"))',
                   'arb_lt(v,d("1e-17"))')
            mutate("thresholds.h", "arb_is_nonpositive(x)", "!arb_is_positive(x)", "tail_bin(sum")
            mutate("thresholds.h", '!arb_le(y,d(".2339"))', 'arb_gt(y,d(".2339"))',
                   'arb_gt(upper(sum),d(".4"))')
            mutate("proj.h", "collar_check();", 'addto(Yc[0],d("1e-8"));collar_check();', '1.1e-10')
            # Perturb Q with a multiple of x-1 to isolate its slope.
            for delta in ('addto(Qc[1],d("1e-5"));addto(Qc[0],d("-1e-5"));',
                          'addto(Dc[1],d("1e-4"));'):
                mutate("proj.h", "collar_check();", delta+"collar_check();",
                       "arb_lt(absb(plus(slope,ref[i])),tol)")


def exact_controls(run):
    altered = run/"exact_mutant.py"
    for script, old, new, reason in [
        ("support", "range(43880)", "range(43879)", "incomplete grid"),
        ("support", "(150000000*a + b)*d", "(150000000*a)*d", "depth padding"),
        ("support", '(".22", "12", "2.8")', '(".22", "12", "2.7")', "momentum for level 220/1000"),
        ("transfers", "factor = 488", "factor = 165", "frozen period"),
        ("transfers", 'Q("2.36e-7")', 'Q("2.35e-7")', "higher residue"),
    ]:
        source = Path("verify", script+".py").read_text()
        require(source.count(old) == 1, f"ambiguous control {old}")
        altered.write_text(source.replace(old, new))
        trial = subprocess.run([sys.executable, "-IB", "-W", "error", altered], capture_output=True)
        expected = "Rejected " + script.rstrip("s") + " " + reason
        require(trial.returncode == 2 and trial.stderr.startswith(expected.encode()),
                f"bad exact control {old}, {trial.stderr!r}")
        print(f"Rejected {script}, {old} -> {new} (exit 2)", flush=True)


if __name__ == "__main__":
    main()
