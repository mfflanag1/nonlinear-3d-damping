# INDEPENDENT BLIND HOSTILE CROSS-MODEL v2 RE-AUDIT — FRONTIER C · 21B v2 (`frontier_c_dynamic_resonant_shielding_v2`)

- **Target Package (STRICTLY READ-ONLY):** `recurrence/frontier_c_dynamic_resonant_shielding_v2/` (Codex draft, 20 December 2026 — *How much of a resonant shield can a stellar orbit resolve?*)
- **Predecessor Baseline Audited Against:** v1 audit `recurrence/independent_audit_frontier_c_21b_shielding_gemini_20261220/REVIEW_FRONTIER_C_21B_SHIELDING.md` (16 final findings: 1 LRG, 6 FS, 9 ES)
- **Independent Auditor:** 3rd independent model family (Gemini, high-reasoning tier), executing primary line-by-line audit + 2 parallel isolated blind read-only hostile referee subagents + 3 independent single-threaded blind Python verification scripts
- **Strict Isolation Compliance:** Zero `git` commands executed; zero writes to `/tmp` (`TMPDIR` confined to audit directory, zero shell here-docs); zero modifications to target, sibling directories, shared registries, or handoffs. All outputs reside strictly under `recurrence/independent_audit_frontier_c_21b_v2_gemini_20261220/`.

---

## 1. Executive Verdict & Explicit Severity Counts (Blind vs Final)

**FINAL AUDIT VERDICT:** **PASS — 16/16 v1 FINDINGS CLOSED (INCLUDING FULL CLOSURE OF v1 LRG-1 IN LEMMA 6); 0 FATAL (F), 0 SERIOUS GAPS (SG), 0 LOCALIZED REPAIRABLE GAPS (LRG), 1 NEWLY DISCOVERED FINE SLIP (FS-1), 6 EDITORIAL/STYLISTIC NOTES (ES); ALL 10 NUMBERED RESULTS SOUND; ISOLATED REPLAY & BYTE-IDENTICAL PDF VERIFIED; ZERO RUNG 7 OVERCLAIMING.**

| Severity Code | Meaning | Phase A (Blind) Count | Phase B (Final) Count | Delta |
|---|---|---:|---:|---:|
| **F** | Fatal flaw / false theorem / broken proof | **0** | **0** | 0 |
| **SG** | Serious gap / missing substantial argument | **0** | **0** | 0 |
| **LRG** | Localized repairable gap in a core theorem/lemma proof | **0** | **0** | 0 |
| **FS** | Fine slip (localized algebraic / auxiliary formula inaccuracy, 2-line fix, zero theorem impact) | **1** | **1** | 0 |
| **ES** | Editorial / stylistic observation (notation, phrasing, non-circular forward ref, conservative bound) | **6** | **6** | 0 |

### Headline Takeaways
1. **Complete 16/16 closure of v1 findings:** Every single one of the 16 v1 findings (`1 LRG, 6 FS, 9 ES`) is cleanly and rigorously closed in v2, verified directly against the v2 TeX sources.
2. **Lemma 6's new circular-endpoint repair (`paper/response.tex:361-392` + `paper/range.tex:173-188`) is airtight:** Comparing $\widetilde\Om_E$ and $\Om_{0,E}(E^\circ, j^\circ)$ first at identical squared turns $(a,b)$ via `(3.5)` (`tw`), and then shifting the smooth invariants $(E^\circ, j^\circ) \to (\widetilde E, \kappa^2\widetilde J^2)$ by $O(d)$ in the real-analytic pure clock $\Om_0(E, J^2)$ (via the nonsingular symmetric-coordinate Jacobian $\det\partial(E,J^2)/\partial(m,v_*)=-Q(a)Q(b)\ne 0$ across $v_*=0$), rigorously establishes $\gamma_{\rm loc}=\kappa(-\widetilde\Om_E)\widetilde\beta_0/\widetilde w = 1+O(d)$ uniformly up to and including the circular endpoint — even when $(\widetilde E, \kappa^2\widetilde J^2)$ falls strictly outside the real pure-turn domain ($v_*^{\rm pure} < 0$). Confirmed both analytically and numerically in blind Script 2.
3. **One genuine newly discovered Fine Slip (`FS-1`) caught blindly by both primary auditor and independent subagent:** In the auxiliary coordinate comparison between $z_m(t)$ and the projected quadratic coordinate $z_{\rm proj}(t)$ of `\cite{frame}` (`paper/orbit.tex:404-410`, echoed in `paper/consequences.tex:26-28`), the initial condition $l_0=0$ (`paper/main.tex:176`) forces a generically nonzero real resonant homogeneous term $-l_0^{\rm per} e^{-\ii\om t}$ in $l_t = l_t^{\rm per} - l_0^{\rm per} e^{-\ii\om t}$. Consequently, $z_{\rm proj}(t)$ differs from $z_m(t)$ at $O(\eps^2)$ (not $O(\eps^3+\eps M+M^2)$) and $|z_{\rm proj}(t)|^2 - |z_m(t)|^2 = -2\eps^3\operatorname{Re}(l_0^{\rm per}) + O(\eps^4+\eps^2 M+M^2)$ is $O(\eps^3)\gg A^2$ when $H\ll\eps^{-1}$. Crucially, the $-2\eps^3\operatorname{Re}(l_0^{\rm per})$ offset is **time-independent** and cancels identically in the **loss from launch** $|z_{\rm proj}(0)|^2 - |z_{\rm proj}(t)|^2$, so **every one of the 10 numbered results and all stated loss comparisons remain 100% true**, and the prose slip is repairable in 2 lines.

