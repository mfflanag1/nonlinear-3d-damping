#!/bin/sh
# Run from the directory containing PACKAGE.sha256.
set -eu
export PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
base=$PWD
py=${RETURN_COST_PYTHON:-/Users/maxf/miniforge3/bin/python3}
case "$base" in
  */recurrence/return_cost|*/recurrence/return_cost/parallel)
     scratchroot="${base%/return_cost*}/work/return_cost" ;;
  *) scratchroot="$base/work" ;;
esac
mkdir -p "$scratchroot"
scratch=$(mktemp -d "$scratchroot/check.XXXXXXXX")
export TMPDIR="$scratch"
pins() {
  nice -n 10 shasum -a 256 -c PACKAGE.sha256 >"$scratch/pins.log"
  nice -n 10 shasum -a 256 -c verify/SHA256SUMS >>"$scratch/pins.log"
}
testlog() {
  nice -n 10 "$py" -B -W error "$1.py" >"$scratch/tool.log"
  cmp "$scratch/tool.log" "$1.log"
  printf '%s passed\n' "$1"
}
build() {
  dir=$(dirname "$1")
  src=$(basename "$1")
  out="$scratch/$1"
  mkdir -p "$out"
  cp "$dir"/*.tex "$out/"
  (
    cd "$out"
    for pass in 1 2 3
    do
      nice -n 10 pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error "$src.tex" > build.log || { tail -35 build.log; exit 1; }
    done
    if grep -iE '(^|[[:space:]])warning([[:space:]:]|$)|Overfull|Underfull|Missing character|undefined references' "$src.log"; then exit 1; fi
    nice -n 10 pdftotext -layout "$src.pdf" rebuilt.txt
    nice -n 10 pdftotext -layout "$base/$1.pdf" shipped.txt
    cmp rebuilt.txt shipped.txt
    printf '%s  ' "$1"
    grep 'Output written' "$src.log"
  )
}
pins
for script in normal scattering response drift action winding angular transport resonance dilation
do
  testlog "verify/$script"
done
for path in normal/main scattering/main drift/main paper/main resonance/main dilation/main revision/folds/main revision/clocks/main
do
  build "$path"
done
pins
echo 'PASS return cost pins, ten byte-exact diagnostic logs, eight warning-free PDF text matches'
