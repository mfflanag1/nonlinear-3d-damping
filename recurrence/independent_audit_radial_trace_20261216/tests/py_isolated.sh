#!/bin/sh
# Interpreter wrapper handed to verify/reproduce.sh via RADIAL_TRACE_PYTHON.
# reproduce.sh calls: "$py" -B -W error verify/<name>.py   (args $1..$4)
# We run the script under -B -I -W error.  -I drops cwd/script dir from sys.path and ignores PYTHON* env vars;
# the shipped scripts import a sibling module (from star import Star), so ONLY the script's own directory is
# re-inserted.  This is the one documented deviation from a bare "python3 -B -I".
[ "$1" = "-B" ] && [ "$2" = "-W" ] && [ "$3" = "error" ] && [ $# -eq 4 ] || { echo "py_isolated.sh: unexpected args: $*" >&2; exit 64; }
exec /Users/maxf/miniforge3/bin/python3 -B -I -W error -c 'import sys, os, runpy
p = sys.argv[1]
sys.path.insert(0, os.path.dirname(os.path.abspath(p)))
sys.argv = [p]
runpy.run_path(p, run_name="__main__")' "$4"