---

## 2. v1-to-v2 16/16 Closure Table (Independently Verified Against v2 TeX)

| v1 ID | v1 Finding Summary | v2 Target Location | Independent Verification in v2 | Closure Status |
|---|---|---|---|---|
| **v1 LRG-1** | Lemma 6 shifted pure turns by $O(d)$, failing near/at circular endpoint ($O(\sqrt d)$ or complex conjugate turns) | `paper/response.tex:361-392`, `paper/range.tex:173-188` | Compares $\widetilde\Om_E$ vs $\Om_{0,E}(E^\circ,j^\circ)$ at identical squared turns $(a,b)$ via `(3.5)`, then shifts smooth invariants $(E^\circ,j^\circ)\to(\widetilde E,\kappa^2\widetilde J^2)$ by $O(d)$ using analyticity of $\Om_0(E,J^2)$ across $v_*=0$ via $\det\partial(E,J^2)/\partial(m,v_*)=-Q(a)Q(b)\ne0$. Smooth extension of $\beta_0$ and $\widetilde w|_{x=0}=\kappa^2 w_0(\widetilde E)+O(\sigma h_*)$ yield $\gamma_{\rm loc}=1+O(d)$ uniformly. Independently verified numerically at $v_*^{\rm pure}<0$ (Script 2). | **CLOSED** |
| **v1 FS-1** | Initial distance / convergence to pure star omitted explicit phase $C^1$ norm in TeX | `paper/results.tex:72-76`, `paper/consequences.tex:79, 368-382` | Explicitly states "phase $C^1$ tolerance" and proves both $\|f(0)-f_0\|_{C^1}\le C(\sigma+d^{k-1}+\eps^{k-1})$ and $\|f(0)-f_0\|_{C^1}\ge c'\sigma$ (valid even when $\eta\ll\eps$ via $\Phi_\eps^{-1}$ evaluation on the open shoulder), forcing $\sigma\to 0$ for phase $C^1$ convergence. | **CLOSED** |
| **v1 FS-2** | Prop 10 omitted $u>0$; large-ratio exit limit omitted $u\to 0$ | `paper/exit.tex:17, 222-226` | Line 17 explicitly states "for every $u>0$ tending to zero"; line 222 explicitly states "If instead $u\to 0$ with $u/\eps^p\to\infty$". | **CLOSED** |
| **v1 FS-3** | Theorem 9 required $0<\sigma\le\sigma_*$ (and implicit $\eps>0$) while `consequences.tex` invoked it at $\sigma=0$ | `paper/floor.tex:5-11`, `paper/consequences.tex:44-52` | Line 5 includes $g=0$; lines 9–11 explicitly take $\eps>0$ and $0\le\sigma\le\sigma_*$; `consequences.tex:44` invokes Theorem 9 directly at $\sigma=0$. | **CLOSED** |
| **v1 FS-4** | Slope test at $r=\eta$ omitted upper bound $\eta\le r_1$ | `paper/consequences.tex:267-269` | Explicitly requires $c_1 r_H \le \eta \le r_1$. | **CLOSED** |
| **v1 FS-5** | Simplex integral for $Q$ verbally called an "average" (factor-of-2 verbal slip) | `paper/response.tex:80-83` | Explicitly states "$Q$ is the integral of $-A''=(\Delta U+U'/r)/2$ at barycentric combinations of $a,s,b$ over the standard two-simplex with area $1/2$." | **CLOSED** |
| **v1 FS-6** | Ambiguous "order-one form of `(2.6)`" for first-derivative period cancellation | `paper/response.tex:227-230` | Explicitly specifies `\eqref{eq:hermite}` "with exponent two in place of four and $h\in C^1$, since the first period derivative then vanishes." | **CLOSED** |
| **v1 ES-1** | Vague forward reference "proved below" for uniform phase-Lipschitz turns | `paper/response.tex:223-226` | Explicitly cites `Section~\ref{sec:wave}` (`paper/contour.tex:85-96`), verified non-circular. | **CLOSED** |
| **v1 ES-2** | Strip cutoff $\chi_s(y)$ not explicitly declared even | `paper/contour.tex:41-43` | Explicitly specifies "a smooth even cutoff $\chi_s(y)$". | **CLOSED** |
| **v1 ES-3** | Fixed-horizon displacement / band-exit used free time index $E_t, y_t$ instead of $E_H, y_H$ | `paper/consequences.tex:178, 192, 301-302` | Consistently uses $E_H-E_i$, $Y'=Hy_H$, and $v_H=H(y_H-y_i)/d_H$. | **CLOSED** |
| **v1 ES-4** | Implicit scaling variable for bounded derivative of $(s+\ii)\varphi(s)$ | `paper/floor.tex:123-125` | Explicitly states "bounded derivative of $(s+\ii)\varphi(s)$ in $s=Hy$ and the bound $\|H\varphi\|_\infty\lesssim H$". | **CLOSED** |
| **v1 ES-5** | Local reuse of global symbols $L, d$ in Section 2 | `paper/range.tex:37-54, 117-138` | Replaced cleanly throughout Section 2 with $\ell_*$ and $\delta_t = \ell_* - t$. | **CLOSED** |
| **v1 ES-6** | "continuous on the full collar" vs common enlargement | `paper/response.tex:232-241` | Consistently states "on the common enlargement". | **CLOSED** |
| **v1 ES-7** | Static outgoing uniqueness phrased "for small $\eps$" | `paper/results.tex:31-35` | Explicitly states "eventually along this family of widths and strengths". | **CLOSED** |
| **v1 ES-8** | Period $C^1$ regularity up to occupied edge needed explicit derivation | `paper/range.tex:173-188` | Explicitly derives $U_0\in C^{4,1/2}\implies \mathcal T(a,b)\in C^{2,1/2}$ symmetric $\implies C^1$ in $(m,v_*)$ $\implies C^1$ in $(E,J^2)$ via $\det=-Q(a)Q(b)\ne 0$. | **CLOSED** |
| **v1 ES-9** | Four context/normalization polish items (Prop 3 $u\le u_0$; $S_\eps$ regime inheritance; strict $4\eta<h_*$; $\operatorname{Im}q_\infty=|q_\infty|^2$) | `paper/results.tex:96-98`, `paper/consequences.tex:60-66, 371-373, 421-425` | All 4 sub-items verified verbatim in v2: $0<u\le u_0$ in collar; $S_\eps$ paragraph explicitly continues Corollary 2 families; eventual $4\eta<h_*$; explicit $\operatorname{Im}q_\infty=|q_\infty|^2$. | **CLOSED** |

