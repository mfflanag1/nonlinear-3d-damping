# Frontier C 18A v2 · First radial threshold and resonant work

20 December 2026 · Research draft · Independent review of v2 pending

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Author checks](verify/AUDIT.md) · [Inputs](verify/INPUTS.sha256)

## Decision

**Condition (E) is certified. Physical turnover is unresolved. Rung 7 remains open.**

The [repair ledger](verify/AUDIT.md#v1-to-v2-repair-ledger) covers all 30 findings in the [18A v1 review](../independent_audit_frontier_c_18a_edge_work_gemini_20261219/REVIEW_FRONTIER_C_18A_EDGE_WORK.md). The focused internal check found **0 F / 0 SG / 0 LRG / 0 FS** on this revision. The [receipt](milestone.json) is unfiled. There is no release or submission decision.

For the centrally normalized pure star at every \(1\le k\le1.0001\), let \(\mathcal K_k=K^{(k)}(\Sigma_k)\), \(\Sigma_k=\Omega(E_0,0)\). The [native enclosure](native/edge.log) and [Theorem 2](paper/main.pdf#page=3) give

\[
 \lambda_1(\mathcal K_k)>1.05,\qquad
 \lambda_2(\mathcal K_k)<0.95,\qquad
 \|(1-\mathcal K_k)^{-1}\|<20 .
\]

Thus the kernel in (E) of 17B v2 is zero on \(1\le k\le1+10^{-4}\). The calculation covers the interval directly. Independently, [Proposition 4](paper/main.pdf#page=8) gives \(\|\mathcal K_{1+t}-\mathcal K_1\|_{\mathfrak S_1}\le10^{110}t\). This explicit Lipschitz estimate implies the requested logarithmic continuity bound. Its constants alone give only \(t\le4\cdot10^{-112}\) by spectral transfer.

[Corollary 5](paper/main.pdf#page=11) removes the edge hypothesis from 17B v2 Theorem 5 on every fixed finite slow interval for \(1<k\le1.0001\), including after folds. The standing analytical estimates and solvability of the outgoing second row remain inputs. A strictly positive radiation norm \(G=\|r_*\|^2\) is separate. The enclosure gives no exclusion of interior point spectrum and does not address the sign of a fifth-order coefficient.

The comparison uses [17B v2](../frontier_c_16b_multibounce_closure_v2/paper/main.pdf) and [16B v2](../frontier_c_d5_sign_and_beyond_bounce_v2/paper/main.pdf), including the corrected radial interpolation in (3.9) of 17B v2. For \(1<k\le1+10^{-14}\) only, [the primal certificate v2](../frontier_c_primal_gamma_and_d5_cert_v2/paper/main.pdf) supplies solvability and \(G>0\) under its own premises. No extension of this sign to the wider interval follows here.

## What happens to the coupled work

Use \(x=\alpha s\), \(\alpha^2=2\|\nu r_*\|_\infty\), \(H(x)=\alpha\mathcal H(s)/(2\lambda G)\) for \(G>0\). Increasing work means **loss** of corrected modal square to leading order. For \(G=0\) the matched work is identically zero.

| Evidence | Conclusion |
|---|---|
| [Theorem 6](paper/main.pdf#page=11) | For the full feedback and every exact temporal truncation \(D_0\ge2\), \(H(x)>0\) for every \(x>0\). Moreover \(H'(x)\ge2-\cosh x\) and \(H(x)\ge\sin x\) up to \(\pi/2\). The uniform long-window lower mean is at least \(1/\sqrt{12}\) in the limit inferior. Strict increase is guaranteed for \(x<\log(2+\sqrt3)\). |
| [Theorem 7](paper/main.pdf#page=14) | Passing 17B v2 Theorem 8 requires \(\rho_S<e^{-128S}/\sqrt{16\pi^2+1}\) and a further exponential factor quantified in (7.1). If \(G\ge0.1,\ \alpha\le0.5,\ \alpha(S-1/8)\ge\pi/2\), the necessary residual is below \(10^{-110000}\). The three inequalities here are conditional. |
| [Theorem 9](paper/main.pdf#page=16) | An alternative sufficient endpoint test uses an adjustable Fourier weight, a matching defect and a transport defect. It has no numerical pass in this package. |
| [Proposition 10](paper/main.pdf#page=17) | For each integer \(m\ge3\), a finite matched time polynomial through degree \(2m\), with all generated rows through \(D_0=2(m-1)\), has an analytic remainder and a signed **loss** margin on a sufficiently short interval. Its radius is \(O(S^{2m+3})\). The interval depends on stellar operator bounds. |
| [Figure 1](paper/main.pdf#page=20) and [Table 1](paper/main.pdf#page=21) | At the limiting index one, a binary64 diagnostic with \(D_0=24\), 63 rays and 24 labels per slice gives \(H_{\rm grid}(7.5)=7.09068\), \(H_{\rm grid}(12)=5.28762\) to the displayed digits. These are sampled values without continuum enclosures. |
| [Proposition 11](paper/main.pdf#page=21) | For \(1<k\le1+10^{-14}\), using the indicated field-independent stellar inputs, two reconstructions of the computed rows have \(\rho_S^2>2^{-1086}\) and \(\mathcal D(S)>1\), even with exact cylinder transport. Rational samples detect the circular extrapolation error and, after repair, the initial time slope. |

Under the standing physical assumptions and positive radiation, at any fixed \(0<a\le S<\infty\) the corrected modal square stays below its launch value throughout \([a,S]\) in slow time by at least \(c_{a,S}\varepsilon^3\) for sufficiently small launch. A turning point could still produce partial recovery. The proof compares the moving jump of the first Fourier harmonic with the continuous transform of the nonlinear correction.

The two failures concern the prescribed reconstructions. They do not disprove a work drop. No admissible pair with certified \(\tilde D_{ab}-R_{ab}>0\) has been found. The sign near the sampled decline with all overtones in the continuum remains unknown. The long-window work result concerns the matched system. Its application to the actual star takes the small-launch limit on each fixed interval first.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Status |
|---|---|
| 1–2 | Classical isolated spherical dynamics and a fixed pure star with \(k>1\). Index one is used for a spectral endpoint and a diagnostic. |
| 3–5 | The canonical launch preserves mass, centering and connected positivity and is small in phase \(C^1\) under the standing construction. |
| 6 | Fixed slow intervals only. No common box for the full future is proved here. |
| 7 | A modal change on a fixed slow interval cannot supply two sequences tending to infinity on one orbit. No open-set convergence conclusion either. |
