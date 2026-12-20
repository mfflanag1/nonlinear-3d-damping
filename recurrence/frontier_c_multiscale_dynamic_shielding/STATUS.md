# Frontier C 22B · How far can resonant shielding delay loss?

20 December 2026 · Conditional analytic draft · **Rung 7 OPEN**

[Paper](paper/main.pdf) · [TeX](paper/main.tex) · [Proof guide](HANDOFF.md) · [Author checks](verify/AUDIT.md) · [Pinned sources](verify/INPUTS.sha256) · [Inventory](PACKAGE.sha256)

## Decision

**The draft reaches the shielded trapping scale on the actual orbit. The time to lose a fixed fraction is open.** For selected shields there is a sharp order for the largest deficit through any fixed multiple of that scale, followed by an upper bound that extends to a power of inverse amplitude. Arbitrarily many scales and bare continuous derivatives cannot beat a logarithm squared on the windows below in the stated spherical launch class. The ceiling reaches trapping time under a relative cap. This conclusion is conditional on stellar and spectral inputs.

Fix one pure compact reference with \(1<k\le1.0001\). Use the mass-matched, decreasing spherical equilibria and canonical carrier launch of §1, with \(-F_E\) bounded below by a common positive constant on the resonant collar, support in a small fixed energy enlargement and common buffers. Let \(\delta=\|F-f_0\|_{C^1}\) be the equilibrium perturbation size and \(\varepsilon\) the independent mode amplitude. The corrected modal square is \(I(0)=\varepsilon^2\), \(\Delta(t)=I(0)-I(t)\), \(\Delta_H=\max_{0\le t\le H}\Delta(t)\). A lower bound on \(\Delta_H\) allows subsequent recovery.

## Early loss and optimization

