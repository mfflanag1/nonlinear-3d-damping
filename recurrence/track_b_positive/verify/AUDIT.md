# Adversarial self-audit

17 December 2026 · Author checks only · Independent review pending

The mathematical claims are in [the manuscript](../paper/main.pdf). The replay checks files, exact identities, diagnostic calculations and typesetting. Passing it does not verify a continuum theorem.

## Attempts to break the proof

### 1. A resonant pair with a phase shift

A naive assertion that each ordered cross term vanishes is false. In the two-polarization model in [identities.py](identities.py) the real ordered terms are \(+1,-1\). The imposed coupling is negative semidefinite and both amplitudes satisfy the same real-frequency equation. Arbitrary complex amplitudes give zero for the total. A change in the nullspace of the coupling leaves the potential unchanged but breaks the equation and produces nonzero torque. A skew test mixing distinct spectral blocks also fails.

For the continuum calculation, \(T_j=-\mathfrak w\mathbf1_{|L+\omega|\ge1/j}L/(L+\omega)\) is bounded for each fixed \(j\). Uniform boundedness in \(j\) would be false. The convergence in Lemma 4 uses equality to the corresponding truncation of the actual phase response. The only missing component can be a free atom. Lemma 3 excludes nonzero atoms even on the unoccupied collar. At frequency zero the invariant component has already been subtracted. The commutations hold for the unitary groups since the test vector fields preserve energy, preserve volume and commute with stellar flow. This avoids differentiating a nonsmooth phase response.

**Poisson-only counterexample.** On unit balls take \(\phi=x_1(1-|x|^2)^4_+\), \(q\propto(1-|v|^2)^3_+\) of integral one and \(\lambda=1\) in the page 5 formula. Direct polynomial integration gives cosine-averaged torque
\[
 -524288\pi/11043097065.
\]
Rescale the balls to fit the stellar interior for any given star, recomputing the Laplacian. The nonzero sign persists. This compact example satisfies the Poisson identity and zero invariant projection. Its failure of the fast equation is essential. The finite matrix example and the Poisson example are separate controls.

### 2. Weak convergence and moving frequency

A product of two weak limits is insufficient. In Proposition 5 the *spatial* force map is compact by dualizing the compact lift. The quadratic form is continuous on the weak unit ball. The compactification by both signs of infinity is applied to the **scalar residuals divided by \(1+|\omega|\)**. At either endpoint those residuals force every phase pairing to vanish. At finite frequency one gets the exact generator equation, including at zero. Homogeneity gives (9) even for Fourier amplitudes with arbitrarily large norm at individual frequencies. Integrating the finite list is legitimate before sending the tolerance down. The derivative of the subtracted fixed weak limit is handled by a bounded multiplier converging pointwise to zero in ordinary Fourier variables. No \(H^1\) regularity in slow time was assumed.

A packet narrowing onto one resonant torus is allowed if it stays bounded in phase \(L^2\). A delta measure supported on the torus has no such bound. The proof would also fail for a noncompact field pairing, an unbounded test on the whole escaping phase space, or an unconstrained static projection.

### 3. Geometric nondegeneracy

For fixed outer squared turn \(b_1\), the collar excludes \(b_1=0\) and the inner turn stays a fixed distance inside the surface. The dependence on \(p=\sqrt a\) is analytic at zero only after subtracting the explicit \(\pi\) from the angle integral. Analyticity of the potential through the surface would be an incorrect assumption. The lower part uses a divided difference with the outer node held fixed. The upper part uses the fixed split, the separated inner node and a square-root change at the outer turn. Both give uniform local analytic disks in \(p\) even as \(b_1\) crosses the surface. Analytic continuation in \(p\) to zero for a fixed outer turn need not stay in the energy collar. The turning-point formulas still define the continuation. Along this family \(T_p(0)=0\), \(\Delta_p(0)>0\) and \(T\) increases with \(a\). These three statements rule out every constant affine frequency projection.

The finite cover is over the collar **and** the unit direction of the harmonic. The derivative order need not be one. The bound uses the upper Jacobian of the turn-to-invariant map and permits its vanishing at the edges. The harmonic sum in Lemma 8 is \(\sum_{m\ne0}|m|^{-2-1/N}\) in two dimensions. Dropping the sublevel gain makes that series diverge.

