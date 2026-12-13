# Forward XI · Rigidity, linear damping and long oscillations

12 December 2026 · Proposed proofs with author checks · Independent review pending

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Proof checks](verify/AUDIT.md) · [Review guide](HANDOFF.md) · [Manifest](verify/SHA256SUMS)

**Rung 7 remains open.** These results concern a single star, no point mass, and spherical dynamics. The nonlinear hypothesis below requires regularity through the time interval under study. Small initial data and common compact confinement alone do not supply it.

## Nonlinear rigidity

Write \(E=|v|^2/2+U_*\) with the original stellar mass and radius normalized to one. Measure the perturbation in a defining function \(A\) for the evolving distribution. A displaced cutoff is allowed. The two cases are

* **I.** \(f=a(-1-A)_+^{k'}\) for \(k'\) near a reference index \(k\). The proof needs absence of positive radial eigenvalues and a period derivative sign on the energy edge at the reference index only. At \(k=3/2\) it uses the earlier unrefereed computer-assisted project manuscript, including its closed-box period certificate. The resulting interval around \(3/2\) has no explicit endpoints.
* **II.** \(f=a(-1-A)_+^k+\lambda(H-A)_+^3\) for any \(1<k<7/2\), a fixed cutoff \(H<0\) sufficiently close to zero and sufficiently small **positive** \(\lambda\). The larger region of weakly bound particles has small mass and generates part of the gravitational field. The proof needs no spectral certificate. Its additional orbit equations disappear if that population is deleted.

Let \(M\) denote the supremum of the phase \(C^2\) distance of \(A\) from \(E\) on the stated compact collar, plus the index change or \(\lambda\). For sufficiently small \(M\) on \([0,T]\), Theorem 1 gives

\[
 \sup_{s,t\in[0,T]}\|f(s)-f(t)\|_{L^2_{x,v}} \le C M T^{-1/4}.
\]

The diameter includes the earliest times. A solution staying there for every forward time must be stationary. An observed excursion gives an upper bound on the time before strong control fails. This is compatible with the creation of fine structure during gravitational damping. A nonspherical distribution is covered for the field conclusion if its density is spherical and its rotation average meets the stated hypotheses.

## What the linearized problem predicts

* Theorems 10 and 11 propose absence of positive odd radial eigenvalues for nearby stationary laws in these two classes, and pointwise linear force decay for the specified isotropic families after removing stationary data. At arbitrary pure polytropes in the stated range, Theorem 11 removes the nonzero modes too before asserting decay. Its proof excludes singular continuous spectrum in the radial energy representation.
* Theorem 12 starts from a pure star with an oscillation in the principal frequency gap. For \(1<k\le11/10\) this starting fact uses the earlier computer-assisted trial bound. Adding the weakly bound population in II gives a family with a two-sided estimate. In a fixed band strictly inside the original gap containing the mode, the largest time integral of squared linear force over unit energy data is comparable to \(1/\lambda\). A single smooth interior direction gives a visible signal for a fixed fraction of an interval of that length. There is no asserted exponential damping law or universal lifetime for individual data.
* Corollary 13 passes that lower bound to actual nonlinear solutions over these finite intervals for \(0<|\delta|\le\lambda^{100/\min(1,k-1)}\), with perturbation amplitude \(\delta\). The bound allows any one comparison field and arbitrary changes of frame. Both the equilibrium and the amplitude vary with \(\lambda\). This does not show nonconvergence at fixed data.

## Next mathematical obstacle

The time variance proof uses a second velocity derivative of a power of the distribution and strong control of the orbital sorting. The next question is whether an estimate on the field alone survives as those derivatives grow. The earlier [delayed pulses](../pulses/STATUS.md) rule out the proposed universal fast rates in a larger topology. They still have a convergent field. Neither result resolves qualitative force convergence for general small confined stars or for a general three-dimensional force.

