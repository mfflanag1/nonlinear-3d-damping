#!/bin/bash
# Challenge the live C++ verifier, using fresh binary inputs in a replay tree.
set -euo pipefail
cd "$(dirname "$0")/.."
run=$1
jobs=$2
py=${PYTHON:-python}
cc=${CXX:-clang++}
export TMPDIR=$run CLANG_MODULE_CACHE_PATH=$run/modules
flags=(-O3 -std=c++17 -ffp-model=strict -ffp-contract=off -Wall -Wextra -Werror -DNDEBUG -pthread -Iverify)
"$py" -BO verify/no_trace.py generate "$run"
"$cc" "${flags[@]}" "$run/no_trace.cpp" -o "$run/no_trace"
"$cc" "${flags[@]}" verify/probe.cpp -o "$run/probe"
pids=()
for bits in 160 224; do
    export MODE_ARB_BITS=$bits
    d=$run/$bits
    mkdir -p "$run/mutant/$bits"
    "$run/no_trace" 200 "$bits" "$d/200.bin" "$d/200.s" 1024 1024 88 168 384 "$jobs" "$run/mutant/$bits/rows200.txt" >"$run/mutant/$bits/run.log"
    "$py" -BO verify/no_trace.py test "$run" | tee "$d/mutant.log"
    for key in 150 200; do
        "$run/probe" "$key" "$bits" "$d/$key.bin" >"$d/probe$key.txt"
        "$py" -BO verify/spot.py "$key" "$d/probe$key.txt"  >"$d/spot$key.log" &
        pids+=($!)
    done
done
for pid in "${pids[@]}"; do wait "$pid"; done
for bits in 160 224; do
    for key in 150 200; do cat "$run/$bits/spot$key.log"; done
done
