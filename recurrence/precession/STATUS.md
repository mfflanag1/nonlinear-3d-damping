# A nonlinear signal over a full precession interval

14 December 2026 · Rung 7 · Manuscript proof pending independent review

[Paper](paper/main.pdf) · [LaTeX](paper/main.tex) · [Audit](verify/AUDIT.md) · [Review and reentry](HANDOFF.md) · [Inputs](DEPENDENCIES.md)

## Result

Fix a compact Lane–Emden star without a point mass, 1 < k < 7/2. Let α = k + 3, T = b^(−α) and take b → 0. For every fixed S > 0 this draft treats the full interval [0, ST]. The added population has mass λ = c(b/T)T^(−1/5). The small constant c can depend on S and the profiles. The ratio ζ = Tλ/b = cT^(−1/5) measures the possible angular momentum change compared with the width of the strip.

**Theorem 1.** Before the final normalization, subtract the original stellar field and the field of the added population transported freely in that star. The residual divided by λζ converges uniformly in slow time in spatial L² to the field of the explicit signed measure (35). That field vanishes in the stellar interior. The evolving core stays within O(λd) of its original distribution in phase L² and force L², with d = max(T^(−2/5), bT^(−1/5)) = o(ζ). The proof controls support on the whole observation interval. No assumed force budget or spectral exclusion is used.

**Theorem 2.** After exact mass and energy matching, the same expansion holds for the force change from time zero. Equation (4) gives the time dependence of a fixed exterior degree-four reading that vanishes identically for the freely transported population. One narrow energy band suffices. The initial laws are nonnegative, axisymmetric and small in phase C¹. They have a connected positive region, connected nonempty velocity fibers and zero center, momentum and spin.

**Corollary 3.** For each fixed N the profiles can be chosen so one datum exhibits 2N alternating visits separated in force shape even after arbitrary rigid motions. The quartic measurement alone gives gaps of order at least λζ. A separate quadrupole measurement yields gaps of order at least λ. There is no assertion of an exact period.

## The mass and time tradeoff

| At k = 2 | Time reached | Mass of the grazing population |
| --- | --- | --- |
| Earlier stationary-core preparation, [detuning, Theorem 13](../detuning/paper/main.pdf) | cT^(161/200) | b⁶ |
| Present paper | ST for any fixed S | c b⁷ |
| Still sought | ST | a fixed positive multiple of b⁶ |

At k = 2 the nonlinear term in this paper has size c² b⁸. The proof tracks the changing potential of the free population plus its first response. The radial corrector matters in the continuity equation for that response. The vanishing interior signal uses the physical Kepler time weight and the angular bias of the chosen family.

## Remaining question

Section 9 identifies the limitation of this estimate. With frequency width r² the differentiated input costs ζ/(Tr²), and the work bound costs Tζr². Maintaining the gain r in the first and bounded cost in the second forces Tζ⁵ to stay bounded. This is specific to the proof. It gives no obstruction to solutions at higher mass.

Full feedback at Tλ/b of order one is unresolved. The preparation and support margins can depend on the number of visits. The lower bounds shrink along the small-data family. Permanent confinement and a positive absolute force gap recurring infinitely often on the same orbit remain open, as does a general open-class relaxation theorem.
