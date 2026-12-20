# Frontier C 14B · Signed action transport and the quadratic window

19 December 2026 · Analytic research draft · Independent review pending · **Rung 7 OPEN**

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Audit](verify/AUDIT.md) · [Reentry](HANDOFF.md)

## Decision

For spherical stars at \(k=3/2,2\), use the nonzero radial mode exclusion (1.4) of Shot 12A as a premise in the time-window theorems. All project inputs remain provisional. No computer-assisted verification or numerical estimate is used to discharge this premise.

Write \(\delta=\|f(0)-f_*\|_{C^1}<\Delta\), \(d^2=\delta^2+\mathcal D(f(0))\). A cutoff launch lies in \(E_*\le e_c\), with \(d\asymp\delta\). A fixed negative launch margin allows \(E_*\le-a<0\), possibly with \(d\) of order \(\sqrt\delta\). These distinctions affect the powers below.

| Result in the manuscript | Scope |
|---|---|
| Theorem 1 gives \(c\Delta^2\le\sup Q_n(T)\le C_\gamma\Delta^2\) for fixed \(n\) and \(T_0\le T\le\Delta^{-\gamma}\), every \(0<\gamma<122/149\). | Cutoff launches with radial exclusion. The supremum is over the initial ball. The field differs from the complete linear prediction by \(o(\delta)\) in time \(L^2\) of field energy norm. The normalized flat phase error is \(O_\rho(\delta^{9/149-\rho})\) for small \(\rho>0\). |
| Theorem 2 gives \(\int |I_t-I_s|^2\,dm_0\lesssim_K d^2\) and \(\mathcal V(s,t)\lesssim_K d/(1+t-s)+d^{5/3}\). | All lags strictly before first contact, fixed negative margin. Uses no mode exclusion. The projected-law term alone costs \(O_K(d^{5/3})\). |
| Proposition 3 gives sharp uniform quadratic size of the projected law for Cartesian \(C^2\) tests. | Same scope. An odd interior launch attains \(c d^2\) on a fixed short lag. Sharpness for the original \(C^1\) tests is open. |
| Propositions 4–5 give a finite-history Birkhoff correction and an exact resonant remainder. | The filter leaves \(-im V_m\) at resonance. A prescribed wave attains the quadratic growth in history length of the differentiated corrector. |
| The last theorem gives \(|\Delta E_*|\lesssim d\sqrt{1+h}\log^4(2/d)\) over regular passages of length \(h\le d^{-3/5}\) and a common support box through \(c d^{-13/10}\log^{-4}(2/d)\). | All support labels, including diameters, with a fixed negative launch margin and radial exclusion. The exponent exceeds \(9/7\). |

Confinement passes the inverse phase scale on the cutoff class. The sharp cost result stops short of that scale. The strict inequalities in the proof do not supply a self-consistent nonlinear Orr echo or a lower bound on the duration of relaxation. There is no proof that either power is optimal.

## What remains

The estimate for \(\mathcal V\) is uniform before the stop. At fixed \(d>0\) it permits a nonzero error at arbitrarily late times. Corollary 6 gives a sufficient time-integrability and spatial regularity test for a moving well. Its hypotheses have no proved open class of realizations. Target (8.9), all-future confinement, selection of a limiting equilibrium and the nonlinear echo question are open.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment |
|---|---|
| 1. Classical isolated Vlasov–Poisson | Spherical restriction in three dimensions. |
| 2. Fixed compact pure star | Either stated index, fixed normalization. |
| 3. Mass and drift | Equal mass imposed, first moments zero by symmetry. |
| 4. Phase topology | Compact \(C^1\) launches. |
| 5. Connected positivity | Can impose this on the estimates. Both lower examples preserve it. |
| 6. One compact future box | Proved on a longer finite interval only. |
| 7. Infinite-time decision | No repeated absolute fitted force gap on one orbit. No open set with actual convergence to an identified equilibrium. |

Run `sh verify/reproduce.sh --with-inputs` from this directory. The receipt is local and unfiled.
