#!/bin/sh
set -eu
# From project root, use nice -n 10 sh recurrence/return_cost/parallel/binary/resonance/reproduce.sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
src=recurrence/return_cost/parallel/binary/resonance
scratch=recurrence/work/return_cost/binary/resonance
mkdir -p "$scratch"
/Users/maxf/miniforge3/bin/python3 -B "$src/check.py" > "$scratch/check.log"
cat "$scratch/check.log"
export SOURCE_DATE_EPOCH=1797451200 FORCE_SOURCE_DATE=1
latexmk -g -pdf -halt-on-error -interaction=nonstopmode -outdir="$scratch" "$src/main.tex" > "$scratch/build.log"
if grep -E 'Warning|Overfull|Underfull|Undefined control sequence|^!' "$scratch/main.log"; then
  exit 1
fi
tr -d '\n' < "$scratch/main.log" | sed -n 's/.*(\([0-9][0-9]*\) pages,.*/Warning-free PDF build, \1 pages/p' >> "$scratch/check.log"
printf '\n' >> "$scratch/check.log"
grep 'Warning-free PDF build' "$scratch/check.log"
cp "$scratch/main.pdf" "$src/main.pdf"
cp "$scratch/check.log" "$src/check.log"
