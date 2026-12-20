#!/bin/sh
# Run from the package root with sh verify/reproduce.sh [--with-inputs].
set -eu
case "$#:$*" in
    0:|1:--with-inputs) ;;
    *) printf '%s\n' 'Usage: sh verify/reproduce.sh [--with-inputs]' >&2; exit 2 ;;
esac
cd "$(dirname "$0")/.."
root=$(pwd -P)
cd "$root"
run=$(mktemp -d "$root/.replay.XXXXXXXX")
trap 'python3 -IB verify/check.py cleanup "$run"' EXIT
trap 'exit 1' HUP INT TERM
export LC_ALL=C TZ=UTC SOURCE_DATE_EPOCH=1797638400 FORCE_SOURCE_DATE=1
export OMP_NUM_THREADS=1 OMP_THREAD_LIMIT=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export HOME="$run" TMPDIR="$run" XDG_CACHE_HOME="$run/cache"
export TEXMFVAR="$run/var" TEXMFCONFIG="$run/config" VARTEXFONTS="$run/fonts"
export TEXMFHOME="$run/user" TEXMFCACHE="$run/cache"
export MKTEXPK=0 MKTEXTFM=0 MKTEXFMT=0
unset TEXINPUTS TEXMFOUTPUT TEXFORMATS
for exe in python3 pdflatex pdfinfo pdftotext pdftoppm cmp; do
    command -v "$exe" >/dev/null || { printf 'Missing %s\n' "$exe" >&2; exit 1; }
done
python3 -IB verify/check.py inventory "$run" "$@"
for check in exact numerical; do
    python3 -IB "verify/$check.py" >"$run/$check.log"
    cmp "verify/$check.log" "$run/$check.log"
    tail -1 "$run/$check.log"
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
    printf 'PASS %s complete fresh build and PDF byte comparison\n' "$build"
done
cmp "$run/first/main.pdf" "$run/second/main.pdf"
cat "$run/second/build.log"
python3 -IB verify/check.py inventory "$run" "$@"
printf '%s\n' 'PASS serial offline replay'
