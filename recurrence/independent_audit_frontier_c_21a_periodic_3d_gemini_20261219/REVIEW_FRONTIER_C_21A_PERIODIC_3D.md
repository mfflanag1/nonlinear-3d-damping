# Independent Blind Hostile Cross-Model Audit: Frontier C · 21A

- **Target package:** `recurrence/frontier_c_exact_timeperiodic_two_shell_3d/` (Codex, Frontier C · 21A — *A rotating quadrupole and a stationary shell in stellar dynamics*, 19 December 2026)
- **Independent auditor:** 3rd model family (Gemini, strict two-phase blind-then-unblinded hostile audit; 4 parallel blind read-only TeX audit subagents + 3 fresh single-threaded blind Python verification scripts + isolated replay)
- **Audit workspace:** `recurrence/independent_audit_frontier_c_21a_periodic_3d_gemini_20261219/`
- **Overall Verdict:** **PASS — MATHEMATICALLY SOUND, REPRODUCIBLE, ZERO OVERCLAIMING** (`F = 0`, `SG = 0`, `LRG = 0`, `FS = 4`, `ES = 8`; blind and final identical)

---

## 1. Executive Summary & Explicit Severity Counts (Blind vs Final)

Rubric definitions (established in `blind/BLIND_VERDICTS.md` before unblinding):
- **F (Fatal / False):** False theorem/claim or irrecoverable proof breakdown.
- **SG (Serious Gap):** Substantive logical gap or missing hypothesis requiring significant proof rework or restricting the claimed result.
- **LRG (Local Repairable Gap):** Localized technical proof gap requiring a substantive local repair to complete the argument.
- **FS (Formal / Technical Slip):** Localized misstatement of a proof detail, derivative count, quantifier, or implicit regularity specification where the theorem statement and underlying proof mechanism remain valid.
- **ES (Editorial / Stylistic):** Purely expository, notational, or phrasing polish.

| Severity Code | Blind Count (Frozen) | Final Count (Unblinded) | Blind → Final Diff | Items |
| --- | ---: | ---: | ---: | --- |
| **F** (Fatal / False) | **0** | **0** | `0` | None |
| **SG** (Serious Gap) | **0** | **0** | `0` | None |
| **LRG** (Local Repairable Gap) | **0** | **0** | `0` | None |
| **FS** (Formal / Technical Slip) | **4** | **4** | `0` | FS-1 (`crossing.tex` L211–215), FS-2 (`scattering.tex` L224–230), FS-3 (`scattering.tex` L184), FS-4 (`profiles.tex` L270) |
| **ES** (Editorial / Stylistic) | **8** | **8** | `0` | ES-1 through ES-8 (Section 4) |

