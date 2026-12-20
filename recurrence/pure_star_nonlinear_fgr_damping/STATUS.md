# Frontier C 11B · Initial radiation loss of the pure-star radial mode

Research draft of 19 December 2026. **The nonlinear damping regime and Rung 7 remain OPEN.** Independent mathematical review is pending.

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Reentry](HANDOFF.md) · [Checks](verify/AUDIT.md)

## What the calculation establishes

Consider the self-gravitating spherical problem with no point mass at \(1<k\le1+10^{-4}\). Release 45 supplies the analytic gap and the location of \(\lambda=2\omega_0\) strictly inside the first orbital band. Release 50 supplies the compatible forced law allowing a singular field operator. These local manuscripts are provisional. The computer-assisted coercivity bounds in Release 42 are excluded from the proof.

**The sign \(\Gamma(h)>0\) is a hypothesis pending v6.** It means that the outgoing equation has a solution with nonzero dressed trace. With \(e=-DS\), \(N=[e,e]_*\) and \(G(h)=\|TW+b_*\|_Y^2\), the feedback coefficient is \(\lambda G(h)/N\). The manuscript uses \(N=2\lambda^2\) to give \(\Gamma(h)=G(h)/(2\lambda)\). Earlier drafts call the trace square itself the forced coefficient.

* **Theorem 3 and Proposition 5.** The exact scalar law is \((|a|^2)'=-2\Gamma|a|^4+\mathcal E\) wherever the corrected coordinate is defined. The defect is explicit. The growing retarded component is absolutely continuous near \(\lambda\). An arbitrary perturbation can also contain stationary orbit means, exterior mass or other spectral components.
* **Theorem 6.** On a canonical launch of size \(\varepsilon\), the classical solution has \(|z(T)|^2-|z(0)|^2=-2\Gamma\varepsilon^4T+o(\varepsilon^4T)\) for every diverging \(T=o(\varepsilon^{-2/7})\). Here \(z\) is the mode coordinate before the quartic correction. The same loss holds for \(|a|^2\). The fractional loss tends to zero and the square cost is asymptotic to \(\varepsilon^2 T\).
* **Theorems 7 and 8.** At any fixed multiple of \(\varepsilon^{-1}\), the unshifted quadratic description cannot have uniform \(o(\varepsilon^2)\) error in the stated absolute phase norm. Conservation of the value distribution at fixed angular momentum gives a signed discrepancy of order at least \(\varepsilon^2\) even in canonical coordinates, both on this scale and at \(\varepsilon^{-2}\).
* **Proposition 9.** For a prescribed complex envelope with bounded initial value and total variation in the stated \(C^1\) class, the work of the retarded component on a fixed interval in \(\varepsilon^2 t\) has the FGR limit. The nonlinear work of the discrepancy is unresolved.
* **Propositions 10 and 11.** A signed error criterion yields reciprocal decay and the logarithmic cost. The required bound has not been established on the damping scale. Exact nearby steady states disprove a universal relative law in this fixed-star coordinate for unrestricted small spherical data.

The open target for the prepared launch is a horizon with \(\varepsilon^2 T\to\infty\), \(|a(T)|/|a(0)|\to0\) and cost asymptotic to \(\log(1+2\Gamma |a(0)|^2 T)/(2\Gamma)\). Even certification of the sign would leave this nonlinear estimate.

## Campaign contract

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Check | Outcome for the canonical launch |
| --- | --- |
| 1. Classical three-dimensional attractive dynamics, no point mass | Yes |
| 2. Fixed pure compact star | Yes in the stated index interval |
| 3. Mass, center and momentum | Matched by the canonical flow and spherical symmetry |
| 4. Phase \(C^1\) smallness | Yes at launch |
| 5. Connected positivity | Preserved |
| 6. Common box for the entire future | Only the growing observation interval is covered |
| 7. Fitted positive gap at two late sequences | No such result |

The separate steady examples stay confined and have zero late diameter. No open set of data with convergence to an identified equilibrium is obtained.

## Reproduction

From this directory run

    sh verify/reproduce.sh --with-inputs

This checks the seven input hashes, package inventory, evidence, diagnostics and byte-identical PDF offline. The local [receipt](milestone.json) is pending and unfiled. No shared status is changed.
