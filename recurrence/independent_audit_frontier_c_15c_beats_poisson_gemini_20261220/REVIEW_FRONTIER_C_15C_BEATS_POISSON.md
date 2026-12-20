# INDEPENDENT BLIND HOSTILE CROSS-MODEL AUDIT REPORT
## Frontier C · `13B` / `15C` — Longer Stellar Beats and the Poisson Field of a Radial Plateau

- **Target package (strictly read-only throughout):** `recurrence/frontier_c_high_order_beats_and_offplane_poisson/`
- **Manuscript audited:** *Longer stellar beats and the Poisson field of a radial plateau* (`paper/main.tex`, `paper/beats.tex`, `paper/lift.tex`, `paper/range.tex`, `paper/poisson.tex`; 1,944 TeX lines; 25 rendered pages; 13 numbered results; 44 labeled equations)
- **Authoring model family:** Codex (Frontier C Shot 13B, 19 December 2026)
- **Auditing model family:** Independent 3rd model family — Gemini (high-reasoning cross-model hostile audit + three parallel read-only line-by-line blind subagents + four fresh single-threaded blind Python symbolic/numerical scripts + isolated mechanical replay)
- **Audit workspace:** `recurrence/independent_audit_frontier_c_15c_beats_poisson_gemini_20261220/`

---

## 1. Executive Verdict & Explicit Severity Counts (Blind vs. Final)

### Severity Taxonomy
- **F (Fatal error):** False theorem, lemma, or estimate, or unrepairable mathematical error invalidating a claimed result.
- **SG (Serious gap):** Major missing step or hypothesis requiring substantial new mathematics or materially changing a theorem's statement/scope.
- **LRG (Locally repairable gap):** Genuine local proof gap, implicit non-trivial parameter ordering/hypothesis, or omitted edge-case check cleanly repairable in 1–3 lines without altering the substance of the result.
- **FS (Formal / statement slip):** Statement quantifier omission/ambiguity, notation mismatch, scope/range omission, or cross-reference imprecision.
- **ES (Editorial / stylistic):** Expository polish, intermediate algebraic detail, phrasing/clarity refinement.

### Explicit Counts — Blind (Frozen) vs. Final (Post-Unblinding)

| Severity | Blind Count (Frozen at `15:37:35Z`) | Final Count | Delta (Final − Blind) |
|---|---:|---:|---:|
| **F** (Fatal) | **0** | **0** | 0 |
| **SG** (Serious Gap) | **0** | **0** | 0 |
| **LRG** (Locally Repairable Gap) | **5** | **5** | 0 |
| **FS** (Formal / Statement Slip) | **9** | **9** | 0 |
| **ES** (Editorial / Stylistic) | **10** | **10** | 0 |

### Overall Audit Verdict: **PASS (CONDITIONAL ON EXPLICITLY DECLARED PROVISIONAL LOCAL INPUTS)**
1. **Mathematical soundness:** All 13 numbered results (Theorems 1, 3, 7, 9, 11, 12; Propositions 2, 6; Lemmas 4, 5, 10; Corollaries 8, 13) and all 44 labeled equations hold under hostile line-by-line verification, conditional on the explicitly disclosed provisional external inputs from `\cite{ten}` (Shot 10B), `\cite{eleven}` (Shot 11A), and `\cite{geom}` (all-index analytic stability draft v2). Zero fatal errors and zero serious gaps were found. Five locally repairable proof gaps (LRG-1 through LRG-5) and nine minor formal/statement slips (FS-1 through FS-9) were identified; each is cleanly fixable in 1–3 lines without altering any result.
2. **Mechanical reproducibility:** Isolated replay (`sh verify/reproduce.sh --with-inputs`) passed with exit code `0` on a clean relative-path mirror inside `replay/`: all 20 closed package hashes (`PACKAGE.sha256`), all 14 external read-only input hashes (`verify/INPUTS.sha256`), the verbatim campaign contract line 3 in both `paper/main.tex` and `STATUS.md`, the unfiled pending receipt (`milestone.json`), all 3 diagnostic suites (`beats.py`, `range.py`, `poisson.py`) matching stored `.log` files byte-for-byte with genuine negative controls, **0 final TeX warnings/overfull/underfull/undefined refs/missing chars**, 25 non-blank rendered pages, and **byte-identical PDF** verified directly by `cmp` (exit `0`, SHA-256 `aea72979d4b34ee488062d3d2843f276a36920bbde9acac321f73e080dc4081b`).
3. **Rung 7 honesty:** **ZERO Rung 7 overclaiming.** `paper/main.tex` (Section 11), `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md` all explicitly and consistently state that **Rung 7 remains open** (finite beat trains per launch, common box through $T_\delta$ only, launch-dependent rectangles, separately prepared elliptic Poisson data with no common Vlasov trajectory, no convergence on an open set to an identified equilibrium, and pending independent mathematical review).
4. **Target invariance:** Target directory `recurrence/frontier_c_high_order_beats_and_offplane_poisson/` (21 files) is **100% byte- and stat-identical** between START (`15:15:44Z`) and END (`15:38:39Z`). Zero git commands were executed; zero `/tmp` files were written.

