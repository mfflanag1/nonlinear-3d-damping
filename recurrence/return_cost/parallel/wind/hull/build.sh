#!/bin/sh
set -eu
cd "$(dirname "$0")"
src=$PWD
mkdir -p ../../../../work/return_cost/wind/hull
cd ../../../../work/return_cost/wind/hull
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for target in main power local
do
  for pass in 1 2 3
  do
    pdflatex -interaction=nonstopmode -halt-on-error -file-line-error "$src/$target.tex" >"$target-pass$pass.log" || { tail -40 "$target-pass$pass.log"; exit 1; }
  done
  if grep -E 'Warning:|Overfull|Underfull|^!' "$target.log"; then exit 1; fi
  grep 'Output written' "$target.log"
  cp "$target.pdf" "$src/$target.pdf"
done
