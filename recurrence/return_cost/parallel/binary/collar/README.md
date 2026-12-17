# Fast transits through overlapping moving cores

[Standalone manuscript](main.pdf) · [Proof source](main.tex) · [Verification log](check.log) · 16 December 2026

These are local transport obstructions to a changing shape in a small stellar ball. No self-consistency is needed. The [separate resonance manuscript](../resonance/main.pdf) drops the stationary trace assumption for a broad class of periodic motions.

* In an arbitrary C¹ field, radial velocity parity on an open fast band throughout a ball makes the potential rotate rigidly there, up to an additive gauge, provided the central speed law varies. The low-momentum derivative on great circles gives the rotation generator. Averaging the transport identity shows that it is constant in time.
* With radial parity only on a spherical collar, the fast law depends on energy and the angular momentum vector. For overlapping harmonic centers, the grazing slope at maximum radius must pay at least one outermost frequency whenever the energy derivative is nonzero. An exposed center is then circular. A separate thin-ball result for fixed analytic center paths gives one common generator from uniform initial closeness alone under the line restriction in the theorem.
* Without any parity, equality of the phase trace on one sphere to its initial values for a short interval around a maximal contact already costs a fixed Cartesian gradient at positive harmonic frequencies. This includes arbitrary ties. Varying the time relative to the same free orbit gives two grazing contacts. The direction minimizing the contact curvature makes all competing velocities collinear. The subtraction uses C¹ data only. With boundedly many centers the comparison uses just uniform values and tangential spatial derivatives at fixed velocity.
* For one radial profile centered at the origin, angular and temporal changes under the energy and momentum trace must be rigid rotations or stationary. Integrating over orthogonal pairs of directions treats the case of collinear gradients of every pair of time slices. With an injective Jacobi trace all active finite analytic deformations at overlapping centers must co-rotate, even on a co-rotating nonspherical background.

The parity and trace assumptions are extra hypotheses. The stationary trace test is local in time and allows unrelated frequencies. The field tests alone do not exclude arbitrary self-consistent recurrence or give a force gap.

Run from the project root.

    nice -n 10 sh recurrence/return_cost/parallel/binary/collar/reproduce.sh

The [script](reproduce.sh) uses the assigned scratch directory and refreshes the PDF and verification log after a warning-free build. The [checks](check.py) include angular averaging, Abel powers and sign cancellation, the fixed-velocity derivative scaling, the tangency span, an ellipse control, and exact paired-contact variations. These are diagnostics only and the proofs have no numerical dependencies.