---

## 2. Full Result-by-Result Verification Table (All 13 Numbered Results + Sections 2 & 11)

| # | Result | Source Location | Blind Verdict | Final Verdict | Issues Found | External Provisional Imports Relied Upon |
|---|---|---|---|---|---|---|
| 1 | **Theorem 1** (`\label{main}`): Longer train at original dipole scale ($5<m<7$, $T_\delta = c_b\delta^{-1-mb}\log(1/\delta)$, fitted gap $\ge c\delta^{1+b}$) | `paper/main.tex:62-89`; proof `paper/lift.tex:1-238` | PASS | PASS | LRG-2, LRG-3, LRG-5; FS-3, FS-6; ES-1, ES-2, ES-3, ES-4 | `\cite[Lemmas 2,3,7,8,10,\S8]{ten}`, `\cite[Prop 2]{eleven}`, `\cite{pf}` |
| 2 | **Proposition 2** (`\label{beat:choice}`): Detuned launch family ($\lambda_1/\lambda_2 = R + \varepsilon^\beta$) & small divisor `(3.3)` | `paper/beats.tex:26-119` | PASS | PASS | LRG-1; FS-1; ES-5 | `\cite[Lemma 4]{ten}`, `\cite[Prop 2, Thm 5]{eleven}` |
| 3 | **Theorem 3** (`\label{beat:stability}`): Angular stability on $[0, S]$ ($S \le c_0\varepsilon^{-m}\log(1/\varepsilon)$) | `paper/beats.tex:151-285, 516-548` | PASS | PASS | FS-3; ES-6 | Preparation `(3.4)-(3.5)` via Prop 2 / `\cite{eleven}` |
| 4 | **Lemma 4** (`\label{beat:weak}`): Two-sided weak bounds of stellar coupling ($|A^h|_j, |X^h|_j$, product `(4.4)`) | `paper/beats.tex:296-350` | PASS | PASS | FS-5; ES-7 | Smoothness & support via Prop 2 / `\cite[Thm 5]{eleven}` |
| 5 | **Lemma 5** (`\label{beat:inverse}`): Dyadic shell inverse $\mathcal I_K$ with axial commutator $S_0$ | `paper/beats.tex:367-397` | PASS | PASS | FS-2; ES-8 | Self-contained given Prop 2 `(3.3)` |
| 6 | **Proposition 6** (`\label{beat:graphest}`): Nonlinear graph estimate `(5.1)` ($C = C_{\rm f} + Y_{h_*}$, $\|E_C\| \le C'\varepsilon^m$) | `paper/beats.tex:398-514` | PASS | PASS | None | Self-contained given Prop 2, Lemmas 4–5 |
| 7 | **Theorem 7** (`\label{range:main}`): Range test for axial homological equation `(7.1)` at $|p|\asymp\varepsilon^{-1}$ | `paper/range.tex:21-278` | PASS | PASS | LRG-4; FS-7, FS-8; ES-9 | `\cite[Lemma 4]{ten}`, `\cite[Thm 5, Prop 6]{eleven}` |
| 8 | **Corollary 8** (`\label{range:sum}`): Summed axial equation on $|a'|>2$ to accuracy $O(\varepsilon^{3+2D'})$ | `paper/range.tex:287-345` | PASS | PASS | FS-7 | Thm 7 proof, Lemmas 4–5, `\cite[Thm 5]{eleven}` |
| 9 | **Theorem 9** (`\label{po:loss}`): Loss of center regularity ($r^2\log r$ term, $\|\nabla^2 Z\|_\infty \ge c\log(1/\eta)$, $\|\nabla^3 Z\|_\infty \ge c\eta^{-2/5}$) | `paper/poisson.tex:31-116` | PASS | PASS | ES-10 | `\cite[\S2]{ten}`, `\cite[Prop 2]{eleven}` |
| 10 | **Lemma 10** (`\label{po:tail}`): Next radial-plateau term $D^{(2)}$ and azimuthal mean $L(I,q)$ | `paper/poisson.tex:181-227` | PASS | PASS | None | Contour integral setup from `\cite[Lemma 9]{eleven}` |
| 11 | **Theorem 11** (`\label{po:response}`): Two spatial scales ($h^2\ell_h$ outer in $L^{6/5}/\mathcal H$, inner $\Psi$) & extra axisymmetric quadrupole | `paper/poisson.tex:261-409` | PASS | PASS | ES-10 | Section 2 coercivity, Lemma 10 |
| 12 | **Theorem 12** (`\label{po:elliptic}`): Exact Poisson matching family $f_h$ at each phase | `paper/poisson.tex:431-538` | PASS | PASS | None | Theorem 11, Section 2 coercivity |
| 13 | **Corollary 13** (`\label{po:contrast}`): Fitted contrast ($\ge c h^2$) among elliptic data with active dipole | `paper/poisson.tex:540-574` | PASS | PASS | FS-9 | Theorem 12 |
| — | **Section 2** (`\label{foundation}`): Static response $\mathcal R, \mathcal T, G_l$, forms $S_l, W, D_l$, slow bracket | `paper/main.tex:105-156` | PASS | PASS | FS-4 | `\cite[\S\S2-4, Lemma 3]{ten}`, `\cite[\S2]{eleven}` |
| — | **Section 11** (`\label{decision}`): The seven checks & Rung 7 status | `paper/main.tex:163-194` | PASS | PASS | None | Campaign contract (`CONTRACT.md` line 3 verbatim) |

