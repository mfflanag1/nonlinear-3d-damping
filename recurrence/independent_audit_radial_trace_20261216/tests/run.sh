#!/bin/sh
# Sequential runner: one script at a time, nice 10, single-threaded BLAS, -B -I.
# Usage: sh tests/run.sh <name>   (runs tests/<name>.py, writes logs/<name>.log)
set -eu
A=/Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_radial_trace_20261216
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
export TMPDIR="$A/tmp"
# refuse to start if any other python run from this audit is alive (no overlap)
if pgrep -f "$A/tests/.*\.py" >/dev/null 2>&1; then echo "another audit test is running; refusing" >&2; exit 3; fi
name=$1
log="$A/logs/$name.log"
cd "$A/tmp"
start=$(date -u +%Y-%m-%dT%H:%M:%SZ)
set +e
nice -n 10 /Users/maxf/miniforge3/bin/python3 -B -I "$A/tests/$name.py" > "$log" 2>&1
rc=$?
set -e
end=$(date -u +%Y-%m-%dT%H:%M:%SZ)
printf '\n[run.sh] %s start=%s end=%s exit=%s\n' "$name" "$start" "$end" "$rc" >> "$log"
tail -4 "$log"
exit $rc
