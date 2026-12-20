#!/bin/sh
# Called at package root, with a private directory inside this package.
set -eu
work=$1
case "$work" in "$PWD"/.work|"$PWD"/.replay.????????) ;; *) exit 2 ;; esac
test -d "$work" && test ! -L "$work"
export LC_ALL=C TZ=UTC SOURCE_DATE_EPOCH=1797681600 FORCE_SOURCE_DATE=1
export HOME="$work" TMPDIR="$work" TEMP="$work" TMP="$work" XDG_CACHE_HOME="$work"
export TEXMFVAR="$work/texvar" TEXMFCONFIG="$work/texconfig" TEXMFCACHE="$work/texcache" TEXMFHOME="$work/texhome"
export OMP_THREAD_LIMIT=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 RAYON_NUM_THREADS=1
export MKTEXPK=0 MKTEXTFM=0 MKTEXMF=0
for pass in 1 2 3; do
 pdflatex -no-shell-escape -halt-on-error -file-line-error -interaction=nonstopmode \
  -output-directory="$work" paper/main.tex > "$work/pass$pass.txt" || {
  tail -40 "$work/pass$pass.txt"
  exit 1
 }
done
pdfinfo "$work/main.pdf" > "$work/info"
pdftotext -layout "$work/main.pdf" "$work/main.txt"
grep -E '^Pages:|^Page size:' "$work/info"
if grep -iE '(^|[[:space:]])warning([[:space:]:]|$)|overfull|underfull|missing character|undefined references|^!' "$work/main.log"; then
 exit 1
fi
printf '%s\n' 'Final TeX pass clean.'
