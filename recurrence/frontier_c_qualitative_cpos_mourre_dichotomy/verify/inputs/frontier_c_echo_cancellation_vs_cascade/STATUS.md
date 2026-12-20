# Frontier C 16A · Stellar echoes at index two

19 December 2026 · Analytic research draft · Independent review pending · **Rung 7 and C-POS-HIGH OPEN**

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Checks](verify/AUDIT.md) · [Input versions](verify/INPUTS.sha256)

## Decision

Two different launch classes give different conclusions. Throughout, the force energy norm is \(\|Z\|_{\mathcal H}=\|r Z'\|_2\), equivalent to spatial \(L^2\) force with the fixed factor \(\sqrt{4\pi}\). Use \(\|Z\|_{\mathcal F}=\|Z\|_{\mathcal H}+\|Z'\|_\infty\). The comparison \(P=U_{\Pi_P f}\) is the instantaneous equilibrium well of 15A.

- **General admissible smooth leading directions.** [Theorem 1](paper/main.pdf#page=2) gives \(T=c\delta^{-1}\log^2(1/\delta)\) for the full annular class of 15A (1.1). It allows each fixed direction with no backward solve or changing leading frequency. All support labels stay in one compact box through \(T\). Both \(U_f-P\) and \(U_f-U_*\) have \(\mathcal F\) norm at most \(C\delta(1+t)^{-17/25}\). The initial size and variation of \(P\) in \(\mathcal H\) are quadratic and its static coordinate has cubic error. The gain over 15A is a factor proportional to \(\log(1/\delta)\). A power horizon with \(\gamma>1\) and the stopped integrable decay hypothesis of 15A Corollary 4 remain open for this class.
- **Signed work.** [Proposition 2](paper/main.pdf#page=3) keeps the same observation well for the full past in 15A (7.1). The causal correction pairs the two orders of the linear response in a half square. The filtered resonant work and the change of the phase law survive. A second representation uses a convex height integral through vacuum. Both preserve the independent localized test when applied with the corresponding source equation.
- **A second pulse on the true flow.** [Theorem 5](paper/main.pdf#page=9) gives matching bounds of order \(\varepsilon b L\) in fixed-window \(L^2_t\mathcal H\) at \(2L+M\) after subtraction of the complete linear prediction. The pair \((2,1),(-2,-1)\) survives both causal inverses and the reversed order. Corollary 8 excludes every uniform \(\beta>1\) bound proportional to initial phase \(C^1\) size even along a sequence with a common limiting normalized direction. The small high-frequency part of that sequence lies outside the quadratic defining-energy tolerance at this scale.
- **Amplification.** [Theorem 9](paper/main.pdf#page=17) constructs \(d\) successive windows on the same autonomous orbit for any fixed \(d\ge2\). Set \(M=L^\eta\), \(0<\eta<1\), \(\varepsilon=\kappa/L\), \(b=\varepsilon L^{-h}\), \(h\ge1-1/256\). The incoming harmonic is \(d\), with a prescribed phase. The old free wave has harmonic one. At \(t_j=(dL+jM)/(d-j)\), \(0\le j<d\), the residual size in fixed-window \(L^2_t\mathcal H\) is comparable to \(b\kappa^j\). The same orders hold after removing the full linear response for \(j\ge1\). The lower bounds survive subtraction of arbitrary time-independent fields. For each arbitrarily large fixed gain parameter \(\kappa\), take \(L\) sufficiently large. The comparison constants are independent of \(\kappa\), and the threshold and the data depend on it.
- **Decay obstruction.** [Corollary 10](paper/main.pdf#page=21) also excludes the uniform endpoint \(\beta=1\) on the phase \(C^1\) ball. On smooth interior perturbations measured by phase \(H^s\) it excludes \(\beta=s\) for each fixed \(s\ge1\). The inequalities concern the initial-size prefactor and apply before the support and height stops. They do not exclude convergence without such a uniform rate.

At \(h=5/2\) the finite sequence has orders \(\varepsilon L^{-5/2},\varepsilon^2 L^{-3/2},\varepsilon^3 L^{-1/2},\ldots\). The parameter \(\varepsilon\) is the height scale of the low packet. Its phase \(C^1\) size is of order \(M\varepsilon\). Both the seed and the increasing free age are prescribed. There is no proof of spontaneous seeding by one fixed direction, growth through unboundedly many stages on one orbit, or an absolute late-time force gap.

## Premises

Use the isolated spherical equation at the fixed pure star \(f_*=a_*(e_c-E)_+^2\). The occupied radial exclusion (R) of 15A rules out nonzero real-frequency generator modes in \(L^2(p^{-1}dz)\), \(p=-\varphi'(E)\). The static gap, well estimates, free current and fixed-well causal estimates are separate analytic imports. The direct smooth theorem and the fixed-age mixed test also use the period signs, bottom-edge bound and conditional smooth linear theorem specified in the spherical cutoff paper. The moving-age construction uses the interior free wave and the fixed-well estimates and bypasses smooth decay of its dressed low field. All inherited results are provisional. This package supplies no new spectral validation.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment |
|---|---|
| 1. Equation | Classical spherical solutions of the isolated three-dimensional equation. |
| 2. Reference | Fixed pure index-two star. |
| 3. Mass and drift | Matched mass and zero vector moments. The packets have zero orbit mean. |
| 4. Smallness | Initial phase \(C^1\) errors tend to zero. |
| 5. Positivity | Boundary transversality for the annular data. The interior packets leave the occupied set unchanged for large \(L\). |
| 6. Support | A common compact box is proved for the stated finite windows. All future times remain open. |
| 7. Decision | No two infinite sequences with optimized force separation and no open class with a proved equilibrium limit. |

Run `sh verify/reproduce.sh --with-inputs` here. The [receipt](milestone.json) is local and unfiled.
