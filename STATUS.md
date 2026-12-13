# Three-dimensional gravitational damping at a Lane–Emden star

**12 December 2026 · research manuscript and internal audit**

Read [the manuscript](paper/main.pdf) or [its source](paper/main.tex). The proof arguments are analytic for every kinetic index 1 < k < 7/2 and positive central drop. There is no central point mass, required symmetry of the perturbation, computer-assisted premise, apsidal twist hypothesis, limiting absorption estimate or exclusion of embedded eigenvalues. This is a proposed proof with self-audit. Independent mathematical review remains outstanding.

## Main conclusions

| Result | What the paper establishes | Scope |
|---|---|---|
| Theorem 1 | A one-to-one wave operator without an amplitude bound, in both directions | Nonnegative compact classical data returning weakly in phase L² to the specified star, with rapid spatial C¹ field decay. Rapid uniform density decay is equivalent in this class. |
| Proposition 4 and Lemma 5 | Relative Antonov coercivity after the moment constraint, and a positive power of time gained between two spatial observations | Includes the dipole and the small-angular-momentum region. No positive lower spectral edge is claimed. |
| Theorems 2 and 6 | A sharp integral criterion for a visible outgoing dipole and for a nonvanishing fraction of the late nonlinear field in the dipole | Also gives a sharp existence criterion with finitely many temporal harmonics per rotation degree. The unrestricted necessity question is open. |
| Propositions 7 and 8 | An exact derivative criterion for a single-mode family and a necessary and sufficient linear spectral test for arbitrary profiles | The latter tests the summed, observed, one-sided transform. Separate mode bounds do not follow. |
| Theorems 3 and 9 | A signed inverse-square coefficient in averages on every late interval [T, 2T] up to a growing nonlinear horizon | One residual set of smooth moment-constrained directions works for a fixed countable basis of all even degrees ≥ 2. Thresholds depend on the direction and harmonic. |
| Theorem 10 | The linear interacting obstruction for every nonzero projected smooth annular spatial input in every even degree ≥ 2, without B1 | Smooth interior approximants have the nonlinear obstruction. The projected input itself need not be classical. |

## Exact return class

Write Ω(t) = ∫₀ᵗ ds / L(1+s), where L ≥ 1 is nondecreasing and C¹ with xL′(x)/L(x) → 0. Rates allow an arbitrary positive constant in exp(−cΩ). In the return class the center of mass, total momentum and total angular momentum vanish. The frame and the weak limiting star are fixed.

The outgoing profile q is compact C¹, supported on the closed stellar energy sublevel, has zero invariant average and satisfies f₀ + q ≥ 0. The remaining criterion is rapid spatial L² decay of the field of q under **free transport in the background star**. The wave operator produces a global classical evolution from this condition. It identifies the material positivity set by transport, including near the center and the vacuum edge. The statement does not require regularity of the spatial projection of an arbitrary moving boundary.

The test admits arbitrarily small examples without any common rotation axis if ∫₁^∞ dx/(xL(x)) is finite. For L(x) = (1 + log x)^b the exact threshold for dipole visibility is b > 1. There are examples accumulating at both the radial and vacuum edges. These examples are flat on the limiting sets. Nonzero finite boundary traces are not asserted.

## Forward consequence

For the smooth directions specified in the paper and H = ε^(−1/12), the squared L² field error against **any static field**, weighted by t³ and integrated over [T, 2T], is at least c ε² whenever T ≥ T₀ and 2T ≤ H. Summing gives c′ ε² log H. Equation (42) specifies the signed limit that implies this lower bound. It also gives a way to check the sign and the normalization independently of the dyadic summation.

This excludes uniform amplitude-linear bounds by t^(−2−δ) for any δ > 0 on classes containing these rays. It does not exclude t^(−2), prove fixed-amplitude divergence as time goes to infinity, or give a pointwise asymptotic expansion. The observation used for the lower bound is global in spatial energy.

## Questions left open

- Does divergence of the integral force every rapidly returning solution to have identically zero field perturbation, including unrestricted higher sectors with infinite temporal spectra? Section 6 proves vanishing on two radial collars for each degree and gives actual full-spectrum examples that defeat a general gap argument.
- What is the optimal stretched-exponential range? Section 6.2 proves a sufficient interval γ₀(k) < γ < 1. Its lower endpoint is not optimized or numerically certified.
- Do arbitrary small Cauchy perturbations relax to some equilibrium? No such assertion is made. Directional lower bounds and a final-state classification leave that question open.

## Reproduction

Run `sh verify/reproduce.sh` from this directory. The build, numerical evidence, previous failed checks and scope of the tests are described in [the audit](verify/AUDIT.md). [The handoff](HANDOFF.md) identifies the most useful proof checks for a fresh reader.
