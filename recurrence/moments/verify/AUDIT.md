# Author audit of the spatial moment bounds

14 December 2026 · No independent review. The PDE and stationary claims are analytical. These numerical calculations test local ingredients.

## Proof checks

The coarea comparison at a fixed angular parameter gives wᵖ times the velocity derivative weight when the angular detuning is small. Away from circularity, the segment on the downhill side supplies a strictly larger speed. The integral in angular momentum for the conjugate exponent p′ costs a constant times √Λ w^(1−p′). The remaining speed power is two. For p = ∞ the angular integral is logarithmic. In the no-crossing case one needs the square root of width divided by detuning for the largest angular range, then the uniform derivative in energy for the middle range. These estimates are applicable after averaging rotations, without imposing spherical symmetry on the original phase distribution.

For the example with crossing, the two square roots in the target quotient simplify to √s. This gives the required positivity of the differentiated Abel data even when a positive bridge is included. The beta integral has value π, so the factor 2/π in the law combines with 2π/√s in the fixed energy density. Continuation uses the concavity of the squared-radius ceiling, with the energy parameter held constant. The upper density bound for the logarithmic lower estimate follows from the strip width, independently of the peak phase density.

## Controlled calculations

| Test | Check | Deliberate change |
|---|---|---|
| [trace](trace.py) | Exterior orbital segments in Plummer potentials and the phase L² derivative of a near-circular harmonic population | Delete the angular detuning or halve the transverse derivative of l |
| [trans](trans.py) | Radial-speed quadrature of an Abel law and finite differences of its derivatives on an exterior orbit | Wrong kinetic sign or omit the energy derivative of the turning strip |
| [residence](residence.py) | Outgoing and ingoing radial motion through a shell, integration to the next turn with vacuum continuation | Estimate residence in proportion to width over detuning |

The first test uses a finite exterior segment, a cancellation-stable difference of potential values and endpoint quadrature after an earlier adaptive quadrature warned of roundoff. The second uses a polynomial smoothstep, the interior energy weight, no bridge, and Kepler kinematics outside the test interval. In an initial design replacing the strip by its central position barely affected the nearly flat density and supplied a poor control. The retained test changes the kinetic sign. The third uses the force of a positive shell with an enclosed mass and continuous field. It only probes the indicated radii and does not require a stationary phase representation for that model. Across a factor of a million in relative width the linear residence estimate loses about a factor of a thousand. No test substitutes for solving the full equilibrium or for verifying the companion constructions.

The driver verifies inputs and package pins twice, matches logs exactly, checks a three-pass build for diagnostics and compares extracted PDF text against the supplied file. Exact reproduction uses the author's local toolchain.
