# Repeated central passages and confinement of a compact star

15 December 2026 · Local proof draft · Independent review pending

[16-page paper](paper/main.pdf) · [Source](paper/main.tex) · [Review guide](HANDOFF.md) · [Author checks](verify/AUDIT.md) · [Dependencies](DEPENDENCIES.md)

**Rung 7 remains open.** The question is whether all sufficiently small data in a specified open class with a single uniformly confined population relax to an equilibrium field, or whether one can produce an arbitrarily small launch with a late absolute force gap along two time sequences. This paper treats spherical solutions in three dimensions near a compact Lane–Emden star without a central point mass. It advances the problem of keeping the same particles confined when force variation is measured at the critical root mean square scale. It does not assume a uniform bound on late phase derivatives. It does assume bounds on force variation that are not known to follow from small initial data.

## Main result

Start at time \(A\) after establishing a fixed negative stellar energy margin for every occupied point. Up to a hypothetical first exit through a larger negative energy ceiling, fit one fixed field on each overlapping interval of length comparable to \(N=2^i A\). Use spatial vector \(L^2\), allowing independent translations and rotations at each reading. Normalize the squared time integral by \(N\), including on the final truncated interval. Denote the square root by \(B_N\).

**Theorem 1.** Suppose the field error and the worst radial phase area error on low squared angular momentum slices at \(A\) sum to at most \(A^{-\sigma}\), with any fixed \(\sigma>0\). There is a \(c>0\) such that

\[
 B_N\le A^c N^{-3/2}
 \quad\Longrightarrow\quad
 \text{all particles remain in one common box through }\exp(A^c).
\]

The hypothesis on the distribution is used once. The coefficient and the horizon can both grow. No usable numerical value of \(c\) is given. For each fixed \(P>1\), even \(B_N\le N^{-3/2+c/P}\) suffices through \(A^P\). The earlier [confinement paper](inputs/confinement.pdf) had a sufficient test at critical size with an extra central current hypothesis. Its assumptions strictly above the decay threshold already gave permanent confinement. The new finite-horizon conclusion removes that current test under the one-time slice preparation.

The new argument compares actual source trajectories with frozen ones on intervals almost as long as \(\sqrt N\), down to squared angular momenta of order \(1/N\) up to powers of a scale parameter. Source labels with excessive angular or energy error are counted on successively shorter intervals. The estimate for a generation with parent length \(u\) gains \((u/\sqrt N)^{1/4}\). Summing these losses avoids charging every central crossing to every exceptional label.

## Two ways to reach infinite time

Theorems 6 and 8 impose additional measurements on the same solution. All measurements may stop at a hypothetical first exit. The frequency windows below may widen by fixed powers of \(\log N\). Exact integral definitions, normalizations and thresholds are in (5), (30), (32) and (33).

| Result | Required information on every scale | Consequence |
| --- | --- | --- |
| Theorem 6 | Space-time force error from the **star** at most \(N^{-1}(\log N)^q\). Small time-integrated spectral mass at squared angular momentum \(\ell\lesssim N^{-1}\), orbital harmonics \(|j|\sim\sqrt N\), energy Fourier variable \(|\xi|\lesssim N\), with the stated logarithmic allowances. | Permanent confinement. Both fixed harmonics and much finer oscillations can persist. The star comparison is already a force assumption. |
| Proposition 7 | Arbitrary bounded free transport in the stellar potential. | The spectral mass is at most \(C N^{-1/2}W^3\) for window factor \(1\le W\le N^{1/4}\). This includes arbitrary fixed logarithmic powers for large \(N\). The nonlinear extension is open. |
| Theorem 8 | A close initial field, fitted \(B_N\le N^{-3/2}(\log N)^q\), and little force energy at radius \(N^{-1/2}\) and temporal frequency \(\sqrt N\) with the stated logarithmic allowances. | Permanent confinement. The force tends to the gravity of one compact stationary weak solution with the same mass, at \(O(t^{-2/3}(\log t)^{2q/3})\) in spatial \(L^2\). Averages over every sequence of intervals with lengths tending to infinity converge weakly to this same phase law. |

Under the critical comparison to the star, an exit would require both concentrations on **one common scale**. The two frequencies have different meanings. The temporal transform uses the centered radial force with zero extension on the truncated interval. The orbital transform acts on the actual distribution in the static stellar chart.

## What the counterexample rules out

**Proposition 9** prescribes nonnegative mass with Poisson gravity, bounded current, continuity, constant total mass and bounded spatial force derivative. A Newton trajectory initially inside the star crosses the energy ceiling for an arbitrarily small critical force coefficient. The pulse times follow the actual center crossings. This excludes a proof from those mass and force estimates alone. The prescribed phase law violates Vlasov transport. It is not a counterexample to gravitational relaxation.

## Connection to the delayed launches

Section 10 alone relies on the earlier [Observation Theorem 5](inputs/observation.pdf) and its inputs. Its first delayed stop gives the one-time preparation with \(\sigma=1/6\). Either the same solution remains in the common box through \(\exp(A^c)\) or another window starting at or after the stop violates the improved force bound. None of the cost of reaching the stop is reused. The launch still depends on the delay. No repeated positive absolute gap has been proved on a single confined orbit.

The [diagnostics](verify/AUDIT.md) are checks of mechanisms. The packet is a proposal for independent mathematical review. No publication or submission decision has been made.
