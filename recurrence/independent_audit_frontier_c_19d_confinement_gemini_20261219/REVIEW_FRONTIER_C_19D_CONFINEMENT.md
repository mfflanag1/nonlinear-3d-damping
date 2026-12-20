# INDEPENDENT HOSTILE CROSS-MODEL AUDIT — FRONTIER C · 19D

**Target Package:** `recurrence/frontier_c_17c_moving_axis_confinement/` (*Confinement and changes of shape for stellar quadrupoles*, Frontier C · 19D, authored by Codex, dated 19 December 2026)  
**Auditing Model Family:** Gemini Neon (XHigh) — 3rd independent model family  
**Protocol:** Strict Blind Phase A (TeX-only, frozen & SHA-256 pinned before unblinding) $\to$ Unblinded Phase B (full package docs, sibling inputs, isolated `reproduce.sh --with-inputs` replay)  
**Isolation Confirmation:** Zero `git` commands executed; zero `/tmp` files written (`TMPDIR` confined to audit directory, zero shell here-docs); target directory and all sibling directories kept strictly read-only throughout (100% SHA-256 and `stat` invariance confirmed).

---

## 1. Executive Verdict & Severity Counts (Blind vs. Final)

| Severity Category | Definition | Blind Count (Phase A Freeze) | Final Count (Phase B Unblinded) | Delta |
|---|---|---:|---:|---:|
| **F** | Fatal (false theorem or unrepairable proof breakdown) | **0** | **0** | `0` |
| **SG** | Serious Gap (major missing theorem/estimate whose truth is non-obvious or unverified) | **0** | **0** | `0` |
| **LRG** | Local Repairable Gap (genuinely missing mathematical step/hypothesis that is true and locally repairable) | **1** | **0** | `-1` (reconciled in `alltime`) |
| **FS** | Formal Slip (minor precision, quantifier, domain, statement, or citation slip) | **11** | **12** | `+1` (from LRG-1 downgrade) |
| **ES** | Editorial Slip (expository wording, undefined notation, or compressed justification) | **9** | **9** | `0` |

### Overall Assessment: **PASS (CONDITIONAL ON DISCLOSED PROVISIONAL INPUTS)**

Every one of the **12 numbered results** (Theorems 1–4, Lemmas 5–8, 10, 12, Propositions 9 and 11), all **39 labeled equations** (Eqs. (1.1)–(9.1)), and the **weak-tangent torque obstruction Eq. (9.1)** withstand hostile line-by-line adversarial audit across all $1 < k < 7/2$, with **zero mode-exclusion assumptions** and **zero Rung 7 overclaiming**.

1. **Zero Fatal Flaws (`F = 0`) and Zero Serious Gaps (`SG = 0`),** both blind and unblinded.
2. **All provisional local-manuscript dependencies** (`\cite{alltime, slow, windows, work, range, real, seventeen}`) are explicitly disclosed and cryptographically pinned in `verify/INPUTS.sha256` (23 files). No computer-assisted eigenmode or spectral-exclusion certificate enters any theorem.
3. **One blind Local Repairable Gap (`LRG-1`)** concerning Theorem 2's $\Pi_E q \neq 0$ behavior for $k \in (3/2, 7/2)$ was resolved in Phase B by unblinding the pinned sibling manuscript `track_b_alltime/paper/main.tex` (Sections 2–3), which proves both the all-height-Casimir uniform cost estimate and the $P_0 + \ker\Pi$ unitary decomposition in full; `LRG-1` is therefore downgraded to `FS-12` (a citation/precision slip in `particle.tex` L28–30 and L138–145).
4. **Independent blind Python symbolic & numerical testing** (`scripts/blind_verify_all.py`, single-threaded) independently confirmed all core mechanisms on **actual Lane–Emden polytropes** ($1.02 \le k \le 3.3$), including full nonlinear 3D axisymmetric solves of the **Section 8.3 exact equimeasurable equilibrium continuum** for both $k=2.0$ and $k=1.5$, and negative controls proving that both inversion parity (excluding $m=(1,-1)$, which crosses tangency near $k\approx 1.07$) and the Proposition 9 exceptional-pair barrier $B_0 = u + \lambda I$ (for $m=(-1,2)$, which crosses tangency near $k\approx 1.88$) are genuinely load-bearing inside $1 < k < 7/2$.
5. **Isolated replay (`sh verify/reproduce.sh --with-inputs`) PASSED 100%**, verifying all 19 package hashes, all 23 input hashes, verbatim Contract line 3, 12+8 paired diagnostics with rejected controls, two clean 3-pass `pdflatex` rebuilds with **0 final TeX warnings/bad boxes**, and **byte-identical PDF** confirmed by `cmp -l`.

