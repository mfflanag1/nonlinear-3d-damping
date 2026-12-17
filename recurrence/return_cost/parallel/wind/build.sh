#!/bin/sh
set -eu
cd "$(dirname "$0")"
src=$PWD
mkdir -p ../../../work/return_cost/wind
cd ../../../work/return_cost/wind
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for pass in 1 2 3
do
  pdflatex -interaction=nonstopmode -halt-on-error -file-line-error "$src/main.tex" >"pass$pass.log" || { tail -40 "pass$pass.log"; exit 1; }
done
if grep -E 'Warning:|Overfull|Underfull|^!' main.log; then exit 1; fi
grep 'Output written' main.log
cp main.pdf "$src/main.pdf"
