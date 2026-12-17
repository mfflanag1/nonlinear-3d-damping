#!/bin/sh
# Run ONE audit test, strictly in the foreground (never in parallel), with the
# required compute hygiene. Usage: sh tests/run_one.sh tNN_name   (from audit dir)
set -u
AUDIT=$(cd "$(dirname "$0")/.." && pwd)
name=$1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$AUDIT/tmp" MPLCONFIGDIR="$AUDIT/tmp/mpl"
if pgrep -f "$AUDIT/tests/t[0-9]" >/dev/null 2>&1; then
  echo "REFUSING: another audit test is running" >&2; exit 3
fi
start=$(date +%s)
nice -n 10 /Users/maxf/miniforge3/bin/python3 -B -I "$AUDIT/tests/$name.py" > "$AUDIT/logs/$name.log" 2>&1
rc=$?
end=$(date +%s)
echo "exit=$rc wall=$((end-start))s" >> "$AUDIT/logs/$name.log"
tail -3 "$AUDIT/logs/$name.log"
exit $rc
