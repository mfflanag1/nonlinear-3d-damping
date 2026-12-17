#!/bin/sh
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
for name in check crossings rotor_checks ellipse_checks dipole_checks work_checks trace_checks
do
  output=$(nice -n 10 /Users/maxf/miniforge3/bin/python3 -B "$name.py")
  printf '%s\n' "$output" | diff -u "$name.log" -
done
