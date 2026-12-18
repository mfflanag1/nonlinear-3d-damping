#!/bin/bash
# Run from anywhere. Only the bundled records of this study are read.
set -euo pipefail
cd "$(dirname "$0")"
mode=${1:-full}
case "$mode" in full|proof|check) ;; *) echo "usage: $0 [full|proof|check]" >&2; exit 2;; esac
py=${PYTHON:-python}
compiler=${CXX:-clang++}
export WORKERS=${WORKERS:-8}
case "$WORKERS" in [1-9]|10|11|12) ;; *) echo "WORKERS must be 1 to 12" >&2; exit 2;; esac
ulimit -c 0
umask 022
mkdir -p work
run=$(mktemp -d "$PWD/work/replay.XXXXXXXX")
echo "Scratch $run"
export TMPDIR="$run" CLANG_MODULE_CACHE_PATH="$run/modules" LC_ALL=C
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
if test -f ../PACKAGE.sha256; then
    (cd .. && shasum -a 256 -c PACKAGE.sha256) >"$run/package.log"
    echo "PASS package hashes"
fi
"$py" -BO constants.py | tee "$run/constants.log"
if test "$mode" = full; then
    for k in 150 200; do
        MODE_ARB_BITS=160 "$py" -BO scan.py "$k" 16 20 1024 >"$run/scan$k.log"
        grep '^SUMMARY' "$run/scan$k.log"
    done
fi
for exe in infinite ordinary slow traces far degree; do
    if test "$mode" = check && test "$exe" != infinite; then continue; fi
    "$compiler" -O3 -std=c++17 -ffp-model=strict -ffp-contract=off -Wall -Wextra -Werror \
        -DNDEBUG -pthread "$exe.cpp" -o "$run/$exe"
done
for bits in 160 224; do
    export MODE_ARB_BITS="$bits"
    dest=$run/$bits
    mkdir "$dest"
    "$py" -BO controls.py >"$dest/controls.log"
    if test "$mode" = check; then
        cp logs/"$bits"/*.txt "$dest/"
    else
        echo "Arb prerequisites at $bits bits"
        "$py" -BO arb_pass.py "$dest" >"$dest/arb.log"
        for k in 150 200; do
            "$run/degree" "$k" "$bits" "$dest/$k.bin" "$WORKERS" "$dest/degree$k.txt" >"$dest/degree$k.log"
        done
        bash bulk.sh "$run" "$dest" "$bits"
    fi
    "$py" -BO total.py "$dest" | tee "$dest/total.log"
done
"$py" -BO check_sums.py "$run/160" "$run/224" | tee "$run/integers.log"
"$py" -BO reject.py "$run" >"$run/rejections.log"
tail -n 1 "$run/rejections.log"
for bits in 160 224; do
    for name in cells150 cells200 tail150 tail200; do
        cmp "$run/$bits/$name.tsv" "logs/$bits/$name.tsv"
    done
done
echo "PASS regenerated ledgers agree with archive"
if test "$mode" = full; then
    bash build_paper.sh "$run/tex" "$run" | tee "$run/paper.log"
fi
echo "PASS $mode"
