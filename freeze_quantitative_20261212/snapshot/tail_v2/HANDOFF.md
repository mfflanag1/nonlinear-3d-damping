# Guide for re-review

Read [the revised paper](paper/main.pdf) alongside the [original report](../independent_audit_universal_20261212/REVIEW.md). O1 is addressed by Lemma 3, O2 by Section 2.1 and Lemma 4, O3 in Section 7, O4 in Section 9, and O5 in Lemma 7. The previous Proposition 6 and Lemma 7 are now Proposition 8 and Lemma 9. The audit of Main Lemma 5 is Section 10.

Check the fixed-window choices in their order. The central tube precedes the surface distance, the latter precedes the width of the occupied overlap and then the final inner cutoff is chosen. The continuation of a test to the surface uses periods outside the occupied region. Inputs stay on the physical arcs.

Run from this directory.

```sh
sh verify/reproduce.sh
nice -n 10 shasum -a 256 -c verify/SHA256SUMS
nice -n 10 /Users/maxf/miniforge3/bin/python3 -B ../freeze_universal_20261212/verify.py
```

The quantitative question requires estimates for approximate annihilators. The new bound on an exact test alone cannot deliver those estimates.
