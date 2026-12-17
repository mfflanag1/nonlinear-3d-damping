#!/bin/zsh
# usage: integrity.sh OUTLOG   (read-only verification of pinned manifests)
B=/Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence
out=$1
{
echo "integrity run: $(date -u +%Y-%m-%dT%H:%M:%SZ)"
fail=0
while read want d; do
  got=$(shasum -a 256 $B/$d/verify/SHA256SUMS | cut -d' ' -f1)
  if [ "$got" = "$want" ]; then echo "MANIFEST OK   $d/verify/SHA256SUMS $got"; else echo "MANIFEST MISMATCH $d want $want got $got"; fail=1; fi
  echo "--- every entry of $d/verify/SHA256SUMS (paths relative to $d/)"
  (cd $B/$d && shasum -a 256 -c verify/SHA256SUMS 2>&1 | sed 's/^/    /'; exit ${pipestatus[1]}) || fail=1
  echo "--- extra (not pinned by the prompt): $d/verify/inputs.sha256 (relative to $d/)"
  (cd $B/$d && shasum -a 256 -c verify/inputs.sha256 2>&1 | sed 's/^/    /'; exit ${pipestatus[1]}) || { echo "    EXTRA-CHECK FAILURE"; fail=1; }
  echo "--- extra: $d/PACKAGE.sha256 (relative to $d/)"
  (cd $B/$d && shasum -a 256 -c PACKAGE.sha256 2>&1 | sed 's/^/    /'; exit ${pipestatus[1]}) || { echo "    EXTRA-CHECK FAILURE"; fail=1; }
  echo "--- auditor's own digest of the audited TeX"
  (cd $B && shasum -a 256 $d/paper/main.tex | sed 's/^/    /')
done <<EOT
5a37e24a34a0ddffb7730625e0e95f3832fa1886dd507fc14748d40f4f3e375e casimirs
772a66a07bd1d6a9f230005f511ac8aa9a2b97d84d9e5029331553fcc9e9ae33 stability
d1d5acbf53e1be17feae9aa8665a3e87acec1b17397f3106d1e2cb6c29623aaa periodic_revision
61ce92ce313a3ac3bcbf8e558492bad88ded2c01211720d0a70437d67a813372 current_rigidity
0b760fd53e0e0b568304c74eba46c292085c2446baf396f61e66ba6f14c9febe feedback
EOT
(cd $B && shasum -a 256 periodic/paper/main.tex | sed 's/^/    frozen comparison base: /')
echo "OVERALL fail=$fail  $(date -u +%Y-%m-%dT%H:%M:%SZ)"
} > $out 2>&1
