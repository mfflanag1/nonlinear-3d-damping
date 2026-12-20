#!/bin/sh
set -eu
CDPATH='' cd "$(dirname "$0")/.."
export HOME="$PWD" TMPDIR="$PWD" TMP="$PWD" TEMP="$PWD" XDG_CACHE_HOME="$PWD"
export TZ=UTC LC_ALL=C PYTHONDONTWRITEBYTECODE=1
exec python3 -I -B -W error verify/replay.py "$@"