[orbits.py](orbits.py) integrates four dimensionless Lane–Emden stars with \(k=1.2,1.5,2.7,3.2\). It samples 43 inner turns for each of four outer radii, including the surface, for each star. It checks monotonicity, the centered frequency matrix, the subtracted angle against direct quadrature, and 16 Cartesian returns against the rotated state. The nearly radial slopes reject quadratic opening. On one occupied torus per star the two planar orders of a forced quadrupole use a common temporal frequency. An independently evaluated Cartesian derivative tests the Fourier response. A quarter-cycle lag breaks cancellation. The harmonic oscillator fails the spreading test. The samples do not prove transversality, bound \(N\), locate an eigenmode, or establish Poisson consistency on an isolated torus.

### 4. Stability, translations and tails

The external inputs are [LMR Theorem 1.2 and Proposition 3.6](https://arxiv.org/pdf/1007.4095) and the [classical existence theorem recorded by Bohun, Bouchut and Crippa](https://cvgmt.sns.it/media/doc/paper/2591/vlasov-poisson.pdf). The first LMR conclusion is qualitative and permits translation. The draft derives its quantitative bounds using the Hessian and a separate choice of center. Multiplication of \(f\) by \(4\pi\) matches the potential convention. The Hessian inequality is divided by \(4\pi\).

The normalization in (13) includes the field energy and the positive remainder. When the tag is subtracted, that version is used only on the stopped compact box. In the all-time version there is **no** tag subtraction. The positive exterior energy then controls the omitted tail before division by the normalization. The exterior weak limit is zero because the Casimir exponent \(1+1/k\) is strictly below two. The weighted lower bound for the quadratic cost is first applied where \(f_*\) is bounded below. The Casimir tests used in its nullspace argument stay strictly inside the cutoff. Normalizing a translated solution without first choosing the slice would leave the Hessian kernel.

The center derivative uses zero total momentum. The first spatial moment of the tail could be large. Section 10 tests the failure of that latter inference. A high-velocity filament in [impulse.py](impulse.py) obeys the weighted budget while its spatial density and speed increase. This rules out a uniform pointwise estimate from those numbers alone. The \(L^{6/5}\) interpolation exponents \(7/12,1/4\) on mass and kinetic moment survive. Equation (16) uses the small mass only in the compact part of the shell. The omitted field is estimated globally in \(L^2_x\).

### 5. Work on the tag and individual labels

A direct \(O(\varepsilon)\) error in the energy budget leaves only square-root phase control. The scaled tag has height at most one and is advected exactly. For each endpoint time freeze its spatial potential, test backwards by the free stellar flow and pay the derivative loss \(O(d\,\eta^{-1}L^2)\) after division by \(d\). The angular derivatives in the spectral estimate never hit the energy cutoff. The zero harmonic vanishes because the observable is a stellar derivative. The spatial Fourier coefficients can vary with time. Cauchy–Schwarz uses the full uniform \(H^2\) bound on these coefficients before the free time average. Smoothing the exterior energy costs \(O(\varepsilon\eta)\) only at the two global endpoints.

The gain in (24) alone does not allow time integration of the instantaneous force supremum. Its power after multiplication by the time horizon would be \(d^{-1/3}\). Lemma 9 uses the true flow, including for the source \( -b\cdot\nabla_v f_* \). The two-time volume estimate follows by a displacement interpolant on intervals of length \(c/\sqrt{1+|\log r|}\). Bounded velocities for the donor labels at nearby times follow from bounded acceleration on the stopped slab. No differentiation of the actual flow is needed. At a long separation a harmonic return collapses the velocity restriction. The free-flight kernel check in [impulse.log](impulse.log) gives a bounded squared norm over six scales. Freezing positions makes it grow by a factor of 1024. The resulting integrated bound is \(O(d^{1-\beta}+d^{\beta/2}(1+|\log d|)^{5/4})\), valid on every prefix and uniformly over the compact launch support.

### 6. Original versus new quadrupole bandwidth

The source in (26) uses the product \(g b\), with the near field in \(L^\infty_x\) and the exterior field in \(L^2_x\). The signed term involving \(Z\) remains, with a minus sign on the right of the identity on page 14. At \(\mu=\varepsilon^{1/9}\) the two bulk powers both equal \(11/18\). At \(\mu=\varepsilon^{1/18}\) the radial term still gives \(5/9\) for the general height launch. An actual gain there uses the additional launch restriction of Corollary 11. No inference about the zero frequency of the quadrupole follows.

## Replay scope

The [replay](reproduce.sh) checks the SHA-256 manifest twice, verifies the local evidence bindings, reproduces three diagnostic logs byte for byte, performs three TeX passes with shell escape disabled, rejects final warnings, missing glyphs and box faults, and compares extracted PDF text and all 15 page renders. The pages were also inspected visually. Exact logs depend on the recorded environment. The receipt is local and pending. No independent reviewer, external model or registry update was used.
