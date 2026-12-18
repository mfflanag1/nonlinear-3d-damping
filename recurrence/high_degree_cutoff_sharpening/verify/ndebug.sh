#!/bin/bash
set -euo pipefail
replay=${1:?Pass the directory printed by a full replay}
out=$(mktemp -d "$replay/challenge.XXXXXXXX")
for k in 150 200; do
    for bits in 160 224; do
        if "$replay/probe" "$k" "$bits" "$replay/$((384-bits))/$k.bin" >"$out/wrong.log" 2>&1; then exit 1; fi
        grep -Fx 'FAILED wrong table' "$out/wrong.log" >/dev/null
        echo "PASS star $k verifier $bits rejects swapped precision table"
    done
done
if "$replay/bands" 150 160 "$replay/160/200.bin" 1 "$out/unused.txt" >"$out/wrong.log" 2>&1; then exit 1; fi
grep -Fx 'FAILED wrong table' "$out/wrong.log" >/dev/null
echo 'PASS production binary rejects incorrect star'
if "$replay/bands" 150 160 "$replay/160/150.bin" 0 "$out/unused.txt" >"$out/wrong.log" 2>&1; then exit 1; fi
grep -Fx 'FAILED mesh settings' "$out/wrong.log" >/dev/null
echo 'PASS production binary rejects zero workers'
