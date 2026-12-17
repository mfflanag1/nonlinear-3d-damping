#!/bin/sh
# Usage: sh tests/run_one.sh tNN_name   (run from audit dir; strictly one at a time)
set -eu
A=$(cd "$(dirname "$0")/.." && pwd)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1 TMPDIR="$A/tmp/tmpdir" MPLCONFIGDIR="$A/tmp/mpl"
cd "$A/tmp"
{ echo "# $1  start $(date -u '+%Y-%m-%dT%H:%M:%SZ')"; 
  /usr/bin/time -p nice -n 10 /Users/maxf/miniforge3/bin/python3 -B -I "$A/tests/$1.py" 2>&1;
  echo "# exit=$? end $(date -u '+%Y-%m-%dT%H:%M:%SZ')"; } > "$A/logs/$1.log" 2>&1
tail -n 25 "$A/logs/$1.log"
