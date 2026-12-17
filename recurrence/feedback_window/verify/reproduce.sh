#!/bin/sh
# Invoke with sh verify/reproduce.sh from the directory holding this manuscript.
set -eu
export PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
base=$PWD
scratchroot="$base/../work/feedback_window"
mkdir -p "$scratchroot"
scratch=$(mktemp -d "$scratchroot/check.XXXXXXXX")
export TMPDIR="$scratch"
py=${WINDOW_PYTHON:-/Users/maxf/miniforge3/bin/python3}
pins() {
  for list in PACKAGE.sha256 verify/SHA256SUMS
  do
    nice -n 10 shasum -a 256 -c "$list" >/dev/null
  done
}
testlog() {
  nice -n 10 "$py" -B -W error "$1.py" > "$scratch/tool.log"
  cmp "$scratch/tool.log" "$1.log"
  tail -1 "$scratch/tool.log"
}
pins
testlog verify/bands
testlog verify/paths
testlog verify/pulses
testlog verify/returns
testlog verify/late
testlog verify/scales
testlog verify/windows
for path in paper/main inputs/relay inputs/physical_echo
do
dir=$(dirname "$path")
source=$(basename "$path")
mkdir -p "$scratch/$dir"
cp "$dir/$source.tex" "$scratch/$dir/"
(
  cd "$scratch/$dir"
  for pass in 1 2 3
  do
    nice -n 10 pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode "$source.tex" > build.log
  done
  if grep -iE '(^|[[:space:]])warning([[:space:]:]|$)|Overfull|Underfull|Missing character|undefined references' "$source.log"
  then exit 1; fi
  grep 'Output written' "$source.log"
  nice -n 10 pdftotext -layout "$source.pdf" rebuilt.txt
  nice -n 10 pdftotext -layout "$base/$dir/$source.pdf" shipped.txt
  cmp rebuilt.txt shipped.txt
)
done
pins
echo 'PASS feedback window pins, 7 byte-exact logs, 3 warning-free builds and matching PDF text'
