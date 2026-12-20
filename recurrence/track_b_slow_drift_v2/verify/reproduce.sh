#!/bin/sh
# Offline and sequential. Locate an installed interpreter before starting the replay.
set -eu
cd "$(dirname "$0")/.."
export PYTHONDONTWRITEBYTECODE=1 TMPDIR="$PWD" TMP="$PWD" TEMP="$PWD"
export XDG_CACHE_HOME="$PWD" OMP_NUM_THREADS=1 OMP_THREAD_LIMIT=1
export OPENBLAS_NUM_THREADS=1 GOTO_NUM_THREADS=1 BLIS_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export RAYON_NUM_THREADS=1
if [ -z "${PYTHON:-}" ]; then
    for exe in python3 "$HOME/miniforge3/bin/python3"; do
        if [ "${1:-}" = --pdf ] || "$exe" -I -B -c 'import sympy' 2>/dev/null; then
            PYTHON="$exe"
            break
        fi
    done
fi
: "${PYTHON:?Set PYTHON to an installed Python 3 with SymPy}"
exec "$PYTHON" -I -B verify/replay.py "$@"
