# Independent Blind Hostile Cross-Model Audit Report — Frontier C · 16B (`frontier_c_d5_sign_and_beyond_bounce`)

- **Audited Package:** `recurrence/frontier_c_d5_sign_and_beyond_bounce/` (Frontier C · 16B — *Radiation and folded resonant layers in a pure star*)
- **Producer Audited:** Codex (19 December 2026)
- **Independent Auditor:** Gemini (3rd independent model family; strict blind-then-unblinded hostile audit)
- **Audit Directory:** `recurrence/independent_audit_frontier_c_16b_d5_sign_gemini_20261219/`
- **Protocol Integrity:** Zero modifications to target or sibling directories (all 30 target files 100% SHA-256 & `stat` identical from START to END); zero `git` commands executed; zero `/tmp` writes (`TMPDIR` isolated inside audit directory); Phase A frozen and SHA-256 hashed prior to opening any non-TeX file.

---

## 1. Executive Verdict & Severity Tally

**Overall Verdict: CONDITIONAL PASS — CORE MATHEMATICS AND NATIVE C FLINT/ARB CERTIFICATE VERIFIED SOUND; 1 MANDATORY LOCAL REPAIR REQUIRED IN `paper/bounce.tex` (`(4.8)` / LINE 397) AND `diagnostics/bounce.py:74`, PLUS 3 LOCAL PROOF/EXPOSITION REPAIRS IN `paper/material.tex` AND 1 DRAFT PLACEHOLDER CITATION.**

1. **Theorem 1 (Signed fifth-order radiation test $D_5 < 0$, $G > 0$, $|D_9|$ majorant) & Native C FLINT/Arb Certificate:** **VERIFIED SOUND.**
   - Every analytic identity, scaling $\chi = 4\|H\|_X^2/\|g\|_w^2$, divided-difference and arcsine-IBP diagonal cancellation bound, 24-sector error-disk bound, and independent signed-twist endpoint identity checked out from first principles.
   - An independent symbolic SymPy Fourier-space perturbation expansion of the resonant cylinder PDE `(1.2)`–`(1.4)` + `(3.5)` reproduced $-\lambda D_5 s^5/(120N)$, $a_1=(1-S_2)g_1/96$, $a_2=(S_{4,2}-1)g_2/1440$, and all four exact rational $D_{9,\rm u}$ coefficients ($1/6720$, $67/17920$, $247/14336$, $41/645120$) with **zero discrepancy**.
   - Direct PDE lattice simulation confirmed $D_5 < 0$ produces initial nonlinear **enhancement** ($\mathcal H(s) >$ FGR linear law, hence strictly greater initial loss of mode energy $|z|^2$ than the reciprocal law $(\varepsilon^{-2}+2\Gamma t)^{-1}$; `Parseval/Pert ratio = 0.999980`).
   - Line-by-line audit of `native/balls.h`, `native/orbits.h`, `native/sign.c`, and `native/check.py` found **0 soundness defects** (`0 F, 0 SG, 0 LRG, 0 FS`): zero direct `libm` imports (`nm -u` verified 57 symbols, `otool -L` verified only `libflint.24.0.dylib` and `libSystem.B.dylib`), `flint_set_num_threads(1)` enforced at entry and exit, sound outward rounding everywhere.
   - Completely independent 22-digit Python/mpmath recomputation from an independent Lane–Emden ($k=1, n=5/2$) ODE solve + `native/cheb84.dat` + `native/f.dat` confirmed every quantity strictly inside the native C FLINT/Arb outer enclosures: $\|W_{\rm app}\|_X = 2.85669672805554 \in [2.85669672, 2.85669673]$, $-\int\nu\,d\sigma_\lambda = 19.7411766293$ matching the endpoint formula to $1.47\times 10^{-14}$, physical $G \in [0.12136, 0.31338] \subset [0.1085302, 0.3378723] > 0$, and physical $D_5 \in [-0.00077195, -0.00004706] \subset [-0.0008846904, -0.0000099602] < 0$.
2. **Proposition 2 (Global temporal truncations & uniform cubic bound $C(s+s^3)$):** **MATHEMATICALLY SOUND CORE WITH 3 LOCAL REPAIRABLE GAPS (`LRG-3`, `LRG-4`, `LRG-5`) AND 1 DRAFT PLACEHOLDER CITATION (`ES-1`).**
   - The incoming-detuning identity `(3.3)`, linear Gaussian limit $-i\pi q_m(s)$, restart estimate `(3.4)`, Plancherel regularity of $\partial_y^k u^{\rm lin}$ for merely continuous $q_m$, unitary phase identity $(1+2iQ_2)\overline{r_*}=r_*$, work rate `(3.5)`, cubic bootstrap `(3.1)`, and $T_{p,j}: X \to L^\infty$ sine bound are all rigorously verified.
   - Repairs needed: (i) expand the one-sentence full-system claim under forward-referenced `(W)` (`LRG-3`), (ii) fix the non-separable $L^\infty$ measurability phrasing at $T_{\max}$ using continuity on $[0,T_{\max})$ + cutoff + Bernstein polynomials (`LRG-4`), (iii) reorder/cite $Q_p: L^\infty\to L^\infty$, $\sigma_p(\Sigma_p)<\infty$ ($p\neq 2$), $A_p^\dagger\in\mathcal B(X)$, and analytic moment equivalence (`LRG-5`), and (iv) replace draft placeholder `\cite[Prop.~on the whole train]{14A}` (`material.tex:155-156`).
