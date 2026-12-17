# Apsidal rigidity and the shielding of an exterior marker

[Standalone manuscript](main.pdf) · [Proof source](main.tex) · [Check log](check.log) · 16 December 2026 · Local research draft

A marker would be a nonnegative stationary population outside the moving core that leaves the protected inner field radial but distinguishes a fixed direction farther out. I found no such marker. The proposed obstruction covers standard quadratic separation mechanisms, including shells with an arbitrary high axial momentum taper. It does not exclude an arbitrary third integral or decide the single-star recurrence problem.

## Results

* **Theorem 1, pp. 1–5.** For a smooth axisymmetric field with the stated strict radial inequalities, suppose only central force acts on occupied particles with sufficiently small axial angular momentum. Then the total field of the shell and protected nucleus must be radial. This also excludes assigning special orientations to closed eccentric orbits to avoid a torus.
* **Theorem 4, pp. 3–4.** A smooth central field with constant apsidal angle on an open set of eccentric rays is Kepler or harmonic on the sampled radial interval under the stated attraction and monotonicity assumptions. The proof uses a variance identity for derivatives of the angle integral. The multileg version gives analyticity on intervals even when the orbit could encounter different radial profiles at the same radius.
* **Theorem 6, pp. 6–11.** Near Kepler, allow torque on the low axial momentum population, with a fixed spherical, spheroidal, parabolic or cylindrical separation tensor as in (5). Its scalar completion can exist just locally on the occupied set. Again the field must be radial. The threshold can be arbitrarily small at each tolerance. Neither torus geometry nor a separable formula beyond the occupied region is imposed. A high axial momentum taper can cross the boundary of the separated zone.
* **Corollaries 8 and 9, pp. 11–13.** The radial core can overlap the marker under the stated hypotheses. Vacuum-separated layers can choose different tensors, with no assumption of radial outgoing data in each upper collar.

## Main proof checks

1. In the two turning-point calculation the derivatives represent signed distributions, not integrable functions by themselves. Multiplying by the squared polynomial first cancels every endpoint singularity. The vanishing variance is then an integral of a nonnegative ordinary function. On several legs the number of polynomial coefficients grows quadratically and the endpoint conditions only linearly. The isochronous version uses only moments containing a positive energy derivative.
2. In a fixed polar cone all particles have small axial momentum. The curl of the tensor applied to the potential gradient vanishes on the positive projection. Its third iterated Laplacian vanishes in vacuum by polynomial degree. Smoothness therefore gives a polyharmonic function on the entire cone. This is why a nonseparable taper away from the axis cannot repair the spheroidal or parabolic constructions.
3. For spherical separation the angular one-form on each meridian is closed and invariant. Its restriction to a fixed angular section is exact. A return to a component makes the change of squared angular momentum zero by iteration and boundedness, even when the local constants in the separated potential have no known global primitive. The meridional return argument is on a four-dimensional invariant phase plane. The full six-dimensional recurrence theorem alone would give no return at zero axial angular momentum.
4. On an open periodic family the separated radial period must be independent of energy. The circular limit gives the differential equation (12) on an interval of minima. Its solutions have one or two reciprocal square-root terms in the angular parameter. The angular side averages the reciprocal square root of a continuous profile. The moments force that profile to be constant. The resulting Kepler alternative has zero density and the harmonic alternative violates (1).
5. The proof needs a smooth potential, especially in the polynomial argument and continuation across vacuum. It assumes a nonnegative stationary distribution on the full supports under consideration, not merely a signed inversion. The marker need not be a function of energy and axial momentum.

The [earlier screened-torus calculations](../../../../single_orbit/parallel/smooth/MARKER.md) gave the signed example, a reserve crossing the core, the direct axis-channel issue and the single prolate shell obstruction. They motivated the project. No previous draft or numerical spectral claim is a proof dependency.

## Verification

Run from the project root with the specified single-worker limits.

    nice -n 10 sh recurrence/return_cost/parallel/binary/marker/reproduce.sh

The [script](reproduce.sh) keeps build files under the matching scratch path, checks warnings and refreshes the PDF and log. [check.py](check.py) tests the vanishing conic for Kepler and harmonic laws exactly with rational inputs, a false cubic control, the circular-limit period formulas including complex conjugate branches, a nonconstant angular control, and the tensor eigenvectors in the separated coordinates. The last build was warning-free. These are checks on formulas and alternatives and do not verify the mathematical proof independently.