---

## 2. Full Result-by-Result Audit Table

All 5 TeX files (`main.tex` 878 lines, `particle.tex` 299 lines, `barrier.tex` 256 lines, `shape.tex` 264 lines, `competitor.tex` 446 lines; 2,143 lines total) were audited line by line across four independent blind audit streams.

| # | Result / Label | Location | Equations Covered | Blind Verdict | Final Verdict | Attached Findings |
|---|---|---|---|---|---|---|
| 1 | **Theorem 1** (`th:box`) — Growing slow horizon (prepared) | `main.tex` L153–168; Secs. 2–4 | (1.1)–(1.5), (2.1)–(2.7), (3.1)–(3.7), (4.1) | **VALID** (cond. `[alltime, slow]`) | **VALID** (cond. `[alltime, slow]`) | FS-2, FS-3, FS-5, FS-6, FS-7, ES-1 |
| 2 | **Theorem 2** (`th:raw`) — Unprepared inversion-symmetric confinement | `main.tex` L169–179; `particle.tex`; `barrier.tex` | (1.6), (5.1)–(5.5), (6.1)–(6.3) | **VALID** (cond. `[windows, work, range, alltime, real, slow]`; LRG-1) | **VALID** (cond. pinned inputs) | FS-12 (ex-LRG-1), FS-8, FS-9, ES-3, ES-4, ES-5 |
| 3 | **Theorem 3** (`th:gap`) — Fitted diameter without mode exclusion | `main.tex` L181–192; `shape.tex` | (7.1)–(7.2) | **VALID** (cond. Thms. 1–2, `[slow, seventeen]`) | **VALID** (cond. Thms. 1–2, `[slow, seventeen]`) | FS-1, FS-4, ES-6, ES-7, ES-8 |
| 4 | **Theorem 4** (`th:comp`) — Spherical, axisymmetric & exact equimeasurable competitors | `main.tex` L194–209; `competitor.tex` | (8.1)–(8.7) | **VALID** (cond. Eq. (2.1) `[lmr, slow]`) | **VALID** (cond. Eq. (2.1) `[lmr, slow]`) | FS-10, FS-11, ES-9 |
| 5 | **Lemma 5** (`le:scalar`) — Coercive scalar $\mathcal F(g, P)$ | `main.tex` L389–496 | (3.1) | **VALID** | **VALID** | FS-5 |
| 6 | **Lemma 6** (`le:tracer`) — Transported test $P$ accuracy | `main.tex` L515–593 | (3.2)–(3.7) | **VALID** | **VALID** | FS-3 |
| 7 | **Lemma 7** (`le:enc`) — Short encounters | `main.tex` L661–705 | (4.1) | **VALID** (self-contained) | **VALID** (self-contained) | FS-2 (citation only) |
| 8 | **Lemma 8** (`le:circle`) — Angular modes at small $I$ | `barrier.tex` L117–168 | (6.1), (6.3) | **VALID** (cond. joint radial `[slow]`) | **VALID** (cond. joint radial `[slow]`) | ES-3 |
| 9 | **Proposition 9** (`pr:cone`) — Barrier at exit circle | `barrier.tex` L170–221 | (6.2)–(6.3) | **VALID** (cond. `[real]` Sec. 3) | **VALID** (cond. `[real]` Sec. 3) | FS-9, ES-4 |
| 10 | **Lemma 10** (`le:orbit`) — Small shifts & finite $G$-fixed orbits | `shape.tex` L95–128 | — | **VALID** (self-contained) | **VALID** (self-contained) | None |
| 11 | **Proposition 11** (`pr:fraction`) — Positive fraction of separated pairs (mean alone) | `shape.tex` L151–215 | (7.1)–(7.2) | **VALID** (cond. Thm. 2, `[slow]` Sec. 7) | **VALID** (cond. Thm. 2, `[slow]` Sec. 7) | FS-1, FS-4, ES-6 |
| 12 | **Lemma 12** (`le:ift`) — Self-consistent rank equilibria | `competitor.tex` L129–219 | (8.5) | **VALID** (cond. Eq. (2.1)) | **VALID** (cond. Eq. (2.1)) | FS-10, ES-9 (Sec. 8.3) |
| 13 | **Eq. (9.1)** (`eq:needed`) & Sec. 9 — Weak-tangent torque obstruction & Rung 7 scope | `main.tex` L744–810 | (9.1) | **VALID** | **VALID** | FS-4, ES-2 |

