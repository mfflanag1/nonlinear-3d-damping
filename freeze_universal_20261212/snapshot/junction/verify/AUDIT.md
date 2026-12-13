# Self-audit of the slow-family argument

12 December 2026 · Conventional mathematical arguments and diagnostic tests

The [contract](../CONTRACT.md) asks for universal necessity or an admissible counterexample. Neither is established. The [paper](../paper/main.pdf) proves restrictions on such a counterexample, including new implications at C¹ regularity. The conditional statements are separated from those implications. No outside reviewer or proof assistant has certified the manuscript.

## 1. Input and conventions

The proof concerns one real harmonic at a time and the sum of its observed amplitudes. In a slow label the radial index is −m/2 and the longitude m is even and positive. The coefficient is measured from apocenter. At the two ends the phase measured from pericenter is 0 and mπ/2, so converting the cosine to the apocenter convention inserts (−1)^(m/2). Omitting this factor changes the fixed-radius sum. The averaging formula already contains the longitude weights. The phase volume factor T cancels the period denominator in the spatial test. The frequency Jacobian is 2j/∂ⱼσ because the action measure is in squared momentum.

The [companion](../../paper/main.pdf) supplies the nonlinear equivalence and collar vanishing. The [first supplement](../../threshold/paper/main.pdf) supplies the slow charts, positive radial coefficient, fold control, kernel continuation and missing-action result. The [two-family argument](../../chords/paper/main.pdf) and [apsidal theorem](../../apsis/paper/main.pdf) handle the nonradial conjugates after removal of the summed slow group on an open band. No assumption about a derivative at fixed energy is inherited. The present checks do not constitute a fresh review of all four input proofs.

## 2. Frequency slices and continuation

