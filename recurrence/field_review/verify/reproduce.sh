#!/bin/sh
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export NUMEXPR_NUM_THREADS=1 PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1
py=/Users/maxf/miniforge3/bin/python3
base=$PWD
mkdir -p "$base/../work/field_review"
work=$(mktemp -d "$base/../work/field_review/verify.XXXXXXXX")
export TMPDIR="$work"
pins() {
    for m in PACKAGE.sha256 verify/SHA256SUMS verify/inputs.sha256; do
        nice -n 10 shasum -a 256 -c "$m" >/dev/null
    done
}
pins
cp paper/index.tex "$work/"
(cd "$work"
    for pass in 1 2 3; do
      nice -n 10 pdflatex -halt-on-error -no-shell-escape -interaction=nonstopmode index.tex >build.log
    done
    if grep -iE '(^|[[:space:]])warning([[:space:]:]|$)|Overfull|Underfull|Missing character|undefined references' index.log; then exit 1; fi
    grep 'Output written' index.log
)
nice -n 10 "$py" -B verify/compose.py "$work" > "$work/links.log"
cmp "$work/links.log" verify/compose.log
cat "$work/links.log"
(cd "$work"
    nice -n 10 pdftotext -layout index.pdf prefix.txt
    nice -n 10 pdftotext -layout companions.pdf whole.txt
    nice -n 10 pdftotext -layout "$base/paper/companions.pdf" shipped.txt
    for d in inward nested annular intervals moments twistmap occupation; do
      nice -n 10 pdftotext -layout "$base/../$d/paper/main.pdf" "$d.txt"
    done
    cat prefix.txt inward.txt nested.txt annular.txt intervals.txt moments.txt twistmap.txt occupation.txt >expected.txt
    cmp expected.txt whole.txt
    cmp whole.txt shipped.txt
)
pins
echo 'PASS packet manifests, linked volume and every page of extracted text'
