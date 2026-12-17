#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../paper"
export SOURCE_DATE_EPOCH=1797512400 FORCE_SOURCE_DATE=1
mkdir -p build
for pass in 1 2 3; do
    pdflatex -halt-on-error -interaction=nonstopmode -output-directory=build main.tex >"build/pass-$pass.txt"
done
if grep -Ein '(^| )warning|overfull|underfull|^!|missing character' build/main.log; then
    echo 'Unclean final TeX log' >&2
    exit 1
fi
cp build/main.pdf main.pdf
{
    pdflatex --version | head -n 1
    echo 'Final pass clean. No warnings, box messages or missing characters.'
    pdfinfo main.pdf | grep -E '^(Title:|Pages:|Page size:)'
    shasum -a 256 main.tex main.pdf
} > ../verify/paper.log
cat ../verify/paper.log
