#!/bin/sh
# Run from area_adjoint after extracting both sibling input directories.
set -eu
export PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
root="$PWD"
py="${AREA_PYTHON:-/Users/maxf/miniforge3/bin/python3}"
mkdir -p ../work/area_adjoint
temp=$(mktemp -d "$PWD/../work/area_adjoint/replay.XXXXXXXX")
export TMPDIR="$temp"
validate_inputs() {
    nice -n 10 shasum -a 256 -c verify/INPUTS.sha256 >/dev/null
    if test -f CHECKS.sha256; then nice -n 10 shasum -a 256 -c CHECKS.sha256 >/dev/null; fi
}
validate_inputs
nice -n 10 "$py" -B -W error -c 'import sys,numpy,scipy,flint
print("Python",sys.version.split()[0],"NumPy",numpy.__version__,"SciPy",scipy.__version__,"python-flint",flint.__version__)'
run_area_check() {
    nice -n 10 "$py" -B -W error "verify/$1.py" >"$temp/$2.log"
    if test "$1" = mirror; then
        cmp "verify/$2.log" "$temp/$2.log"
    else
        nice -n 10 "$py" -B -W error verify/floatcheck.py "verify/$2.log" "$temp/$2.log"
    fi
    printf '%s\n' "PASS $2"
}
for bits in 172 244
do
    export CERT_BITS="$bits"
    run_area_check mirror "mirror-$bits"
done
for name in check refine fit population shear
do
    run_area_check "$name" "$name"
done
cp paper/main.tex "$temp"
(
    cd "$temp"
    for p in 1 2 3
    do
        nice -n 10 pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode main.tex >build.log || { tail -n 25 build.log; exit 1; }
    done
    if grep -iE '(^|[[:space:]])warning([[:space:]:]|$)|Overfull|Underfull|Missing character|undefined references' main.log
    then exit 1
    fi
    grep 'Output written' main.log
    nice -n 10 pdftotext -layout main.pdf rebuilt.txt
    nice -n 10 pdftotext -layout "$root/paper/main.pdf" shipped.txt
    cmp rebuilt.txt shipped.txt
)
validate_inputs
echo 'PASS input pins, two byte-exact certificates, five numerical comparisons, warning-free PDF and matching PDF text'
