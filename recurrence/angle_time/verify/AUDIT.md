# Author checks of angle, work and fluctuations

These are local consistency and sensitivity checks. None computes a fully self-consistent nonlinear evolution to the claimed time scales. No independent review of these proofs has taken place. The [manuscript](../paper/main.tex) and [input inventory](../DEPENDENCIES.md) distinguish analytic claims from prior results and optional computer-assisted inputs.

| Diagnostic | Independent calculation and control |
|---|---|
| [Surface](surface.py) · [log](surface.log) | Quadrature and orbital shooting for 15 boundary periods and slopes, including the diameter, at \(k=1.47,1.5,1.53\). Largest relative discrepancy \(1.21\cdot10^{-7}\). A half-leg normalization gives at least 50% error. Sampled signs cannot certify a closed interval. |
| [Fold](fold.py) · [log](fold.log) | Compare the one-period integral to harmonic resolution as a pole approaches a stellar orbit. The observed inverse-width powers for differentiated tests are 0.9989 with the material ratio and 1.9951 for the frozen-ratio control. |
| [Strip](strip.py) · [log](strip.log) | Evaluate the oriented integral in a manufactured Hamiltonian transport with a changing clock. At the finest resolution the derivative and the material identity agree to relative \(1.3\cdot10^{-14}\). Dropping detuning, dropping acceleration and reversing the spectral conjugation give errors of 10.7%, 1.5% and 9.5%. |
| [Width](width.py) · [log](width.log) | Resolve the continuous frequency integral by subdivision at actual poles with a hyperbolic change of variables. The normalized values lie between 0.13 and 0.25 on the sample. Ignoring the angular dependence gives 101.42 in the last narrowest slice. |
| [Center](center.py) · [log](center.log) | Integrate the central coefficient after a compact canonical deformation using stellar turns. Its ratio to the predicted value reaches 1.000026 at scale 0.02. A deformation without the required volume property gives a markedly different coefficient. |
| [Clock](clock.py) · [log](clock.log) | Forced orbits with independent work integrals, including a passage through zero. Position comparison at fixed physical time is 25 to 62 times worse than at equal phase on this sample. This is a forced model. |
| [Packet](packet.py) · [log](packet.log) | Compute a harmonic of a smooth primitive by actual orbit shooting in a shrinking strip at a fixed inner turn. The complex launch measurement approaches a nonzero coefficient with relative error 0.000379 at scale 4096. A fixed detuning leaves less than 0.008 of that coefficient. This tests the frozen launch only, before feedback. |

The [stellar](star.py) and [orbital](osc.py) helper routines are shared. The tests are not independent stellar solvers. In developing the strip check, an initial parity choice cancelled the acceleration control. An added even harmonic makes this control sensitive to the term being tested. Finite differences, sampled widths and angle quadrature have no formal error enclosures.

## Proof audit

* The per-particle estimate on the first time scale uses a compact regular band. The confinement deduction only needs a smaller band between each pair of distinct energies. In particular, the proof never takes the inverse uniformly up to a member of the exceptional set.
* The material correction differentiates only in the orbit and velocity variables at fixed height. At the vacuum height one uses the oriented area bound. The longer estimate has logarithmic losses and the packet calculation does not test optimality of that longer scale.
* The force estimate uses a fixed cutoff in energy even when some particles leave the negative disk. The physical force includes the exterior remainder. A signed average and the mean of the squared norm are different observables.
* The examples choose data after choosing their scale. The endpoint in the late-window example has small fixed initial tolerance. For the mean example the normalization compares to the original star, retaining the stationary bias. Neither gives the absolute late gap on an individual orbit required in the [contract](../notes/CONTRACT.md).
* The [runner](reproduce.sh) enforces identical logs and PDF text after a three-pass build, and rejects final log warnings and missing characters. Proof review is still needed, especially for angular summation, moving spectral widths and nonlinear remainders.
