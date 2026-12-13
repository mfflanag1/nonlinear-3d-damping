# Audit of the two apsidal derivatives and their applications

12 December 2026 · Internal mathematical and computational checks

The [14-page manuscript](../paper/main.pdf) is a proposed proof. No external model, independent referee or proof assistant reviewed it. All new files are in `nonlinear_3d_damping/apsis/`. No input manuscript was patched to make a downstream inference work.

## Checkpoint 1 — scalar sign and domain

* In Section 2 the independent variable in the angular equation is ordinary reciprocal radius times the fixed radius. Squared radii are used only for the endpoint derivatives, the energy chord and the density comparison. The sign of dζ/dt is negative on **both** sides. The positive measure in (3) uses absolute integration lengths. At a circle the analytic extension and the symmetry under exchange of turns are both needed to halve the diagonal derivative.
* For t > 1 the comparison has to include some pairs above the energy cutoff. Section 4 covers the entire half of the square with 0 < r < r₀ < R. For t < 1 strict concavity of 2sY(√s) ensures all intermediate pairs obey (5). Dropping that condition would make the comparison false for N > 4 near the surface, as shown at the end of Section 5 of the preceding paper.
* The fixed-turn derivative in Theorem 1 is different from the derivative at fixed energy. The paper neither uses nor deduces the B1 sign. At unequal turns the action coordinate change is nonsingular, so interior positive-j resonances have nonzero gradient. This implication alone gives no global fixed-energy monotonicity.

## Checkpoint 2 — shape and mass

* `shape.py` starts with the flow of p,w in log radius and computes the logarithmic derivatives of F. It solves the central coefficient equations through cubic order before checking both comparison functions. Their quadratic terms cancel. The cubic signs require the actual index interval. For the boundary derivative one differentiates at fixed N **before** eliminating N on a zero set.
* The positive polynomial at first contact for J has 12 nonzero coefficients after the stated normalization. The second first-contact formula is manifestly positive. In the mass argument the potential lower bound is integrated only up to its own zero, which must lie at or inside the true stellar surface. The beta integral lower bound divided by the required mass is 1958745√2π/8388608, strictly above one even using 1.41 and 3.14 as lower bounds.
* `inner.py` differentiates the inverse-square formula, recovers the normalized scalar expression, checks its partial derivatives and the harmonic, constant-mass and affine models, differentiates the quadratic primitive and verifies the cleared numerator and denominator of Section 4. The two polynomials have 49 and 36 positive nonzero coefficients. The exceptional zero discriminant in the primitive is removable by continuity.

## Checkpoint 3 — outer-radius inequality

* The tangent model and the quadratic bound are used in different directions. In Section 5, H−zK is positive, giving joint convexity through the square-over-linear term. On the other half of the square this argument would reverse the curvature of that term.
* A tempting comparison interpolates Y linearly between the two turns in reciprocal radius. The chord bound for the function alone does not prove a monotone ratio for the weighted measure. The proof instead obtains V(1) ≥ z V′(1)/2 from occupancy, and uses the slope at **each** v to bound the logarithmic derivative. This supplies W in Lemma 4. The covariance compares normalized measures of (u−z)f″ and (u−z)W, not unweighted curvature.
* `outer.py` reconstructs the target from X₀ and A₀, checks the displayed polynomials and the integrated kernel, and computes both Laurent primitives by monomials. Their derivatives agree with the original integrands. The rational comparison has 59 and 72 positive coefficients. Only finitely many initial coefficients of the two logarithmic series are combined before positivity is tested on the interval. Individual initial coefficients have mixed signs. Both tail tests clear positive denominators at every remaining integer. No finite truncation error or quadrature occurs in this proof.
* One exploratory direct multivariate symbolic cancellation was stopped when expansion became expensive. The final check expands each monomial using its bidegree and total degree. It verifies the rational identity before testing signs.

## Checkpoint 4 — dependence on the previous proofs

Theorem 1 has a direct proof in Sections 2–5. The field results use the pinned [companion](../../paper/main.pdf), [first supplement](../../threshold/paper/main.pdf) and [second supplement](../../chords/paper/main.pdf). They have not been independently re-refereed in this exercise.

* Theorem 2 uses the summation and one-sided argument in Theorems 1 and 4 of the second supplement. Only two small positive-frequency labels are possible in degree three. The field fraction uses the companion's future estimate and its precise norms. No smallness, spectral exclusion or finite cutoff on the radial Fourier index is added.
* For the slow pair group the missing-action result of Proposition 6 of the first supplement is used only for the summed observation. No individual slow amplitude is inferred to vanish. The odd case has no such group.
* Theorem 7 uses the positive radial-angle coefficient and its monotonicity in excess energy from Section 3 and Appendix A of the first supplement. At fixed squared turn x → 0, j → 0 even for positive excess energy. This is a separate boundary check from α = uₓ. On the fixed band different n at the same m use disjoint parts of the coordinate interval. The sum costs one factor of |m| per longitude.
* In Theorem 8 the width of the small band is independent of degree. The positive lower bound for j inside a single proof need only hold for that fixed degree. In even degrees the additional removal of the slow sum may require a smaller interval. Compactness is used at the chosen strictly positive frequency before applying the ordered argument.
* Proposition 9 tunes only the corner angle. Allowing all high longitudinal indices of the correct parity gives a residue grid at that corner. The two edge directions are opposite. Keeping an integer crossing strictly away from both endpoints guarantees nearby interior crossings. The flat positive multiplier leaves the closed supports intact. Its flatness and the positive even scalar spectral measure preclude a divergent rate.

## Checkpoint 5 — numerical comparisons and release

| Script | Outcome |
|---|---|
| [shape.py](shape.py) · [log](shape.log) | Exact central, contact and mass checks passed. |
| [inner.py](inner.py) · [log](inner.log) | Exact differentiation, model limits and quadratic comparison passed. |
| [outer.py](outer.py) · [log](outer.log) | Exact rational and two infinite-series sign checks passed. |
| [orbits.py](orbits.py) · [log](orbits.log) | 144 comparisons on eight stars. Worst relative discrepancy 1.622 × 10⁻⁶ or less. |
| [coverage.py](coverage.py) · [log](coverage.log) | Four stars, three degrees, 96 target frequencies and two edges per box. Minimum sampled strict multiplicity 12. |

The numerical orbit test shares the equilibrium solver between the two evaluations. One uses the differentiated angular integral and the other the Binet event variation. An early ordinary subtraction gave −8.06 × 10⁻¹⁶ near t = 1.000103 at k = 3.49. Integrating the mass derivative and using the exact remainder about constant mass resolved the cancellation. The quadrature also omits nodes with |t−1| < 10⁻⁴. There is no claim of interval validation. The coverage script tests orbital geometry and direct integer crossings, without attempting to discretize the Baire construction of a profile.

Use `sh verify/reproduce.sh` from the parent of this file's directory and then `nice -n 10 shasum -a 256 -c verify/SHA256SUMS`. The comparison build goes under `work/reproduce/`. The numerical tests import `../chords/verify/resonance.py` and through it `../verify/star.py` relative to the supplement root, without bytecode writes. Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3 and SymPy 1.14.0 reproduced the five logs byte for byte. Three LaTeX passes, zero final warnings or box diagnostics, identical layout-extracted text on the rebuild. All pages were rendered for a visual check. Hash checks for the 18 files of each of the three prior releases passed.

The new sign result, its consequences and the sharp scale of the coverage test do not suffice for unrestricted all-degree necessity. No counterexample to that necessity has been established.
