# Author checks and outstanding verification

15 December 2026 · [Manuscript](../paper/main.pdf) · [Inputs](../DEPENDENCIES.md) · [Review order](../HANDOFF.md)

These are author calculations and finite falsification attempts. They cannot certify the continuous estimates, the new five-time implication or the absent nonlinear upper bound. The independent review requested for the earlier packet covers a different target.

## Proof checkpoints

1. The normalization in (11) follows from averaging the shifted partitions with measure \(ds/p\) and \(d/p=(Npd)^{-1}\). On a fixed slice the free count costs \(O(vd)\) in squared norm up to logarithms. The shrinking-band maximum in (8) is integrated over slices. Applying it on each slice without first selecting by the two integrable step functions in (29) would change the argument.
2. In (18) the uniform energy bound costs \(d^{8/15}\), and the time-weighted Taylor error includes \(Q^2\). At \(Q=d^{-1/5}\) their product is \(d^{2/15}\). The direct angle cost after division by \(d\) is \(d^{1/2}Q\). The first translation errors in §3 must precede the volume loss \(Q^3\). A hard cut on the Fourier transform of a compact patch followed by an arbitrary fixed logarithmic error could miss that distinction. The patch itself is band limited before Plancherel.
3. At the scalar difference step the shorter interval is taken backward from the later time. The change of variables requires all shorter pairs in (23). The chart is enlarged around the initial probes and both shifted endpoints. The set selected in Theorem 8 is independent of the length and includes the same momentum. The maximal selection is performed in time on each slice after the joint budget has been proved.
4. In the prescribed example, the first pulse has the same entrance as the free path. For successive hits one pulls area to the end of the preceding pulse. Intermediate times with no hit see exactly stellar gravity. The sparse train gives \(O(md)\) in norm against a main term of size \(\sqrt{\tau}/Q_0\). The number of impulses is different in the dense cell. No assumption on independence of returning phases enters either estimate.
5. The operator in (39) is positive and acts on invariant volume on the full slice. The trace estimate uses one cutoff squared. The trial vectors of (48) obey one Bessel bound because of phase height, also when the Fourier lattice is completed. The largest possible \(Q\) still leaves both modulation ranges growing. The power \(Q^3\) is paid once in the rank bound. In free motion the fifth trace gains four powers of \(Q\) via the four operator norms.
6. The word with two repeated letters and a singleton in Lemma 12 is the main noncommuting case. The product need not have positive trace for individual distinct tuples. The proof bounds constrained averages after summing the unrestricted indices. In Theorem 13, the gap fraction is \(m^{-4}\), the shift in the scale argument is \(m^5\), and \(m^{-4}(m^5)^{7/10}=m^{-1/2}\). The loss from one repeat is \(m^{-1}m^{7/8}\). Selecting a power scale before estimating these terms is essential.
7. Appendix A uses the star as the free potential throughout. On a kinetic shell of relative width \(h\), the row integral gains \(h^{3/2}\) even for the differentiated operator before paying the amplitude. After taking the square root the remaining gain is \(h^{1/4}\). On short bisection levels the two bounds scale as opposite half-powers of the level length. Their geometric mean has the \(g_K^{3/2}\) power in (59). These calculations need independent scrutiny, including degenerating inner turns.

## Numerical checks

| Files | Result and control |
|---|---|
| [pulse.py](pulse.py) · [log](pulse.log) | Actual Cartesian probe integration through a short pulse at stellar indices 1.14, 1.70, 3.19, with both signs of radial passage. The leading work and weighted work errors fall by about four on halving \(d\). At 0.006 both are below \(5\cdot10^{-6}\). Dropping the impact parameter changes the prediction by about 0.065. This is a single pulse check. |
| [band.py](band.py) · [log](band.log) | Real lifted integration across angular wraps and a noninteger angular carrier versus the shifted spectral multiplier. Final error \(5.58\cdot10^{-11}\). Reversing the frequency sign or dropping the angular shift costs over 0.1. |
| [selection.py](selection.py) · [log](selection.log) | Finite calendar with compressed scale parameters and real contact examples. 35,256 length and start checks, 256 blocked centers. A start too near an older center loses the desired interval. Many positive readings have a negative later prefix. |
| [train.py](train.py) · [log](train.log) | Leading packet amplitudes at six pulse times in a Lane–Emden frequency chart. Direct off-diagonal terms, neighboring-pulse interference, reversed angular signs and a detuning outside the train. No integration of a full train of interacting trajectories. |
| [cycle.py](cycle.py) · [log](cycle.log) | Finite torus analogue of (44). A normal operator and a real-space five-link sum give the same trace. The free complete-period result is computed separately by counting the shifts. Tests cover a nonlinear permutation, a mixture of lengths, replacing kernels by absolute values, and two spectra with one common maximum. |
| [modulation.py](modulation.py) · [log](modulation.log) | A kicked integrable chart checks the backward sign of the frequency tilt in (49), the scaled rectangle and the failure of an unrestricted enlargement. A rapidly oscillating small displacement also distinguishes increments from derivatives. |
| [repetitions.py](repetitions.py) · [log](repetitions.log) | All 52 equality partitions of five labels, six noncommuting positive matrix families, comparison with the distinct permutation sum and a near-concentrated case. The relative identity residual is below \(8\cdot10^{-15}\). In a generic case the sum of moduli exceeds the signed modulus by a factor 1.47. |
| [schur.py](schur.py) · [log](schur.log) | Fixed-frequency radial shell norm off the turn at indices 1.5 and 3.23. A second integration from pericenter checks phase differences. Ignoring the angular momentum dependence destroys the observed decay. The diagnostic does not cover every shell near a turn, the differentiated bound or the maximal inequality. |

The shared [orbits](orbits.py) and [star](star.py) modules are unchanged input copies. The diagnostic uses normalized central enthalpy units.

## Controls refined during development

* In the first lifted test the low angular smoothing width was 0.92. The missing-shift response differed by 0.00885, below the exploratory 0.01 contrast threshold, while the true comparison agreed to \(6\cdot10^{-11}\). At width 0.58 the two controls separate more clearly.
* An offset by 0.83 of a pulse spacing was a poor detuning control. It lands near an adjacent pulse for five rows. Both that observed interference and the far detuning by eight spacings are now checked.
* A guessed ratio of 1.8 for the mixed horizon against the full horizon was unsupported. The observed ratio was about 1.40. The test now checks the exact uniform-horizon formula and a separate change in the spectral maximum and fifth moment. No theorem assumes such a ratio.

## Integrity

The local reproduction script verifies the source and data hashes twice. The package build runs it on a fresh extraction. Build work lives outside the source directory in the designated scratch tree. A successful script diagnoses reproduction only. No conclusion from the predecessor's audit is transferred to this manuscript.
