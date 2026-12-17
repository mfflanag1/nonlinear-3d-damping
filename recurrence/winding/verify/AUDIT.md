# Author checks and questions for a referee

14 December 2026 · [Proof](../paper/main.pdf) · [Scope](../STATUS.md) · [Dependencies](../DEPENDENCIES.md)

**Independent review pending.** The analytical arguments stand on their own. These tests target individual identities, limits and failure modes. No test integrates the entire self-consistent long-time stellar evolution or certifies an inequality by interval arithmetic.

## Attempts to break the argument

1. **Wrong limit law.** In §5 the endpoint limit need not be stationary or equimeasurable. Use its mass and kinetic energy by tightness and bounded speeds. Use the time average for the invariant law. The winding step acts before taking the weak limit of the material levels. Check the order of limits at the end of §7. No positive common energy floor survives taking the perturbation size to zero.
2. **Loss of turns.** In Lemma 7, replacing argument lifts by principal angles loses the entire effect. The transport rectangle fixes the lift. The endpoint paths can differ because they are homotopic in a closed disk avoiding the exterior particle. Each endpoint may use its own projection axis. Coarea counts intersections with multiplicity and the exterior set retains area. This is where simple connectivity is used.
3. **Vanishing twist.** Check the two turning-point singularities in Lemma 5. Bounding their overlap by a constant fails. In §7 check the action scale of the last exceptional orbits against the square of the height scale after integrating the thin velocity band. Verify the derivative comparison near a shrinking circular radius as well as at fixed radius. Finite-index and finite-action tests cannot certify either endpoint.
4. **Particle traces.** Lemma 8 estimates signed work. Absolute values before time integration discard transverse cancellation. The small-radius bound uses speed-weighted residence, including slow particles. Check the order of trajectory differentiation and transverse velocity integration for Lemma 9. The extra cancellation depends on both the filter and its primitive.
5. **Self-consistency.** In §9 the reference-trajectory calculation is only the leading term. Verify the signed strip transport, the uniform comparison of actual paths on the annulus, the response of the smooth core and the area form of the contact chart. The fixed-height example for the first exponent does not assert the histogram condition. The second uses \(a=h^{1+\sigma}\) with fixed positive \(\sigma\), then chooses \(\sigma\) small for a proposed stronger power. The logarithmic loss is harmless only for this comparison of powers.
6. **Escape of a thin set.** Section 10 uses a cutoff mass fraction, with integrable derivative locally uniformly in positive occupied angular momentum. Test the case of a disk split across a large empty band. One exterior group alone could have the same winding as the outer disk point. Two groups have separated frequencies. Their areas stay positive and only the exterior test particles must stay bounded in the integrated path estimate. The fraction limit is therefore zero or one almost everywhere, and continuity on the connected angular momentum interval rules out losing entire slices. No continuity of individual limiting energies is required. The conclusion under the contradiction hypothesis is tightness with compact limiting density. Permanent confinement is a separate estimate requiring (5) or (6) and a uniform initial energy margin.

## Numerical and symbolic checks

Each row refers to a Python program and its stdout in this directory. The first three checks are reruns from the companion. The other nine were written for this paper. See [provenance](../DEPENDENCIES.md).

| Log | Observation | Control |
| --- | --- | --- |
| [radialclock](radialclock.log) | Scaled orbit error at most \(1.73\,10^{-7}\) on the sample | Omitting the mean or reversing the sign fails |
| [bandturn](bandturn.log) | Central and near-circular return derivative ratios within 0.001 of one | Slower force-gradient decay gives order-one errors |
| [twistidentity](twistidentity.log) | Symbolic radial comparison and stellar sign test up through \(k=3.45\) | Removing a derivative destroys the sign |
| [braid](braid.log) | Time integration and material arc integration agree within 0.00072 radians on three weakly forced stellar wells | Principal arguments miss at least seven turns and a harmonic well loses differential rotation |
| [projection](projection.log) | Projected coarea and the line integral give 29.3207 on a long spiral | Net displacement misses turns and full length exceeds 13,000 |
| [outertest](outertest.log) | Model outer-turn overlap agrees to relative error \(3.79\,10^{-10}\), logarithmic slope 0.636627 | A bounded approximation misses the divergence |
| [center](center.log) | Cartesian speed-weighted length tested down to radius \(10^{-6}\) | Unweighted time divided by radius reaches 250,000 |
| [worktrace](worktrace.log) | Powers 1.500000 at tangency and 2.000001 at signed transverse crossings | Unsigned integration gives 1.000001 |
| [filter](filter.log) | Required kernel and primitive moments below \(2.1\,10^{-17}\) | Ordinary kernel leaves terms above 0.0044 |
| [foldstar](foldstar.log) | Stellar contact chart and leading work power 1.499997 at three indices | Equal angular momenta collapse the chart |
| [area](area.log) | Finite difference weighted area error below \(10^{-11}\) on the model chart | Dropping the Jacobian gives over 59 percent relative strip mass error |
| [bands](bands.log) | Half the differential winding gap exceeds 22 radians on three stars with the outer probe escaping past radius 84 | Equal energies at distinct phases give less than 1.66 radians |

The first bands trial failed its angular resolution guard at small momentum. The retained experiment uses a finer time grid, momentum 0.4, an interpolated enclosed mass and independent Cartesian return times. It tests relative angles with an escaping trajectory in a fixed star. It does not test convergence of a mass fraction over infinite time.

The first version of the worktrace diagnostic extended a linear smoothed step beyond its compact transition region. Its failure led to restoring the positive part in the quadrature. The retained negative control independently removes the signed cancellation. The stellar contact test measures the leading term on reference orbits. Gronwall control of the response is analytical.

## Rebuild

[The runner](reproduce.sh) checks three manifests before and after reproduction, treats Python warnings as errors, compares stdout byte for byte, runs three LaTeX passes with shell escape off, rejects warnings and bad boxes on the final pass and compares extracted PDF text. Byte equality of PDFs is not required. Library versions may affect the last digits of logs. Use a scratch copy and the README in the archive for a portable Python path.
