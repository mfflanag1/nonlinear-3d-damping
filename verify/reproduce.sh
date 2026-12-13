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
work=$(mktemp -d "${TMPDIR:-/tmp}/counterrotation.XXXXXXXX")
export TMPDIR=$work
echo "Build and check output: $work"
if command -v shasum >/dev/null 2>&1; then
    shasum -a 256 -c SHA256SUMS
else
    sha256sum -c SHA256SUMS
fi
if [ "$mode" != --paper ]; then
    "$py" -B -c 'import sys; assert sys.flags.optimize==0, "Python assertions must be enabled"'
    for name in angular edge forms roots abel concentration winding flow cutoff canonical saddle shapes actions labels cycles loops tide tori
    do
        "$py" -B "verify/$name.py" > "$work/$name.log" || {
            cat "$work/$name.log"; exit 1
        }
        tail -1 "$work/$name.log"
        if [ "$mode" = --exact ]; then
            cmp "verify/$name.log" "$work/$name.log"
        fi
    done
    echo "PASS 18 diagnostics"
fi
if [ "$mode" != --math ]; then
    cp paper/main.tex paper/expanded.tex "$work/"
    (
        cd "$work"
        for book in main expanded; do
            for i in 1 2 3; do
                pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode "$book.tex" > build.log || {
                    tail -30 build.log; exit 1
                }
            done
            if grep -Ei '(^|[[:space:]])warning([[:space:]:]|$)|Overfull|Underfull|undefined references|missing character' ${book}.log; then
                echo "Inspect $work/${book}.log" >&2
                exit 1
            fi
            grep 'Output written' ${book}.log
            if [ "$mode" = --exact ]; then
                pdftotext -layout ${book}.pdf rebuilt.txt
                pdftotext -layout "$root/paper/${book}.pdf" shipped.txt
                cmp rebuilt.txt shipped.txt
                echo "PASS exact extracted text for $book.pdf"
            fi
        done
    )
fi
echo "PASS review package"