**v1 Closure Score:** **16 / 16 CLOSED (100%).**

---

## 3. Full Result-by-Result Verification Table (All 10 Numbered Results + Auxiliary Sections)

*(Equation and page numbers below are exact compiled labels from `replay/independent_pdf_build/main.aux`.)*

| # | Result | Source File, Label & Compiled Page | Blind Verdict | Final Verdict | Key Verification Notes |
|---:|---|---|---|---|---|
| 1 | **Theorem 1** (Loss on the evolving orbit) | `paper/results.tex` (`thm:main`, p. 3), proved in `paper/orbit.tex` (pp. 17–22) | **VERIFIED** (FS-1 on aux. `z_proj` prose, `orbit.tex:404-410`) | **PASS** (FS-1 on aux. prose; ES-5) | Exact $2\widetilde\lambda/\widetilde N$ and sign from `(4.5)` & `(5.16)`; exact $2\pi/\om$-periodicity of $\mathscr H(\mathscr T_t F)+2N\eps^2\operatorname{Re}(\overline{x_t}l_t)$; material integral `(5.9)`, $L^\infty_x L^2_v$ numerator bound `(5.12)`, order-$\eps$ isolation $|\br{wb,Q_t Z}|\lesssim \eps B_0 M$, contour-raised launch transient $\|b(0)\|_2\lesssim\eps^2 L_H^2$, Gronwall closure under $\eps H\le c_0\log g$, and static limit $\widetilde G\sim D_* g_\infty^{-2}$ all verified. Main claims `(1.6)`–`(1.7)` in $I(0)-I(t)$ are completely unaffected by FS-1. |
| 2 | **Corollary 2** (Power widths and a loss threshold) | `paper/results.tex` (`cor:powers`, p. 3), proved in `paper/consequences.tex:1-48` (pp. 25–26) | **VERIFIED** (FS-1 echo on `consequences.tex:26-28`) | **PASS** (FS-1 echo on pure transfer phrasing) | Shrinking outer width $h_*=\exp(-\sqrt L)$ and fixed $h_*$ with $\sigma=L^{-1+p}$ ($0<p<1/5$ sharp threshold from $g^2\sqrt d\sim L^{(5p-1)/2}$) verified; passage times `(1.9)` for $0<b<1$, floor upper bound $\tau_{\rm shield}\le C H_0(1+\sigma L)^2$, and $b=1$ lower bound $c\eps^{-1}\log(\sigma L)$ all verified. In the pure transfer sentence (`consequences.tex:26-28`), "square difference" should read "loss difference" (FS-1). |
| 3 | **Proposition 3** (Motion of labels) | `paper/results.tex` (`prop:labels`, p. 4), proved in `paper/consequences.tex:129-145` (p. 26) | **VERIFIED** | **PASS** | Volume preservation + Chebyshev + `(1.7)` yield `(1.10)` and strip fraction $O(\eps^4 H/(g^2 u^3))\to 0$ at $u=H^{-1}$ even at $\eps H = c_0\log g$, and in laboratory coordinates for $u\gg\eps$. |
| 4 | **Theorem 4** (Range of the constrained residual) | `paper/range.tex` (`thm:range`, pp. 4–9) | **VERIFIED** (ES-2) | **PASS** (ES-2) | Forward Abel transform `(2.1)`–`(2.2)`, adjoint `(2.3)`–`(2.4)`, Hermite-4 multiplier `(2.6)` + chain-rule induction using only $\mathcal T\in C^1$, exact Jacobian $\det\partial(E,J^2)/\partial(m,v_*)=-Q(a)Q(b)\ne 0$, velocity rescaling on $r<R$ ($h\in C^5$, $B\in C^4$), two-pass projection bootstrap to $W_\infty\in C^{1,1}$ & $\mathcal V\in C^{2,1}$ (every $\delta_t$ exponent checked at $t=0$, $r=r_o$, $r=0$), and reverse Abel formula for bounded $y_*$ verified analytically and numerically to $10^{-12}$–$10^{-16}$ (Script 1). |
| 5 | **Lemma 5** (Two different smallness estimates) | `paper/response.tex` (`lem:family`, pp. 10–12) | **VERIFIED** (ES-3) | **PASS** (ES-3) | Turn identities, `(3.5)` (`tw`) verified to $4.9\times 10^{-9}$ on DOP853 Lane–Emden ($k=1+10^{-4}$), 3-chart $1/2$-Hölder slice density, $O(\sigma\sqrt{h_*})=O(d)$ Newton bound, uniform-$\sigma_0$ $C^{5,1/4}$ continuation, BV weight `(3.6)` + sawtooth kernel avoiding $d^{k-1}$ loss, $O(d)$ turn shifts, radial flux $\|\widetilde h-h\|_{C^1}\lesssim d$, and $\widetilde h\in C^3$, $\widetilde S\in W^{3,\infty}$ all verified. |
| 6 | **Lemma 6** (Uniform dressed field) | `paper/response.tex` (`lem:res`, pp. 13–15) | **VERIFIED** | **PASS** | Scalar Cauchy integral `(3.8)` verified across 10 extreme regimes ($\max|\zeta|/\sigma=1.09$, Script 2); sine estimate `(S)` and `(3.10)`; exact $\kappa^1$ weight splitting; **new circular-endpoint invariant-shift repair** for $\gamma_{\rm loc}=1+O(d)$ verified analytically and numerically even for $v_*^{\rm pure}<0$ (Script 2); `(3.9)`, Neumann series, and `(3.7)` verified (along with indefinite-$P$ Schur complement `(3.1)`–`(3.2)` in Script 3). |
| 7 | **Lemma 7** (Size, forcing and concentration) | `paper/contour.tex` (`lem:wave`, pp. 15–17) | **VERIFIED** (ES-3, ES-4, ES-6) | **PASS** (ES-3, ES-4, ES-6) | Consistency of `(4.1)` with `(1.1)`, static $u_{\rm st}$, non-circular turn-Lipschitzness at center, $1/8$-Hölder modulus giving $|N_z|\lesssim g^{-1/9}\ll g^{-1/40}$, $X$-valued Plancherel Cauchy transform, `(4.9)` $R_t(y)=(1-e^{-\ii yt})/y$, leading energy $\frac12\int w b Lb = 2\lambda\eps^4 t G(g)+o(A^2)$, `(4.8)` `smallfield`, and `(4.7)` `tiny` all verified. |
| 8 | **Lemma 8** (Coercivity at the scale of the rounded core) | `paper/orbit.tex` (`lem:dual`, pp. 18–19) | **VERIFIED** | **PASS** | Below-$E_{\min}(J)$ linear-taper extension, `(5.6)` `supb`, `(5.7)` `osc`, `(5.8)` `polarerr`, polar test at $q=b$ giving $m^2\gtrsim n g^{-\beta} A^2$, $M^2/m\to 0$ enforcing zero orbit means on the weak limit, and pure Antonov contradiction all verified. |
| 9 | **Theorem 9** (No larger logarithmic power) | `paper/floor.tex` (`thm:floor`, pp. 22–24) | **VERIFIED** | **PASS** | Now explicitly covers $\eps>0, 0\le\sigma\le\sigma_*$ without $g\to\infty$ or $g^2\sqrt d\to 0$; two adjoint test families, `(6.4)` `gradtest`, height average $L(y)$, exact cutoff free-derivative commutator (`1.1e-16`), exact Lipschitz identity $\nabla(l a_*^2)=2a_*\nabla(l a_*)-a_*^2\nabla l$, retaining exact launched traces $(g+\zeta)\widetilde T^*M_{a_*}r-\ii\widetilde T^*r$ to avoid $g\sqrt d$, $L_0$-inversion contradiction, and non-circular choice of $s_*$ then $H_*$ all verified. |
| 10 | **Proposition 10** (Exit in the two coordinate systems) | `paper/exit.tex` (`prop:exit`, input at `consequences.tex:213`, pp. 28–30) | **VERIFIED** | **PASS** | Secant expansion $Z/\eps^2=+\overline w_\eps B_\eps$, uniform convergence `(7.7)` to $v_2$, decaying Laplace transform $\widehat a=\mu\int_0^\infty e^{\ii zt}a(t)\,dt$ ($z=\lambda+\ii\mu$) selecting $B-U_C$ and converging to $TW^0+b_*\ne 0$, $v_1$ nonvanishing, sharp exit fractions `(7.5)`, and transition integral $\int\min(1,|\Delta_p|/(2q))\,d\nu$ all verified. |
| — | **Sections 7.1–7.5 & Companion Check (Table 1)** | `paper/consequences.tex` (pp. 26–27, 31–34) | **VERIFIED** (ES-1 in `main.tex`) | **PASS** | Bounce passage `(7.1)`, slow-time feedback `(7.2)` (loss exact; modulo FS-1 prose), force separation ($4\eps\nabla h$ optimized over translations/rotations), bounded $g$ `(7.3)`, resolved-slice displacement `(7.4)`, slope test `(7.8)`–`(7.9)` ($r_H=A^{2/3}=d_H^{2/3}/H$, split $v=\sqrt{r_H/H}$), overlap down to $r_H$, averaged band exit `(7.10)`, frozen pendulum scales, $C^1$ lower bound $\|f(0)-f_0\|_{C^1}\ge c'\sigma$, Rung 7 openness, and all 15 numbers of Table 1 (reproduced to $<5\times 10^{-7}$ in Script 2) all verified. |

