# Energy transfer and force fluctuations in a compact star

**Research draft for verification. Rung 7 stays open.** The paper treats the actual spherical, three-dimensional gravitational Vlasov–Poisson flow near one compact isotropic Lane–Emden star with kinetic index \(1<k<7/2\) and no point mass. It uses prior project inputs, identified [here](DEPENDENCIES.md). The numerical diagnostics have no role in the proofs.

[Read the manuscript](paper/main.pdf) · [LaTeX](paper/main.tex) · [Referee guide](HANDOFF.md) · [Author tests](verify/AUDIT.md)

## What the bounds say

Start with nonnegative classical data of bounded height and common compact support, and relative convex integral at most \(C\varepsilon^2\). Use the reference potential when measuring energy changes. The frequency set \(\Sigma\) is defined by a real boundary value of the radial response. A regular band is compact, noncircular, at negative energy, and avoids this set at all nonzero harmonic multiples of the stellar frequency. No assumption that the set is empty enters the first three rows.

| Result | Scope |
|---|---|
| Theorems 1–2 | While a particle stays on a regular band, its work on an interval of length \(1\le h\le\varepsilon^{-1/2}\) is at most \(C\varepsilon\sqrt h\), even on diameters. Interior populations attain this scale for \(\varepsilon h^2\) sufficiently small. Initial phase \(C^1\) distance can tend to zero. |
| Theorem 7 | From a fixed negative launch margin, the entire support stays in one common box through \(c\varepsilon^{-9/7}\log(2/\varepsilon)^{-4}\) in both directions. The corresponding time for probes with squared angular momentum at least a fixed positive number is \(c\varepsilon^{-4/3}\log(2/\varepsilon)^{-6}\). This restriction leaves the source unrestricted. |
| Theorem 10 | In spatial force \(L^2\) on any interval of length \(T\ge1\), after subtracting one linear stationary correction, the signed mean has size at most \(C(\varepsilon/T+\varepsilon^{3/2})\). For equality of superlevel areas on almost every angular momentum slice this bound holds against the uncorrected star. The correction need not be an equilibrium. |
| Theorem 10 | For the same corrected force, the root mean square bound is \(C(\varepsilon/\sqrt T+\varepsilon^{4/3})\) if \(\Sigma\) is empty. In general the bound concerns the time transform of the interval restriction outside a fixed neighborhood of \(\Sigma\). No later support condition is used. |
| Theorem 15 | Slice rearrangements have late-window root mean square mismatch at least \(c\varepsilon/\sqrt T\) to **any** one \(L^2\) field with independent rigid motions at each time, up to \(T=c_0^{2/3}\varepsilon^{-2/3}\). At this endpoint the initial \(C^1\) estimate is small for small fixed \(c_0\). It vanishes along families with \(\varepsilon T^{3/2}\to0\). |
| Theorem 16 | A different family has a signed bias of exact order \(\varepsilon^{3/2}\) against the original centered star on every interval of length at least \(C\varepsilon^{-1/2}\) inside \(|t|\le c\varepsilon^{-4/5}\), extended to \(c\varepsilon^{-5/6}\) if \(\Sigma\) is empty. This example has initial \(C^1\) distance \(O(\varepsilon^{1/5})\). |
| Proposition 18 and Corollary 19 | With the earlier linear exclusion and period inputs at \(k=3/2\), the unfiltered estimate applies on an open interval about that index. Its width is unknown. The certificate computations were not repeated here. |

## Limits

The sharpness statements are finite-time tests with varying data. The signed bias could persist even after complete relaxation to another field. At fixed \(\varepsilon\) both error bounds permit small motion forever. There is no proof of permanent confinement, convergence of an open set of initial data, or two infinite sequences on one solution with a positive absolute force separation. See [the campaign target](notes/CONTRACT.md).
