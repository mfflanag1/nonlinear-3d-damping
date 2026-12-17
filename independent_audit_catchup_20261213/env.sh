export BASE=/Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping
export W=$BASE/independent_audit_catchup_20261213
export TMPDIR=$W/tmp PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1 MPLCONFIGDIR=$W/cache XDG_CACHE_HOME=$W/cache
py() { nice -n 10 /Users/maxf/miniforge3/bin/python3 -B "$@"; }
