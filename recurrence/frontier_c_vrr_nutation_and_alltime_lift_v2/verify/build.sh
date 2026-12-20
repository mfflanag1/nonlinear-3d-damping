#!/bin/sh
set -eu
CDPATH='' cd "$(dirname "$0")/.."
base=$(pwd -P)
out=$1
case "$out" in
 "$base"/.build|"$base"/.replay.????????/one|"$base"/.replay.????????/two) ;;
 *) exit 2 ;;
esac
test -d "$out" && test ! -L "$out" && test "$(cd "$out" && pwd -P)" = "$out"
test -z "$(ls -A "$out")"
export HOME="$out" TMPDIR="$out" TMP="$out" TEMP="$out" XDG_CACHE_HOME="$out"
export TEXMFVAR="$out/var" TEXMFCONFIG="$out/config" TEXMFHOME="$out/texmf" TEXMFCACHE="$out/cache" VARTEXFONTS="$out/fonts"
export TZ=UTC LC_ALL=C SOURCE_DATE_EPOCH=1797681600 FORCE_SOURCE_DATE=1
export MKTEXPK=0 MKTEXTFM=0 MKTEXFMT=0
unset TEXINPUTS TEXMFOUTPUT TEXFORMATS
for i in 1 2 3; do
 (cd paper && pdflatex -no-shell-escape -file-line-error -interaction=nonstopmode -halt-on-error -output-directory="$out" main.tex) > "$out/pass$i" 2>&1 || {
   tail -45 "$out/pass$i"
   exit 1
 }
 if test "$i" = 2; then cp "$out/main.aux" "$out/second.aux"; fi
done
cmp "$out/second.aux" "$out/main.aux"
if grep -inE '(^|[[:space:]])warning([:[:space:]]|$)|overfull|underfull|missing character|undefined reference|^!' "$out/main.log"; then exit 1; fi
pdfinfo "$out/main.pdf" > "$out/info"
pdftotext -layout "$out/main.pdf" "$out/text"
pdftoppm -scale-to 560 -gray "$out/main.pdf" "$out/page"
grep -E '^(Pages|Page size):' "$out/info"
printf '%s\n' 'PASS stable references and clean final log'
