#!/bin/bash
# Run from an unpacked copy. All writes stay in this package.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p work
run=$(mktemp -d "$PWD/work/replay.XXXXXXXX")
echo "Fresh run in $run"
export TMPDIR="$run" PYTHONDONTWRITEBYTECODE=1
py=${PYTHON:-python}
cxx=${CXX:-clang++}
workers=${WORKERS:-9}
"$py" --version
"$cxx" --version
# FP diagnostics have no role in the proof decisions.
diagnose() {
    local k=$1
    MODE_ARB_BITS=160 "$py" -BO verify/diagnostic.py "$k" 8 10 > "$run/scan$k.log"
    MODE_ARB_BITS=160 "$py" -BO verify/diagnostic.py "$k" 6 8 outer > "$run/outer$k.log"
}
diagnose 150 & p1=$!
diagnose 200 & p2=$!
MODE_ARB_BITS=160 "$py" -BO verify/focus.py >"$run/focus.log" & p3=$!
for name in low tails; do
    "$cxx" -std=c++17 -DNDEBUG -O3 -ffp-model=strict -ffp-contract=off -Wall -Wextra -Werror -pthread "verify/$name.cpp" -o "$run/$name"
done
"$py" -BO verify/controls.py >"$run/controls.log"
cat "$run/controls.log"
for bits in 160 224; do
    export MODE_ARB_BITS=$bits
    d="$run/$bits"
    mkdir "$d"
    "$py" -BO verify/arb_pass.py "$d" >"$d/arb.log"
    cat "$d/arb.log"
    for key in 150 200; do
        end=560
        if [ "$key" = 200 ]; then end=396; fi
        "$run/low" "$key" "$bits" "$d/$key.bin" 32 16 1024 2 "$end" "$workers" "$d/low$key.txt" | tee -a "$d/cover.log"
        "$run/tails" "$key" "$bits" "$d/$key.bin" "$workers" "$d/tails$key.txt" | tee -a "$d/cover.log"
    done
    "$py" -BO verify/total.py "$d" | tee "$d/total.log"
done
"$py" -BO verify/check_sums.py "$run" | tee "$run/second-sum.log"
wait "$p1"
wait "$p2"
wait "$p3"
for file in "$run"/scan*.log "$run"/outer*.log "$run"/focus.log; do
    grep -E '^FP SUMMARY|^focus summary' "$file"
done
bash verify/supplement.sh "$run"
echo "PASS two exclusion ranges per degree, controls, independent sums and diagnostics"
