#!/bin/sh
# Invoke with sh verify/reproduce.sh from the directory holding this manuscript.
set -eu
export PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
base=$PWD
scratchroot="$base/../work/outward"
mkdir -p "$scratchroot"
scratch=$(mktemp -d "$scratchroot/check.XXXXXXXX")
export TMPDIR="$scratch"
py=/Users/maxf/miniforge3/bin/python3
pins() {
  for list in PACKAGE.sha256 verify/SHA256SUMS verify/inputs.sha256
  do
    nice -n 10 shasum -a 256 -c "$list" >/dev/null
  done
}
testlog() {
  nice -n 10 "$py" -B "$1.py" > "$scratch/tool.log"
  cmp "$scratch/tool.log" "$1.log"
  tail -1 "$scratch/tool.log"
}
pins
testlog ../circular_return/verify/circle
testlog ../circular_return/verify/jets
testlog ../circular_return/verify/evaluation
testlog ../circular_return/verify/matrix
testlog ../transmission/verify/crossing
testlog ../square/twist/verify/slicing
testlog ../square/levels/verify/primitive
testlog ../square/levels/verify/doublepole
testlog verify/tubes
testlog verify/coarea
testlog verify/arcs
testlog verify/resolvent
testlog verify/branch
testlog verify/phase
for source in main branch
do
cp "paper/$source.tex" "$scratch/"
(
  cd "$scratch"
  for pass in 1 2 3
  do
    nice -n 10 pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode "$source.tex" > build.log
  done
  if grep -iE '(^|[[:space:]])warning([[:space:]:]|$)|Overfull|Underfull|Missing character|undefined references' "$source.log"
  then exit 1; fi
  grep 'Output written' "$source.log"
  nice -n 10 pdftotext -layout "$source.pdf" rebuilt.txt
  nice -n 10 pdftotext -layout "$base/paper/$source.pdf" shipped.txt
  cmp rebuilt.txt shipped.txt
)
done
pins
echo 'PASS outward input and package pins, byte-exact logs, warning-free build and matching PDF text'
