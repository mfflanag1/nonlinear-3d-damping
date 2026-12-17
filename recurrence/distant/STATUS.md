# Force relaxation and matter at exponentially large radii

14 December 2026 · Proposed mathematical results awaiting independent review

[22-page paper](paper/main.pdf) · [Source](paper/main.tex) · [Review guide](HANDOFF.md) · [Diagnostics](verify/AUDIT.md) · [Dependencies](DEPENDENCIES.md)

**Rung 7 remains open.** This work concerns implications of force relaxation along a single solution. The alternative involving transport to large radius has no assumption of permanent confinement. We do not prove that the shift relaxes, that it fails to relax, or that it stays in a common compact box forever.

## What changes

1. **A rate below time integrability.** Theorem 4 requires at least linear growth of the radial velocity variation at every sufficiently late time if the force fits one shape on each window \([T,4T]\) to root mean square spatial \(L^2\) error \(O(T^{-p})\) with \(p>24/25\). The template may change with the window, and the rigid alignment with the observation. There is no bound required on the size of the coefficient. The older [winding paper](inputs/winding/main.pdf) required integrable error for its single-orbit result and allowed optimized projection axes. Here we use radial velocity variation. We do not claim a sharp threshold.
2. **A mass and energy alternative without a rate.** Suppose the force is Cauchy modulo rigid motions. If the radial variation is sublinear along even one sequence, no occupied particle can escape with positive limiting speed. A mass comparable to the initial excess energy \(e\) must nevertheless be beyond \(\exp(c/e)\) at every sufficiently late time. Theorem 1 measures the original binding energies of that material in time average with error \(O(e^{9/8})\). It also allows a weaker mean fit condition. Corollary 2 gives a test for a fixed late force gap with no future support hypothesis.
3. **The same particles must return.** For the radial velocity shift, add \(\|\nabla_v f(T_n)\|_2^2=o(T_n)\). Under the mean fit in Theorem 3, the only possible core to exponential accuracy is \(a f_*(a x,v/a)\) with \(a=(1-e/|\mathcal H(f_*)|)^{1/3}\). The claim for phase density concerns weak limits of the time averages. Equation (9) measures the fraction of time outside the distant radius for any fixed set of starting labels. Except for exponentially small initial mass, the particles would have to visit both the core and radii larger than \(\exp(\eta/e)\) at arbitrarily late times. This is different from force recurrence. A small evolving outer population could have nearly constant spatial density.
4. **Convergence of energy tests.** Corollary 16 uses the rate in Theorem 4 on compact bands where the frequency derivative is strictly negative. For each fixed positive angular momentum in such a band, a smooth energy cutoff with derivative supported inside the band converges on almost every trajectory in the slice. The proof uses no hypothesis on late variation.

## Physical and mathematical scope

Use a nonnegative classical solution of gravitational Vlasov–Poisson, no point mass, with force spherical about zero. The reference is a compact isotropic Lane–Emden star with \(1<k<7/2\). The initial rotation average must be sufficiently close in supremum to the star in a fixed initial box and have the stellar slice superlevel areas with regular nested level disks as specified on page 1. It must differ from the star. The variation used here is the phase integral of the absolute radial velocity derivative of this average.

The shift \(f(0,x,v)=f_*(x,v-\varepsilon x)\) meets the hypotheses, has connected positivity and the same mass, center and momenta, and tends to the star in phase \(C^1\). Its excess energy is \(\varepsilon^2\int |x|^2 f_*/2\). The size constants are per reference star. Exponential scales in the paper are asymptotic and have no certified numerical prefactor.

No argument uses a spectral exclusion, an apsidal monotonicity conjecture, or a numerical premise. This packet does not address evolving general nonspherical forces or prove an open-class forward theorem. A settling force with rapid creation of fine phase structure is consistent with these results.
