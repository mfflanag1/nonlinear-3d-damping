# Author checks · 14 December 2026

This is a proof draft and a reproducibility package. The diagnostics test particular steps and controls. No finite sample establishes the uniform analytic estimates, and no independent referee verdict is claimed.

## Proof checkpoints

* Direct integration of radial time gives H and the angle subtraction π. The frequency estimates are for the two commuting rotations. Counting both parities in an upper bound is harmless. The latest frequency test uses only allowed pairs. Plane frequencies cannot be dropped even at small angular momentum.
* In (14) small energies require either a root spread estimate or a speed band. Summing all energies after taking a worst-case logarithm would reintroduce a loss in the large plane indices of §7. We sum dyadic bands using their phase volume before summing the plane index.
* For (16) the initial neighborhood of a selected hot label has volume of order m⁶. Positivity gives mass of order δ m⁷. A compact bound on velocities alone does not control integrated torque at large distance. The effective potential argument only bounds that torque up to the first possible arrival at a fixed radius. This is why the exterior visit must be detected at an early time. The final positive power 1/84 is small.
* Equation (17) uses the dyadic tail from (20). Using only the unrestricted second moment would require T d^(3/2) large and would lose the weak-signal range. In §5 the two options for Y are distinct. Only (7) uses the separate density estimate (19). In (6) the additional initial term at a restart costs at most a constant times (d/B)^(3/2) times (B^(9/5) T^(3/5) + B^(2/5) T^(−1/5)). At the longest time the first product inside parentheses is of order one.
* In the time rms upgrade one uses L² tests throughout. The product of the local rms factors for input and test is summed with the interval lengths. The hot density bound without confinement is only in time mean. Under a common support bound one can move the upper collar beyond W(R₀+1) and remove that term on interior time intervals. The force-period argument covers at least one whole period in the middle half of the window. No estimate on a vanishing initial time layer is asserted.
* The two surface exponents can produce integer or logarithmic cases. The proof differentiates the integral on each open side, uses interior analyticity for integral a₀ on the left, and checks the next coefficient if the leading jet cancels. The distribution bound for c′ on the exceptional speeds is needed because at T comparable to B^(−3) a uniform bounded phase error need not hold simultaneously for all p. The final p sum uses an exponent strictly greater than one.
* The paired argument never bounds the two model terms separately. At fixed λ the two static terms cancel before the change of variables. The gradient dual norm contributes λ^(5/2), the earlier observation costs λ^(−1/2), and only then can λ tend to zero. A novel orbit is not constructed by this comparison.

## Diagnostics and controls

| Script | What it checks |
|---|---|
| orbits | Independent Cartesian flights versus the regularized turning-point integrals, with the uncorrected angular advance as control. |
| channels | Direct action quadrature versus two inverse frequency substitutions. Allowed pairs (1,−345) and (1,−217) cross zero with residual below 3×10⁻¹². Omitting the plane rate gives values above 0.52. Omitting the inverse derivative also fails. |
| multiplets | Direct rotated spherical harmonics through degree 64 recover plane weights with errors below 3×10⁻¹⁴. Uniform weights even on allowed parities fail. |
| flights | True characteristics in a prescribed noncentral field. A hot trajectory visits the shell, a low-energy one does not. This test does not simulate a self-consistent star. |
| restarts | Integrated fast modes versus a frequency integral, with an omitted Jacobian and the stationary mode tested separately. |
| streaming | Direct orbit work for a nonradial potential versus the derivative of the corrected average. The largest relative error is below 2×10⁻⁷, while the full angular advance gives errors above 0.98. |
| edgejet | Numerical ninth derivatives of exact finite-cutoff Abel integrals on both sides. Includes the analytic interior and a logarithmic exponent. Omitting the product shift spoils agreement. The test uses stellar R and M and the local model integrals, not numerical ninth derivatives of an entire star. |
| speedmix | Binned square norm of the joint speed and angle density for three stellar models. Refining 256 to 1024 bins barely changes the mixed norm. The single-speed control continues growing. Finite bins alone do not establish integrability. |
| grazing | Single-angle oscillatory quadrature against a phase with a flattened critical point. |
| dilation | Rotated Cartesian observations with paired versus unchanged clocks. |
| pairing | Dirichlet gradient norm with a large static background. The wrong dilation exponent and changed time law fail. |
| balance | Rational powers for the two restart costs, long-window source terms and displayed table. Covers 601 parameter values and both sides of an incorrectly placed restart. |

The first channels trial used an exclusion margin of 0.045 for the wrong Jacobian. The k = 2.78 ordinary channel changed by 0.0394 with the factor dropped and agreed to approximately 10⁻⁹ with it present. The diagnostic margin was reduced to 0.03. A subsequent parity check changed the ordinary p = 2 to p = 3 and the resonant p = −344 to −345 for n = 1. The final smallest wrong-factor discrepancy is 0.0431. Raw mismatches are preserved in the shipped log. None of these margins enters the analysis.

## Reproduction

Run `sh verify/reproduce.sh` in the packet directory. The script checks the source and input digests, runs twelve programs sequentially with numerical libraries restricted to one thread, compares the logs byte for byte, compiles the paper three times, rejects warnings and layout errors, and compares extracted PDF text. The archive has a separate digest. The local milestone receipt is outside the archive. No external audit, registry update or publication is implied.