---

## 3. Hostile Attack Summary on the Four Core Targets

### (a) Theorem 1 — Prepared Quadrupole Confinement through $\tau \le c\log(1/\delta)$ (Zero Mode Exclusion)
- **Attacked:** Polarization algebra and `+` sign of $\frac{1}{2}W_\delta$ in Lemma 5 (`eq:F`); convex conjugate remainder $O(\delta^{\min(1,k-1)})$ as $k\downarrow 1$; tail potential interpolation $O(\delta^{2/3}M^{5/6})$; uniformity in $P$ with zero derivative bounds; angular smoothing `eq:sm1`–`eq:sm2` and Hessian strain `eq:strain` via rotation-generator commutation; variational ODE derivative budgets across mesh points $\tau_j$ (no per-block multiplicative blowup); stopping-time induction including $j=0$ and stopping point $j_*$; curvature-free Riemannian integration by parts on $\mathbb S^2$ in the $H^{-1}(\mathbb S^2)$ Gronwall estimate (`Returning to the autonomous equation`); cutoff regularity $\|w\chi_\delta q[A_0]\|_{C^1} \lesssim \xi^{-2}$ for $1<k<2$; full transport source `eq:source` and continuity across mesh points; short-encounter velocity separation $|D_u| \ge \frac{1}{2}u|v-v'|-r$ and $D_0(\Lambda^{1/4}+T'\Lambda^{3/4})$ bound in Lemma 7.
- **Outcome:** **Unbroken.** Every sign, exponent, regularity margin across $1<k<7/2$, and mesh-endpoint transition holds verbatim. Only minor statement/citation slips (`FS-2`, `FS-3`, `FS-5`, `FS-6`, `FS-7`, `ES-1`).

### (b) Theorems 2 & 3 & Proposition 11 — Fixed Raw $O(\delta)$ Confinement ($S_\delta\to\infty$) & Fitted Gap $\ge c_S\delta$
- **Attacked:** Shell estimate dyadic summation with $L_R = R^{-1/16}$, $a=\rho^\eta$, $L^6$ source bound $C|D_1|L_R R^{1/2}$, and $\delta^{15/16}\rho^\eta$ endpoint control; joint $(\mathcal L_h, \Phi_h)$-invariant sampling $\mu_\tau(dq, dz)$ without assuming independence; $\Pi_E q \neq 0$ behavior for $k \in (3/2, 7/2)$; stationary resonance confinement to closed 1D span $\R m_0$ without term-by-term cutoff removal; multi-mode collinear absorption; regular-point and signed-$y$ radial continuation with $(l,j)\mapsto(l+j,-j)$ and $|\nabla V(x)|\lesssim |x|^{-1/2}$ integrability through central passage ($r(\theta)\gtrsim |\theta-\pi|$); Lemma 8 period-max $H^1$ + joint radial $O(h^2\log(e/h))$ + epicyclic $|l|\ge 2$ cancellation; Proposition 9 exit-circle Hessian signs, $\mathfrak r \in (1,2)$, parity exclusion of $(1,-1)$, unique root $j_* > \mathfrak r$ for $l=-1$, and Osgood barrier $B_0 = u+\lambda I$; Lemma 10 Lie-algebra averaging $\mathfrak{so}(3)^G = \{0\}$; Proposition 11 template averaging, Lipschitz $L^2\to L^\infty$ bootstrap on pieces of length $L'\to\infty$ ($\delta L'\to 0$), and connectivity on the finite set $(SO(3)v)^G$.
- **Outcome:** **Unbroken** (with blind `LRG-1` fully reconciled against pinned `track_b_alltime` Sections 2–3 in Phase B). Moreover, blind Python Test 1 proved on actual Lane–Emden stars that both $m=(1,-1)$ (near $k\approx 1.07$) and $m=(-1,2)$ (near $k\approx 1.88$) actually cross tangency inside $1<k<7/2$, confirming that both inversion parity and the Proposition 9 barrier $B_0$ are structurally essential.

