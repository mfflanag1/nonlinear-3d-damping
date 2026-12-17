# Work along grazing orbits of a compact star

14 December 2026 · Rung 7 · Local proof draft pending independent review

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Proof review guide](HANDOFF.md) · [Author checks](verify/AUDIT.md) · [Inputs](DEPENDENCIES.md)

## Result

At the mass scale where a thin grazing population can change its own precession, we obtain a longer finite interval of force control and compute an angular change on that interval. The new ingredient is an estimate for work along the true orbits. The first application bounds the oscillating part of the density after subtracting its slow displacement. The second bounds energy exchange with the core. An initially stationary core allows a further gain by incorporating the static part of the added potential into the orbital energy.

Fix a Lane–Emden star without a point source, 1 < k < 7/2. Write α = k + 3, T = b^(−α) for the precession time, λ = b/T for the mass of the added population and b → 0 for the width parameter. Each construction uses a connected phase region initially, matches the mass, energy, center, momentum and spin of the star, and preserves axisymmetry. The common phase box is proved on the indicated interval. Constants depend on the fixed star and profiles.

| Preparation | Force control through time | Initial phase C¹ distance |
| --- | --- | --- |
| Two small interior corrections, Theorem 1 | H = c T^[3/4 + 1/(4α)] | Comparable to b^(α−1) |
| Initially stationary core, then scale the whole solution, Theorem 13 | H₊ = c T^[3/4 + (1+ρ)/(4α)], ρ = min((k−1)/8, 1/10) | O(b^(α−1) + λ^min(k−1,1)) |

In both rows the spatial L² force error is O(λ) uniformly from time zero. No spectral exclusion or assumed force bound enters. At k = 2 the powers are 4/5 and 161/200. The earlier companion obtained a time of order √T/log(1/b) for the first row. For the second row the evolving core before normalization stays within O(λ b^ρ) of the initial core in phase L² and in force L². The shift of the vacuum edge during normalization explains the weaker C¹ estimate.

**Theorem 2 and the last part of Theorem 13.** Use even a single sufficiently narrow energy interval. Write h for the corresponding time in the table. A fixed exterior measurement of degree four is initially zero. At time sh, divided by λ(h/T)², it converges uniformly to c₄ s² on [0,1], with c₄ strictly positive. Two times separated by any fixed positive fraction of h have a force gap of order at least λ(h/T)², even after translation and rotation. Thus no period of the force shape can be at most h. This does not assert that any period exists.

## Other conclusions and dependencies

* Lemma 10 identifies the weak stellar response on H. The halo's limiting potential is constant inside the star. On a full interval [0, ST] the response formula in §7 requires the additional bounds given there.
* Corollary 3 uses the two-band construction and Theorem 1 of the earlier [torque manuscript](../torque/paper/main.pdf). Averaging over [H, ST] with denominator ST, the rms distance to the entire early history [0,H] is at least c_S λ for each fixed S > 0. This can concentrate in time. It has no assumed force budget, but depends on the companion proof.
* Proposition 11 saturates the paired transport estimate with prescribed moving forcing. It is not a self-consistent solution.
* Theorem 12 gives a conditional result only for the first row. Failure to extend the order-λ force bound to every fixed multiple of H would require an even, axisymmetric, nonradial linear stellar mode of nonzero frequency detectable outside the star. No absence or existence of that mode is claimed.

## Distance to Rung 7

Both h/T and λ(h/T)² tend to zero. The examples change with b. The calculations do not supply uniform confinement for the entire future or infinitely many separated force observations of one datum. Convergence to an equilibrium for an open class of uniformly confined stars is also unresolved. A next test is to derive the time dependence of the resonant energy drift from Poisson coupling itself. Repeating the paired estimate with the existing bounds still gives a growing cost at time T.