3. **Theorem 3 & Lemma 4 (Conditional folded-level comparison with $O(\varepsilon^{7/2-\delta})$ error):** **THEOREM STATEMENTS TRUE; 1 MANDATORY LOCAL REPAIRABLE GAP (`LRG-1`) — FALSE PRINTED DISPLAY `(4.8)` / LINE 397 IN `paper/bounce.tex`, CORROBORATED IN `diagnostics/bounce.py:74`.**
   - Caught **strictly blind** in Phase A: `paper/bounce.tex:397` claims $r_x^{7/10}|F_R|\lesssim A^{3/5}(\|KR\|_X+\varepsilon A)^{2/5}$ from interpolating $(r')^{-1/2}A$ and $(r')^{-1}A^{1/2}D^{1/2}$, and `(4.8)` (`bounce.tex:346-349`) claims $H_*^{-1/2}\|r_x^{17/20}\nabla Q\|_{L^2(I;L^\infty)}\le C\varepsilon^2 + C A^{3/5}(H_*^{-1/2}d_I)^{2/5} + o_c(\varepsilon^2)$. **Both are provably false** (explicit step-density counterexample violates `(4.8)` by $\varepsilon^{-\delta/10}\to\infty$ and line 397 by $\varepsilon^{-2\delta/5}\to\infty$; the true interpolation gives radial power $(1+\theta)/2 = 9/10$ for $D^{2/5}$, not $7/10$ or $17/20$).
   - **Corroborated upon unblinding:** `diagnostics/bounce.py:74` contains the exact same factor-of-2 algebraic bug `require((1 + exponent) / 2 <= strong, ...)` with `exponent = Q(2, 5)` and `strong = Q(17, 20)` instead of the true `require(Q(1, 2) + exponent <= strong, ...)`.
   - **Two verified purely algebraic 7-line repairs** preserve Lemma 4 and Theorem 3 verbatim for all $0<\delta<1/10$: **Repair A** ($7/10, 17/20 \mapsto 9/10$ everywhere in `bounce.tex:346, 397, 400, 440, 454-460` and `diagnostics/bounce.py:56, 74`) or **Repair B** (keep $17/20$, replace $A^{3/5}D^{2/5} \mapsto A^{13/20}D^{7/20}$ and $H_*^{9/5}A \mapsto H_*^{73/40}A$). Every other component of Section 4 (backward characteristics $\det=1$ past folding, multi-strip subtraction `(4.2)`, $C^3$ generators at center, `(4.5)`–`(4.7)`, `(4.9)`–`(4.10)`, coercivity, endpoint $O(\varepsilon^{7/2-\delta})$, sliding window $O(\varepsilon^{1/5-\delta})$) verified sound.
4. **Proposition 5 (Imposed-wave overshoot & infinitely many sign changes) & Feedback Test `(5.2)`:** **VERIFIED SOUND.** Exact pendulum spectral measure, separatrix inverse moments, Laplace/Paley–Wiener sign-change proof, Plancherel feedback test, and Section 5 numerical table (`4.783, 1.824, 3.419` / `4.780, 1.857, 3.436` / Verlet 8 folds) all independently reproduced.
5. **Isolated Replay & Non-Overclaiming:** `sh verify/reproduce.sh --with-inputs --higher` passed completely inside isolated `replay/` (byte-identical 128- & 192-bit logs, 68 read-only input hashes, all negative controls rejected, 0 TeX warnings, byte-identical PDF `b5de2432...`). Zero overclaiming: `(2.2)`, `(W)`, `(G)`, transfer test `(5.2)`, damping scale $t=c\varepsilon^{-2}$, and **Rung 7** are all honestly disclosed as open.

### Explicit Severity Counts (F / SG / LRG / FS / ES)

| Phase / Scope | **F** (Fatal) | **SG** (Serious Gap) | **LRG** (Local Repairable Gap) | **FS** (Formal Slip) | **ES** (Editorial / Engineering Slip) |
|---|---:|---:|---:|---:|---:|
| **Phase A — Strictly Blind (TeX only, frozen)** | **0** | **0** | **5** | **14** | **10** |
| **Phase B — Unblinded Delta (Code, `v1` cross-check, Diagnostics)** | 0 | 0 | **-1** *(LRG-2 $\to$ FS via `v1`; LRG-1 corroborated in `diagnostics/bounce.py:74`)* | **+1** *(downgraded LRG-2)* | **+8** *(native C / harness defensive & portability ES)* |
| **FINAL COMBINED UNBLINDED COUNTS** | **0** | **0** | **4** | **15** | **18** |

---

## 2. Full Result-by-Result Verdict Table

