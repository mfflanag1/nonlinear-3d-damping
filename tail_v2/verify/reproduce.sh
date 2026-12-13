#!/bin/sh
# Run from any directory. All generated comparison files stay in work/.
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")/.."
mkdir -p work/reproduce
export TMPDIR="$PWD/work/reproduce"
PY=/Users/maxf/miniforge3/bin/python3
nice -n 10 "$PY" -c 'import numpy, scipy, sympy, sys, mpmath; print(sys.version.split()[0], numpy.__version__, scipy.__version__, sympy.__version__, mpmath.__version__)'
for file in abel coefficients geometry hidden collapse fixed_windows forcing
do
    nice -n 10 "$PY" -W error "verify/$file.py" >"work/reproduce/$file.log"
    tail -n 1 "work/reproduce/$file.log"
    if ! cmp -s "verify/$file.log" "work/reproduce/$file.log"
    then
        echo "Log differs for $file. Inspect numerical precision or package versions."
        diff -u "verify/$file.log" "work/reproduce/$file.log" || exit 1
    fi
done
(
    cd paper
    for pass in 1 2 3
    do
        nice -n 10 pdflatex -interaction=nonstopmode -halt-on-error -output-directory=../work/reproduce main.tex > ../work/reproduce/build.txt
    done
)
if grep -E '[Ww]arning:|Overfull|Underfull|Undefined control sequence|^!' work/reproduce/main.log
then exit 1
fi
nice -n 10 pdftotext -layout work/reproduce/main.pdf work/reproduce/rebuilt.txt
nice -n 10 pdftotext -layout paper/main.pdf work/reproduce/shipped.txt
cmp work/reproduce/rebuilt.txt work/reproduce/shipped.txt
grep 'Output written' work/reproduce/main.log
echo 'PASS exact log reproduction, clean final LaTeX pass and identical PDF text.'