---

## 4. Detailed Findings in v2 (New FS-1 + 6 Minor ES Notes)

### Fine Slip (1)

- **FS-1 (`paper/orbit.tex:404-410`, echoed in `paper/consequences.tex:26-28`, context `paper/main.tex:176-184`):**
  *Missing resonant homogeneous term $-l_0^{\rm per} e^{-\ii\om t}$ in the auxiliary comparison between $z_m(t)$ and the projected quadratic coordinate $z_{\rm proj}(t)$ of `\cite{frame}`.*
  - **Quoted text:**
    - `paper/orbit.tex:404-410`: *"The projected quadratic at $x_t$ equals $\eps^2(l_t-\ell(C_t))$ by projection at the three nonresonant forcing lines as in \cite{frame}. ... Inverting the near-identity quadratic gives $z_m+O(\eps^3+\eps M+M^2)$, harmless in the square."*
    - `paper/consequences.tex:26-28`: *"Equivalently one can use the original projected coordinate since the square difference is negligible by the same comparison in that proof."*
  - **Mathematical analysis:** By `paper/main.tex:176`, $l_t'+\ii\om l_t = -\ell(w D d_t)$ with initial condition **$l_0=0$**. Letting $l_t^{\rm per}$ be the unique periodic particular solution containing only the three nonresonant forcing lines $0, \pm 2\om$, we have
    $$l_t = l_t^{\rm per} - l_0^{\rm per} e^{-\ii\om t}.$$
    Under velocity reversal $(x,v)\mapsto(x,-v)$, $S(x,-v)=-\overline S$, $D\mapsto -D$, $d_0$ is even, and $B-U_C\mapsto\overline{B-U_C}$, making the forcing coefficients on $0,\pm 2\om$ purely imaginary and hence $l_0^{\rm per}\in\R$ generically **nonzero**. Because a homogeneous quadratic polynomial $Q(x_t,\overline{x_t})$ spans only lines $0,\pm 2\om$, it cannot generate the resonant $-\om$ mode $-\eps^2 l_0^{\rm per} e^{-\ii\om t}$. Therefore:
    1. The projected quadratic at $x_t$ equals $\eps^2(l_t^{\rm per}-\ell(C_t))$, not $\eps^2(l_t-\ell(C_t))$.
    2. Inverting the near-identity quadratic map yields $z_{\rm proj}(t) = z_m(t) - \eps^2 l_0^{\rm per} e^{-\ii\om t} + O(\eps^3+\eps M+M^2)$, differing from $z_m(t)$ at $O(\eps^2)$, not $O(\eps^3+\eps M+M^2)$.
    3. At a single time $t$, $|z_{\rm proj}(t)|^2 - |z_m(t)|^2 = -2\eps^3\operatorname{Re}(l_0^{\rm per}) + O(\eps^4+\eps^2 M+M^2)$. Whenever $H\ll\eps^{-1}$ (e.g. $H_0=\eps^{-b}$, $0<b<1$ in Corollary 2), $\eps^3\gg \eps^4 H/g^2 = A^2$, so the fixed-time **square difference** is *not* negligible.
  - **Impact & 2-line repair:** Zero impact on the truth of any of the 10 numbered results, `paper/main.tex:182-183` ("gives the same leading loss"), or `(7.2)`. Writing $z_{\rm proj}(t) = (1-\eps l_0^{\rm per}) x_t + \ell(Z) - \eps^2 l_t + O(\eps^3+\eps M+M^2)$, the leading modulus squared $|(1-\eps l_0^{\rm per})x_t|^2 = \eps^2|1-\eps l_0^{\rm per}|^2$ is **constant in time** and cancels identically upon subtracting $t=0$:
    $$\big(|z_{\rm proj}(0)|^2 - |z_{\rm proj}(t)|^2\big) - \big(I(0) - I(t)\big) = O(\eps^4+\eps^2 M+M^2) = o(A^2).$$
    Repair: split $l_t = l_t^{\rm per} - l_0^{\rm per} e^{-\ii\om t}$ in `orbit.tex:404-410`, replace "harmless in the square" by noting the constant $O(\eps^3)$ shift cancels in the loss from launch, and replace "square difference" by "loss difference" in `consequences.tex:27`. Confirmed numerically in `blind/scripts/check_symbolic_identities.py` (Test 4).

