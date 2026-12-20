#!/bin/sh
# Run serially, using only the installed toolchain and the sealed package.
set -eu
CDPATH='' cd "$(dirname "$0")/.."
export LC_ALL=C TZ=America/New_York
export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1
export OMP_THREAD_LIMIT=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export GOTO_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 RAYON_NUM_THREADS=1
export TMPDIR="$PWD" TEMP="$PWD" TMP="$PWD" XDG_CACHE_HOME="$PWD"
export SOURCE_DATE_EPOCH=1797595200 FORCE_SOURCE_DATE=1
interpreter=${PYTHON:-python}
command -v "$interpreter" >/dev/null 2>&1 || interpreter=python3
"$interpreter" -I -B -W error verify/guard.py package
work=$(mktemp -d "$PWD/.replay.XXXXXXXX")
remove_endpoint_scratch() {
    case "$work" in
        "$PWD"/.replay.????????) rm -rf -- "$work" ;;
        *) exit 1 ;;
    esac
}
trap remove_endpoint_scratch EXIT
trap 'exit 1' HUP INT TERM
export TMPDIR="$work" TEMP="$work" TMP="$work" XDG_CACHE_HOME="$work"
export TEXMFVAR="$work/texvar" TEXMFCONFIG="$work/texconfig" TEXMFCACHE="$work/texcache"
"$interpreter" -I -B -W error -c 'import sys,sympy; print("Python",sys.version.split()[0],"SymPy",sympy.__version__)'
"$interpreter" -I -B -W error verify/analytic.py > "$work/analytic.log"
cat "$work/analytic.log"
cmp verify/analytic.log "$work/analytic.log"
for pass in 1 2 3; do
    pdflatex -no-shell-escape -file-line-error -halt-on-error -interaction=nonstopmode \
        -output-directory="$work" paper/main.tex > "$work/pass$pass.txt" || {
            tail -40 "$work/pass$pass.txt"
            exit 1
        }
done
pdfinfo "$work/main.pdf" > "$work/pdfinfo.txt"
grep -E '^Pages:|^Page size:' "$work/pdfinfo.txt"
pdftotext -layout "$work/main.pdf" "$work/main.txt"
"$interpreter" -I -B -W error verify/guard.py build "$work"
remove_endpoint_scratch
trap - EXIT HUP INT TERM
"$interpreter" -I -B -W error verify/guard.py package
echo "Local analytic replay complete."
