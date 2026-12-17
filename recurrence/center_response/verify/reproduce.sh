#!/bin/sh
# Run here, with the original review and manuscripts in place.
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export MKL_NUM_THREADS=1 PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1
py=/Users/maxf/miniforge3/bin/python3
base=$PWD
root="$base/../work/center_response"
mkdir -p "$root"
build=$(mktemp -d "$root/verify.XXXXXXXX")
export TMPDIR="$build"
pins() {
  for m in verify/inputs.sha256 verify/SHA256SUMS PACKAGE.sha256; do
    nice -n 10 shasum -a 256 -c "$m" >/dev/null
  done
  (cd ../independent_audit_center_20261213 && nice -n 10 shasum -a 256 -c FILES.sha256 >/dev/null)
}
pins
(cd ../center_test && sh verify/reproduce.sh)
nice -n 10 "$py" -B verify/slice.py > "$build/slice.log"
cmp "$build/slice.log" verify/slice.log
cat "$build/slice.log"
for s in main critical; do
  cp "../center_test/paper/$s.tex" "$build/$s.tex"
  nice -n 10 patch -F 0 -s "$build/$s.tex" "$s.diff"
  (cd "$build"
    for n in 1 2 3; do
      nice -n 10 pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode "$s.tex" > "build.log"
    done
    if grep -iE '(^|[[:space:]])warning([[:space:]:]|$)|Overfull|Underfull|Missing character|undefined references' "$s.log"; then exit 1; fi
    grep 'Output written' "$s.log"
    nice -n 10 pdftotext -layout "$s.pdf" "$s.txt"
  )
done
(cd "$build" && nice -n 10 shasum -a 256 -c "$base/verify/revised.sha256")
pins
echo "PASS original pins, slice and nine earlier checks, both patches, clean builds and text pins"
