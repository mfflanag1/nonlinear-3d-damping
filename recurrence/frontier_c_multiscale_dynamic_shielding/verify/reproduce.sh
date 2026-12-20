#!/bin/sh
# All application paths are relative to the package root.
set -eu
umask 077
case "$#/$*" in 0/|1/--with-inputs) ;; *) echo "usage: sh verify/reproduce.sh [--with-inputs]" >&2; exit 2 ;; esac
CDPATH='' cd "$(dirname "$0")/.."
export LC_ALL=C TZ=UTC PYTHONDONTWRITEBYTECODE=1 HOME="$PWD" TMPDIR="$PWD" TEMP="$PWD" TMP="$PWD"
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
exec python3 -I -B -W error verify/replay.py "$@"
