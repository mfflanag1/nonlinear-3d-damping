#!/bin/bash
# An optional second Galerkin grid with increased orbit, field and harmonic resolution.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p work
out=$(mktemp -d "$PWD/work/refined.XXXXXXXX")
export MODE_ARB_BITS=224 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
export TMPDIR=$out
echo "Diagnostics in $out"
for star in 150 200; do
    "${PYTHON:-python}" -BO verify/scan.py "$star" 28 28 160 576 >"$out/refined$star.log"
    tail -n 1 "$out/refined$star.log"
done
