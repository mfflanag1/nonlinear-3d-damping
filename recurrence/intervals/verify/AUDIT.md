# Author checks of the multiple-frequency extension

14 December 2026. No independent review of either paper. The stationary input is the annular paper. Its own regular primary, bridge and outer continuation remain necessary.

## Analytical checks

At fixed geometry the two homogeneous terminal solutions span all Cauchy data. Cutting them to zero on the left yields two smooth forces in the linearized ODE, realized by harmonic lifting at the unit-frequency base. The two controls do not have to reproduce those same densities off the base. Small coefficients preserve positivity because the supports are compactly inside the angular band. The interpolation uses a smooth frequency as a function of energy, leaving a strictly convex inequality in the two velocity coordinates.

Replacing the potential in the translated layers produces a telescoping sum. Every shifted annulus sees the full radial field of its own shifted profile plus its acceleration. The signed dipoles see precisely the harmonic law relative to their interpolating frames. The velocity coefficient in the scalar product is the reciprocal square frequency. Expanding spin around zero in each frame gives the derivative of the angular momentum of the interpolating center, including the cross terms with the parent.

Annular masks avoid all translated gradient supports at their boundaries. Adjacent plateau densities differ and the innermost density is nonconstant. Integrating the gradient squared gives a nonzero denominator in every frame. Recovery from the force is used only to separate exactly equal shapes. Phase continuity into the quotient uses the original L² topology. No limit operation differentiates L² convergence.

## Numerical tests and boundaries

| File | Quantity computed | Failing control |
|---|---|---|
| [control](control.py) | Physical velocity response of the companion band, backward terminal ODEs and a finite difference of the forward nonlinear potential response with prescribed Eulerian sources | Turning off the density response |
| [cross](cross.py) | Three nested spin changes by phase cubature and acceleration by finite differences of a model potential | Dropping parent shifts in the moment expansion and subtracting every potential at the origin |
| [centers](centers.py) | Gradient-squared centroids of translated test distributions on a fixed spherical grid | One unpartitioned centroid |

The control test uses outer-coordinate potential perturbations scaled by h² and radial displacements by h, over a shorter gap than in the proof. It prescribes the two manufactured densities in the nonlinear comparison and tests their first derivatives at zero control. The actual invariant lifts only have those densities at the base. The cubature surrogate has matching Gaussian moments through degree three. The test potential in the acceleration check has exact quadratic windows but is not required to solve Poisson with a nonnegative source. The centroid example tests the observation formula independently of any stellar model. No script establishes the full nonlinear solution.

## Reproduction

The driver checks package pins and input hashes, rebuilds logs, runs three PDF passes without shell escape, rejects warnings and compares extracted text. The companion driver covers the stellar input diagnostics. Exact byte comparisons use the author's local numerical and PDF toolchain.
