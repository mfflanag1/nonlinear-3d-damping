#!/bin/sh
# Run one or more audit tests sequentially with the mandated hygiene.
# Usage: sh tests/run.sh t01_exponent_ledgers [t02_... ...]   (from the audit dir)
set -u
A=$(cd "$(dirname "$0")/.." && pwd)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$A/tmp"
export MPLCONFIGDIR="$A/tmp"
PY=/Users/maxf/miniforge3/bin/python3
status=0
for t in "$@"; do
  log="$A/logs/$t.log"
  start=$(date +%s)
  nice -n 10 "$PY" -B -I "$A/tests/$t.py" > "$log" 2>&1
  rc=$?
  end=$(date +%s)
  echo "exit=$rc wall=$((end-start))s" >> "$log"
  echo "$t: exit=$rc wall=$((end-start))s :: $(grep -E 'SUMMARY' "$log" | tail -1)"
  [ $rc -ne 0 ] && status=1
done
exit $status
