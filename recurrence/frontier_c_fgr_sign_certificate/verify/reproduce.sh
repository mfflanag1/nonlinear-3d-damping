#!/bin/sh
# Single-thread, offline. All build and cache directories are package-local.
set -eu
CDPATH='' cd "$(dirname "$0")/.."
export LC_ALL=C TZ=UTC PYTHONDONTWRITEBYTECODE=1 PYTHONNOUSERSITE=1
export OMP_NUM_THREADS=1 OMP_THREAD_LIMIT=1 OPENBLAS_NUM_THREADS=1
export MKL_NUM_THREADS=1 BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 VECLIB_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1 RAYON_NUM_THREADS=1 GOTO_NUM_THREADS=1
export TMPDIR="$PWD" TEMP="$PWD" TMP="$PWD" XDG_CACHE_HOME="$PWD" HOME="$PWD"
exec python3 -I -B -W error verify/replay.py "$@"
