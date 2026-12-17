# Author checks for nested motions

14 December 2026. No independent review. The proof is conditional on the cited construction in the companion periodic manuscript. The new scripts use one process at a time. No numerical result is a proof input.

## Analytic checks

- The chart in the child uses primed position ωx, physical velocity v and primed time ωt. Distribution values acquire the factor ω². The angular ceiling is in the primed variable L = ω²l in the first inverse only. The second uses the actual Y with physical l.
- At a fixed parent the lower background ellipsoid is bounded below throughout the extra high band on which the angular derivative might be negative. This gives a relative derivative inequality even if the phase supremum of the parent is large. Near the outer boundary the smooth law vanishes with all derivatives wherever the defining ellipsoid test is nonpositive.
- At ω = 1 the unmodified density through the child radius is exactly constant. Removing low energies costs O(d³) in density and log derivatives. The inverse of the error away from d² uses l bounded below by a constant times d². The last signed correction can cross the nominal boundary of the confined population. It has zero density there and is paid for on strictly positive surrounding particles.
- The requirement that the new frequencies avoid a finite rational span leaves choices in every nonempty open interval. It gives no uniform Diophantine constant. All levels are finite. Small translations are selected after all stationary scales are fixed.
- For each earlier transition the excess density is constant in the interior. Taking one spatial derivative separates its annulus from the child. Distinct diameters label the annuli. The first two relative offsets are never parallel at actual times, although they can approach alignment in the closure.

## Numerical controls

| Test | Calculation | Deliberate failure |
|---|---|---|
| [rematch](rematch.py) | Direct angle averages for a polynomial anisotropic population at ω = 1.073 and separate physical speed integration with a nonquadratic Y | Discarding the angular derivative of the parent mean or using the harmonic ceiling |
| [frames](frames.py) | Derivatives of a scalar potential with three nested quadratic interiors and an ODE integration through 62 time units | Omitting the frequency prefactor or using the parent clock for the innermost characteristic |
| [rings](rings.py) | Recovering three phase coordinates by chord endpoints of an analytic annular test signal in 18 rotated and translated frames | Treating every absolute position as a displacement from the barycenter |

The first inverse test uses a finite-order transition, and the second uses a smooth signed test function at finite scales. The force test uses observable scale ratios and finite-order cutoff profiles. The ring test uses a radial signal with the required support geometry, without solving a gravitational inverse problem for that signal. These checks exercise identities and do not certify the positivity margin of any entire parameter choice. They do not simulate an infinite-time coupled solution.

## Reproduction

The local driver verifies the source and dependency pins, rebuilds all three logs, runs three PDF passes and compares extracted text. The complete archive also carries the separate first-paper reproduction driver. Byte comparisons can be sensitive to library versions. The one-period construction and this extension have separate failure boundaries.
