# Handoff after the two-family result

12 December 2026

## Reading order

[The paper](paper/main.pdf) uses the [companion](../paper/main.pdf) for the wave-operator criterion, the one-sided Fourier gap lemma and packets on the convergent side. The [first supplement](../threshold/paper/main.pdf) supplies degree two and the missing-action result for a group of slow pairs. For the new microlocal input see [Fürdös, version 2](https://arxiv.org/abs/1805.11320v2), especially Theorem 7.4 and Remark 4.8. The [self-audit](verify/AUDIT.md) records the checks and failures. The original local [contract](CONTRACT.md) states the starting point.

The universal question is whether a nonzero free density can satisfy the positive-time field test at a divergent weight for any admissible compact C¹ profile. A witness would give a nonlinear counterexample by the companion. All harmonic components of a witness can be tested separately for necessity. A nonzero phase perturbation with zero free density does not answer the question.

## Route A — all remaining octupoles

For 1 < k < 7/2 the only small positive degree-three frequencies come from (−2,3) and (2,−3). Positive partial derivatives with respect to both squared turning radii on Δ = 4π/3 would close this degree. Section 5 proves this near k = 7/2. The survey supports testing the assertion at other indices. The sign of ∂ⱼΔ with energy held fixed is a different statement.

* Work in reciprocal radius on a compact interval of k away from the Plummer limit. The mean difference formula (13) is regular at a circular limit after removing the divided difference. The two partial derivatives are weighted integrals of derivatives of the normalized cumulative mass. Try estimates on these integrals on the resonance itself.
* If using the pointwise comparison (10), check which radial segment is actually traversed. Some intermediate comparison pairs can exceed the energy cutoff. Unrestricted positivity across the full square of radii fails by the surface expansion at the end of Section 5. Test weaker averaged positivity first.
* A numerical bound for one k does not enlarge the unconditional analytic theorem. Include circular points, the full vacuum boundary and possible multiple branches of the same level. The sampled curves follow one root at each energy and do not certify global uniqueness.

## Route B — several incident labels

Low-frequency degree five near the limit is the first odd case with three distinct ratios, 3/5, 2/3 and 4/5. Theorem 9 requires at least two to share a turning radius if the divergent-side observation is nonzero. For degree four near the limit, the difficult remaining situation contains the whole short radial segment in the combined slow support. A zero trace on that segment is not a gap in support.

For a shared turn x, an outgoing edge j maps x to y = Fⱼ(σ,x). The spatial component of a covector becomes ηᵧ = ηₓ/Fⱼ,ₓ and its temporal component becomes τᵧ = τₓ − Fⱼ,σ ηᵧ. With ordered opposite families a singular direction with τ > 0 must transfer and gain in τ. With additional labels of the same sign, a transfer may decrease τ and escape the prohibited half of frequency space. Analysis of these alternatives must use the actual map, phase and amplitude constraints. A pointwise bound on each projected term would beg the question.

Section 8 gives an exact obstruction to replacing the missing step by a generic Abel lemma. For adjacent parallel families the composition of turning maps is a fixed translation independent of σ. This allows the moving terms to cancel and leaves a Gaussian time signal. Check whether true stellar maps admit any such frequency-independent composition on an open action set, and whether approximate recurrences could suffice after analytic error estimates. Scalar spectral support and numerical fits on finitely many radii cannot certify the vector decay test.

## Other goals and reproducibility

The first priority remains the unrestricted threshold. The other two goals concern optimal stretched-exponential rates and general forward dynamics. Neither follows from the present one-sided argument.

From `nonlinear_3d_damping/chords/` run

```sh
sh verify/reproduce.sh
nice -n 10 shasum -a 256 -c verify/SHA256SUMS
(cd .. && nice -n 10 shasum -a 256 -c verify/SHA256SUMS)
(cd ../threshold && nice -n 10 shasum -a 256 -c verify/SHA256SUMS)
```

The reproduction script writes under `work/reproduce/`, runs one process at a time and suppresses Python bytecode. It imports the pinned parent orbit helper read-only. No radial-tree file or external model is needed.