### Editorial / Stylistic Notes (6 — all mathematically valid)

- **ES-1 (`paper/main.tex:163`):** *"The full energy derivative stays strictly negative."* By context ("there", L162) this refers to the interior bump support; at the stellar edge $E=E_0$, $F_E=-w$ vanishes for $k>1$ (stated accurately in Lemma 5, `response.tex:65-67`).
- **ES-2 (`paper/range.tex:178, 358, 406`):** Minor local symbol reuse inside Section 2: L178 calls the turn factor $Q$, L358 calls the same turn factor $Q_1$, and L406 defines $Q(u)=q(\sqrt u)$.
- **ES-3 (`paper/response.tex:225-226` & `paper/contour.tex:31-32`):** Forward cross-references (`response.tex:225-226` to Section 4 for phase Lipschitzness of turns; `contour.tex:31-32` to Section 5 for bounded Hessian of $U_{C_t}$). Both verified strictly non-circular.
- **ES-4 (`paper/contour.tex:34, 132-133`):** $\chi$ is introduced as real smooth, $1$ on $[-\delta,\delta]$ and $0$ off $[-2\delta,2\delta]$, without stating it is even, while L133 invokes "symmetry and subtraction" on $0\le t\le 1$ (valid since $\chi\equiv 1$ on $[-\delta,\delta]$ is symmetric there and $|\xi+\ii\mu|\ge\delta$ outside).
- **ES-5 (`paper/orbit.tex:276-297, 348-360`):** (a) $\br{Z,\{K_t Z, V_t^b\}}=O(\eps^2 M^2)$ and the regular/field part $O(B_0 M(\eps^2+M))$ of $-\br{Z,\{Lb,V\}}$ are silently absorbed into $\eps^2 H g^{-\rho} M(\eps^2+M)$ in `(5.13)` (valid since $1\le L_H^2 \ll H g^{-\rho}$); (b) in Gronwall (L348–360), independence of $C$ from $C_0$ holds once $H$ is large enough that $C(C_0) H^{-2/5} < \frac14 H^{-1/4}$.
- **ES-6 (`paper/contour.tex:65-66, 179-189`):** `(4.7)` states $\lesssim A^2(h+H^{-1/4})$, whereas the proof yields the sharper $\lesssim h A^2$ for $0<h\le 1$ (harmless conservative bound).

