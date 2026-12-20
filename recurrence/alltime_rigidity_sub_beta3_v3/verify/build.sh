#!/bin/sh
set -eu
umask 077
export OMP_NUM_THREADS=1 OMP_THREAD_LIMIT=1 OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export NUMEXPR_MAX_THREADS=1
export VECLIB_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 RAYON_NUM_THREADS=1 GOTO_NUM_THREADS=1
# All files, including TeX caches, stay below the package root.
case "$1" in "$PWD"/.make|"$PWD"/.replay.????????) ;; *) exit 2 ;; esac
work="$1"
test -d "$work" && test ! -L "$work"
export LC_ALL=C TZ=UTC HOME="$work" XDG_CACHE_HOME="$work"
export TMPDIR="$work" TMP="$work" TEMP="$work"
export VARTEXFONTS="$work/fonts" MKTEXPK=0 MKTEXTFM=0
export TEXMFVAR="$work/texvar" TEXMFCONFIG="$work/texconfig" TEXMFCACHE="$work/texcache"
export SOURCE_DATE_EPOCH=1797681600 FORCE_SOURCE_DATE=1
for pass in 1 2 3; do
  pdflatex -interaction=nonstopmode -file-line-error -halt-on-error -no-shell-escape \
    -output-directory="$work" paper/main.tex >"$work/pass$pass.txt" || {
      tail -30 "$work/pass$pass.txt"
      exit 1
    }
done
pdfinfo "$work/main.pdf" > "$work/info.txt"
pdftotext -layout "$work/main.pdf" "$work/pages.txt"
grep -E '^(Pages:|Page size:|File size:)' "$work/info.txt"
if grep -iE '(^|[[:space:]])warning([:[:space:]]|$)|overfull|underfull|missing character|undefined reference|^!' "$work/main.log"; then
   exit 1
fi
printf '%s\n' 'Final TeX log clean.'
