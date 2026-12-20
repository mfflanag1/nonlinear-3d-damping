# 17D · Smooth annular beats on prescribed finite time intervals

19 December 2026 · Local analytic research draft · **Rung 7 and the fixed-launch question remain open**

[Manuscript](paper/main.pdf) · [TeX](paper/main.tex) · [Proof guide](HANDOFF.md) · [Verification](verify/AUDIT.md) · [Inventory](PACKAGE.sha256)

## Proposed result

[Theorem 1, pp. 1–2](paper/main.pdf#page=1) fixes any pure compact isotropic Lane–Emden star, \(1<k<7/2\). For every sufficiently small \(\delta>0\) and **any prescribed finite \(T\ge\delta^{-1}\)**, it constructs a classical three-dimensional launch. One compact box works through \(T\) for all these choices. The absolute spatial \(L^2\) force distance after independent translations and rotations has the indicated lower bound between **every** peak \(2\pi j/\delta\) and **every** trough \((2l+1)\pi/\delta\) in the interval, \(j,l\ge0\).

| Angular signal | Mass of both bands together | Guaranteed fitted gap |
|---|---|---|
| \(d=2\lceil C_0\sqrt T\rceil\) | \(T^{-6}\) | \(cT^{-55/8}\) |
| \(d=2\) | \(T^{-6}\exp(-\kappa T)\) | \(cT^{-6}\exp(-\kappa T)\) |

The peak density has no symmetry axis. The launch satisfies
\[
 f(0)=f_*+\delta H+O_{C^1}(T^{-2})
\]
for one fixed nonzero interior dipole \(H=\chi(E,J)L_3\). Thus both phase \(C^1\) and supremum launch size are comparable to \(\delta\). The increment can have any fixed Gevrey order above one. Its Gevrey norm need not be uniform. The cutoff of the reference star is unchanged.

Taking \(T=\delta^{-3}\) gives a gap at least \(c\delta^{165/8}\) in the first row. The theorem also permits arbitrary powers, stretched exponentials or any larger finite choice. The number of complete cycles is \(\lfloor\delta T/(2\pi)\rfloor\). For \(T=\delta^{-p}\), \(p>1\), the guaranteed contrast in units \(c\delta\varepsilon\) is \(\varepsilon=\delta^{55p/8-1}\) in the first row. **The data and guaranteed gap depend on the chosen horizon.** This does not give an arbitrary lifetime at fixed signal strength.

## What changes from [16C](../frontier_c_superpolynomial_3d_beats/STATUS.md)

Two smooth annular populations occupy regular bound orbits beyond the stellar radius. A positive bridge fills an enlarged connected energy sublevel. There is no external mass. Both temporal frequencies approach the same positive Kepler frequency and have splitting \(\delta\), set by the launch. The dipole is invisible to gravity in the free central flow. It does not set these two frequencies. The earlier pair of interior eigenmodes at individual temporal frequencies of order \(\delta\) is a separate problem.

[Sections 2–5](paper/main.pdf#page=2) control the full self-consistent core, the dipole and all particles. A cyclic symmetry suppresses the nonaxisymmetric force felt by the core and a rotationally invariant observation isolates the two visible harmonics in the annulus. The proof includes the energy and orbital estimates. It requires no earlier finite-time tracking theorem, numerical premise or spectral exclusion. Independent mathematical review is pending.

| Test | Scope |
|---|---|
| [Equation (4.4), p. 8](paper/main.pdf#page=8) | On a compact interior near-radial band the phase \(C^1\) difference is \(O(T^{-3/2}\log T)=o(\delta)\). This construction avoids the changing interior radial signal hypothesis of 16C Corollary 11. On the full box the cutoff contributes \(O(T^{-7\min(1,k-1)/2})\). A further mass reduction gives an \(O(\delta)\) bound there too. |
| [Proposition 5, p. 10](paper/main.pdf#page=10) | A free temporal line paired coherently against a smooth time window costs at most \(C\|a'\|_\infty T^{-2}\) for frequency density \(a\). The power is sharp for that test. |
| [Proposition 6, pp. 12–14](paper/main.pdf#page=12) | A smooth interior label patch away from \(J=0\) still incurs normalized phase error at least \(c\sqrt\delta\,\varepsilon^{3/2}\) over a fixed slow interval if the full polarization has a nondegenerate varying radial trace. Under the budget \(\delta T e_{\rm ph}=o(1)\) this forces \(T=o(\delta^{-3/2}\varepsilon^{-3/2})\). This is a restriction on that profile and budget. |
| [Proposition 7, pp. 14–15](paper/main.pdf#page=14) | The Jacobi power test loses strict positivity at \(r=2|u|+1\) and becomes negative above it for positive endpoint shear. The test admits smooth label envelopes, an averaged speed differentiable at the pole and orthogonal compressions of bounded codimension. KAM persistence on the actual stellar forcing remains undecided. |

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Finding on this family |
|---|---|
| 1. Classical isolated gravity | Yes. The only force is generated by the evolving distribution. |
| 2. One pure star | Yes. The star is fixed before \(\delta,T\). |
| 3. Mass and drift | Yes. Exact mass adjustment, zero first moments and zero total angular momentum. |
| 4. Small phase \(C^1\) launch | Yes. A fixed leading direction and \(O(T^{-2})\) remainder. |
| 5. Connected positivity | Yes. An enlarged negative-energy sublevel at launch and its transported image. |
| 6. One future box | Open after \(T\). The fixed box covers all particles through each chosen finite horizon. |
| 7. Two unbounded sequences | Open. Every guaranteed peak and trough lies on a finite interval. |

There is also no open-set convergence result. The [local receipt](milestone.json) is unfiled. From this package run `sh verify/reproduce.sh --with-inputs`. The [input list](verify/INPUTS.sha256) identifies read-only sources. Both diagnostic programs supply zero proof inputs.
