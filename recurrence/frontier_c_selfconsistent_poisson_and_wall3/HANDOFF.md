# Reentry · Poisson reaction, binding and harmonic contacts

[Decision](STATUS.md) · [PDF](paper/main.pdf) · [TeX](paper/main.tex) · [Author checks](verify/AUDIT.md) · [Contract](../angle_time/notes/CONTRACT.md)

**Rung 7 remains OPEN.** Retain the initial phase \(C^1\) topology, the fixed pure reference and the common all-future compact box in the decision problem. No external model review was performed. The [receipt](milestone.json) is a local pending proposal only.

## 1. The surviving accelerator question

Use the inward scalar \(F=U'\). The Poisson derivative is \(-4\pi\int w f\,dv\). In a fixed chart the action current has the additional multiplier \(\phi_I/\Omega\). For an exact pulse \(K^{-1}\eta V\) a group gaining a fixed signed frequency cell has unscaled work bounded below per unit mass. Its complement must cancel that ordinary work by [equation (4.2)](paper/main.pdf#page=8). Equation (4.3) also charges the total squared energy translation of interior cells to the field endpoint difference and the incoming defect, for any time profile.

[Theorem 6](paper/main.pdf#page=8) excludes Shot 9's separated compact shape by projecting the self-consistent field equation below the first radial frequency. The residual must be comparable in space-time root norm on a radius-\(K/3\) window. The smallness threshold depends on the low band of the profile. A natural next test is a Schwartz profile whose time transform vanishes near zero but is nonzero at the relevant orbital harmonic. Determine whether the crossing particles can support that signal at consecutive strobes when their signed work is included. Low-band exclusion alone permits such a profile. The scalar energy identity cannot replace the full action-current estimate.

## 2. Binding

[Theorem 3](paper/main.pdf#page=4) uses an exterior shell moving outward more slowly than a near-parabolic test group. The incremental gain is measured against the Kepler potential of the total mass, including matter outside the particle. The initial energy surplus of the actual potential over that Kepler potential is smaller than this gain. The argument uses a genuinely occupied open set and a bridge with arbitrarily small positive mass. The initial margin is proportional to the added shell mass. Do not apply it to \(E_*\le e_c\).

For a fixed margin start with [the stopped comparison](paper/main.pdf#page=7). Both ends of the interval have error strips. The last high-energy excursion stays in a common box before first exit. Near the center, absolute time Hölder would introduce an integral of \(1/r\). The primitive of the smoothed mass step in [Lemma 8](paper/main.pdf#page=10) has size \(O(h)\) and support of width \(O(h)\) because the mollifier is even. Split at relative radial speed \(\sqrt{h/s}\) on radius \(s\). This yields the two scale terms in (5.6), including the acceleration difference. The extra centrally weighted observation gives a \(3/4\) power of root cost for weight \(r^{2-\mu}\) with \(\mu>2/3\). A sharper result would need to control signed work over repeated visits by one particle, or suppress concentration near the center from conserved slice data.

## 3. The square-cost obstruction

Read [Sections 6–7](paper/main.pdf#page=11) in order. The central plateau and harmonic density are imposed independently. The perturbation making the density constant acts on fast particles labeled by the *harmonic comparison* turns, even after the outer potential is solved. Choose the plateau multiple \(B_1\) large before taking the core radius \(\eta\) small. The \(O(\eta^2)\) comparison constant in (6.7) must be independent of that multiple. Fix the resulting equilibrium before choosing the wave amplitude \(\varepsilon\).

* The first responding harmonic is separated from the wave. Higher harmonics can resonate. [Lemma 10](paper/main.pdf#page=14) bounds their time primitive as a functional on the radial energy space using the squared outer turn and subtraction of the value at resonance.
* [Lemma 11](paper/main.pdf#page=16) controls the transported stationary background separately from the signed material seed. On the flat law the weak tangent must vanish. No division of the seed by the equilibrium derivative is made.
* [Lemma 12](paper/main.pdf#page=17) subtracts a primitive at conserved angular momentum. The inverse square-root velocity kernel at the center is handled by the \(1/4\)-Hölder estimate on the orbital average. The weight \(1+(E-P(0))^{-1/4}\) fits \(L^{8/3}\) in phase volume. This gives \(D_b^{5/8}\) for the static part.
* The low-band estimate uses a short Schwartz-weighted transport argument. The long retarded remainder (7.9) uses **only the fixed smooth spatial test**. Three \(L^2\) factors in the same phase integral would not give that bound. On the proposed small-cost bootstrap \(X\lesssim\varepsilon\sqrt T\), the scalar remainder is \(O(\varepsilon^2T^{5/2})\). The support estimate costs \(O(\varepsilon^{2/3}T^{5/3})\). The two and the static projection allow \(T=c_0\varepsilon^{-2/5}\) with \(c_0\) small.

A test for further progress is to retain the oscillation of the first harmonic when pairing (7.9) with the wave frequency. A bound on the high harmonics alone leaves the long-time motion of the plateau in the perturbed field unresolved. The current theorem rules out estimates with powers above \(8/5\) relative to each of these equilibria, without any future-box assumption in the estimate. It gives no divergence at fixed amplitude.

## 4. Moving harmonic intervals

At each base \(P\), test \(r^3P'(r)\) in the variable \(r^4\). A supporting affine function with a strict quadratic gap gives (8.8) on all witnesses within force distance \(d\). Common angular marginals allow the same circular subtraction for every law in the subpassage. The resulting kernel times the turn Jacobian is bounded by a constant times the square root of the product of the two ordinary distances. Integration gives (8.9). The radius is fixed before \(d\) tends to zero.

At a generic base every compactly contained rational harmonic interval persists locally, separately for each interval. A uniformly converging normalized first-exit sequence would therefore be affine on all harmonic components. The contact estimate on a dense subset of the complement identifies the remaining direction with the fixed-law response, contradicting the radial gap after interpolation. At an arc differentiation point one only needs accumulation in each closed parameter set of harmonics. The argument passes to a weak limit of the visiting laws at the base and does not assume unique fibers.

The next unresolved case has no compact sequence of normalized exits at any generic base. Contact constants can deteriorate as the radius moves. A quantitative estimate for normalized spatial oscillation, or a replacement for the dense-contact argument valid for weak limits of directions, would address this failure. The transfer hypothesis here requires harmonic sweeps, so the weighted and geometric questions remain separate.
