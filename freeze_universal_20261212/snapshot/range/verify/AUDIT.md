# Internal audit of supplement V

12 December 2026

**Outcome.** The manuscript gives an analytic rank criterion and a conditional route to a counterexample. I have not resolved the remaining rank question. The numerical and symbolic checks below do not adjudicate it. This is a self-audit without independent review.

## 1. What the argument actually quantifies over

The interval is chosen small, strictly positive and fixed before choosing the degree. The threshold is existential and can be very large. It depends on the star and interval. The integer labels are fixed on small frequency patches. No analytic summation in the degree and no uniform high-frequency symbol bounds are used. Even and odd parity use different bounded longitude indices at large frequency. A constant change of time unit preserves the rate after changing constants.

At one frequency the obstruction space uses bounded spatial tests. At a change of rank it uses meromorphic germs of jointly analytic solutions of the orbital identities. A label that exists at a single frequency is tested along its nearby chords as well. Only the latter dimension enters Theorem 10. Local analytic curves need not extend to a single spectral curve compatible with all patches.

## 2. Geometry and arithmetic

* I checked the normalization \(P_0=2s-s^2+O(s^3)\) and the repeated divided difference at a turn. The correction to the log of the apsidal slope is a difference of one-variable logarithms. It vanishes on a closed polygon.
* The degree bound permits six interpolation points for the three rows of degrees 3, 4, 5. The seventh point is a check. The two pairs of minors each have monic gcd \(N\) over the rationals, excluding common zeros throughout the interval. [Direct cubic calculation](jets.log) and [full symbolic output](minors.log) share algebraic recurrences. They are not independent proofs of the recurrences.
* The polygon argument requires two independent differentials, not two unrelated nonzero polygon values. A common annihilator of all such differentials would make a scalar sum constant, zero by coincident vertices, contrary to the mixed coefficient test. Returning to a fixed base does not change the two sums. Finite covers are taken before rounding labels.
* At positive frequency, a tangency on the open side of the turning triangle forces a positive longitude index. The ratio of the two derivatives decreases strictly along the side, while the inward derivative has the opposite sign to the local tangential second derivative. Missing level components can therefore occur only at the stated exceptional values. At a stationary diagonal the transverse sign is determined in ordinary radii. The two signs of the frequency are related by simultaneous negation of both labels.

## 3. Endpoint transfer and function spaces

The mass at the second turn has a square root of the absolute slope. One inverse square root comes from the kernel and a full Jacobian comes from changing a delta distribution back to the observed coordinate. [The numerical transfer test](transfer.log) integrates a cut fractional derivative against two narrowing probes. It uses a degree-34 Lane–Emden series, a solved constant-period chord, a cosine interpolant of outgoing time and direct quadrature against the probes. At the narrowest test width the largest discrepancy is 0.000224. Refinement of the input quadrature changes the pair by about 6.1e-11. This last number does not bound truncation error or finite probe width.

The reflected formula uses the input direction pointing toward the other endpoint. All turns after the initial one stay inside the working interval. This ensures zero extension at both ends. The strip remainders gain one derivative because differentiating a moving limit produces a diffeomorphic pushforward. A general regular chart could have a stationary other turn, so inverse columns are chosen only on transverse charts. Density along each level and continuity then recover every regular chord for the dual tests.

The small-transfer argument uses \(L^1\) and its derivative scales. A positive partition has sum one before the pushforward norm estimate. Taking the maximum of a collection of unrelated operator bounds after summing could lose this feature. Motion of the maps gives strong continuity with a derivative loss for differentiation. No operator-norm continuity of translations on \(L^1\) is used.

## 4. Analyticity and rank

The most delicate steps for a future referee are Lemma 7 and the end of Section 5.

1. The adjoint equations use exact zero pairings on whole chart intervals. The smooth partition used in the inverse is absent. After the second Abel integration, the separated middle integral gives analytic dependence near the starting point. Parameter differentiation on a holomorphic input space requires a uniform majorant at the two moving limits.
2. Eliminating intermediate turns under the Volterra integrals leaves only the final image in the variable limits. Iterating separate estimates for the individual edges could lose any fixed complex width. The strict contraction applies to the composite map.
3. The Taylor majorant starts each coefficient on a possibly small tube. The contraction then extends it to the same tube for every order. The proof neither sums the formal series nor assumes convergence of arbitrary smooth parameter germs.
4. Restriction to patch tubes has closed image. The argument extends a compact analytic map by an absolutely summable Cauchy expansion and individual Hahn–Banach extensions. It does not assume a bounded projection onto compatible patches. The residual equations and compatibility are reimposed before returning to the true orbit integrals.
5. The finite matrix argument first uses formal Laurent rank, then analytic germs and actual smooth minors with finite-order zeros. A merely smooth flat rank defect would invalidate division without the formal-to-analytic step.
6. Constant dimension yields local frames independent even at the center by dividing a dependent row by the parameter displacement. Weighted spatial Gram projections agree on overlaps. A genuine jump can still leave a larger analytic family containing all local tests. Theorem 10 asserts only necessity of a change.

## 5. Scalar envelope and realization

The width sum diverges. It is the sum of **squares** of widths that converges. In the derivative estimate the near region grows with derivative order and the far shells use additional undifferentiated boxes. The construction takes the weight after the local chart costs and the analytic multiplier have been fixed. [Finite convolution checks](envelope.log) compare variation, tails and Fourier signs, then compare a meromorphic multiplier with a two-sided exponential convolution. They cannot establish the infinite-product estimates or any predetermined divergent rate.

The action amplitude includes the absolute coordinate Jacobian, the Haar norm and the two reflected halves. The time factor is reversed under transport. The real part preserves the even spectrum. The absolute sum of phase norms controls all zero extensions even if chart separations deteriorate. The support stays away from the energy edge, so rescaling for positivity is legitimate. The nonlinear conclusion is conditional on successful global synthesis and invokes the pinned companion correspondence.

## 6. Rebuild

The script uses the requested interpreter, low priority, one computational thread per library and bytecode suppression. All four logs reproduced byte for byte with Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3 and SymPy 1.14.0. Three LaTeX passes gave 17 pages, no final warnings, no overfull or underfull boxes and identical extracted text to the shipped PDF. The rendered page overview was inspected. No independent model, external VM, git operation or radial-tree edit was used.
