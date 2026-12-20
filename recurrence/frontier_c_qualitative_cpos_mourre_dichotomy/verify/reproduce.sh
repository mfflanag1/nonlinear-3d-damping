#!/bin/sh
set -eu
CDPATH='' cd "$(dirname "$0")/.."
export LC_ALL=C TZ=UTC PYTHONDONTWRITEBYTECODE=1
export HOME="$PWD" TMPDIR="$PWD" TEMP="$PWD" TMP="$PWD" XDG_CACHE_HOME="$PWD"
export SOURCE_DATE_EPOCH=1797724800 FORCE_SOURCE_DATE=1
exec python3 -I -B -W error verify/replay.py "$@"
