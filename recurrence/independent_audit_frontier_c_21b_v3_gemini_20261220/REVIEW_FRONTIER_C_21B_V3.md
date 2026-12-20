# INDEPENDENT BLIND HOSTILE CROSS-MODEL v3 AUDIT — FRONTIER C · 21B v3 (`frontier_c_dynamic_resonant_shielding_v3`)

- **Target Package (STRICTLY READ-ONLY):** `recurrence/frontier_c_dynamic_resonant_shielding_v3/` (Codex draft, 20 December 2026 — *How much of a resonant shield can a stellar orbit resolve?*)
- **Audit Workspace (ALL WRITES CONFINED HERE):** `recurrence/independent_audit_frontier_c_21b_v3_gemini_20261220/`
- **Predecessor Baseline Audited Against:** `recurrence/independent_audit_frontier_c_21b_v2_gemini_20261220/REVIEW_FRONTIER_C_21B_V2.md` (7 findings in v2: `0 F / 0 SG / 0 LRG / 1 FS / 6 ES`)
- **Independent Auditor:** Cross-model hostile referee (Gemini high-reasoning tier), direct line-by-line audit with zero external reviewers, zero subagents, zero web research, zero shared updates.
- **Strict Isolation & Runtime Compliance:** Zero `git` commands executed; zero writes to `/tmp` (`TMPDIR`, `TEMP`, `TMP` set inside audit directory; zero shell here-docs); single-threaded `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python3 -B` for all Python executions; all blind checks $< 0.6\text{ s}$, matrix dimension $\le 120 \ll 2000$, zero high-degree polyfits; zero edits to target or sibling files.

---

## 1. Executive Verdict & Blind vs Final Severity Counts

**FINAL AUDIT VERDICT:** **PASS — 7/7 PRIOR v2 FINDINGS CLOSED (100%, ZERO REGRESSIONS); 0 FATAL (`F`), 0 SERIOUS GAPS (`SG`), 0 LOCALIZED REPAIRABLE GAPS (`LRG`), 0 FINE SLIPS / FRAMING-SCOPE DEFECTS (`FS`), 2 MINOR EDITORIAL/STYLISTIC NOTES (`ES`); ALL 10 NUMBERED RESULTS AND SECTION 7 AUXILIARY RESULTS MATHEMATICALLY SOUND (CONDITIONAL ON EXPLICITLY STATED PROVISIONAL STELLAR INPUTS); ISOLATED REPLAY, THREE-PASS WARNING-FREE TeX BUILD, AND BYTE-IDENTICAL PDF VIA EXPLICIT `cmp` VERIFIED; ZERO RUNG 7 OVERCLAIMING; TARGET `START == END` INVARIANCE PROVED.**

| Severity Code | Definition (aligned across Phase A blind & v2 baseline) | Phase A (Blind) Count | Phase B (Final) Count | Delta |
| --- | --- | ---: | ---: | ---: |
| **F** | Fatal flaw / false theorem / irreparable broken proof | **0** | **0** | 0 |
| **SG** | Serious gap / substantial missing hypothesis or broken estimate | **0** | **0** | 0 |
| **LRG** | Localized repairable gap in a proof | **0** | **0** | 0 |
| **FS** | Fine slip (localized auxiliary formula inaccuracy, v2 taxonomy) / Framing-Scope overclaim (Phase A blind taxonomy) | **0** | **0** | 0 |
| **ES** | Editorial / stylistic polish observation with zero mathematical defect | **2** | **2** | 0 |

*(Note on `FS` taxonomy alignment: During Phase A blindness, `FS` was checked for both Framing/Scope defects and Fine Slips; upon unblinding `REVIEW_FRONTIER_C_21B_V2.md`, v2 defines `FS` specifically as Fine Slip. Zero defects occur under either definition in v3, so `FS = 0` in both Phase A and Phase B.)*

