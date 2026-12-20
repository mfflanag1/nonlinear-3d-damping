#!/bin/sh
set -eu
CDPATH='' cd "$(dirname "$0")/.."
export LC_ALL=C TZ=UTC PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export NUMEXPR_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export TMPDIR="." TEMP="." TMP="." HOME="." XDG_CACHE_HOME="."
exec python3 -I -B -W error verify/replay.py "$@"
