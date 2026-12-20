#!/bin/sh
# Serial verification in a fresh directory. No downloads.
set -eu
umask 077
ulimit -c 0
cd "$(dirname "$0")/.."
case "$#/$*" in
    1/--with-inputs|2/"--with-inputs --fresh-traces") ;;
    *) echo "usage: sh verify/reproduce.sh --with-inputs [--fresh-traces]" >&2; exit 2;;
esac
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 OMP_THREAD_LIMIT=1 BLIS_NUM_THREADS=1
run=$(mktemp -d "$PWD/.replay.XXXXXXXX")
trap 'rm -r "$run"' EXIT
trap 'exit 2' HUP INT TERM
export HOME="$run" TMPDIR="$run" CLANG_MODULE_CACHE_PATH="$run/modules" XDG_CACHE_HOME="$run/cache"
mkdir "$run/160" "$run/224"
py=${PYTHON:-python}
cc=${CC:-cc}
prefix=${FLINT_PREFIX:-/opt/homebrew}
R=../radial_embedded_exclusion
D=../dipole_embedded_exclusion_v2
Q=../quadrupole_embedded_exclusion
H=../high_degree_cutoff_sharpening
shasum -a 256 -c PACKAGE.sha256 > "$run/package"
shasum -a 256 -c verify/INPUTS.sha256 > "$run/inputs"
echo "PASS package and external hashes"
"$py" -IB verify/check.py
"$cc" -std=c11 -Wall -Wextra -Werror -O2 -fno-fast-math -ffp-contract=off \
    -I"$prefix/include" src/*.c -L"$prefix/lib" -lflint -o "$run/coverage"
nm -u "$run/coverage" > "$run/imports.txt"
otool -L "$run/coverage" > "$run/otool"
tail -n +2 "$run/otool" > "$run/libraries.txt"
"$py" -IB verify/imports.py "$run/imports.txt" "$run/libraries.txt"
cmp "$run/imports.txt" results/imports.txt
cmp "$run/libraries.txt" results/libraries.txt
"$py" -IB verify/tables.py "$run" > "$run/tables.log"
cmp "$run/tables.log" results/tables.log
if test "$#" -eq 2; then
    "$py" -IB verify/native.py "$run" "$run/native"
fi
"$py" -IB verify/check_native.py "$run"
for bits in 160 224; do
    for star in 150 200; do
        for stem in radial slopes; do
            name=$stem$star.txt
            xz -T1 -dc "$H/verify/ledger/$bits/$name.xz" > "$run/$bits/$name"
        done
        cp "$H/verify/ledger/$bits/summary$star.txt" "$run/$bits/"
    done
done
"$run/coverage" "$run" "$run/strips.tsv" > "$run/coverage.log"
cmp "$run/coverage.log" results/coverage.log
cmp "$run/strips.tsv" results/strips.tsv
tail -1 "$run/coverage.log"
for n in 1 2 3 4 5 6 7 8 9 10 11 12 13 14; do
    rc=0
    "$run/coverage" "$run" --plant "$n" > "$run/tmp" 2>>"$run/plants.log" || rc=$?
    if test "$rc" -ne 1; then echo "FAIL control $n exit $rc" >&2; exit 2; fi
done
cmp "$run/plants.log" results/plants.log
echo "PASS 14/14 planted gaps rejected for the specified reason"
"$py" -IB verify/mutations.py "$run" "$prefix" > "$run/mutations.log"
cmp "$run/mutations.log" results/mutations.log
tail -1 "$run/mutations.log"
"$py" -IB "$R/verify/check_sums.py" "$R/verify/logs" > "$run/integers.log"
for pkg in "$D" "$Q"; do
    "$py" -IB "$pkg/verify/check_sums.py" "$pkg/verify/logs/160" "$pkg/verify/logs/224" >> "$run/integers.log"
done
"$py" -IB "$H/verify/check_sums.py" "$run/160" "$run/224" >> "$run/integers.log"
cmp "$run/integers.log" results/integers.log
echo "PASS all four CAP integer checks"
"$py" -IB -W error verify/report.py "$run/report.pdf"
cmp "$run/report.pdf" COVERAGE_REPORT.pdf
shasum -a 256 -c PACKAGE.sha256 > "$run/package.after"
shasum -a 256 -c verify/INPUTS.sha256 > "$run/inputs.after"
cmp "$run/package" "$run/package.after"
cmp "$run/inputs" "$run/inputs.after"
echo "PASS identical coverage report and clean serial offline replay"
