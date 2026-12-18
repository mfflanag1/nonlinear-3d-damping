#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
out=${1:-"$PWD/work/tex"}
mkdir -p "$out"
export SOURCE_DATE_EPOCH=1797512400 FORCE_SOURCE_DATE=1 TMPDIR="$out"
"${PYTHON:-python}" -BO verify/figure.py "${2:-verify/logs}" >"$out/bounds.tex"
if [ ! -f PACKAGE.sha256 ] && [ "$#" = 2 ]; then cp "$out/bounds.tex" paper/bounds.tex; fi
cmp "$out/bounds.tex" paper/bounds.tex
for pass in 1 2 3; do
    pdflatex -shell-restricted -interaction=nonstopmode -halt-on-error -output-directory="$out" paper/main.tex >"$out/pass$pass.txt"
done
if grep -iEn '(^| )warning|underfull|overfull|missing character|^!' "$out/main.log"; then
    echo 'TeX diagnostics above' >&2
    exit 1
fi
pdftotext -layout "$out/main.pdf" "$out/text.txt"
grep -q 'Dipole modes' "$out/text.txt"
pdftoppm -scale-to 960 -png "$out/main.pdf" "$out/page"
pdflatex --version | head -n 1
pdfinfo "$out/main.pdf" | grep -E '^(Title:|Page size:|Pages:)'
shasum -a 256 paper/main.tex "$out/main.pdf"
if [ "$#" = 0 ]; then cp "$out/main.pdf" paper/main.pdf; fi
if [ -f PACKAGE.sha256 ] && [ "$#" = 2 ]; then cmp "$out/main.pdf" paper/main.pdf; fi
echo 'Clean final pass'