* A contradiction at a single frequency must persist on a neighborhood to use the gap argument. Failure of the closed-support intersection is strict on a compact slice. The slope at the cut is nonzero, and all other equalities are separated by compactness. Thus the construction applies in an open band, even if the original frequency was an exceptional null-set point.
* The retained orbits stay away from circularity for each fixed frequency. They can approach circularity as frequency changes. The proof needs no uniform kernel bounds along that limit. The discarded orbits contribute exclusively within [A,B], which lies inside the zero collar.
* The complex integral is formed only from retained orbits. Real and imaginary parts of the amplitudes are treated separately. The two real equations are justified only near the starting point. In particular the continued amplitude need not equal the true amplitude at a fold.
* The derivative of ξ multiplies the second-kind equation. There is no division by that derivative. The interpolation in the transformed kernel continues even when ξ(x) < ξ(b). The right Abel transform of the continued solution gives a real analytic germ, which suffices to identify the true upper trace by holomorphic continuation. The outer collar covers the last interval beyond the cut family's maximum apocenter.
* At the circular limit the two squared circular radii have ratio approaching two. The support requirement gives b/a ≤ 4 + o(1). The harmonic central law gives 2√(ab)/(a+b) ≥ 4/5 − o(1) for j/jc. This does not force a nonzero coefficient exactly on a circular orbit.
* Proposition 3 takes an analytic expression defined on the whole open fourth branch, with agreement required only near [B′,B]. Extending the expression up to the real arguments used by both integral terms is essential. Analyticity on an arbitrary smaller set alone does not suffice. The minimum pericenter squared on branch four is asymptotically one quarter that on branch two. The inverse of the initial decreasing branch therefore stays regular for all required arguments.
* For the optional quasianalytic extension, the sign of the excluded Fourier direction is negative because the trace comes from above with the convention exp(−ixξ). Horizontal L¹ control follows from the integrable two-root majorant. The regular weight, positive ratios and normal-set hypothesis were checked against [Fürdös, version 2, Theorem 7.4](https://arxiv.org/pdf/1805.11320v2). This argument applies to the difference of the trace and its continued real expression.

## 3. Radial derivatives

At fixed interior excess energy the signed chart follows a smooth apocenter through j = 0. The zero coefficient comes from Pq = 0 after averaging over tangent directions. The first signed variation uses the vector tangent average. At order two the trace and traceless tensor terms give only constant and m² dependence after division by the positive longitude weight. Pq = 0 removes the constant. The second derivative bound near α = 0 requires subtraction of the linear phase-space Taylor polynomial, whose rotation degrees cannot be seen in the chosen even harmonic.

The shrinking-radius limit is a distributional calculation in the observed variable. Compact tests bounded away from zero keep the contributing energies uniformly positive. The root singularity is integrated in the observation variable, where the derivative stays separated from zero. Taking pointwise limits at every energy fold would be unjustified. In the Mellin step real z > p−1 makes the integrals absolutely convergent at derivative order p. The sum of multipliers is analytic and nonzero as a function by its residue at zero. The Mellin transform of the energy factor thus vanishes on the admissible real interval by continuity. Its pushforward can have cancellations across the fold, so only the low-energy segment is removed this way. The fixed-radius inverse-moment argument then removes the rest.

## 4. All orders

The high-energy part need have no derivatives in the frequency parameter. Its bounded holomorphic extensions use annuli of inner radius O(σ²) in the potential rise or in σ²/s. The square roots in the even cosine combine into an analytic product. The low-energy part has an O(σ) Taylor error on compact subintervals after factoring the simple root, and equality with the high part follows from the actual collar. Dividing the full high-energy amplitude by σ to arbitrarily high powers and assuming convergence termwise would exceed the C¹ input.

In Lemma 6 a fixed number of Laurent terms is kept for each p. Geometric Taylor interpolation converts dyadic convergence on real subintervals to local holomorphic convergence after multiplication by a power. Although the disk near zero can shrink with derivative order, the same local argument around every point covers the original real interval. Flatness then gives vanishing on that whole interval. This is why the common segment in Theorem 5 does not shrink.

The Euler shift is D+1 on the input when the measure is dt. The Jacobians of the dilations give 1/2 and 1/4. The final norm factor for exponent four is 1/8. The homogeneous symbol also has a constant solution, which would defeat an inference without an initial condition. Smooth central flatness supplies that condition. The Baire step needs zero germs for every energy in an interval. Infinite-order vanishing without quasianalyticity does not supply them.

## 5. Limits of the test

Proposition 9 realizes a null vector for the *two limiting equations*, using a real physical profile. It has only a finite list of pairs. Its sixth positive longitude can be isolated above the top frequency of the other two. The ordinary upper Abel inversion proves visibility there. Its small momentum support and finite spectrum preclude the divergent estimate. A counterexample to universal necessity would have to pass the original vector-valued estimate for all positive times. The null vector does not do that.

## Reproduction

| Check | Outcome |
|---|---|
| [fold.py](fold.py) · [log](fold.log) | Manufactured nonconstant kernel. Initial and continued equation errors below 6 × 10⁻¹⁵. This is a model consistency check. |
| [moments.py](moments.py) · [log](moments.log) | Exact beta integration of Chebyshev polynomials through order 20. Checked the Euler shift, the contraction constant and the frame weights. The recurrence for all m is analytic in the paper. |
| [orientation.py](orientation.py) · [log](orientation.log) | Conditional angular averages agree within 3 × 10⁻¹⁵. Stellar signed variations at three step sizes converge to the predicted common value. |
| [star_limits.py](star_limits.py) · [log](star_limits.log) | Four actual Lane–Emden indices. Both matched-turn ratios and both circular fractions tested. Three longitudes, three energies, three step sizes and four scaled radii for the Cartesian comparisons. |
| [three.py](three.py) · [log](three.log) | Direct numerical integration of the limiting sum at 38 scaled radii. Maximum residual relative to the largest component below 8 × 10⁻¹⁵. |

These tests use the pinned parent helper `nonlinear_3d_damping/verify/star.py` read-only. Floating-point results have no validated enclosure. With Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3 and SymPy 1.14.0, `sh verify/reproduce.sh` from `junction/` regenerated all five logs byte for byte. Three LaTeX passes gave 16 pages and no final warnings or box diagnostics. The rebuilt and shipped PDFs have identical layout-extracted text. The rendered pages were checked in a contact sheet. All comparison files stay under `work/`. The four earlier manifests were checked separately.
