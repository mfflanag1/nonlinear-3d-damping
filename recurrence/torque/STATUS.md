# Gravitational torque at the edge of a compact star

14 December 2026 · Local proof draft · Independent review pending

[Manuscript](paper/main.pdf) · [LaTeX](paper/main.tex) · [Audit](verify/AUDIT.md) · [Review questions](HANDOFF.md)

## What changed

The earlier grazing construction kept the added mass small enough that its own torque was perturbative. This paper studies the scale at which that torque can move a grazing particle across its entire initial spread in angular momentum. The construction uses two narrow bands of orbital energies. They allow a single exterior density measurement of degree four to cancel the unknown response from inside the star.

Take any fixed Lane–Emden star with 1 < k < 7/2, with no point mass. Let α = k + 3, take b → 0 and set T = b^(−α), λ = b^(α+1). The added mass is λ. The initial phase C¹ error is comparable with b^(α−1). The laws have a common initial phase box, connected positive region and connected nonempty velocity fibers. They match the stellar mass, energy, center, momentum and spin. They are axisymmetric and initially even in velocity. No single angular sector is imposed on the evolution.

## Conclusions without a force assumption

* **Theorem 8** bounds the spatial L² force error by Cλ from time zero through t_b = c√T / log(1/b). Every exact force period exceeds t_b.
* **Corollary 9, equation (28)** gives an rms distance at least c_S λ from the whole segment [0,t_b] over [t_b, ST], with normalization 1/(ST), for every fixed S > 0 and sufficiently small b. Each later observation can pick any early time, translation and rotation. Both t_b and T diverge. The rms bound allows concentration in time.
* **Corollary 10** requires an absolute sum at least cλ in temporal Fourier coefficients above a fixed physical frequency for an interior radial reading of any periodic candidate. In particular no fixed finite temporal degree works along this family.

## Conclusions with the stated force control

Assume the rms spatial L² deviation of the force from the reference through ST is at most Aλ for a fixed A.

* **Theorem 1** forces a changing exterior density measurement of degree four of order at least λ. Its spatial weight is fixed independently of b, A and S. A positive fraction of time pairs have a force gap of order at least λ after alignment. Periods o(T) are excluded.
* **Proposition 3 and Theorem 6** derive a slow transport equation for every extracted limit and a positive quadratic coefficient for that measurement at slow time zero. The normalization is chosen so the coefficient equals one. The limit is taken before the small-time expansion. The stellar response remains an unknown harmonic potential in the exterior.
* **Theorem 7** proves the rms hypothesis under a bound on the L² length of the force curve relative to its maximum deviation. If this relative length is bounded on just one exact period, the period is at least cT.

## Rung 7

The lower bound in (28) is a finite-time result. The examples change with b, the guaranteed gap tends to zero, and the common phase box is imposed initially. Classical existence does not supply uniform confinement over the infinite future. These conclusions neither construct a uniformly localized recurrent family nor prove convergence to an equilibrium. The earlier periodic examples with radii diverging across the family address a different support condition.
