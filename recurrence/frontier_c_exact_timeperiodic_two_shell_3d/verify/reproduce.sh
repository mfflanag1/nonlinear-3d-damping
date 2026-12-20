#!/bin/sh
set -eu
CDPATH='' cd "$(dirname "$0")/.."
export LC_ALL=C TZ=UTC HOME="$PWD" TMPDIR="$PWD" TMP="$PWD" TEMP="$PWD"
export XDG_CACHE_HOME="$PWD" PYTHONDONTWRITEBYTECODE=1
exec python3 -I -B -W error verify/replay.py "$@"
