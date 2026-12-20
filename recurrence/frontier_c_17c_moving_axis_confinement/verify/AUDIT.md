# 19D · Author checks and limits

19 December 2026 · [Manuscript](../paper/main.pdf) · [Proof guide](../HANDOFF.md) · [Scope](../STATUS.md)

**Independent mathematical review is pending.** All numerical and rational diagnostics have zero evidentiary weight for the theorems. The new arguments and the local analytic dependencies remain provisional. Rung 7 remains open.

## Serial offline replay

From this package run the following command.

~~~sh
sh verify/reproduce.sh --with-inputs
~~~

The replay needs Python 3.10 or newer with the standard library, a matching pdfLaTeX installation with Latin Modern, microtype and the declared packages, plus pdfinfo, pdftotext and pdftoppm. The local build used TeX Live 2026. The byte comparison is a check on the installed toolchain. It is not a claim of identical rendering across TeX versions.

[replay.py](replay.py) checks exact inventory and [SHA256](../PACKAGE.sha256) membership, the unfiled receipt and its evidence, source inclusion order and both diagnostic transcripts. With the input flag it also reads and checks all 23 [predecessor pins](INPUTS.sha256) and line 3 of the contract in the TeX source and both local guides. It creates two clean build directories in series under the package and checks the manifest again after their removal. HOME, temporary directories and TeX caches point within this package. No network access or source regeneration is required.

[build.sh](build.sh) disables shell escape, fixes the date environment, makes three passes and requires stable auxiliary data with zero final warnings, bad boxes or missing characters. The [build log](build.log) records 27 pages, 12 numbered results, 39 labeled equations and the PDF hash. The replay compares both PDFs byte for byte against the packaged [main.pdf](../paper/main.pdf), verifies the report, extracts text and renders every page, checking nonempty pages, references and the open status.

## Exact rational checks

[Source](exact.py) · [Transcript](exact.log). Twelve comparisons each actively test a failing alternative. The finite system and toy shell laws are independent of the manuscript files.

| Quantity | Independent calculation | Rejected control |
|---|---|---|
| Projected energy and stationary lift | Solve directly for the two complementary components of a four-coordinate Hamiltonian model. Evaluate the completed square. | Reverse the sign of the polarization or the projected correction. |
| Torque and visibility | Differentiate sparse Cartesian monomials with the sphere Lie bracket. Integrate by exact moment products. The order-two second derivative has pairing \(-256/2205\) with \(Y_4\). | Halve the coefficient or drop the nonzero odd torque. |
| Circular direction and cone | Enumerate integer null directions for a rational indefinite Hessian at frequency ratio \(3/2\). Compute the corrected derivative directly. | Allow odd planar indices or flip the correcting sign. |
| Radial continuation | Compare the two frequency readings in the reversed plane. | Reverse the azimuthal index without changing the radial index. |
| Power bookkeeping | Substitute one illustrative range of block exponents, including the derivative cost. | Make the smoothing exponent too large. |
| Height and energy transfer | Integrate a shifted monotone threshold exactly and integrate the energy polynomial by independent five-point quadrature. | Reverse the second-order displacement cost or the energy transfer sign. |
| Exact rank family | Compare radial velocity moments by polynomial integration at two indices. Verify three levels of the implicit kinetic form by direct substitution. | Drop the velocity-square factor or freeze the angular coefficient at zero energy. |

The rational Hessian is a local algebra test. It makes no assertion that a stellar index realizes this matrix. The illustrative exponent does not set a universal time or amplitude for the physical estimates.

## Numerical checks

[Source](numerical.py) · [Transcript](numerical.log). Eight independent comparisons use ordinary floating-point arithmetic. Every row has a failing control. No stellar eigenfrequency, self-consistent trajectory or asymptotic exponent is established numerically.

* Direct Cartesian Runge–Kutta integration in a smooth anharmonic toy well compares the signed orbital coefficient to the reversed frame. Omitting the radial index change fails. Near a circle the first and second radial orders have measured amplitude powers about 0.97 and 1.97 in radial excursion. The first order fails the quadratic test.
* Exact latitude rotations followed by a symmetric time difference and sphere quadrature give the fourth-degree pairing approximately \(-0.116099\). A half-size coefficient fails.
* Directional velocity integration in an axisymmetric ellipsoid agrees with the determinant factor to under \(5\cdot10^{-5}\) in a harmonic test. The reciprocal factor fails.
* A two-height split supplies a positive concentration margin in a finite threshold scan for a small shell transfer. An excessive transfer violates the test.
* A dyadic endpoint sum distinguishes the logarithmic Osgood modulus from a fractional power with finite reciprocal integral. Only the finite sum is checked by the script.
* On two sheets with volume \(e^3\) solve 127 pairs of threshold crossings by bisection. The measured displacement power is 1.9983. One sheet alone gives power 1.
* Integrate the implicit kinetic form by numerical speed inversion along velocity rays. The volume factor agrees within \(6\cdot10^{-8}\) at four test pairs. A frozen angular coefficient fails.

## Analytic review priorities

1. In [Section 5](../paper/particle.tex) retain the joint law of the linear field and the selected particle. The time shift is in physical units. The near force is removed after taking the small-amplitude limit, using the shell estimate for both energy and squared angular momentum. Check the factors of \(|v|\), the dependence on the smallest shell and the difference between a finite list of orbital indices and countably many temporal levels.
2. In [Section 6](../paper/barrier.tex) occupied cancellation is applied only to interior regular resonances. The proof on the exterior continues a resonant curve to the occupied side with a uniform coefficient estimate. Verify signed continuation through the radial end, the radial density estimate from the generator domain and the single exceptional direction at the circle. The planar parity restriction comes from inversion of the complete evolving solution.
3. For the [prepared proof](../paper/main.tex), the phase comparison is relative to the transported profile, while the force estimate returns to the autonomous equation. Check the positive sign of the added response energy, the angular strain estimate before the mesh stop and the true transport source of the comparison. The prepared launch can be smoothed inside a vanishing interior patch with \(C^1\) distance tending to zero. No normalized \(C^1\) bound is claimed.
4. In [Section 7](../paper/shape.tex) pass from a small mean distance to a single continuous orientation on a subinterval only after imposing the three half turns and compactness. A signed limit of forces with unrestricted orientations would not suffice.
5. In [Section 8](../paper/competitor.tex) check the equal-volume derivative at the central minimum, the comparison at every height threshold and the energy retuning. The first stationary candidates pass the conserved quantities and the convex inequalities required of a weak limit. In Section 8.3 check the cancellation in six-dimensional shell volume, the stronger regularity needed for the derivative of the implicit solve, and the positive energy variation along each ray. This second construction matches all height integrals for the two smooth perturbations. Their dynamical accessibility, the triaxial alternatives, all-future confinement and recurrence on one fixed launch remain unresolved.

6. Equation (9.1) only restricts weak tangents of hypothetical stationary representatives on a common box. The orbital mean may change. Use strong compactness of the fields for the product in the stationary test, and the linearized height pairing before taking late time averages.

No external review, publication or submission is implied.
