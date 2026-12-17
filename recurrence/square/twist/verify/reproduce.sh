#!/bin/sh
# Run from recurrence/square/twist. Each build gets a new directory.
set -eu
export PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
base=$PWD
mkdir -p ../../work/square/twist
scratch=$(mktemp -d "$base/../../work/square/twist/check.XXXXXXXX")
export TMPDIR="$scratch"
py=/Users/maxf/miniforge3/bin/python3
pin_inputs() (
    nice -n 10 shasum -a 256 -c verify/inputs.sha256 >/dev/null
    (cd ../levels && nice -n 10 shasum -a 256 -c PACKAGE.sha256 >/dev/null &&
        nice -n 10 shasum -a 256 -c verify/SHA256SUMS >/dev/null &&
        nice -n 10 shasum -a 256 -c verify/inputs.sha256 >/dev/null)
    (cd ../packets && nice -n 10 shasum -a 256 -c PACKAGE.sha256 >/dev/null &&
        nice -n 10 shasum -a 256 -c verify/SHA256SUMS >/dev/null &&
        nice -n 10 shasum -a 256 -c verify/inputs.sha256 >/dev/null)
    (cd ../extension && nice -n 10 shasum -a 256 -c PACKAGE.sha256 >/dev/null &&
        nice -n 10 shasum -a 256 -c verify/SHA256SUMS >/dev/null &&
        nice -n 10 shasum -a 256 -c verify/inputs.sha256 >/dev/null)
    (cd .. && nice -n 10 shasum -a 256 -c PACKAGE.sha256 >/dev/null &&
        nice -n 10 shasum -a 256 -c verify/SHA256SUMS >/dev/null &&
        nice -n 10 shasum -a 256 -c verify/inputs.sha256 >/dev/null)
    cd ..
    (cd ../fast && nice -n 10 shasum -a 256 -c PACKAGE.sha256 >/dev/null &&
        nice -n 10 shasum -a 256 -c verify/SHA256SUMS >/dev/null)
    (cd ../review_response && nice -n 10 shasum -a 256 -c PACKAGE.sha256 >/dev/null &&
        nice -n 10 shasum -a 256 -c verify/SHA256SUMS >/dev/null)
    cd ../..
    nice -n 10 shasum -a 256 -c "$base/../../review_response/verify/inputs.sha256" >/dev/null
    for d in tumbling passage recurrence recurrence/trapping
    do
        (cd "$d" && nice -n 10 shasum -a 256 -c verify/SHA256SUMS >/dev/null)
    done
    cd independent_audit_forward_xvi_xvii_20261213
    nice -n 10 shasum -a 256 -c FILES.sha256 >/dev/null
    for f in original-end.log copy-start.log copy-end.log
    do cmp original-start.log "$f"; done
    echo 'PASS baseline, frozen response inputs and independent review'
)
run_tests() {
    d=$1
    shift
    for f in "$@"
    do
        nice -n 10 "$py" -B "$d/verify/$f.py" > "$scratch/$f.log"
        cmp "$d/verify/$f.log" "$scratch/$f.log"
        tail -1 "$scratch/$f.log"
    done
}
nice -n 10 shasum -a 256 -c PACKAGE.sha256
nice -n 10 shasum -a 256 -c verify/SHA256SUMS
pin_inputs
run_tests ../../../tumbling angular edge forms roots abel concentration winding
run_tests ../../../passage canonical saddle shapes actions labels cycles loops
run_tests ../.. reversal balance populations pairing selection past crossing
run_tests ../../trapping diameters cycles circle frequency work
run_tests ../../review_response flow labels cutoff harmonics rotor averaging band
run_tests ../../fast turns response edge short contour torque slow actions
run_tests .. cycles3d moving triangle fold embedded packet
run_tests ../extension rotation tail shifts collar
run_tests ../packets continuum surface powers suffix contact shells
run_tests ../levels jets circles primitive terminal curves product doublepole parallel
run_tests . comparison barriers width orbits energy abel_angles slicing surface_jet
for d in twist
do
    mkdir "$scratch/$d"
    cp "paper/main.tex" "$scratch/$d/"
    (
        cd "$scratch/$d"
        for run in 1 2 3
        do
            nice -n 10 pdflatex -halt-on-error -interaction=nonstopmode main.tex >stdout.log
        done
        if grep -Ei '(^|[[:space:]])warning([[:space:]:]|$)|Overfull|Underfull|undefined references|missing character' main.log
        then exit 1; fi
        grep 'Output written' main.log
        nice -n 10 pdftotext -layout main.pdf main.txt
        nice -n 10 pdftotext -layout "$base/paper/main.pdf" shipped.txt
        cmp main.txt shipped.txt
    )
done
pin_inputs
echo 'PASS 65 inherited and eight new logs byte-exact. Warning-free XXVI build matches the shipped PDF text.'
