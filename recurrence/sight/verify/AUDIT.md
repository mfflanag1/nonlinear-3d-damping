# Author checks and failure modes

14 December 2026. This is a proof draft for independent scrutiny. Neither the earlier periodic review nor any earlier external verdict applies here.

## Analytical checks

The competitive case in the lower bound has RMS force error from the reference at most a constant times σ = m b^(5/2), by the triangle inequality. If the normalized error is unbounded along one subsequence this says nothing about other subsequences, so the proof is on every bounded subsequence. No phase energy of order σ² is postulated.

* The integration variable in the free estimate is speed in a fixed direction at the observed position. The normal direction has no speed derivative there. A finite angular test selects finitely many precession indices even for a general distribution. Near a noncentral resonance the frequency shift from nonzero angular momentum costs O(b²) in radial frequency and O(b) in drift. Only the latter is frozen at the resonant speed. The smooth time window kills the constant term. At zero speed the nonconstant circle coefficient vanishes to first order in speed plus spatial scale.
* In the high-energy part use a shell strictly outside the stellar edge. Nonnegative transported mass bounds the number of visits from below in the shell integral. The time cutoff makes room for the following excursion. In the low-energy part no occupied-label restriction is applied to the comparison error. The region of all labels that reach the lower energy band lies below escape by the integrated field bound.
* Put δ equal to the initial phase C¹ error. After division by m the four costs in Lemma 5 are O(√b), O(δ+b), O(b² T (1+δT)) and O(δ/(mT²)). They vanish with the stated scales. Dropping the angular cap at the source would lose a factor b^(3/2). Pulling an uncontrolled derivative of the true distribution into the integral would not give the claimed estimate.
* The force is a negative gradient, so the identifiable stationary component comes from an even potential and has odd vector parity. Translation control after frame optimization uses the first spatial moment and compact supports. Rapid rotation of the optimizing frame does not affect the radial pairing. A pure circular offset passes this particular radial test.
* The Abel inverse is signed. Its velocity average cancels outside the target except at small speed near outer turns. The residual there has size O(m b³). The total phase perturbation can be much larger than its integrated density. The two corrections use signed mass and energy moments.
* The equimeasurable distribution in Lemma 7 is the bulk alone. It is transported by the true field of the sum, including the signed addition. The frozen part of that addition contributes an endpoint potential term. The moving part costs two factors of T and a factor m b^(2/3). The equality mT² = 1 leaves a vanishing b^(2/3).

## Numerical checks and controls

| Program | Calculation | Check against a different choice |
|---|---|---|
| [orbits](orbits.py) · [log](orbits.log) | Squared-radius quadrature compared with Cartesian pericenter events on 12 Lane–Emden flights, including three across the surface | Omitting the apsidal correction leaves a rotation |
| [filter](filter.py) · [log](filter.log) | Resolved stellar interior resonance with drift and zero-speed endpoint over three window lengths | Absolute kernel at the interior root and omission of velocity vanishing at the endpoint |
| [flights](flights.py) · [log](flights.log) | Actual paths in a prescribed nonspherical force, impulse, angular drift, central residence and initial shell detection | Bound paths meet no exterior shell, while the high-energy controls do |
| [frames](frames.py) · [log](frames.log) | Direct time and space variance for a translated polynomial profile and independent derivative of the spherical mean | Incorrect stationary projection increases the error, and a circular path removes the radial signal |
| [lift](lift.py) · [log](lift.log) | Direct velocity-direction averages for degrees 0, 2 and 4 and radial Green integration at four radii | Drop the Legendre factor or the energy scaling in angular momentum |
| [constraints](constraints.py) · [log](constraints.log) | Solve both correction equations and check the total energy using the radial mass field for the cross term | Reverse the sign of gravitational field energy |
| [coercivity](coercivity.py) · [log](coercivity.log) | Six-dimensional radial trial space, independent density normalization and the dipole translation exception on four stars | Omit the energy-shell subtraction and the largest trial ratio exceeds one |

The orbit code first encountered a list input at the initial event and now uses a dot product accepting both arrays and lists. The first velocity integration in the lift test underresolved the shrinking speed interval near the outer turns. The retained test clips the quadrature interval to the actual support, separately for the correctly and incorrectly scaled lifts. The initial rate guess for that diagnostic was also too fast. The exterior bound in (21) permits a relative force error of order √b. The retained ratios at the three smaller radii are consistent with that order for this particular choice. No sharp exponent for the upper-bound remainder is claimed.

The filter diagnostic uses a high finite-order window and interpolated stellar frequencies. It tests a scalar resonant integral, not every possible initial perturbation. The flight test imposes a potential. The directional, radial Poisson and constraint tests use finite-order polynomial cutoffs. The coercivity test is a finite-dimensional calibration, with the actual theorem supplied by the cited result. There is no full nonlinear time simulation, interval-arithmetic certification or independent proof audit. No numerical constant enters the proof.

## Reproduction

Run `sh verify/reproduce.sh` at the manuscript root. The archive readme explains the portable interpreter choice. Manifests are checked before and after. The seven scripts run sequentially, their logs are compared byte for byte, and pdfLaTeX runs three times with shell escape disabled. Diagnostics are rejected and the extracted PDF text must match. Exact numerical and typesetting reproduction depends on the environment.