---

## 3. All 44 Labeled Equations Verified

- `paper/main.tex` (2): `(1.1)` `\eqref{vp}` ✓, `(1.2)` `\eqref{field}` ✓.
- `paper/beats.tex` (13): `(3.1)` `\eqref{beat:parameters}` ✓, `(3.2)` `\eqref{beat:spectrum}` ✓, `(3.3)` `\eqref{beat:divisor}` ✓, `(3.4)` `\eqref{beat:profile}` ✓, `(3.5)` `\eqref{beat:pull}` ✓, `(4.1)` `\eqref{beat:assumptions}` ✓, `(4.2)` `\eqref{beat:reduced}` ✓, `(4.3)` `\eqref{beat:tail}` ✓, `(4.4)` `\eqref{beat:product}` ✓, `(5.1)` `\eqref{beat:ric}` ✓, `(5.2)` `\eqref{beat:factor}` ✓, `(5.3)` `\eqref{beat:inversebounds}` ✓ (with FS-2), `(5.4)` `\eqref{beat:increment}` ✓.
- `paper/lift.tex` (6): `(6.1)` `\eqref{init}` ✓, `(6.2)` `\eqref{block}` ✓, `(6.3)` `\eqref{budget}` ✓ (with LRG-2), `(6.4)` `\eqref{bootfield}` ✓, `(6.5)` `\eqref{carrier}` ✓, `(6.6)` `\eqref{fulltrack}` ✓.
- `paper/range.tex` (7): `(7.1)` `\eqref{range:eq}` ✓, `(7.2)` `\eqref{range:non}` ✓, `(7.3)` `\eqref{range:measure}` ✓, `(7.4)` `\eqref{range:diag}` ✓, `(7.5)` `\eqref{range:circle}` ✓, `(7.6)` `\eqref{range:time}` ✓, `(7.7)` `\eqref{range:sumest}` ✓ (with FS-7).
- `paper/poisson.tex` (16): `(8.1)` `\eqref{po:outer}` ✓, `(8.2)` `\eqref{po:logcenter}` ✓, `(8.3)` `\eqref{po:green}` ✓, `(9.1)` `\eqref{po:trace}` ✓, `(9.2)` `\eqref{po:coeff}` ✓, `(9.3)` `\eqref{po:az}` ✓, `(9.4)` `\eqref{po:excess}` ✓, `(9.5)` `\eqref{po:pol}` ✓, `(9.6)` `\eqref{po:source}` ✓, `(9.7)` `\eqref{po:limits}` ✓, `(9.8)` `\eqref{po:innerden}` ✓, `(9.9)` `\eqref{po:inner}` ✓, `(9.10)` `\eqref{po:twoends}` ✓, `(9.11)` `\eqref{po:bound}` ✓, `(10.1)` `\eqref{po:familyouter}` ✓, `(10.2)` `\eqref{po:fixed}` ✓.

