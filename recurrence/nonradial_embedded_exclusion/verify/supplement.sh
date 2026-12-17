#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
py=${PYTHON:-python}
run=$1
export MODE_ARB_BITS=160
"$py" -BO verify/overlap.py 150 "$run/outer150.log" >"$run/overlap150.log" & left=$!
"$py" -BO verify/overlap.py 200 "$run/outer200.log" >"$run/overlap200.log" & right=$!
wait "$left"
wait "$right"
for k in 150 200; do
    grep '^overlap summary' "$run/overlap$k.log"
done
