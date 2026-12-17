# Author checks for circular resonances

13 December 2026. The paper is a research draft. No independent audit of these new arguments has taken place. The earlier report covered the geometry and trace bound of XXVI much more closely than its Hölder proof and the earlier nonlinear chain.

## Dependencies and failure modes

- The argument uses XXII for the localized response and regular Hardy division, XXIII–XXIV for the Cartesian estimates, sign and regular charts, XXV for the phase and nonlinear source bounds, and XXVI for geometry and operator continuity. It requires the stated regular estimates restricted to noncontact patches. It makes no use of the (V) conclusion or the strict phase gain of the companion paper.
- The contact variable is the frequency drop. Coarea contributes its square root. Differentiating the frequency in physical velocity gives another square root before squaring. The linear and quadratic slice costs in squared norm are ε^(3/2) and ε^(5/2). The leading mixed term that would spoil quadratic expansion vanishes in the complete angle integral.
- The sign estimate is for the normalized pencil at positive height δ/2. Inward displacements put a slice of positive Poisson mass inside the chart. The estimates use the column lift for the slice and the adjoint lift for the source. The reverse off-diagonal coupling is inferred from semidefiniteness of the imaginary part. The full matrix need not be Hermitian.
- The outward case uses weighted spatial point evaluation and one application of the response to preserve the better weak norm. After dividing by ε² the allowed energy loss is ε^(-1/4) up to logs. The regular differentiated test costs δ^(-1/2) times that loss, still below δ^(-1). With a linear contact coefficient the evaluation estimate loses a half power. No such extension is claimed.
- Constants depend on the star, degree and chosen level. The first and second shift spectra are theoretical reductions. No list of actual eigenmodes has been numerically certified.

## Diagnostic checks

| New test | Observation and control |
| --- | --- |
| circle.py | Circular predictions versus direct Newton orbits at five stellar indices. Three approaches have quadratic drops. A nonstationary radius instead has linear drift, and the k = 1.01 check puts this candidate at an endpoint. |
| jets.py | Integrate the radial and azimuthal equations on three stars and take the orbital Fourier coefficients of a smooth quadrupole. Measured powers are within 0.001 of 1, 2 and 3. Omitting the apsidal correction gives a spurious order close to zero. |
| matrix.py | A complex dissipative example with mixed second modes tests left and right Schur identities against a full solve. Omitting the coupling loses an order-5/2 imaginary contribution. |
| evaluation.py | A two-sample radial Green-function model separates the energy and value errors. Final base-two slopes are 1.745 and 1.915, consistent with 7/4 and 2 up to logs. Replacing the difference by a sum gives 1.498. |

The first two tests use the actual equilibrium solver from XXVI. They are not independent replications of its geometry. The last two are stress tests on models. None simulates the coupled nonlinear history or certifies a kernel or shift. Five additional pinned tests exercise the regular shift, contact, product, double-pole and slicing calculations.

The runner checks all package and input hashes before and after testing, compares each log byte for byte and compares PDF text from a fresh three-pass build. No source from a predecessor is rewritten.
