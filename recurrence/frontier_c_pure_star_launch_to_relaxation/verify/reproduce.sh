#!/bin/sh
# The only transient files live in a unique subdirectory of this package.
set -eu
umask 077
case "$#/$*" in
    0/|1/--with-inputs) ;;
    *) echo 'usage: sh verify/reproduce.sh [--with-inputs]' >&2; exit 2 ;;
esac
CDPATH='' cd "$(dirname "$0")/.."
export LC_ALL=C TZ=UTC SOURCE_DATE_EPOCH=1797638400 FORCE_SOURCE_DATE=1
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
run=$(mktemp -d "$PWD/.replay.XXXXXXXX")
cleanup_build() {
    case "$run" in "$PWD"/.replay.????????) rm -r "$run";; *) exit 2;; esac
}
trap cleanup_build EXIT
trap 'exit 2' HUP INT TERM
export HOME="$run" TMPDIR="$run" XDG_CACHE_HOME="$run/cache"
export TEXMFVAR="$run/tex-var" TEXMFCONFIG="$run/tex-config" VARTEXFONTS="$run/tex-fonts"
python3 -IB verify/check.py --package
shasum -a 256 -c PACKAGE.sha256
if [ "$#" = 1 ]; then shasum -a 256 -c verify/INPUTS.sha256; fi
for mode in exact numerical; do
    python3 -IB "verify/$mode.py" > "$run/$mode.log"
    cmp "$run/$mode.log" "verify/$mode.log"
    tail -1 "$run/$mode.log"
done
for copy in one two; do
    sub="$run/$copy"
    mkdir "$sub"
    for pass in 1 2 3; do
        pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error \
          -output-directory="$sub" paper/main.tex > "$sub/pass$pass" ||
          { tail -60 "$sub/pass$pass"; exit 1; }
    done
    python3 -IB verify/check.py "$sub" > "$sub/build.log"
    cmp "$sub/build.log" verify/build.log
    cmp "$sub/main.pdf" paper/main.pdf
done
cmp "$run/one/main.pdf" "$run/two/main.pdf"
cat "$run/one/build.log"
python3 -IB verify/check.py --package
if [ "$#" = 1 ]; then shasum -a 256 -c verify/INPUTS.sha256 > "$run/input-check"; fi
echo "PASS two fresh serial builds match the archived PDF byte for byte"
