#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/.."
mode=${1:-full}
case "$mode" in quick|full) ;; *) echo 'Choose quick or full' >&2; exit 2;; esac
mkdir -p work
out=$(mktemp -d "$PWD/work/replay.XXXXXXXX")
echo "Replay directory $out"
export TMPDIR="$out" CLANG_MODULE_CACHE_PATH="$out/modules"
if test -f PACKAGE.sha256; then
    shasum -a 256 -c PACKAGE.sha256 >"$out/manifest.log"
    echo "PASS package"
fi
py=${PYTHON:-python}
if test "$mode" = full; then
    for p in bands probe rate_probe; do
        "${CXX:-clang++}" -O3 -std=c++17 -ffp-model=strict -ffp-contract=off -Wall -Wextra -Werror -DNDEBUG -pthread -Iverify "verify/$p.cpp" -o "$out/$p"
    done
    for bits in 160 224; do
        export MODE_ARB_BITS="$bits"
        d="$out/$bits"
        mkdir -p "$d"
        "$py" -BO verify/arb_pass.py "$d" >"$d/arb.log"
        grep 'PASS interval prerequisites' "$d/arb.log"
        for k in 150 200; do
            "$out/probe" "$k" "$bits" "$d/$k.bin" >"$d/probe$k.txt"
            "$py" -BO verify/spot.py "$k" "$d/probe$k.txt" >"$d/spot$k.log"
            grep PASS "$d/spot$k.log"
            "$out/rate_probe" "$k" "$bits" "$d/$k.bin" >"$d/rates$k.txt"
            "$py" -BO verify/derivatives.py "$k" "$d/rates$k.txt" >"$d/derivatives$k.log"
            tail -n 1 "$d/derivatives$k.log"
            "$out/bands" "$k" "$bits" "$d/$k.bin" "${WORKERS:-12}" "$d/radial$k.txt" 2>"$d/bands$k.log"
            "$py" -BO verify/assemble.py "$d" "$k" >"$d/assemble$k.log"
            tail -n 1 "$d/assemble$k.log"
        done
    done
    "$py" -BO verify/archive.py compare "$out" >"$out/archive.log"
    echo 'PASS comparison with archived exports'
else
    "$py" -BO verify/archive.py unpack "$out" >"$out/archive.log"
fi
"$py" -BO verify/check_sums.py "$out/160" "$out/224" >"$out/integers.log"
grep -E 'endpoints|Identical' "$out/integers.log"
MODE_ARB_BITS=160 "$py" -BO verify/controls.py "$out/160" >"$out/controls.log"
grep 'PASS' "$out/controls.log"
bash verify/build_paper.sh "$out/a"
bash verify/build_paper.sh "$out/b"
cmp "$out/a/main.pdf" "$out/b/main.pdf"
cmp "$out/a/main.pdf" paper/main.pdf
echo "PASS $mode"
