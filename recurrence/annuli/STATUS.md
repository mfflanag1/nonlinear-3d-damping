# How far must a changing stellar force extend?

14 December 2026 · Local manuscript for proof review · Rung 7

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Review guide](HANDOFF.md) · [Checks](verify/AUDIT.md)

## Result in the draft

Theorems 1 and 2 restrict the spatial location of time variation in the self-consistent gravitational field. The background is a fixed isotropic Lane–Emden star with 1 < k < 7/2, without a point mass. The perturbation may depend on all six coordinates. We assume nonnegative classical solutions with a common compact initial support, phase C¹ error δ → 0 and period rms spatial L² force deviation σ from that star. Let τ = σ/δ → 0, σ > 0. The field alone may be periodic.

For a common bound on spatial support throughout, the period mean square of the **time-dependent part** in the specified central balls is o(σ²). No lower bound on the fraction of time occupied by an excursion is needed for this variance conclusion. With only common initial support we obtain the mean norm bound o(σ). Here are selected rows of Theorem 1. All period and size comparisons allow fixed multiplicative constants.

| Lower bound on σ | Upper bound on period | Radii covered |
|---|---|---|
| Any positive σ in this regime | τ^(−2/7) | O(τ^(2/7)) |
| δ^13 | τ^(−1/3) | o(τ^(1/4)) |
| δ^(161/26) | min(τ^(−3/7), δ^(−3/8)σ^(−1/4)) | o(τ^(2/9)) |
| δ^(32/7) | τ^(−2/5) | o(τ^(1/5)) |
| δ^(21/10) | τ^(−6/11) | o(τ^(2/11)) |

For instance at σ = δ^(9/2), P = O(δ^(−3/2)), this includes radius δ^(4/5), an unbounded factor larger than δ, the previous comparison scale. At σ = δ² the last row gives radius o(δ^(2/11)) through periods O(δ^(−6/11)). These are sufficient ranges. Optimality is open.

Two sets each occupying a fraction at least ε of the period, separated across sets by at least εσ in L² even after rigid motions, force a limiting lower bound ε√(ε/2) on the exterior rms variation divided by σ. The exterior is measured in the stellar frame after subtracting the period mean. A static change cannot supply the lower bound. Theorem 2 treats one observation interval without periodicity under its explicit estimates (5) and (6) or (7). With confinement the squared bound there is for fixed interior time fractions with their own mean.

## Boundary of the conclusion

This does not rule out variation at larger radii or on the scale of the star. When σ is mostly static bias, the oscillation could be negligible relative to σ. Theorems about sequences of shrinking perturbations do not give the late C¹ bound for a single orbit. No general relaxation theorem, repeatable absolute gap, sharp rate or identification of a final equilibrium follows. The uniformly confined small phase C¹ problem remains open.

The proof is analytic. No prior project theorem, spectral exclusion, global precession monotonicity assumption or numerical certification is used. Verification here is by the author. No external audit, public release or submission decision is recorded.
