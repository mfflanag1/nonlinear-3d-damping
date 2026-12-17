#!/bin/sh
# Run from the top of the live packet or a fresh extraction.
set -eu
export PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
base=$PWD
python="${RADIAL_RANGE_PYTHON:-/Users/maxf/miniforge3/bin/python3}"
root="$base/../work/radial_range"
mkdir -p "$root"
scratch=$(mktemp -d "$root/check.XXXXXXXX")
export TMPDIR="$scratch"
check_radial_range_pins() {
    nice -n 10 shasum -a 256 -c verify/SHA256SUMS >/dev/null
    if [ -f PACKAGE.sha256 ]; then
        nice -n 10 shasum -a 256 -c PACKAGE.sha256 >/dev/null
    fi
}
check_radial_range_pins
nice -n 10 "$python" -B -W error -c 'import sys, numpy, scipy, sympy, mpmath
print("Python",sys.version.split()[0],"NumPy",numpy.__version__,"SciPy",scipy.__version__,"sympy",sympy.__version__,"mpmath",mpmath.__version__)'
for name in turns moments zero detune shot winding
do
    nice -n 10 "$python" -B -W error "verify/$name.py" >"$scratch/$name.log"
    cmp "$scratch/$name.log" "verify/$name.log"
    echo "PASS $name"
done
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
check_radial_range_pins
echo 'PASS manifest checks, six logs, warning-free PDF rebuild and extracted text'
