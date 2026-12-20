#!/bin/sh
set -eu
CDPATH="" cd "$(dirname "$0")/.."
export TMPDIR="$PWD" TMP="$PWD" TEMP="$PWD" HOME="$PWD" XDG_CACHE_HOME="$PWD"
export TZ=UTC LC_ALL=C PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
exec python3 -I -B -W error verify/replay.py "$@"
