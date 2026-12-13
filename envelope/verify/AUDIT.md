# Forward VIII · Author audit

12 December 2026. Independent mathematical review is pending. No external model or referee reviewed these proofs. Numerical controls and exact arithmetic are separate from the manuscript's analytic argument.

## Analysis checkpoints

* The proof for a moving ellipsoid makes regularity assumptions on its geometric parameters through the vacuum boundary. It does not silently propagate this class from smooth Cauchy data. Theorem 6 shows why that propagation generally fails. Theorem 8 requires the stellar positivity set initially, while Theorem 1 allows a nearby one.
* Transport, determinant normalization and tangency fix the pressure term including its sign. The stationary comparison at identity leaves 35 vector fields. Matching the exterior gravity derivatives through order three leaves rotations and an additional three-dimensional family. Its interior curl is a nonzero multiple of density times the cross product of position with a constant vector.
* The density vanishes at least as distance to power \(5/2\) on a regular ellipsoidal edge. One power comes from \(C^1\) of the distribution and \(3/2\) from velocity volume. The force has three interior derivatives from the boundary equations. Differentiating traces uses the material flow. An Eulerian fourth spatial derivative of the force is not assumed.
* The high derivative bounds use the injectivity of prolonged equations on the fifth derivatives. The frame is chosen by the skew derivative at the origin. Normalization includes the tensor deviation only when it starts at identity. The rotating proof would not justify the same conclusion for an initial arbitrary anisotropic tensor. The nonrotating case avoids the commutator altogether.
* For the initial test, a compact interior energy gap gives analytic spatial moments in the fixed reference flow. There is no assertion of time analyticity for the nonlinear solution. The extra two terms of the force expansion are needed even when the first visible free coefficient occurs at a high order. The current projection is controlled using a uniform Lipschitz bound and a logarithm.
* The sharp source estimate subtracts the energy of third derivatives outside the unit ball. Without that subtraction the lower coefficient would be wrong. For the surface-fall argument the field is compared with a frozen potential along the true characteristics. In particular the norm of the difference from the initial force is present before the argument splits into cases.

## Reproducible checks

| Check | Evidence and control |
| --- | --- |
| [cartesian.py](cartesian.py) | Exact rational computation from unrestricted Cartesian polynomial coefficients. The degrees zero through five have kernel dimensions 3, 9, 11, 9, 3, 0. Scalar harmonic projection of Cartesian components and matching up to orders 0, 1, 2, 3 leave 50, 25, 10, 6 free coefficients in the pair of fields. Interior curl removes three more. This calculation is separate from the vector harmonics used in the proof. |
| [minors.py](minors.py) | Exact reproduction of all five small determinant witnesses. Omitting the last radial condition leaves a spurious radial motion. This check shares the angular formulas with the manuscript. |
| [frames.py](frames.py) | Transport a tilted six-dimensional ellipsoid with an oscillator matrix, then change frames. The three rotating equations agree within \(2\,10^{-15}\). Omitting one commutator gives error larger than 0.66. This checks kinematics in an imposed potential, not exterior matching. |
| [rays.py](rays.py) | Shoot backward to the original energy shell on numerical stars of indices 1.2 and 2.76, and fit the measured velocity radii. The measured ratios to the leading term at time 0.03 range from 1.00024 to 1.00039 for first indices 0, 1, 2, 4. The undriven signal stays below \(8\,10^{-14}\). This uses imposed multipole Taylor data and a higher-order term, without solving nonlinear Vlasov–Poisson numerically. |
| [recovery.py](recovery.py) | Compute the degree-three angular projection by its moment Gram matrix and integrate Cartesian polynomials exactly. The first six lower constants and upper constant agree. Using the entire cubic instead gives different coefficients. The sharp lower tests are limiting Dirichlet functions, with compact approximation justified in the paper. |
| [surface.py](surface.py) | Four numerical stars and a prescribed compact quadrupole. Backward integration measures the initial energy change without using the potential-gap identity. Reversing the sign reverses the leading effect and halving the size decreases the normalized error. The undriven positions agree within \(1.3\,10^{-12}\). This is a test of the characteristic estimate in a frozen field. |

## Reproduction

Run `sh verify/reproduce.sh` in this directory. It checks the manifest, reruns the six tests with byte comparison to their logs, and performs a clean three-pass LaTeX build with warning and extracted-text checks. Scratch files remain in work. Tool versions may affect exact logs on other systems. No numerical test is a time-uniform stability or damping result.
