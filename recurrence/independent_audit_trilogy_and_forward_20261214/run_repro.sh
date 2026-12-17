#!/bin/zsh
W=/Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_trilogy_and_forward_20261214
export TMPDIR=$W/tmp PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
for d in casimirs stability periodic_revision current_rigidity feedback; do
  cd $W/copy/$d
  echo "START $d $(date -u +%FT%TZ)" > $W/repro/$d.log
  nice -n 10 sh verify/reproduce.sh >> $W/repro/$d.log 2>&1; rc=$?
  echo "EXIT $rc $(date -u +%FT%TZ)" >> $W/repro/$d.log
done
echo ALLDONE > $W/repro/DONE
