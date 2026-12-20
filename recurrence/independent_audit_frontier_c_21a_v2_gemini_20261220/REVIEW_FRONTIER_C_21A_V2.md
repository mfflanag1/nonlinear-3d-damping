# Independent Blind Hostile Closure Audit: Frontier C · `21A v2`

- **Target package (STRICTLY READ-ONLY):** `recurrence/frontier_c_exact_timeperiodic_two_shell_3d_v2/` (Codex, Frontier C · `21A v2` — *A rotating quadrupole and a stationary shell in stellar dynamics*, 20 December 2026)
- **Prior baseline compared (STRICTLY READ-ONLY):** `recurrence/frontier_c_exact_timeperiodic_two_shell_3d/` (`21A v1`) and `recurrence/independent_audit_frontier_c_21a_periodic_3d_gemini_20261219/REVIEW_FRONTIER_C_21A_PERIODIC_3D.md` (`0 F / 0 SG / 0 LRG / 4 FS / 8 ES`)
- **Independent auditor:** 3rd independent model family (Gemini, strict two-phase blind-then-unblinded hostile audit: full manual line-by-line verification + 2 parallel blind read-only TeX audit subagents + 3 fresh single-threaded blind Python symbolic/numerical verification scripts + isolated replay)
- **Audit workspace:** `recurrence/independent_audit_frontier_c_21a_v2_gemini_20261220/`
- **Overall Verdict:** **PASS — ALL 4 v1 FS + 8 v1 ES CLEANLY CLOSED (12/12, ZERO REGRESSIONS); 1 PRE-EXISTING v1-INHERITED 1-WORD FS CAUGHT BLINDLY (`0 F / 0 SG / 0 LRG / 1 FS / 8 ES`; REPRODUCIBLE, ZERO RUNG 7 OVERCLAIMING)**

---

## 1. Executive Summary & Explicit Severity Counts (Blind vs Final)

Rubric definitions (identical to v1 audit and frozen in `blind/BLIND_VERDICTS.md` prior to unblinding):
- **F (Fatal / False):** False theorem/claim or irrecoverable proof breakdown.
- **SG (Serious Gap):** Substantive logical gap or missing hypothesis requiring significant proof rework or restricting the claimed result.
- **LRG (Local Repairable Gap):** Localized technical proof gap requiring a substantive local repair to complete the argument.
- **FS (Formal / Technical Slip):** Localized misstatement of a proof detail, derivative count, quantifier, or implicit hypothesis/regularity specification where the theorem statement and underlying proof mechanism remain valid.
- **ES (Editorial / Stylistic):** Purely expository, notational, or phrasing polish with zero mathematical defect.

| Severity Code | Blind Count (Frozen) | Final Count (Unblinded) | Blind → Final Diff | Items |
| --- | ---: | ---: | ---: | --- |
| **F** (Fatal / False) | **0** | **0** | `0` | None |
| **SG** (Serious Gap) | **0** | **0** | `0` | None |
| **LRG** (Local Repairable Gap) | **0** | **0** | `0` | None |
| **FS** (Formal / Technical Slip) | **1** | **1** | `0` | **FS-1** (`paper/main.tex` L106–107, pre-existing from v1, untouched in v2: *"field regularity of Theorem~\ref{cross}"* omits *"$W_\delta$ even in $x$"*) |
| **ES** (Editorial / Stylistic) | **8** | **8** | `0` | **ES-1** through **ES-8** (Section 4) |

### Key Closure Conclusions
1. **12/12 v1 Closure with Zero Regressions:** Every single one of the **4 FS** and **8 ES** identified in the v1 Gemini audit (`REVIEW_FRONTIER_C_21A_PERIODIC_3D.md`) is **100% cleanly closed** in `21A v2`, verified line-by-line via read-only `diff -ru` (`logs/diff_v1_v2_paper.txt`, `logs/diff_v1_v2_verify.txt`, `logs/diff_v1_v2_diagnostics.txt`) and independent mathematical re-derivation. Zero regressions were introduced anywhere in the 7 `.tex` files, 4 diagnostics, or verification harness.
2. **One Pre-Existing (v1-Inherited) 1-Word Formal Slip Caught Blindly (`FS-1`):** During strictly blind Phase A review, we caught a genuine, untouched v1-inherited 1-word slip in `paper/main.tex` L106–107 (Theorem 1 `\ref{main}`): the second paragraph invokes *"the field regularity of Theorem~\ref{cross}"*, whereas Theorem 5 (`crossing.tex` L26–31) explicitly assumes both regularity/convergence bounds **and** the spatial parity hypothesis **"$W_\delta$ even in $x$"** (used in `crossing.tex` L12, L130, L143). Contrast with Corollary 7 (`crossing.tex` L243), which accurately says *"with the field hypotheses of Theorem~\ref{cross}"*. Changing one word in `main.tex` L107 (*"field regularity"* $\to$ *"field hypotheses"*) closes this completely and would yield a spotless **`0 F / 0 SG / 0 LRG / 0 FS`** release!
3. **Complete Reproducibility & Zero Rung 7 Overclaiming:** Isolated offline replay of `sh verify/reproduce.sh --with-inputs` exited `0`, confirming all 25 closed payload hashes, 24 receipt hashes, 22 sibling input hashes (including the 3 new v1 provenance pins), verbatim Contract Line 3, all 4 diagnostics / 35 positive checks / 35 rejected controls, 0 final TeX warnings across two fresh 21-page 3-pass builds, and a byte-identical PDF (`cmp` exit `0`, SHA-256 `26724e88cc135edfc2a0d4850041d22eae7deb372f2d8921fb2327002a4cdec2`). Every manuscript, status, handoff, audit, and receipt file explicitly affirms **"Rung 7 remains open"** with `"unfiled": true` and `"review": {"status": "pending"}`.

