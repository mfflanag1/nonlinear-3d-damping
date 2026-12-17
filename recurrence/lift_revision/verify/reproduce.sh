#!/bin/sh
# Run from the root of a fresh extraction.
set -eu
export PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
base=$PWD
py=${SINGLE_ORBIT_PYTHON:-/Users/maxf/miniforge3/bin/python3}
root="$base/../work/lift_revision"
mkdir -p "$root"
scratch=$(mktemp -d "$root/rebuild.XXXXXXXX")
export TMPDIR="$scratch"

check_pins() {
    nice -n 10 shasum -a 256 -c PACKAGE.sha256 >/dev/null
    nice -n 10 shasum -a 256 -c verify/SHA256SUMS >/dev/null
}
check_pins
mkdir -p "$scratch/reverse/folds"
cp folds/main.tex "$scratch/reverse/folds/"
(
    cd "$scratch/reverse"
    nice -n 10 patch -s -R -f -F 0 -p1 < "$base/folds/from-audit.diff"
    echo '2c998844850ade2a56a50db5348f2dbcbe200f188867154d783cf617da9b6869  folds/main.tex' | nice -n 10 shasum -a 256 -c -
    nice -n 10 "$py" -I -B -W error "$base/verify/statements.py" folds/main.tex "$base/folds/main.tex"
    nice -n 10 patch -s -f -F 0 -p1 < "$base/folds/from-audit.diff"
    cmp folds/main.tex "$base/folds/main.tex"
)
for test_name in lifts stellar orbits tilt calibration winding monodromy; do
    nice -n 10 "$py" -B -W error "verify/$test_name.py" > "$scratch/$test_name.log"
    cmp "$scratch/$test_name.log" "verify/$test_name.log"
    echo "verified $test_name"
done
for paper in folds visits; do
    mkdir "$scratch/$paper"
    cp "$paper/main.tex" "$scratch/$paper/"
    (
        cd "$scratch/$paper"
        for pass in 1 2 3; do
            nice -n 10 pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode main.tex >build.log
        done
        if grep -iE '(^|[[:space:]])warning([[:space:]:]|$)|Overfull|Underfull|Missing character|undefined references' main.log
        then exit 1; fi
        grep 'Output written' main.log
        nice -n 10 pdftotext -layout main.pdf built.txt
        nice -n 10 pdftotext -layout "$base/$paper/main.pdf" supplied.txt
        cmp built.txt supplied.txt
    )
done
check_pins
echo 'PASS pins, two-way patch, statements, seven byte-exact diagnostic logs and two warning-free PDF text matches'
