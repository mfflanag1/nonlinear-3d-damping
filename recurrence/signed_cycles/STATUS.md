# Can one star keep producing the same central pulse?

15 December 2026 · Proposed proofs · Independent review of this packet pending

[19-page manuscript](paper/main.pdf) · [TeX](paper/main.tex) · [Review guide](HANDOFF.md) · [Dependencies](DEPENDENCIES.md) · [Author checks](verify/AUDIT.md) · [Starting question](notes/CONTRACT.md)

**Rung 7 is open.** For one uninterrupted spherical Vlasov solution, the new estimate gains a power of the small amplitude in the work done on every particle over a long window. We also determine how much changing the phase density at isolated times can invalidate that estimate. The construction that crosses a fixed energy barrier uses such changes. The two conclusions apply to different classes.

## The bound for actual solutions

Use three-dimensional spherical gravitational Vlasov–Poisson without a point mass. Fix one Lane–Emden star \(G(E)=c_*(e_0-E)_+^k\), \(1<k<7/2\), with \(E=|V|^2/2+U_*(r)\). On a window of length at most \(N\) assume a fixed occupied ceiling \(E\le e_3<0\). Write \(d=N^{-1/2}\), \(b=F-F_*\). Assume

\[
   D_I=\|b\|_{L^2(dt\,r^2dr)}\le a/N,\qquad
   \|f(s)-G\|_\infty\le H,\qquad d^\tau\le a\le H
\]

at one time \(s\) for the phase bound and over the window for the force bound. The constants \(\tau,\delta>0\) are existential and small. All estimates are per star. The comparison field is fixed.

* **Theorem 1 and (23), pp. 1–9.** For small \(H\), every occupied trajectory on every subinterval has \(|\Delta E|\le C a^{2/3}H^{1/3+\delta}\). This also bounds the additive increase in the phase error up to a constant. With \(H=a\) the work is \(O(a^{1+\delta})\). No late phase derivative estimate enters. The predecessor's unrestricted height estimate is \(O(a^{2/3})\).
* The average over \(N\) of the largest \(|b|/d\) at radii up to \(d\), sampled at bounded multiplicity per unit time, is \(O(Ha^\delta)\). This controls the adverse times selected by a particle. It uses a comparison time in each occupied time cell and a signed angular estimate for the same population.
* Starting with phase error at most \(a\) and an energy margin, a first-exit argument controls \(c a^{-\delta}\) successive dyadic windows at that force amplitude. The time ratio can be exponential in \(a^{-\delta}\). For fixed \(a\) the estimate still allows accumulation over infinitely many windows.

## Sharp scale of a transport error

For this comparison only, allow finitely many changes of phase density that leave the spatial density continuous. The system solves Vlasov–Poisson between the changes. The Newton trajectories in the measured force are continuous throughout. Put \(\mathcal J_I=\sum_{t\in I}\|[f](t)\|_{L^1(dY\,dV)}\).

* **Theorem 2.** With the phase bound now imposed throughout the window, replace \(a\) in the gain \(Ha^\delta\) by \(a+\mathcal J_I/(Hd)\) when this is small. Thus work comparable to \(a\) for \(H\asymp a\to0\) requires at least order \(a/\sqrt N\) total jumps.
* **Theorem 11 and Corollary 12, pp. 15–18.** This order suffices. Starting at the exact star, one can keep the same critical force and jump bounds on every dyadic window until a fixed energy barrier is crossed. The phase support stays connected. The transported population contributes to the gravitational field. All jumps can be confined to a residual component of mass \(O(a/\sqrt A)\), where \(A\) is the launch time scale. The crossing set has positive mass, without a uniform lower bound. The total Hamiltonian is conserved. The phase histogram can change.
* **Theorem 7, pp. 9–15.** A separate periodic example preserves the phase histogram too. It passes the signed five-interval operator test of [the preceding paper](inputs/observations.pdf) by a power margin, with at most order \((\sqrt N\log N)^{-1}\) total jump size. With 16 intervals it permits gaps of length \(P/512\). No crossing is asserted in this example. Its pulse sizes violate Theorem 1, ruling out any uninterrupted solution with the same field and the matched one-time height bound.

## What remains

The force bound is an input. No argument here supplies it on an open initial class. At the critical rate with fixed coefficient, permanent confinement under the force hypothesis alone is unresolved. The signed upper bound for actual Vlasov transport is unresolved too. The examples do not exhibit one fixed, all-future confined classical solution with recurrent absolute force differences. No conclusion for arbitrary nonspherical perturbations, submission decision or priority claim is made.
