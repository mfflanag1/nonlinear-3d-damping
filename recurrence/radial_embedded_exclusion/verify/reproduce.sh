#!/bin/bash
# Rebuild all certificates from the differential equation. No network access.
set -euo pipefail
cd "$(dirname "$0")/.."
python_bin=${PYTHON:-python}
cxx=${CXX:-clang++}
workers=${WORKERS:-9}
mkdir -p work
run=$(mktemp -d "$PWD/work/replay.XXXXXXXX")
echo "Fresh run in $run"
export TMPDIR="$run" PYTHONDONTWRITEBYTECODE=1
"$python_bin" -V
"$cxx" --version
"$cxx" -std=c++17 -O3 -ffp-model=strict -ffp-contract=off -Wall -Wextra -pthread verify/cover.cpp -o "$run/cover"
"$python_bin" -BO verify/controls.py >"$run/controls.log"
cat "$run/controls.log"
for bits in 160 224; do
    export MODE_ARB_BITS=$bits
    d="$run/$bits"
    mkdir "$d"
    "$python_bin" -BO verify/arb_pass.py "$d" >"$d/arb.log"
    cat "$d/arb.log"
    for key in 200 150; do
        "$run/cover" "$key" "$bits" "$d/$key.bin" 32 32 32 512 8 "$workers" "$d/$key.txt" | tee -a "$d/cover.log"
    done
    "$python_bin" -BO verify/total.py "$d" >"$d/total.log"
    cat "$d/total.log"
done
for k in 150 200; do
    tail -n +2 "$run/160/$k.txt" >"$run/first"
    tail -n +2 "$run/224/$k.txt" >"$run/second"
    cmp "$run/first" "$run/second"
done
export MODE_ARB_BITS=160
for k in 150 200; do
    for n in 10 14; do
        log="$run/scan-$k-$n.log"
        "$python_bin" -BO verify/scan.py "$k" "$n" "$((n/2+4))" >"$log"
        tail -n 1 "$log"
    done
done
echo "PASS both precisions, identical dyadic response rows, controls and FP diagnostics"