| Result / Section | Location | Phase A (Blind) | Phase B (Final) | Key Findings & Independent Verification |
|---|---|---|---|---|
| **Sec. 1 Setup & Eq. `(1.1)`–`(1.5)`** | `paper/main.tex:70-175` | PASS (FS-4, ES-6,7) | **PASS** | All Vlasov–Poisson signs, $[u,v]_*$, $A_p = P_p - iT_p^*T_p$, outgoing `(1.1)`, resonant PDE `(1.2)`–`(1.4)`, and `(1.5)` verified from scratch. SymPy exact perturbation reproduces $-\lambda D_5 s^5/(120N)$ & $-4\lambda D_9 s^9/(9N)$ with 0 error. Direct PDE confirms $D_5<0$ enhances mode energy loss (`Parseval/Pert = 0.999980`). |
| **Theorem 1** (`thm:sign`) & **Sec. 2** | `paper/sign.tex:1-365` | PASS w/ LRG-2, FS-2,3, ES-3,5 | **PASS (FS-2,3,15; ES-3,5)** | Blind LRG-2 (`sign.tex:75-78`) resolved via pinned predecessor `v1` (`main.tex:290-335, 420-450`: $L^2$-likelihood-ratio expectation difference $8.39\times 10^{-13}$ + tail $8\times 10^{-31}$) and downgraded to **FS-15**. All formulas (`Re(|R|^2 R^2)=(Re R)^4-(Im R)^4`, $\chi=4\|H\|_X^2/\|g\|_w^2$, $\chi^2/\chi^4/\chi^6$, diagonal IBP bound, 24-sector polygon, $D_{9,\rm u}$ rational constants, endpoint twist identity) + independent 22-digit mpmath recomputation + 128/192-bit native C replay **100% VERIFIED**. |
| **Proposition 2** (`mat:work`) & **Sec. 3** | `paper/material.tex:1-213` | PASS w/ LRG-3,4,5; FS-5–9; ES-1,2 | **PASS w/ 3 LRGs (LRG-3,4,5)** | Incoming detuning `(3.3)`, linear limit $-i\pi q_m(s)$, restart `(3.4)` (constant $(2\pi E_u(a)/m)^{1/2}$ exact), Plancherel $\partial_y^k u^{\rm lin}$ for continuous $q_m$, $(1+2iQ_2)\overline{r_*}=r_*$, work rate `(3.5)`, cubic bootstrap `(3.1)`, and $T_{p,j}: X\to L^\infty$ verified. Retain LRG-3 (unexpanded full-system proof under `(W)`), LRG-4 (non-separable $L^\infty$ phrasing at $T_{\max}$), LRG-5 (ordering/missing $\sigma_p<\infty, A_p^\dagger$ citations & forward Section 4 dep), and **ES-1** (`\cite[Prop.~on the whole train]{14A}` at lines 155–156). |
| **Lemma 4** (`bounce:window`) & **Theorem 3** (`bounce:main`) | `paper/bounce.tex:1-639` | PASS w/ **LRG-1** (mandatory fix); FS-10–14; ES-8,10 | **PASS w/ 1 MANDATORY LRG (`LRG-1` in TeX + `diagnostics/bounce.py:74`)** | **LRG-1:** Displayed `(4.8)` (`bounce.tex:346-349`) and interpolation (`bounce.tex:397`) are provably FALSE (counterexample violates `(4.8)` by $\varepsilon^{-\delta/10}\to\infty$), and `diagnostics/bounce.py:74` encodes the exact same wrong formula `(1+exponent)/2 <= strong`. Fixed cleanly via **Repair A** ($7/10, 17/20 \mapsto 9/10$) or **Repair B** ($A^{3/5}D^{2/5}\mapsto A^{13/20}D^{7/20}$, $H_*^{9/5}\mapsto H_*^{73/40}$). Backward flow $\det=1$ past folding, multi-strip `(4.2)`, $C^3$ generators at center, `(4.5)`–`(4.7)`, `(4.9)`–`(4.10)`, coercivity, $O(\varepsilon^{7/2-\delta})$ endpoint error, $O(\varepsilon^{1/5-\delta})$ sliding window, and honest disclosure of open `(W)` & `(G)` all verified. |
| **Proposition 5** (`bounce:over`) & **Test `(5.2)`** | `paper/bounce.tex:640-785` | PASS (ES-9,10) | **PASS** | Spectral representation `(5.1)`, separatrix inverse moments, full-arc first inverse moment ($\kappa/\nu^2$), Laplace overshoot, higher-moment Paley–Wiener sign-change proof, feedback test `(5.2)`, and Section 5 midpoint/Verlet check (`4.783, 1.824, 3.419` / `4.780, 1.857, 3.436` / 8 folds) **100% VERIFIED**. |
| **Sec. 6 (Exploratory) & Sec. 7 (Decision)** | `paper/main.tex:183-300` | PASS (FS-1, ES-4,6) | **PASS** | Lattice stepper kick/source/streaming/work rate verified both analytically and via `principal.py --compare` against v3 `scout.py`. FS-1 (`main.tex:202-204`): ambiguous "rebound in the recorded cost" phrasing. Section 7 scale limits ($2\Gamma c/(1+2\Gamma c)$) and **Rung 7 OPEN** fully honest; zero overclaiming. |

---

## 3. Detailed Catalogue of Final Findings (Unblinded)