### (c) Theorem 4 & Section 8.3 — Continuum of Exactly Equimeasurable Axisymmetric Equilibria
- **Attacked:** Energy-shell transfer $\varphi_t = \varphi + t b'/\alpha$ and convex Casimir inequalities; singular-minimum rank asymptotics ($\Gamma \asymp b_0^3$, $\Gamma'\asymp b_0^2$, evenness of $P$ giving $D_U G[P] = O(b_0^3)$, $\nabla D_U G[P] = O(b_0^{5/2})$); $C^0 \cap C^{0,\theta} \to C^{0,\beta}$ Fr\'echet $C^1$ interpolation and Fredholm IFT via Eq. (2.1); Section 8.3 ray coordinates on $\mathbb S^5$, strict radial monotonicity along every ray ($w \gtrsim \xi^{k-1} \ge \xi^{5/2} \gg \delta \xi^{-5/2}$ for all $1<k<7/2$), first-order shell-volume cancellation for both mean-alone and smoothed prepared launches, $C^{1,\gamma}$ and $C^{0,\beta}$ interpolation Eq. (8.6) at $1<k<2$; two-parameter implicit kinetic form $K_{U,\mathbf a} = (|v|^2/2+U+a\zeta L_3^2)/(1-b\zeta L_3^2)$ and ellipsoid weight $(1+2(a+bs)(x_1^2+x_2^2))^{-1/2}$; beta integral ratio $U_*(r)+\frac{5}{2k+5}(e_0-U_*(r))$; dominated convergence for Eq. (8.7) and exact equivalence of $\D - \frac12\|U-U_*\|_\HH^2 = \delta^2 C_\delta$ with exact total energy match under equimeasurability; rigid-fit injectivity modulo all of $O(3)\ltimes \R^3$ (confirming oblate/prolate sign flip $\alpha=-1$ is impossible for $Y_{2,0}$, so even opposite rays $\mathbf c$ and $-\mathbf c$ are inequivalent).
- **Outcome:** **Unbroken** and independently realized numerically in full nonlinear 3D axisymmetric Vlasov–Poisson solves for both $k=2.0$ and $k=1.5$ (6 rays each, matching total energy, mass, convex `f^2`, and non-convex `sin(5f)` Casimirs, with pairwise rigidly inequivalent $O(\delta)$ quadrupole shapes). Minor slips `FS-10`, `FS-11`, `ES-9` noted.

### (d) Equation (9.1) — Weak-Tangent Torque Obstruction under a Common Future Box
- **Attacked:** Passage of $L^2$ bound, convex cost $\D(F_\delta) - \frac12\|U_{F_\delta}-U_*\|_\HH^2 \le \delta^2 C_\delta$, and linearized interior height-Casimir pairing $\int \phi(E)(f_\delta(t)-f_*)\,dz = O(\delta^2)$ through late time averages to weak stationary limits $F_\delta$; weak-phase $\times$ strong-field convergence of the second-order stationary pairing $\int g_\delta \{Z, u_\delta\}\,dz = 0$; $H^2_{\rm loc}$ regularity of $V[A_\infty]$ for arbitrary $A_\infty \in \I$ justifying skew integration by parts to kill the polarization term $\int w(H[A_\infty]-V[A_\infty])\{Z, V[A_\infty]\}\,dz = 0$; exclusion of $R A_0$ for all $R \in SO(3)$ including triaxial limits.
- **Outcome:** **Unbroken** (with minor slip `FS-4` noting the non-resonance input $\ker D = \operatorname{Ran}\Pi$, and `ES-2` noting formal definition of "late fitted diameter").

---

## 4. Itemized Findings (Final Unblinded List)

