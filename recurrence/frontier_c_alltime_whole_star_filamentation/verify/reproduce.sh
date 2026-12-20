#!/bin/sh
set -eu
CDPATH='' cd "$(dirname "$0")/.."
export LC_ALL=C TZ=UTC PYTHONDONTWRITEBYTECODE=1 MODE_ARB_BITS=160
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
exec python -I -B -W error verify/replay.py "$@"
