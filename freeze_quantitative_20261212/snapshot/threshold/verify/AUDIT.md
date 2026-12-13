# Self-audit of the threshold supplement

12 December 2026 · 20 pages · 1,572 lines of TeX

## Claim boundary

Theorem 1 addresses the unrestricted quadrupole in the precise positive-time class of the companion manuscript. It needs no sign condition on the global apsidal derivative, B1 certificate, spectral exclusion, numerical solution of the star or perturbation smallness. The companion supplies the nonlinear theorem and the constructive direction. This audit is internal. It does not provide a referee verdict, external priority assessment or proof-assistant certification.

Unrestricted necessity beyond degree two is unresolved. In particular the late fraction in Section 6 is an integrated weighted ratio on a half-line, and the empty collars are statements about a free density. They give no pointwise large-time decomposition of the nonlinear field. Vanishing of a free density does not imply vanishing of its phase profile.

## Proof checkpoints

| Check | Result and remaining review risk |
|---|---|
| One-sided input | Poisson duality is applied to fixed smooth spatial tests. The gap lemma acts on a full scalar history bounded on the real line. No componentwise time decay is used. On the short positive quadrupole band the other pairs are actually absent. |
| Radial edge | The subtraction in the apsidal integral gives π + jH₁. The radial finite part in Section 3 yields the two arcsine averages with different weights. The sign in the integrated term uses C = −P₁′. |
| Averaged inequality | A direct pointwise comparison of the local slope expressions is insufficient because their probability weights differ. The appendix builds an increasing majorant. The decreasing ratio C/J in the tJ measure and increasing J in the arcsine measure give the factor two. The gap at a stationary point is strictly above (b_T − 3/2)²/3. |
| Endpoint regularity | Near the radial vacuum corner, use separated nodes before differentiating the small-s difference quotient. The limiting C² statement for the scaled pericenter is only on energy ranges bounded away from zero. At the central end the sign follows separately from a ≥ j²/(2α). |
| Fold | Global monotonicity of the pericenter at fixed slow frequency fails on the sampled stars. The proof controls the number of minima and permits a critical point at the energy cutoff. Strict increase of the apocenter supplies the independent coordinate. |
| Holomorphic integral | Truncation at a positive orbit parameter takes place strictly inside the empty collar. The truncated jump is known to vanish only on its two outer pieces. Constants are allowed to depend on the truncation and frequency. The kernel stays away from the origin and surface for each fixed positive frequency. |
| Inverse | First continue the amplitude obtained from the left equation on the decreasing branch. Then continue the right equation from the initially glued interval through the upper half-plane. Only after comparing the right real trace and applying Abel uniqueness does the left continuation give the true amplitude. A reverse Abel equation removes the increasing sheet away from the minimum. No division at the fold is needed. |
| Multiple pairs | Proposition 3 has an explicit isolation hypothesis. Proposition 6 handles several pairs by a common crossing interval. The latter requires a missing point from a closed action support. A zero value of the profile on the radial line is insufficient. |
| Arbitrary degrees | In Theorem 4 the filtered spatial density is analytic near a boundary that has a missing turning frequency. The unfiltered observation then has a local gap. No decay of the filtered object is assumed. Theorem 5 counts at most one n for each energy and m in the chosen band. The distance from half-integer multiples of ν controls the apparent square-root singularity in j. |
| Countercheck | In Proposition 7 the retained modes are conjugate. A product cutoff prevents loss of relative control at the true radial edges. The multiplier is positive off zero and flat at zero. Only the even correlation uses a two-sided time estimate. The example fails all divergent-weight rates, so it cannot disprove necessity. |
| Time moments | Cutoffs depend on the derivative order. Time derivatives fall on spatial tests in compact interior annuli, without differentiating q or the vacuum surface repeatedly. Moment analyticity alone cannot promote one-sided decay to zero. The extra hypotheses of Theorem 9 enter precisely at spatial quasianalyticity. |
| Nonlinear dependence | The late response estimate, unique correspondence and compact visible packets are imported from the pinned companion. The supplement does not reprove them or extend the forward basin. The analytic time-moment and turning-frequency arguments are independent of the slope computation. |

