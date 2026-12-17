#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
py="${PYTHON:-python3}"
"$py" -B run_cap.py | tee cap.log
"$py" -B controls.py | tee controls.log
"$py" -B diagnostic.py | tee diagnostic.log
