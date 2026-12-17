#!/bin/sh
# Offline checks. Pass --exact only for a matching Python and TeX environment.
set -eu
case ${1-} in
    ''|--exact|--math|--paper) mode=${1-} ;;
    *) echo "Usage: sh verify/reproduce.sh [--exact|--math|--paper]" >&2; exit 2 ;;
esac
cd "$(dirname "$0")/.."
root=$PWD
export PYTHONDONTWRITEBYTECODE=1 PYTHONOPTIMIZE=0
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
py=${PYTHON:-python3}
work=$(mktemp -d "${TMPDIR:-/tmp}/stellar-twist.XXXXXXXX")
export TMPDIR=$work
echo "Build and check output: $work"
if command -v shasum >/dev/null 2>&1; then
    shasum -a 256 -c SHA256SUMS
else
    sha256sum -c SHA256SUMS
fi
if [ "$mode" != --paper ]; then
    "$py" -B -c 'import sys; assert sys.flags.optimize==0, "Python assertions must be enabled"'
    for name in comparison barriers width orbits energy abel_angles slicing surface_jet boundary figure
    do
        "$py" -B "verify/$name.py" > "$work/$name.log" || {
            cat "$work/$name.log"; exit 1
        }
        tail -1 "$work/$name.log"
        if [ "$mode" = --exact ]; then
            cmp "verify/$name.log" "$work/$name.log"
        fi
    done
    echo "PASS ten diagnostics"
fi
if [ "$mode" != --math ]; then
    cp paper/main.tex "$work/"
    (
        cd "$work"
        for i in 1 2 3; do
            pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode main.tex > build.log || {
                tail -30 build.log; exit 1
            }
        done
        if grep -Ei '(^|[[:space:]])warning([[:space:]:]|$)|Overfull|Underfull|undefined references|missing character' main.log; then
            echo "Inspect $work/main.log" >&2
            exit 1
        fi
        grep 'Output written' main.log
        if [ "$mode" = --exact ]; then
            pdftotext -layout main.pdf rebuilt.txt
            pdftotext -layout "$root/paper/main.pdf" shipped.txt
            cmp rebuilt.txt shipped.txt
            echo "PASS exact diagnostic logs and extracted PDF text"
        fi
    )
fi
echo "PASS review package"