**Headline conclusions on the five adversarial targets (a)–(e):**
- **(a) Free resonance range & $(-1,2)$ curve:** Verified analytically and numerically ($k=1.25, 2.0, 3.0$). $\mathcal B(y)=2yU_*(\sqrt y)\in C^4([0,R_*^2])$ with $\mathcal B''>0, -\mathcal B'''>0$ up to $R_*^2$; $P,\gamma\in C^1(E,J^2)$ across the closed occupied diagram including $(0,0)$ and $(0,R_*^2)$; $\rho_a\in[1/2,\Lambda_*]$ with $\Lambda_*<1$ via Binet/Sturm comparison; unique fundamental row $(-1,2)$ on $J_{2\delta}(E)=\delta/\gamma(E,0)+O(\delta^3)$.
- **(b) Retarded linear apsidal work & Jacobi cancellation:** Every sign and prefactor verified from scratch ($8\pi^2 JP$, inclination average $1/5$, $4\pi^3/5$ in `(3.1)`, $8\pi^3/5$ in `(3.2)`, $\mathcal T_3 = 2\mathcal P/\nu = \mathcal P/\delta$, Abel factor $\sqrt 2$ proving $C_v>0$ for every nonzero $v$). Action vector $m=(-1,2,2)$ gives $m\cdot\nabla\ph(E)=-2\delta p(E)$, Euclidean action cost $\ge 2\delta p/3$, exact Jacobi identity `(3.3)`, and Lipschitz Cartesian bound $\|\nabla_u(f-f_*)\|_\infty\ge c\delta$.
- **(c) Crossing-orbit obstruction (Theorem 5, Corollaries 6 & 7):** Double-cover chart `(4.4)` signs/regularity, measure `(4.5)`, parity & signs in `(4.6)`–`(4.7)`, exact $\overline T = +n\times\nabla_n A$ cancellation in $L_1\mathcal I$, exact $\int\chi_0 d^2Y=\eta(A-\bar A)$, exact divergence $\int Z_*=0$, flux sign $+\gamma_0\operatorname{div}_{S^2}h$, forcing sign $-\frac12$ in `(4.10)`, mixed variance $\frac{4}{15}\alpha\beta_2\cos(2\tau)+\text{const}$ in `(4.11)`, second-difference cost $\ge c s_\delta\delta$ over width $O(\sqrt\delta)$ forcing $W^{1,\infty}$ cost $\ge c' s_\delta\sqrt\delta$, and $O(\delta J)$ cancellation in Corollary 7's $I_1$ all verified analytically and numerically (including aligned-axis negative controls). One non-fatal prose slip in the informal derivative count of `crossing.tex` L211–215 logged as **FS-1** (all needed derivatives are assumed in Theorem 5 and proved in `profiles.tex`).
- **(d) Exact-self-gravity periodic profiles (Theorem 1, Lemmas 8–10):** Mass-constrained Fredholm IFT on $C_{\rm even}(B)\times\R$ with exact cutoff density $(e_c - U + \frac12\delta^2|e_3\times x|^2)_+^{k+3/2}\in C^{2,\lambda}$, screened interior 3-torus Green kernel & exact exterior PDE/T-identities/4th-derivative integral, global $\T^2$-commuting fast correction `G_{2,\tau}`, Schauder bootstrap meeting all Theorem 5 hypotheses, star-shaped connected positivity $\{H<e_b\}$, simultaneous inversion $\iota(x,u)=(-x,-u)$, global $C^1$ bound $C\delta^{\min(1,k-1)}$, exact $O(\delta^3)$ transport cancellation & matching $c\delta^3$ lower bound, and exact $(8\pi/15)|S|_F^2$ translation/rotation-fitted $c\delta$ window separation all verified.
- **(e) Exact exclusions, radial streaming, & 3D fixed-cutoff rigidity (Theorems 11 & 13, Propositions 12 & 14):** Center-passage real-analyticity in $(E_0,\theta_0)$ via $l=\ell/r^2$, reflection + time-reversal symmetry $E_-(E_0,\theta_0)=E_+(E_0,-\theta_0)$, slope factor $4$ in `(6.4)`, radial-reversal torque spanning iff $L_1L_2L_3\ne 0$ + $D_{\rm eff}$ contradiction, rotating-frame two-sheet weak limit & octant $Q_0$-orthogonality giving $\|f^-\|_{L^1}+\|\RR\|_{L^1}\ge c\delta^2$ (attained at $\asymp\delta^2$ by Theorem 1 profiles), and 3D fixed-cutoff $C^{m,k-m}$ rigidity for both noninteger ($\alpha<1$) and integer ($\alpha=1$) $k\in(1,7/2)$ all verified.
- **Reproducibility & scope discipline:** Isolated replay of `sh verify/reproduce.sh --with-inputs` exited `0` (25 closed payload hashes, 24 receipt hashes, 19 read-only sibling input hashes, verbatim contract line 3, all 4 diagnostics / 35 failing controls, 2 fresh 21-page builds with 0 final TeX warnings, and byte-identical PDF verified via `cmp`). **Zero Rung 7 overclaiming** across every manuscript, status, handoff, audit, and receipt file.

---

## 2. Full Result-by-Result Verification Table (All 14 Statements & 35 Labeled Equations)

| # | Statement / Label | Equations Verified | Source File(s) | Blind Verdict | Final Verdict | Notes / Slips |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | **Theorem 1** (`main`): Periodic profiles & sharp residual | `(1.1)`–`(1.4)`, `(5.5)`–`(5.7)` | `main.tex`, `profiles.tex` | **PASS** | **PASS** | FS-4 (`profiles.tex` L270), ES-1 |
| 2 | **Lemma 2** (`range`): Apsidal range $[1/2,\Lambda_*]$, $\Lambda_*<1$ | `(2.1)`–`(2.4)` | `frequency.tex` | **PASS** | **PASS** | ES-2, ES-3; verified numerically ($k=1.25,2,3$) |
| 3 | **Theorem 3** (`fgr`): Retarded linear work $C_v\delta^5$ & torque | `(3.1)`–`(3.2)` | `work.tex` | **PASS** | **PASS** | ES-4; verified numerically (Lorentzian + asymptotic + controls) |
| 4 | **Proposition 4** (`jacobi`): Action-gradient & Lipschitz lower bounds | `(3.3)` | `work.tex` | **PASS** | **PASS** | ES-5 |
| 5 | **Theorem 5** (`cross`): Transverse second difference & gradient cost | `(4.1)`–`(4.10)` | `crossing.tex` | **PASS** | **PASS** | FS-1 (`crossing.tex` L211–215), ES-6; verified numerically |
| 6 | **Corollary 6** (`tilt`): Mixed variance $\frac{4}{15}\alpha\beta_2\cos(2\tau)$ | `(4.11)` | `crossing.tex` | **PASS** | **PASS** | Exact symbolic + numerical + aligned-$e_3$ negative control |
| 7 | **Corollary 7** (`launch`): Launch propagation & gradient growth | — | `crossing.tex` | **PASS** | **PASS** | Exact $O(\delta J)$ cancellation verified on 3D trajectories |
| 8 | **Lemma 8** (`poisson`): Even Poisson inversion at fixed mass | `(5.1)` | `profiles.tex` | **PASS** | **PASS** | ES-7 (quantifier order) |
| 9 | **Lemma 9** (`sources`): Screened interior & exterior sources | `(5.2)` | `profiles.tex` | **PASS** | **PASS** | ES-7; Green kernel $K_2$ & exterior PDE/$I^{(4)}>0$ verified |
| 10 | **Lemma 10** (`fast`): Exact homological equation | `(5.3)`–`(5.4)` | `profiles.tex` | **PASS** | **PASS** | Global free $\T^2$-action commutation verified |
| 11 | **Theorem 11** (`scatter`): Exterior trace obstruction | `(6.1)`–`(6.4)` | `scattering.tex` | **PASS** | **PASS** | Reflection, Jacobi, & slope $4\int v/\sqrt{2(E_0-U_*)}dr$ verified numerically |
| 12 | **Proposition 12** (`even`): Radial reversal obstruction | — | `scattering.tex` | **PASS** | **PASS** | FS-3 (`scattering.tex` L184); rank-3 vs rank-2 controls verified |
| 13 | **Theorem 13** (`stream`): Radial-odd $O(\delta^2)$ $L^1$ lower bound | `(6.5)`–`(6.6)` | `scattering.tex` | **PASS** | **PASS** | FS-2 (`scattering.tex` L224–230); Liouville div $= 0$ verified |
| 14 | **Proposition 14** (`edge`): 3D fixed-cutoff $C^{m,k-m}$ rigidity | — | `limits.tex` | **PASS** | **PASS** | ES-8; both $\alpha<1$ and $\alpha=1$ verified |

---

## 3. Formal / Technical Slips (FS = 4, All Non-Fatal)

1. **FS-1 — `paper/crossing.tex` lines 211–215 (Proof of Theorem 5, derivative-count prose):**
   The proof states: *"Indeed the term $L_1\chi_1$ before the flux correction uses at most two spatial derivatives of $A$. One further derivative may be spatial or in the slow variables. The term $L_2\chi_0$ needs only two derivatives in total after differentiation."*
   - **Audit finding:** In $Z_*^{\rm orig} = L_2\chi_0 + L_1\chi_1^{(0)}$, (i) $\chi_1^{(0)}$ depends on the unaveraged torque $T = x\times\nabla W_\delta$ (not only $A=\overline W_\delta$), so $L_1\chi_1^{(0)}$ uses $D_x(x\times\nabla W_\delta)$ alongside $\nabla_n^2 A$, and (ii) $L_2\chi_0$ contains $(L_2 Y)\cdot\nabla_Y\chi_0$, whose coefficient involves $D_x(x\times\nabla W_\delta)$ (with nonvanishing $s$-primitive even for even $W$, verified explicitly on $W = x_1^2 - x_2^2$). Differentiating $Z_*^{\rm orig}$ once more (for $h$ and $\chi_2$) therefore uses $D_x^2(x\times\nabla W_\delta)$ and $\partial D_x(x\times\nabla W_\delta)$ — two derivatives of $x\times\nabla W_\delta$, i.e., **three** derivatives of $W_\delta$ ($D_x^3 W_\delta$ and $\partial D_x^2 W_\delta$), not two of $W_\delta$.
   - **Why non-fatal:** Theorem 5 explicitly assumes bounded joint $C^2$ and spatial $C^3$ norms of **both** $W_\delta$ and $x\times\nabla W_\delta$, plus bounded spatial $C^2$ norm of $\partial W_\delta$; and `profiles.tex` proves all of these via its Schauder bootstrap. Rewording lines 211–215 to count derivatives on $(W_\delta, x\times\nabla W_\delta)$ makes the explanation exact.

2. **FS-2 — `paper/scattering.tex` lines 224–230 (Theorem 13 statement, $C^1_{\tau,x}$ precision):**
   The statement requires "locally Lipschitz periodic profiles" satisfying "\eqref{target} in $C^1$ on compact subsets of the inner ball $r<a<R_*$" without explicitly writing "$C^1$ in space and slow time" ($C^1_{\tau,x}$) and "locally Lipschitz in phase and slow time". The proof explicitly uses boundedness of $\partial_\tau Z_\delta$ (for $C^1$ regularity of $1/p_r$ in $\tau$) and $\partial_\tau Z_\delta\to 0$ (for the Jacobi forcing). Consistent with Section 1 and satisfied by Theorem 1 profiles.

3. **FS-3 — `paper/scattering.tex` line 184 (Proof of Proposition 12, quantifier on $t$):**
   Writes *"At fixed $t$ make the velocity translation $y = u - \delta e_3\times x$..."* — for a merely locally Lipschitz characteristic solution, Rademacher + Fubini yields $\nabla_x\tilde f = F_H\nabla D_{\rm eff}$ at *almost every* fixed $t$ (any such generic $t$ yields the identical contradiction).

4. **FS-4 — `paper/profiles.tex` line 270 (Proof of Theorem 1, $C^{0,\lambda}$ vs bounded $F_{UU}$):**
   Writes *"The differentiated density then has spatial $C^{0,\lambda}$ bounds after division by $\delta$, using the bounded second derivatives of $F$"* — strictly this uses the $C^{0,\lambda}$ regularity of $F_{UU}$ (i.e., $F\in C^{2,\lambda}$, already proved on line 245), not merely $L^\infty$ boundedness.

---

## 4. Editorial / Stylistic Notes (ES = 8)

- **ES-1 (`main.tex` L51–53):** Evenness of $\Psi$ in $x$ is omitted from the Section 1 list of properties (though automatically satisfied by Lemma 9's $\Psi = s^{-1}G(\lambda,\nu)$).
- **ES-2 (`frequency.tex` L9–12):** Choice of reference apocenter frame $a'(\omega)\perp\omega$ on $S^2$ is smooth off poles (hairy ball); harmless since all formulas are covariant / hold a.e.
- **ES-3 (`frequency.tex` L136–137):** "supported only on the labels avoiding all these rows" $\to$ "vanishing on all these rows" is more precise since $\supp$ is closed and the resonant set is dense.
- **ES-4 (`work.tex` L84–86):** Uniform convergence $A_2\to A_0$ on compact $[E_1,E_2]$ technically uses excising $|s-1/2|<\epsilon$ (or $v(0)=0$) alongside compactness/continuous dependence because $\psi(sP)$ develops a $\pi$-jump at $s=1/2$.
- **ES-5 (`work.tex` L93–96, L103, L157–159):** "directional slope ... differs by exactly $2p(E)\delta$ in the resonant direction" refers to integer vector $m=(-1,2,2)$ rather than unit vector $m/3$ (clarified immediately in proof); the final bound $\|\nabla_u(f-f_*)\|_\infty$ is in $L^\infty_{\tau,z}$.
- **ES-6 (`crossing.tex` L227):** Eq. `(4.10)` writes $\partial\Var_n\overline W(E,n,\vartheta)\,dE\,d\vartheta$ displaying the already-averaged variable $n$.
- **ES-7 (`profiles.tex` L15, L112, L144):** Lemma 8's $d_0$ holds "for any fixed ball containing the star"; in Lemma 9's exterior patch, patch diameter $\ll\eta_0$ ensures $d>0$ uniformly; in L144 "strictly decreasing near $e_b$ from the left" intends $\beta'<0$ on $(e_b-\epsilon, e_b)$.
- **ES-8 (`limits.tex` L4):** Proposition 14's "on an interval" implicitly means a nondegenerate time interval.

---

## 5. Independent Blind Python Verification Suite (Phase A)

All three scripts were written from scratch strictly from `paper/*.tex` during Phase A and executed single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit dir). All three exited `0`:

1. **`scripts/blind_check_symbolic_and_identities.py`** (`logs/blind_check_symbolic.log`, SHA-256 `2db43cc9...`):
   - **Theorem 3 angular factor:** Symbolic identity $\left|\frac14((e_1+ie_2)\cdot(a'-ib'))^2\right|^2 = ((1+\omega_3)/2)^4$, sphere mean $= 1/5$; great-circle average of traceless quadratic $= -\frac12\omega^t S\omega$.
   - **Corollary 6 mixed variance:** Symbolic $\Var_n(\alpha n^t S_\tau n + \beta_2 n^t B_{e_1} n) = \frac{4}{15}\alpha^2 + \frac{4}{45}\beta_2^2 + \frac{4}{15}\alpha\beta_2\cos(2\tau)$; **negative control** ($B$ along $e_3$) gives $\partial_\tau\Var_n = 0$.
   - **Theorem 1 force norm:** Symbolic $\int|\nabla(g(r)\theta^t S\theta)|^2 dx = \frac{8\pi}{15}|S|_F^2\int(r^2|g'|^2 + 6g^2)dr$.
   - **Lemma 9 exterior construction:** Symbolic $s\Delta\Psi - \text{claimed} = 0$; numerical check of $\lambda T\partial_E q = -T\partial_l q$ (`rel_err = 5.95e-4`) and $\nu T\partial_E q = -T(\partial_l(lq)+\partial_E(Eq))$ (`rel_err = 3.41e-4`); symbolic integral $I(d) = \frac{-3\sqrt d+(d+1)\arctan\sqrt d}{2(d+1)} = -\sqrt d + \frac43 d^{3/2} - \cdots$, with $I^{(4)}(d) = \frac{15}{16}d^{-7/2} + \cdots > 0$ (`2.967e10` at $d=10^{-3}$).
   - **Proposition 12 torque spanning:** Generic $L$ has rank 3 (`s_min = 9.97e-3`); **3 negative controls** ($L_1=0, L_2=0, L_3=0$) all drop to rank 2 (`s_min ~ 1e-16`).
   - **Theorem 11 scattering ODE:** Direct Cartesian RK853 integration confirms Jacobi balance $|E_\pm - (E_0+\delta\ell_\pm)| < 3\cdot 10^{-13}$, exact reflection $|E_-(E_0,\theta_0)-E_+(E_0,-\theta_0)| = 0.00$, and Eq `(6.4)` slope convergence (`rel_err = 8.75e-4, 2.72e-4, 9.16e-5, 2.76e-5` across $\delta=10^{-2}, 3\cdot 10^{-3}, 10^{-3}, 3\cdot 10^{-4}$).

2. **`scripts/blind_check_lane_emden_and_work.py`** (`logs/blind_check_lane_emden.log`, SHA-256 `7fb284e6...`):
   - **Exact 3D Lane–Emden stars** ($k = 1.25, 2.0, 3.0$, $n=k+3/2\in\{2.75, 3.5, 4.5\}$): $\min\mathcal B''>0$, $\max\mathcal B'''<0$ on $[0,R_*^2]$; occupied $\rho_a$ ranges `[0.500000, 0.789621]`, `[0.500000, 0.919074]`, `[0.500000, 0.997592]` (all strictly $<1$).
   - **Eq `(2.3)` vs direct quadrature:** $|P_{\rm dd}-P_{\rm dir}|/P \sim 10^{-12}$, $|\Delta_{\rm dd}-\Delta_{\rm dir}|/\Delta \sim 10^{-13}$; detuning $(2\Omega_\phi-\Omega_r-2J\gamma(E,0))/J^3$ constant to 5 digits across $J=0.02, 0.01, 0.005$.
   - **Theorem 3 ($k=2.0$):** Abel identity `rel_err = 3.80e-11`; $C_v > 0$ for both nonnegative $v_{\rm pos}$ (`1.090e4`) and sign-changing $v_{\rm sign}$ (`1.188e2`); Eq `(3.1)` ratio $P_{3.1}/(C_v\delta^5) = 0.961504, 0.990781, 0.997999$ at $\delta=0.02, 0.01, 0.005$; direct tangent-mapped Lorentzian ($\eta=2\cdot 10^{-5}$) matches Eq `(3.1)` to `1.83e-3`; **negative control** verifies $\min|\lambda_{jq}-\nu| = 0.020011 \ge \nu$ over all non-resonant $(j,q)\ne(-1,2),(0,0)$.
   - **Lemma 9 ($k=2.0$):** $u_2 > 0$ on $(0, 1.4 R_*]$, $C_{\rm grow} = 0.2185 > 0$, strict $K_{33} = 0.033824 < u_3^* w_3^* = 0.038736$, all 3 rows non-proportional to $u^*$, and exact exterior screening $v(0.8 R_*) = -4.58\cdot 10^{-19}$.

