#!/bin/sh
# Run from the top of the live packet or a fresh extraction.
set -eu
export PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
base=$PWD
python="${FIXED_ANGLE_PYTHON:-/Users/maxf/miniforge3/bin/python3}"
root="$base/../work/fixed_angle"
mkdir -p "$root"
scratch=$(mktemp -d "$root/check.XXXXXXXX")
export TMPDIR="$scratch"
check_fixed_angle_pins() {
    nice -n 10 shasum -a 256 -c verify/SHA256SUMS >/dev/null
    if [ -f PACKAGE.sha256 ]; then
        nice -n 10 shasum -a 256 -c PACKAGE.sha256 >/dev/null
    fi
}
check_fixed_angle_pins
nice -n 10 "$python" -B -W error -c 'import sys, numpy, scipy, flint
print("Python",sys.version.split()[0],"NumPy",numpy.__version__,"SciPy",scipy.__version__,"python-flint",flint.__version__)'
run_fixed_angle_test() {
    nice -n 10 "$python" -B -W error "verify/$1.py" >"$scratch/$2.log"
    cmp "$scratch/$2.log" "verify/$2.log"
    echo "PASS $2"
}
run_fixed_angle_test controls controls
for bits in 172 244
do
    export CERT_BITS="$bits"
    export NEG=0
    run_fixed_angle_test certify "check-$bits"
    export NEG=1
    run_fixed_angle_test certify "check-neg-$bits"
    run_fixed_angle_test bridge "bridge-$bits"
done
run_fixed_angle_test precision precision
run_fixed_angle_test compare compare
cp paper/main.tex "$scratch/"
(
    cd "$scratch"
    for pass in 1 2 3
    do
        nice -n 10 pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode main.tex >build.log || { tail -n 25 build.log; exit 1; }
    done
    if grep -iE '(^|[[:space:]])warning([[:space:]:]|$)|Overfull|Underfull|Missing character|undefined references' main.log
    then exit 1
    fi
    grep 'Output written' main.log
    nice -n 10 pdftotext -layout main.pdf rebuilt.txt
    nice -n 10 pdftotext -layout "$base/paper/main.pdf" shipped.txt
    cmp rebuilt.txt shipped.txt
)
check_fixed_angle_pins
echo 'PASS manifest checks, nine logs, warning-free PDF rebuild and extracted text'
