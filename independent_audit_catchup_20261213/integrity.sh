#!/bin/sh
# usage: integrity.sh ROOT  -- verifies 10 pinned manifests and every internal entry
ROOT=$1; fail=0
echo "integrity check root=$ROOT at $(date '+%Y-%m-%d %H:%M:%S %Z')"
while read -r h p; do
  [ -z "$h" ] && continue
  got=$(shasum -a 256 "$ROOT/$p" | cut -c1-64)
  if [ "$got" = "$h" ]; then echo "PIN OK   $p"; else echo "PIN FAIL $p got $got"; fail=1; fi
  d=$(dirname "$(dirname "$ROOT/$p")")
  out=$(cd "$d" && shasum -a 256 -c verify/SHA256SUMS 2>&1); rc=$?
  n=$(printf '%s\n' "$out" | grep -c ': OK$'); bad=$(printf '%s\n' "$out" | grep -vc ': OK$')
  echo "   entries OK=$n notOK=$bad rc=$rc (cwd=package root)"
  if [ $rc -ne 0 ]; then printf '%s\n' "$out" | grep -v ': OK$' | head -5; fail=1; fi
done <<PINS
15e3dd0248c7cb2a55dd3aad75f0b55404967c5c87c9ced0ff00fdf8de4a8796 explicit/verify/SHA256SUMS
382ad6e42b75fe8f6e251708e1e5f6da787e84030255fce1e1a8ab541f09abc6 recurrence/review_response/verify/SHA256SUMS
28848350352a54dfbc230b5053fb947308e9f7a4901e92fac11e8440c8a91181 recurrence/verify/SHA256SUMS
1e39707619aaac382c8fb6b4fcd891dea84860de61fcc0b13df597cd596c6a11 recurrence/trapping/verify/SHA256SUMS
8c580024c9eb32fc2110b26dc37829d8dd7fa007249e676e89db9efc1e56a733 recurrence/fast/verify/SHA256SUMS
64062e0e9e57fbb3927b03b35f915e695e7722b80ba21635371d32dc7c710d73 recurrence/square/verify/SHA256SUMS
c7ba7288db3c575d25ccbef9de662ac25a100ed2afb592759f0058c8fc7a8647 recurrence/square/extension/verify/SHA256SUMS
aed7ce32361900bb3c4a5f3641b108a4e38a9042ee2e4f949d62f11d68d2ac46 recurrence/square/packets/verify/SHA256SUMS
b7926bf4c4c0a9da312e6714d2b8a80ff8085ef24c701935e5a1ee54d45e2a99 recurrence/square/levels/verify/SHA256SUMS
6e4cd1aca2df13ee45dd65138e7fed4e5e5c88dbcdc41ea6284f6b0fc92bbe2e recurrence/square/twist/verify/SHA256SUMS
PINS
echo "RESULT fail=$fail"; exit $fail
