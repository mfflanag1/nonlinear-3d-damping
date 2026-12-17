#!/bin/sh
set -eu
export PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
export OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python="${FIXED_ANGLE_PYTHON:-/Users/maxf/miniforge3/bin/python3}"
root="$PWD/../work/fixed_angle"
mkdir -p "$root"
export TMPDIR="$(mktemp -d "$root/real.XXXXXXXX")"
nice -n 10 "$python" -B -W error notes/crosscheck.py > "$TMPDIR/real.log"
cmp "$TMPDIR/real.log" notes/crosscheck.log
cat "$TMPDIR/real.log"
