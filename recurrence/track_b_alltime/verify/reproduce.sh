#!/bin/sh
# Default replay builds inside this directory tree and preserves the frozen logs.
set -eu
cd "$(dirname "$0")/.."
export PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
if [ -z "${PYTHON:-}" ]; then
  for candidate in python3 "$HOME/miniforge3/bin/python3"
  do
    if "$candidate" -B -c 'import numpy, scipy, sympy, flint' 2>/dev/null
    then PYTHON=$candidate; break; fi
  done
fi
: "${PYTHON:?set PYTHON to a Python 3 with numpy, scipy, sympy, python-flint}"
export PYTHON
exec "$PYTHON" -B verify/replay.py "$@"
