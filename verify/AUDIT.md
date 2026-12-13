# Internal proof audit and verification record

**12 December 2026 · nonlinear 3D gravitational Vlasov–Poisson**

This is a self-audit of the accompanying research manuscript. It is neither an independent referee report nor a computer-assisted proof. The verification scripts challenge specific analytic steps with floating-point experiments. None of their outputs is a premise of a theorem. No simulation of the nonlinear evolution has been used.

## Release checks

| Item | Result |
|---|---|
| Manuscript | 2,415 lines of TeX, 32 PDF pages. Three pdfLaTeX passes, zero final warnings, undefined references or bad boxes. |
| Reproduction | Five independent script invocations, byte-identical logs on rerun. Rebuilt and shipped PDFs give identical layout-preserving text. |
| Environment | Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3. One numerical process at a time in the reproduction script, numerical libraries capped at one thread. |
| Source SHA-256 | `5da62cf85eabcf0732e98606165ccf04cccb7c16820982c68482f11d22db5e82` |
| PDF SHA-256 | `dddf006e940e00714ca95f90489c363e955f22abd65f0fbdfcf4abb6ea4a3b38` |

Run `sh verify/reproduce.sh` in the project directory. The script uses `nice -n 10`, the designated Miniforge interpreter and disabled Python bytecode writes. It compares the fresh outputs in `work/reproduce/` to the shipped files, without resetting the reference logs. Timestamps in a new PDF can change its binary hash. The reproduction check uses extracted text. The separate file integrity check uses `shasum -a 256 -c verify/SHA256SUMS` on the shipped files.

## Checkpoint 1 — Geometry and neutral directions

- The squared-radius equation gives a divided difference with a positive kernel. At zero angular momentum the period increases with energy and the precession correction H₁ is strictly positive. Hence the action determinant is nonzero there, including the one nonanalytic corner. Compactness alone would not give finite-order control away from that edge. Section 2 uses analyticity in a neighborhood of the rest of the closed action set, including a symmetric expansion at double roots.
- The determinant sublevel exponent β is existential. It is not fitted from a grid. Neither a global sign of the determinant nor a sign of the apsidal derivative is deduced. The proof allows interior curves of zero temporal frequency.
- A velocity-odd transport invariant belongs to the odd wave kernel. The three boosts give additional null directions. The three translations belong to the even problem. Describing the entire odd kernel as six-dimensional would be wrong. The estimate is in the transport norm. The first-moment matrix is M times the identity, which permits removing the three translation coefficients under the momentum constraint.
- In the mixed-sector linear energy argument of Section 9, the invariant part of the even data is fixed. The remainder lies in the closure of the range of transport on odd functions because transport is skew-adjoint and interchanges parity. The time average of p x is zero. Thus the moment condition survives the subtraction. This is needed for the uniform bound used at the nonlinear horizon.

## Checkpoint 2 — Two observations and late-time summation

1. At fixed source and observed positions, a nonsingular velocity-to-position Jacobian leaves no nonzero velocity variation. Generic use of the radial cancellation direction in 3D would fail.
2. The small-angular-momentum estimate uses both endpoints. If both are close to the center, either the source velocity volume is small or convexity of the squared radius gives a short transit. It never divides by the radius there.
3. For fixed source and mode the normalized Lagrangian frame gives a determinant sublevel exponent 1/3, including a simultaneous collapse of three columns. The second delay test uses a perpendicular in (w,j) and a forced radial variation equation. Its second derivative controls the missing angular variation. Its sublevel exponent is 1/2. Both tests are integrated in delay before taking spatial operator norms.
4. The common normal derivative of the observed phase equals the angular derivative divided in absolute value by r R |sin α|. The inverse branch is defined only after the determinant cutoff. At a singular sweep the out-of-plane angular variation would be zero, contradicting this cutoff. Temporal frequency itself is never a denominator.
5. Lemma 5 records explicit losses. With β from (4), A = 1 + ceil(5/β), B = 128 and N₁ = 160(A+B+300), the bounds reduce to C U¹⁸ h^(1/8) + C(U/h)^N₁ b^(−1/4) on the b-th source block with U one plus the block separation. B is chosen after the Fourier count. The localized change of variables counts six source coordinates and the adjoint estimate freezes four transverse coordinates. The unit-block gain θ = 1/(64N₁) is small but positive.
6. Composing with the interacting kernel costs two more powers of block separation. Both row and column sums go to zero on late tails because the local time width grows subpolynomially. A power weight instead needs (1−γ)(N₁+3) < θ and γ > 1/2. No optimality is asserted.

## Checkpoint 3 — Nonlinear construction, vacuum and uniqueness

