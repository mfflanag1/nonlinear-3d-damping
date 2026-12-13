# Adversarial review guide

The [quantitative paper](paper/main.pdf) is a separate claim from the [revised qualitative paper](../tail_v2/paper/main.pdf). Neither new version was covered by the [prior report](../independent_audit_universal_20261212/REVIEW.md).

## Review in three layers

1. Confirm the repairs in VIII revision 2, especially the choice of a fixed compact geometry before frequency and the three simultaneous continuations. The quantitative proof uses this geometry and the endpoint identities. It does not need the common-weight corollary.
2. Try to defeat IX Proposition 3. If it fails, determine whether the weaker error balance needed for a purely exponential return still survives. Then examine Theorem 8 independently of how Proposition 3 was proved.
3. Take the inverse as a hypothesis and check the assembly, saddle coefficient and direct nonlinear construction in IX Section 9. The proof needs the compact-band result of VII, the chart realization of V and standard classical Cauchy theory. It deliberately avoids Main Lemma 5 and the linear response inverse. Check whether even the nonlinear leading-order formula follows under just the hypothesized free signal.

## Specific failure tests

* Section 2. Clear every trigonometric pole before the disk argument. Confirm the meromorphic witness and the full-measure bound through growing orders. Exact nonvanishing on a countable complement alone cannot justify this step.
* Section 3. Search for a high-frequency error recirculating without decay. Verify the inward chart segments are available, the analytic radii are independent of the final inner cutoff, and the next error is the original chart error. Repeatedly taking a square root of the previous error would invalidate the proof.
* Section 4. Follow complex paths through multiple turns. Try to invalidate differentiation after rescaling, the shared continuation of the second Abel kernel or the sector bound as the endpoint tends to the surface. Check the real overlap and the subtraction at the physical cut.
* Section 5. Trace one complete finite bootstrap including parameter derivatives, moving lower cutoff, separated integral and second Abel derivative. Seek any loss exponential in an exponential of the order, or any factor that depends on the deep sample radius. Verify that one common outer function suffices for all three observations and that the regular coefficients remain free before the level is imposed.
* Sections 6–7. Attempt to introduce terms from outside the finite coefficient rectangle. Check that the normalization is consistent when that rectangle grows. Distinguish the cutoff for measuring coefficients from the one used for the final integral inequality. Verify the upper bound on the derivative of the moving lower limit and the high-order comparison through the signed arcs.
* Section 8. Inspect the choice of the two spaces in the dual inequality. The finite-dimensional correction is applied to the smoothing term only. Check the strong differentiability scales at moving endpoints, support margins, neighborhood width and the full sum over local partitions.
* Section 9. Check the phase shift and the time weights at the zeros of the oscillating field. The pointwise nonlinear error is relative to its positive envelope. Verify the terminal estimates, passage to a common infinite-time solution and visibility, since each finite horizon by itself would be insufficient.

Give separate verdicts on the proposed lift bound, free-field construction, conditional nonlinear transfer, matching energy asymptotic and unconditioned combined claim. Record any precise location where a constant or compactness argument lacks justification.

## Reproduction

Run from this directory. For read-only review first copy the release to a separate allowed audit folder, and run only the digest checks on the originals.

```sh
sh verify/reproduce.sh
nice -n 10 shasum -a 256 -c verify/SHA256SUMS
(cd ../tail_v2 && nice -n 10 shasum -a 256 -c verify/SHA256SUMS)
nice -n 10 /Users/maxf/miniforge3/bin/python3 -B ../freeze_universal_20261212/verify.py
```
