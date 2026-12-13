# Cancellation between resonant orbits

12 December 2026 · Second supplement · Internal research draft

**The sharp threshold extends to the unrestricted octupole for k sufficiently close to 7/2 from below.** The argument gives a nonempty open index interval with no explicit width. It allows every radial Fourier index in degree three. The proof handles two genuinely overlapping families of nonradial orbits and uses only positive-time decay of their summed observation. It is independent of B1 and of numerical sign checks.

The universal statement across all degrees and all indices is still open. No stellar counterexample has been constructed. No independent referee or formal proof assistant has checked these results.

Read [the 16-page paper](paper/main.pdf), [TeX](paper/main.tex), [audit](verify/AUDIT.md) and [handoff](HANDOFF.md). The preserved inputs are [the 3D correspondence](../paper/main.pdf) and [the first threshold supplement](../threshold/paper/main.pdf). This stage is isolated in `chords/`.

## What this means for the physical problem

The compact classical weak-return class, the fixed limiting star, the free observation and admissible weights are as in the companion. In particular Ω(t) = ∫₀ᵗ ds/L(1+s), with L ≥ 1 nondecreasing and C¹, xL′(x)/L(x) → 0. Visibility is a statement about density or field. A phase-space perturbation with zero field need not be zero.

For some δ > 0, for 7/2 − δ < k < 7/2 the following conclusions hold.

* The criterion ∫₁^∞ dx/(xL(x)) < ∞ is necessary and sufficient for existence of a nonzero perturbation field at rate exp(−cΩ) when the outgoing density has only degrees 0 through 3. The prior supplement covers degrees 0 through 2 for the entire range 1 < k < 7/2.
* With no restriction on the other degrees, the criterion is sharp for existence with a visible outgoing degree-three density, or for a nonzero upper limiting fraction of the true perturbation field in degree three. The latter uses weighted L² norms on a future half-line as specified in Theorem 6. It does not rule out transient production of low degrees by nonlinear coupling.
* In degree four the divergent side also gives rigidity near the limiting index if the two slow supports miss one sufficiently small radial action. For example this applies to profiles supported away from the central phase point. That qualification is substantive.

## Further results

| Location | Conclusion |
|---|---|
| Theorem 1, Sections 2–4 | A support normal forces a singular direction at one turning radius. Cancellation carries it to the opposite turn with strictly increasing temporal component. Ordered turns force termination. A supporting-function argument handles circular endpoints. |
| Theorem 4 | For any individual star, positivity of both partial apsidal derivatives on the 4π/3 resonance suffices for the degree-three conclusion. These partials hold the other turning radius fixed. |
| Theorem 5 | Near index five in the density law, both signs hold on any prescribed compact angle interval inside (π,2π). The index neighborhood depends on that interval. An explicit Plummer factorization and uniform control in reciprocal radius handle the infinite-apocenter limit. |
| Theorem 8 | On every star, at each sufficiently high frequency, a visible harmonic on the divergent side requires either angular momentum at most C/σ or two distinct supported labels sharing a turn. Away from radial orbits this at least doubles the logarithmic count of labels required by frequency coverage alone. |
| Theorem 9 | Near the limiting index, a visible odd degree requires two different positive-longitude resonant labels sharing a turn in closed support at zero frequency. In even degrees the stated slow-support condition also enters. |
| Theorem 10 | There are high-degree profiles with full scalar spectrum and complete turning-frequency coverage at both support boundaries for which Theorem 1 excludes the divergent rate. |
| Section 8 | A separate Abel model with parallel moving centers has an exact Gaussian time signal. This invalidates an extension based only on two nondegenerate endpoints. The model has no demonstrated realization by a gravitational orbit family. |

Five verification scripts and logs are shipped. Neither the tests on 59 resonant orbits nor the limiting calculation places k = 3/2 inside a certified interval. The general forward damping problem and the optimal stretched-exponential range remain separate targets.
