#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
out=../../../work/return_cost/edge
mkdir -p "$out"
for pass in 1 2 3
do
  nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error -no-shell-escape -output-directory="$out" work.tex > "$out/work-build-$pass.log"
done
if grep -E 'Warning|Overfull|Underfull|^!' "$out/work.log"; then exit 1; fi
nice -n 10 pdftotext -layout "$out/work.pdf" "$out/work.txt"
nice -n 10 pdftoppm -scale-to 560 -png "$out/work.pdf" "$out/work-view"
cp "$out/work.pdf" work.pdf
pdfinfo work.pdf | grep -E 'Title:|Pages:|Page size:'
