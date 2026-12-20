#!/bin/sh
set -eu
CDPATH='' cd "$(dirname "$0")/.."
export LC_ALL=C LANG=C TZ=UTC PYTHONDONTWRITEBYTECODE=1
export HOME="$PWD" TMPDIR="$PWD" TMP="$PWD" TEMP="$PWD" XDG_CACHE_HOME="$PWD"
exec python3 -I -B -W error verify/replay.py "$@"
