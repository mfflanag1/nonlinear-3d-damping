#!/bin/sh
# This replay writes only inside a fresh temporary directory in this packet.
set -eu
umask 077
case "$#/$*" in
  0/|1/--with-inputs) ;;
  *) echo "usage: sh verify/reproduce.sh [--with-inputs]" >&2; exit 2 ;;
esac
CDPATH='' cd "$(dirname "$0")/.."
export PATH="$PATH:/Library/TeX/texbin:/opt/homebrew/bin"
export LC_ALL=C TZ=UTC PYTHONDONTWRITEBYTECODE=1
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export HOME="$PWD" TMPDIR="$PWD" TMP="$PWD" TEMP="$PWD" XDG_CACHE_HOME="$PWD"
exec python3 -I -B -W error verify/replay.py "$@"