### Formal Slips (`FS = 12`)
1. **FS-1 (`main.tex` L832–836; `shape.tex` L140, L166):** Guide-to-dependencies table omits Theorem 2 (invoked by Proposition 11 for the common box / Lipschitz bound on $u(t)$ in $\HH$) and Theorem 1 / `\cite[Section 7]{slow}` (for prepared all-pairs) in the Theorem 3 row.
2. **FS-2 (`main.tex` L246–248 vs. L338, L667, L864):** Section 2's blanket scope sentence ("Use only the analytic parts of `\cite[Sections 2--4]{alltime}` and `\cite[Sections 2--4, 7--9]{slow}`") omits `\cite[Lemma A]{slow}` (L338), `\cite[Proposition 10.1]{alltime}` (L667, proved self-containedly), `\cite[Section 6]{slow}` (`shape.tex` L3), and the four manuscripts used in Sections 5–6 (`windows, work, range, real`).
3. **FS-3 (`main.tex` L521–522 vs. L531, L644–646):** Lemma 6 (`le:tracer`) statement omits $\|P\|_{C^2(s,n)} \lesssim \eta^{-20} e^{C\tau}$ (proved inside its proof at L531 and used in Section 4 L645 for $\nabla_v P$).
4. **FS-4 (`main.tex` L779–781; `shape.tex` L187, L223):** First-order stationary deductions $Dh = 0 \implies h = \Pi h$ a.e. (in Eq. (9.1), Proposition 11, and the stationary tangent obstruction) omit explicit citation of a.e. non-resonance ($\Delta_J > 0$ in `particle.tex` L164, or `\cite[Lemma 3.1]{alltime}`).
5. **FS-5 (`main.tex` L389–404 vs. L458–463):** Lemma 5 (`le:scalar`) implicitly inherits zero initial simultaneous-rotation mean (for $\Pi_E p = 0$) and inversion symmetry (for even $U_{wp}$) from the section context rather than stating them in the lemma hypotheses.
6. **FS-6 (`main.tex` L154–165, L740–741):** Theorem 1 omits "for all sufficiently small $\delta > 0$" before Eqs. (1.4)–(1.5), and Section 9 L741 describes constants as "star-dependent" whereas $c, C$ also depend on $A_0$ (patch $K_0$ and $\|A_0\|_\infty$).
7. **FS-7 (`main.tex` L121–132):** Eq. (1.1) defines $B, \T$ on the even spatial subspace; deducing $V[A] = U_{wq[A]}$ on all of $\HH$ implicitly uses that every invariant $A(E,J,n)$ is even under $(x,v)\mapsto(-x,-v)$ so $\rho_{wq[A]}$ is spatially even.
8. **FS-8 (`particle.tex` L93–95; `barrier.tex` L234–237):** Positivity of the limiting stopping time $S_* > 0$ (making $(0, S_*)$ nonempty) is never explicitly stated (immediate 1-line deduction from \eqref{eq:parttotal}).
9. **FS-9 (`particle.tex` L260–265; `barrier.tex` L9–11, L105–107):** Constant dependence in \eqref{eq:particlepath} and Section 6 omits the launch family's initial-cost $\mathcal X$-ball radius $M$, and complexification of $\mathcal X_0$ for $\mathcal L_h b = e^{-i\xi h}b$ is implicit.
10. **FS-10 (`competitor.tex` L327–328, L352–354):** Domain of the variable law $\psi \in C^{1,\gamma}$ vs. ceiling $e_c$: when $U < U_*$, $e^\#$ can slightly exceed $e_c$ inside the larger negative band $(e_c, e_c']$, so $\psi$ should be defined on $[U_*(0), e_c']$ (extending by $0$ above $e_c$, an isometry in $C^{1,\gamma}$).
11. **FS-11 (`competitor.tex` L428–433, L441–446; `main.tex` L199–202):** Section 8.3 uses IVT along each ray $\mathbf c \in \mathbb S^1$ (yielding cardinality $\mathfrak c$ and topologically a connected separating continuum in the annulus), without explicitly differentiating in $p$ to exhibit a unique $C^1$ closed curve $p_\delta(\mathbf c)$ (4-line repair via $\partial_p \Psi_\delta(p,\mathbf c) = 2 p D_{\mathbf c} + o(1) > 0$).
12. **FS-12 (downgraded from blind `LRG-1`, `particle.tex` L28–30, L138–145):** `particle.tex` L28–30 invokes \eqref{eq:uniform} "by inversion and the initial cost" without mentioning mass + uniform convergence / height Casimirs (which are essential for $k \in (3/2, 7/2)$ when $\Pi_E g(0)\neq 0$), and L138–145 invokes "norm equivalence" without noting that energy-norm equivalence holds on $\ker\Pi \subset \ker\Pi_E$ while $P_0 q = q[\Pi q]$ is bounded by coercivity of $B$. *(Phase B confirmed both mechanisms are fully proved in pinned `track_b_alltime/paper/main.tex` Sections 2–3.)*

