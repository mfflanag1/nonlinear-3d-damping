# Local force selection and stellar torque

13 December 2026 · Proposed proofs for Rung 7 · Independent review pending

[Local force law, 14 pages](paper/main.pdf) · [Critical radius](paper/critical.pdf) · [Audit](verify/AUDIT.md) · [Reentry](HANDOFF.md)

**The most consequential finding is a change of dynamics at radius \(d=\sqrt{\eta}\).** Here \(\eta^2\) bounds the initial relative convex energy. In a central ball we measure the perturbing force in spatial \(L^2\) after subtracting its spatial mean, on the scale \(\eta d^{3/2}\). Time errors are root mean square. Both manuscripts concern the classical self-gravitating problem without a point mass at each fixed \(1<k<7/2\).

## What to read

1. [Local, Theorems 1 and 7](paper/main.tex). In three dimensions the fast radial average with the precession removed gives the leading local response for \(d\gg\eta^{2/3}\) on all intervals whose lengths tend to infinity. This comparison has odd force. For \(d\gg\sqrt\eta\) and lengths much greater than \(1/d\), the full orbital plane average works. It can be frozen at the start when the length is also much less than \(d/\eta\). The 3D results assume a uniform compact phase bound through the observation, with center and drift removed. Proposition 8 shows that the precession time is visible even modulo rigid motions.
2. [Critical, Theorem 1](paper/critical.tex). At the transition put \(L=dJ\), \(\tau=dt\). The slow variables are the direction of a diameter and its scaled angular momentum. The limiting equation is Hamiltonian transport on the cotangent bundle of the sphere. The potential is the diameter average of the stationary **self-consistent** linear response of the bulk. The proof addresses the product of the oscillatory field and the angular population.
3. **Critical, Theorems 4 and 5 and Corollary 6.** At that radius free averaging around the orbital plane can fail at leading order even when recalculated at every observation. A quadrupole holds a stationary population in the limiting dynamics. Averaging along the torqued motion succeeds for the same example, in mean square. The positive theorem covers a specified separable class of bulk responses including analytic quadrupoles, on intervals much longer than \(1/d\) through horizons \(o(d^{-2})\). The invariant part is sampled at the observation time. Its convergence is open.
4. **Critical, Proposition 7.** With an initial fixed negative stellar energy margin, common support follows through \(c/(\eta\sqrt{\log(2/\eta)})\) in three dimensions by a two-time observation estimate. This gives horizons for the preceding conclusions without assuming confinement there.
5. **Local, Theorem 2 and Corollary 3.** In spherical dynamics the first force law uses the initial distribution on every late window, with \(d\gg\eta\) and no future support condition. Smooth interior perturbations preserve the initial density and force, any given finite order of velocity moments and the joint marginal of position and angular momentum. The leading central density profile in smooth tests can nevertheless be any polynomial in squared radius. One choice stays separated from all sources nonincreasing along rays from any center on most of every long interval. The data have exactly the stellar occupied region and tend to the star in \(C^1\). A phase variant without a rotation axis still has spherical force.

**Critical, Corollary 8.** If the phase perturbation tends to zero in C¹ at the start of a window of order \(1/\sqrt\eta\), the leading central signal at radius \(\sqrt\eta\) vanishes on every subinterval of diverging physical length. This can fail even with uniformly small C¹ distance and convergence in every strictly lower Hölder norm. The example uses a fixed small prefactor.

## What remains

The local force estimates are joint small-amplitude and shrinking-radius limits. The failure of one proposed comparison does not rule out all other equilibria. The critical example is stationary in the limiting dynamics and the finite intervals of the quadrupole example depend on the datum. The inversion holds at fixed data against a restricted target class. Its future confinement has not been established. None gives two sequences with a fixed absolute force separation for one uniformly confined solution. There is no proof of convergence to one equilibrium shape for general small initial data. **Rung 7 remains open.**

Use `sh verify/reproduce.sh` here. The diagnostic inputs, outputs, manuscripts and local handoff proposal are pinned. No claim of priority or external certification is made.
