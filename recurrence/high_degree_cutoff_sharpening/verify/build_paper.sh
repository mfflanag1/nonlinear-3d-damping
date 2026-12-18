#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
out=${1:-"$PWD/work/tex"}
mkdir -p "$out"
export SOURCE_DATE_EPOCH=1797512400 FORCE_SOURCE_DATE=1 TMPDIR="$out"
"${PYTHON:-python}" -BO verify/figure.py >"$out/figure.tex"
cmp "$out/figure.tex" paper/figure.tex
for pass in 1 2 3; do
    pdflatex -shell-restricted -interaction=nonstopmode -halt-on-error -output-directory="$out" paper/main.tex >"$out/pass$pass.txt"
done
if grep -iEn '(^| )warning|underfull|overfull|missing character|^!' "$out/main.log"; then
    echo 'TeX diagnostics above' >&2
    exit 1
fi
pdftotext -layout "$out/main.pdf" "$out/text.txt"
grep -q 'Angular degrees' "$out/text.txt"
pdfinfo "$out/main.pdf" | grep -E '^(Title:|Page size:|Pages:)'
shasum -a 256 paper/main.tex "$out/main.pdf"
echo 'Clean final pass'
