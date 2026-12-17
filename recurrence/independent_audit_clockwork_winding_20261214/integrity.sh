#!/bin/sh
# usage: integrity.sh BASE  (prints to stdout)
BASE="$1"; cd "$BASE" || exit 2
echo "== integrity check $(date -u +%Y-%m-%dT%H:%M:%SZ) BASE=$BASE"
rc=0
chk() { got=$(shasum -a 256 "$2" | cut -d' ' -f1); if [ "$got" = "$1" ]; then echo "PINNED OK  $2 $got"; else echo "PINNED MISMATCH $2 got=$got want=$1"; rc=1; fi; }
chk fcbda6223461a04eaf989e5c9bc3171d834367440a141f08b027857f6a4c1876 clockwork/verify/SHA256SUMS
chk 57d7c92da4faea0506e5ff60235935bbb052bdf2a2130f5360335e2d96ee25ce winding/verify/SHA256SUMS
for d in clockwork winding; do
  echo "-- $d/verify/SHA256SUMS entries (relative to $d/)"
  (cd $d && shasum -a 256 -c verify/SHA256SUMS) || rc=1
  echo "-- $d/verify/inputs.sha256 contents"
  cat $d/verify/inputs.sha256
  for root in "$d" "$d/verify" "." ; do
    if (cd $root && shasum -a 256 -c "$BASE/$d/verify/inputs.sha256" >/dev/null 2>&1); then echo "-- inputs.sha256 verifies relative to $root:"; (cd $root && shasum -a 256 -c "$BASE/$d/verify/inputs.sha256"); found=1; break; fi
  done
  [ "$found" = 1 ] || { echo "inputs.sha256 for $d did NOT verify under any tried root"; rc=1; }
  found=0
  echo "-- unpinned context: hashes of TeX/PDF"
  shasum -a 256 $d/paper/main.tex $d/paper/main.pdf $d/rate/main.tex $d/rate/main.pdf 2>/dev/null
  for m in PACKAGE.sha256 RECEIPT.sha256; do echo "-- $d/$m (unpinned manifest)"; (cd $d && shasum -a 256 -c $m 2>&1) || echo "NOTE: $d/$m had failures (unpinned)"; done
done
echo "== overall rc=$rc $(date -u +%Y-%m-%dT%H:%M:%SZ)"
exit $rc
