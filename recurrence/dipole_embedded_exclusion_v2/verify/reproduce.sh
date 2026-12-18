#!/bin/bash
# Offline replay. Rebuild into a fresh local scratch tree without replacing the archived evidence.
set -euo pipefail
cd "$(dirname "$0")/.."
export LC_ALL=C PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OMP_NUM_THREADS=1
mkdir -p work
run=$(mktemp -d "$PWD/work/replay.XXXXXXXX")
export TMPDIR=$run
export CLANG_MODULE_CACHE_PATH=$run/modules
py=${PYTHON:-python}
cc=${CXX:-clang++}
jobs=${WORKERS:-8}
echo "Replay directory $run"
mode=${1:-full}
case "$mode" in
  full|proof|check) ;;
  *) echo "Usage: verify/reproduce.sh [full|proof|check]" >&2; exit 1;;
esac
if [ -f PACKAGE.sha256 ]; then shasum -a 256 -c PACKAGE.sha256 >"$run/hash.log"; fi
if [ "$mode" = full ]; then
    scans=()
    for k in 150 200; do
        MODE_ARB_BITS=160 "$py" -BO verify/scan.py "$k" 22 20 120 448 >"$run/scan$k.log" &
        scans+=($!)
    done
fi
"$cc" --version | head -n 1
for program in positive traces middle far infinite moment; do
    "$cc" -O3 -std=c++17 -ffp-model=strict -ffp-contract=off -Wall -Wextra -Werror -DNDEBUG -pthread "verify/$program.cpp" -o "$run/$program"
done
for bits in 160 224; do
    export MODE_ARB_BITS=$bits
    dest=$run/$bits
    mkdir -p "$dest"
    "$py" -BO verify/controls.py >"$dest/controls.log"
    if [ "$mode" != check ]; then "$py" -BO verify/markers.py >"$dest/markers.log"; fi
    if [ "$mode" = check ]; then
        cp verify/logs/"$bits"/*.txt "$dest/"
    else
        echo "Arb profile and geometry at $bits bits"
        "$py" -BO verify/arb_pass.py "$dest" >"$dest/arb.log"
        for k in 150 200; do
            if [ "$k" = 150 ]; then
                left=123; cut=288; change=250; m=5; top=17
            else
                left=88; cut=168; change=180; m=8; top=27
            fi
            bin=$dest/$k.bin
            basis=$dest/$k.s
            "$py" -BO verify/static.py "$k" "$basis" 128 16 >"$dest/basis$k.log"
            echo "Signed moment, static and positive excess for $k at $bits bits"
            "$run/moment" "$k" "$bits" "$bin" "$basis" 64 32 512 "$change" "$jobs" "$dest/signed$k.txt" >"$dest/moment$k.log"
            "$run/positive" "$k" "$bits" "$bin" 32 32 512 4 "$jobs" 1024 "$left" "$cut" "$dest/low$k.txt" >"$dest/low$k.log"
            "$run/traces" "$k" "$bits" "$bin" "$basis" 1024 1024 "$left" "$cut" 384 "$jobs" "$dest/rows$k.txt" >"$dest/rows$k.log"
            "$run/positive" "$k" "$bits" "$bin" 64 64 512 "$m" "$jobs" 512 "$((cut/2))" 288 "$dest/centre$k.txt" >"$dest/centre$k.log"
            "$run/traces" "$k" "$bits" "$bin" "$basis" 512 512 "$((cut/2))" 288 512 "$jobs" "$dest/rc$k.txt" >"$dest/rc$k.log"
            echo "Kinetic and frequency integrals for $k at $bits bits"
            "$run/middle" "$k" "$bits" "$bin" 32 32 512 "$top" "$jobs" 256 144 512 "$dest/kinetic$k.txt" >"$dest/kinetic$k.log"
            "$run/far" "$k" "$bits" "$bin" 64 512 16 "$jobs" 128 "$dest/far$k.txt" >"$dest/far$k.log"
            "$run/infinite" "$k" "$bits" "$bin" "$jobs" "$dest/inf$k.txt"
        done
    fi
    "$py" -BO verify/total.py "$dest" >"$dest/total.log"
    grep 'continuity' "$dest/total.log"
done
"$py" -BO verify/check_sums.py "$run/160" "$run/224" | tee "$run/integers.log"
"$py" -BO verify/reject.py "$run" | tee "$run/rejections.log"
for k in 150 200; do
    cmp "$run/160/cells$k.tsv" "$run/224/cells$k.tsv"
    cmp "$run/160/tail$k.txt" "$run/224/tail$k.txt"
    if [ "$mode" = check ]; then
        for bits in 160 224; do
            cmp "$run/$bits/cells$k.tsv" "verify/logs/$bits/cells$k.tsv"
            cmp "$run/$bits/tail$k.txt" "verify/logs/$bits/tail$k.txt"
        done
    fi
done
if [ "$mode" != check ]; then bash verify/challenge.sh "$run" "$jobs"; fi
if [ "$mode" = full ]; then
    for pid in "${scans[@]}"; do wait "$pid"; done
    for k in 150 200; do tail -n 1 "$run/scan$k.log"; done
    bash verify/build_paper.sh "$run/tex" "$run"
fi
echo "PASS $mode"