---

## 2. Full Result-by-Result & Equation-by-Equation Verification Table

All **14 numbered results** and all **35 labeled equations** (`1.1`–`1.4`, `2.1`–`2.4`, `3.1`–`3.3`, `4.1`–`4.11`, `5.1`–`5.7`, `6.1`–`6.6`) were independently verified from scratch during Phase A (strictly blind) and re-checked in Phase B.

| # | Statement / Label | Labeled Equations Verified | Source File(s) | Blind Verdict | Final Verdict | Independent Audit Verification Summary |
|---:|---|---|---|---|---|---|
| 1 | **Theorem 1** (`\ref{main}`): Periodic profiles & sharp $O(\delta^3)$ residual | `(1.1)` `\eqref{vp}`, `(1.2)` `\eqref{target}`, `(1.3)` `\eqref{profile}`, `(1.4)` `\eqref{regular}`, `(5.5)` `\eqref{ansatz}`, `(5.6)` `\eqref{IFT}`, `(5.7)` `\eqref{IFTjet}` | `main.tex`, `profiles.tex` | **PASS (1 FS, 1 ES)** | **PASS (1 FS, 1 ES)** | Ansatz `\eqref{ansatz}`, exact completed-square core density $\chi C_k(e_c-U+\frac12\delta^2|e_3\times x|^2)_+^{k+3/2}\in C^{2,\lambda}$ ($0<\lambda<\min(1,k-1/2)$), IFT `\eqref{IFT}` & jet `\eqref{IFTjet}`, Schauder bootstrap ($W_\delta, x\times\nabla W_\delta, \partial_\tau W_\delta \in C^{3,\lambda}$; $\partial_\tau^2 W_\delta \in C^{2,\lambda}$ via $F_{UU}\in C^{0,\lambda}$), star-shaped connected $\{H<e_b\}$, zero moments, $\|f-f_*\|_{C^1}\le C\delta^{\min(1,k-1)}$, $\|\RR\|_\infty\asymp\delta^3$, force norm $(8\pi/15)|S|_F^2\int(r^2|g'|^2+6g^2)\,dr$, and translation+rotation window separation all verified. **FS-1** at `main.tex` L106–107 (*"field regularity"* omits *"$W_\delta$ even in $x$"*). |
| 2 | **Lemma 2** (`\ref{range}`): Apsidal range $[1/2,\Lambda_*]$, $\Lambda_*<1$ | `(2.1)` `\eqref{volume}`, `(2.2)` `\eqref{detuning}`, `(2.3)` `\eqref{advance}`, `(2.4)` `\eqref{rows}` | `frequency.tex` | **PASS** | **PASS** | $\mathcal B''>0$, $-\mathcal B'''>0$ on $[0,R_*^2]$ (edge integral term), divided-difference $K(y)=\mathcal B[a_-,a_+,y]$, turn Jacobian $(a_--a_+)\partial_{a_-}(2E)\partial_{a_+}(2E)$ (symbolic diff `0`) & diagonal Jacobian $-\frac12(\mathcal B''(m))^2\ne 0$, Binet/Wronskian bound $\Lambda_*<1$, and Lane–Emden $k=2$ orbit ODE test (`P` err `1.40e-11`, `Delta` err `4.66e-13`) verified. |
| 3 | **Theorem 3** (`\ref{fgr}`): Retarded linear work $C_v\delta^5$ & torque | `(3.1)` `\eqref{power}`, `(3.2)` `\eqref{law}` | `work.tex` | **PASS (1 ES)** | **PASS (1 ES)** | Retarded response sign, phase volume $8\pi^2JP$, inclination factor $((1+\omega_3)/2)^4$ with mean $1/5$ (symbolic), prefactors $4\pi^3/5$ and $8\pi^3/5$, $\mathcal T_3=2\mathcal P/\nu$, strip estimate ($\le 4\eps\|v\|_\infty$) for uniform $A_2\to A_0$, Abel formula factor $\sqrt2$ (err `3.95e-11`), and direct numerical convergence `(3.1)/(3.2) -> 0.999948` at $\delta=5\times 10^{-4}$ verified. |
| 4 | **Proposition 4** (`\ref{jacobi}`): Two costs of cancellation & Lipschitz bound | `(3.3)` `\eqref{K}` | `work.tex` | **PASS (1 ES)** | **PASS (1 ES)** | Action-angle node vector $m=(-1,2,2)$, $\|m\|_2=3$, $m\cdot\nabla_I\ph(E)=-2\delta p(E)$ ($2\delta p/3$ along $m/3$), $m\cdot\nabla_I\ph(E-\delta L_3)=0$, Jacobi identity `\eqref{K}` sign, empty collar cutoff, and Cartesian Lipschitz bound $\|\nabla_u(f-f_*)\|_{L^\infty_{\tau,z}}\ge c\delta$ (using $\{g,A\}=-\nabla_u g\cdot\nabla_x A$) verified. |
| 5 | **Theorem 5** (`\ref{cross}`): Transverse second difference & gradient cost | `(4.1)` `\eqref{tangent}`, `(4.2)` `\eqref{curvature}`, `(4.3)` `\eqref{cost}`, `(4.4)` `\eqref{chart}`, `(4.5)` `\eqref{mu}`, `(4.6)` `\eqref{expansion}`, `(4.7)` `\eqref{first}`, `(4.8)` `\eqref{small}`, `(4.9)` `\eqref{kill}`, `(4.10)` `\eqref{variance}` | `crossing.tex` | **PASS** | **PASS** | $P,\Gamma\in C^\infty(E,J^2)$ across $R_*$ (singular integral $\frac2J\arccos(J/\sqrt A)$ exact), $C^3$ chart through $J=0$ ($-\nabla U_*\in C^{3,1/2+}$), parity of $L_k$, $\int Z_*=0$, flux $+\gamma_0\operatorname{div}_{S^2}h$ verified numerically (`err = 6.04e-8`), patched derivative count in L173–196 verified exact term-by-term against hypotheses on $(W_\delta,\mathcal T,\partial W_\delta)$, and IBP sign/constant $-\frac12$ in `\eqref{variance}` verified. |
| 6 | **Corollary 6** (`\ref{tilt}`): Variance test for the two screened fields | `(4.11)` `\eqref{cov}` | `crossing.tex` | **PASS** | **PASS** | Symbolic $\operatorname{tr}(S_\tau B)=\cos(2\tau)$, $\int(n^t S_\tau n)(n^t B n)\,d\sigma=\frac{2}{15}\cos(2\tau)$, cross-term $\frac{4}{15}\alpha\beta_2\cos(2\tau)$, and real-analytic continuation + moment/Weierstrass nonvanishing of $\alpha,\beta_2$ verified. |
| 7 | **Corollary 7** (`\ref{launch}`): Launch propagation & gradient growth | — | `crossing.tex` | **PASS (1 ES)** | **PASS (1 ES)** | Exact $O(\delta J)$ cancellation in $LI_1$ verified analytically and on 3D crossing trajectories (`|L I_1|/delta^2 -> 0.2066` constant across $\delta\in[4\times 10^{-5}, 10^{-2}]$ while `|L I_raw| ~ 0.0082 delta^(3/2)`). Gronwall continuation and $O(\delta)$ energy drift verified. |
| 8 | **Lemma 8** (`\ref{poisson}`): Even Poisson inversion at fixed mass | `(5.1)` `\eqref{jac}` | `profiles.tex` | **PASS (1 ES)** | **PASS (1 ES)** | Quadratic form identity verified symbolically (`diff = 0`), $\ell\ge 2$ positivity, radial test $d_0$ (uniform across all centered balls containing the star) + outer-edge ODE uniqueness, and Fredholm alternative verified. |
| 9 | **Lemma 9** (`\ref{sources}`): Screened interior & exterior sources | `(5.2)` `\eqref{dressed}` | `profiles.tex` | **PASS** | **PASS** | Great-circle factor $-1/2$ (symbolic); Green kernel $K_2$ Wronskian `-1.0000000001` & 3-torus strict $K_{33}<u_3^* w_3^*$ (numerical); exterior Laplacian $s\Delta\Psi$ (6 terms, symbolic `diff = 0`); transfer identities (`err ~ 1e-12`); patch $d$-range & degree-2 integral $-\sqrt d + \frac43 d^{3/2}-\cdots$ with $I^{(4)}(d)=\frac{15}{16}d^{-7/2}+\cdots>0$ verified symbolically and via 3 independent numerical integrations (8-digit match). |
| 10 | **Lemma 10** (`\ref{fast}`): One exact homological equation | `(5.3)` `\eqref{radial}`, `(5.4)` `\eqref{hom}` | `profiles.tex` | **PASS** | **PASS** | $\partial_\tau G_\tau=-\{G_\tau,L_3\}$, commutation of $\{G_\tau,\cdot\}$ with $\Pi$, vanishing averaged bracket, $q\in\{0,\pm 2\}$ nonresonant divisors ($2\rho_a\in(1,2\Lambda_*)$), and $(x,u)\mapsto(-x,-u)$ invariance verified. |
| 11 | **Theorem 11** (`\ref{scatter}`): Exterior trace obstruction | `(6.1)` `\eqref{literalU}`, `(6.2)` `\eqref{pass}`, `(6.3)` `\eqref{passode}`, `(6.4)` `\eqref{scattercoeff}` | `scattering.tex` | **PASS** | **PASS** | Meridional plane invariance, `\eqref{passode}` signs, holomorphic contraction via $l=\ell/r^2$, reflection $x_1\mapsto-x_1$ + time-reversal symmetry $|E_-(E_0,\theta_0)-E_+(E_0,-\theta_0)|=0.00$, slope factor $+4$ in `\eqref{scattercoeff}` (`rel_err = 1.90e-4` at $\delta=10^{-4}$), spherical-mean bound $U_b(r)\ge U_b(b_0)-O(\delta)$, and $\Delta\Psi=0\implies\Psi=0$ verified. |
| 12 | **Proposition 12** (`\ref{even}`): Radial reversal obstruction | — | `scattering.tex` | **PASS (1 ES)** | **PASS (1 ES)** | Sheet PDE signs, simultaneous nonvanishing of $v''+3v'/r$ and $v''+2v'/r-6v/r^2$, $\partial_\tau Q_\tau=-e_3\cdot T_\tau$ (symbolic `diff = 0`), spanning det `16*L1*L2*L3*(L1^2+L2^2)^3`, patched Rademacher+Fubini a.e.-$t$ translation $y=u-\delta e_3\times x$, $|F_H|\le C/|y|\in L^1_{\rm loc}(\R^3)$, and $d_\theta Q_\tau \wedge d_\theta(\theta_3^2)\ne 0$ verified. |
| 13 | **Theorem 13** (`\ref{stream}`): Necessary radial streaming ($\|f^-\|_{L^1}\asymp\delta^2$) | `(6.5)` `\eqref{odd}`, `(6.6)` `\eqref{sheet}` | `scattering.tex` | **PASS** | **PASS** | Rotating-frame sheet equation `\eqref{sheet}` verified numerically on BOTH $u_r>0$ and $u_r<0$ sheets (`err ~ 3e-10`), patched $C^1_{\tau,x}$ & local Lipschitz $(z,\tau)$ hypotheses suffice with zero second derivatives of $Z_\delta$, circle-coordinate divergence cancellation for octant constancy verified, octant integral of $Q_0(\omega)=0$ (symbolic), and Poisson contradiction + Theorem 1 sharp rate $\|f^-\|_{L^1}\asymp\delta^2$ verified. |
| 14 | **Proposition 14** (`\ref{edge}`): 3D fixed-cutoff $C^{m,k-m}$ rigidity | — | `limits.tex` | **PASS (1 ES)** | **PASS (1 ES)** | Regularity of $\Sigma=\{E=e_c\}$ ($U_*\in C^{m+3}$), $0<\lambda<\alpha$ flow $C^{m+1}$ regularity, chain rule for both $\alpha<1$ and $\alpha=1$ ($k=2,3$) via weak chain rule & null-set preservation, patched "nondegenerate time interval" allowing characteristic differentiation, and $u\cdot(\nabla U_*-\nabla U)=0\implies\nabla U=\nabla U_*$ on $0<r<R_*$ verified. |

---

## 3. Complete v1 → v2 Closure Verification Table (All 4 FS + 8 ES)

Every patch from `REVIEW_FRONTIER_C_21A_PERIODIC_3D.md` was verified against the exact read-only `diff -ru` (`logs/diff_v1_v2_paper.txt`) between `frontier_c_exact_timeperiodic_two_shell_3d` (v1) and `frontier_c_exact_timeperiodic_two_shell_3d_v2` (v2):

| v1 ID | v1 Issue Summary | Exact v2 Diff Location & Patch | Closure Status | Regressions |
|---|---|---|---|---|
| **v1-FS-1** | `crossing.tex` L211–215: informal derivative count understated unaveraged torque $D_x(x\times\nabla W_\delta)$ in $L_1\chi_1$ and $L_2\chi_0$ | `crossing.tex` L173–196 (diff @@ -211,12 +211,22 @@): replaced with explicit derivative count tracking $\mathcal T=x\times\nabla W_\delta$, $D_x\mathcal T$, $\nabla_n^2 A$, $L_2 Y$, $D_x^2\mathcal T$, $D_x^3 W_\delta$, $\partial D_x\mathcal T$, $\partial D_x^2 W_\delta$, and $\partial\chi_0$, matching Theorem 5's hypotheses exactly. | **CLOSED** | None |
| **v1-FS-2** | `scattering.tex` L224–230: Theorem 13 omitted explicit $C^1_{\tau,x}$ field convergence and local Lipschitz regularity in $(z,\tau)$ | `scattering.tex` L218–221 & L242–243: explicitly states *"locally Lipschitz in phase space and slow time $(z,\tau)$"*, *"in $C^1_{\tau,x}$"*, and *"in local $C^1_{\tau,x}$. In particular $\partial_\tau Z_\delta\to 0$ locally uniformly."* | **CLOSED** | None |
| **v1-FS-3** | `scattering.tex` L184: Prop 12 wrote *"At fixed $t$"* instead of generic a.e. fixed $t$ for locally Lipschitz $f$ | `scattering.tex` L182–184: explicitly writes *"By Rademacher's theorem and Fubini the preceding relations hold almost everywhere in phase space for almost every fixed $t$. At any such time make the velocity translation..."* | **CLOSED** | None |
| **v1-FS-4** | `profiles.tex` L270: Proof of Thm 1 wrote *"bounded second derivatives of $F$"* instead of $C^{0,\lambda}$ regularity of $F_{UU}$ from $F\in C^{2,\lambda}$ | `profiles.tex` L276–284: explicitly splits Newton convolution to $C^{1,\lambda}$ first, then states *"In particular $F_{UU}(\partial_\tau U)^2/\delta$ uses the $C^{0,\lambda}$ regularity of $F_{UU}$ from $F\in C^{2,\lambda}$, and the same estimate applies to the mixed and scalar terms."* | **CLOSED** | None |
| **v1-ES-1** | `main.tex` L51–53: omitted spatial evenness of $\Psi$ from Section 1 list | `main.tex` L98: added *"even in $x$"* to static $\Psi$. | **CLOSED** | None |
| **v1-ES-2** | `frequency.tex` L9–12: smooth frame $a'(\omega)\perp\omega$ only local off poles | `frequency.tex` L9–12: added local smooth frames off two poles + frame-change translation invariance. | **CLOSED** | None |
| **v1-ES-3** | `frequency.tex` L136–137: *"supported only on labels avoiding..."* imprecise for closed support | `frequency.tex` L140: changed to *"vanishing on all these resonant rows is zero by density."* | **CLOSED** | None |
| **v1-ES-4** | `work.tex` L84–86: uniform $A_2\to A_0$ needed explicit center-passage strip excision | `work.tex` L76–84 & L98: explicitly excised $|s-1/2|<\eps$, bounded strip error by $4\eps\|v\|_\infty$, referenced *"by the strip estimate"*. | **CLOSED** | None |
| **v1-ES-5** | `work.tex` L93–96, L103, L157–159: distinguish integer $m=(-1,2,2)$ vs unit $m/3$ and clarify $L^\infty_{\tau,z}$ norm | `work.tex` L105–116 & L175–176: explicitly distinguishes $2p(E)\delta$ for $m=(-1,2,2)$ and $2p(E)\delta/3$ along $m/3$, and specifies $L^\infty_{\tau,z}$ / essential supremum over phase space and a slow period. | **CLOSED** | None |
| **v1-ES-6** | `crossing.tex` L227: Eq. `(4.10)` displayed dummy variable $n$ inside $\Var_n$ | `crossing.tex` L251: replaced $\partial\Var_n\overline W(E,n,\vartheta)$ with $\partial\!\left[\Var_n\overline W(E,\cdot,\vartheta)\right]$. | **CLOSED** | None |
| **v1-ES-7** | `profiles.tex` L15, L112, L144: Lemma 8 uniform $d_0$ across balls; Lemma 9 patch diameter $\ll\eta_0$; explicit $\beta'<0$ on $(e_b-\epsilon,e_b)$ | `profiles.tex` L17–19, L110–113, L156–157: added *"any fixed ball centered at zero containing the star. The same $d_0$ works for every such ball"*; explicit $r_0\eta_0/M < d < 3r_0\eta_0/M$; explicit $\beta'<0$ on $(e_b-\epsilon,e_b)$. | **CLOSED** | None |
| **v1-ES-8** | `limits.tex` L4: Prop 14 wrote *"on an interval"* instead of nondegenerate time interval | `limits.tex` L5: changed to *"on a nondegenerate time interval"*. | **CLOSED** | None |

**v1 Closure Tally:** **4/4 FS CLOSED, 8/8 ES CLOSED, 0 REGRESSIONS.**

---

## 4. Current v2 Issue Register (1 Pre-Existing FS, 8 Minor ES)

### Formal Slips (`FS = 1`, Pre-Existing from v1)
1. **FS-1 — `paper/main.tex` lines 106–107 (Theorem 1 `\ref{main}`, pre-existing untouched line from v1):**
   The second paragraph of Theorem 1 states: *"The lower bound on the residual applies more generally to `\eqref{target}` under the field regularity of Theorem~\ref{cross} when, on a fixed band of nearly radial orbits above both spatial supports, `\eqref{regular}`..."*
   - **Audit finding:** Theorem 5 (`crossing.tex` L26–31) assumes both regularity/convergence bounds **and** the spatial parity hypothesis **"$W_\delta$ even in $x$"** (explicitly used in `crossing.tex` L12, L130, L143 so that $A=\overline W_\delta=\int_0^1 W_\delta(\xi_E(s)n)\,ds$ is invariant under the double-cover seam $(s+1,-n)\sim(s,n)$). Although the limit $W=V_\tau+\Psi+R(r)$ in `\eqref{target}` is even, a general sequence $W_\delta\to W$ satisfying only the *regularity* bounds of Theorem 5 is not automatically even (e.g., $W_\delta = W + \delta x_1\chi(r)$). Notice that Corollary 7 (`crossing.tex` L243) already uses the exact right wording (*"with the field hypotheses of Theorem~\ref{cross}"*).
   - **Why non-fatal & 1-word fix:** The constructed profiles of Theorem 1 are even in $x$, and Theorem 5 itself can also be extended to non-even $W_\delta$ by using the period-2 double-cover mean $\frac12\int_0^2 W_\delta(\xi_E(s)n)\,ds$. Changing one word in `main.tex` L107 (*"field regularity"* $\to$ *"field hypotheses"*) aligns Theorem 1 with Theorem 5 and Corollary 7 cleanly.

### Expository Slips (`ES = 8`, Purely Stylistic / Zero Mathematical Defect)
- **ES-1 (`main.tex` L106–113, Theorem~\ref{main}):** Slightly compressed quantifiers in the second paragraph (periodicity inherited from `\eqref{vp}`/L115; "fixed band of nearly radial orbits" meaning $J\le J_0$ on a fixed energy interval; $\beta'\ne 0$ anywhere vs everywhere on the interval).
- **ES-2 (`frequency.tex` L138):** *"A continuous coefficient vanishing on all these resonant rows is zero by density"* slightly conflates resonant curves in $(E,J)$ with index rows (immediately clarified in L139–140).
- **ES-3 (`work.tex` L23–26, Theorem~\ref{fgr}):** Axial torque $\mathcal T_3$ appears in `\eqref{power}` prior to its implicit definition via $-\partial_{\rm az}A$ at L62.
- **ES-4 (`work.tex` L96, Proposition~\ref{jacobi}):** *"uniform $C^1$ convergence of $W_\delta$"* does not specify $C^1_x$ (uniformly in $\tau$) vs $C^1_{\tau,x}$ (proof only requires $C^0$ convergence and $\|\nabla_x W_\delta\|_\infty\le C$).
- **ES-5 (`crossing.tex` L242–252, Corollary~\ref{launch}):** Because `\eqref{tangent}` is replaced by an $L^\infty$ launch bound, the *"when finite"* convention from Theorem~\ref{cross} (L57) applies to both norms in `\eqref{cost}`.
- **ES-6 (`profiles.tex` L14–21 & L276):** In Lemma~\ref{poisson}, *"any fixed ball"* means closed ball $\overline B$ for the Banach space $C_{\mathrm{even}}(\overline B)\times\R$ (with $d\sigma$-normalized harmonic and $\dot H^1$ energy norm); at L276, *"the first derivatives of $U,c$ are $O(\delta)$"* refers to first *phase* ($\tau$) derivatives.
- **ES-7 (`scattering.tex` L9–11 & L118–124, Proposition~\ref{even}):** Proposition~\ref{even} inherits $\delta>0$ (in fact any $\delta\ne 0$ suffices) and the compact phase box from the section preamble/Theorem~\ref{scatter}; at L10, *"tending to $U_*$ on bounded radii"* means uniformly (automatic on $[0,b_0]$ by monotonicity of $\bar U$).
- **ES-8 (`limits.tex` L28–35, Proposition~\ref{edge}):** The $C^{m+1}$ flow regularity from the ODE integral equation implicitly uses $C^0_t C^{m+1,\lambda'}_x$ time-continuity of $-\nabla U$, which follows immediately by interpolating $C^0_t C^0_x$ continuity of $\rho$ with uniform $C^{m,\lambda}_x$ bounds + Schauder estimates.

---

## 5. Independent Blind Python Verification Suite (Phase A)

All three scripts were written from scratch during strictly blind Phase A from `paper/*.tex` alone and executed single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit dir). All three exited **`0`**:

1. **`blind/scripts/verify_blind.py`** (`logs/blind_verify_1.log`, SHA-256 `028c7b8d...`) — **16/16 checks PASSED:**
   - `[1]` Lemma 9 exterior Laplacian $s\Delta(s^{-1}G(\lambda,\nu))$ exact 3D symbolic residual $= 0$ across all 6 independent partial-derivative coefficients.
   - `[2]` Lemma 9 exterior transfer identities verified numerically on a $C_c^\infty$ bump (`id1 err = 1.55e-12`, `id2 err = 1.74e-12`, `dlam_T err = 4.60e-13`, `dnu_T err = 2.81e-12`).
   - `[3]` Lemma 9 degree-2 integral $I(d) = \frac{-3\sqrt d + (d+1)\arctan\sqrt d}{2(d+1)} = -\sqrt d + \frac43 d^{3/2} - \frac75 d^{5/2} + \cdots$, with $I^{(4)}(d) = \frac{15}{16}d^{-7/2} + \cdots > 0$ (symbolic).
   - `[4]` Theorem 3 inclination factor $|((e_1+ie_2)\cdot(a'-ib'))^2/4|^2 = ((1+\omega_3)/2)^4$, sphere mean $= 1/5$ (symbolic).
   - `[5]` Corollary 6 & Theorem 1 spherical identities: $\operatorname{tr}(S_\tau B)=\cos(2\tau)$, $\int(n^t S_\tau n)(n^t B n)\,d\sigma = \frac{2}{15}\cos(2\tau)$, and degree-2 force norm coefficients radial $= 8\pi/15$, angular $= 16\pi/5 = 6\cdot(8\pi/15)$ (symbolic).
   - `[6]` Lemma 9 great-circle average of $\theta^t S\theta$ over $\theta\perp\omega$ $= -\frac12\omega^t S\omega$ (symbolic).
   - `[7]` Lemma 2 turn Jacobian $\det\frac{\partial(2E,J^2)}{\partial(a_-,a_+)} = (a_--a_+)\partial_{a_-}(2E)\partial_{a_+}(2E)$ (symbolic).
   - `[8]` Crossing singular integral $\int_{J^2}^A \frac{dy}{y\sqrt{y-J^2}} = \frac2J\arccos(J/\sqrt A)$ (`err = 0.00e+00`).
   - `[9]` Lemma 8 degree-$\ell$ quadratic form identity (symbolic diff $= 0$).
   - `[10]` Prop 12: $\partial_\tau Q_\tau + e_3\cdot T_\tau = 0$ (symbolic) and torque spanning determinant on $\bL^\perp = 16 L_1 L_2 L_3 (L_1^2 + L_2^2)^3$.
   - `[11]` Theorem 13 octant integral $\int_{\text{octant}} Q_0(\omega)\,d\sigma = 0$ (symbolic).
   - `[12]`–`[14]` Exact 3D Lane–Emden star ($k=2, n=7/2$, $R_*=9.535805$, $M=1.890557$): $\min\mathcal B'' = 1.090\times 10^{-3} > 0$, $\max\mathcal B''' = -1.810\times 10^{-5} < 0$; Eq. `(2.3)` matches ODE integration (`P` err `1.40e-11`, `Delta` err `4.66e-13`, $\rho_a = 0.552976$); Theorem 3 Abel formula matches direct radial integral (`err = 3.95e-11`).
   - `[15]` Lemma 9 Green kernel $K_2$ on Lane–Emden $k=2$: $u_2>0$, $\alpha = 0.218523 > 0$, Wronskian $= -1.0000000001$, $K_{33} = 0.091522 < u_3^* w_3^* = 0.105002$, all 3 rows strictly non-proportional to $u^*$.
   - `[16]` Theorem 11 meridional scattering ODE `(6.3)`: exact reflection symmetry $|E_-(E_0,\theta_0)-E_+(E_0,-\theta_0)| = 0.00$; Eq. `(6.4)` slope convergence (`rel_err = 1.79e-2, 1.83e-3, 1.90e-4` at $\delta = 10^{-2}, 10^{-3}, 10^{-4}$).

2. **`blind/scripts/verify_blind_dynamics.py`** (`logs/blind_verify_2.log`, SHA-256 `fa7ee730...`) — **ALL checks PASSED:**
   - `[1]` Theorem 13 rotating-frame sheet PDE `(6.6)`: verified every sign ($\pm p_r\partial_r$, $r^{-2}X$, $\partial_\tau + Y_3 - T_\delta\cdot\partial_{\bL} + \delta(\partial_\tau Z_\delta)\partial_K$) along an actual 3D Hamiltonian trajectory on **both** $u_r>0$ and $u_r<0$ sheets (`err <= 5.4e-10`).
   - `[2]` Theorem 5 $L_1$ spherical flux sign: numerical 2D fiber integral of $L_1(Y\cdot(n\times h)\kappa(|Y|^2))$ equals $+\gamma_0\operatorname{div}_{S^2}h$ (`9.55309328` vs `9.55309322`, `err = 6.04e-8`).
   - `[3]` Theorem 3 asymptotic law `(3.1)` $\to$ `(3.2)` on Lane–Emden $k=2$: ratio `(3.1)/(3.2) = 0.979363, 0.999179, 0.999948` and $A_2/A_0 = 0.991050, 0.999646, 0.999978 + 5.1\times 10^{-11}i$ across $\delta = 10^{-2}, 2\times 10^{-3}, 5\times 10^{-4}$.

3. **`blind/scripts/verify_blind_subtle.py`** (`logs/blind_verify_3.log`, SHA-256 `a1a64117...`) — **ALL checks PASSED:**
   - `[1]` Lemma 9 exterior degree-2 projection on a $C^6$ compact patch bump: Way A (direct Fubini `16.69339840`), Way B (4x IBP `16.69339920`), Way C (direct $\mu$-integral `16.69339922`) agree to 8 significant digits and are strictly positive.
   - `[2]` Corollary 7 crossing-orbit adiabatic invariant $I_1$: on a 3D orbit visiting both an interior rotor and an exterior axial shell at $J=\sqrt\delta$, `|L I_raw|/delta^(3/2) -> 0.0082` while `|L I_1|/delta^2 -> 0.2066` across $\delta\in\{10^{-2}, 2\times 10^{-3}, 4\times 10^{-4}, 4\times 10^{-5}\}$, confirming exact cancellation of the $O(\delta J)$ term.
   - `[3]` Regularity exponents verified across $k\in\{1.05, 1.50, 2.00, 2.50, 3.00, 3.45\}$.

---

## 6. Phase B Unblinded Audit & Isolated Replay Verification

After freezing `blind/BLIND_VERDICTS.md` (SHA-256 `d66f50316a144f3fd077301678b22234e6ea89c61989082aa913024405c92234`), we read all remaining v2 package files (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/AUDIT.md`, `verify/INPUTS.sha256`, `verify/reproduce.sh`, `verify/build.sh`, `verify/replay.py`, `verify/build.log`, and all 4 scripts + logs in `diagnostics/`), mirrored `frontier_c_exact_timeperiodic_two_shell_3d_v2` plus all 22 read-only sibling inputs into `replay/` preserving exact relative paths, and executed `sh verify/reproduce.sh --with-inputs` (`logs/replay_with_inputs.log`):

- **Closed hashes & provenance:** `PASS 25 closed payload hashes and 24 receipt hashes, 22 input hashes and contract` (verified both before and after replay; includes the 3 new v1 provenance pins: `frontier_c_exact_timeperiodic_two_shell_3d/PACKAGE.sha256`, `frontier_c_exact_timeperiodic_two_shell_3d/paper/main.pdf`, and `independent_audit_frontier_c_21a_periodic_3d_gemini_20261219/REVIEW_FRONTIER_C_21A_PERIODIC_3D.md`).
- **Diagnostics & 35 failing controls (unchanged from v1, `diff` = 0 lines):**
  - `PASS exact 5 checks and 5 rejected controls`
  - `PASS constraints 5 checks and 5 rejected controls`
  - `PASS orbits 15 checks and 15 rejected controls`
  - `PASS passage 10 checks and 10 rejected controls`
- **Deterministic 3-pass TeX builds & byte-identical PDF:**
  - Both fresh builds inside `reproduce.sh` produced **21 pages**, **14 statements**, **35 numbered equations** (`replay.py` tightened from `>= 30` to `== 35`), **0 final TeX warnings / overfull / underfull / missing characters / undefined references**, and matched `paper/main.pdf` and `verify/build.log` byte-for-byte (`PASS both fresh PDFs equal paper/main.pdf. All checks completed offline.`, exit `0`).
  - An additional standalone build (`sh verify/build.sh` into `replay/.../work/typeset/main.pdf`, `logs/standalone_build.log`) exited `0`, had `ZERO_FINAL_TEX_WARNINGS`, and matched the read-only target `paper/main.pdf` via `cmp` with exit **`0`** (both SHA-256 `26724e88cc135edfc2a0d4850041d22eae7deb372f2d8921fb2327002a4cdec2`).
- **Rung 7 overclaiming check:** **ZERO overclaiming.** `STATUS.md`, `HANDOFF.md`, `milestone.json` (`"unfiled": true`, `"review": {"status": "pending"}`, `"status": "development"`), `verify/AUDIT.md`, `paper/main.tex`, and `paper/limits.tex` all explicitly state *"Rung 7 remains open"*, honestly state *"Independent review of v2 is pending"*, mark Clause 1 failing and Clauses 6 & 7 open for the periodic profiles, and preserve the verbatim Contract Line 3 and Paper 4A disclosure.

---

## 7. Blind-vs-Unblinded Diff & Freeze Integrity

- **Blind freeze verification:** `shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt` exited **`0`** (`OK` on `blind/BLIND_VERDICTS.md`, all 3 blind scripts, and all 3 blind logs; `blind/BLIND_VERDICTS.md` SHA-256 `d66f50316a144f3fd077301678b22234e6ea89c61989082aa913024405c92234`).
- **Verdict drift upon unblinding:** **ZERO.** Every blind verdict across all 14 results, all 35 equations, and all severity counts (`0 F / 0 SG / 0 LRG / 1 FS / 8 ES`) remained 100% identical after unblinding. Unblinding further revealed via `logs/diff_v1_v2_paper.txt` that all 12 v1 items (4 FS + 8 ES) were completely closed without regressions, and that our blind **FS-1** (`main.tex` L106–107) was an untouched line inherited from v1.

---

## 8. UTC Timeline

| UTC Timestamp | Milestone |
| --- | --- |
| `2026-12-20T15:55:51Z` | `START_UTC` — pinned START SHA-256 and `stat` of all 26 files in `frontier_c_exact_timeperiodic_two_shell_3d_v2`; began strictly blind Phase A (`paper/*.tex` only) |
| `2026-12-20T16:30:14Z` | `BLIND_FREEZE_UTC` — completed manual audit, 2 parallel blind subagent audits, and 3 blind Python verification scripts; froze `blind/BLIND_VERDICTS.md` and `hashes/BLIND_FREEZE_SHA256.txt` |
| `2026-12-20T16:30:28Z` | `UNBLIND_UTC` — began Phase B unblinded inspection of v2 metadata, verify/diagnostics, v1 audit report, and read-only v1→v2 `diff -ru` |
| `2026-12-20T16:31:46Z` | `REPLAY_START_UTC` — mirrored v2 + 22 read-only sibling inputs into `replay/` and started `sh verify/reproduce.sh --with-inputs` |
| `2026-12-20T16:31:51Z` | `REPLAY_END_UTC` — `sh verify/reproduce.sh --with-inputs` exited `0` (all hashes, 35 controls, and dual 21-page builds passed) |
| `2026-12-20T16:31:53Z` | `REPLAY_CMP_UTC` — standalone fresh `build.sh` exited `0`, 0 TeX warnings, `cmp` vs target `paper/main.pdf` exited `0` |
| `2026-12-20T16:32:06Z` | `END_UTC` — pinned END SHA-256 and `stat` of all 26 target files and confirmed 100% invariance (`cmp` exit `0`) |

---

## 9. Hash & Isolation Invariance Proof

- **Target hash invariance (all 26 files in `recurrence/frontier_c_exact_timeperiodic_two_shell_3d_v2/`):**
  - `cmp hashes/START_SHA256.txt hashes/END_SHA256.txt` → exit **`0`** (100% identical SHA-256 on all 26 files).
  - `cmp hashes/START_STAT.txt hashes/END_STAT.txt` → exit **`0`** (100% identical byte size, mtime, and file mode on all 26 files).
- **Strict isolation obeyed throughout:**
  - **Zero `git` commands** executed.
  - **Zero `/tmp` files** written (`TMPDIR` set inside `independent_audit_frontier_c_21a_v2_gemini_20261220/tmp/`; zero shell here-docs used).
  - **Zero edits** to target, v1, sibling directories, shared registries, or handoffs; all audit outputs reside strictly inside `recurrence/independent_audit_frontier_c_21a_v2_gemini_20261220/`.