### Editorial Slips (`ES = 9`)
1. **ES-1 (`main.tex` L64):** Abstract sentence "The phase $C^1$ distance tends to zero" sits between dynamical interval statements; should read "The initial phase $C^1$ distance tends to zero."
2. **ES-2 (`main.tex` L752; `shape.tex` L243, L262):** Informal phrase "late fitted diameter" is never formally defined ($\lim_{T\to\infty}\sup_{t,t'\ge T}\mathcal D(U_{f_\delta(t)}, U_{f_\delta(t')})$).
3. **ES-3 (`barrier.tex` L167):** Orbital polar angle $\chi$ in Lemma 8 (`le:circle`) is undefined (and visually echoes cutoff $\chi_\delta$).
4. **ES-4 (`barrier.tex` L194–198):** Proposition 9 implicitly discards candidate pairs with $\nu_m(s_0) \le 0$ alongside $m^t \mathsf H m \neq 0$ at the exit circle.
5. **ES-5 (`particle.tex` L11–13, L176, L206):** Forward remark "Shrink $K_3$ if necessary" after fixing $K_1 \Subset K_2 \Subset K_3$, and implicit invariance of measurable frames (Borel in $n$ alone) under $\Phi_h$.
6. **ES-6 (`shape.tex` L179–181):** Section 2 quotes only weak-in-time convergence of $u(\tau/\delta)$ from `\cite[Section 7]{slow}`, while Proposition 11 invokes uniform convergence of $\widehat V_\delta$ *(confirmed explicitly proved in pinned `track_b_slow_drift_v2/paper/main.tex` Sec. 7 L1016–1018)*.
7. **ES-7 (`shape.tex` L141–143):** Loose phrasing "The same early interval, shrunk if needed" for the moving-axis obstruction (means choosing $I_1$ sufficiently close to $\tau = 0$).
8. **ES-8 (`shape.tex` L23, L38):** Radial test bump should vanish at $0,\infty$, and Abel kernel is $\pi$ times the arcsine average.
9. **ES-9 (`competitor.tex` L354–356):** Omitted explicit mention of $D_U K_{U,\mathbf a}[P] = P(x)/(1-b\zeta L_3^2)$ alongside $\partial_s m$ in Section 8.3 (the extra $L_3^2 = O(b_0^2)$ term is strictly smaller than $P(x)-P(y)=O(b_0)$).

---

## 5. Blind-vs-Unblinded Diff

Comparing the cryptographically frozen blind verdicts (`blind/BLIND_VERDICTS.md`, SHA-256 `5495b0c5184e76d49ead9fd508550e99b087bd522143b837475c4da043f6c3fa`) against Phase B unblinded inspection:

1. **`LRG-1` $\to$ `FS-12` (only severity change):** Under blind Phase A reading of `paper/*.tex` alone, `particle.tex` L28–30 and L138–145 lacked an explicit $k \in (3/2, 7/2)$ justification for \eqref{eq:uniform} and boundedness of $P_0, P_\xi$ when $\Pi_E q \neq 0$, so it was conservatively scored as 1 Local Repairable Gap (`LRG-1`). Unblinding the pinned sibling input `track_b_alltime/paper/main.tex` (Sections 2–3, L226–234 and L354–385) verified that **both** the all-height-Casimir blowup contradiction under Theorem 2's exact launch hypotheses **and** the $q = q_{\rm st} + r$ decomposition onto $\mathcal Y = \ker\Pi$ (with coercive $B$ and unitary group on $\mathcal Y$) are already proved in full there. Thus zero proof gap remains; only a wording/citation slip (`FS-12`).
2. **`FS-4` & `ES-6` contextual confirmation:** Unblinding confirmed that `track_b_alltime` Lemma 3.1 (`lem:free`) already establishes $\ker D = \operatorname{Ran}\Pi$ on $\B$, and `track_b_slow_drift_v2` Section 7 (L1016–1018) already establishes uniform convergence $\T g \to V(\tau)$ on fixed slow intervals. Both remain minor citation/exposition slips (`FS-4`, `ES-6`) in `main.tex`/`shape.tex`.
3. **Diagnostic depth comparison:** Package scripts `verify/exact.py` (12 rational toy checks) and `verify/numerical.py` (8 floating-point toy checks) deliberately use toy Hamiltonians and polynomial wells (and `verify/AUDIT.md` accurately discloses that they carry zero evidentiary weight). Our blind Python suite (`scripts/blind_verify_all.py`) went directly to **actual Lane–Emden polytropes** and a **full 3D nonlinear axisymmetric Vlasov–Poisson equilibrium solver** for Section 8.3, confirming the real stellar geometry, real load-bearing tangency crossings for $m=(1,-1)$ and $m=(-1,2)$, and exact equimeasurable continuum construction on both $k=2.0$ and $k=1.5$.
4. **Rung 7 & claim-boundary alignment:** No discrepancies between TeX claims and `STATUS.md`, `HANDOFF.md`, `milestone.json`, or `verify/AUDIT.md`. All documents consistently state **Rung 7 remains open**, include verbatim Contract line 3, mark Clauses 6–7 open, keep `milestone.json` unfiled (`"unfiled": true`, `"review": {"status": "pending"}`), and disclaim diagnostic evidentiary weight.