---

## 5. Independent Blind Python Verification Summary (Phase A)

All three fresh single-threaded blind Python scripts (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit dir, $<9$s total runtime) passed prior to unblinding:

| Script & Log | Scope Verified | Quantitative Outcomes |
|---|---|---|
| `blind/scripts/check_symbolic_identities.py` (`blind/logs/script1.log`, 7.4s) | Hermite-4 multiplier `(2.6)`; DOP853 Lane–Emden ($k=1+10^{-4}$) Jacobian & `(3.5)` `tw`; Abel & reverse Abel `(2.1)`–`(2.2)` + Subsec 2.4; **FS-1** `l_t` vs `l_t^per` shift; `floor.tex` cutoff commutator & $\nabla(l a_*^2)$ identity | Hermite value err `2.91e-61`, `d1=4.72e-15`, `d2=1.32e-12`, `d3=1.00e-09`, time-integral err `5.44e-16`. Lane–Emden Jacobian rel err `1.18e-06`; `(3.5)` `tw` max rel err `4.90e-09` (including near-circular `(a=2.0, b=2.05)`). Abel / reverse Abel / pairing err `5.82e-12`, `3.32e-16`, `3.52e-13`. **FS-1** confirmed: $|z_{\rm proj}(t)|^2-|z_m(t)|^2 = -1.333\times 10^{-9} \approx -2\eps^3 l_0^{\rm per}$, loss diff $= 2.73\times 10^{-13}$. Floor identities: `1.11e-16` & `1.06e-09`. |
| `blind/scripts/check_scalar_cauchy_and_companion.py` (`blind/logs/script2.log`, 0.8s) | Companion Check Volterra solver & Table 1 (`s=0.7, H=128, dt=1/16, 512` Simpson panels); scalar Cauchy `(3.8)` across 10 extreme regimes; **Lemma 6 circular-endpoint repair** at shifted circular orbit with $v_*^{\rm pure} < 0$ | All **15/15 entries of Table 1** reproduced blindly to $\le 4.97\times 10^{-7}$ (exact 6-decimal match). Scalar Cauchy `(3.8)` confirmed across all 10 extreme $(\eta,h_*,\xi,\mu,\kappa)$ regimes with $\max|\zeta|/\sigma = 1.0935$. Lemma 6 circular-endpoint repair confirmed at $a=b=1.5$ with $v_*^{\rm pure}\in[-0.175, -0.0053] < 0$ (no real pure turns!): $|\gamma_{\rm loc}-1|/d \to 2.68$ smoothly as $d\downarrow 0$. |
| `blind/scripts/check_regimes_and_exponents.py` (`blind/logs/script3.log`, 0.07s) | Indefinite-$P$ matrix model ($\lambda(P)\in[-1.5, 2.0]$) of Subsec 3.1 `(3.1)`–`(3.2)`; Corollary 2 $p<1/5$ sharp threshold; slope-test identities; log-space Gronwall error ratios | Uniform `(3.1)` norms confirmed; at $u=10^5$, $u^2 G(u)/D_* = 0.999921$ and $\|u r_u - y_*\|/\|y_*\| = 7.60\times 10^{-5}$. Sharp $p<1/5$ threshold, $r_H=A^{2/3}=d_H^{2/3}/H$, $vH=d_H^{1/3}$, $Av^{-3/2}=d_H^{1/2}$, and log-space Gronwall ratios all verified. |

