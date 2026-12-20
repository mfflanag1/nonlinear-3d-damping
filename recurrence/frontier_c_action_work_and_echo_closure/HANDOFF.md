# 14B · Reentry for the stopped action test

Read [the paper](paper/main.pdf) with Shot 12A sections 8–9 and `angle_time` sections 5–8. Project inputs are provisional. Retain the exact premise (1.4) of Shot 12A at \(k=3/2,2\) for the two horizon estimates.

## Stopped problem

The first contact time \(\sigma\) includes every support label. Continue \(\mathcal V\) by infinity at contact. Before contact, Theorem 2 uses the material energy \(e(f)\) and a split at \(I_*=d^{2/3}\) to control the law on \(C^1\) tests. For \(C^2\) observations Proposition 3 transfers the change of well onto a fixed law and attains the quadratic order at small time. An exceptional orbit of negligible mass can still move the support. The global Banach-density conclusion in 12A does not imply a vanishing fixed-launch supremum.

In Proposition 4, the history uses the **current** well for all backward evaluations. Hold past \(Y,H\) fixed in the well derivative. The exact residual has the filtered resonant term, \(H'_t\partial_w\Phi\) and \(-\partial_P\Phi[Y_t]\). A true first-order resonant component survives every choice of the temporal average. Test any stronger cancellation against Proposition 5 before iterating it. The prescribed wave there need not be a stellar response.

Corollary 6 would suffice under a uniform stopped spatial \(C^4\) bound for \(P\) and small \(\sup a+\int(a^2+b)\), where \(a=\|Y\|_{C^2}+\|H\|_{C^2}\) and \(b=\|\partial_tY\|_{C^1}+\|\partial_tH\|_{C^1}\). This is a sufficient criterion. It identifies the candidate equilibrium by the limiting action law and the unique nearby well of 12A. Establishing the criterion from a launch is a separate problem.

## Where the estimates lose time

1. In `paper/tails.tex`, differentiate the trace at fixed inner turn before integrating it on a fixed-frequency slice. In `paper/weighted.tex` allow the dual radial weight \(r^3\). The velocity integral for the free current costs a logarithm at the center. In `paper/trace.tex` use it on dyadic intervals with central radius comparable to \(1/T\). This bounds derivatives of the outgoing test with resolution \(N\) by \(O_\rho(N^{1+\rho})\).
2. The exact comparison in `paper/main.tex` subtracts the *complete* linear evolution launched at time zero. The dynamic cutoff width is \(N^{-1}\), the static width \(N^{-4}\). The comparison error in a transported pairing costs \(\delta S N^{1+o(1)}\). Tilting the convex energy gives a far-strip cost \(O_\rho(\delta^2 N^{-2+\rho})\).
3. The resolution proof uses \(N=\delta^{-9/149}\), threshold \(N^{5/9+\rho}\) and block length \(W\asymp S N^{-2+\tau}\). The final three strict powers vanish together at \(\gamma=122/149,\tau=0\). Their endpoint failure is a loss of upper bounds. To advance, control the signed differentiated source across blocks without summing absolute far-strip costs, or improve the material comparison. A late block cannot restart with a fresh small \(C^1\) norm.
4. The separate argument in `paper/extension.tex` uses all-origin RMS, a localized virial estimate for the squared normalized difference, and signed integration of the stationary double pole. Its balance is \(d S K+d S^{4/3}/K\) with \(K=S^{1/6}\). This controls a probe for \(S\lesssim d^{-3/5}\) and the full support for \(c d^{-13/10}\log^{-4}(2/d)\). No global summability follows by restarting this estimate.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

**Rung 7 OPEN.** Replay with `sh verify/reproduce.sh --with-inputs` from the package root. Review the analytic estimates separately.