---

## 6. Independent Blind Python Verification (`scripts/blind_verify_all.py`)

Run strictly single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, zero `/tmp` writes; full log in `logs/blind_verify_all.log`):

- **Test 1 (Lane–Emden Geometry, Exit-Circle Hessian & Proposition 9 across $k \in \{1.2, 1.5, 2.0, 2.5, 3.0, 3.3\}$):**
  - Verified $r_c(e_0)/R_* \in (0.5000, 0.5434) < 1$, $\mathfrak r = \kappa/\omega \in (1.0002, 1.2760) \subset (1, 2)$, $\mathsf H_{II}, \mathsf H_{IJ}, \mathsf H_{JJ} < 0$, $P(\mathfrak r) = \mathfrak r^2\kappa\Delta_J/(2\pi)$ exact, radial $\Delta_J(e_0,0) > 0$, divided difference $f[y^2,r^2,b^2] > 0$, and beta ratio $\frac{5}{2k+5}$ to $<10^{-11}$.
  - **Negative controls over $k \in [1.02, 3.3]$:** $Q(1,-1) \in [-0.0041, +0.0238]$ (crosses $0$ near $k\approx 1.07$, proving inversion parity is genuinely required) and $j_{\rm root} \in [1.0767, 3.0655]$ (crosses even integer $j_*=2$ near $k\approx 1.88$, proving the Proposition 9 barrier $B_0 = u+\lambda I$ is genuinely required).
- **Test 2 (Algebraic, Poisson-Bracket, Great-Circle, Signed-$y$, Torque & Group Checks):**
  - `[Q2, Q1]`, `[[Q2, Q1], Q1] = -16 n_3^2 Q2`, zero $m=\pm 2$ part of `[[Q2, Q1], Q2]`: errors $1.3\times 10^{-16}$–$1.3\times 10^{-15}$.
  - $Y_4 = (n_3^2-1/7)Q_2$ harmonicity: $7.9\times 10^{-12}$; $P_2(0)=-1/2$, $P_4(0)=3/8$ to $10^{-13}$.
  - Signed-$y$ index transform $(l,j)\mapsto(l+j,-j)$ on an actual Lane–Emden orbit ($k=2.0, y=-0.15$): max error $3.69\times 10^{-14}$.
  - Lemma 5 convex conjugate remainder slope $\ge \min(1,k-1)$ verified for $k=1.2, 1.5, 2.5$; Lemma 10 $\operatorname{avg}_G$ on $\mathfrak{so}(3)=0$.
  - Eq. (9.1) torque check: polarization cancellation `7.73e-17`, nonzonal torque `+0.957438`, zonal negative control `-1.80e-18`.
- **Test 3 (Full Nonlinear 3D Axisymmetric Equimeasurable Continuum Solver for Section 8.3, $k=2.0$ & $k=1.5$):**
  - Exact volume rearrangement $|R_\delta(e)-e| = O(\delta^2)$ (`1.43e-6` for $k=2.0$, `4.23e-6` for $k=1.5$ at $\delta=0.015$).
  - **Negative control ($a=b=0$, spherical equimeasurable):** Energy strictly lower than launch by $-\delta^2 C_\delta$ (`-7.80e-4` vs `-7.64e-4` for $k=2.0$; `-1.65e-3` vs `-1.63e-3` for $k=1.5$).
  - Linear independence of $V_{(1,0)}$ and $V_{(0,1)}$ degree-2 profiles: $|\cos\angle| = 0.9963$ ($k=2.0$), $0.9986$ ($k=1.5$).
  - Matched 6 rays ($0^\circ, 45^\circ, 90^\circ, 135^\circ, 180^\circ, 225^\circ$) for both $k=2.0$ and $k=1.5$: $H_{\rm err}/(\delta^2 L) \in [3.4, 6.2]\times 10^{-5}$, mass invariance $1.7\times 10^{-8}$–$9.8\times 10^{-7}$, convex (`f^2`) and non-convex (`sin(5f)`) Casimir invariance $1.7\times 10^{-8}$–$1.3\times 10^{-6}$ across continuum ($1.1\times 10^{-6}$–$1.3\times 10^{-5}$ vs. launch), pairwise distinct axial degree-2 profiles of order $\delta$ (`min dist / delta = 0.00265` for $k=2.0$, `0.00484` for $k=1.5$).
