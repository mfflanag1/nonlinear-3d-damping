#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
out=../../../work/return_cost/edge
mkdir -p "$out"
for pass in 1 2 3
do
  nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error -no-shell-escape -output-directory="$out" trace.tex > "$out/trace-build-$pass.log"
done
if grep -E 'Warning|Overfull|Underfull|^!' "$out/trace.log"; then exit 1; fi
nice -n 10 pdftotext -layout "$out/trace.pdf" "$out/trace.txt"
nice -n 10 pdftoppm -scale-to 560 -png "$out/trace.pdf" "$out/trace-view"
cp "$out/trace.pdf" trace.pdf
pdfinfo trace.pdf | grep -E 'Title:|Pages:|Page size:'
