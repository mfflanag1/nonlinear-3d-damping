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
for file in edge/*.py
do
  testlog "${file%.py}"
done
for dir in binary binary/collar binary/resonance binary/marker wind wind/hull
do
  (cd "$dir"; nice -n 10 "$py" -B -W error check.py) > "$scratch/observed.log"
  case "$dir" in
    wind*) sed '/^Output written on /d' "$dir/checks.log" ;;
    *) sed '/^Warning-free PDF build,/d' "$dir/check.log" ;;
  esac > "$scratch/expected.log"
  cmp "$scratch/observed.log" "$scratch/expected.log"
  printf '%s passed\n' "$dir/check"
done
for path in binary/main binary/collar/main binary/marker/main binary/resonance/main edge/main edge/rotor edge/dipole edge/slopes edge/trace edge/work wind/main wind/hull/main wind/hull/power wind/hull/local
do
  build "$path"
done
pins
echo 'PASS parallel pins, 13 diagnostic outputs and 14 warning-free PDF text matches'