3. **`scripts/blind_check_crossing_obstruction.py`** (`logs/blind_check_crossing.log`, SHA-256 `a7ce1b68...`):
   - **Theorem 5 crossing orbit** ($E=-0.35, r_{\max}=2.676$ crossing both $r<1$ and $1.2<r<2.2$): $|\overline T - n\times\nabla_n A| = 1.56\cdot 10^{-12}$, $|\langle L_1\mathcal I\rangle_s| = 1.26\cdot 10^{-13}$, $|\int\chi_0 d^2Y - (A-\bar A)| = 2.67\cdot 10^{-16}$, flux integral $|\int L_1(Y\cdot(n\times h)\kappa)d^2Y - \gamma_0\operatorname{div}_{S^2}h| = 1.54\cdot 10^{-11}$.
   - **Eq `(4.10)`–`(4.11)` forcing:** Tilted $B_{e_1}$ matches $+\frac{4}{15}\alpha\beta_2\sin(2\tau)$ to `1.36e-19`; **negative control** (aligned $B_{e_3}$) gives `-7.08e-21`.
   - **Corollary 7 invariant $I_1$:** Exact 3D trajectories verify $|\Delta(\frac12\gamma_0 J^2)|/\delta^{3/2} \in [0.0252, 0.0264]$ while $|\Delta I_1|/\delta^2 \in [0.042, 0.083]$ (confirming exact $O(\delta J)$ cancellation).