### Key Audit Highlights
1. **Complete 7/7 closure of v2 findings with zero regressions:** A full line-by-line unified diff between `v2/paper/*.tex` and `v3/paper/*.tex` confirms that v2's `FS-1` (missing homogeneous carrier shift $-l_0^{\rm per} e^{-\ii\om t}$ in the auxiliary comparison with $z_{\rm proj}(t)$ of `\cite{frame}`) and all six v2 editorial notes (`ES-1` through `ES-6`) are rigorously and surgically closed in v3 with zero unintended regressions (`exit.tex`, `floor.tex`, and `results.tex` are byte-identical to v2).
2. **Exact closure of v2 `FS-1` verified independently:** `paper/orbit.tex:409-433`, `paper/main.tex:185-188`, and `paper/consequences.tex:25-31` now split $l_t = l_t^{\rm per} - l_0^{\rm per} e^{-\ii\om t}$, explicitly obtain $z_{\rm proj}(t) = z_m(t) - \eps^2 l_0^{\rm per} e^{-\ii\om t} + O(\eps^3+\eps M+M^2)$, isolate the constant carrier modulus offset $|(1-\eps l_0^{\rm per})x_t|^2 - |x_t|^2$ (including $-2\eps^3\operatorname{Re}l_0^{\rm per}$), and prove exact cancellation in the loss from launch $(|z_{\rm proj}(0)|^2 - |z_{\rm proj}(t)|^2) - (I(0) - I(t)) = O(\eps^4 + \eps^2 M) = o(A^2)$ (and $o(\eps^4 H_0)$ for the pure star).
3. **Full mathematical stress-test passed blindly:** All 10 numbered statements (Theorems 1, 4, 9; Corollary 2; Lemmas 5, 6, 7, 8; Propositions 3, 10), all Section 7 unnumbered results (`(7.1)`–`(7.4)`, `(7.8)`–`(7.10)`, force separation, $C^1$ bounds), and all 15 entries of Companion Table 1 survived hostile line-by-line proof attacks and 7 independent single-threaded blind Python verification scripts.
4. **Two minor Phase A blind `ES` notes only:** `BLIND-ES-1` (hybrid tilde usage in Section 6 `paper/floor.tex` vs Section 4 `paper/contour.tex:3` scope) and `BLIND-ES-2` (implicit monotonicity of $\chi_0, \chi_1$ in `paper/main.tex:133` for exact $\int|\psi'| \le 4$). Both have zero impact on mathematical validity.

---

## 2. Prior Finding Closure Table (`REVIEW_FRONTIER_C_21B_V2.md` -> v3)

Every single finding from `independent_audit_frontier_c_21b_v2_gemini_20261220/REVIEW_FRONTIER_C_21B_V2.md` (all 7: `1 FS + 6 ES`) was verified directly against both the v3 TeX sources and the exact `v2 -> v3` unified diff (`unblinded/phase_b_consistency.log`).

| Prior v2 ID | Prior v2 Summary | v3 Location(s) | Independent Closure & Regression Check | Status |
| --- | --- | --- | --- | --- |
| **v2 FS-1** | Missing homogeneous term $-l_0^{\rm per} e^{-\ii\om t}$ in $l_t$ when comparing $z_m(t)$ with $z_{\rm proj}(t)$ of `\cite{frame}`; $O(\eps^3)$ single-time square difference is not negligible when $H\ll\eps^{-1}$ (`orbit.tex:404-410`, `consequences.tex:26-28`) | `paper/orbit.tex:409-433`, `paper/main.tex:185-188`, `paper/consequences.tex:25-31` | Splits $l_t = l_t^{\rm per} - l_0^{\rm per} e^{-\ii\om t}$; projects quadratic correction onto $0,\pm2\om$ as $\eps^2(l_t^{\rm per}-\ell(C_t))$; derives $z_{\rm proj}(t)=z_m(t)-\eps^2 l_0^{\rm per}e^{-\ii\om t}+O(\eps^3+\eps M+M^2)$ with exact sign; shows $|(1-\eps l_0^{\rm per})x_t|^2-|x_t|^2$ (including $-2\eps^3\operatorname{Re}l_0^{\rm per}$) cancels identically upon subtracting $t=0$, leaving loss error $O(\eps^4+\eps^2 M)=o(A^2)$ (and $o(\eps^4 H_0)$ for the pure star using $M=O(\eps^2\sqrt{1+H_0})$). `main.tex:186` explicitly notes the constant cubic offset. Also verified across all 164 rational cases in `verify/AUDIT.md` (`max |loss_diff|/eps^4 = 2.375650 <= 4`). Zero regressions. | **CLOSED** |
| **v2 ES-1** | "The full energy derivative stays strictly negative" (`main.tex:163`) was imprecise at the stellar cutoff $E=E_0$ where $F_E=0$ | `paper/main.tex:164-165` | Replaced with *"On the interior bump support $F_E$ stays strictly negative. At the stellar cutoff $F_E=0$."* Matches Lemma 5 exactly. Zero regressions. | **CLOSED** |
| **v2 ES-2** | Local symbol reuse inside Section 2 (`range.tex`): turn factor called $Q$ then $Q_1$, while $Q(u)=q(\sqrt u)$ in Section 2.4 | `paper/range.tex:358, 362, 404-419` | `Q_1` unified to `Q` ("$Q$ the same positive turn factor"); Section 2.4 renamed to $q_2(u)=q(\sqrt u)$ consistently through the recovered reverse-Abel identity (`range.tex:419`). Zero remaining occurrences of `Q_1` or `Q(u)`. Zero regressions. | **CLOSED** |
| **v2 ES-3** | Non-circular forward references from `response.tex:225-226` to Section 4 (phase Lipschitz turns) and `contour.tex:31-32` to Section 5 (bounded Hessian of $U_{C_t}$) | `paper/response.tex:220-238`, `paper/contour.tex:31-36, 90-91` | Phase Lipschitz proof for turns & period moved directly into Lemma 5 (`response.tex:220-231`), so `response.tex:238` cites "just proved" and `contour.tex:90-91` cites backward to Lemma 5. `contour.tex:31-36` derives the uniform Hessian bound of $U_{C_t}$ in place from radial Poisson, edge velocity density, and $\int|\psi'|\le 4$, explicitly noting it uses only Lemma 5 estimates. Zero regressions. | **CLOSED** |
| **v2 ES-4** | Cutoff $\chi$ not explicitly declared even (`contour.tex:34`) while symmetry was invoked on $0\le t\le 1$ | `paper/contour.tex:38` | Explicitly declares *"Take a real even smooth cutoff $\chi$ equal to one on $[-\delta,\delta]$ and zero off $[-2\delta,2\delta]$."* Zero regressions. | **CLOSED** |
| **v2 ES-5** | Silent absorption of $O(\eps^2 M^2)$ and $O(B_0 M(\eps^2+M))$ into `(5.13)`, and $C_0$-independence of Gronwall constant requiring $C(C_0)H^{-2/5}<H^{-1/4}/4$ (`orbit.tex:276-297, 348-360`) | `paper/orbit.tex:300-303, 357-360` | Explicitly states $|\br{Z,\{K_t Z, V_t^b\}}|\lesssim \eps^2 M^2$ and that both regular/field and bracket costs fit the last term of `(5.13)` since $1\le L_H^2 \ll H g^{-\rho}$; explicitly states *"The integral coefficient $C$ is independent of $C_0$. For fixed $C_0$ take $H$ large enough that the bound $C(C_0)H^{-2/5}$ on $|y_q-y|$ in \eqref{conf} is below $H^{-1/4}/4$."* Zero regressions. | **CLOSED** |
| **v2 ES-6** | Conservative bound $\lesssim A^2(h+H^{-1/4})$ in `(4.7)` (`contour.tex:66, 182`) when proof yields $\lesssim h A^2$ | `paper/contour.tex:71, 182-186` | Sharpened cleanly to $\int_{|y|\le h/H}|b|^2 \lesssim h A^2$, $0<h\le 1$, with explicit proof line accounting for the $O(L_H^2)=o(H/g)$ regular slice cost and width $2h/H$. Zero regressions. | **CLOSED** |

**Prior v2 Closure Score:** **7 / 7 CLOSED (100%), 0 REGRESSIONS.**

---

## 3. Result-by-Result Verification Table (Compiled Labels, Pages & Evidence)

*(Exact equation numbers and page numbers cross-verified from our independent 3-pass build `replay/independent_tex_build/main.aux`.)*

| # | Result / Section | Source File, Label & Compiled Page | Blind Verdict | Final Verdict | Mathematical & Computational Evidence |
| ---: | --- | --- | --- | --- | --- |
| — | **Setup, pairings, rescaling & observable** `(1.1)`–`(1.3)` | `paper/main.tex` (pp. 1–2) | **PASS** (`BLIND-ES-2`) | **PASS** (`BLIND-ES-2`) | Verified exact $4\pi$ cancellation $(U_f,V)_X = -\int f\bar V$, linear gap mode signs ($\ell(we)=1, \ell(w\bar e)=0$), mass rescaling $\kappa^2 f(\kappa x,v)$ yielding $\widetilde\Om = \kappa\Om_{\rm pre}$ and $\kappa(-\widetilde\Om_E)\widetilde\beta_0\psi(x/\kappa)$ in $-\partial_E F$. Minor ES: monotonicity implicit in "rise"/"fall" (`main.tex:133`). |
| 1 | **Theorem 1** (Loss on the evolving orbit, `(1.6)`–`(1.7)`) | `paper/results.tex` (`thm:main`, p. 3), proved in `paper/orbit.tex` (pp. 17–22) | **PASS** | **PASS** | Verified factor $2\widetilde\lambda/\widetilde N$, flux-integral $O_{C^1}(\eps^3)$ in `(5.2)` even for $\eta<\eps$, material integration `(5.9)`–`(5.12)` with $L^\infty_x L^2_v$ gain, order-$\eps$ pairing $|\br{wb,Q_t Z}|\lesssim \eps B_0 M$, launch contour shift $\|b(0)\|_2\lesssim\eps^2 L_H^2$, $C_0$-independent Gronwall closure under $\eps H\le c_0\log g$, exact periodicity in `(5.16)`, repaired $z_{\rm proj}$ loss equivalence, and static limit $\widetilde G\sim D_* g_\infty^{-2}$. Scaling ratios verified in `check_05`. Conditional on stated provisional inputs & `(1.2)`. |
| 2 | **Corollary 2** (Power widths & loss threshold, `(1.8)`–`(1.9)`) | `paper/results.tex` (`cor:powers`, p. 3), proved in `paper/consequences.tex:1-48` (pp. 25–26) | **PASS** | **PASS** | Verified $h_*=\exp(-\sqrt L)$ and fixed-$h_*$ ($\sigma=L^{-1+p}$, sharp boundary $p<1/5$ confirmed in `check_05`), superpolynomial $\eta\le H^{-1}$ plateau, passage times `(1.9)` for $0<b<1$ (including $a=b$), floor optimality $\tau_{\rm shield}\le CH_0(1+\sigma L)^2$, $b=1$ lower bound $c\eps^{-1}\log(\sigma L)$, and repaired pure-star $z_{\rm proj}$ loss transfer. Conditional on Thm 1, Thm 9, `[mat, Thm 16]`. |
| 3 | **Proposition 3** (Motion of labels, `(1.10)`) | `paper/results.tex` (`prop:labels`, p. 4), proved in `paper/consequences.tex:126-140` (p. 26) | **PASS** | **PASS** | Verified transport secant bound $|y_t-y_i|\lesssim|Z|$, Chebyshev bound `(1.10)`, strip fraction $O(\eps^4 H/(g^2 u^3))\to 0$ at $u=H^{-1}$ via $(\eps H)^4/g^2\to 0$ (`check_05`), and lab-coordinate lift for $u\gg\eps$. |
| 4 | **Theorem 4** (Range of constrained residual) | `paper/range.tex` (`thm:range`, pp. 4–9) | **PASS** | **PASS** | Verified $p_\pm(t)$ weights, forward Abel `(2.1)`–`(2.2)` (`check_02` err `2.05e-12`), $Z_c(t)$ formula (`check_02` `<1e-13`) and $C^4$ endpoint bounds, Hermite-4 multiplier `(2.6)` (`check_02` expansion err `7.35e-15`, Cauchy `d1,d2,d3=0` `<1e-8`), $\det\partial(E,J^2)/\partial(m,v_*)=-Q(a)Q(b)\ne 0$, two-round projection bootstrap to $W_\infty\in C^{1,1}$ & $\mathcal V\in C^{2,1}$ (avoiding $\partial_a^2 H_1$, $(1-|v'|^2)^{k-2}\in L^1$), $q''=O(\delta_t^{-1/2})$, $q'(0)=0$, and reverse Abel recovery (`check_02` err `4.22e-15`, adjoint err `8.38e-10`). Conditional on `[cross, Thm 6]`, `[gem, Lem 9]`, $\ker P_{00}=0$. |
| — | **Subsection 3.1** (Spectral penalty curve `(3.1)`–`(3.2)`) | `paper/response.tex:1-35` (pp. 9–10) | **PASS** | **PASS** | Verified Fredholm invertibility of $L_u$, Schur-complement positivity for indefinite $P$, exact identity $W^u-W_\infty=L_u^{-1}T^*y_*$, and $u r_u\to y_*$. Confirmed on indefinite $P$ ($\lambda_{\min}=-1.5$) in `check_04` (identity err $\le 1.0\times 10^{-13}$, $u^2 G(u)/D_* = 0.9989$ at $u=10^5$). |
| 5 | **Lemma 5** (Two different smallness estimates, `(3.3)`–`(3.6)`) | `paper/response.tex` (`lem:family`, pp. 10–12) | **PASS** | **PASS** | Verified Lane-Emden $k=1+10^{-4}$ ($R=5.355519$, $M=2.187161$), $-A''=(\Delta U+U'/r)/2$ (`1.44e-7`), turn factorization & derivatives, twist identity `(3.5)` (`2.08e-8`), velocity slice $X_j$ at turns, simplex integral $\pi/\sqrt{t_2(t_1+t_2)}$ (`check_03`), $1/2$-Hölder slice modulus yielding $d=\sigma\sqrt{h_*}$, uniform $C^{5,1/4}$ continuation, BV weight `(3.6)` + sawtooth kernel, phase Lipschitz turns cancelling $b-a$, and $C^3/W^{3,\infty}$ Hermite bootstrap on codimension-2 complement. Conditional on `[gem, Lem 8(a)]`, `[cross, mat]`. |
| 6 | **Lemma 6** (Uniform dressed field, `(3.7)`–`(3.10)`) | `paper/response.tex` (`lem:res`, pp. 13–15) | **PASS** | **PASS** | Verified scalar Cauchy `(3.8)` over 8 extreme regimes (`check_04`: $\max|\zeta|/\sigma=1.0324$), sine estimate `(S)` & `(3.10)`, $3/4$-Hölder densities & $O(\sqrt d+\sqrt{e'})$ Cauchy error, $(u+\sigma)|\xi|^{3/4}\le C\sigma h_*^{3/4}$, circular-endpoint $\gamma_{\rm loc}=1+O(d)$ via analytic continuation of $\Om_0(E,J^2)$, Neumann inversion, and `(3.7)`. |
| 7 | **Lemma 7** (Size, forcing & concentration, `(4.4)`–`(4.9)`) | `paper/contour.tex` (`lem:wave`, pp. 15–17) | **PASS** | **PASS** | Verified `(4.1)`, $u_{\rm st}$ & $U_{C_t}$ Hessian, $1/8$-Hölder orbital evaluation giving $|N_z|\lesssim g^{-1/9}\ll g^{-1/40}$, residual $O(1/t)$ decay, vector Cauchy transform, retarded inverse `(4.9)` and $\int|R_t|^2=2\pi t$ (`check_04`), leading energy `(4.5)` $=2\lambda\eps^4 t G(g)+o(A^2)$ (exact odd cancellation + $O(\eps^4\sqrt H)=o(A^2)$), `(4.8)`, and sharpened `(4.7)` $\lesssim h A^2$. |
| 8 | **Lemma 8** (Coercivity at scale of rounded core, `(5.5)`) | `paper/orbit.tex` (`lem:dual`, pp. 18–19) | **PASS** | **PASS** | Verified below-$E_{\min}(J)$ taper extension, `(5.6)`–`(5.8)`, strong convexity & polar Legendre bound including vacuum boundary (`check_07` min slack `0.000`), polar test at $q=b$ giving $m^2\gtrsim n g^{-\beta}A^2$, $M^2/m\to 0$ enforcing zero orbit means, and pure Antonov contradiction. |
| 9 | **Theorem 9** (No larger logarithmic power, `(6.1)`) | `paper/floor.tex` (`thm:floor`, pp. 22–25) | **PASS** (`BLIND-ES-1`) | **PASS** (`BLIND-ES-1`) | Verified $\eps>0, 0\le\sigma\le\sigma_*$ contradiction sequence without $g\to\infty$ or $g^2\sqrt d\to 0$, volume preservation $\det D(\Phi_{s\mathcal T(z)}(z))=1\pm 4.84\times 10^{-8}$ (`check_03`), height-segment average $L(y)$ (`check_07` max ratio `1.2114`), weak equation `(6.5)`, localized factorization $w=w_{\rm bg}(1+\sigma a_*\psi(y/\kappa))$ yielding `(6.6)`, retention of $(g+\zeta)\widetilde T^*M_{a_*}r$ avoiding $g\sqrt d$, a priori $M\lesssim\eps^2 t$ through $s_*/\eps$, and non-circular $c_1\to s_*\to H_*$. Minor ES: hybrid tilde notation (`BLIND-ES-1`). |
| 10 | **Proposition 10** (Exit in the two coordinate systems, `(7.5)`) | `paper/exit.tex` (`prop:exit`, pp. 28–30) | **PASS** | **PASS** | Verified secant $Z/\eps^2=\overline w_\eps B_\eps$, $\sigma(h_*+\eps)\le d\sqrt{h_0}+\sigma_0\eps\to 0$ even at fixed $\sigma$, uniform convergence `(7.7)` to $v_2$, decaying Laplace transform at $z=\lambda+\ii\mu$ giving nonvanishing from $G(0)>0$, sharp counts `(7.5)`, and limit $\int\min(1,|\Delta_p|/(2q))\,d\nu$. |
| — | **Section 7 unnumbered results & Companion Check (Table 1)** | `paper/consequences.tex` (pp. 26–28, 31–34) | **PASS** | **PASS** | Verified bounce passage `(7.1)` & growing-$S_\eps$ passage, autonomous pure feedback `(7.2)` (conditional on `[work, Cor 5, Thm 6]`), rigid-motion-invariant $c\eps$ force gap, bounded-$g$ asymptotic `(7.3)`, strong $L^2$ displacement limit `(7.4)` with exact sign/factor $-2\lambda_0$, slope test `(7.8)`–`(7.9)` (`check_07` & split `check_05`), fine-width overlap, averaged band exit `(7.10)` (`check_05` err $\le 3.43\times 10^{-5}$, exact zero at $2\pi$), frozen pendulum scales, interior $C^1$ lower bound $\|f(0)-f_0\|_{C^1}\ge c'\sigma$, Rung 7 openness, and all 15 entries of Table 1 (`check_01` max diff `4.97e-7`). |

---

## 4. Phase A Blind Findings (Unchanged in Phase B: 2 Minor `ES` Only)

Zero `F`, zero `SG`, zero `LRG`, and zero `FS` findings were identified either blindly or upon unblinding. The two minor editorial/stylistic observations recorded in frozen `blind/BLIND_VERDICTS.md` remain unchanged:

1. **`BLIND-ES-1` (ES — Editorial/Stylistic, `paper/floor.tex` hybrid tilde convention):**
   Section 4 (`paper/contour.tex:3`) states *"In this and the next section omit tildes on the launched star,"* scoping to Sections 4 and 5 (`contour.tex`, `orbit.tex`). Section 6 (`paper/floor.tex:49, 58–59, 142, 149, 168–174`) resumes tildes on $\widetilde A_z, \widetilde c_z, \widetilde T, \widetilde b_*, \widetilde\beta_0$ while retaining untilded launched symbols ($\lambda, \Om, \Om_E, y, w, w_{\rm bg}, B, U_C, d_t, S, h, N$), mixing both inside $a_* = \kappa(-\Om_E)\widetilde\beta_0/w_{\rm bg}$ (`floor.tex:58`). Every symbol is locally clarified in prose, so there is zero mathematical ambiguity; stating the Section 6 hybrid convention at the start of Section 6 (or tilding $\widetilde\Om_E, \widetilde w_{\rm bg}$) would polish presentation.
2. **`BLIND-ES-2` (ES — Editorial/Stylistic, `paper/main.tex:133` implicit monotonicity of $\chi_0, \chi_1$):**
   `paper/main.tex:133` writes *"The fixed even smooth cutoffs rise from zero to one between absolute arguments 1 and 2, and fall from one to zero between $1/2$ and 1, respectively,"* and later proofs (`response.tex:123, 226`, `contour.tex:32`) cite the exact bound $\int|\psi'|\le 4$. Under monotone cutoffs (implied by "rise"/"fall") and $4\eta\le h_*$, $\int|\psi'|=4$ identically (`check_04`: `4.000000`). Adding "monotonically" in `main.tex:133` makes the constant `4` indisputable (though any fixed smooth cutoffs still yield $\int|\psi'|\le C$ with zero effect on any theorem).

---

## 5. Phase A Blind Freeze & Independent Python Check Evidence

Prior to reading any non-TeX file or `REVIEW_FRONTIER_C_21B_V2.md`, `blind/BLIND_VERDICTS.md` and all 7 independent single-threaded blind Python check scripts and outputs (15 files total) were frozen at **`2026-12-20T22:32:33Z`** in `hashes/BLIND_FREEZE_SHA256.txt`:

- `SHA256(hashes/BLIND_FREEZE_SHA256.txt)` = `6e309e13cefc1b1f513e3a41eaaf997a10c617f2a68ad4db82d6bf218a981220`
- `SHA256(blind/BLIND_VERDICTS.md)` = `215f5e1a967a10c384df2432dc76934df33675000fd7390c25f3f773fdae2a74`
- Post-Phase-B integrity re-check: **`BLIND_FREEZE_VERIFIED=15/15_OK`** (zero modifications after freeze).

| Blind Check Script (all `<0.6s`, `python3 -B`, 1-thread) | Script SHA-256 (prefix) | Output SHA-256 (prefix) | Runtime | Outcome & Key Metrics |
| --- | --- | --- | ---: | --- |
| `checks/check_01_companion_rank1.py` | `7d41ee8eb8b5` | `03ca7d5caf36` | 0.37s | **PASS** — All 15/15 entries of Table 1 reproduced (`max diff = 4.97e-7`); `|Im-En| <= 2.25e-6`; `dt=1/32` refinement verified. |
| `checks/check_02_abel_and_hermite.py` | `eb447b7ca744` | `46e14233d336` | 0.57s | **PASS** — Forward Abel `(2.1)` vs `(2.2)` err `2.05e-12`; $Z_c$ `<1e-13`; reverse Abel `4.22e-15`; adjoint `8.38e-10`; Hermite `(2.6)` expansion `7.35e-15` & Cauchy `d1,d2,d3=0`. |
| `checks/check_03_turn_geometry_and_lane_emden.py` | `70c3e7c2f226` | `e02343e625a5` | 0.05s | **PASS** — Lane-Emden $k=1+10^{-4}$ (`R=5.355519`, `M=2.187161`); `-A''` err `1.44e-7`; `(3.5)` twist err `2.08e-8`; `X_j` & simplex exact; `det D(Phi_{sT}) = 0.9999999516`. |
| `checks/check_04_scalar_cauchy_and_contour.py` | `364b5439c428` | `c9d59337ed59` | 0.09s | **PASS** — `TV(psi)=4.000000`, `int psi'=2.55e-15`; scalar Cauchy `(3.8)` `max |zeta|/sigma = 1.0324`; `(4.9)` & `2*pi*t` exact; indefinite-$P$ `(3.1)`–`(3.2)` `id_err <= 1e-13`, `u^2 G(u)/D_* = 0.998928` at `u=1e5`. |
| `checks/check_05_exponents_regimes_and_exit.py` | `4a5a09ef5e57` | `a5cb046a2097` | 0.05s | **PASS** — Sharp $p<1/5$ boundary; all asymptotic log-space scaling ratios & slope-split identities verified; band-exit `(7.10)` err `<= 3.43e-5`, exact `0` at `s=2*pi`. |
| `checks/check_06_tex_consistency.py` | `b6dd41521ad0` | `8afca2bb01d6` | 0.01s | **PASS** — 88 labels (0 dupes), 240 refs (0 missing), 6 bibitems / 42 cites (0 missing, 0 unused), 0 unincluded `.tex` files. |
| `checks/check_07_polar_floor_slope.py` | `7d528e4b7466` | `8db37eae1e8d` | 0.01s | **PASS** — Polar strong convexity min slack `0.000` (incl. edge $Z_q=-F$); floor segment average `max(avg/L_base) = 1.2114`; slope test `(7.8)` leading log + $O(1)$ remainder. |

---

## 6. Phase B Isolated Replay, TeX/PDF `cmp`, & Contract Scope Evidence

All replay work ran strictly inside the isolated mirror `replay/` containing a full copy of `frontier_c_dynamic_resonant_shielding_v3/` and all 24 sibling inputs at their exact relative paths (`unblinded/setup_isolated_replay.py`).

| Verification Item | Result | Exact Evidence & Logs |
| --- | --- | --- |
| `sh verify/reproduce.sh --with-inputs` (isolated `replay/`) | **PASS (exit 0)** | `unblinded/reproduce_with_inputs.log`: `22 package entries, 21 receipt hashes, 24 inputs verified`, `PASS two fresh serial builds match the archived PDF`. |
| Package, receipt, input & provenance manifests | **PASS** | `unblinded/phase_b_consistency.log`: 22/22 `PACKAGE.sha256` entries, 21/21 `milestone.json` evidence hashes, 24/24 read-only sibling `verify/INPUTS.sha256` hashes (checked directly against read-only originals), and 4/4 `verify/AUDIT.md` provenance hashes (`v2/PACKAGE.sha256`, `v2/verify/AUDIT.md`, `REVIEW_FRONTIER_C_21B_V2.md`, `v3/paper/main.pdf`) all exact. |
| Diagnostics & paired failing controls | **PASS** | `diagnostics/exact.py`: `250 rational checks, 163 paired failing controls rejected` (byte-identical to `exact.log`). `diagnostics/numerical.py`: `41 checks, 34 paired failing controls rejected` (byte-identical to `numerical.log`), all 5 Table 1 rows match `paper/consequences.tex`. |
| Independent 3-pass `pdflatex` (`replay/independent_tex_build/`) | **PASS** | `SOURCE_DATE_EPOCH=1797681600`, `FORCE_SOURCE_DATE=1`, `LC_ALL=C`, `TZ=UTC`; `cmp pass2.aux pass3.aux` -> **`AUX_CMP_PASS2_PASS3=OK`**; **`TEX_FINAL_WARNING_COUNT= 0`** (zero warnings, bad boxes, missing characters, or undefined refs); 34 pages; 88 labels; 10 numbered statements; `pdffonts` Type 3 count = `0` (`unblinded/pdffonts.log`). |
| Explicit `cmp` byte-identical PDF verification | **PASS (exit 0)** | `cmp independent_tex_build/main.pdf replay/.../paper/main.pdf` -> **`PDF_CMP_VS_COPY=OK`**; `cmp independent_tex_build/main.pdf frontier_c_dynamic_resonant_shielding_v3/paper/main.pdf` -> **`PDF_CMP_VS_ORIGINAL=OK`**; both SHA-256 = `84d0a1d1c5de735ea69ffc31588da3624dd650a53607eed3e983bf53bea7f87c`. |
| Documentation links & coordinate check | **PASS** | 17/17 TeX line links in `verify/AUDIT.md` hit exact lines (`unblinded/phase_b_consistency.log`); 13/13 PDF page links in `STATUS.md` (9) and `HANDOFF.md` (4) match compiled `main.aux` and 34-page PDF (`unblinded/pdf_pages_and_aux.log`); 164/164 rational cases of the `AUDIT.md` coordinate check confirmed (`max |loss_diff|/eps^4 = 2.375650 <= 4`). |
| Contract scope & Rung 7 discipline | **PASS (ZERO OVERCLAIMING)** | Exact verbatim `CONTRACT.md` line 3 appears once each in `STATUS.md`, `HANDOFF.md`, and `paper/consequences.tex`. `paper/main.tex` abstract, `paper/consequences.tex:377-385`, `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md`, and `milestone.json` (`unfiled: true`, `review.status: "pending"`, `base_revision: 0`, no publication queue flag) all explicitly state **Rung 7 remains OPEN**, fixed-fraction lifetime remains open, provisional stellar inputs are uncertified, and diagnostics supply zero proof inputs. |

---

## 7. UTC Timeline (`logs/TIMELINE_UTC.log`)

| UTC Timestamp | Event |
| --- | --- |
| `2026-12-20T22:05:49Z` | `AUDIT_START` — Audit directory initialized; `TMPDIR` confined inside audit directory. |
| `2026-12-20T22:05:49Z` | `START_HASH_AND_STATS_PINNED` — Blindly pinned SHA-256 (`hashes/START_SHA256.txt`) and file stats (`hashes/START_STATS.txt`) of all 23 target files; listed ONLY `paper/*.tex` (9 files). |
| `2026-12-20T22:05Z–22:28Z` | Phase A strict blind line-by-line hostile reading & mathematical attack of all 9 `paper/*.tex` files (2,707 total lines). |
| `2026-12-20T22:28:31Z` | `PHASE_A_TEX_READ_COMPLETE_STARTING_BLIND_CHECKS` — Launched fresh independent blind Python checks. |
| `2026-12-20T22:31:18Z` | `PHASE_A_ALL_7_BLIND_CHECKS_PASSED` — All 7 independent blind Python checks passed (`<0.6s` each, single-threaded). |
| `2026-12-20T22:32:33Z` | `PHASE_A_BLIND_FREEZE_LOCKED` — Wrote `blind/BLIND_VERDICTS.md` and froze all 15 Phase A blind artifacts in `hashes/BLIND_FREEZE_SHA256.txt`. |
| `2026-12-20T22:32:42Z` | `PHASE_B_UNBLINDING_START` — Unblinded non-TeX target files, `REVIEW_FRONTIER_C_21B_V2.md`, `CONTRACT.md`, and v2->v3 diffs. |
| `2026-12-20T22:34:24Z` | `REPLAY_START` — Staged isolated mirror of v3 and all 24 sibling inputs under `replay/`. |
| `2026-12-20T22:34:32Z` | `REPRODUCE_WITH_INPUTS_PASSED` — `sh verify/reproduce.sh --with-inputs` exited 0 inside isolated copy. |
| `2026-12-20T22:36:31Z` | `INDEPENDENT_3PASS_TEX_AND_CMP_PASSED` — Independent 3-pass `pdflatex` (0 warnings, `AUX_CMP_PASS2_PASS3=OK`, `PDF_CMP_VS_COPY=OK`, `PDF_CMP_VS_ORIGINAL=OK`, 0 Type 3 fonts, all page/aux/coordinate checks passed). |
| `2026-12-20T22:36:52Z` | `END_HASH_AND_STATS_PINNED` & `INVARIANCE_AND_FREEZE_VERIFIED` — Pinned END SHA-256 and stats of all 23 original target files, proved `START == END`, and re-verified 15/15 Phase A freeze hashes. |

---

## 8. Target File Invariance Proof (`START == END`)

All 23 files in `recurrence/frontier_c_dynamic_resonant_shielding_v3/` were hashed (SHA-256) and `lstat`-pinned (`size`, `mtime_ns`, `mtime`, `mode`, `type`) before any audit reads (`22:05:49Z`) and after all Phase A and Phase B operations (`22:36:52Z`):

- **`diff -u hashes/START_SHA256.txt hashes/END_SHA256.txt`:** **EMPTY (exit 0)**
- **`cmp hashes/START_SHA256.txt hashes/END_SHA256.txt`:** **BYTE-IDENTICAL (exit 0)**
  - `SHA256(hashes/START_SHA256.txt)` = `0085e9357001268bc1ca61b675600133441da0aac8db4ea7148b9045649d30ee`
  - `SHA256(hashes/END_SHA256.txt)  ` = `0085e9357001268bc1ca61b675600133441da0aac8db4ea7148b9045649d30ee`
- **`diff -u hashes/START_STATS.txt hashes/END_STATS.txt`:** **EMPTY (exit 0)**
- **`cmp hashes/START_STATS.txt hashes/END_STATS.txt`:** **BYTE-IDENTICAL (exit 0)**
  - `SHA256(hashes/START_STATS.txt)` = `a2ea2fd479efafd9409f25284bef7702746e4a6b731963c46ffb000672de7d80`
  - `SHA256(hashes/END_STATS.txt)  ` = `a2ea2fd479efafd9409f25284bef7702746e4a6b731963c46ffb000672de7d80`
- **Target edits performed:** **NONE (0 files modified, created, or touched outside `independent_audit_frontier_c_21b_v3_gemini_20261220/`).**

**Audit complete and parked.**
