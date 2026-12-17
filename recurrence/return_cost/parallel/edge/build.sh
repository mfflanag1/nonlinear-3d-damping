#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
out=../../../work/return_cost/edge
mkdir -p "$out"
for pass in 1 2 3
do
  nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error -no-shell-escape -output-directory="$out" main.tex > "$out/build-$pass.log"
done
if grep -E 'Warning|Overfull|Underfull|^!' "$out/main.log"; then exit 1; fi
nice -n 10 pdftotext -layout "$out/main.pdf" "$out/main.txt"
nice -n 10 pdftoppm -scale-to 560 -png "$out/main.pdf" "$out/view"
cp "$out/main.pdf" main.pdf
pdfinfo main.pdf | grep -E 'Title:|Pages:|Page size:'