- The linear wave sine kernel is at most linear in delay, including zero modes. The two-sided convolution identities are first proved on finite intervals. On infinite intervals the input class used has all polynomial moments integrable. No claim is made that the inverse alone is bounded on every growing weight.
- Smooth classical data are continued by the cited global Cauchy theorem. The terminal construction uses only C¹ regularity at the material boundary. Velocity integration, a local Newton-kernel subtraction and a Lipschitz bound handle the spatial derivative of the force. The argument does not differentiate the polytrope twice across vacuum.
- Tail existence uses finite terminal problems with uniform support, sup and derivative improvements. Tail uniqueness passes first to the field identity at each fixed time. The terminal discrepancy then tends to zero by the spatial L² Poisson estimate. The infinite inverse and time weights enter afterward.
- Mass equality for a returning solution follows from flux and the velocity bound. A particle population remaining outside a strictly enlarged negative energy sublevel would contradict weak return plus the equality of mass. Positivity is essential here. Compact support and conservation subsequently fix the center and momentum.
- The equivalent density formulation starts from a polynomial bound on the support from mass and bounded density. The far Newton integral pays this polynomial. The resulting bound on the logarithm of the phase derivative closes by an integrable coefficient. Uniform compact support was not inserted as a hypothesis.

## Checkpoint 4 — Scope of the integral criterion

- The one-sided gap argument uses a compact frequency averaging factor to produce a finite measure, a Cauchy integral on a shifted half-plane, and its logarithmic integral. The proof is included in the paper. The finite-integral construction uses Ingham's summable widths. The paper includes the periodic final-state, nonlinear phase mixing and kinetic stability references.
- The divergence proof covers every degree on a center and a vacuum collar, the entire monopole and dipole and any sector with finitely many orbital pairs. The zero mode is absent by the projection condition. The one-sided result cannot be applied separately to individual modes from a bound only on their observed sum.
- Section 6 constructs a smooth profile with full temporal support for one spatial observation in every sufficiently high degree. It uses a regular frequency rectangle, a countable family of nonzero functionals and positivity of the resulting correlation measure. It supplies no rapidly decaying example in the divergent case.
- Degree-one examples have independent axes with disjoint radial observation ranges. The force fraction is a ratio of weighted future L² norms. It is not a pointwise-in-time ratio. The examples accumulating at the vacuum and radial sets vanish there to every order. The proof does not assert an automatic rate for arbitrary traces.

## Checkpoint 5 — Static removal and localized obstruction

- For the chosen central test all orbits in its first slot have small j. The only nonconstant near-zero channels then have frequency j gₘ with |gₘ| bounded below. Other resonances can enter the opposite slot through the responding field. A separate finite-order action sublevel estimate gives a positive power of convergence to the static limit along complex rays, without any transverse-crossing assumption. It uses spatial Sobolev control on the union of restricted action sets.
- In (39) the stationary correction is small for the narrow initial cutoff in (29), while the trace term is independent of that width. The cutoff is fixed before taking the time limit. The factor 2 in the logarithmic coefficient comes from d(j²) = 2j dj. The angular constant is 4π²/(4π) = π.
- Subtracting the real-width integral before the complex-ray limit yields the integrable y/(1+y²)² majorant. This avoids a Dini assumption. The inverse transform of u log u tested away from zero gives s^(−2) with positive sign. The measured force uses minus the gradient of W. The zero-mean time test kills an arbitrary static field, even a different one on each interval.
- The nonlinear comparison error is bounded by C ε² H⁹ in time L² with spatial field energy. The localized test costs at most C T^(3/2) including its normalization. Relative to ε this gives C ε H^(21/2) = C ε^(1/8). Only T → ∞, ε → 0 with 2T ≤ H = ε^(−1/12) are used. There is no conclusion about divergence for a single nonzero amplitude as time tends to infinity.
- The general smooth datum contributes its radial even trace to (43). Replacing the velocity by its radial component costs the orbital average of min(1,j/r), bounded by C√j. After deleting radial phase arcs of length √j the sweep correction is O(√j) as well. The odd trace cancels between branches. Its resolvent term is constant plus O(|z|^(3/2)) with polynomial dependence on the ray. The constant is annihilated by the compact time test.
- For each selected harmonic the coefficient is a nonzero continuous real functional on the same moment-constrained space. The witnesses near the center may use different annuli in the same compact set. The intersection of the countably many nonzero loci is dense. This gives no constants uniform in angular degree.
- For (44) the projected subtraction drops out of the nonzero spectral channels. With support of A separated from the center, vanishing for every central V annihilates polynomials in the reciprocal shifted energy against a finite weighted measure. The moment and Abel arguments force A = 0. A fixed central V can fail. The smooth approximants cut the projection off only near the radial edge and remove the energy boundary. Their small admissible amplitudes are not uniform. The proof never claims the unmodified projected datum is smooth.

