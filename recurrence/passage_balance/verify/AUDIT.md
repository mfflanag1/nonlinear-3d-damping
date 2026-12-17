# Author checks for What a stellar energy record requires

15 December 2026 · Local proof draft · Independent review pending

[Paper](../paper/main.pdf) · [Status](../STATUS.md) · [Proof guide](../HANDOFF.md) · [Inputs](../DEPENDENCIES.md) · [Reproduction](reproduce.sh)

## Proof checkpoints

* **Claim boundary.** A record above the previous support maximum supplies a speed margin for the two-root formula. No such gap is assumed for arbitrary test particles. The estimate of large source speeds applies at the times of observation. It does not delete those labels throughout the solution. Near a diameter the unrestricted current follows only after removing the long temporal average. The upper bound in (46) needs no speed margin.
* **Critical power.** At rms size \(d^3\) the single interval estimate costs \(T d^2\). The signed test in (45) attains this size for a family with connected supports. No fixed positive gain follows by taking the parameter to zero. Independent placement of the same construction on many blocks would discard transport between them.
* **Response.** A preliminary estimate charged each packet for the entire interval and gave only \(d^{1/2}T^2\) in the force comparison. The draft uses residence for (37), the common-frequency Gram estimate for (38), and restriction to the same small momenta in the two work estimates of (42). The remaining logarithmic losses allow the stated \(T\le d^{-1/2}\Lambda^{-6}\). Extrapolation to \(T\asymp d^{-2}\) fails. A direct cubic Taylor expansion at the vacuum edge is unnecessary. The proof uses the exact triangular first moment and an energy primitive.
* **Long correlations.** The signed pulse supports are \(O(d)\) up to logarithms in angle. Their angular means vanish on each orbit. On free transport a primitive gains a factor \(d\), and energy differentiation costs at most logarithms before composition. On the true map the chain rule leaves (58). Its first term allows folds and its two product derivatives cannot just be dropped. The optional stronger separation uses the previously circulated maximal estimate. The \(N^{5/6}\) version avoids it.
* **Open issue.** Neither the concentration estimate (48), the spectral test (25), nor cancellation in (52) has been derived from (1) alone. The older nonlinear remainder in *Crossing*, equation (54), has not been bounded in full. Equation (54) in the present draft concerns a different calculation.

## Numerical checks with controls

These are diagnostics of specific formulas, independent integrations or test models. None evolves the full nonlinear construction numerically or certifies a uniform analytical inequality.

| Script and log | Result |
|---|---|
| [kernel](kernel.py) · [log](kernel.log) | A numerical intersection search on the two radius legs and direct integration agree with the two-root work at four impact parameters to absolute error below \(3\times10^{-14}\). Reversing the sign, using the diameter formula off a diameter and dropping the speed gap fail. |
| [harmonics](harmonics.py) · [log](harmonics.log) | Direct clock sampling versus the signed harmonic sum on a smoothed, nonperiodic Gaussian train agree to \(10^{-12}\). Wrong phase and missing impact delay fail. |
| [visits](visits.py) · [log](visits.log) | Enclosed mass on the two curved stellar legs versus independent Cartesian evolution of the source at closest approach. Four indices and two energy and momentum choices each. The largest relative discrepancy at \(d=0.0055\) is \(1.34\times10^{-5}\) to displayed precision. Halving the length twice cuts errors by about sixteen. Replacing the radial power changes the result substantially. A shifted packet reverses the sign. These are individual free packets. |
| [energy](energy.py) · [log](energy.log) | Canonical radial dilations at four indices. Direct energy, the pointwise primitive and Poisson energy agree to relative error below \(3\times10^{-10}\). A reversed field sign fails. Omitting crossing labels loses between 0.6% and 35% of the first moment in these tests. |
| [gram](gram.py) · [log](gram.log) | At fixed temporal frequency invert the stellar frequency separately for each harmonic. The numerical Gram matrices include up to 768 rows. Quadrupling the final band parameter multiplies the largest eigenvalue by less than 1.8, whereas rows with artificially locked phases give a factor near four. This does not verify the logarithmic bound uniformly. |
| [powers](powers.py) · [log](powers.log) | Exact rational exponents for the source count and impulse estimates, plus numerical minimization of shell costs. Second-order temporal cancellation, an overlong time horizon and exponents at or above six lose the relevant gain. |
| [peaks](peaks.py) · [log](peaks.log) | Sampled prescribed waveforms retain comparable total band energy. For duration 128 the aligned share is about 0.303 for pulses and 0.00243 for a swept frequency. The fourth statistic stays near 2.48 for pulses and falls by a factor about sixteen for the sweep. A single fixed clock misses a varying period. |
| [lag](lag.py) · [log](lag.log) | Two narrow odd angular profiles in a computed stellar frequency chart. Resolving all overlaps at lag 997 gives signed integrals below \(3\times10^{-11}\) while their unsigned counterparts exceed \(4\times10^{-4}\). An artificial identity map gives much larger correlations. This is a model for the free step of Theorem 12. |
| [probe](probe.py) · [log](probe.log) | On a folded area preserving map, integrating by parts with a regularized reciprocal slope agrees with direct evaluation to \(1.2\times10^{-14}\) on the finest grid. Dropping either the coefficient derivative or the output frequency term changes the answer by more than 5%. This checks a chain rule on a model map. |

## Corrections during testing

The first optimization test asked for eightfold growth at \(p=8\) across a finite range and obtained 7.73. The revised comparison tests the growth of successive increments on equally spaced log scales, contrasting it with linear growth at six. A transcription of \(p\nu_p\) in that script used \(5p+1\) and was replaced by the product itself. The proof uses \(5p/2+1\).

A coarse spectral mesh gave about 0.249 inside a line and a guessed 0.75 threshold was inappropriate for half-width \(1/H\). The mesh was refined and the expected share is now computed by integrating the squared sinc profile. The first Gram test ended at band 192 before a clear separation. Both that range and the extension through 768 appear in the log. In the folded map test a linear weight made the output frequency derivative effect \(2.1\times10^{-10}\). A varying weight and relative checks against the signed integral and quadrature residual now resolve that term. An initial overfull equation and an incorrect comparison citation to a proposition instead of the earlier orbital lemma were corrected.

All 24 pages of the new manuscript were rendered and inspected. The reproduction script checks the manifests, repeats the nine logs byte for byte, rebuilds four manuscripts in scratch, rejects warnings and box errors, compares extracted layout text and checks the pins again. This checks artifact consistency. The proof still requires independent mathematical review.
