# Spatial frequency in causal stellar response

[14-page manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Review guide](HANDOFF.md) · [Author checks](verify/AUDIT.md) · [Inputs](DEPENDENCIES.md)

**Rung 7 remains open.** The results below are proposed proofs, subject to independent mathematical review. They apply to radial observations and, for the field equation, spherical forces in three space dimensions. The potential is that of a compact isotropic Lane–Emden star with \(1<k<7/2\), with no point mass. Constants depend on the star.

## What changes when the intermediate times are integrated

* **Theorem 1.** Follow a frozen orbit for one delay, observe its radius, choose a fresh velocity at that radius, and repeat. At a critical point in the velocities and intermediate times with fixed total time \(t\), the ratio of spatial frequencies in the coordinate (2) lies between \((1+Ct)^{-1}\) and \(1+Ct\). Neither the number of encounters nor proximity to the radial, circular or vacuum edges changes this bound. Equation (7) gives an error estimate for paths that miss stationarity. The radial passages in §4 give both sharp orders.
* **Theorem 4 and Corollary 5.** A regular interior critical arc of positive angular momentum with nonzero endpoint speeds must begin inward and end outward. At a stationary junction the radial speeds must agree including sign. Center passages cannot reverse that switch. Thus at most one such arc is possible. At the cutoff the orientation statement can fail. Theorem 1 still applies.
* **Theorem 6.** Remove the time variations and the conclusion changes. For every index a finite four-delay critical path exists whose repeated spatial derivative is \(G^l\) with \(G>1\). There is also one with \(0<G<1\). Every junction fails velocity matching. A spatial derivative is a frequency ratio at a critical point. It is not the size of an oscillating field.
* **Proposition 9 and Theorem 10.** An exact Duhamel formula for the nonlinear force uses the varying distribution at each interaction. A variation at fixed phase advance moves the starting position by a unit in (2) and the endpoint by at most a unit. A simultaneous variation of the whole path gives an inverse-frequency estimate for separated input and output frequencies after final time averaging. It includes all velocities and all positive delays. Corollary 12 gives all orders on regular smooth patches. Corollary 13 concerns smoothness away from the spatial diagonal with a fixed final time and interior cutoffs.

## What it costs

For the field estimates the actual support must stay inside a slightly larger fixed negative-energy region on the interval. No assumption fixes the actual vacuum edge at the stellar one. We obtain no future support bound. The estimate for one derivative of the nonlinear coefficient uses its phase derivatives and its elapsed-time weighted time derivative. The absolute sum of the bounds grows exponentially in the window length at fixed coefficient height. An infinite-time estimate would have to use additional cancellation or stability. There is no open class of relaxing data here and no one confined orbit with an absolute late gap. No claim of priority or submission is made.

For a fresh extraction run the commands in the archive README. In the working tree use `sh verify/reproduce.sh` in this directory.
