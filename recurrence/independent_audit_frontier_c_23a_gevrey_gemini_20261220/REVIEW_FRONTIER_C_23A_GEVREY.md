# INDEPENDENT BLIND HOSTILE CROSS-MODEL AUDIT — FRONTIER C `23A`

**Target Package:** `recurrence/frontier_c_k2_gevrey_past_delta1/` (Flagship `23A` — *Force decay at a moving stellar boundary*)  
**Author Model Audited:** Codex (Frontier C `23A`, 2026-12-20)  
**Independent Auditor:** 3rd Independent Model Family — Gemini (High-effort reasoning, strictly blind Phase A followed by isolated Phase B replay)  
**Audit Directory:** `recurrence/independent_audit_frontier_c_23a_gevrey_gemini_20261220/`  
**Date:** 20 December 2026 (UTC window `16:28:49Z` – `17:38:21Z`)

---

## 1. Executive Verdict & Explicit Severity Counts (Blind vs. Final)

### Overall Verdict
**PASS (CONDITIONAL ON EXPLICITLY DECLARED UPSTREAM IMPORTS) — MATHEMATICALLY SOUND, REPRODUCIBLY CLOSED, BYTE-IDENTICAL PDF, ZERO RUNG 7 OVERCLAIMING.**

Every numbered theorem, proposition, lemma, and corollary in the 2,174-line manuscript (`Theorems 1, 10, 11, 13`; `Corollaries 2, 12`; `Propositions 6, 9`; `Lemmas 3, 4, 5, 7, 8`; and Subsection 5.1 Eq. `(5.4)`) is **mathematically true and sound** under the explicitly declared provisional project premises (`Stream B v2`, `15A v2`, `16A`, `19C`, `20A v2`, `22A`). Every algebraic sign, factor of $2$ and $\pi$, exponent, Hardy/singularity bound, period-averaged metric cancellation, dyadic sum, Fourier lower bound, Joukowsky polynomial recovery, and bootstrap closure was independently re-derived from scratch and verified both analytically and computationally.

One genuine localized justification gap (`LRG-1`, in `paper/gevrey.tex` L293–294) and three minor formal/notation slips (`FS-1`, `FS-2`, `FS-3`) survived unblinding — none were flagged in the author's internal `verify/AUDIT.md`, and every one admits a 1-line self-contained fix without affecting any theorem statement or proof structure. A second blind local gap (`LRG-2`, concerning Stream B v2 Lemma 2's log-free $Cl\|F\|_{\X(I)}$ single-block estimate) was **completely resolved upon unblinding** when inspecting the frozen copy of `Stream B v2` (`verify/inputs/frontier_c_spherical_cutoff_damping_v2/paper/lag.tex`, Lemma 2 `\label{lem:lag}`).

### Severity Taxonomy
- **F (Fatal):** Claimed theorem/proposition is false or proof collapses irrecoverably.
- **SG (Serious Gap):** Major unproven step, missing structural estimate, or broken hypothesis not repairable locally.
- **LRG (Localized Repairable Gap):** Genuine local gap or flawed stated justification in an otherwise true proof step, admitting a clean short repair.
- **FS (Formal / Technical Slip):** Minor edge-case threshold slip, mismatched internal regularity citation, or overloaded notation with immediate fix.
- **ES (Editorial / Expository Slip):** Compressed but valid reasoning, conservative true exponent, or wording/provenance note.

### Explicit Severity Counts — Blind vs. Final

