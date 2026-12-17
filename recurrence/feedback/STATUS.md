# When grazing orbits disturb a stellar core

14 December 2026 · Rung 7 · Manuscript proof pending independent review

[23-page paper](paper/main.pdf) · [Source](paper/main.tex) · [Author audit](verify/AUDIT.md) · [Review guide](HANDOFF.md) · [Inputs](DEPENDENCIES.md)

## Main result for the forward problem

Theorem 15 gives a finite-time obstruction to uniform relaxation **inside the star**. Fix any isotropic Lane–Emden star without a point mass, 1 < k < 7/2. Write α = k+3. For arbitrarily large T the draft constructs nonnegative classical solutions with initial phase C¹ error Δ tending to zero. On an observation interval [aT, ST], define the error by fitting one Newton field of any nonnegative measure of the stellar mass. Every observation may translate and rotate the field anew. Measure the error in spatial L² on one fixed ball strictly inside the star, then take its root mean square in time.

The smallest error over all these targets is comparable to both **Δ T^(−2/α)** and **T^(−4/3−1/α)**. The constants and the ball are fixed along the family. At k = 2 these expressions are Δ T^(−2/5) and T^(−23/15). In particular a uniform t⁻² or t^(−5/2) estimate fails even without a factor of Δ. The time integral weighted by t³ of the squared error is at least of order T^(4/3−2/α).

The class has exact mass, energy, center, momentum and spin, a connected initial positive set and connected nonempty velocity fibers. A common compact phase box holds from zero through ST. The solutions are axisymmetric. These hypotheses allow a weak population beyond the stellar radius. They do not restrict the data to a rearrangement of the reference star.

For each prescribed finite N, one datum at each T exhibits 2N alternating observations in separated slow-time windows. The force gap in a fixed interior ball survives arbitrary relative rigid motions. Poisson testing detects change of the original core density in a smaller region never visited by the grazing particles during observation.

## Why there are two constructions

| | Theorem 4 and Corollary 14 | Theorem 15 |
| --- | --- | --- |
| Initial frame bias | Degree two, in-plane frequency two | Degree four, in-plane frequency two |
| Interior drive | Free term suppressed, nonlinear response visible | Present already in free motion |
| At k = 2, added mass | c T^(−34/25) | c T^(−23/15) |
| At k = 2, lower bound on interior gap for fixed c | Constant times T^(−42/25) | Constant times T^(−23/15) |
| Matching mass and energy | Dilation | Two smooth interior energy bumps |
| Method | Follow the averaged motion and remove the radial oscillation before frequency division | First approximation to the average suffices |

In the first family a second interaction transfers the fourth angular degree between frequencies four and two for k < 3. For k ≥ 3 the unscaled angular momentum change produces a quadrupole. At equality the second variation has no quadrupole. Following the reference population raises the allowed mass at k = 2 from c b⁷ in the preceding paper to c b^(34/5), where b = T^(−1/5). Proposition 13 identifies the projected, weak-in-time core response and the positive sign of its contribution to the limiting boundary potential. No pointwise convergence at a prescribed slow time is asserted for that response.

## Scope

Neither family proves qualitative nonconvergence. T indexes distinct data. The absolute gap tends to zero across the family, and confinement after ST is unknown. The estimates do not apply automatically to a class required to stay in a common phase box for the entire future. They allow individual solutions to settle with unbounded data-dependent constants or onset times. No claim of an optimal decay exponent is made.

The separate periodic example in the project’s `recurrence/periodic_revision/` directory treats infinitely many observations of one solution with an outer radius that grows across the approximating family. Getting infinite recurrence and a single common support bound together remains open. See the [review guide](HANDOFF.md) for the next mathematical obstacle.