---

## 6. Phase B Unblinded Audit & Isolated Replay Verification

After freezing `blind/BLIND_VERDICTS.md` (SHA-256 `909a6f2073f4dd9d3472efc83f672d1aeaed75c6be7264839774bf5165c51dd5`), we read all remaining package files (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, `verify/reproduce.sh`, `verify/build.sh`, `verify/replay.py`, `verify/build.log`, `PACKAGE.sha256`, `verify/INPUTS.sha256`, and all 4 scripts + logs in `diagnostics/`), copied the package and all 19 read-only sibling inputs into `replay/` preserving exact relative paths, and ran `sh verify/reproduce.sh --with-inputs`:

- **Closed hashes:** `PASS 25 closed payload hashes and 24 receipt hashes, 19 input hashes and contract` (verified both before and after replay).
- **Diagnostics & 35 failing controls:**
  - `PASS exact 5 checks and 5 rejected controls`
  - `PASS constraints 5 checks and 5 rejected controls`
  - `PASS orbits 15 checks and 15 rejected controls`
  - `PASS passage 10 checks and 10 rejected controls`
  - Total: **4 diagnostics, 35 positive checks, 35 rejected failing controls**, pure stdlib Python, zero proof inputs.
- **Deterministic TeX builds & byte-identical PDF:**
  - Both fresh 3-pass `pdflatex` builds in `reproduce.sh` produced **21 pages**, **14 statements**, **35 equations**, **0 final TeX warnings / overfull / underfull / missing characters / undefined references**, and matched `paper/main.pdf` and `verify/build.log` byte for byte.
  - An additional standalone fresh build (`verify/build.sh` into `replay/.../work/typeset/main.pdf`) compared directly against read-only target `paper/main.pdf` via `cmp` exited **`0`** (both SHA-256 `56f874438677f3c90d78ff89b731b21c22edf12f613ee3fb426fa6ebf60a53e6`).
