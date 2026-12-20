#!/bin/sh
# Offline and serial. All transient files stay within the package.
set -eu
CDPATH='' cd "$(dirname "$0")/.."
export LC_ALL=C TZ=UTC
export PYTHONDONTWRITEBYTECODE=1 PYTHONNOUSERSITE=1
export OMP_THREAD_LIMIT=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1
export BLIS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 RAYON_NUM_THREADS=1 GOTO_NUM_THREADS=1
export TMPDIR="$PWD" TMP="$PWD" TEMP="$PWD" XDG_CACHE_HOME="$PWD" HOME="$PWD"
interpreter=${PYTHON:-python3}
"$interpreter" -I -B -W error verify/guard.py package
case "${1:-}" in
    --with-inputs) "$interpreter" -I -B -W error verify/guard.py inputs ;;
    '') ;;
    *) echo "usage: sh verify/reproduce.sh [--with-inputs]" >&2; exit 2 ;;
esac
work=$(mktemp -d "$PWD/.replay.XXXXXXXX")
remove_action_replay_directory() {
    case "$work" in
        "$PWD"/.replay.????????) "$interpreter" -I -B -W error verify/guard.py cleanup "$work" ;;
        *) exit 2 ;;
    esac
}
trap remove_action_replay_directory EXIT
trap 'exit 1' HUP INT TERM
export TMPDIR="$work" TMP="$work" TEMP="$work" XDG_CACHE_HOME="$work" HOME="$work"
for check in identities falsify; do
    "$interpreter" -I -B -W error "verify/$check.py" > "$work/$check.log"
    cmp "$work/$check.log" "verify/$check.log"
    tail -1 "$work/$check.log"
done
sh verify/build.sh "$work"
"$interpreter" -I -B -W error verify/guard.py build "$work"
if test "${1:-}" = --with-inputs; then
    "$interpreter" -I -B -W error verify/guard.py inputs
fi
remove_action_replay_directory
trap - EXIT HUP INT TERM
export TMPDIR="$PWD" TMP="$PWD" TEMP="$PWD" XDG_CACHE_HOME="$PWD" HOME="$PWD"
"$interpreter" -I -B -W error verify/guard.py package
echo "Serial replay passed. Diagnostics supply no proof inputs."
