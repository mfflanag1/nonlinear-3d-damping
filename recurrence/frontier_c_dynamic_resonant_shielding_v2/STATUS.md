# Frontier C 21B v2 · Dynamic resonant shielding

20 December 2026 · Conditional analytic draft · Independent v2 review pending · **Rung 7 OPEN**

[Manuscript](paper/main.pdf) · [Main source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Audit](verify/AUDIT.md) · [Pinned inputs](verify/INPUTS.sha256) · [Closed manifest](PACKAGE.sha256)

The [v1-to-v2 ledger](verify/AUDIT.md#v1-to-v2-repair-ledger) records all 16 final findings from the 20 December v1 audit. All ten results retain their numbering. In Lemma 6 the comparison shifts the invariants \((E,J^2)\) after fixing the turns. This keeps the \(O(d)\) estimate through the circular endpoint. The v1 verdict covers the earlier manuscript only.

## Decision

**The draft derives a sharp logarithmic improvement in the time to a small prescribed loss. The time to lose a fixed fraction of the mode remains open.** There is no universal strip destruction threshold at \(\sqrt\varepsilon\) in this normalization. A positive fraction of material labels can leave the rounded core while radiation remains suppressed.

Fix the canonical spherical launch in §1 at one \(1<k\le1+10^{-4}\). Use the provisional stellar, gap, twist and equilibrium inputs cited there. In the pure star require \(\ker P_{00}=0\) on \(\ker T\) and \(G(0)=G(h)>0\). These two spectral hypotheses are not certified here. The observable \(I\) is the corrected modal square with \(I(0)=\varepsilon^2\) in (1.3). The result concerns the self-consistent evolving orbit.

## What can be resolved

In the regular shielding construction \(h_*\) is the half-width of the whole perturbation. The inner width \(\eta\) rounds an odd change in the derivative. The background remains strictly decreasing on resonance. For observation time \(H\) define

\[
 d=\sigma\sqrt{h_*},\qquad
 g=\frac{2\sigma}{\pi}\log_+\!\frac{h_*}{\max(\eta,1/H)},\qquad
 g_\infty=\frac{2\sigma}{\pi}\log\frac{h_*}{\eta}.
\]

* [Theorem 4](paper/main.pdf#page=4) and (3.2) derive \(c-PW_\infty=T^*y_*\) with a bounded multiplier and \(G(g)\sim D_*/g^2\), \(D_*=\|y_*\|_Y^2>0\). The infimum in the preceding Theorem 10(a) alone does not give this rate.
* [Theorem 1](paper/main.pdf#page=3) takes \(H,g\to\infty\), \(g^2\sqrt d\to0\), \(\varepsilon H\le c_0\log g\) with small fixed \(c_0\). Uniformly from launch through \(H\),
  \[
  I(0)-I(t)=\frac{2\tilde\lambda}{\tilde N}\varepsilon^4 t\,G(g)
               +o(\varepsilon^4H/g^2).
  \]
  If also \(g_\infty^2\sqrt d\to0\), the static coefficient is asymptotic to \(D_*/g_\infty^2\). Matching it at the endpoint requires \(g/g_\infty\to1\) in this regime.
* [Theorem 9](paper/main.pdf#page=23) gives the lower bound \(c\varepsilon^4 H/(1+g)^2\) on the **maximum loss so far** for all regular widths, \(0\le\sigma\le\sigma_*\) and \(H_*\le H\le s_*/\varepsilon\). It requires neither of the two restrictions on \(g\). It allows subsequent recovery.
* [Section 7.1](paper/main.pdf#page=27) gives the bounded-strength alternative for \(\sigma\to0,\ \varepsilon H\to0\). In particular \(\sigma\log H\to0\) gives the pure rate.

## Optimal order for an early loss threshold

Let \(L=\log(1/\varepsilon)\), \(h_*=\exp(-\sqrt L)\), \(\eta=\varepsilon^a\), \(a>0\), and \(\sigma L\to\infty\) with \(\sigma\) small. For \(\log H\sim bL\), \(0<b\le1\), within the time bound,
\(g\sim(2\sigma/\pi)\min(a,b)L\). All \(a\ge b\) attain the same optimal leading suppression in this power family. At \(H=1/\varepsilon\) this gives the following tests.

| Width | Consequence |
|---|---|
| \(0<a<1/2\) | The endpoint rate matches the suppressed static coefficient. |
| \(a=3/4\) | It still matches, though the core is narrower than \(\sqrt\varepsilon\). |
| \(a=2\) | The observed rate is asymptotically four times the static one. Both vanish. |
| \(a=3\) | A positive fraction leaves the moving core at a fixed time, yet radiation remains suppressed at the observation horizon. |

For \(0<b<1\) prescribe the loss \(Q_\varepsilon=(2\lambda/N)G(0)\varepsilon^{4-b}\). [Corollary 2](paper/main.pdf#page=3) compares first passage times. With \(g_0\) evaluated at \(H_0=\varepsilon^{-b}\), the ratio shielded to pure is asymptotic to \(G(0)g_0^2/D_*\). Theorem 9 bounds the gain for all widths by \(C(1+\sigma L)^2\). At fixed small phase \(C^1\) tolerance the examples attain order \(L^2\). For true phase \(C^1\) convergence take \(\sigma\to0\), for instance \(1/\log L\), giving order \(L^2/(\log L)^2\). At fixed small outer width the paper also treats \(\sigma=L^{-1+p}\), \(0<p<1/5\), giving order \(L^{2p}\). The latter range is sufficient. It is not asserted optimal at fixed outer width.

[Page 26](paper/main.pdf#page=26) also compares actual first passages through a growing number of unshielded bounce times. In the families of Corollary 2 let \(g_1=g(1/\varepsilon)\), \(1\le S_\varepsilon\le c\log g_1\). For the threshold \((2\lambda D_*/N)\varepsilon^3S_\varepsilon/g_1^2\), shielded passage is asymptotic to \(S_\varepsilon/\varepsilon\) and the gain is asymptotic to \(G(0)g_1^2/D_*\). For a larger loss \(q\varepsilon^3\) with sufficiently small fixed \(q>0\), the pure time has order \(1/\varepsilon\) and the shielded time is bounded below by \(c\log(\sigma L)/\varepsilon\). The exact latter time is unknown.

Under the additional pure-star autonomous comparison of 18A, (7.2) compares the two corrected losses at every fixed positive slow time \(s=\varepsilon t\). Their ratio times \(g_1^2\) tends to \(2\lambda sD_*/\mathcal H(s)\), where \(\mathcal H\) is the full pure-star work. On the shielded orbit opposite extrema give an order-\(\varepsilon\) lower bound on force separation even after independent rigid motions through the controlled horizon.

## Material exit and long-time limits

[Proposition 10](paper/main.pdf#page=28) gives sharp exit fractions \(\asymp\min(1,\varepsilon^2/u)\) in the moving coordinates and \(\asymp\min(1,\varepsilon/u)\) in a fixed laboratory window of half-width \(u>0\) tending to zero, at respective fixed positive times. The material rounding uses \(u=\kappa\eta\) in moving coordinates. [Proposition 3](paper/main.pdf#page=4) bounds displaced volume on the longer interval. Equation (7.4) gives a nontrivial rescaled displacement on resolved slices.

[Section 7.4](paper/main.pdf#page=31) tests the actual energy derivative in moving coordinates with a Cauchy kernel of width \(r\) on any compact regular subarc. The test differs from its launch value by \(o(1)\) uniformly up to \(H\) for \(c_1 r_H\le r\le r_1\), where \(r_H=(\varepsilon^2\sqrt H/g)^{2/3}\). The moving exit fraction for \(u\to0\) with \(u\gtrsim r_H\) tends to zero at each observation uniformly. At \(H=1/\varepsilon\) this covers \(\varepsilon g^{-2/3}\). This is a sufficient scale. Equation (7.10) gives the sharp exit asymptotic in \(L^1\) over probe widths \(s/H\) on any fixed positive compact interval of \(s\), keeping the launch fixed.

The carrier is in the gap. The first resonant drive in its frame has amplitude \(\varepsilon^2\), so the frozen frequency half-width is \(\varepsilon\sqrt{8|\nu q|}\) in the paper's convention. Neither this island calculation nor material exit proves erasure, weak mixing or a rebound. All controlled losses are \(o(\varepsilon^2)\). The proposed fractional time \(\varepsilon^{-2}(\log(1/\eta))^2\), physical saturation versus recovery, and all-future confinement remain unresolved. The proof does not take an infinite-time limit on an individual launch.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment |
|---|---|
| 1–2 | Classical isolated spherical gravitational dynamics around one fixed pure reference in the stated subrange. |
| 3 | Mass rescaling and canonical transport preserve the required mass. Symmetry fixes center and momentum. |
| 4 | A fixed small \(\sigma\) gives a tolerance family. Taking \(\sigma\to0\) gives a phase \(C^1\) sequence. |
| 5 | Positive interior and connectedness are transported. |
| 6 | Common compact support through the proved finite horizons only. |
| 7 | No two arbitrarily late separated observations on the same orbit and no open convergence basin. **Rung 7 remains OPEN.** |

The offline command `sh verify/reproduce.sh --with-inputs` checks the two manifests, both diagnostic logs and two fresh serial builds against the archived PDF. All diagnostic computations are separate from the proofs. The [local receipt](milestone.json) is pending and unfiled.