**Total:** $2 + 13 + 6 + 7 + 16 = 44$ labeled equations, matching `verify/replay.py`'s `.aux` label verification (`44 labeled equations`).

---

## 4. Complete Classified Issue Catalogue (with Exact File/Line Citations & Minimal Repairs)

### Fatal Errors (F): 0
None.

### Serious Gaps (SG): 0
None.

### Locally Repairable Gaps (LRG): 5

1. **LRG-1 (`paper/beats.tex:30, 47-55`, Proposition 2 — smallness ordering of $L_0$ relative to $r_1, r_2$):**
   - *Finding:* The proof assigns patch masses $20 r_i L_0 c_i$ near small radii $r_1 < r_2$ and chooses $r_1/r_2$ small, then $r_2$ small, then "small regular patches close to the circles", without noting that $L_0 > 0$ must be chosen sufficiently small *after* $r_1, r_2$ are fixed. Near the star's harmonic core ($U_*(r) = E_c + \frac12\omega_0^2 r^2 + O(r^4)$), available $d\mu$-measure in a regular neighborhood of a circle of radius $r_i$ scales as $O(r_i^6)$, so fitting mass $20 r_i L_0 c_i$ inside arbitrarily small regular patches requires $L_0 \ll r_1^5$.
   - *Minimal repair:* Existentially quantify $L_0 > 0$ (see FS-1) and add one sentence noting that after fixing $r_1/r_2$ and $r_2$, $L_0 > 0$ is chosen sufficiently small so masses $20 r_i L_0 c_i$ fit in arbitrarily small regular patches around the circles.

2. **LRG-2 (`paper/lift.tex:48-70`, Section 6 eq. `\eqref{budget}` — absorbing initial Casimir expansion cost into $\delta^{\alpha_0}$):**
   - *Finding:* Eq. `\eqref{budget}` displays $+\delta^{\alpha_0}(1+\tau)$ on the RHS, while line 69 states the quadratic expansion of energy plus Casimir at `\eqref{init}` costs $O(\sqrt{h} + \delta/h) = O(\delta^{a_*/2} + \delta^{1-a_*})$ in scaled units, without explicitly stating that $\alpha_0$ is shrunk to $\le \min(\alpha_0^{\rm block}, a_*/2, 1-a_*)$ to absorb it.
   - *Minimal repair:* Non-circular because $a_* \in (0, 1)$ is fixed at line 25 prior to `\eqref{budget}`. Add one clause noting $\alpha_0$ absorbs $\sqrt{h} + \delta/h$.

