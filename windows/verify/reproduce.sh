#!/bin/sh
# Run from windows/ with sh verify/reproduce.sh. Scratch files stay in work/.
set -eu
export PYTHONOPTIMIZE=0
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
test -f paper/main.tex
nice -n 10 shasum -a 256 -c verify/SHA256SUMS
mkdir -p work
scratch=$(mktemp -d "$PWD/work/rebuild.XXXXXXXX")
export TMPDIR="$scratch"
for test in slice project pole center packet local gap cartesian double encounter
do
    nice -n 10 /Users/maxf/miniforge3/bin/python3 -B "verify/$test.py" > "$scratch/$test.log"
    cmp "verify/$test.log" "$scratch/$test.log"
    tail -1 "$scratch/$test.log"
done
for part in paper
do
    mkdir "$scratch/$part"
    cp "$part/main.tex" "$scratch/$part/"
    (
      cd "$scratch/$part"
      for run in 1 2 3
      do
         nice -n 10 pdflatex -halt-on-error -interaction=nonstopmode main.tex > build.log
      done
      if grep -Ei '(LaTeX|Package .*|Class .*|pdfTeX) Warning|Overfull|Underfull|undefined references' main.log
      then
         exit 1
      fi
      grep 'Output written' main.log
      nice -n 10 pdftotext -layout main.pdf rebuilt.txt
    )
    nice -n 10 pdftotext -layout "$part/main.pdf" "$scratch/$part/shipped.txt"
    cmp "$scratch/$part/rebuilt.txt" "$scratch/$part/shipped.txt"
done
echo 'PASS 10 exact logs, one clean build and matching PDF text.'
