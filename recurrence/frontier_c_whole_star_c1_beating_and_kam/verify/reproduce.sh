#!/bin/sh
# Serial, offline, with only package-local scratch space.
set -eu
CDPATH='' cd "$(dirname "$0")/.."
export HOME="$PWD" TMPDIR="$PWD" TMP="$PWD" TEMP="$PWD" XDG_CACHE_HOME="$PWD"
export LC_ALL=C TZ=UTC PYTHONDONTWRITEBYTECODE=1 VECLIB_MAXIMUM_THREADS=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
exec python3 -I -B -W error verify/replay.py "$@"
