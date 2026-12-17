#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
mkdir -p ../../../../work/return_cost/wind/hull
log=../../../../work/return_cost/wind/hull/check.log
/Users/maxf/miniforge3/bin/python3 -B check.py > "$log" || { cat "$log"; exit 1; }
sh build.sh >> "$log" || { cat "$log"; exit 1; }
cat "$log"
cp "$log" checks.log
