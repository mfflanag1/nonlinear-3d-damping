#!/bin/zsh
# usage: run.sh testname   -> logs to tests/logs/testname.log
W=/Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_trilogy_and_forward_20261214
mkdir -p $W/tests/logs
export TMPDIR=$W/tmp PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 MPLCONFIGDIR=$W/tmp
cd $W/tests
{ echo "# $1 $(date -u +%FT%TZ)"; nice -n 10 /Users/maxf/miniforge3/bin/python3 -B $1.py; echo "# exit $? $(date -u +%FT%TZ)"; } > logs/$1.log 2>&1
tail -${2:-60} logs/$1.log
