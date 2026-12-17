# Author audit of the occupation estimate

14 December 2026. The positive example relies on the annular and intervals manuscripts. The lower bound uses only transport and Newton gravity. No third-party audit is claimed.

## Vulnerable points

The condition on the Kepler force error is integrated against the actual density. A trajectory can experience a short large force. A small error integral on one trajectory is used only after discarding a set controlled in mass by the averaged error bound. The observation may be fragmented. After normalizing one component of the larger collar, the scalar forced equation has a bounded coefficient regardless of the length of the component. Its constant term is determined by observing the trajectory on a set of positive relative measure. Even one endpoint on the spatial edge of the collar contradicts the resulting bound for small m.

There is no initial exterior mass assumption in the orbit proposition. Low impulse for a particle starting close to a circular orbit implies that it never leaves the collar. The high impulse labels are charged to the integral estimate. This is needed to take a velocity difference of the initial data at a scale larger than the occupied tube width while retaining a lower bound.

At the field step the singular kernel must be integrated in angle before using the radial triangle inequality. The radial derivative of the shell potential and the normalized angular derivative have bounded multipliers even at high degree. The argument requires no summability of the individual multipliers in degree. Spherical symmetry is only needed to reduce the angular moment to the ordinary one.

The upper example has a transition near the energy cutoff where derivatives of the reference may be singular. The proof restricts the order strictly below k + 1/p and uses an energy coordinate with uniformly nonzero gradient there. On the outer band, the estimate for two derivatives gives the third potential derivative needed to obtain a third derivative of the law. There is no assumption of a uniform higher derivative of the solutions after switching on all the small perturbations.

## Control calculations

| Test | Main quantity | Deliberate change |
|---|---|---|
| [orbit](orbit.py) | Actual time integration with an increasingly short transverse impulse and a separate fast transit | Double the central attraction to violate the small impulse requirement |
| [newton](newton.py) | Near-shell quadrature of the radial and tangential forces of zonal and order-one harmonics through degree 36 | Omit the angular Green function denominator |
| [shift](shift.py) | Third velocity difference on a cold distribution in polar variables, normalized at order 3/2 | Use an increment of size m² rather than m |

Orbit tests a prescribed force, with the shortest impulse resolved by a separate integration interval. Newton uses signed angular test modes to check the linear force operator. Shift integrates the radial velocity difference in each local frame and checks the power of m. The proof uses a single fixed Cartesian increment on one selected patch. None of these scripts constructs the full nonlinear example or certifies the compactness argument.

The driver verifies all local inputs and pins, compares the raw logs, builds the PDF three times with shell escape disabled, rejects layout and reference warnings and compares extracted text to the supplied copy. Exact comparison uses the author's numerical and TeX toolchain.
