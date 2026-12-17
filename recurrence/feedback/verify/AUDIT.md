# Author audit of When grazing orbits disturb a stellar core

14 December 2026 · Manuscript proof · Independent proof review pending

[Paper](../paper/main.pdf) · [Review questions](../HANDOFF.md) · [Scope](../STATUS.md)

## Proof checkpoints

1. I recomputed the exponent balances with the near-layer time gain, dyadic angular weight, work bound and the transported test. For the first family α = 1+3γ+ν. Thus η² = bδ²d and λd = c T^(−2+2γ/α). The field cost in the energy component of (31) and the work bound both attain their allowed order. Differentiating the original slow variables would fail for these masses. The second family uses different parameters, specifically η = T^(−1/3), ζ = cη and Tζη² = c.
2. In §6 the inverse flow depends on energy. Its derivative costs b times the regular force in the reduced velocity. Near the surface this force can be larger, so I paired its chart L² estimate with the supremum of the signed remainder. The radial primitive has bounded first derivatives. The full change of variables does not require a second derivative for the Jacobian error. The angular part of the dual test cancels the integer Fourier factor. Frequency division uses the Kepler frequency at q = 0, with a full O(1/T) angular flux.
3. The work proof uses the averaged core observable before splitting the Newton field, as only the exact gradient identity is needed. The current of the first response includes a periodic correction. Both of these cancellations are separate from the weak response calculation. The near-surface cap in the free term also uses the density penalty from the convex integral. In §14 the simpler bootstrap can afford the full free current, with cost linear in A. Its coefficient is fixed before A is chosen.
4. The second variation in (39) is taken against spatial tests. The first response is subtracted at fixed b. The formula differentiates the final observable only. The odd/even frequency products in §11 eliminate the direct iterated kick at order ε² in this test. The surviving term depends on the field of the first response. At k = 3 the second variation vanishes against the degree-two test, leaving (40). I checked the mixed kernel cusp factor −9/2 and both time integrals.
5. The limiting projected response uses invariant tests in the open occupied star. The simultaneous rotation projection kills the radial initial corrections. The change of each such test under nonlinear transport is O(Tλ), which vanishes in both cases. The coercive form on even potentials gives uniqueness. The exterior coefficient in (44) is positive because the cross Dirichlet pairing equals a sum of positive terms. The measurement in (45) uses a compactly supported gradient, so even the applied interior harmonic integrates to zero. The change is in the actual density of the transported stellar population.
6. Weak slow-time convergence gives means, then selected observations. No assertion of convergence of the point values at the window centers follows. In (46) the possible target may depend on b. Nonnegativity and the total mass prevent two far-separated copies. The overlap of two translated stellar fields excludes finite nonzero relative translation. For a small translation the first stellar variation vanishes in the odd test, leaving O(λ²). This is negligible even for the smaller interior response.
7. I checked the two cited analytic inputs at the stated theorem locations in [the ledger](../DEPENDENCIES.md). The proofs in this packet have not received an independent reading. No numerical computation proves the frequency inequalities or the nonlinear bootstrap.

## New and revised numerical checks

| Program and saved output | Comparison and failing control |
| --- | --- |
| [scalecheck](scalecheck.py) · [log](scalecheck.log) | Exact affine arithmetic for 17 comparisons on both index ranges. Either change of the cutoff exponent violates a saturated inequality. The original slow-coordinate cost fails. |
| [coflow](coflow.py) · [log](coflow.log) | Complex differentiation in an explicitly time-dependent fast and slow model at four indices. The normalized energy drift divided by bd is at most 1.001. Omitting either the inverse mean flow or the radial primitive leaves drift above 0.86 before division by b. |
| [inclination](inclination.py) · [log](inclination.log) | Direct Cartesian kicks, new eccentricity vectors and planes, then Kepler time averages at two resolutions for six cases. The fine relative error is below 0.000060 and improves about fourfold. Artificially holding the plane fixed gives about twice the coefficient. |
| [returnfield](returnfield.py) · [log](returnfield.log) | The k = 2 surface coefficient fixes the normalization. Differentiate the evolving angular ensemble twice, including its instantaneous Newton field through degree six. Average opposite initial biases to isolate the quadratic part. Relative maximum error against (41)–(42) is 1.68 × 10⁻¹¹ at seven times. Freezing the source or diagonalizing its in-plane frequencies gives relative error one. A separate scan checks the first-order cusp at positive eccentricities. |
| [susceptibility](susceptibility.py) · [log](susceptibility.log) | A four-function trial space on four Lane–Emden backgrounds. Radial integration and independent action quadrature agree on the unprojected weight to better than 2 × 10⁻¹⁰. The projected response has positive boundary coefficient. Omitting the orbit average increases the trial response by over 4 percent. Only a finite-dimensional check is claimed. |
| [directtide](directtide.py) · [log](directtide.log) | True penetrating paths on three stars, integrated in physical time, then projected by angular quadrature. At depth 0.00125 the relative discrepancy from the direct tide is below 0.011. Changing the initial in-plane frequency to four suppresses the measurement. |

