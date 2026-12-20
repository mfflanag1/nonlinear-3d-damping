# Frontier C 17B v2 · Multi-bounce comparison for a pure star

19 December 2026 · Analytic draft · Independent review of v2 pending · **Rung 7 OPEN**

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Proof guide](HANDOFF.md) · [Audit](verify/AUDIT.md) · [Inputs](verify/INPUTS.sha256)

## Changes in v2

The [review of 17B v1](../independent_audit_frontier_c_17b_multibounce_gemini_20261219/REVIEW_FRONTIER_C_17B_MULTIBOUNCE.md) identified a false radial interpolation in Theorem 5. This version uses Repair B, as in [16B v2](../frontier_c_d5_sign_and_beyond_bounce_v2/STATUS.md). The [velocity estimate (3.9)](paper/main.pdf#page=18) retains \(r_x^{17/20}\) and uses the powers \(A^{13/20}D_F^{7/20}\), where \(D_F=\|KR\|_X+\varepsilon A\). In [the proof of (3.13)](paper/main.pdf#page=20) the small factor becomes \(H^{73/40}A=c^{73/40}\varepsilon^{7/40-\delta}\). The statement and hypotheses of Theorem 5 are unchanged.

The [shell example](paper/main.pdf#page=25) tests the old estimate against smooth signed densities of zero mass. The [author audit](verify/AUDIT.md) maps the other clarifications to the 13 formal and 9 editorial findings. Review of this revision remains pending.

## Decision

The draft derives **(W) on every fixed finite interval** from the standing stellar estimates and outgoing solvability. It does not prove full exclusion (G). For the physical comparison the draft replaces it by one scalar trace condition **(E)** at the lowest occupied frequency. We prove a first interval of strict loss and identify a failure of the imposed-wave test at late times. **This comparison leaves a physical O’Neil rebound undecided.**

| Question | Result and assumptions |
|---|---|
| Do all matched waves continue after the material levels fold? | [Theorem 1](paper/main.pdf#page=3) gives uniqueness and exponential summability, including one slow derivative. It requires neither (G) nor strictly positive radiation. |
| What does increasing the temporal cutoff buy? | [Corollary 3](paper/main.pdf#page=11) gives exponential convergence for the waves and work with continuous labels and full cylinder transports. The exponent depends on the time interval and the star. |
| Which spectral information is missing? | [Proposition 4](paper/main.pdf#page=12) gives a one-sided limiting test. [Theorem 5](paper/main.pdf#page=14) needs (E) only, allowing interior point frequencies and all higher thresholds. No assertion of absence at those lines is made. |
| What can be said about actual loss? | [Proposition 6](paper/main.pdf#page=22) bounds its initial duration from below for positive radiation. Under (E) it gives a strict physical loss between fixed endpoints in that interval. |
| Does the 16B pendulum prove turnover? | [Theorem 7](paper/main.pdf#page=22) shows that its error bound grows at least like the square root of time when radiation is positive. This precludes the sufficient test at every sufficiently late second endpoint. Intermediate pairs remain open. |
| How could a reversal be proved? | [Theorem 8](paper/main.pdf#page=24) gives a signed error interval using the feedback residual. On each fixed \([0,S]\) a strict matched drop is equivalent to success at some rational pair in that interval and a finite temporal cutoff. No pair is established here. |

## Scope and orientation

Fix \(1<k\le 1+10^{-4}\), the spherical canonical launch of 15B, \(s=\varepsilon t\), the lowest gap frequency \(\omega\), \(\lambda=2\omega\) and \(N=2\lambda^2\). Use the upper boundary value, so
\[
 A_p=P_p-iT_p^*T_p,\qquad
 (P_2-iT^*T)W=c+iT^*b_*,\qquad r_*=TW+b_* .
\]
Solvability of the second equation is a premise. The radiation norm \(G=\|r_*\|^2\) is distinct from the spectral assumption (G). Strict radiation adds \(G>0\), with \(\Gamma=\lambda G/N\). For \(G=0\) the matched work vanishes. The paper uses no numerical sign, fifth-order coefficient or computer-assisted estimate. The imported gap, twist, resolvent, germ, finite temporal solutions, work and physical comparison estimates are provisional project inputs.

## What remains at the first threshold

Write \(\Sigma=\Omega(E_0,0)\). This argument assumes
\[
 \text{(E)}\qquad V_1(E_0,0)=0\quad\text{for every }V\in\ker[1-K(\Sigma)] .
\]
This is equivalent to the Riesz vector of the trace lying in the range of the self-adjoint edge operator. Invertibility at the limiting index one suffices in a punctured right neighborhood. The argument here supplies neither the invertibility nor a neighborhood size. The limiting index enters a linear estimate only.

## The autonomous conclusion under (E)

For \(0<\delta<1/10\) and fixed \(S<\infty\), on \(0\le s\le S\),
\[
 \|g-g_{\rm a}\|_2=O_{S,\delta}(\varepsilon^{2-\delta}),\qquad
 |z|^2=\varepsilon^2-\varepsilon^3\mathcal H(s)/N
             +O_{S,\delta}(\varepsilon^{7/2-\delta}).
\]
Here \(z\) is the quadratic-corrected modal coordinate. Increasing work means decreasing modal square. For \(G>0\), set \(\alpha^2=2\|\nu r_*\|_\infty\). The work increases strictly up to \(\alpha s=\log(2+\sqrt3)\). The physical conclusion compares distinct fixed endpoints as \(\varepsilon\to0\). The estimates give no instantaneous derivative of the physical error and cannot be extended to \(S=c/\varepsilon\) by substitution.

## Contract, line 3 verbatim

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

| Clause | Assessment |
|---|---|
| 1. Dynamics | Classical three-dimensional isolated gravitational equation, spherical data. |
| 2. Reference | One pure compact star at fixed admissible index in the stated interval. |
| 3. Mass and drift | Canonical transport preserves mass. Symmetry sets both vector moments to zero. |
| 4. Topology | Launch tends to the star in phase \(C^1\) at fixed \(k>1\). |
| 5. Positivity | The canonical map preserves connected positivity. |
| 6. Future box | Only finite physical horizons are controlled. |
| 7. Decision | Open. No absolute force separation at arbitrarily late pairs on one orbit and no convergence theorem on an open set. Even a positive finite-time reversal test would leave this open. |

From this directory run `sh verify/reproduce.sh --with-inputs`. The [receipt](milestone.json) is local, pending and unfiled.