---

## 6. Phase B Unblinded Audit, Isolated Replay & Rung 7 Discipline Check

After freezing `blind/BLIND_VERDICTS.md`, all 14 non-TeX files in `recurrence/frontier_c_dynamic_resonant_shielding_v2/` (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/AUDIT.md`, `verify/INPUTS.sha256`, `verify/reproduce.sh`, `verify/replay.py`, `verify/build.log`, `diagnostics/exact.py`, `diagnostics/exact.log`, `diagnostics/numerical.py`, `diagnostics/numerical.log`, `paper/main.pdf`) and the v1 audit report were audited. The package and all 24 read-only sibling inputs were mirrored into `replay/` preserving exact relative paths.

| Verification Check | Result | Exact Evidence |
|---|---|---|
| `sh verify/reproduce.sh --with-inputs` (isolated `replay/`) | **PASS (exit 0)** | `unblinded/reproduce_with_inputs.log` |
| Closed package & receipt manifests | **PASS** | 22 package entries in `PACKAGE.sha256`, 21 receipt hashes in `milestone.json`, 24 sibling inputs in `verify/INPUTS.sha256` (also verified directly against read-only originals in `unblinded/consistency.log`), exact `CONTRACT.md` line 3 in `STATUS.md`, `HANDOFF.md`, and `paper/consequences.tex`, plus exact v1 provenance hashes in `verify/AUDIT.md` |
| `diagnostics/exact.py` vs `exact.log` | **PASS** | `250 rational checks, 163 paired failing controls rejected`, byte-identical log |
| `diagnostics/numerical.py` vs `numerical.log` & Table 1 | **PASS** | `41 checks, 34 paired failing controls rejected`, byte-identical log; all 5 Table 1 rows match `paper/consequences.tex` |
| Independent 3-pass `pdflatex` (`replay/independent_pdf_build/`) | **PASS** | `main.aux` byte-identical between pass 2 and pass 3 (`AUX_STABLE_PASS2_PASS3=OK`); **0 final TeX warnings / bad boxes / missing characters / undefined refs**; 34 pages; 88 labels; 10 numbered results; `TYPE3_FONTS=NONE` |
| Byte-identical PDF via `cmp` against archived `paper/main.pdf` | **PASS (exit 0)** | `CMP_PDF_BYTE_IDENTICAL=OK`; both SHA-256 = `fade0caa45e64d4083973531043a9c1f3d375ef1301c122e29f8d91fe35fd47c` |
| All `AUDIT.md` line links & `STATUS.md`/`HANDOFF.md` page links | **PASS** | All 26 TeX line links in `verify/AUDIT.md` and all 12 PDF page links in `STATUS.md`/`HANDOFF.md` verified exact (`unblinded/consistency.log`) |
| Rung 7 Overclaiming Audit | **PASS (ZERO OVERCLAIMING)** | `paper/main.tex` abstract, `paper/consequences.tex:405-417`, `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md`, and `milestone.json` (`unfiled: true`, `review.status: "pending"`) all explicitly state **Rung 7 remains OPEN**, fixed-fraction lifetime remains open, provisional inputs are uncertified, and diagnostics supply zero proof inputs. |

---

## 7. Blind-vs-Unblinded Diff

- **Severity Count Diff:** `F: 0 -> 0`, `SG: 0 -> 0`, `LRG: 0 -> 0`, `FS: 1 -> 1`, `ES: 6 -> 6`. **Zero change** in any mathematical verdict or severity count upon unblinding.
- **Comparison with `verify/AUDIT.md` & v1 Audit:**
  - All 16 v1 items documented in `verify/AUDIT.md` were independently confirmed closed in v2 without relying on `verify/AUDIT.md`.
  - Neither `verify/AUDIT.md` nor the v1 audit had caught **FS-1** (`paper/orbit.tex:404-410` + `paper/consequences.tex:26-28`), confirming genuine value-add from our blind hostile cross-model re-audit.
- **Compiled Label & Line-Number Alignment:** Unblinding + `replay/independent_pdf_build/main.aux` confirmed exact compiled equation numbers (`(1.6)`=`loss`, `(1.7)`=`phase`, `(1.8)`=`powers`, `(1.9)`=`passage`, `(1.10)`=`labels`, `(3.3)`–`(3.4)`=`geo,geo2`, `(3.5)`=`tw`, `(3.6)`=`weight`, `(3.7)`=`near`, `(3.8)`=`scalar`, `(3.9)`=`cmp`, `(3.10)`=`arccomp`, `(7.1)`=`bouncepass`, `(7.2)`=`purecomparison`, `(7.3)`=`bounded`, `(7.4)`=`displ`, `(7.5)`=`exit`, `(7.8)`=`slope`, `(7.9)`=`narrow`, `(7.10)`=`bandexit`) and tightened the line ranges for ES-2 (`range.tex:178, 358, 406`), ES-3 (`contour.tex:31-32`), ES-4 (`contour.tex:34, 132-133`), and ES-6 (`contour.tex:65-66, 179-189`) relative to `blind/BLIND_VERDICTS.md` (which remains frozen unmodified with verified SHA-256).

---

## 8. UTC Timeline & Target Hash/Stat Invariance Proof

### UTC Audit Timeline (`hashes/TIMELINE.log`)
- `2026-12-20T17:46:02Z` — `START_HASH_PIN_UTC`: Pinned START SHA-256 and `stat` (mode, size, mtime) of all 23 files in `recurrence/frontier_c_dynamic_resonant_shielding_v2/` (`hashes/START_SHA256.txt`, `hashes/START_STAT.txt`)
- `2026-12-20T17:46Z–18:44Z` — Phase A strictly blind line-by-line audit of all 9 `paper/*.tex` files (2,667 lines) across primary auditor + 2 parallel read-only blind referee subagents + 3 independent single-threaded blind Python verification scripts
- `2026-12-20T18:44:34Z` — `BLIND_FREEZE_UTC`: Froze `blind/BLIND_VERDICTS.md` and pinned all 7 Phase A blind artifact digests in `hashes/BLIND_FREEZE_SHA256.txt` (`blind/BLIND_VERDICTS.md` SHA-256 = `ac5fa443567a4881656a5ed80fc0336a96c09d1e3fce5232beaa2257ff4ef3c1`)
- `2026-12-20T18:44:46Z` — `UNBLIND_START_UTC`: Entered Phase B; audited all 14 non-TeX target files and cross-checked all 16 v1 findings against `REVIEW_FRONTIER_C_21B_SHIELDING.md`
- `2026-12-20T18:45:46Z` – `2026-12-20T18:46:04Z` — `REPLAY_START_UTC` to `REPLAY_END_UTC`: Isolated mirror copy + `sh verify/reproduce.sh --with-inputs` (exit 0) + independent 3-pass `pdflatex` & `cmp` byte-identical PDF verification
- `2026-12-20T18:47:12Z` — `END_HASH_PIN_UTC`: Pinned END SHA-256 and `stat` (`hashes/END_SHA256.txt`, `hashes/END_STAT.txt`) and confirmed 100% identity with START

### Hash & Stat Invariance Proof
- **`diff -u hashes/START_SHA256.txt hashes/END_SHA256.txt`:** **EMPTY (exit 0)** — 100% identical SHA-256 across all 23 target files:
  - `SHA256(hashes/START_SHA256.txt)` = `31696dc37e1d8f6ae827d9db04326d4e8eb111e330dbdafb843ed6eb56045863`
  - `SHA256(hashes/END_SHA256.txt)  ` = `31696dc37e1d8f6ae827d9db04326d4e8eb111e330dbdafb843ed6eb56045863`
- **`diff -u hashes/START_STAT.txt hashes/END_STAT.txt`:** **EMPTY (exit 0)** — 100% identical permissions, byte sizes, and modification timestamps across all 23 target files:
  - `SHA256(hashes/START_STAT.txt)` = `b23ff3b27f7b43c6b495d3646e57b4990a9e44fca4fc2e63dbf50b690de6fc4e`
  - `SHA256(hashes/END_STAT.txt)  ` = `b23ff3b27f7b43c6b495d3646e57b4990a9e44fca4fc2e63dbf50b690de6fc4e`
- **`shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt`:** **7/7 OK** (`SHA256(hashes/BLIND_FREEZE_SHA256.txt)` = `27f2be6af2121ce48dba95c02b9e4777bd8ef8af4981522ac290af3ccd3758ac`).
- **Audit Directory Contents:** `REVIEW_FRONTIER_C_21B_V2.md`, `blind/BLIND_VERDICTS.md`, `blind/scripts/*.py`, `blind/logs/*.log`, `hashes/{START_SHA256,START_STAT,BLIND_FREEZE_SHA256,END_SHA256,END_STAT}.txt`, `hashes/TIMELINE.log`, `unblinded/{reproduce_with_inputs.log,check_unblinded_consistency.py,consistency.log}`, `replay/`.