## Earlier diagnostics rerun on this packet

| Program and saved output | Comparison and failing control |
| --- | --- |
| [dynorbit](dynorbit.py) · [log](dynorbit.log) | Lane–Emden orbits for k = 1.06, 2, 3.36. The time-domain defect and the eccentricity calculation agree. Fixed angular momentum gives the wrong energy derivative at contact. |
| [framework](framework.py) · [log](framework.log) | At three more indices, integrating along a closed angle tests the precession sign and the derivative of q in velocity. Reversing the sign misses the mean work identity. |
| [moving](moving.py) · [log](moving.log) | A pair of moving smooth sources plus a test force on three actual stellar backgrounds. The normalized energy residual is at most 2.1 × 10⁻⁸. Omitting the time derivative gives at least 0.32 and reversing it at least 0.64. |
| [current](current.py) · [log](current.log) | Velocity integration and a Fourier primitive on a circulating Gaussian in a degenerate harmonic flow. The divergence error is below 9 × 10⁻¹¹. Omitting the fast current leaves errors above 0.23. This checks the continuity mechanism in a model. |
| [freqcut](freqcut.py) · [log](freqcut.log) | The three measured powers for a smooth frequency cutoff are 0.50000, −0.50007, −1.50000. A quadratic contact gives significantly different exponents. |
| [shield](shield.py) · [log](shield.log) | Direct orientation and anomaly integration of the degree-two and degree-four interior kernels gives residuals below 10⁻¹⁴. Incorrect clock and radial power variants fail. Direct integration gives a cap exponent 1.499933 and checks the point-band formula away from scheduled visits. |
| [cycles](cycles.py) · [log](cycles.log) | A k = 2 surface coefficient, directly summed Newton quadrupole, orientation quadrature and two opposite small couplings in the changing averaged field give a centered first variation. Maximum absolute discrepancy from (4) over six visits and four intermediate times is 4.1 × 10⁻¹⁰. Freezing the quadrupole gives 0.00628. The small-coupling derivative belongs to the orbit model. |

## Corrections and limits

The first plane test used 160 orbital nodes and an error criterion of 10⁻⁵. Its first discrepancy was about 0.00024. I added a second grid, integrated the post-kick ellipse more accurately, and now require a factor close to four on refinement plus an absolute relative error below 0.00007. The control was initially required to differ by strictly more than a factor of two. It converges to twice the signal and is tested for a relative error above 0.9.

The first response-form quadrature lost accuracy at the cutoff for k = 1.15. Factoring out the energy endpoint weight with Gauss–Jacobi integration fixed that case. At k = 3.2 the 44-node rule still missed by about 0.00163. Increasing to 80 nodes gives about 1.44 × 10⁻¹⁰. The final cross-check requires less than 10⁻⁷ in every trial entry.

These programs examine orbit geometry, selected identities, reduced dynamics and exponent arithmetic. They do not integrate the full six-dimensional nonlinear equation through ST or verify permanent confinement. Constants depend on the star and the fixed observation windows. No probability statement about data or prediction for a typical solution is intended.

## Reproduction

Run `sh verify/reproduce.sh` from this packet root or use the portable instructions in the ZIP. The harness checks all manifests before and after, runs 13 programs in sequence with numerical thread limits, compares their logs byte for byte, rebuilds the PDF in scratch using three LaTeX passes, checks the log and compares extracted text. Software differences may require manual comparison.