3. **LRG-3 (`paper/lift.tex:20-26`, Section 6 — $w'(E)$ derivative cost for $1 < k < 2$):**
   - *Finding:* Lines 20–25 attribute the fixed-power $h^{-1}$ derivative cost of `\eqref{init}` (and similarly `f_{\rm a} - f_*` at lines 148–150) to chart bounds (`\cite[Lemma 2]{ten}`), interior $C^1$ estimates, and Poisson bounds for $q$, omitting explicit mention of $w'(E) = -k(k-1)c_*(e_0 - E)^{k-2}$, which blows up as $E \uparrow e_0$ whenever $1 < k < 2$.
   - *Minimal repair:* The bound holds across all $1 < k < 7/2$ because $\chi_h = 0$ on $\{e_0 - E < h\}$, giving $|w'(E)| \le C h^{\min(k-2, 0)} \le C h^{-1}$. Mention $w'$ in the inline list.

4. **LRG-4 (`paper/range.tex:96-116`, Section 7.1 — repeated-eigenvalue edge case in the $C^1$ truncation limit):**
   - *Finding:* Lines 98–99 allow $d_i$ to vary in arbitrary compact positive intervals while lines 109–113 invoke uniform spectral gaps of $D_c^{1/2} K_c D_c^{1/2}$ to obtain eigenvector convergence up to signs. For arbitrary positive $(d_1, d_2)$, $D_c^{1/2} K_c D_c^{1/2}$ can hit a repeated eigenvalue $\lambda_1^c = \lambda_2^c$.
   - *Minimal repair:* Either restrict $(d_1, d_2)$ to the tuning interval of Proposition 2 / `\cite[Theorem 5]{eleven}` (uniform spectral gap) or note that even at a double eigenvalue, $O(2)$-compactness yields a convergent orthonormal eigenbasis subsequence giving the identical limit $k_s^{\mathsf T} K_c^{-1} k_s$.

5. **LRG-5 (`paper/lift.tex:148-151`, Section 6 — definition of $\chi_{\rho'}$ and $\tau$-uniformity of $f_{\rm a} - f_*$):**
   - *Finding:* Line 148 uses $\chi_{\rho'}$ without explicitly stating it is the same invariant cutoff family as $\chi_h$ (with $\rho' = \delta^{a_4}$ replacing $h$), and leaves implicit that $\|\nabla_{x,v}(f_{\rm a}-f_*)\|_\infty \le C\delta^{1/2}$ holds uniformly over all $t \in [0, T_\delta]$ (no secular growth) because $B(\tau) = \widetilde B(\nu\tau)$ is evaluated on the compact torus $\mathbb T^2$.
   - *Minimal repair:* Add one sentence confirming $\chi_{\rho'}$ is the same cutoff family and $C^1$ bounds on $q[B(\tau)]$ are uniform in $\tau$ by periodicity on $\mathbb T^2$.

### Formal / Statement Slips (FS): 9

1. **FS-1 (`paper/beats.tex:30`, Proposition 2):** "For fixed $L_0>0$ and a fixed rational $R>1$" reads ambiguously like a universal quantifier rather than existential ("There exist fixed $L_0>0$ and a fixed rational $R>1$...").
2. **FS-2 (`paper/beats.tex:371-374`, Lemma 5):** Eq. `(5.3)` omits stating the range $0 \le j \le j_*$; both the constant $C$ and the Neumann threshold $C_j\varepsilon^{2-\beta} \le 1/2$ depend on $j$.
3. **FS-3 (`paper/main.tex:62-88`, Theorem 1; `paper/beats.tex:151-168`, Theorem 3):** Independence of constants $c_0, C, c$ from $\delta$ (and $b$ in Theorem 1) is not explicitly stated in the theorem quantifiers.
4. **FS-4 (`paper/main.tex:117-129`, Section 2):** Variational definitions of $\mathcal R A$ and $\mathcal T g$ via $\mathfrak b$ do not explicitly state restriction to the *even* potential subspace of $\mathcal H$ where $\mathfrak b$ is coercive.
5. **FS-5 (`paper/beats.tex:331-337`, Lemma 4):** Phase-support bound $|p|\le 5i$ is stated for positive Taylor order $i$ with "products preserve the bound", omitting explicit mention of the $i=0$ base case ($\Pi_T^{(0)} = P_0$ is $\theta$-independent, $|p| = 0$).
6. **FS-6 (`paper/lift.tex:93, 125`):** Symbol mismatch: writes $K$ instead of $K_{\rm e}$ from `\eqref{beat:assumptions}` (`beats.tex:157`).
7. **FS-7 (`paper/range.tex:287-299` & `11-32`, Corollary 8 / Theorem 7):** Corollary 8 omits "and all sufficiently small $\varepsilon > 0$ (depending on $c, D'$)" needed for $c/\varepsilon > 20$ and $\varepsilon^{-D'} > 2c/\varepsilon$. Furthermore, Corollary 8 cites the *proof* of Theorem 7 across $c/\varepsilon \lesssim |p| \lesssim \varepsilon^{-D'}$ and on both $(+,-)$ and $(-,+)$ blocks (by adjoint pairing $C_{-p} = C_p^*$), whereas Theorem 7 is stated only for $a_+ > 2, a_- < -2$ and $|p| \asymp \varepsilon^{-1}$.
8. **FS-8 (`paper/range.tex:14`):** Cross-reference "opposite-sign operator $X$ in `\eqref{beat:reduced}`" points to display `(4.2)` rather than the following paragraph (`beats.tex:287`).
9. **FS-9 (`paper/poisson.tex:541-546`, Corollary 13):** "If $h^2 = \delta\varepsilon$, one may add the active dipole at scale $\delta$..." leaves $\delta \to 0$ implicit (required for the $O(\sqrt\delta)$ $C^1$ bound and positivity on $D_0$).

### Editorial / Stylistic Notes (ES): 10

1. **ES-1 (`paper/main.tex:73`):** Theorem 1 forward-references `\eqref{init}` (defined in Section 6, `lift.tex:15`).
2. **ES-2 (`paper/lift.tex:154`):** Local reuse of $D = \{\cdot, E\}$ whereas Sections 3–5 and 7 use $D = \partial_\phi$ (declared inline).
3. **ES-3 (`paper/lift.tex:56-64, 126`):** Mixes unweighted $\|\cdot\|_2$ with bare weighted $\|\cdot\|$ (inheriting `beats.tex:292`).
4. **ES-4 (`paper/lift.tex:37-38, 143, 179, 226-238`):** Compressed quantifier order fixing $M_0$ before $b_0, \delta$, stopping-time contradiction, and explicit evaluation of $|\cos((\nu_1-\nu_2)\tau)|$ at $j P_\varepsilon$ vs. $(j'+1/2)P_\varepsilon$.
5. **ES-5 (`paper/beats.tex:55`):** "Keep strict positivity of the degree-two kernel" could note why it holds (positive free kernel dominates $O(r_2^2)$ correction near the center).
6. **ES-6 (`paper/beats.tex:208-210, 257-261`):** Implicit compression $\Pi_\circ W \Pi_\circ$ in $\mathcal M$ and implicit absorption of $O(\varepsilon^N Y)$ variational residual into $O(F)$ in the $c_T$ bound.
7. **ES-7 (`paper/beats.tex:320-342`):** Implicit $O(P_*^2) = O(1)$ boundedness of sharp high-pass $(\cdot)^h$ in $|\cdot|_j$.
8. **ES-8 (`paper/beats.tex:387-395`):** Compressed phrasing in Lemma 5 ("Cauchy--Schwarz with $(1+t^2)^{-1}$" and the key commutations $S_0 = (Q s_0 Q)D$, $[\Lambda^r, Q] = [\Lambda^r, D\Pi_{\le 4k}] = 0$).
9. **ES-9 (`paper/range.tex:133-144, 147, 264-267`):** Empty $L'=1$ dyadic block ($G$ kills odd degrees), explicit latitude strip cover ($|z|\le 1/4, |z|\ge 3/4$ vs. $1/4 \le |z| \le 3/4$), and polar commutation of $\Delta_{\mathbb S^2}$ with $D, \mathcal J$.
10. **ES-10 (`paper/poisson.tex:34-36, 42-47, 279-281`):** Minor phrasing clarifications in Theorem 9 (patch sizes vs. radii; separating local ball of $\|\nabla^2 Z\|_\infty, \|\nabla^3 Z\|_\infty$ from global $\|Z-V\|_{\mathcal H}$) and Theorem 11 (repeating "even" for the $\mathcal S$ obstruction).

---

## 5. Independent Blind Python Verification Summary (Phase A)

Four fresh single-threaded scripts (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit dir, matrices $\le 800$) were written and executed strictly blind against `paper/*.tex` and frozen in `hashes/BLIND_FREEZE_SHA256.txt`:

1. `scripts/blind_01_beats_algebra.py` → `logs/blind_01.log`: **PASS.** Confirmed `(3.1)` across $m \in [5.01, 6.99]$, lattice small-divisor enumeration `(3.3)`, symplectic intertwiner $U = ((1-2\Pi_T)(1-2P_0))^{1/2}$ (`err <= 9.4e-15`), exact graph factorization `(5.2)` (`err = 4.88e-15`), exact metric identity $D_\nu M + (\mathcal D+XC)^* M + M(\mathcal D+XC) = E_C C + C E_C$ (`err = 4.95e-15`), PSD Schur multiplier $\sqrt{uv}/(u+v) \le 1/2$ up to $N=800$, lift contrast $|\cos(\theta_1-\theta_2)|$ (`1e-12`), and exact bootstrap exponents (`-32`, `52`, `-23`).
2. `scripts/blind_02_range_checks.py` → `logs/blind_02.log`: **PASS.** Confirmed exact generator sign `(7.1)` and $\mathcal U(t)$ (`< 1e-9`), solved Lane–Emden polytropes across $k \in \{1.5, 2.0, 3.0, 3.3\}$ confirming $d\log(k_{\rm free}/J^2)/d\log R = -4.996$ (expected $-5$) and $W(g_s)/R = 10/21$, confirmed $C^1$ truncation identity $\sum_i \lambda_i^c(k_s^{\mathsf T} D_c^{1/2}v_i/\lambda_i^c)^2 = k_s^{\mathsf T} K_c^{-1} k_s$ (`1e-13`), Theorem 7 dyadic $L'$-sum, and Corollary 8 resonant-shell sum to $O(\varepsilon^2\log^2(2/\varepsilon))$.
3. `scripts/blind_03_poisson_checks.py` → `logs/blind_03.log`: **PASS.** **Exact SymPy symbolic verification** of every rational constant in Lemma 10 ($zF$, $\mathcal J$, $D^{(0)}=0$, $D^{(2)} = \frac{\alpha}{64}(16a\beta + 13\beta^2 + 16d - 12t_2)$, $\langle\beta\rangle = -a/2$, $\langle\beta^2\rangle = (3a^2 + 4t_2 - 4d)/8$, $L = \frac{\alpha}{512}(-25a^2 + 76d - 44t_2) = \frac{27\alpha}{224} t_2(\frac13 - q_3^2) - \frac{25\alpha}{512}\operatorname{pr}_4(a^2)$, zero monopole); direct numerical contour integration; `(8.1)` $v_i = +\frac12 D_2^{-1} U^* u_i$, `K(0+)/6`, Newton `(8.2)-(8.3)`, matching `(9.10)` $-4\pi/(l(l+1))$ for $l=2,4$, Abel/arcsine integral $= \pi$, and all six Theorem 12 scaling ratios across $k \in [1.01, 3.49]$.
4. `scripts/blind_04_deep_numerical_stress.py` → `logs/blind_04.log`: **PASS.** Confirmed formal Taylor support $|p|\le 5i$ through $i=9$, latitude circle inequality `(7.5)` across $Y_{l,m}$ up to $l=60$ ($\max C = 0.7087$), finite $L^1$ norm (`1.7935`) of Lemma 5's cutoff $1/(it)$ multiplier, and 3D velocity integration of inner density $d_*(S\omega)$ matching both $b(0,\omega)\log S/S^2$ at large $S$ and $-m_\chi(\omega)$ at small $S$.

---

## 6. Phase B Unblinded Audit & Isolated Replay Verification

After freezing `blind/BLIND_VERDICTS.md` at `2026-12-20T15:37:35Z`, all 15 non-TeX files in the target package (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/INPUTS.sha256`, `verify/AUDIT.md`, `verify/build.sh`, `verify/reproduce.sh`, `verify/replay.py`, `diagnostics/{beats,range,poisson}.{py,log}`) were read in full.

### Isolated Replay Results (`logs/replay_reproduce.log`, `logs/replay_build.log`)
The target directory and all 14 read-only sibling input files listed in `verify/INPUTS.sha256` were copied into `replay/` preserving exact relative paths (`../angle_time/...`, `../frontier_c_alltime_negative_witness/...`, `../frontier_c_arbitrary_order_beats_and_dipole/...`, `../general_k_analytic_stability_v2/...`). Executing `sh verify/reproduce.sh --with-inputs` inside `replay/frontier_c_high_order_beats_and_offplane_poisson/` produced:

- **Exit code:** `0`
- **Closed package inventory:** `Checked 20 package hashes and closed inventory.` (0 symlinks, 0 unlisted files, 0 duplicate rows)
- **External inputs & contract:** `Checked 14 read-only inputs and the full contract line.` (verbatim line 3 of `CONTRACT.md` confirmed in both `paper/main.tex` and `STATUS.md`)
- **Receipt integrity:** `Checked pending receipt and all evidence hashes.` (`unfiled: true`, `base_revision: 0`, `review.status: pending`, all 19 evidence hashes match)
- **Diagnostics & negative controls:** All three suites (`beats`, `range`, `poisson`) reproduced stored `.log` outputs byte-for-byte under `python3 -I -B -W error` with zero stderr; negative controls verified (reversed cubic sign rejected, reversed shear rejected, omitted $\beta^2$ rejected, reversed Poisson sign rejected, truncated overlap control).
- **TeX build & final log:** 3-pass `pdflatex -no-shell-escape` with `SOURCE_DATE_EPOCH=1797681600`, `TZ=UTC`, `LC_ALL=C`: **0 warnings, 0 underfull/overfull boxes, 0 missing characters, 0 undefined references** (`TEX_WARN_COUNT=0`).
- **PDF verification:** 25 non-blank rendered pages, 13 numbered result labels, 44 labeled equations, `Rung 7 remains open.` verified in extracted text, and **direct `cmp` against original `paper/main.pdf` exited `0`** (identical SHA-256 `aea72979d4b34ee488062d3d2843f276a36920bbde9acac321f73e080dc4081b`).

---

## 7. Blind-vs-Unblinded Diff

- **Mathematical verdicts:** **ZERO changes** between Phase A (blind) and Phase B (unblinded). All 13 numbered results remained `PASS`, and all severity counts remained `0 F / 0 SG / 5 LRG / 9 FS / 10 ES`.
- **Self-audit prose discrepancy in frozen blind summary (transparently logged):** In `blind/BLIND_VERDICTS.md` Section 3, all 44 labeled equations (`2 + 13 + 6 + 7 + 16 = 44`) were individually enumerated and checked, matching `verify/replay.py`'s exact count (`44`); however, line 25 of `blind/BLIND_VERDICTS.md` contained a mental-sum slip saying "29 labeled equations". `blind/BLIND_VERDICTS.md` was left completely untouched to preserve cryptographic freeze integrity (`shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt` → 9/9 `OK`).
- **Overlap with `verify/AUDIT.md`:** Every high-risk mathematical checkpoint flagged in `verify/AUDIT.md` and `milestone.json` was independently scrutinized in Phase A. None of our 5 LRGs or 9 FSs were listed in `verify/AUDIT.md`, confirming independent blind defect discovery.
- **Unblinded metadata/diagnostics/replay checks:** Added zero new findings — `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, and `diagnostics/*` are fully consistent with `paper/*.tex` and contain zero Rung 7 overclaiming.

---

## 8. UTC Audit Timeline (`hashes/TIMELINE.txt`)

| Event | UTC Timestamp |
|---|---|
| `START_UTC` (target START SHA-256 & stat pinned; Phase A blind TeX-only begins) | `2026-12-20T15:15:44Z` |
| `BLIND_FREEZE_UTC` (`blind/BLIND_VERDICTS.md` + 4 blind scripts + 4 blind logs hashed & frozen) | `2026-12-20T15:37:35Z` |
| `UNBLIND_UTC` (Phase B begins; non-TeX files opened for first time) | `2026-12-20T15:37:43Z` |
| `REPLAY_START_UTC` (isolated mirror copy & `sh verify/reproduce.sh --with-inputs` started) | `2026-12-20T15:38:19Z` |
| `REPLAY_END_UTC` (isolated replay + direct `build.sh` + `cmp` completed, all exit `0`) | `2026-12-20T15:38:24Z` |
| `END_HASH_UTC` (target END SHA-256 & stat pinned and diffed against START) | `2026-12-20T15:38:39Z` |

---

## 9. Hash & Stat Invariance Proof

### Blind Freeze Integrity (`hashes/BLIND_FREEZE_SHA256.txt`)
Verified post-Phase-B via `shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt` (9/9 `OK`, exit `0`):
- `blind/BLIND_VERDICTS.md`: `ebec01b4f5686f3940811c6bd0b1532b8eb6fb971862390b4976b6cd1b8e1549`
- `scripts/blind_01_beats_algebra.py`: `81c4bbae5260132c3c9e9b16fd9d29c67e3d73dbdd3e0c4f9ebe785532e90f15`
- `scripts/blind_02_range_checks.py`: `0cfd4bce421432c9fce5c004b93eb0de18016efdee6eedf9003889537e72f2ab`
- `scripts/blind_03_poisson_checks.py`: `569a58b3af8e1e2fd55d56c364e3be0c7296fec9b88c3332355b134beabd3367`
- `scripts/blind_04_deep_numerical_stress.py`: `f3671990fe6f6666221f6835fff769166f0cb5da9807cf1fa690887a99316e0d`

### Target Package Invariance (All 21 Files in `recurrence/frontier_c_high_order_beats_and_offplane_poisson/`)
- `hashes/START_SHA256.txt` SHA-256: `d12fdb2fa512503e27c580e4ceb29f87201210ccfe4f2203182f2e2f7fe1cd0d`
- `hashes/END_SHA256.txt` SHA-256:   `d12fdb2fa512503e27c580e4ceb29f87201210ccfe4f2203182f2e2f7fe1cd0d`
- `diff -u hashes/START_SHA256.txt hashes/END_SHA256.txt`: **exit `0` (0 lines differed)**
- `hashes/START_STAT.txt` SHA-256:   `88f5745094842d9b3ce7a2fab5e3d91b1716c5f4b90e0ff2bdd342ca875f0675`
- `hashes/END_STAT.txt` SHA-256:     `88f5745094842d9b3ce7a2fab5e3d91b1716c5f4b90e0ff2bdd342ca875f0675`
- `diff -u hashes/START_STAT.txt hashes/END_STAT.txt`: **exit `0` (0 lines differed; mode, size, mtime, and path 100% identical across all 21 files)**

Isolation verification: ZERO git commands executed; ZERO `/tmp` files created (`TMPDIR` pinned to `audit_dir/tmp`); ZERO writes outside `recurrence/independent_audit_frontier_c_15c_beats_poisson_gemini_20261220/`.
