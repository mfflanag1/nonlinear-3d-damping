#!/bin/sh
# Offline and serial. Adapted from 15A. A run never rewrites the archived artifacts.
set -eu
umask 077
inputs=""
higher=""
for flag in "$@"; do
    case "$flag" in
        --with-inputs) test -z "$inputs" || exit 2; inputs=$flag ;;
        --higher) test -z "$higher" || exit 2; higher=$flag ;;
        *) echo 'Usage: sh verify/reproduce.sh [--with-inputs] [--higher]' >&2; exit 2 ;;
    esac
done
CDPATH='' cd "$(dirname "$0")/.."
root=$(pwd -P)
cd "$root"
for exe in python3 pdflatex pdfinfo pdftotext pdftoppm cmp cc nm otool; do
    command -v "$exe" >/dev/null || { echo "Missing $exe" >&2; exit 1; }
done
run=$(mktemp -d "$root/.replay.XXXXXXXX")
origin_home=$HOME
trap 'python3 -IB verify/check.py cleanup "$run"' EXIT
trap 'exit 1' HUP INT TERM
export LC_ALL=C TZ=UTC SOURCE_DATE_EPOCH=1797638400 FORCE_SOURCE_DATE=1
export HOME="$run" TMPDIR="$run" TMP="$run" TEMP="$run" XDG_CACHE_HOME="$run/cache"
export TEXMFVAR="$run/var" TEXMFCONFIG="$run/config" VARTEXFONTS="$run/fonts"
export TEXMFHOME="$run/user" TEXMFCACHE="$run/cache"
export MKTEXPK=0 MKTEXTFM=0 MKTEXFMT=0
unset TEXINPUTS TEXMFOUTPUT TEXFORMATS
python3 -IB verify/check.py inventory "$run" $inputs
export OMP_NUM_THREADS=1 OMP_THREAD_LIMIT=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 BLIS_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
python3 -IB -W error native/check.py "$run" $higher
scipy=""
for py in "${SCIPY_PYTHON:-python3}" "$origin_home/miniforge3/bin/python3" "$origin_home/Documents/.venv/bin/python"; do
    if "$py" -IB -c 'import numpy, scipy' >/dev/null 2>&1; then scipy="$py"; break; fi
done
test -n "$scipy" || { echo 'Missing NumPy and SciPy' >&2; exit 1; }
compare=""
if test -n "$inputs"; then compare=--compare; fi
"$scipy" -IB -W error diagnostics/principal.py $compare >"$run/principal.log"
cmp diagnostics/principal.log "$run/principal.log"
cat "$run/principal.log"
for check in material bounce; do
    python3 -IB -W error "diagnostics/$check.py" >"$run/$check.log"
    cmp "diagnostics/$check.log" "$run/$check.log"
    cat "$run/$check.log"
done
for build in first second; do
    target="$run/$build"
    mkdir "$target"
    (
        cd paper
        for pass in 1 2 3; do
            pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error \
                -file-line-error -output-directory="$target" main.tex \
                >"$target/pass$pass" 2>&1 || { tail -40 "$target/pass$pass" >&2; exit 1; }
            if test "$pass" -eq 2; then cp "$target/main.aux" "$target/previous.aux"; fi
        done
        cmp "$target/previous.aux" "$target/main.aux"
    )
    python3 -IB verify/check.py build "$target" >"$target/build.log"
    cmp verify/build.log "$target/build.log"
    cmp paper/main.pdf "$target/main.pdf"
    printf 'PASS fresh build %s, PDF byte comparison\n' "$build"
done
cmp "$run/first/main.pdf" "$run/second/main.pdf"
cat "$run/second/build.log"
python3 -IB verify/check.py inventory "$run" $inputs
printf '%s\n' 'PASS serial offline replay'
