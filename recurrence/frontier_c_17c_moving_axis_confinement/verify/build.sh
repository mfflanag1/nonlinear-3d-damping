#!/bin/sh
set -eu
CDPATH='' cd "$(dirname "$0")/.."
root=$(pwd -P)
out=$1
case "$out" in
    "$root"/.compile|"$root"/.rebuild.????????/one|"$root"/.rebuild.????????/two) ;;
    *) echo 'Invalid build target' >&2; exit 2 ;;
esac
test -d "$out" && test ! -L "$out" && test "$(cd "$out" && pwd -P)" = "$out"
export HOME="$out" TMP="$out" TEMP="$out" TMPDIR="$out" XDG_CACHE_HOME="$out"
export TEXMFVAR="$out/var" TEXMFCONFIG="$out/config" TEXMFHOME="$out/texmf" TEXMFCACHE="$out/cache"
export MKTEXPK=0 MKTEXTFM=0 MKTEXFMT=0 VARTEXFONTS="$out/fonts"
export TZ=UTC LC_ALL=C SOURCE_DATE_EPOCH=1797681600 FORCE_SOURCE_DATE=1
unset TEXINPUTS TEXMFOUTPUT TEXFORMATS
for pass in 1 2 3; do
 (cd paper && pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode \
   -file-line-error -output-directory="$out" main.tex) > "$out/pass$pass" 2>&1 || {
    tail -45 "$out/pass$pass"; exit 1
 }
 if test "$pass" = 2; then cp "$out/main.aux" "$out/second.aux"; fi
done
cmp "$out/second.aux" "$out/main.aux"
if grep -iE '(^|[[:space:]])warning([:[:space:]]|$)|overfull|underfull|missing character|undefined reference|^!' "$out/main.log"; then exit 1; fi
pdfinfo "$out/main.pdf" > "$out/info"
pdftotext -layout "$out/main.pdf" "$out/text"
pdftoppm -scale-to 520 -gray "$out/main.pdf" "$out/page"
grep -E '^(Pages|Page size):' "$out/info"