## Exact arithmetic

The appendix states the substitutions, degrees, finite sums and sign tests. Verification uses rational arithmetic. The scripts are included because the coefficient count is substantial. No sign is taken from sampling an ODE or interpolating floating-point values.

* [slope.py](slope.py) starts from the differential equations, checks the central parameters, both local slope formulas and the lower bound. It expands the three barrier polynomials, checks their degrees and evaluates all 620 Bernstein coefficients. The minima are 1982/3, 25625/49 and 7350000000.
* [direct.py](direct.py) starts from derivatives of log p along a barrier. It reconstructs all three coefficient arrays by exact rational interpolation on separate grids using the stated degrees and checks 21 additional off-grid values. The minima, minimizing indices and floors of row minima agree. The polynomial degree checks come from the first script.
* [comparison.py](comparison.py) checks 26 rational substitutions for the ramp and increasing comparison. After positive denominators are removed, it checks every nonzero coefficient and the required finite endpoint coefficients, including paired upper endpoints. It uses both branches of the continuous majorant. These checks do not by themselves prove the reduction to the listed intervals. That reduction is in the appendix.

## Actual-star checks

[orbits.py](orbits.py) uses the companion Lane–Emden solver and an independently integrated Cartesian trajectory. On each of four stellar models with central potential rise one, 61 sampled energies were tested at σ = 0.002. In each case the sampled peak of the radial shape and the minimum of the finite-frequency pericenter coincided. The largest relative discrepancy of the squared pericenter from its leading limit was 1.36 × 10⁻⁴. Two energies were solved for on opposite sides of each minimum.

At k = 1.5 the energies 0.25407025 and 0.86534932 have common pericenter radius 0.00047346117 and distinct apocenter radii 0.21224982 and 0.71256193. Across eight trajectories the largest relative slow-rate discrepancy was below 8.54 × 10⁻¹¹. The largest scaled error comparing a Cartesian solid-harmonic integral with the outgoing cosine kernel was below 2.76 × 10⁻¹².

Two early versions of this diagnostic exposed numerical cancellation. Directly subtracting π in angular quadrature produced a relative error about 4.07 × 10⁻⁵ near a radial orbit. At a nested node extremely close to the outer turn a quotient even lost its sign. The shipped version uses the regularized difference for H₁ and the outer derivative limit within a relative squared-radius gap of 10⁻⁸. The Cartesian check computes the sweep from the final velocity. Numerical agreement is a diagnostic only.

[turning.py](turning.py) fixes the radial period and solves for the second radius at 17 pericenters per star. It checks both period derivatives by differences, inverts to the actions and checks the sweep with a Cartesian orbit. For k = 1.05, 1.5, 2.5 and 3.12 the selected degrees 83, 70, 50 and 43 gave total longitude shifts greater than one radial frequency spacing, with gaps still present at each fixed turn on the sampled curves. Separate rectangular tests used degrees 213, 197, 182 and 182. The four edge changes exceeded one spacing in every case. These are illustrative choices. No minimal degree or global derivative sign follows from the samples.

## Reproduction and integrity

`sh verify/reproduce.sh` from the supplement directory reproduced all five shipped logs byte for byte. The environment reported Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3 and SymPy 1.14.0. The final of three pdfLaTeX passes gave zero warnings, overfull boxes or underfull boxes. Text extracted with layout preservation from a fresh build matched the shipped PDF. The 20 rendered pages were checked as a contact sheet with selected pages inspected at higher resolution.

The source SHA-256 is `a970b5c8da6cab0c90d3af09971c6465dcfd55bec1c123f7f486a719635a6a8f`. The shipped PDF SHA-256 is `840659624f4f656e85f44109ecd4f9d88430b07dd097ca6b7d95abaaaa0da139`. Fresh PDF metadata can vary. The comparison is on extracted text.

All 18 entries in the parent release manifest verified. The supplement manifest is separate. Scratch products, transient TeX files and the manifest itself are excluded. All execution was local and sequential. The parent solver was imported read-only with bytecode disabled.