- **Rung 7 overclaiming audit:** **ZERO overclaiming.** `STATUS.md`, `HANDOFF.md`, `milestone.json` (`"unfiled": true`, `"review": {"status": "pending"}`, `"status": "development"`), `verify/AUDIT.md`, `paper/main.tex`, and `paper/limits.tex` all explicitly state *"Rung 7 remains open"*, mark exact classical flow (Clause 1), all-time box confinement (Clause 6), and single-orbit repetition (Clause 7) as failing/open for the profiles, and honestly disclose the missing Paper 4A path and read-only Phase 2 substitute.

---

## 7. Blind-vs-Unblinded Diff

- **Frozen blind verdict file:** `blind/BLIND_VERDICTS.md` — verified unmodified against `hashes/BLIND_FREEZE_SHA256.txt` (`909a6f2073f4dd9d3472efc83f672d1aeaed75c6be7264839774bf5165c51dd5`, `shasum -a 256 -c` exit `0`).
- **Verdict changes upon unblinding:** **NONE.** Every blind verdict across all 14 statements and all severity categories (`F=0, SG=0, LRG=0, FS=4, ES=8`) remained identical after reading all metadata, author audit, diagnostics, and replay outputs.
- **Complementary diagnostic coverage:** The author's `diagnostics/` suite checks $k=3/2$ with prescribed probe $v(r)=r^2$ (`orbits.py`) and local harmonic-oscillator scattering (`passage.py`) plus rational checks (`exact.py`, `constraints.py`). Our blind Phase A Python suite independently verified $k\in\{1.25, 2.0, 3.0\}$ with smooth compactly supported $v(r)$ (nonnegative and sign-changing), direct Lorentzian $\eta\downarrow 0$ integration, the screened 3-torus Green kernel $K_2$, exact symbolic exterior PDE/$I^{(4)}(d)>0$, Plummer scattering ODE, and 3D crossing-orbit / Corollary 7 trajectory invariance.