## Numerical falsification attempts

All scripts use the actual Lane–Emden solution with central drop one, including its polytropic normalization. The common file [star.py](star.py) integrates the equilibrium mass system and supplies both turning integrals and a Cartesian flow with optional variational equations. These are finite samples. They cannot certify an action sublevel exponent, an infinite-dimensional lower bound, or a nonlinear scattering theorem.

| Script and output | Cross-check and outcome |
|---|---|
| [geometry.py](geometry.py) · [log](geometry.log) | Nine two-endpoint tests compare the variational prediction with four perturbed 3D shooting problems at two scales. Largest scaled discrepancy 1.114 × 10⁻⁴. At k = 1.5 and the resonant (−3,4) mode the prediction is 34.8258162 and the shooting value is 34.8258062. Three (−2,3) orbit closures have defects below 2 × 10⁻¹⁰. Samples include the radial-vacuum orbit, exact circular and central orbits, near-focus sublevels and independent finite differences of the two-frequency Jacobian. |
| [antonov.py](antonov.py) · [log](antonov.log) | Green kernel quadrature, a measured translation residual and velocity-odd polynomial trial spaces. Four indices from 1.15 to 3.15. At k = 1.5 the fine static q₂ is 0.441731 and the momentum-constrained dipole trial minimum is 0.674832. A finite trial minimum is an upper bound on the variational infimum before quadrature error, never proof of the coercivity bound. |
| [threshold.py](threshold.py) · [log](threshold.log) | At k = 1.5 and deficit 0.26 compute precession in two coordinate systems, the real-width slopes for two cutoff widths, and complex logarithmic ratios for degrees 2, 4, 8. The direct cosine integral against a localized polynomial bump derivative tests the sign without using the Laplace inversion. Fine-grid free prediction 0.00011389134020, observed 0.00011389133999. This is a single-energy slow-channel calculation. The test bump has finite endpoint smoothness and the scaled frequency integration has a finite cutoff. |
| [traces.py](traces.py) · [log](traces.log) | Cartesian propagation for velocity-dependent highest magnetic components at k = 1.25, 1.5, 2.5 and m = 2, 4, 6. At j/jc = 0.005 the even error relative to the independent radial integral is below 7.2 × 10⁻⁵, and the signed odd moment divided by its absolute integral is below 0.008. |
| [probes.py](probes.py) · [log](probes.log) | Fit a sign-changing annular combination to cancel the first central measurement on 256 nodes. Re-evaluate both measurements on 512 nodes. At the three indices the first normalized residual is below 5.4 × 10⁻⁷ while the second ranges from 0.00296 to 0.00479. This checks a consequence of (44), without assuming any fixed probe works for all data. |

## Failed checks and resolutions

- At k = 3.15 a 512-node static quadrature gave a translation defect about 2.91 × 10⁻⁴, larger than the 2 × 10⁻⁴ target. Doubling the mesh gave 7.27 × 10⁻⁵. The script checks both refinement and absolute error.
- At j = 0.001 the direct angular quadrature with 112 nodes missed the precession tolerance of 10⁻⁴. Using 256 nodes reduced the discrepancy to 5.12 × 10⁻⁷. The subtraction-based computation uses its own integration.
- A 140-node logarithmic mesh missed the complex-ray logarithm by about 1.90 percent at u = 1 + 4i. The real-width convergence test remains at 140 and 220 nodes. Complex rays use 1,024 nodes. The largest relative discrepancy across the nine refined ray tests was below 8 × 10⁻⁹.
- The initial log scanner misread the `warning/error` text in the `infwarerr` package description as a warning. The final scanner checks actual warning diagnostics, undefined commands and bad boxes. The full log was also inspected.
- The unrestricted integral necessity proof did not close. A full-spectrum example explains why applying the radial gap argument globally would overstate the result. No numerical evidence has been used to fill this gap.

## Separate radial integrity record

Only the user-authorized referee fixes were applied in the radial project, following two complete checks against the matching 327-file manifests. The original source hash was `064cc48b92d7ed6ac49f95689d33c6a6225d0909c187aab0621383406251a8c1`. The revised source hash is `17877ed21ae350055d5723c483c7b854d56d367f230293d855c9e95dacf2fce5`. The staged and applied sources compare byte-for-byte. The revised 43-page PDF has SHA-256 `9472a5230aa9bc41ac6d8285d5192334408f493b3b6e1e266a1bcd9b8a26fd68`. See the separate radial issue ledger for the corrected y² measure, strip proof, boundary scope and remaining referee items. Neither manuscript has received a new independent external review.
