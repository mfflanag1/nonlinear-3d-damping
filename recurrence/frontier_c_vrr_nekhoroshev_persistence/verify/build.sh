#!/bin/sh
set -eu
CDPATH="" cd "$(dirname "$0")/.."
root=$(pwd -P)
out=$1
case "$out" in
  "$root"/.work/*|"$root"/.replay-*/one|"$root"/.replay-*/two) ;;
  *) exit 2 ;;
esac
test -d "$out" && test ! -L "$out" && test "$(cd "$out" && pwd -P)" = "$out"
test -z "$(ls -A "$out")"
export HOME="$out" TMPDIR="$out" TEMP="$out" TMP="$out" XDG_CACHE_HOME="$out"
export TEXMFVAR="$out/var" TEXMFCONFIG="$out/config" TEXMFHOME="$out/texmf" TEXMFCACHE="$out/cache"
export MKTEXPK=0 MKTEXTFM=0 MKTEXFMT=0 VARTEXFONTS="$out/fonts"
export TZ=UTC LC_ALL=C SOURCE_DATE_EPOCH=1797681600 FORCE_SOURCE_DATE=1
unset TEXINPUTS TEXMFOUTPUT TEXFORMATS
for i in 1 2 3; do
  (cd paper && pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode \
      -file-line-error -output-directory="$out" main.tex) > "$out/pass$i" 2>&1 || {
    tail -40 "$out/pass$i"
    exit 1
  }
  if test "$i" = 2; then cp "$out/main.aux" "$out/pass2.aux"; fi
done
cmp "$out/pass2.aux" "$out/main.aux"
if grep -iE '(^|[[:space:]])warning([:[:space:]]|$)|overfull|underfull|missing character|undefined reference|^!' "$out/main.log"; then exit 1; fi
pdfinfo "$out/main.pdf" > "$out/info"
pdftotext -layout "$out/main.pdf" "$out/text"
pdffonts "$out/main.pdf" > "$out/fonts.txt"
if grep -F '??' "$out/text" || grep -F 'Type 3' "$out/fonts.txt"; then exit 1; fi
grep -E '^(Pages|Page size):' "$out/info"
printf '%s\n' 'PASS three fresh passes, stable auxiliary, no final warnings, bad boxes or missing glyphs'
