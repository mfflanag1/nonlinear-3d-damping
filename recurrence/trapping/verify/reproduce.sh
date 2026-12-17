#!/bin/sh
# From recurrence/trapping/ run sh verify/reproduce.sh. Only ../work/trapping/ receives new files.
set -eu
export PYTHONOPTIMIZE=0
export OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
export MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
test -f paper/main.tex
echo '323d794a20097df7ab8785c1aef277d88e23dc3f6a4560f92a708c4c946fae34  ../../tumbling/paper/main.tex' | nice -n 10 shasum -a 256 -c -
echo '373ae9b5871b3d9768f657212dabecac90390bf0cfc96ce8bc1c155a35a61198  ../../passage/paper/main.tex' | nice -n 10 shasum -a 256 -c -
echo '28848350352a54dfbc230b5053fb947308e9f7a4901e92fac11e8440c8a91181  ../verify/SHA256SUMS' | nice -n 10 shasum -a 256 -c -
(cd .. && nice -n 10 shasum -a 256 -c verify/SHA256SUMS >/dev/null)
nice -n 10 shasum -a 256 -c verify/SHA256SUMS
mkdir -p ../work/trapping
scratch=$(mktemp -d "$PWD/../work/trapping/rebuild.XXXXXXXX")
export TMPDIR="$scratch"
for test in diameters cycles circle frequency work
do
    nice -n 10 /Users/maxf/miniforge3/bin/python3 -B "verify/$test.py" > "$scratch/$test.log"
    cmp "verify/$test.log" "$scratch/$test.log"
    tail -1 "$scratch/$test.log"
done
cp paper/main.tex "$scratch/"
(
    cd "$scratch"
    for run in 1 2 3
    do
        nice -n 10 pdflatex -halt-on-error -interaction=nonstopmode main.tex > build.log
    done
    if grep -Ei '(^|[[:space:]])warning([[:space:]:]|$)|Overfull|Underfull|undefined references|missing character' main.log
    then
        exit 1
    fi
    grep 'Output written' main.log
    nice -n 10 pdftotext -layout main.pdf rebuilt.txt
)
nice -n 10 pdftotext -layout paper/main.pdf "$scratch/shipped.txt"
cmp "$scratch/rebuilt.txt" "$scratch/shipped.txt"
echo 'PASS 5 exact logs, clean build and matching PDF text.'
