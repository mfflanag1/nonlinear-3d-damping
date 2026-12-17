# source this from any shell used by the audit
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1 GIT_OPTIONAL_LOCKS=0
out=/Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/independent_audit_forward_xvi_xvii_20261213
export TMPDIR="$out/tmp" MPLCONFIGDIR="$out/tmp" XDG_CACHE_HOME="$out/tmp"
py() { nice -n 10 /Users/maxf/miniforge3/bin/python3 -B "$@"; }