* [Theorem 1](paper/main.pdf#page=3) gives \(\Delta_H\ge c\,\varepsilon^4H/(1+\delta\log H)^2\) for large \(H\) with \(\varepsilon H\le S_0\), any fixed \(S_0\). It allows arbitrary oscillation of the equilibrium slope in both labels and the phase-gradient degeneracy at the circular end. The lower bound is uniform for sufficiently small \(\delta\). In particular the order of the largest possible first passage gain for a threshold \(Q\varepsilon^{4-b}\), \(0<b<1\), is at most \(C_Q(1+\delta\log(1/\varepsilon))^2\).
* For an additional relative slope cap \(|p|\le\sigma\), \(p=(w-w_{\rm p})/w_{\rm p}\) in matched turn coordinates, put \(g=(2\sigma/\pi)\log H\to\infty\). With \(\delta\to0\) the sharp lower limit of \(g^2\Delta_H/(\varepsilon^4H)\) is \(2\lambda D_*/N\). Under the phase-only cap the corresponding positive lower constant uses \(\|(b-a)y_*\|_Y^2\), where \(a,b\) are squared turns. No sharp constant for the full phase budget is claimed.
* [Corollary 5](paper/main.pdf#page=12) identifies the equality condition for the relative cap. On the arc weighted by \(|y_*|^2\) the slope must approach opposite signs of essentially maximal magnitude on the two shoulders in logarithmic average. The choice of sign may depend on the label.
* [Theorem 6](paper/main.pdf#page=13) constructs the scalar envelopes, including bare \(C^1\) examples. Their resolved strength is \(g(H)=(2\sigma/\pi)\int_{1/H}^{h_*}a_{\rm e}(v)\,dv/v\) for a nonempty interval. The finite-window leading coefficient uses \(G(g)\sim D_*/g^2\). With \(h_*=\exp[-(\log\log H)^2]\) and \(a_{\rm e}(v)=\log^{-p}(\mathrm e+1/v)\), the integral is asymptotic to \((\log H)^{1-p}/(1-p)\) for \(0<p<1\) and to \(\log\log H\) for \(p=1\). These unrounded examples approach the pure law even for fixed small prefactor. Shrinking the outer width as a fixed power instead can remove the latter divergence.
* [Theorem 13](paper/main.pdf#page=33) extends the many-scale lower bound to growing windows. With \(1\le g\lesssim \log H\), the conclusion is \(\Delta_H\gtrsim \varepsilon^4H/g^2\). A relative cap with \(\|m_H\|_\infty\lesssim g\) allows \(\varepsilon H\lesssim \sqrt g\). The phase budget with \(\|u m_H\|_\infty\lesssim g\) allows \(\varepsilon H\lesssim g^{1/8}\), where \(u=b-a\). Here \(m_H\) is the signed slope integral in (1.4). With the unit asymptotic cap the sharp lower-limit inequality (1.6) extends through the second window and through \(\varepsilon H=o(\sqrt g)\) in the first. The phase exponent \(1/8\) is sufficient and may be improvable.

For example, take \(g_{\rm cap}=1+\sigma\log(1/\varepsilon)\) under the relative slope budget. At \(H=v\sqrt{g_{\rm cap}}/\varepsilon\), \(v>0\) fixed, every eligible preparation has \(\Delta_H\gtrsim_v\varepsilon^3/g_{\rm cap}^{3/2}\). The examples of §5 attain this order under its additional inputs when the budget diverges. With only the phase budget the corresponding bound at \(v g_{\rm ph}^{1/8}/\varepsilon\) is \(\gtrsim_v\varepsilon^3/g_{\rm ph}^{15/8}\), \(g_{\rm ph}=1+\delta\log(1/\varepsilon)\).

The pure compressed inverse and \(G(0)>0\) are hypotheses. The early ceiling concerns canonical preparations from the stated equilibria. Arbitrary incoming correlations, nonmonotone backgrounds, loss of the collar slope margin and nonspherical data are outside it. No universal erasure threshold at \(\sqrt\varepsilon\) follows.

## Longer horizons on the star

[Theorem 7 and Corollary 8](paper/main.pdf#page=16) use the additional pure spectral, threshold (E), orbital and confinement inputs of §5. For the regular example take \(L=\log(1/\varepsilon)\), \(h_*=\varepsilon^{7/10}\), \(0<\eta\le\varepsilon\), \(\sigma L\to\infty\). Set \(g_1=g(1/\varepsilon)\sim 3\sigma L/(5\pi)\) and \(\Gamma=g(\varepsilon^{-4/5})\sim\sigma L/(5\pi)\). These two strengths have different resolution cutoffs.

| Window | Conclusion for the evolving orbit |
|---|---|
| \(1\le\varepsilon H=o(\sqrt{g(H)})\) | Uniformly up to \(H\), \(\Delta(t)=(2\widetilde\lambda/\widetilde N)\varepsilon^4tG(g(H))+o(\varepsilon^4H/g(H)^2)\). This extends the \(c_0\log g\) comparison in 21B for the specified shields. |
| \(H=v\sqrt{g_1}/\varepsilon\), any fixed \(v>0\) | \(\Delta_H\asymp_v\varepsilon^3/g_1^{3/2}\) when the two strengths are comparable. An exact signed coefficient at fixed \(v\) remains open. |
| \(\sqrt\Gamma/\varepsilon\le T\le c\varepsilon^{-6/5}\Gamma^{3/5}\) | \(\sup_{t\le T}(\|Z(t)\|_2^2+|\Delta(t)|)\le C\varepsilon^6T^3/\Gamma^3\). The true passage to \(Q_0\varepsilon^3\) is at least \(c(Q_0)\Gamma/\varepsilon\). This threshold is still a vanishing fraction. |
| Additional condition (P) | If no two signed pure point frequencies differ by the gap frequency, the cubic bound extends through \(\varepsilon^{-1-\gamma}\) for \(1/5<\gamma<3/11\), \(h_*=\varepsilon^\beta\), \(\max(2/3,8\gamma/3)<\beta<1-\gamma\) and \(\Gamma=g(\varepsilon^{-1+\gamma})\to\infty\). |

Here \(Z\) is the perturbation in moving coordinates. The extension includes the width-dependent bare slope \(1/\log(\mathrm e+h_*/v)\) for diverging strengths, e.g. \(\sigma\to0\) with \(\sigma\log L\to\infty\). [Corollary 10](paper/main.pdf#page=28) gives an absolute spatial force gap \(4\sqrt{4\pi}\,\varepsilon\|h\|_X+o(\varepsilon)\) at opposite carrier extrema even after independent rigid motions. Here \(h\) is the pure gap potential. The interval and hence the number of such observations are finite on each launch.

## Coupled transport and the remaining gap

[Theorem 11](paper/main.pdf#page=29) keeps all higher feedback in the folded cylinder system with a fixed real penalty on the principal row. On \(s=\varepsilon t=\sqrt g\,v\), the works \(g^{3/2}\mathcal H_g(\sqrt g\,v)\) converge on compact intervals to the work with fixed principal drive \(y_*\) and all other rows coupled. They are bounded above by \(C(v+v^3)\) and have a positive lower integral on every unit interval, uniformly for large \(g\). The limiting normalized work obeys the \(1/\sqrt{12}\) long-window bound of 18A. These statements concern the matched equations. Identification of that limiting function on the true star remains open.

The cubic upper estimate does not control a fraction of size one at \(\varepsilon^{-2}\). The single-pole comparison would need \(R=O(g(R))\) there, incompatible with an increasing resolution horizon and at most logarithmic strength. This is a limitation of the estimate. Saturation, late recovery and true fractional decay through or beyond the proposed FGR time remain undecided.

## Contract line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment for the constructed sequences |
|---|---|
| 1. Isolated classical gravity | The stellar statements use classical three-dimensional gravitational Vlasov–Poisson in spherical symmetry without a point mass. |
| 2. Fixed reference | A pure compact isotropic star at one fixed index in the specified range. |
| 3. Mass and drift | Exact mass by rescaling and canonical transport. Spherical symmetry fixes center and momentum. |
| 4. Phase smallness | Choose the regular slope tending to zero or the specified vanishing bare envelope. A fixed regular slope gives only a tolerance family. |
| 5. Connected positivity | The constructed backgrounds keep the connected interior and the transformations preserve connectedness. |
| 6. Uniform compact box | Through the indicated finite intervals for the constructed trajectories. Open for the entire future. |
| 7. Infinite-time decision | No infinite pair of separated sequences on each fixed launch and no open basin with identified limit. **Rung 7 OPEN.** |

Run `sh verify/reproduce.sh --with-inputs` here. The [receipt](milestone.json) is local and unfiled. No numerical computation is used as a proof input. Independent mathematical review remains pending.
