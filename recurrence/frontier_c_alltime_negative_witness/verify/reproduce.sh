#!/bin/sh
# Offline and serial. All scratch files live under the package root.
set -eu
CDPATH='' cd "$(dirname "$0")/.."
export HOME="$PWD" XDG_CACHE_HOME="$PWD" TMPDIR="$PWD" TMP="$PWD" TEMP="$PWD"
export TZ=UTC LC_ALL=C PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OMP_THREAD_LIMIT=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
exec python3 -I -B -W error verify/replay.py "$@"
