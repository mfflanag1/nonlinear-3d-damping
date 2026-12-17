#!/bin/sh
# From the top of a clean extraction run sh review.sh.
set -eu
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
export NUMEXPR_NUM_THREADS=1 PYTHONOPTIMIZE=0 PYTHONDONTWRITEBYTECODE=1
base=$PWD
package="$base/recurrence"
nice -n 10 shasum -a 256 -c CONTENTS.sha256 >/dev/null
mkdir -p "$package/work"
work=$(mktemp -d "$package/work/full.XXXXXXXX")
export TMPDIR="$work"
for paper in periodic casimirs inward nested annular intervals moments twistmap occupation field_review;do
  echo "===== $paper ====="
  (cd "$package/$paper"
    # Select the local interpreter without altering any of the pinned scripts.
    sed 's|^py=.*|py=python3|' verify/reproduce.sh >"$work/$paper.sh"
    sh "$work/$paper.sh"
  )
done
nice -n 10 shasum -a 256 -c CONTENTS.sha256 >/dev/null
echo 'PASS complete extraction, all manuscripts and the reading volume'
