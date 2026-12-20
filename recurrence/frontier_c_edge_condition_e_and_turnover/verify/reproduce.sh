#!/bin/sh
# Offline, always serial. Only a temporary subdirectory of this package is written.
set -eu
umask 077
CDPATH='' cd "$(dirname "$0")/.."
export LC_ALL=C TZ=UTC PYTHONDONTWRITEBYTECODE=1
export HOME="$PWD" TMPDIR="$PWD" TMP="$PWD" TEMP="$PWD"
exec python3 -IB -W error verify/check.py "$@"
