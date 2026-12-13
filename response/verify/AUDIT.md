# Self-audit of Supplement X and the IX reading copy

12 December 2026. This is a proof check and two numerical falsification tests by the authoring system. The [independent review](../../independent_audit_quantitative_20261212/REVIEW.md) applies to the earlier release only.

## Checkpoints in X

1. **Admissibility and quantifiers.** We assume \(f_0+q\ge0\), compact \(C^1\) data and an energy support bound. Weak mixing is separately stated. For example \(q=0\) has every upper bound and no visible oscillation. A generic upper bound supplies no positive limsup. The admissible profile with the prescribed exact spatial factor comes from IX. The proof of X is independent of the construction of such a profile.
2. **Terminal time.** The energy and integrated field bootstraps start with strict slack. Absorption uses a finite interval and a uniform kernel estimate. Compactness on bounded intervals precedes passage through the infinite tail. In uniqueness the terminal contribution is killed for each fixed earlier time. Only after this step is the weighted supremum taken. Transport in interaction coordinates confines the union of both supports. A fixed ball for either solution alone would give no immediate compactness for their difference transported from the far future.
3. **Rate.** Young's inequality applies to the truncated Newton gradient in \(L^{4/3}\) with exponents \(2\to4\to\infty\). The far term uses spatial confinement. The derivative of the phase distribution costs \(e^{Ct}\) a finite number of times. This is harmless at the logarithmic scale because \(\beta>1\). The sharper assertion in \(C^1\) uses the free density and supremum bounds in addition to the energy bound.
4. **Sign and projection.** Pairing a gradient test with the Poisson gradient costs \(-4\pi\). Integration by parts in velocity flips that sign. The backward position derivative starts at \(-uI\). The future Duhamel integral has a minus sign. Finally \(\int_0^\infty u h(t+u)\,du=-G(t)\). The combined correction is \(-4\pi DG\). The acceleration convention reverses the entire field. Only gradient tests are used, so the response requires projection. In particular \(\rho_0B\) alone would in general have nonzero curl.
5. **No strong mixing assumption.** Undoing the same free time step in the pairing leaves the test at a fixed spatial point. The pulled-back distribution is uniformly close to the freely transported distribution at time \(t\). Velocity integration gives the actual free density there. Weak phase convergence alone would be insufficient for this \(L^2\) error estimate.
6. **Two small terms.** Reinserting the old \(O(W R^{-2})\) error into the future integral costs \(O(W R^{-4})\). The spatial Taylor error is \(O(W R^{-3})\). The exact \(h\) is retained. Using only its leading saddle approximation in the main term could hide the correction.
7. **Lower limit.** The two sign domains of \(\rho_0-d\) must be tested separately. The separating sphere has zero flux. At a free zero the limit involves \(\|D\|_2\). At an exact zero of the field component along \(B\) it involves \(\|D_\perp\|_2\). The latter yields the true liminf. To obtain a spatial uniform lower bound, restrict to a fixed ball on which the two directions still have a positive definite Gram matrix.

## Numerical checks

- [nodes.py](nodes.py) and [log](nodes.log) locate nine zeros of the exact shifted Fourier integral at \(p=4,6,8\). They compare a numerical integral in future time against the separate transform with spectral weight one. After removing the common exponential and power, the absolute moment discrepancy is below \(10^{-9}\). The reversed sign and reversed phase controls fail by more than 0.65. Both integrations share the spatial frequency contour. The calculation is a numerical consistency test, with no certified error bounds.
- [orbits.py](orbits.py) and [log](orbits.log) solve three Lane–Emden problems with \(4\pi\rho_0=\Psi^{k+3/2}\). The source of the leading potential is a smooth annular multipole. Two radial Poisson solves, including the exterior energy, give the predicted projected response. A separate quadrature transports orbits backwards in the actual stellar potential and evaluates the unintegrated velocity derivative of the equilibrium against both potentials. Rotational averaging uses the Legendre addition formula. Ratios to the two signed leading predictions converge to one as the time step shrinks. At \(u=0.01\) the largest deviation is below \(4.3\times10^{-4}\). The sines of the separation angles are 0.3274, 0.3121 and 0.2612. Replacing the projection by the raw product overestimates squared norms by 2.9 to 19.6 percent. The signed pairing also rejects a flipped direction.
- These test powers and stellar parameters are diagnostics. They certify neither the full inverse nor any admissible example from IX. The orbit check uses the equilibrium part of the response. It does not solve the nonlinear evolution or test filamentation of the unknown outgoing data.

## Review follow-up and provenance

The audited IX TeX has SHA-256 `11273997b7c10796f9b9f754702203445770634e509a7123bf286c4d0965ef8b`. The [full diff](../referee/clarifications.diff) records the following edits to the separate reading copy.

| Earlier location | Clarification |
| --- | --- |
| Lemma 4 | Centers follow the actual successive vertices of a smoothly parametrized family of paths. |
| Lemma 5 | The rescaled contour is fixed locally on the reference lift. |
| Lemma 6 | Far Taylor differentiation fixes the argument of the unknown. The same remainder satisfies the improved bound above half the cut. The sampled integrals are unchanged at every Vandermonde node. |
| Theorem 8 | Artificial ends may be enlarged. True endpoints remain fixed with inward support. |
| Theorem 1 | The even power is at least four. Direct references accompany the precise Cauchy theorem. |

The [Bohun–Bouchut–Crippa manuscript](https://cvgmt.sns.it/media/doc/paper/2591/vlasov-poisson.pdf#page=2) states the classical theorem on page 2 for nonnegative compact \(C^1\) data. Equations (1.1)–(1.5) on page 1 include the attractive sign. Set the background to zero and multiply the distribution by \(4\pi\). The weak theory in the body of that article has a different scope. This is a check of the cited statement and conventions. No reproof of global Cauchy theory or independent re-audit of the inverse is claimed.
