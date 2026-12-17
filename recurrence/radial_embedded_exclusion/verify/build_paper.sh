#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p work/tex
export SOURCE_DATE_EPOCH=1797512400 FORCE_SOURCE_DATE=1
export TMPDIR=$PWD/work/tex
for pass in 1 2 3; do
    pdflatex -interaction=nonstopmode -halt-on-error -output-directory=work/tex paper/main.tex >"work/tex/pass$pass.txt"
done
if grep -iEn '(^| )warning|underfull|overfull|missing character|^!' work/tex/main.log; then
    echo 'TeX diagnostics above' >&2
    exit 1
fi
cp work/tex/main.pdf paper/main.pdf
pdftotext -layout paper/main.pdf work/tex/text.txt
grep -q 'Completion of Theorem' work/tex/text.txt
pdftoppm -scale-to 960 -png paper/main.pdf work/tex/page
pdflatex --version | head -n 1
pdfinfo paper/main.pdf | grep -E '^(Title:|Page size:|Pages:)'
shasum -a 256 paper/main.tex paper/main.pdf
echo 'Clean final pass'
