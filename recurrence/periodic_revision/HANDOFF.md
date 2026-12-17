# Referee guide for the quantitative periodic example

This manuscript stands alone. Read the proof before checking these suggestions or the test programs. The independent review of the 13-page source found no false assertion. Focus first on the new proof in §3.4. See [the response](RECONCILIATION.md) after an initial reading. Please report mathematical defects with precise equations, distinguish gaps from false assertions and state the strongest surviving result.

## Desirable independent attacks

1. Recompute the physical velocity Jacobian and the sign and normalization of the lower flux in the harmonic inverse. Test nonpolynomial annular densities. Does the division of the logarithm by the lift width preserve the density exactly while bounding the lift independently of that logarithm?
2. Check the harmonic density construction with both auxiliary laws present, including disjoint cutoffs and traces at the two spatial joins. Continue the actual Poisson ODE, rather than a harmonic surrogate, to exclude other occupied intervals. The expression E²−l can be negative outside the harmonic annulus.
3. Check the inward continuation and two free parameters at the regular center. Track which parameters can depend on others. The role of the small positive bridge is crucial. The zero-bridge state is an auxiliary limiting comparison.
4. Recheck the smooth positive partition in the two scaled turning margins. Try to disconnect a velocity fiber at its last point of overlap. Test whether the bridge touches the band and the primary, and whether the uniform displacement estimate actually controls the signed phase correction, including Cartesian derivatives.
5. Verify the translated formula (21) and its potential by substitution into the transport and Poisson equations. Track the signed contribution to the mass, first moment, spin and energy. Check smooth joins at zero radius and in the vacuum.
6. Derive the phase costs (24) from phase volume, and test the tolerance exponents through the ultimate mass and energy dilation. Uniform C¹ smallness throughout time in fixed coordinates is claimed only for sufficiently small displacements.
7. Optimize force distance over every rigid motion. First prove that any competitive translation is already small in the outer variables. Only then is the constant-field difference valid wherever the compact excess can contribute. Check both limits in the final translation estimate and test all nearly coincident phase pairs. The constant should not require a lower bound on the ratio of displacement to shell thickness.

## Scope

Check the claim in the stated topology, including how the common-in-time support bound depends on the chosen datum. A separate target is the problem with a single phase-space box imposed across the entire approximating family and simultaneously vanishing C¹ phase distance. The paper makes no inference of genericity or asymptotic instability modulo translations from the large excursion in the barycentric frame.

For reproduction use a fresh copy of the review packet. Do not edit pinned inputs. All numerical diagnostics have limitations described separately.