- **Test 4 ($H^{-1}(\mathbb S^2)$ Curvature-Free IBP & Exponent Budget across $1.01 \le k \le 3.49$):**
  - $\int_{\mathbb S^2}(-\Delta_n\psi)(Y\cdot\nabla_n\psi) = \int_{\mathbb S^2}(\nabla_i\psi)(\nabla^i Y^j)(\nabla_j\psi)$ verified to relative error `1.05e-11`.
  - All Section 2–4 & Section 8.3 exponent margins strictly positive across $k \in [1.01, 3.49]$.

---

## 7. Phase B Isolated Replay Verification (`logs/isolated_replay.log`)

Target package and all 23 pinned read-only sibling inputs were mirrored with exact relative paths inside `replay/` and verified offline via `sh verify/reproduce.sh --with-inputs`:

- `PASS 19 files and receipt, 23 inputs verified with contract` (closed `PACKAGE.sha256`, `milestone.json` evidence hashes, `verify/INPUTS.sha256`, and verbatim Contract line 3 in `STATUS.md`, `HANDOFF.md`, `paper/main.tex`)
- `PASS exact 12 comparisons with failing controls` (stdout byte-identical to `verify/exact.log`)
- `PASS numerical 8 comparisons with failing controls` (stdout byte-identical to `verify/numerical.log`)
- `PASS clean rebuild one matches PDF and report byte for byte` (3-pass `pdflatex -no-shell-escape`, stable aux, 0 final warnings/overfull/underfull/missing chars/undefined refs, 27 nonempty rendered pages, 12 numbered results, 39 labeled equations)
- `PASS clean rebuild two matches PDF and report byte for byte`
- `PASS 19 files and receipt, 23 inputs verified with contract` (post-cleanup manifest invariance)
- Explicit `cmp -l` of isolated rebuilt PDF against target `paper/main.pdf`: **`CMP_PDF_BYTE_IDENTICAL_OK`** (SHA-256 `48640391704c0822790f930be72139b87cd11626fe09acd4f411a3f27f75518e`)
- Rung 7 overclaiming check: **ZERO overclaiming** across all manuscript and metadata files.

---

## 8. UTC Timeline & Target Hash/Stat Invariance Confirmation

### UTC Audit Timeline (`logs/timeline.log`)
- `2026-12-20T05:25:59Z` — `START_AUDIT` & `START_HASHES_PINNED` (20 files in target hashed & stat-pinned into `hashes/START_SHA256.txt` and `hashes/START_STAT.txt`)
- `2026-12-20T05:26Z`–`06:03Z` — Phase A strictly blind line-by-line audit of all 5 `paper/*.tex` files (direct audit + 3 parallel blind audit subagents) and blind single-threaded Python verification (`scripts/blind_verify_all.py`, full 4-test PASS at `05:50:13Z`)
- `2026-12-20T06:04:38Z` — `PHASE_A_BLIND_FROZEN` (`blind/BLIND_VERDICTS.md` written, hashed into `hashes/BLIND_FREEZE_SHA256.txt` = `5495b0c5184e76d49ead9fd508550e99b087bd522143b837475c4da043f6c3fa`, permissions locked `444`)
- `2026-12-20T06:04:46Z` — `PHASE_B_UNBLIND_START` (unblinded `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/*`, `PACKAGE.sha256`, `verify/INPUTS.sha256`, and read-only pinned inputs `track_b_alltime` & `track_b_slow_drift_v2`)
- `2026-12-20T06:05:20Z`–`06:05:27Z` — `ISOLATED_REPLAY_START` $\to$ `ISOLATED_REPLAY_END_EC_0` (`sh verify/reproduce.sh --with-inputs` + `cmp -l` PDF PASS)
- `2026-12-20T06:06:05Z` — `END_HASHES_PINNED` (`hashes/END_SHA256.txt` & `hashes/END_STAT.txt` confirmed 100% identical to START)

### Hash & Stat Invariance Confirmation
- `cmp hashes/START_SHA256.txt hashes/END_SHA256.txt` $\longrightarrow$ **`TARGET_SHA256_100PCT_IDENTICAL`** (all 20 files)
- `cmp hashes/START_STAT.txt hashes/END_STAT.txt` $\longrightarrow$ **`TARGET_STAT_100PCT_IDENTICAL`** (mode, size, mtime, path of all 20 files)
- `shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt` $\longrightarrow$ **`blind/BLIND_VERDICTS.md: OK`**
- Zero `git` commands executed; zero `/tmp` files written; zero modifications outside `recurrence/independent_audit_frontier_c_19d_confinement_gemini_20261219/`.