### Local Repairable Gaps (LRG: 4)
1. **`LRG-1` [MANDATORY FIX] — `paper/bounce.tex:346-349, 397, 494-499` & `diagnostics/bounce.py:56, 74`:**
   - **Defect:** Interpolating $(r')^{-1/2}A$ (weight $1-\theta$) and $(r')^{-1}A^{1/2}D^{1/2}$ (weight $\theta$) yields $(r')^{-(1+\theta)/2}A^{1-\theta/2}D^{\theta/2}$. Setting $\theta/2 = 2/5$ requires $\theta = 4/5$, giving radial exponent **$(1+\theta)/2 = 9/10$**, NOT $7/10$ (`bounce.tex:397`) or $17/20$ (`bounce.tex:346`). Explicit counterexample for any $\delta\in(0,1/10)$: radial density $\rho(r) = h\mathbf 1_{[0,r_0]}$ with $r_0 = \varepsilon^{2\delta} \gg C_0\varepsilon$, $h = \varepsilon^{2-4\delta}\ll 1$ gives $\|R\|_2\asymp A = \varepsilon^{2-\delta}$, $H_*^{-1/2}d_I = \|KR\|_X \asymp \varepsilon^{2+\delta}$, $r_0^{17/20}F_R(r_0)\asymp \varepsilon^{2-3\delta/10}$, whereas the RHS of `(4.8)` is $\asymp \varepsilon^{2-\delta/5}$ — violation by $\varepsilon^{-\delta/10}\to+\infty$ (and line 397 violated by $\varepsilon^{-2\delta/5}\to+\infty$). In `diagnostics/bounce.py:74`, `require((1 + exponent) / 2 <= strong, ...)` with `exponent = Q(2, 5)` repeats the exact same factor-of-2 mistake (true condition: `Q(1, 2) + exponent <= strong`).
   - **Repair A (recommended — 1 exponent change, preserves RHS of `(4.8)` and Lemma 4 lines 494–499 verbatim):** Replace `7/10` (`bounce.tex:397`) and `17/20` (`bounce.tex:346, 400, 440, 454, 456, 458, 460`) with `9/10` (and `17/10 -> 9/5`, `a_0^{-7/20} -> a_0^{-2/5}`, `a_0^{-17/20} -> a_0^{-9/10}`: $\int_0^{b_0} b_0^{-1/2}a_0^{-9/10}(b_0-a_0)da_0 \le 10 b_0^{3/5}\lesssim 1$, $\varepsilon^{9/10}A^{2/3}=\varepsilon^{67/30-2\delta/3}=o(\varepsilon^2)$); update `diagnostics/bounce.py:56, 74` to `strong = Q(9, 10)` and `require(Q(1, 2) + exponent <= strong, ...)`.
   - **Repair B (alternative — keeps `17/20`):** Set $\theta = 7/10$, replace $A^{3/5}D^{2/5} \mapsto A^{13/20}D^{7/20}$ (`bounce.tex:347, 397, 495, 499`) and $H_*^{9/5}A \mapsto H_*^{73/40}A$ (`bounce.tex:498-499`, still $o_c(1)$ for all $0<\delta<1/10<7/40$); update `diagnostics/bounce.py:62, 74` to `exponent = Q(7, 20)` and `Q(1, 2) + exponent <= strong`.
2. **`LRG-3` — `paper/material.tex:25-26, 197-199`:** One-sentence proof of the full-system addendum in Proposition 2 under forward-referenced `(W)` omits verifying characteristic smoothness for infinite $\psi$-Fourier series, prior finiteness $L = \sup_{[0,s]}\mathcal H < \infty$ before Young absorption, $\lim_{\eta\downarrow 0}$–$\sum_m$ interchange, and absolute summability of $\sum_p p\int|R_p||q_p|\,d\sigma$ for re-indexing and termwise $p\neq 2$ cancellation. All four hold rigorously under `(W)` (`bounce.tex:25-29`) via exponential decay in $|p|$; write out the 4-line verification and define/forward-cite `(W)` cleanly.
3. **`LRG-4` — `paper/material.tex:138-143`:** Continuation at finite $T_{\max}$ asserts $L^2_s L^\infty_{\rm label}$ approximation of an arbitrary "bounded measurable" extension by smooth-in-time functions, which fails by non-separability of $L^\infty$. Repair by using that the maximal solution $q\in C([0,T_{\max}); L^\infty(\Sigma))\cap L^\infty$ is already continuous on $[0,T_{\max})$, so smooth cutoff $\chi_\delta q \in C([0,T_{\max}]; L^\infty)$ followed by $L^\infty$-valued Bernstein-polynomial approximation works with uniform bound $\le R$.
4. **`LRG-5` — `paper/material.tex:58-60, 124-126, 145-147, 170, 184-191`:** Contraction at line 125 invokes $Q_p: L^\infty\to L^\infty$ before $T_{p,j}: X\to L^\infty$ and $Q_p: L^1\to L^\infty$ are proved (lines 184–191), and omits explicitly citing $\sigma_p(\Sigma_p)<\infty$ ($p\neq 2$), $A_p^\dagger\in\mathcal B(X)$, and $b_*\in L^\infty(\Sigma_2)$ from `\cite{14A}`; also relies on a forward reference to `Section~\ref{bounce:section}` for identifying Gaussian-limit $M_m$ with ordinary $M_m$ on analytic waves. Repair by reordering and adding brief explicit citations/3-line analytic tail check.

### Formal Slips (FS: 15)
- **FS-1 (`main.tex:202-204`):** Ambiguous/confusing "rebound in the recorded cost would correspond to a decrease of the squared mode" phrasing vs $|z|^2 = \varepsilon^2 - \varepsilon^3\mathcal H/N$.
- **FS-2 (`sign.tex:62-63, 78`):** "Apply orthogonality" omits specifying $L^2_w$-orthogonality (numerically robust even under triangle inequality alone).
- **FS-3 (`sign.tex:31-49`):** Theorem 1 statement omits `\cite{15B}`, the $1<k\le 1+10^{-14}$ restriction, and explicit mention of the native computer-assisted certificate.
- **FS-4 (`main.tex:160`):** $\Pi_0$ used before definition in `main.tex`.
- **FS-5 (`material.tex:16, 41-60`):** Gaussian-limit definition of $M_m$ not displayed explicitly prior to `(3.3)`; proof divides by $\nu$ without noting trivial $\nu=0$ case.
- **FS-6 (`material.tex:115-117`):** Compressed wording of nonlinear difference forcing $\nu(\Delta U_\psi)\tilde u_y + \nu U_\psi(\Delta u^{\rm lin}_y)$.
- **FS-7 (`material.tex:160-162`):** Reality of $P_2, T, c, b_*$ left implicit in deriving $(1+2iQ_2)\overline{r_*}=r_*$.
- **FS-8 (`material.tex:66, 168-174`):** $a=0$ boundary case of `(3.4)` and boundedness of $|\nu|$ on $\Sigma_2$ omitted in `(3.2)`.
- **FS-9 (`material.tex:155-167`):** Unstated upgrade from integrated work formula to pointwise $C^1$ derivative $\mathcal H'$ in `(3.5)`.
- **FS-10 (`bounce.tex:118-124`):** Unstated Parseval + subtraction step for $b_{\rm reg}=O_{C^1}(\varepsilon^2)$ under `(W)`.
- **FS-11 (`bounce.tex:91-93`):** "first parameter derivatives" should clarify $\xi$-derivatives (not $s$-derivatives).
- **FS-12 (`bounce.tex:167, 182-183`):** Unstated $L^2_v$ velocity-slice non-degeneracy behind $\|\nabla b\|_{L^\infty_x L^2_v}\lesssim\sqrt\varepsilon$ (no $\sqrt{L_\varepsilon}$ loss) and $L^1_v$ spatial density $O(\varepsilon^3 L_\varepsilon)$ for $b_{\rm corr}$.
- **FS-13 (`bounce.tex:25-39, 199, 514`):** Unstated citation of Antonov coercivity excluding $\tau=0$ before dividing by $-i\tau_j$.
- **FS-14 (`bounce.tex:614-618`):** Silent handling of clock-range endpoints $\Sigma, \Omega_{\max}$ in frequency-freezing $O(\varepsilon^{3+\alpha})$ error (valid via $C^1$ zero-extension of $\rho_\Omega$).
- **FS-15 (`sign.tex:75-78`, downgraded from Blind LRG-2):** Undefined "probability correction" $3\cdot10^{-14}\cdot16\sqrt{11\cdot.277869}$ and omitted surface-tail number ($8\times 10^{-31}$) imported from `v1` (`frontier_c_fgr_gamma_positive/paper/main.tex:290-335, 420-450`). Mathematically valid in `v1`; state the provenance and $8\times 10^{-31}$ tail bound explicitly in `sign.tex`.

### Editorial & Engineering Slips (ES: 18)
- **TeX ES-1 (`material.tex:155-156`):** Unfinished draft placeholder citation `\cite[Prop.~on the whole train]{14A}` (should be replaced with exact proposition number).
- **TeX ES-2 to ES-10:** Forward reference to `(W)` and symbol $a$ reuse (`material.tex:26, 197, 21, 66`); interval wording for error caps (`sign.tex:173-174`); `$n_a$ Gauss labels` radius vs squared turn (`main.tex:188`); unused guard $d<.25$ (`sign.tex:156`); Abstract "specified polynomial" & provisional input mention (`main.tex:43-45`); $\gcd(P,J_0)=1$ and lifted $W_p$ (`main.tex:135, 151`); unused spectral remark (`bounce.tex:40-44`); omitted elliptic substitution for libration separatrix (`bounce.tex:682-691`); local reuse of $h(r), \rho$ (`bounce.tex:209, 693`).
- **Code/Harness ES-11 to ES-18 (all defensive/portability only, zero soundness impact):** `_Static_assert` checks `long` shift rather than `Wide` (`orbits.h:13`); nonnegative assumption in `(E.b.h.l-err)/2` and `b.h.l/2` (`orbits.h:90, sign.c:44`, numerically $>0.02\gg 5.5\cdot 10^{-5}$); unary `-quo(...)` trap guard (`orbits.h:16`); `thirds` tightening without `iv()` check (`sign.c:65-66`); `maxball(..., 1/10)` could add upper-bound `CHECK` (`sign.c:82`); `poly_eval` checks `|x|<1` rather than `|x|+h<=1` (`sign.c:93`, satisfied at all call sites); macOS/Homebrew/user-path hardcoding (`native/check.py:55`, `verify/reproduce.sh:17,35`); `verify/check.py:111` regex ignores TeX comments (fails closed only).

---

## 4. Native C FLINT/Arb Code Audit & Independent mpmath Verification

### 4.1 Line-by-Line Code Audit Summary (`0 F, 0 SG, 0 LRG, 0 FS, 8 ES`)

| Module / Component | Lines Audited | Verdict | Verified Properties |
|---|---:|---|---|
| `native/balls.h` | 61 | **PASS** | 64-bit `long` assert; checked arena `CAP=131072`; outward `upper`/`lower`/`rounded` (`ARF_RND_CEIL`/`ARF_RND_FLOOR` + `<2^62` finite check); `divide`/`root` reject 0/negative/NaN; `flint_set_num_threads(1)` + getter `CHECK`; exact `Y0, Y, Q0`. |
| `native/orbits.h` | 168 | **PASS** (`ES-11..13`) | Outward signed $2^{-40}$ fixed-point arithmetic (`dn`, `up`, `quo`, `dl`, `du`, self-checking `isqrt`, `rsqrt`); exact `175/10^7` curvature error budget; sound `star(s)` quadratic remainder (`a/2-1, b/2+1` for all signs); exact-square `ends` + `shift` ($\pm 55/(2\cdot 10^6)$); `curvature` interior node rounding `(diff+5)/6`; monotone `flight` CDF `lo[j]/(lo[j]+hi[n]-hi[j])`; sound `pole` bisection including circle-crossing panel ($1062/512 < a_c < 1063/512$). Identical SHA-256 to `v3` verified (`--with-inputs`). |
| `native/sign.c` | 406 | **PASS** (`ES-12,14..16`) | Exact divided differences `mean_curv`/`thirds` + opposite-corner monotonicity in `partial`; Chebyshev $T_j, T_j'$ recurrence + $|T_j''|\le j^4$ Taylor remainder + exact 169-node Gauss–Legendre (deg $\le 336 \le 337$); both `twist` branches including exact arcsine-IBP diagonal cancellation (`q=7/100, d=251/6000, e=1/120`); sound MVT Lipschitz `f_coeff`; `panel` checks $b<3.2$, last-panel `hull(0,mass)`, outward $\kappa$ with near-axis `guard`, `probe` direct cosine transform; sound 24-sector `disc4` & signed `hi`/`lo` weight multiplication in `addpanel`; exact `d9bound`, `normalize`, `co` vs `end` signed twist check, outward integer `emit`, exit `flint_get_num_threads()==1`, all 9 negative controls. |
| `native/check.py` | 82 | **PASS** (`ES-17`) | `-std=c11 -O3 -Wall -Wextra -Werror -ftrapv -fno-modules -fno-fast-math`; `nm -u` strict allowlist + prefix filter (57 symbols verified, **0 direct `libm` symbols**); `otool -L` verified **exactly 2 libraries** (`libflint.24.0.dylib`, `libSystem.B.dylib`); `_sin` and `libm.dylib` synthetic rejections verified; byte-identical 128- & 192-bit `results/sign.log` verified. |
| `verify/reproduce.sh` & `verify/check.py` | 70 + 171 | **PASS** (`ES-17,18`) | Offline, serial, package-local scratch cleaned on exit, closed SHA-256 package + 68 pinned read-only inputs + `v3` header/`f.dat` parity + double fresh 3-pass TeX build byte-identical to archived PDF + 0 warnings + grayscale raster check. |

### 4.2 Direct Binary Import Check (`unblinded/nm_otool_audit.log`)
- **`otool -L` (both `sign-128` and `sign-192`):** `/opt/homebrew/opt/flint/lib/libflint.24.0.dylib` and `/usr/lib/libSystem.B.dylib` only.
- **`nm -u` (both `sign-128` and `sign-192`, identical 57 symbols):** 38 FLINT/Arb/Arf/Fmpz calls (including `_flint_set_num_threads`, `_flint_get_num_threads`, `_arb_hypgeom_legendre_p_ui_root`, `_arb_sin_pi`, `_arb_cos_pi`), 7 Darwin/compiler-rt symbols (`___chkstk_darwin`, `___divti3`, `___udivti3`, `___stack_chk_*`, `___std{err,out}p`), 12 C stdio/stdlib calls. **Zero `libm` symbols (`_sin`, `_cos`, `_sqrt`, `_pow`, `_log`, `_exp`, etc.) and zero `float`/`double` types in source.**

### 4.3 Independent 22-Digit Python/mpmath Recomputation vs Native C FLINT/Arb (`unblinded/mpmath_recompute.log`)

*(Completely independent Lane–Emden $n=5/2$ Taylor+ODE solve + `native/cheb84.dat` + `native/f.dat`, zero shared C/FLINT/Arb code.)*

| Quantity | Independent mpmath (exact $k=1$ point arc) | Native C FLINT/Arb (`results/sign.log`, 128- & 192-bit) | Inclusion Check |
|---|---|---|---|
| $\|W_{\rm app}\|_X$ | `2.85669672805554051` | `[2.85669672, 2.85669673]` | **EXACT MATCH (9 digits)** |
| $a_c$ (last circle) | `2.0759125267951` | `(2.0759125255, 2.0759125285)` | **STRICTLY INSIDE** |
| Arc mass $\int d\sigma_\lambda$ | `34.77645805` | `(34.09, 35.47)` | **STRICTLY INSIDE (dead center)** |
| $\|b_{\rm u}\|_{Y_2}$ | `1.278692707` | `(1.23, 1.32)` | **STRICTLY INSIDE (dead center)** |
| $\max \kappa$ | `0.2508419985` | `< 0.261` | **STRICTLY BELOW** |
| $-\int \nu\,d\sigma_\lambda$ vs endpoint | `19.7411766293` vs `19.7411766293` (rel err `1.47e-14`) | `[18.605510, 20.911096]` overlaps `(19.73, 19.75)` | **STRICTLY INSIDE** |
| Trial $G_{\rm u}$ ($\delta=0$) | `2.268132603` | `(2.08, 2.47)` | **STRICTLY INSIDE (dead center)** |
| Trial $D_{5,\rm u}$ ($\delta=0$) | `-0.03538360159` | `[-0.04170696, -0.02955773]` | **STRICTLY INSIDE (dead center)** |
| Unit $G_{\rm u}$ ($\delta=0.35$) | `[1.3373229, 3.4493355]` | `(1.19, 3.72)` | **STRICTLY INSIDE** |
| Unit $D_{5,\rm u}$ ($\delta=0.35$) | `[-0.09352028, -0.00571487]` | `[-0.10717839, -0.00120950]` | **STRICTLY INSIDE (< 0)** |
| Unit $D_{5,\rm u}$ ($\delta=0.40$) | `[-0.10528719, -0.00219286]` *(point arc, no $b_{\rm u}$/profile widths)* | `[-0.12041913, +0.00287997]` *(straddles 0 w/ widths)* | **STRICTLY INSIDE** |
| $\chi = 4\|H\|_X^2/\|g\|_w^2$ | `[0.301241812, 0.301419276]` | `[0.30124179, 0.30141928]` | **STRICTLY INSIDE** |
| **Physical $G$ ($\delta=0.35$)** | **`[0.12135754, 0.31338448]`** | **`[0.1085302, 0.3378723]`** | **STRICTLY INSIDE (> 0)** |
| **Physical $D_5$ ($\delta=0.35$)** | **`[-0.0007719512, -0.0000470617]`** | **`[-0.0008846904, -0.0000099602]`** | **STRICTLY INSIDE (< 0)** |
| Physical $\|D_9\|$ majorant | `3.48096e-10` | `[4.5293e-10, 4.5454e-10]` (`< 4.6e-10`) | **CONSISTENT** |
| Mutants (flip bare / drop im / drop field / min $\|R\|^4$) | `+1.3721 / +0.00343 / +0.03251 / +0.02376` | All strictly `> 0` | **ALL 4 CONFIRMED > 0** |

### 4.4 Isolated Replay Verification (`logs/replay_reproduce.log`)
Command: `sh verify/reproduce.sh --with-inputs --higher` run inside isolated `replay/frontier_c_d5_sign_and_beyond_bounce/` with read-only mirrored copies of all 68 pinned sibling input files:
- `PASS package files 29 receipt evidence 28` (pre- and post-run)
- `PASS read-only input hashes 68 and verbatim contract` (pre- and post-run)
- `128 bits` and `192 bits`: both `nm -u` (57 imports, 0 libm) & `otool -L` (`libflint.24.0.dylib`, `libSystem.B.dylib`) passed; `128-bit and 192-bit outward interval logs are byte-identical` and match `results/sign.log` byte-for-byte.
- `diagnostics/principal.py --compare`, `diagnostics/material.py`, `diagnostics/bounce.py`: all logs match byte-for-byte and reject all negative controls.
- Double fresh 3-pass `pdflatex` builds: `PASS fresh build first/second, PDF byte comparison`, `PASS zero final TeX warnings, missing characters and bad boxes`, 21 pages, 38 labels, 11 citations, 5 numbered statements, 28 equations, byte-identical PDF SHA-256 `b5de2432299b7d4c00484adf18abe5bdf1a442f992d0248ac38136a60c786d8a`.
- `PASS serial offline replay` (exit code 0, duration 30s).

---

## 5. Blind-vs-Unblinded Diff

| Item | Phase A (Strictly Blind) | Phase B (Unblinded) | Reason for Change / Confirmation |
|---|---|---|---|
| **LRG-1** (`bounce.tex:346-349, 397, 494-499`) | Flagged false interpolation $r_x^{7/10}|F_R|\lesssim A^{3/5}D^{2/5}$ & false `(4.8)` with explicit counterexample | **CONFIRMED & EXPANDED** to `diagnostics/bounce.py:74` | Author's own diagnostic script `diagnostics/bounce.py:74` encodes the exact same wrong formula `(1 + exponent) / 2 <= strong` instead of `1/2 + exponent <= strong`. |
| **LRG-2** (`sign.tex:75-78`) | Flagged undefined "probability correction" & omitted surface tail in $\|g_t\|_w^2 < .27787$ | **DOWNGRADED to FS-15** | Pinned predecessor `v1` (`frontier_c_fgr_gamma_positive/paper/main.tex:290-335, 420-450`) rigorously establishes the $L^2$-likelihood-ratio expectation difference $8.39\times 10^{-13}$ and surface tail $\le 8\times 10^{-31}$. |
| **LRG-3, LRG-4, LRG-5** (`material.tex`) | Flagged 3 local proof gaps | **UNCHANGED** | Confirmed real local gaps in `paper/material.tex`; `diagnostics/material.py` only tests algebraic polynomial identities. |
| **ES-1** (`material.tex:155-156`) | Flagged `\cite[Prop.~on the whole train]{14A}` | **UNCHANGED** | Still present in compiled `paper/main.pdf` (missed by `verify/check.py` because `\cite[...]{14A}` resolves cleanly). |
| **Native C FLINT/Arb & Replay** | Pending Phase B | **0 F / 0 SG / 0 LRG / 0 FS / 8 ES; FULL PASS** | Independent mpmath recomputation, `nm -u`/`otool -L`, and full `--with-inputs --higher` replay all verified cleanly. |

---

## 6. UTC Audit Timeline

| Event | UTC Timestamp | Evidence |
|---|---|---|
| Audit start & target START SHA-256 / `stat` pinned | `2026-12-20T02:33:32Z` | `hashes/START_SHA256.txt`, `hashes/START_STAT.txt` |
| Phase A (strictly blind) frozen, chmod `a-w`, & SHA-256 hashed | `2026-12-20T03:02:33Z` | `hashes/BLIND_FREEZE_SHA256.txt`, `blind/BLIND_VERDICTS.md` |
| Phase B unblinded (first non-TeX target files opened) | `2026-12-20T03:02:40Z` | `logs/timeline.log` |
| Isolated `replay/` populated & `reproduce.sh --with-inputs --higher` started | `2026-12-20T03:07:48Z` | `logs/replay_reproduce.log` |
| Isolated `reproduce.sh --with-inputs --higher` completed (`PASS`) | `2026-12-20T03:08:18Z` | `logs/replay_reproduce.log` |
| Target END SHA-256 / `stat` pinned & verified 100% identical to START | `2026-12-20T03:23:05Z` | `hashes/END_SHA256.txt`, `hashes/END_STAT.txt` |

---

## 7. Integrity & Hash Verification Tables

### 7.1 Frozen Phase A Blind Directory (`hashes/BLIND_FREEZE_SHA256.txt`, verified `OK` at END)

| File | SHA-256 |
|---|---|
| `blind/BLIND_VERDICTS.md` | `0b83bd7e6fdfb2cdbc139e8a93644a91e8d86269ceeda95d93b9ccded1c04e47` |
| `blind/blind_cylinder_test.log` | `3f6558c7a30a46b33ca3947fb2e0e4b7eb222fc6137000b3aa8f4300f1fda18f` |
| `blind/blind_cylinder_test.py` | `55a49e506dcfeda1e39a990adf284a03e34c488ccb03a80a1dbbf094b3e0396a` |
| `blind/blind_d5_neg_sim.log` | `2de2d12ca9f2960ca337bc3bdcc7ad07dd525971e454ecab231efc54e655d7e5` |
| `blind/blind_d5_neg_sim.py` | `3a192630a68fde43f13438035aa3c04e8097bb0e51870ec399b04596ee5323d3` |
| `blind/blind_math_checks.log` | `007633212745dbe05b9b0d35707e72058f701a23a3ac2d0daffd41b2eaf1deed` |
| `blind/blind_math_checks.py` | `1edd0d62db82441fafc49a72a13f425c9b0e7e8fb3fd31629cabd38fa1a2efdd` |

### 7.2 Target Directory START vs END Immutability Table (All 30 Files — 100% IDENTICAL)

| File (under `frontier_c_d5_sign_and_beyond_bounce/`) | Size (B) | UTC mtime | START & END SHA-256 | Match |
|---|---:|---|---|---|
| `HANDOFF.md` | 6910 | `2026-12-19T19:24:43Z` | `3f0f973d237a7eb26b6e0eed63b5ae7e4b08575d9ba66f556c52e222352917f4` | IDENTICAL |
| `PACKAGE.sha256` | 2447 | `2026-12-19T19:26:30Z` | `70976f3602451bec4c0dcd7add36def4c179bb7d1b9aba4d25de596125a773d2` | IDENTICAL |
| `STATUS.md` | 6631 | `2026-12-19T19:24:57Z` | `9de8b9bab5bb7075160d0c3ea4ed733561e914209996b932a9a27f991e9c3be7` | IDENTICAL |
| `diagnostics/bounce.log` | 505 | `2026-12-19T18:59:12Z` | `97360675c6d5b24bcbca5abda280061e60cadc870df5a6aa8d31a33f6460f2d4` | IDENTICAL |
| `diagnostics/bounce.py` | 6037 | `2026-12-19T18:59:12Z` | `a410df80636374864f57a34d8f0b998e65d854b6f72c1462f7c26ffabb13bf36` | IDENTICAL |
| `diagnostics/material.log` | 369 | `2026-12-19T19:12:37Z` | `ccb7ba8aed448d159775240dbe70effb649f0b1e631e10c78d964c854446707c` | IDENTICAL |
| `diagnostics/material.py` | 3070 | `2026-12-19T19:12:37Z` | `856be823c1dcfd0c6b5aeaf1e25fdb47c0f177884b13c42c9c32a471e98e4aed` | IDENTICAL |
| `diagnostics/principal.log` | 559 | `2026-12-19T19:11:06Z` | `192730075e9380f8ec31474c37a4922f3773b92c6bc783f8318a435bea1b1bcd` | IDENTICAL |
| `diagnostics/principal.py` | 4914 | `2026-12-19T19:00:56Z` | `a20fda5ac5660671fc2a34ff0f4e5fa55fa8ef94fbc5542fb8e7f5fd4aa6809f` | IDENTICAL |
| `diagnostics/principal16.json` | 7259 | `2026-12-19T18:59:49Z` | `447fb2fee8e5ab251dbc1588aad70f84b03f4675205963222039434dd557c548` | IDENTICAL |
| `diagnostics/principal24.json` | 15480 | `2026-12-19T18:59:52Z` | `10a8bfaafe22110a38bcd14ebab6dda5ba8b0b14bd8750049e59035ec3719ffa` | IDENTICAL |
| `milestone.json` | 12415 | `2026-12-19T19:26:30Z` | `ee1457809901bcff5731454a0543c5657e19dab56d2b2c08d67e4cdf1c07ed8d` | IDENTICAL |
| `native/balls.h` | 2852 | `2026-12-19T18:49:40Z` | `92cefe0ab3238f0fe6021c30fb7b1f41bc392f0355695051e4559c5b7187f837` | IDENTICAL |
| `native/cheb84.dat` | 2276 | `2026-12-19T18:47:52Z` | `c3b2802417c580f3d9bb4d52914775c1d9e60b708c02b558b1800c3341a7ca58` | IDENTICAL |
| `native/check.py` | 3706 | `2026-12-19T19:13:05Z` | `38061ffcd09ceab1321e71f2f509cf39a3fc3e85f952ce7680b2b2204eb2313f` | IDENTICAL |
| `native/f.dat` | 112 | `2026-12-19T18:51:13Z` | `a1564f8cdf7b001d01befa3c28c0f79d965065fa0c502129476ecbe5177a20cf` | IDENTICAL |
| `native/fit.py` | 1490 | `2026-12-19T19:00:37Z` | `a5c1727da5c9239813c83846c130925d22feaa1261ef265fbadc6e91375ce753` | IDENTICAL |
| `native/orbits.h` | 6657 | `2026-12-19T18:49:40Z` | `d9ca840311f5606431f3c888ebf0fef52c2ec219dcd1667afff949b22234a219` | IDENTICAL |
| `native/sign.c` | 17987 | `2026-12-19T19:13:05Z` | `4e8878f05f751fd9daa92b5caeeb57cedd046145c3ff1af2178b6e1666c88e05` | IDENTICAL |
| `paper/bounce.tex` | 34979 | `2026-12-19T19:00:07Z` | `6ab86e39adb1cbb5f4e60666f6f67629bbac3ec482344cde1f0ab87e1f6c6b8f` | IDENTICAL |
| `paper/main.pdf` | 485696 | `2026-12-19T19:24:58Z` | `b5de2432299b7d4c00484adf18abe5bdf1a442f992d0248ac38136a60c786d8a` | IDENTICAL |
| `paper/main.tex` | 14756 | `2026-12-19T19:13:39Z` | `7cde6c19ec6d6dcd9f294dbf5a8dab1eaf0279d4ea69a929ff41f136949616dd` | IDENTICAL |
| `paper/material.tex` | 10539 | `2026-12-19T19:13:39Z` | `95bda4c633b76d9a93caed2797669efe1f8ff1a3148dfa87177bb3e8d22ecc65` | IDENTICAL |
| `paper/sign.tex` | 15476 | `2026-12-19T19:13:39Z` | `025cf005e340b259a36829f403bba84479edfdddfd2efed1b4b200dc117642e0` | IDENTICAL |
| `results/sign.log` | 1386 | `2026-12-19T19:13:39Z` | `f1214c2abff75db656cecbcb944ac5622c3cb613973452247668537922ea0cf2` | IDENTICAL |
| `verify/AUDIT.md` | 6787 | `2026-12-19T19:25:55Z` | `8120d21745a30b177428dc6871fa7f37898969cdb4f5b45fee9c5f5d76f0698c` | IDENTICAL |
| `verify/INPUTS.sha256` | 8274 | `2026-12-19T19:04:19Z` | `1a888bed42882d39265a3ad9e3200399e9504528b9a351cad8ec7739b3803672` | IDENTICAL |
| `verify/build.log` | 297 | `2026-12-19T19:24:58Z` | `3e3bb9aa19ca42fac24e2b0bc1713a0ad1c193ab320e60053d208af6fa63136c` | IDENTICAL |
| `verify/check.py` | 7684 | `2026-12-19T19:04:48Z` | `a3365bbc1b3702c239bd45ed51dd4aa9aa13e08867c62d5074f35e1334155547` | IDENTICAL |
| `verify/reproduce.sh` | 2993 | `2026-12-19T19:13:05Z` | `291c266ab50aea9d6923937bc20ccf0511a6942b57c7b6bdba0fe3806c3371a0` | IDENTICAL |
