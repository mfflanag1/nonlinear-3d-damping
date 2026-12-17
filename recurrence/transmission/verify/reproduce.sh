#!/bin/sh
# Invoke with sh verify/reproduce.sh from the directory holding this manuscript.
set -eu
export PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
base=$PWD
scratchroot="$base/../work/transmission"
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
testlog ../review_response/verify/rotor
testlog ../review_response/verify/averaging
testlog ../review_response/verify/band
testlog ../square/levels/verify/primitive
testlog ../square/levels/verify/terminal
testlog verify/defect
testlog verify/work
testlog verify/crossing
testlog verify/delay
cp paper/main.tex "$scratch/"
(
  cd "$scratch"
  for pass in 1 2 3
  do
    nice -n 10 pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode main.tex > build.log
  done
  if grep -iE '(^|[[:space:]])warning([[:space:]:]|$)|Overfull|Underfull|Missing character|undefined references' main.log
  then exit 1; fi
  grep 'Output written' main.log
  nice -n 10 pdftotext -layout main.pdf rebuilt.txt
  nice -n 10 pdftotext -layout "$base/paper/main.pdf" shipped.txt
  cmp rebuilt.txt shipped.txt
)
pins
echo 'PASS transmission input and package pins, byte-exact logs, warning-free build and matching PDF text'