| Severity | Phase A (Blind, Frozen) | Phase B (Final, Unblinded) | Delta | Notes |
|---|---:|---:|---:|---|
| **F** | **0** | **0** | `0` | Zero fatal errors. |
| **SG** | **0** | **0** | `0` | Zero serious gaps (conditional on declared provisional imports). |
| **LRG** | **2** | **1** | `-1` | `LRG-1` survives unblinding (novel catch); `LRG-2` resolved by frozen Stream B v2 Lemma 2 (`lag.tex` L111–169) and reclassified to `ES` (or closed import). |
| **FS** | **3** | **3** | `0` | `FS-1`, `FS-2`, `FS-3` all survive unblinding (novel catches). |
| **ES** | **12** | **13** | `+1` | `ES-1`..`ES-12` plus `LRG-2` downgraded to `ES-13` (implicit citation to Stream B v2 Lemma 2's $L^2_t$ version vs. transfer formula in `material.tex` L199). |

---

## 2. Blind-vs-Unblinded Diff

The Phase A blind verdicts were written and SHA-256 frozen in `blind/BLIND_VERDICTS.md` (`39b8d04d9664996520a077649b842affe2f5b139568764e0b6e75bb20207a82d`) at `2026-12-20T17:33:54Z`, strictly prior to opening any non-TeX file (`PHASE_B_UNBLIND_START` at `17:34:04Z`).

1. **`LRG-2` (`gevrey.tex` L232–233, L236–237; `real.tex` L198) — RESOLVED ON UNBLINDING (`LRG -> ES-13`):**
   - *Blind Phase A:* Based solely on `paper/*.tex`, the only description of Stream B v2, Lemma 2 (`material.tex` L199–203) gave the $\partial_w$-transfer split $H_0+H_1$ using $J=\int\|g\|_2\,ds$, which on $g=U'Q_s$ gives $lJ \lesssim l^{3/2}\|F\|_{\X(I)}$ (losing $\sqrt l$). We proved blindly that $Cl\|F\|_{\X(I)}$ IS true (via $wU'=DU$, $t-s=\int_s^t da$, and dual free current), flagged `LRG-2`, and explicitly predicted: *"if the unread external Stream B v2, Lemma 2 already contains the radial-potential $L^2_t\to L^2_t$ lag estimate, this downgrades to ES on unblinding."*
   - *Unblinded Phase B:* Reading `verify/inputs/frontier_c_spherical_cutoff_damping_v2/paper/lag.tex` (L111–169, `Lemma 2 [Transported coefficient]`) confirmed verbatim that Stream B v2 Lemma 2 proves exactly $\|e^{-\lambda t}\int_0^t U_{S(t-s)[B'(s)\partial_w b(s)]}\,ds\|_{L^2_t\HH} \le CHV\|e^{-\lambda s}B\|_{L^2_s\HH}$ using the exact same $t-s=\int_s^t dh$ + dual free current argument! Hence `LRG-2` is closed by the cited import (retained only as `ES-13` noting the terse contrast with `material.tex` L199).
2. **`LRG-1` (`gevrey.tex` L293–294) — SURVIVED UNBLINDING (NOT IN `verify/AUDIT.md`):**
   - Author's `verify/AUDIT.md` (L69–76) discusses the turn-variable substitution for the *incoming* vector $\partial_x\alpha_m$, but does not notice that `gevrey.tex` L293–294 justifies $|\partial_x(V_n, Z)| = O(1)$ (uniformly in $n$) via *"the integrable inverse square root at the turns,"* which in $r$-coordinates carries an unabsorbed factor of $n$ (giving $O(|n|)$ and breaking the $O((1+|n|)^{-2})$ summability in L313–316). The 1-line fix (differentiating $(V_n, Z) = \int_0^\pi \sin(n\theta)\frac{Z(r(x,\ell,\theta))}{r(x,\ell,\theta)}\partial_\theta r(x,\ell,\theta)\,d\theta$ in $x$ at fixed $\theta$, using $Z\in W_d$) remains a genuine local repair.
3. **`FS-1`, `FS-2`, `FS-3` — ALL THREE SURVIVED UNBLINDING (NOT IN `verify/AUDIT.md`):**
   - `FS-1` (`tail.tex` L6 vs L171: $t\ge 4$ vs $[t/3,t]$ dip for $t\in[4,12)$), `FS-2` (`gevrey.tex` L270 $C^{1+\epsilon}$ vs L322 citing *"$C^{2,1/2}$ bound above"*), and `FS-3` (`real.tex` L68 overloading $Z(t)$ as potential vs $r\Phi'\in W$) all stand unchanged after unblinding.
4. **Upstream Citation Interface Audit (New in Phase B):**
   - Automated scan of the frozen upstream TeX sources (`verify/inputs/frontier_c_*`) confirmed **100% exact number-and-title alignment** for every cited theorem, proposition, lemma, corollary, and equation across `22A` (Prop. 2, Lemmas 3–4, Thms. 6, 9, 13, Eq. (3.8)), `19C` (Lemmas 4–5, Thm. 6, Cors. 7–8, Prop. 9), `15A v2` (Lemma 2, Prop. 3), and `Stream B v2` (Lemma 2, Thm. 4, Thm. 12, Cor. 14, Thm. 15). See `logs/upstream_citation_check.log`.
5. **Alignment with Author Diagnostics (`diagnostics/exact.py`, `diagnostics/numeric.py`):**
   - Both our blind Python scripts and the author's diagnostics independently verified $b(\beta)=\min(1,2/\beta)$, dyadic $\rho=2$ closure and strict necessity of (5.4), the Hardy positive-frequency trace $-4\pi\eta^{-3}$ and $B^{-5/2}$ lower bound, the nested window factor $c_r=\prod_{j=1}^r b_j^{j-3}$, and the interior Joukowsky/Chebyshev $N^r$ recovery.

---

## 3. Complete Result-by-Result Verification Table

| # | Result (`\label`) | Source Location | Blind Verdict | Final Verdict | Verification Summary |
|---|---|---|---|---|---|
| 1 | **Theorem 1** (`main`) — Direct estimates (1.1)–(1.3) | `main.tex` L98–123; proof `tail.tex` L194–240 | VERIFIED *(cond.)* | **VERIFIED** *(cond.)* | (1.1) $\|R\|_\HH + \|U_f-U_{Q_h}\|_\HH \lesssim \delta\av t^{-5/2} + n^{20}(\delta^2\av t^{-5/4}+\delta^3)$ exact from (2.2), Prop. 9, Prop. 6, (2.1). (1.2) dyadic $\rho=2$ closes up to $T_0=D_\delta n^{-60}$ via Eq. (5.4): all 5 moving + 2 static terms $\ll \delta m^{-2}$ (worst-case ratio $n^{-59}$ at $m=T_0$). Homology $Q_h$ preserves mass/energy/stationarity with $\delta^6 n^{40}$ shift + $\delta^2/m$ drift. (1.3) $b(\beta)=\min(1,2/\beta)$ on $1\le\beta\le 5/2$ exact, closing $\beta=2$ to $D^{1-}$ and raising $\beta=5/2$ from $2/3$ to $4/5$; $n^{-60}$ absorbs equality at $\beta=2, 5/2$. |
| 2 | **Corollary 2** (`cor`) — Agreement of powers on $1\le\beta\le 2$ | `main.tex` L125–138 | VERIFIED *(cond.)* | **VERIFIED** *(cond.)* | Immediate from Theorem 1 (1.3) and 22A Theorem 9 upper bound $D_\delta n^C$. Properly marked conditional on 22A growing-chain argument. |
| 3 | **Lemma 3** (`height`) — Height & collar (2.7) | `material.tex` L96–134 | VERIFIED | **VERIFIED** | Exact $\tx b = -DU_q + \nabla A\cdot\nabla_v u$; $q=pb+O(a^2)$; continuity equation gives $\|\dot U_q'\|_\infty\lesssim Qn^{14}$; collar $|E-e_c|\le C_*\delta$ gives $\delta^{3/2}$ in $\|\nabla q\|_2$; radial persistence + residence + Hölder sum gives $Qn^8 + Qn^{10} = o(Qn^{14})$, strictly improving height bootstrap. |
| 4 | **Lemma 4** (`time`) — Field differentiated in time (2.8)–(2.10) | `material.tex` L142–233 | VERIFIED | **VERIFIED** | Exact identities for $-F_g DB_0$, (2.10) $\T\dot q$, and $B_0'\partial_w g_1$. Dyadic time triangle yields $\|W\|_\X\lesssim Qn$. Rough term $A'\partial_w\dot q$ via $H_0+H_1$ (Lipschitz $\tau_+$ multiplier on $H^{1/2}$ costs $O(T)$), cutoff $h=n^{-20}$, frequency split $K=Tn^{20}$ bounds all 5 pieces by $Qn^2$ with slack ($\le Qn^{-2}$ to $Qn^{-42}$). |
| 5 | **Lemma 5** (`two`) — Improved derivative bounds (2.11)–(2.13) | `material.tex` L234–406 | VERIFIED | **VERIFIED** | Exact translation-derivative IBP on $Y_v$; $t-s=\int_s^t da$ + dual half-current + Lemma 4 proves (2.11) and $\|\kappa\dot b\|_2\lesssim Qn\ll Qn^8$. Exact $c=b+FB_0$ cancels $-FDB_0$. Period-averaged $C^1$ metric $M$ with exact $\det D\Psi_\phi=1$ and weight $\kappa^2\Omega$ annihilates $\Omega\nabla((D/\Omega)c)$; perturbing-flow IBP gives $\tx(\kappa^2)\le 0$; Gronwall gives $\|\kappa\nabla_z b\|_2\lesssim Qn^2\av t\ll Qn^{10}\av t$. |
| 6 | **Proposition 6** (`cubic`) — Cubic error $\|B-B_2\|_\diamond \lesssim Q\delta n^{16}$ | `rough.tex` L1–176 | VERIFIED | **VERIFIED** | Eq. (3.1) covector pullback $(D\Psi_\phi)^T v_m(\Psi_\phi)=e^{im\phi}v_m$, Parseval in $\phi$, Jensen, $y=|v|^2\to m\Omega$ ($-\Omega_y\gtrsim 1$), $\sum_{|m|\asymp|\xi|}|m|^{-1}\lesssim 1$ airtight. Exact Eq. (3.3) ($W_0$) and Eq. (3.4) (Jacobi commutator) verified sign-by-sign. $\{Y_1,\log\Omega\}=\chi DY_1$ exact. Absorption factor $Cn\delta T\le Cn^{-59}\ll 1$ closes Prop. 6 and all 4 bootstrap bounds (2.6). |
| 7 | **Lemma 7** (`free2`) — Two integrations for free potential | `quadratic.tex` L7–98 | VERIFIED | **VERIFIED** | Exact $V=v/(2u^2\Omega_y)$, $X=\nabla\Omega/|\nabla\Omega|^2$; Euler homogeneity $v\cdot\nabla_v(r^2-(x\cdot v)^2/u^2)=0$ yields $|\nabla_x(\operatorname{div}_v V)|\lesssim u^{-2}$; 6D/3D Hardy + $|Z|/(uh)\in L^2$; first surface $VE=1/(2\Omega_y)$, $d\lesssim u$, codim-2 critical sets of $\ell$, cutoff $d\lesssim\tau^{-1/2}$ + $Y$ IBP proves $t^{-2}\Lambda_t^2\|a\|_{H^2(\oc)}$. |
| 8 | **Lemma 8** (`early`) — Early sources (4.1)–(4.5) | `quadratic.tex` L100–304 | VERIFIED | **VERIFIED** | Eq. (4.1) line 2 uses $u^{-2}\in L^{6/5}(B_v)$ + circle Sobolev + $H^1_v\hookrightarrow L^6_v$. Eqs. (4.2)–(4.5) exact; product rule on $d_v Y_J$ integrated over $v\in[0,2l]$ yields $O(Ql^{3/2})\le O(Ql^{3/2}\Lambda_l^2)$. |
| 9 | **Proposition 9** (`tail`) — Pointwise $\|B_2(t)\|_\HH \lesssim Q\av t^{-5/4}\log^4(2+t)$ | `tail.tex` L1–189 | VERIFIED *(1 FS)* | **VERIFIED** *(`FS-1`)* | Early $l\le\sqrt t$ ($t^{-2}l^{3/2}$) and late $l>\sqrt t$ ($t^{-1}l^{-1/2}$) balance at $t^{-5/4}$. Tensor estimate (5.1), double sums (5.2), pointwise kernel bound (5.3) $\|\K(t)\|_{\HH\to\HH}\lesssim\av t^{-3/2}\log^2(2+t)$ (actually $t^{-3/2}$), and localization $\zeta(s/t)B_2$ all verified. Trivial threshold slip `FS-1` ($t\ge 4$ vs $[t/3,t]$). |
| 9b | **Subsec. 5.1** (`project`, `weightedv`) — Eqs. (5.4)–(5.5) | `projection.tex` L1–84 | VERIFIED | **VERIFIED** | Exact reduction to $U_{(\Pi_P-\Pi)g(t)}$, weighted velocity bound (5.5), Duhamel flow comparison, volume-preserving partition map $L(z)=\Phi_{-s+2\pi j/\Omega(z)}z$ absorbed by Schwartz lag integral $\implies \|V-B_0\|_\HH\lesssim \delta^3/\av t + \delta^4$ on $0\le t\le c_0/\delta$. Strictly required for Eq. (1.2). |
| 10 | **Theorem 10** (`actual`) — Loss on a true orbit (6.1) | `gevrey.tex` L42–137 | VERIFIED | **VERIFIED** | Singular profile $-z^2\log|z|+i\pi z_+^2$ gives $\widehat F(\eta)=-4\pi\eta^{-3}\mathbf 1_{\eta>0}$, pairing $\asymp B^{-2}$, $\|\widehat a_t^{\mathrm{lin}}\|_{L^2(B,2B)}\ge cdB^{-5/2}$ (FFT verified to $<0.2\%$). Secular pullback $H_s, k_s$ error $O(d^2)$ absorbed for $B\le c_* d^{-2/5}$. Sharp time-only Gevrey caps $t^{-2/(5\sigma)}\log t$ (at $t=c_0/d$) and $t^{-1/\sigma}\log t$ (uniform via $d=c't^{-5/2}$), plus Sobolev bounds all exact. |
| 11 | **Theorem 11** (`dressed`) — Dressed vacuum echo, fixed depth (7.1)–(7.5) | `gevrey.tex` L144–413 | VERIFIED *(2 LRG, 1 FS)* | **VERIFIED** *(`LRG-1`, `FS-2`)* | Exact vertex factor $+4\pi^2/n$, Fourier inversion $2\pi/n_0$ yielding $b^{-1}(L^{\rm e})^{\mathsf t}$ with $8\pi^2/(m_j n_j)$, exact $c_r=\prod_{j=1}^r b_j^{j-3}$, prime $P_*, M=P_*-1$ noncollision, causal $C^{2-}$ Taylor error, and early/late $E_T$ errors all verified. `LRG-2` resolved by Stream B v2 Lemma 2; `LRG-1` (1-line fix) and `FS-2` remain. |
| 12 | **Corollary 12** (`separate`) — Failure of separate estimates beyond power 1 | `gevrey.tex` L415–429 | VERIFIED | **VERIFIED** | Exact divergence thresholds $r\theta>(1+\theta)(3-\beta)$ (pointwise) and $r\theta>(1+\theta)(5/2-\rho)$ (dyadic $\X$). |
| 13 | **Theorem 13** (`real`) — Real coupling after summing all depths (8.1)–(8.5) | `real.tex` L1–203 | VERIFIED *(LRG-2, FS-3)* | **VERIFIED** *(`FS-3`)* | Weighted bound (8.4) verified: low-freq kernel $C^{1/2}_x$ norm independent of $n,m$ via additive $|n|+|m|$ in $(\Delta V_n)\otimes V_m + V_n\otimes(\Delta V_m)$ canceled by $1/n$; $|ms-nt|\ge A/4$; dyadic sums yield $M_0^{-2}+\delta\sqrt T\log^2(2+T)$. Holomorphic bound (8.5) on $|a|\le 2$, Cauchy truncation $N=\lceil C_0\sqrt{\delta T}\rceil$, Joukowsky $|[a^r]P|\le e^2 N^r\sup_{[-1,1]}|P|$, and $\frac{r\theta}{2(1+\theta)}>H+3$ prove (8.2). Eq. (8.3) verified up to $T_0$ (with `LRG-2` closed by Stream B v2 Lemma 2). |
| — | **Subsec. 8.3 & Sec. 9** — Horizons, comparison table, contract | `gevrey.tex` L433–500; `main.tex` L176–260 | VERIFIED | **VERIFIED** | All 5 table rows exact; asymptotic comparisons exact; Contract line 3 verbatim; Rung 7 explicitly open. |

---

## 4. Detailed Findings Catalogue (Final)

### Surviving Local Repairable Gap (LRG: 1)

1. **`LRG-1` (`paper/gevrey.tex` L293–294, Subsection 7.3 — Justification of $|\partial_x(V_n, Z)| = O(1)$ uniformly in $n$):**
   - **Text:** *"The $x$ derivative of this pairing is $O(1)$ by the integrable inverse square root at the turns."*
   - **Diagnosis:** The uniform bound $|\partial_x(V_n, Z)| = O(1)$ is **true** and **essential** in L313–316 to obtain $O((1+|n|)^{-2})$ summability after dividing the $1/n$-prefactored symbol derivative by $|n_0 x_0 - nx| \gtrsim 1+|n|$. However, differentiating $(V_n, Z) = \int_{r_-}^{r_+} \frac{\sin(n\theta(r;x,\ell))}{r} Z(r)\,dr$ in $r$ produces $n\cos(n\theta)\partial_x\theta$, whose integrable inverse square root carries an unabsorbed factor of $n$ (yielding $O(|n|)$, which breaks summability).
   - **1-Line Repair:** Write $(V_n, Z) = \int_0^\pi \sin(n\theta)\frac{Z(r(x,\ell,\theta))}{r(x,\ell,\theta)}\partial_\theta r(x,\ell,\theta)\,d\theta$ and differentiate in $x$ at fixed $\theta$. Since $r(x,\ell,\theta)$ is smooth through $\theta=0,\pi$ on the compact regular interior patch and $Z\in W_d$ is locally $C^1$, $\partial_x\big(\frac{Z(r)}{r}\partial_\theta r\big)$ is uniformly bounded, yielding $|\partial_x(V_n, Z)|=O(1)$ uniformly in $n$ with no singularity.

### Resolved Blind LRG (Downgraded to ES-13 on Unblinding)

- **Blind `LRG-2` $\to$ `ES-13` (`paper/gevrey.tex` L232–233, L236–237; `paper/real.tex` L198):** Citation to *"Stream B v2, Lemma 2 at cost $Cl\|F_0\|_{\X(I)}$"* looked under-justified blindly because `material.tex` L199 only described the $L^1_t$-based transfer $H_0+H_1$ (which loses $\sqrt l$ on $L^2_t$ input). Unblinding `verify/inputs/frontier_c_spherical_cutoff_damping_v2/paper/lag.tex` L111–169 verified verbatim that Stream B v2 Lemma 2 proves the exact $L^2_t\to L^2_t$ radial lag bound $CHV\|e^{-\lambda s}B\|_{L^2_s\HH}$. Completely sound; retained only as `ES-13`.

### Formal / Technical Slips (FS: 3)

1. **`FS-1` (`paper/tail.tex` L6 vs L171):** Proof of Proposition 9 establishes the $U_{d_2}(t)$ pointwise bound for $t\ge 4$ (L6), while the localization cutoff $\zeta(s/t)$ (L171) is supported on $[t/3, t]$, which dips below $4$ for $t\in[4,12)$. *Fix:* Apply localization for $t\ge 12$ and cover $[0,12]$ by bounded short-time norm / Eq. `(1.5)`.
2. **`FS-2` (`paper/gevrey.tex` L270 vs L322):** L270 states only $C^{1+\epsilon}$ into $W$ for all three vector symbols, whereas L322 invokes *"its $C^{2,1/2}$ bound above"* for the leading symbol. Lines 272–284 do establish $C^{2,1/2}$ (after separating turns by a partition of unity). *Fix:* State $C^{2,1/2}$ directly at L270.
3. **`FS-3` (`paper/real.tex` L68):** In $\int_J S(-t)NZ(t)\,dt$, $Z(t)$ denotes a test *potential* (Section 1 convention), whereas elsewhere in Sections 7–8 $Z\in W$ denotes the weighted force $r\Phi'$. *Fix:* Rename the test potential (e.g., $\Phi(t)$) in L68.

### Editorial / Expository Slips (ES: 13)

- `ES-1` (`main.tex` L140–149): Conditional dependency ledger (properly disclosed by authors).
- `ES-2` (`material.tex` L224, L237; `rough.tex` L4; `real.tex` L193): Conservative valid upper bounds ($Qn^3$ vs $Qn^2$, $h^{-1}$ vs $h^{-1/2}$, $Q\delta n^{16}$ vs $Q\delta n^{14}$, $\log^3$ vs $\log^2$).
- `ES-3` (`material.tex` L326–335): Terse weight wording ($\kappa^2$ vs $\kappa^2\Omega$); verified exact.
- `ES-4` (`material.tex` L186–198): Superfluous (but true) $L^2_{t,z}$ checks alongside $L^1_t L^2_z$.
- `ES-5` (`rough.tex` L22, L60–63): Phase-averaged covector orthogonality phrasing; full-collar nondegeneracy in 22A Lemma 3.
- `ES-6` (`quadratic.tex` L21, L38–43, L90): Unstated degree-0 Euler homogeneity $v\cdot\nabla_v(r^2-(x\cdot v)^2/u^2)=0$ and $d\lesssim u$ shielding $\{u=0\}\cap\Sigma$.
- `ES-7` (`quadratic.tex` L135–141): Unstated $\phi\pmod{2\pi}$ + $SO(3)$-invariance in (4.1) line 2.
- `ES-8` (`quadratic.tex` L235–243): Compressed pairings for $\nabla L_1\cdot\nabla G$ and $\|\dot C_2\|_\HH\lesssim Ql^{-5/2}$.
- `ES-9` (`quadratic.tex` L259, L271): $\|Y_J\|_2, \|\nabla Y_J\|_2$ come from dual free current bounds (22A).
- `ES-10` (`tail.tex` L148–152, L179; `projection.tex` L10): Valid compressions for $2W\cdot j\theta_c$ in $A_{cc}$, $\|B_2\|_{L^1_t\HH}\lesssim Q$ via dyadic Cauchy-Schwarz on the $\X$ tail of (1.5), and $\|\nabla^2 V\|_2\lesssim Q$ on $0\le t\le c_0/\delta$.
- `ES-11` (`gevrey.tex` L223): Swapped *"transported"* modifier between chart coefficients and $\cos(\theta-sx),\sin(\theta-sx)$.
- `ES-12` (`gevrey.tex` L49–50): Omitted "$L^2$" before *"norm of $e^{\lambda(t)|\eta|^{1/\sigma}}\widehat a_t$"*.
- `ES-13` (`gevrey.tex` L232–233, L236–237; `real.tex` L198): Resolved blind `LRG-2` — terse citation to Stream B v2 Lemma 2's $L^2_t$ lag bound (`lag.tex` L111–169) without distinguishing it from the transfer formula in `material.tex` L199.

---

## 5. Independent Blind Python Verification & Phase B Isolated Replay

### Phase A Blind Python Verification (Single-Threaded, `python3 -B`, Zero `/tmp`)
- `scripts/blind_verify_part1_exponents_and_closures.py` (`rc=0`, `logs/blind_py_part1.log`):
  - Exact `Fraction` check of Theorem 1 $b(\beta)=\min(1,2/\beta)$ and Section 9 table ($\beta\in\{1, 3/2, 2, 9/4, 5/2\}$) plus log absorption at $T=D_\delta^{b(\beta)} n^{-60}$.
  - Dyadic $\rho=2$ closure (1.2) via Eq. (5.4) across all 5 moving + 2 static terms (worst ratio $n^{-59}$ at $m=T_0$), plus confirmation that undamped $\delta^3$ fails by $\delta^{-1/2}n^{-150}\to\infty$.
  - Full symbolic monomial closure of Sections 2–3 bootstrap (Lemmas 3, 4, 5, Prop. 6), including Lemma 4's $h=n^{-20}, K=Tn^{20}$ split.
  - Proposition 9 split at $l=\sqrt t \implies t^{-5/4}$, double sum convergence in (5.2), $t^{-3/2}$ scaling of $J_0\ge K_0 t/(4l)$ tail sum, and convergence of Eq. (5.3) $\|\K(t)\|_{\HH\to\HH}$ inside $Ct^{-3/2}\log^2(2+t)$.
- `scripts/blind_verify_part2_gevrey_and_real_sum.py` (`rc=0`, `logs/blind_py_part2.log`):
  - Theorem 10 FFT of $(-z^2\log|z|+i\pi z_+^2)\chi(z)$ across $B=16..128$: `|pairing|*B^2 = 0.92264` vs analytical `0.92262`, `||ghat||_L2*B^(5/2) = 5.54018` vs analytical `5.53134`, negative-frequency suppression `< 5e-4`, plus Gevrey caps $t^{-2/(5\sigma)}\log t$ and $t^{-1/\sigma}\log t$ and Sobolev bounds.
  - Theorem 11 factor $c_r=\prod_{j=1}^r b_j^{j-3}$ verified to $<10^{-10}$, exact vertex-to-transpose prefactor $(2\pi/n_0)(-4\pi k/n_0) = b^{-1}\cdot 8\pi^2/(m_0 n_0)$, prime $P_*$ noncollision divisibility, and all Subsection 7.4 error exponents for $j=1..5$.
  - Theorem 13 Joukowsky circle bound ($\max_{|a|=1/N}|z|^{-N}\to e = 2.71828$), Chebyshev sharpness $|[a^r]T_N|/N^r \to 1/r!$, adversarial cancellation lower bound, concrete 40-state all-depths causal Volterra model of (8.1) ($dT=100$: $|f(-1)|=0.167$ cancels heavily while $\sup_{[-1,1]}|f|=4.356\times 10^7 \gg \text{Thm 13 lb}$), and Eq. (8.3) ratios ($n^{-59}, n^{-117}\ll 1$).
- LaTeX label check: 56 `\label`s, 144 `\ref`/`\eqref`s, 0 duplicate labels, 0 missing references.

### Phase B Isolated Replay & Governance Checks
- **Live Sibling Cross-Check (`logs/sibling_inputs_check.log`, `rc=0`):** All **53/53** bundled files in `verify/INPUTS.sha256` match the live read-only sibling repository files byte-for-byte by SHA-256 (0 missing, 0 mismatched).
- **Isolated `sh verify/reproduce.sh --with-inputs` (`logs/reproduce.log`, `rc=0`):**
  - Closed 75-file inventory, `PACKAGE.sha256`, `milestone.json` receipt, 7 malformed-manifest controls, and 6 simulated TeX log-defect controls: **PASS**.
  - 53 bundled upstream inputs verified against `verify/INPUTS.sha256`: **PASS**.
  - Verbatim Contract line 3 in `STATUS.md`, `HANDOFF.md`, `paper/main.tex`: **PASS**.
  - `diagnostics/exact.py` byte-identical to `verify/exact.log` + `--corrupt` exit `7`: **PASS**.
  - `diagnostics/numeric.py` byte-identical to `verify/numeric.log` + `--corrupt` exit `7`: **PASS**.
  - Two independent serial 3-pass `pdflatex` builds, stable `.aux`, 0 final warnings/bad boxes/missing glyphs/unresolved refs, 27-page raster + margin checks, byte equality with distributed `paper/main.pdf`: **PASS**.
- **Independent Standalone 3-Pass `pdflatex` + `cmp` (`replay/standalone_tex/`, `rc=0`):**
  - Pass 2 `.aux` == Pass 3 `.aux` (`cmp -s` = 0).
  - Final `main.log` defect regex matches: `[]` (**0 warnings, 0 bad boxes, 0 missing characters, 0 undefined/multiply-defined references**).
  - Byte-identical PDF verified via `cmp` (`rc=0`) against `target/paper/main.pdf` and `replay/.../paper/main.pdf`:  
    `2b3677bafb8283ac5074a43ba9752929a0ade73aa22e189ef10a819e5bb84819  paper/main.pdf`
- **Zero Rung 7 Overclaiming:** Verified across `paper/main.tex`, `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md` — all five explicitly state `Rung 7 open` / `unfiled: true` / `review.status: "pending"` / finite-horizon box only / auxiliary Eq. (8.1) does not transfer to the autonomous nonlinear system.

---

## 6. UTC Timeline

```text
2026-12-20T16:28:49Z START_PIN
2026-12-20T16:28:59Z PHASE_A_BLIND_START
2026-12-20T17:05:57Z BLIND_PYTHON_START
2026-12-20T17:05:58Z BLIND_PYTHON_END rc1=0 rc2=1
2026-12-20T17:06:09Z BLIND_PYTHON_PART2_RERUN rc2=1
2026-12-20T17:06:33Z BLIND_PYTHON_PART2_PASS rc2=1
2026-12-20T17:06:40Z BLIND_PYTHON_PART2_FINAL rc2=0
2026-12-20T17:33:54Z PHASE_A_BLIND_FREEZE
2026-12-20T17:34:04Z PHASE_B_UNBLIND_START
2026-12-20T17:34:37Z REPLAY_START
2026-12-20T17:34:46Z REPLAY_END rc_sib=0 rc_rep=0 rc_tex=0 rc_cmp1=0 rc_cmp2=0 rc_log=0
2026-12-20T17:38:21Z END_PIN
```

*(Note: The three initial `rc2=1` exits in `blind_verify_part2_gevrey_and_real_sum.py` were self-test threshold refinements in our own blind test script — calibrating the FFT `|pairing|*B^2` assertion to the exact analytical limit `0.92262` and picking $\delta \le 10^{-200}$ so $T_0 = \delta^{-1}n^{-60} > 1$ — before clean `rc2=0` pass at `17:06:40Z`.)*

---

## 7. Hash & Stat Invariance Proof (Strict Read-Only Isolation)

Every single one of the **75 regular files** in `recurrence/frontier_c_k2_gevrey_past_delta1/` was hashed (`shasum -a 256`) and stat-pinned (`stat -f "%p %z %m %N"` — mode, size, mtime, path) before Phase A and again after Phase B. Zero git commands were executed; zero `/tmp` files were created; zero files outside the audit directory were written or modified.

| Artifact | SHA-256 Digest | Comparison |
|---|---|---|
| `hashes/START_SHA256.txt` (75 files) | `05cd719ab347828883153130ffb0a443b91d21de8f37e1ee173da2120d147c20` | — |
| `hashes/END_SHA256.txt` (75 files) | `05cd719ab347828883153130ffb0a443b91d21de8f37e1ee173da2120d147c20` | **`cmp -s`: IDENTICAL (`rc=0`)** |
| `hashes/START_STAT.txt` (75 files) | `6aa59026c84e194247d7ea37b4fc3ea2e358dd3a83b82b04b3b89a5bd70650f5` | — |
| `hashes/END_STAT.txt` (75 files) | `6aa59026c84e194247d7ea37b4fc3ea2e358dd3a83b82b04b3b89a5bd70650f5` | **`cmp -s`: IDENTICAL (`rc=0`)** |
| `hashes/BLIND_FREEZE_SHA256.txt` (5 files) | `0226eff290e64d4be60bbe5f74b0032e6657cc0e1fab35d8625fd38f0cf51761` | **`shasum -c`: 5/5 `OK` (`rc=0`)** |
| `blind/BLIND_VERDICTS.md` | `39b8d04d9664996520a077649b842affe2f5b139568764e0b6e75bb20207a82d` | Frozen prior to unblinding |
| `paper/main.pdf` (Target == Replay == Standalone) | `2b3677bafb8283ac5074a43ba9752929a0ade73aa22e189ef10a819e5bb84819` | **`cmp`: BYTE-IDENTICAL (`rc=0`)** |
