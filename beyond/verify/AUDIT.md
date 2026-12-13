# Author audit and reproducibility

13 December 2026 · Manuscript-level self-audit only. No external model or independent referee participated in this release.

## Forward XIV

| Potential failure | Check and scope |
| --- | --- |
| Static response missing | The field is obtained by solving the even stationary response, not by using the bare orbit population as the source. Equation (12) includes the subtraction from the energy form. The response is symmetric and the potential of an odd normal distribution is zero. |
| Nonzero atoms at opposite frequencies | Lemma 4 retains them until the final algebraic cancellation. The central difference of the test flow is bounded and skew in the invariant measure. It commutes with transport. Only spatial potentials are differentiated in the limit. |
| Uncontrolled continuous spectrum | Compactness is in the field slot. Rank-one time averages converge in tensor norm by the product spectral theorem, including the case of singular continuous spectrum. The tolerance fixes the fast length before the small amplitude limit. |
| Escape and the translation kernel | The centered cutoff uses total momentum to obtain speed O(ε²). Escaped mass and energy beyond the collar are O(ε²). The weak limit is centered and carries no boost. Appendix A includes proofs. |
| Singular plane coordinates | Use compact regular actions first. The sphere velocity has one angular derivative in L² there. The commutator runs in area coordinates only. Extend a solution by its weak trace with zero velocity at either endpoint to justify equality at specified times. The final angular derivative of a projected C¹ potential costs 1/j, integrable against the j-weighted volume with the propagated bound on q/p. |
| Nonlinear uniqueness | No uniqueness of the coupled spherical transport equation is asserted. Each subsequential curve has the same initial shape derivative. Conservation plus the exact quadratic splitting forces strong field convergence for prepared limits. |
| An inadmissible prepared tangent | The ideal lift need not be a positive-data direction at the cutoff. The argument uses interior approximants with exactly corrected moments and then chooses the amplitude separately on each ray. It does not require the ideal lift to be admissible. |
| A rotating or displaced copy | A first translation derivative has odd potential, so the degree-two observation removes it. Matrices at distinct slow times would have to stay on one conjugacy orbit. The derivative of the trace of the cube is nonzero for the constructed limiting data. The dense-set conclusion uses translations alone. |
| Interchanging quantifiers | The relatively open ball is common to small-amplitude rays. The admissible amplitude threshold can depend on the fixed smooth direction. A weighted integral growing as ε decreases does not imply an infinite integral for any one solution. |

## Forward XIII

* The period calculation uses a positive derivative only at an interior circle, followed by analyticity. It makes no assertion of a globally monotone period at fixed angular momentum. The barrier was checked with exact rational arithmetic. A preliminary test incorrectly expected the cubic truncation to fail the differential comparison at 8. Its residual there is positive. The actual failure is the entry bound, 24000/821 > 27.
* Compactness of the singular frequency set alone does not supply a usable gap. The countability proof separates the radial and circular endpoint frequencies and the critical surface values before the weighted trace argument. The band argument then uses the exact conservation of angular momentum in spherical symmetry.
* Full 3D uses a separate mechanism. At j = 0 the correction to π in the advance has strictly positive first coefficient. Positive angular momentum in the occupied interior keeps both roots within the analytic star. The determinant sublevel estimate allows zeros. The global B1 inequality is unused.
* In Lemma 16 the action dependence of the longitude and radius must be retained on each frequency cell. The inverse derivatives have a large-time denominator. There is a polynomial loss in the velocity cutoff, chosen before the small shell power. The second encounter uses a coarse position test and then a fine duration test, avoiding a derivative estimate on the long perturbed flow.
* For rough data the last partial block costs up to ε^(15/16) after summation. The sharper estimate uses an initial O(ε) supremum difference. Theorem 14 asks only for a small fixed initial collar. Its primary application uses the original occupied sublevel.
* The gap-phase statement needs spectral separation and a support collar with minimum frequency above the gap. The calibration gives the shift 3τ/2 on the derivative of a mass-preserving dilation. The polynomial trial for gap existence does not certify simplicity or separation.
* The two compactness arguments use different observations. Cancellation in XIV concerns torques of invariants. It does not cancel the general gap projections in XIII.

## Seven checks

| Program | Independent calculation and control |
| --- | --- |
| [barrier.py](barrier.py) | Differentiates the effective force, inverts its Taylor series, checks transformed polynomial coefficients exactly and tests the failed cubic entry bound. |
| [circular.py](circular.py) | Recomputes twelve small-orbit slopes by turning quadrature at four indices. Maximum relative discrepancy 4.4e-5. Removing the cubic-derivative square fails on each. |
| [band.py](band.py) | Compares real-time stellar work to the bounded primitive, checks a resonant drive growing by eight on eight times the interval and tests second-order remainders under an added acceleration. |
| [phase.py](phase.py) | Checks the gap normalization against a finite-difference eigenvalue slope of a discretized stellar response. A changing orthogonal coordinate system tests the derivative pairing. The finite model does not compute the continuum nonlinear coefficient. |
| [twist.py](twist.py) | Compares the analytic radial determinant limit with Cartesian returns integrated through the pericenter, using separate derivatives in energy and angular momentum. Largest relative discrepancy below 1e-6. |
| [cancel.py](cancel.py) | Tests the opposite-frequency cancellation with a non-diagonal interaction model. Replacing the commuting rotation by a skew noncommuting generator leaves a visible term. |
| [torque.py](torque.py) | Computes the angular derivative by stepping normals on the sphere. It gives 0.2285714284 against 24/105. The even-only control vanishes. A finite element solve on three actual Lane–Emden stars gives a nonzero quadrupole torque on both grids. Dropping the static response changes the result. |

The finite-dimensional tests check mechanisms and signs. They do not certify estimates for all orbits, the spectral exclusions, the nonlinear limit or any asymptotic nondecay claim. The angular kick is a derivative test, not an integration of the feedback equation. The shared shooting utility star.py is copied from Forward XII. The response quadratures adapt its orbit grid. Exact arithmetic is confined to barrier.py.

## Release check

Use `sh verify/reproduce.sh` from beyond/. The manifest covers source, PDFs, notes, scripts and seven log files. Working renders and rebuild directories are excluded. The final PDFs have 24 and 11 pages respectively. Earlier project manifests from forward through windows, the paper_full release and the quantitative freeze were rechecked. The earlier quantitative verifier reported 5 root, 211 snapshot and 1091 original entries. One read-only digest pass reported a sandbox priority-setting warning. The full check was repeated with working low-priority scheduling. Files outside this release were not edited.
