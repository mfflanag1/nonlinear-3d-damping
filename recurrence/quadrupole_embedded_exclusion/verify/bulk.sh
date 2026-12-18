#!/bin/bash
# Called from verify/, with scratch directory and output directory as arguments.
set -euo pipefail
bin=$1
dest=$2
bits=$3
jobs=${WORKERS:-8}
py=${PYTHON:-python}
export MODE_ARB_BITS=$bits
for k in 150 200; do
    file=$bin/$bits/$k.bin
    basis=$bin/$bits/$k.basis
    echo "Geometry and slow cover, k-code $k, $bits bits"
    "$bin/infinite" "$k" "$bits" "$file" "$jobs" "$dest/inf$k.txt" > "$dest/inf$k.log"
    "$bin/slow" "$k" "$bits" "$file" 64 256 "$jobs" 8192 1536 "$dest/slow$k.txt" > "$dest/slow$k.log"
    echo "Trace and ordinary bounds, k-code $k, $bits bits"
    "$py" -BO static.py "$k" "$basis" 128 16 > "$dest/basis$k.log"
    "$bin/traces" "$k" "$bits" "$file" "$basis" 1024 512 96 576 512 "$jobs" "$dest/trace$k.txt" > "$dest/trace$k.log"
    "$bin/ordinary" "$k" "$bits" "$file" 64 32 256 "$jobs" 256 0 288 "$dest/low$k.txt" > "$dest/low$k.log"
    "$bin/ordinary" "$k" "$bits" "$file" 64 32 256 "$jobs" 256 288 512 "$dest/kin$k.txt" > "$dest/kin$k.log"
    echo "Frequency integration, k-code $k, $bits bits"
    "$bin/far" "$k" "$bits" "$file" 64 256 16 "$jobs" 128 "$dest/far$k.txt" > "$dest/far$k.log"
done
