#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
root=$(pwd -P)
case "${1:-}" in
  "$root"/.build|"$root"/.replay.????????/one|"$root"/.replay.????????/two) ;;
  *) exit 2;;
esac
out="$1"
test -d "$out" && test ! -L "$out"
export HOME="$out" TMPDIR="$out" TMP="$out" TEMP="$out" XDG_CACHE_HOME="$out"
export TEXMFVAR="$out/var" TEXMFCONFIG="$out/config" TEXMFHOME="$out/texmf" TEXMFCACHE="$out/cache"
export MKTEXPK=0 MKTEXTFM=0 MKTEXFMT=0 VARTEXFONTS="$out/fonts"
export TZ=UTC LC_ALL=C SOURCE_DATE_EPOCH=1797681600 FORCE_SOURCE_DATE=1
unset TEXINPUTS TEXMFOUTPUT TEXFORMATS
for pass in 1 2 3; do
 (cd paper && pdflatex -interaction=nonstopmode -no-shell-escape -file-line-error -halt-on-error \
          -output-directory="$out" main.tex) > "$out/pass$pass" 2>&1 || {
    tail -50 "$out/pass$pass"; exit 1
 }
 if test "$pass" -eq 2; then cp "$out/main.aux" "$out/second.aux"; fi
done
cmp "$out/second.aux" "$out/main.aux"
if grep -iE '(^|[[:space:]])warning([:[:space:]]|$)|overfull|underfull|missing character|undefined reference|^!' "$out/main.log"; then exit 1; fi
pdfinfo "$out/main.pdf" > "$out/info"
pdftotext -layout "$out/main.pdf" "$out/text"
pdftoppm -scale-to 420 -gray "$out/main.pdf" "$out/page"
grep -E '^(Pages|Page size):' "$out/info"
printf '%s\n' 'Stable auxiliary file. No final warnings, missing glyphs or bad boxes.'
