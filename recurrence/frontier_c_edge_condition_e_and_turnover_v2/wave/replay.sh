#!/bin/sh
# Called from the package root with a pre-existing local build directory.
set -eu
export LC_ALL=C
export PYTHONDONTWRITEBYTECODE=1
export VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
d=$(cd "$1" && pwd -P)
tmp="$d/wave"
mkdir -p "$tmp"
export TMPDIR="$tmp"
PY=${WAVE_PYTHON:-/Users/maxf/miniforge3/bin/python}
if ! test -x "$PY"; then PY=python; fi
cc -std=gnu17 -O3 -fno-fast-math -ffp-contract=off -fcx-limited-range \
    -Wall -Wextra -Werror -dynamiclib wave/kick.c -o "$tmp/kick.dylib"
"$PY" -B wave/start.py wave/start.dat > "$tmp/run.log"
"$PY" -B wave/experiment.py "$tmp" >> "$tmp/run.log"
"$PY" -B wave/reconstruct.py "$tmp/traces.npz" >> "$tmp/run.log"
cmp "$tmp/run.log" wave/reference.log
cmp "$tmp/work.dat" wave/work.dat
cat "$tmp/run.log"
