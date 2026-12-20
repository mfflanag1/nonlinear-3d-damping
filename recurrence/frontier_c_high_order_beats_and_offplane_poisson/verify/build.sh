#!/bin/sh
set -eu
case "$1" in "$PWD"/.build|"$PWD"/.replay.????????) ;; *) exit 2 ;; esac
out="$1"
test -d "$out" && test ! -L "$out"
export HOME="$out" TMPDIR="$out" TMP="$out" TEMP="$out" XDG_CACHE_HOME="$out"
export TEXMFVAR="$out/texvar" TEXMFCONFIG="$out/texcfg" TEXMFCACHE="$out/texcache" TEXMFHOME="$out/texmf"
export LC_ALL=C TZ=UTC SOURCE_DATE_EPOCH=1797681600 FORCE_SOURCE_DATE=1
for pass in 1 2 3; do
  pdflatex -interaction=nonstopmode -file-line-error -halt-on-error -no-shell-escape \
    -output-directory="$out" paper/main.tex >"$out/pass$pass.txt" || {
    tail -40 "$out/pass$pass.txt"
    exit 1
  }
done
if grep -iE '(^|[[:space:]])warning([:[:space:]]|$)|underfull|overfull|missing character|undefined reference|^!' "$out/main.log"; then exit 1; fi
pdfinfo "$out/main.pdf" > "$out/info.txt"
pdftotext -layout "$out/main.pdf" "$out/text.txt"
grep -E '^(Pages:|Page size:)' "$out/info.txt"
echo 'Clean final TeX log.'