---

## 8. UTC Timeline (`logs/timeline_utc.log`)

| UTC Timestamp | Event |
| --- | --- |
| `2026-12-20T05:02:09Z` | `START_PIN` — began SHA-256 and `stat` pinning of all 26 target files |
| `2026-12-20T05:02:10Z` | `START_PIN_DONE` — pinned `hashes/START_SHA256.txt` & `hashes/START_STAT.txt`; began Phase A strictly blind audit (`paper/*.tex` only) |
| `2026-12-20T05:10:51Z` | `BLIND_PYTHON_START` — initial single-threaded run of blind Python scripts |
| `2026-12-20T05:14:23Z` | `BLIND_PYTHON_RERUN_END` — `blind_check_crossing_obstruction.py` passed (`ec3=0`) |
| `2026-12-20T05:20:13Z` | `BLIND_PYTHON_ALL` — `blind_check_symbolic_and_identities.py` passed (`ec1=0`) |
| `2026-12-20T05:22:36Z` | `BLIND_LANE_EMDEN_CLEAN` — `blind_check_lane_emden_and_work.py` passed (`ec2=0`) |
| `2026-12-20T05:25:09Z` | `BLIND_FREEZE_COMPLETE` — `blind/BLIND_VERDICTS.md` set `444` and sealed in `hashes/BLIND_FREEZE_SHA256.txt` |
| `2026-12-20T05:25:22Z` | `PHASE_B_UNBLIND_START` — unblinded package metadata, `verify/*`, `diagnostics/*` |
| `2026-12-20T05:25:54Z` | `REPLAY_RUN_START` — copied package + 19 read-only sibling inputs into `replay/`, launched `sh verify/reproduce.sh --with-inputs` |
| `2026-12-20T05:26:02Z` | `REPLAY_RUN_END ec=0` — isolated replay passed completely |
| `2026-12-20T05:26:05Z` | `REPLAY_CMP_DONE ec_b=0 ec_cmp=0` — standalone fresh PDF `cmp` byte-identical to `paper/main.pdf` |
| `2026-12-20T05:26:26Z` | `END_PIN_DONE` — pinned `hashes/END_SHA256.txt` & `hashes/END_STAT.txt` and confirmed 100% invariance |

---

## 9. Hash & Isolation Invariance Confirmation

- **Target invariance (all 26 files in `recurrence/frontier_c_exact_timeperiodic_two_shell_3d/`):**
  - `cmp hashes/START_SHA256.txt hashes/END_SHA256.txt` → exit **`0`** (100% identical SHA-256 on all 26 files).
  - `cmp hashes/START_STAT.txt hashes/END_STAT.txt` → exit **`0`** (100% identical size, mtime, and mode on all 26 files).
- **Blind freeze integrity:** `shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt` → `./BLIND_VERDICTS.md: OK` (exit **`0`**).
- **Strict isolation obeyed:**
  - Zero `git` commands executed.
  - Zero `/tmp` files written (`TMPDIR` pointed to `tmp/` inside audit directory; zero shell here-docs used).
  - Zero modifications to target, sibling directories, shared registries, or handoffs; all audit outputs reside exclusively inside `recurrence/independent_audit_frontier_c_21a_periodic_3d_gemini_20261219/`.
