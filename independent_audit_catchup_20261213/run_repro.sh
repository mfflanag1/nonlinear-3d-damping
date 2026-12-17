#!/bin/sh
. /Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/independent_audit_catchup_20261213/env.sh
C=$W/copy/tree
{ echo "versions: $(/Users/maxf/miniforge3/bin/python3 -c 'import sys,numpy,scipy,sympy,mpmath;print(sys.version.split()[0],numpy.__version__,scipy.__version__,sympy.__version__,mpmath.__version__)') | $(pdflatex --version | head -1) | $(pdftotext -v 2>&1 | head -1)"; } > $W/logs/repro_versions.log
for job in "explicit" "recurrence/review_response" "recurrence/square/twist"; do
  name=$(echo $job | tr '/' '_')
  ( cd $C/$job && date '+start %F %T' && sh verify/reproduce.sh; echo "EXIT $?"; date '+end %F %T' ) > $W/logs/repro_$name.log 2>&1
done
echo ALLDONE > $W/logs/repro_done.flag
