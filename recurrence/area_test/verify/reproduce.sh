#!/bin/sh
set -eu
export PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
root="$PWD"
mkdir -p ../work/area_test
work=$(mktemp -d "$PWD/../work/area_test/check.XXXXXX")
export TMPDIR="$work"
python=/Users/maxf/miniforge3/bin/python3
check_area_sources() {
    (cd .. && nice -n 10 shasum -a 256 -c "$root/notes/START.sha256" >/dev/null)
}
check_area_sources
cp ../chains/paper/main.tex "$work/copy.tex"
(cd "$work" && nice -n 10 patch -s copy.tex < "$root/notes/chains-lemma6.patch")
for name in area tune dual; do
    nice -n 10 "$python" -B -W error "verify/$name.py" > "$work/$name.log"
    cmp "$work/$name.log" "verify/$name.log"
    tail -1 "$work/$name.log"
done
check_area_sources
echo "PASS input pins, patch on copy and all three logs"
