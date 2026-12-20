# STRICT BLIND HOSTILE CROSS-MODEL v2 RE-AUDIT REPORT — FRONTIER C / 22A v2 (`frontier_c_k2_modulated_equilibrium_sharpness_v2`)

- **Target Package (Strictly Read-Only):** `recurrence/frontier_c_k2_modulated_equilibrium_sharpness_v2/` (61 files, Flagship `22A v2`: *Damping after equilibrium selection in a spherical star*, 20 December 2026)
- **v1 Baseline Audited Against:** `recurrence/independent_audit_frontier_c_22a_modulated_sharpness_gemini_20261220/REVIEW_FRONTIER_C_22A_MODULATED_SHARPNESS.md` (19 final v1 findings: 3 LRG, 4 FS, 12 ES)
- **Audit Directory:** `recurrence/independent_audit_frontier_c_22a_v2_gemini_20261220/`
- **Independent Auditor:** 3rd independent model family (Gemini, highest-effort reasoning, assisted by two independent blind read-only referee subagents) auditing Codex `22A v2`
- **Protocol & Isolation:** Strict two-phase blind-then-unblinded hostile re-audit; zero git commands; zero `/tmp` writes (`TMPDIR` confined to audit dir, zero shell here-docs); zero edits to target, sibling packages, or shared registries.
- **Overall Verdict:** **PASS WITH MINOR LOCAL REPAIRS (CONDITIONAL ON DECLARED PROVISIONAL PROJECT IMPORTS — 0 Fatal Flaws, 0 Serious Gaps).** All **13 numbered results** (Theorems 1, 6, 9, 13; Propositions 2, 5, 7, 8, 12; Lemmas 3, 4, 10, 11) are mathematically sound (conditional on the declared upstream imports), verified line-by-line from scratch and cross-checked with two fresh single-threaded blind Python verification suites (`0.53s` and `0.10s`, exit 0) plus isolated offline replay (`sh verify/reproduce.sh --with-inputs`, exit 0) and independent clean 3-pass `pdflatex` rebuild with byte-identical PDF via `cmp` (`0` warnings, `33` pages).
  - **v1-to-v2 Closure:** **18/19** v1 findings (all **3/3 LRG**, all **4/4 FS**, and **11/12 ES**) are genuinely and cleanly closed with zero regression. The remaining **1/19** (`ES-9`, part 1 — replacing $\lesssim_\eta$ by literal `$L = \delta^{-1}\log^{p_X+\eta}(1/\delta)$` in Theorem 9) resolved the v1 wording nit **but introduced a literal strict-inequality regression (`FINAL-LRG-1`)**: with literal $L$, the second observation occurs at $t_+ \approx \frac{1}{1-h_0} L > L$, strictly past *"the displayed upper time"* $L$ (1-line fix: set internal construction scale $L_{\rm c} = \frac{1-h_0}{2} L$).
  - **Fresh Blind Discoveries:** Our independent line-by-line audit also uncovered **2 pre-existing unflagged LRGs** (`FINAL-LRG-2` quantifier inversion in Proposition 8(iii) at `returns.tex:47–52`; `FINAL-LRG-3` missing $C_0\delta$ smallness hypothesis in Lemma 3 at `linear.tex:43–48`) and **4 pre-existing unflagged FSs** (`FINAL-FS-1` BV wording of `(3.8)`; `FINAL-FS-2` missing $1\le$ in `comparison.tex:69` Table 2 & `STATUS.md:55`; `FINAL-FS-3` *"lower tests"* vs *"upper tests"* in `returns.tex:36`; `FINAL-FS-4` missing $\beta\ge 0$ and small $\delta$ in Proposition 12). None affects any mathematical exponent, sign, or validity of any theorem; all have one-line fixes.
  - **Rung 7 Discipline:** **ZERO Rung 7 overclaiming.** Every manuscript and metadata file states **"Rung 7 remains open"** / **"Rung 7 OPEN"**, flags provisional upstream premises and unvalidated spectral certificates, gives diagnostics zero proof weight, and leaves `milestone.json` unfiled with pending review.

---

## 1. Explicit Finding Counts (Blind Phase A vs. Final Phase B)

| Severity | Definition | Blind Phase A Count | Final Phase B Count | Net Change (Phase A $\to$ Phase B) |
|---|---|---:|---:|---|
| **F** | Fatal flaw / counterexample / broken proof | **0** | **0** | `0` (unchanged) |
| **SG** | Serious gap / unproved substantive step | **0** | **0** | `0` (unchanged) |
| **LRG** | Local repairable rigor gap / hypothesis or quantifier defect | **4** | **3** | `-1` (`BLIND-LRG-4` verified against bundled `16A`/`15A v2` and downgraded to `FINAL-ES-9`) |
| **FS** | Formal / wording / table / precision slip | **4** | **4** | `0` (all 4 confirmed; `FINAL-FS-2` also verified in `STATUS.md:55`) |
| **ES** | Exposition / style / terse justification / notation nit | **8** | **9** | `+1` (`BLIND-LRG-4` reclassified to `FINAL-ES-9`) |

> **Conditional Scope Note:** As explicitly declared in `paper/main.tex`, `STATUS.md`, `HANDOFF.md`, and `verify/AUDIT.md`, all theorems in `22A v2` are conditional on provisional upstream project manuscripts (`[cut]` Stream B v2, `[well]` 15A v2, `[sixteen]` 16A, `[twenty]` 20A v2, plus radial restrictions of 16D/17C in Proposition 8) and unvalidated spectral/period certificates (`(R)`, $\|\M\|<1$, paired/central period signs, bottom-edge form bound). This audit verified the **internal rigor of `22A v2`** from scratch and verified the Range 2 exponent rescaling (`residual.tex:48–60`) and fixed-radius quantifiers (`returns.tex:47–52`) against the bundled frozen upstream snapshots in `verify/inputs/`, without recursively auditing the full proofs or spectral certificates of upstream manuscripts.

---

## 2. v1-to-v2 19/19 Closure Verification Table

Cross-checked every single one of the **19 final findings** (3 LRG, 4 FS, 12 ES) from `REVIEW_FRONTIER_C_22A_MODULATED_SHARPNESS.md` directly against the verbatim v2 `.tex` source files and `verify/AUDIT.md`:

| # | v1 ID | v1 Severity | v1 Finding Summary | v2 Repair Location & Verbatim Check | v2 Closure Verdict |
|---:|---|---|---|---|---|
| 1 | `LRG-1` | LRG | Omission of $\|h_j\|_\infty\lesssim\delta$ from `linear.tex` input display, needed for $D\dot g$ | `linear.tex:227–235` adds `\|h_j\|_\infty + \av t^{5/2}\|L_j\|_{\HH} \lesssim \delta` ($0\le j\le 2$) citing `[cut, Lem. 5]`; `linear.tex:351` uses `$D\dot g = -p(h_2+DL_1)$` and `\|h_2\|_\infty\lesssim\delta`. | **CLOSED (no regression)** |
| 2 | `LRG-3` | LRG | `(1.3)` tied height to $C\delta$ instead of general small height $\epsilon$ needed in `returns.tex` and Thm 13 ($M=K\delta$) | `main.tex:168–183` states `(1.3)` for arbitrary small height $\epsilon = \|f-f_*\|_\infty$, with uniform $C^{1,1}$ bound, $\|f-\varphi(E_P)\|_\infty\lesssim\epsilon(t)$, and uniform constants. | **CLOSED (no regression)** |
| 3 | `LRG-5` | LRG | Prop 7 final claim omitted "spherical ... in the well regime" required by `[well, Prop. 3]` | `selection.tex:225–228, 243–249` explicitly qualifies *"no nearby compact spherical equilibrium in the well regime of `\cite[Prop.~3]{well}`"*. | **CLOSED (no regression)** |
| 4 | `FS-1` | FS | Theorem 1 omitted *"for all sufficiently small $\delta>0$"* | `main.tex:138–142` explicitly adds *"for all sufficiently small $\delta>0$"*. | **CLOSED (no regression)** |
| 5 | `FS-2` | FS | $K=\max(1,\delta^{-2}T^{-3/2})$ left $K=1$ branch failing $T^3KQ^3\lesssim\delta^4 T^{3/2}$ | `residual.tex:467–475` sets $K=\delta^{-2}T^{-3/2}$ directly and proves $K\gtrsim \delta^{-1/2}n^{-3}>1$ on both ranges for small $\delta$. | **CLOSED (no regression)** |
| 6 | `FS-3` | FS | Proof of `(6.4)` omitted pullback factor $(N/m^2)^{1/4}$ for $C^{1/4}$ norm | `amplification.tex:216–232` separates sign intervals, applies $\|\partial_\xi w_m\|_\infty^{1/4}\lesssim (N/m^2)^{1/4}$, and sums $CN^{1/4}\sum_{m\le C'N} m^{-3/2}$. | **CLOSED (no regression)** |
| 7 | `FS-4` | FS | Lemma 10 $j\ge 1$ suppression on $1\le n<\sqrt N$ needed for absolute $C_0$ was implicit | `amplification.tex:373–396` saves half of $e^{-z}$ before each supremum, obtaining $O(e^{-\sqrt N}\sum_{j\ge 0}(4h_0)^j(1+j)^2)=o(1)$ for $h_0\le 1/8$, independent of $C_0$. | **CLOSED (no regression)** |
| 8 | `ES-1` | ES | Unused $j=3$ in `linear.tex` input list | `linear.tex:227–235` restricts input display to $0\le j\le 2$. | **CLOSED** |
| 9 | `ES-2` | ES | Zero initial boundary $W_0(0)=0$ estimated as nonzero error | `residual.tex:436–438` explicitly states *"Both boundaries vanish by $W_0(0)=0$ and the terminal lag."* | **CLOSED** |
| 10 | `ES-3` | ES | Dyadic Cauchy–Schwarz for $\int\|B_2\|_{\HH}$ and $(\delta T)^2$ absorption factor left implicit | `residual.tex:567–575` writes out dyadic $[u,2u]$ Cauchy–Schwarz ($\delta^2 u^{-1/2}\log(2+u)$ + $[0,1]$) and notes $(\delta T)^2\lesssim_{\rm log} 1$ on both ranges. | **CLOSED** |
| 11 | `ES-4` | ES | $\sqrt T$ cost of bounded part in $\X$ was implicit | `residual.tex:237–241` explicitly notes integrating in time for $L^\infty_t\HH$ and paying a further $\sqrt T$ for $\X$. | **CLOSED** |
| 12 | `ES-5` | ES | Unnecessary $\sup|w|\lesssim(\Pi w^2)^{1/2}$ comparison for increments in Thm 6 | `selection.tex:52–58` uses $\Pi w^2\ge c>0$ only on the launch patch for $\|h J_Z\|_2\lesssim\delta$ and uses invariance directly for $\|p S(-s)(DL(s))J_Z\|_2\le C\|L'(s)\|_\infty\|wJ_Z\|_2$. | **CLOSED** |
| 13 | `ES-6` | ES | $C^1$ tests in distributional formula of $Q_h$ needed smooth approximation | `selection.tex:167–175` proves uniform bound for smooth rotation-invariant tests and passes to $C^1$ via smooth approximation and rotation averaging. | **CLOSED** (minor implicit $C^1$-extension noted in `FINAL-ES-3`) |
| 14 | `ES-7` | ES | Three error ratios in Proof of Thm 1 shown under *"In the first range"* only | `selection.tex:195–211` applies the three ratios explicitly in both ranges and checks powers $2-\beta, 2-\beta, 3/2-\beta$ below $3/2$ and $\beta g(\beta)<2$ on $[3/2,5/2]$. | **CLOSED** |
| 15 | `ES-8` | ES | Prop 8(ii) left $d\ge 2$ and large fixed $C$ implicit | `returns.tex:26–31` explicitly states *"with fixed integer length $d\ge 2$ and sufficiently large fixed $C$"*. | **CLOSED** |
| 16 | `ES-9` | ES | (a) Conservative $\lesssim_\eta$ on $L$ in Thm 9; (b) $|I''|\le 4$ case in `(6.9)`; (c) large $C$ in `comparison.tex` | (b) `amplification.tex:492` adds $|I''|\le 4$ bound; (c) `comparison.tex:40` adds *"sufficiently large fixed $C$"*; (a) `amplification.tex:19–29, 732` replaces $\lesssim_\eta$ by literal `$L = \delta^{-1}\log^{p_X+\eta}(1/\delta)$`. | **PARTIAL / REGRESSION (`FINAL-LRG-1`)**: (b),(c) cleanly closed; tightening (a) to literal `$=$` makes $t_+ \approx L/(1-h_0) > L$ strictly exceed *"the displayed upper time"* $L$. |
| 17 | `ES-10` | ES | Thm 13 $M\le 1$ in well-switching and $SO(3)$ averaging of continuous tests implicit | `transfer.tex:76–78, 104–106` explicitly imposes $M\le 1$ and $M^\alpha D_i^{2/3-\alpha}\lesssim M^{2/3}\le 1$; `transfer.tex:132–136` averages continuous tests over simultaneous $SO(3)$ rotations. | **CLOSED** |
| 18 | `ES-11` | ES | Direct import list omitted Stream B Lemmas 10–11 inside Proof of Thm 4 | `main.tex:189–195` explicitly lists *"Theorem~4 there including Lemmas~10--11 of its proof"*. | **CLOSED** |
| 19 | `ES-12` | ES | Range-1 log-free summary sentence omitted `\|B\|_{\X}` | `residual.tex:43–46` explicitly writes *"the phase, field (including $\|B\|_{\X}$), unit, work and variation bounds hold without logarithms"*. | **CLOSED** |

**Summary of v1-to-v2 closure:** **18/19** cleanly closed with zero regression (all **3/3 LRG**, all **4/4 FS**, **11/12 ES**); **1/19** (`ES-9` part (a)) introduced a new trivial-to-fix literal-inequality regression (`FINAL-LRG-1`).

---

## 3. Full Result-by-Result Verification Table (All 13 Numbered Results)

| # | Result (`\label`, Page) | Source File | Blind Verdict | Final Verdict | Findings & Key Verification Notes |
|---:|---|---|---|---|---|
| 1 | **Theorem 1** (`th:positive`, p. 2) — Positive horizons | `main.tex` (proof `selection.tex`) | SOUND (dep. `BLIND-LRG-4`) | **SOUND** | `FINAL-ES-9` (Range 2 rescaling verified against bundled `16A`/`15A v2`). Verified $g(\beta)=\min\{\frac{1}{\beta-1},\frac{3}{\beta+3/2}\}$: $g(3/2)=1, g(2)=6/7, g(9/4)=4/5, g(5/2)=2/3$, $\max_{[3/2,5/2]}\beta g(\beta)=9/5<2$, strict improvement over fixed-star $1/\beta$, monotonicity in $d=\|h\|_X$ near $0$, and fixed $C_0$ independent of $\beta$. |
| 2 | **Proposition 2** (`lin:main`, p. 3) — Quadratic dynamic field | `linear.tex` | SOUND | **SOUND** | `FINAL-ES-7` (minor). Verified all exact rational bootstrap exponents ($25/42\to -8/7 \to -59/35 \to -19/10$, $\alpha=42/25$, $451/225 = 2+1/225 > 2+1/300$), exact shear identity $\nabla_v g = G_v - (\nabla_v\log\Omega)C_g$, dyadic bounds `(2.9)`, $U_{d_2}\in L^1(\HH)$, and $\Gamma*U_{d_2}$ convolution `(2.4)`. |
| 3 | **Lemma 3** (`lin:free`, p. 4) — Free estimate and a thin collar | `linear.tex` | SOUND WITH LRG | **SOUND WITH LRG** | `FINAL-LRG-3` (missing "$C_0\delta$ sufficiently small" hypothesis in `(2.5)`), `FINAL-ES-7`. Verified $a_y, c_y\ge 0$, $-\Omega_y\asymp 1$ (including numerically on $n=7/2$ Lane–Emden star), $y$-IBP, 3D Hardy on smooth $\mathcal O$, top-shell trace via $\partial_\ell\Omega|_{E=e_c}>0$, and collar duality `(2.5)`. |
| 4 | **Lemma 4** (`lin:inverse`, p. 5) — An integrable inverse kernel | `linear.tex` | SOUND | **SOUND** | Verified $(c-a)|\partial_c V_m(r)|$, zero boundary atoms in $\partial_y D_m$, $r_0^2+(r+r')r_0\le 3rr'$ cancelling $(rr')^{-1}$, $H^1_\xi(\mathrm{HS})$ convergence $\sum m^{-2}\sqrt m$, $\Gamma\in L^1(\mathrm{HS})$, and half-line convolution $t(\Gamma*V_+)$. |
| 5 | **Proposition 5** (`prop:resid`, p. 9) — Quadratic residual removal | `residual.tex` | SOUND WITH LRG/FS | **SOUND WITH FS** | `FINAL-FS-1` (BV wording of `(3.8)`), `FINAL-ES-1`, `FINAL-ES-2`, `FINAL-ES-4`, `FINAL-ES-7`, `FINAL-ES-9` (downgraded from `BLIND-LRG-4`). Verified commutator `(3.9)`, interior/surface split of $L'\partial_w z_b$, small-ball `(3.18)`, two-derivative `(3.19)` (zero boundary measure), $K=\delta^{-2}T^{-3/2}$, high-harmonic elimination $Q/K=\delta^4 T^{3/2}$, and Young absorption $(\delta T)^2\lesssim_{\rm log} 1$. |
| 6 | **Theorem 6** (`th:quad`, p. 16) — Energy, drift & quadratic coefficient | `selection.tex` | SOUND (dep. `BLIND-LRG-4`) | **SOUND** | `FINAL-ES-3`, `FINAL-ES-7`, `FINAL-ES-9`. Verified exact energy/virial identity `(4.1)`, expansion `(4.2)`–`(4.3)`, scattering formula `(4.4)` (exact sign $+1/2$ confirmed numerically to $1.01\times 10^{-11}$ on discrete Hamiltonian Vlasov toy), late and initial $\delta^2 t$ drift directions, Gevrey annulus regularity, homology $Q_h$ `(4.5)`, and distributional expansion $Q_h = f_*+a_2-pNC_2^\infty+O_{(C^1)^*}(d^3)$. |
| 7 | **Proposition 7** (`cas`, p. 18) — Two incompatible requirements | `selection.tex` | SOUND | **SOUND** | `FINAL-ES-7` (wording). Verified linear invariant $\int g^2/p - \|L\|_{\HH}^2$ (confirmed numerically to $2.54\times 10^{-11}$), static-gap lower bound, homology scaling $\lambda_h^{-3/2}$, $L^1$ incompatibility, and contraction+virial contradiction on spherical equilibria in the well regime. |
| 8 | **Proposition 8** (`th:transfer`, p. 19) — Transfer at and above the order | `returns.tex` | SOUND WITH LRG/FS | **SOUND WITH LRG/FS** | `FINAL-LRG-2` (quantifier inversion in quiet-observation bound for part (iii)), `FINAL-FS-3` (*"lower tests"* vs *"upper tests"*), `FINAL-ES-6`. Verified `(5.1)`, 6D Gagliardo–Nirenberg small height, and $o(b)$ moving-well drift on chains. |
| 9 | **Theorem 9** (`th:amplification`, p. 20) — Growing echo chain | `amplification.tex` | SOUND WITH LRG | **SOUND WITH LRG** | `FINAL-LRG-1` (v1 `ES-9` regression: literal $L$ yields $t_+\approx L/(1-h_0) > L$, strictly past *"the displayed upper time"* $L$; 1-line fix). Verified `(6.2)` across $q\ge 1$ (including $q=1$, fractional $q$, $\beta=q$), Gevrey quiet interval, exact resonance $nt_{j+1}=mt_j+M$, cone preservation (simulated 100 steps in $\mathbb R^{50}$), $a_j$-normalized window tail, $o(bL^{q-\beta})$ moving drift, and rigid-fit invariance. |
| 10 | **Lemma 10** (`amp:contract`, p. 23) — Sharp weighted contraction | `amplification.tex` | SOUND | **SOUND** | `FINAL-ES-5`. Verified exact sign/phase of $H_{mn}$ and `(6.5)` $\to$ `(6.10)` (confirmed numerically to $2.44\times 10^{-7}$), $C^{1,1/2}$ mean shear, rectangle constant $2\pi/\sqrt{|mn|}\|H\|_\infty$, $\sup z^{j+2}e^{-z}/j!\le (j+1)(j+2)$, contraction $<1-ch_0$ ($0.931<1$ at $C_0=40, h_0=10^{-3}$), $n<\sqrt N$ suppression, dyadic-overlap tail, and $[v,v']$ extension. |
| 11 | **Lemma 11** (`amp:phase`, p. 25) — Autonomous error estimates | `amplification.tex` | SOUND | **SOUND** | Verified $D_*\le L^{-2+2\tau}$, weighted field error $bL^{-1/25}$ via exact $\omega^2$ prefix IBP, $H=L^{1-3/64}$ and $H^{-1/2}_t$ frequency-split bound `(6.9)`, exact $D^2 B$ IBP identity, and all 5 strictly negative closing ratios ($-1/32, -1/128, -1/2-1/32, -1/64+2\tau, -3/128+2\tau$). |
| 12 | **Proposition 12** (`th:switch`, p. 29) — Transfer between tests | `transfer.tex` | SOUND WITH FS | **SOUND WITH FS** | `FINAL-FS-4` (statement omits $\beta\ge 0$, small $\delta$, and local well premises). Verified both directions (Schwartz-mean Duhamel + `[well, Prop. 3]` contraction; frozen $G_T$ + variation + homology energy correction) and power-threshold corollary below $1$. |
| 13 | **Theorem 13** (`th:criterion`, p. 30) — Stopped criterion in spatial energy alone | `transfer.tex` | SOUND | **SOUND** | Verified persistence `(7.2)`, interpolation $\alpha\in(\max(\frac{1}{\rho+1/2},\frac{2}{5}),\frac{2}{3})$ and $\gamma=\frac{5\alpha-2}{2-\alpha}<1$, residence bound, well-switch dominance $M^\alpha D_i^{2/3-\alpha}\lesssim M^{2/3}\le 1$, $K^{1-\alpha}$ bootstrap, backward-flow support exclusion, $\mathcal F$-convergence, weak convergence $G_t\rightharpoonup G_\infty$, and $\beta>3/2$ corollary. (Prose at `transfer.tex:154–157` inherits `FINAL-LRG-1`.) |

---

## 4. Detailed Final Findings Catalogue (Phase B)

### Local Rigor Gaps (`LRG`: 3 Final)

#### `FINAL-LRG-1` — `paper/amplification.tex:19–29, 732–736` & `paper/transfer.tex:154–157` (v1 $\to$ v2 Regression from `ES-9` Repair)
- **Issue:** Theorem 9 sets $L = \delta^{-1}\log^{p_X+\eta}(1/\delta)$ literally (`amplification.tex:19–23, 732`) and concludes *"Thus every fixed uniform constant fails **by the displayed upper time** both for a single static fit and for the instantaneous well"* (`amplification.tex:29–30`). Similarly `transfer.tex:154–156` asserts violation of `(7.1)` *"by the time in Theorem~\ref{th:amplification} used at $\beta=1$"*. However, with the verbatim construction parameter $L = \delta^{-1}\log^{p_X+\eta}(1/\delta)$ at line 732, the echo center $t_{j_*} = \frac{NL+j_* M}{N-j_*} = \frac{1}{1-h_0} L + O(L/N)$ strictly exceeds $L$, so the second observation $t_+ \in [t_{j_*}-L^{\tau/2}, t_{j_*}+L^{\tau/2}]$ (and the entire final window used in `transfer.tex:155–157`) lies strictly to the right of $L$ by the fixed factor $(1-h_0)^{-1} > 1$.
- **Origin:** Replacing v1's conservative $\lesssim_\eta$ with exact `=` when repairing v1 `ES-9` exposed the factor $(1-h_0)^{-1}$.
- **1-Line Fix:** At `amplification.tex:732`, choose the construction parameter $L_{\rm c} = \frac{1-h_0}{2}\delta^{-1}\log^{p_X+\eta}(1/\delta)$ (the $\log^\eta$ slack in `(6.2)` and $L^{\tau/2-10^{-6}}$ slack absorb the fixed constant $\frac{2}{1-h_0}$, placing $t_{\rm in}$, $t_+$, and the entire final window strictly inside $(0, L)$); alternatively replace *"by the displayed upper time"* by *"by a fixed multiple of the displayed upper time"*.

#### `FINAL-LRG-2` — `paper/returns.tex:47–52` (Proof of Proposition 8(i), (iii): Quantifier Inversion)
- **Issue:** Lines 47–52 state: *"The quiet observation can be made an arbitrarily small fixed fraction of $b$ by taking $L$ large and then the radius cap small. This proves the strict upper tests, taking $L$ sufficiently large but fixed for the bounded horizon at a given $C$, or sending it to infinity at fixed radius."* Choosing the radius cap *after* $L$ prevents sending $L\to\infty$ at fixed radius.
- **Unblinded Verification & Fix:** Bundled `20A v2` (`verify/inputs/frontier_c_k2_sharp_damping_echo_threshold_v2/paper/echo.tex:596–673`) proves the uniform order: fix the radius cap $r_0 < r_*$ small FIRST (independently of $L$), giving $\|B - b V_d\|_{\X([0,T_1])}\le C b^2$ uniformly for all $L\ge 1$, and THEN take $L$ sufficiently large (making both $A_- = O(L^{-c_0})$ and $C b = C r_0 L^{-q}$ arbitrarily small fractions of $1$). Reverse the phrasing to *"by taking the radius cap small and then $L$ sufficiently large"*.

#### `FINAL-LRG-3` — `paper/linear.tex:43–48` (Lemma 3 `\ref{lin:free}`: Missing Smallness Hypothesis on $C_0\delta$)
- **Issue:** Equation `(2.5)` bounds $\left\|\int w S(t)a_1\,dv\right\|_{L^2(\R_t\times\R^3_x)} \lesssim_{C_0} \delta\|a_1\|_\infty$ for bounded spherical $a_1$ supported on $|E-e_c|\le C_0\delta$ (including the exterior portion), without hypothesizing that $C_0\delta$ is sufficiently small. The proof requires $e_c + C_0\delta < 0$ (bounded negative-energy orbits inside a fixed spatial box, $a\gtrsim\ell$) and persistence of $\partial_\ell\Omega|_E > 0$ on *"a sufficiently narrow fixed collar"* (`linear.tex:67`). Without small $C_0\delta$, the collar crosses $E=0$ into unbound orbits where $\Omega$ is undefined and the statement fails.
- **1-Line Fix:** Add *"for sufficiently small $C_0\delta$"* (or *"for $0 < \delta \le \delta_0(C_0)$"*) to Lemma 3.

---

### Formal Slips (`FS`: 4 Final)

1. **`FINAL-FS-1` (`paper/residual.tex:152–154`):** States that `(3.8)` extends *"with both factors of bounded variation in the indicated norms before free transport."* Only $S(-t)e(t)$ is pulled back before free transport; the multiplier $a(t)$ must be untransported BV in $L^\infty$ (free-transporting $a(t)$ allows zero-mode beating $m_1+m_2=0$ and breaks `(3.8)`). All actual applications (`residual.tex:161, 225`) use untransported $a(t)$, so proofs are unaffected.
2. **`FINAL-FS-2` (`paper/comparison.tex:69`, Table 2 Row 3; also `STATUS.md:55`):** Lists `$\beta < q$` instead of `$1 \le \beta < q$` for the growing-chain upper time $D_\delta n^{p_X+\eta}$. Theorem 9 (`amplification.tex:13`) and Lemma 11 (`D_* \le L^{-1-\beta+2\tau} \le L^{-2+2\tau}`) strictly require $\beta \ge 1$.
3. **`FINAL-FS-3` (`paper/returns.tex:36`, Proposition 8):** Writes *"The lower tests allow independent rigid motions of the fields."* Throughout the package (`main.tex:111`, `returns.tex:50`, `comparison.tex:5,49`, `STATUS.md:43`), tests bounding the horizon from above (via force lower bounds) are uniformly called *"upper tests"*.
4. **`FINAL-FS-4` (`paper/transfer.tex:7–16`, Proposition 12):** Statement omits standing hypotheses $\beta \ge 0$ (used in Direction 2 for $\int_t^T \av s^{-\beta}\,ds \le (T-t)\av t^{-\beta}$), *"sufficiently small $\delta>0$"* (needed for `[well, Prop. 3]` contraction and `(1.3)`), and the local well premises (mentioned only in prose at line 4).

---

### Exposition / Style / Clarity Nits (`ES`: 9 Final)

1. **`FINAL-ES-1` (`paper/residual.tex:34,38,59–61`):** Terse justification of log/$\delta^{-\eta}$-free bounds on $\|f-f_*\|_\infty$ and $\|V-B_0\|_{\HH}$ in Range 2 alongside $\int\|A'\|_\infty\lesssim_{\rm log}\delta$ (confirmed verbatim in bundled `16A/closure.tex:94–110` via $\delta^2 T\ll 1$ absorption).
2. **`FINAL-ES-2` (`paper/residual.tex:289–308`):** Standard interior mollification justifying characteristic integration of weak $H^1(\mathcal O)$ function $q-z_b$ on the strictly interior backward tube $\{E < e_c - C_1\delta\}$ left implicit.
3. **`FINAL-ES-3` (`paper/selection.tex:164–192`):** In the distributional expansion of $Q_h$, bounded $C^1$-extension of tests from the box to an orbit-invariant band and the already-proved final triangle step $\|pN(V(s_d)-C_2^\infty)\|_2\lesssim d^3$ are left implicit.
4. **`FINAL-ES-4` (`paper/residual.tex:317–318`):** Syntactically inverted wording *"replacing the current coefficient by the potential coefficient divided out of $im\Omega$"* (means dividing the current coefficient $(DZ)_m$ by $im\Omega$ to obtain $Z_m$).
5. **`FINAL-ES-5` (`paper/amplification.tex:216–232, 276–285`):** Minor proof compressions in `(6.4)` (sup-norm sum is $O(1)$; elementary Cauchy hint vs complete Poisson-extension proof) and Lemma 10 (Fubini/FTC for differentiating under the $u$-integral in the $n=0$ mean shear).
6. **`FINAL-ES-6` (`paper/returns.tex:19, 86`):** Informal internal shorthand *"16D and 17C"* at line 19; compressed rigid-motion transfer sentence at line 86.
7. **`FINAL-ES-7` (`linear.tex:90–95,263`; `residual.tex:160,362,512`; `selection.tex:19–25,225–233`):** Minor local compressions (fixing $\hat x$ / $(r,y)$ coordinate switch in $\Omega(r,0)$; implicit radial integration for $\|L_1\|_\infty$; non-circular forward reference to $V(0)=0$; unstated display of $r^{-1/2}$-weighted current; conservative $O_{\rm log}(T\delta^{9/2})=O_{\rm log}(\delta^3)$; $\eta$-dependence of Range 2 endpoint in Thm 6; *"through cubic order"* meaning $O(\delta^3)$ in Prop 7).
8. **`FINAL-ES-8` (Cross-file notation overloads):** Reuse of $d, h_0, V, C_0, z, \rho, \lambda$ across sections (locally disambiguated).
9. **`FINAL-ES-9` (Downgraded from `BLIND-LRG-4`, `paper/residual.tex:48–60`):** Range 2 rescaling of internal budget exponents `(1/10000, 1/1000, 3/2000)` of `[sixteen, Thm. 1]` was unverifiable from `paper/*.tex` alone in Phase A. Unblinding bundled `verify/inputs/frontier_c_echo_cancellation_vs_cascade/paper/closure.tex:3,90,148–163,176,185,204–206`, `short.tex:12`, and `frontier_c_modulated_well_global_damping_v2/paper/main.tex:675,732,862,992–994` **100% confirmed** every claim: all four phase losses $\max\{(b_0+3a_0)/2, a_0+u_0/2, 2b_0-u_0, a_0+b_0-u_0/2\}=17/20000<b_0$, $2u_0>b_0$, and $u_0/2>a_0$ are homogeneous of degree 1; all four rough margins `(1/16, 1/8, 1/80, 3/8)` strictly improve under $\lambda\in(0,1]$; $\kappa=1/128$ is unchanged; and $M\sqrt c < a_0/2$ holds after fixing $M$. Retained only as an exposition/self-containment remark.

---

## 5. Blind-vs-Unblinded Diff (Phase A $\to$ Phase B)

| Blind Finding ID | Blind Severity | Phase B Action | Final ID & Reason |
|---|---|---|---|
| `BLIND-LRG-1` | LRG | **Confirmed (identified as v1 `ES-9` regression)** | `FINAL-LRG-1` (`amplification.tex:19–29,732`, `transfer.tex:154–157`). Unblinding `verify/AUDIT.md` revealed this regression was introduced when changing v1's $\lesssim_\eta$ on $L$ to literal `=`. |
| `BLIND-LRG-2` | LRG | **Confirmed against bundled `20A v2`** | `FINAL-LRG-2` (`returns.tex:47–52`). Bundled `20A v2/echo.tex:596–673` confirms uniform quantifier order ($r_0<r_*$ first, then $L$ large). |
| `BLIND-LRG-3` | LRG | **Confirmed** | `FINAL-LRG-3` (`linear.tex:43–48`). Collar `(2.5)` requires $C_0\delta$ sufficiently small. |
| `BLIND-LRG-4` | LRG | **Downgraded to ES** | `FINAL-ES-9` (`residual.tex:48–60`). Every homogeneity and margin claim verified verbatim against bundled `16A/closure.tex`, `16A/short.tex`, and `15A v2/main.tex`. |
| `BLIND-FS-1` | FS | **Confirmed** | `FINAL-FS-1` (`residual.tex:152–154`). |
| `BLIND-FS-2` | FS | **Confirmed + extended to `STATUS.md`** | `FINAL-FS-2` (`comparison.tex:69` and `STATUS.md:55` both omit `$1\le$`). |
| `BLIND-FS-3` | FS | **Confirmed** | `FINAL-FS-3` (`returns.tex:36`). |
| `BLIND-FS-4` | FS | **Confirmed** | `FINAL-FS-4` (`transfer.tex:7–16`). |
| `BLIND-ES-1..8` | ES (8) | **Confirmed** | `FINAL-ES-1..8` (`FINAL-ES-1` verified against `16A/closure.tex:94–110`). |

---

## 6. Fresh Blind Python Verification (Phase A)

Both scripts ran strictly single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit dir, matrix sizes $\le 50$, no polyfit, runtime $<0.7$s total):

1. **`scripts/blind_verify.py` (`logs/blind_verify.log`, 0.533s, exit 0):**
   - **Theorem 1:** Exact rational verification of $g(\beta) = \min\{\frac{1}{\beta-1},\frac{3}{\beta+3/2}\}$ at $\beta = 3/2, 2, 9/4, 5/2$ ($1, 6/7, 4/5, 2/3$), $\max_{[3/2,5/2]}\beta g(\beta) = 9/5 = 1.8 < 2$, all 3 error ratios on both ranges, and monotonicity in $d$ near $0$.
   - **`linear.tex` Subsec. 2.1:** Exact rational verification of $25/42 \to -8/7 \to -59/35 \to -19/10$, $\alpha=42/25$, and $5/3 + \alpha/3 - 2/9 = 451/225 = 2+1/225 > 2+1/300$.
   - **Lane–Emden $k=2$ ($n=7/2$) star & orbit geometry:** RK4 integration ($R_* = 9.535805$, $M_* = 1.890557$, $e_c = -0.198259$) confirmed $-\Omega_a > 0$, $-\Omega_c > 0$, $r_{\rm circ}(e_c)/R_* = 0.5116 < 1$, $\partial_\ell\Omega|_{E=e_c} > 0$, $a_y, c_y \ge 0$, $-\Omega_y > 0$, trace pairing $|Z_m - \langle Z, T_m\rangle| = 3.41\times 10^{-16}$, and $m^2\|T_m\|^2 = 0.041690 \to D_0 = 0.041680$.
   - **Theorem 6 & Proposition 7 (`C_2^\infty` and energy/scattering identities):** Discrete Hamiltonian Vlasov toy verified linear energy conservation ($|\Delta E_{\rm lin}| = 2.54\times 10^{-11}$), exact scattering identity `(4.4)` ($\max|\mathrm{LHS}-\mathrm{RHS}| = 1.01\times 10^{-11}$, exact sign $+1/2$), and homology scaling exponents.
   - **Theorem 9 & Lemmas 10–11:** Verified $\sup z^{j+2}e^{-z}/j! \le (j+1)(j+2)$ ($j=0..50$), explicit contraction bound $0.9310 < 1$ ($C_0=40, h_0=10^{-3}$), 7 parameter regimes ($H^1, C^1, H^{3/2}, H^{13}, W^{13,\infty}, H^{20}$ including $\beta=q$) with exact `Fraction` echo resonance $nt_{j+1}=mt_j+M$, 100-step $\mathbb R^{50}$ cone-preservation simulation (`max_rel_dist = 0.00318 <= 0.015`, `prod_norm = 1.0018`), and all Lemma 11 closing exponents.
   - **Theorem 13:** Verified $\alpha \in (\max(\frac{1}{\rho+1/2}, \frac{2}{5}), \frac{2}{3})$, $\gamma \in (0, 1)$, dyadic summability $1-\alpha/2-\rho\alpha < 0$, $K^{1-\alpha}$ bootstrap, and $1<\rho<3/2$ direct horizon.
2. **`scripts/blind_verify_nonlinear_echo.py` (`logs/blind_verify_part2.log`, 0.101s, exit 0):**
   - Verified time-domain `(6.5)` vs frequency-domain `(6.10)` (`rel_err = 2.44e-7`, exact $2\pi/n$ constant, peak at $t_{j+1}$, rectangle bound verified).
   - Verified 10-step chain telescoping weight identity (`rel_err = 8.69e-16`), weighted step norm $0.7407 < 1$ vs unweighted gain $5.24\times 10^8 > e^{20}$.
   - Verified Proposition 5 $K=\delta^{-2}T^{-3/2}$ absorption identities and `(3.18)` dyadic sum scaling.

---

## 7. Phase B Isolated Replay, Independent PDF Rebuild & Rung 7 Check

### 7.1 Isolated Replay (`sh verify/reproduce.sh --with-inputs`)
Executed in isolated copy `replay/` (output redirected outside `replay/` to `logs/replay.log`):
- **Exit status:** `0` (`2026-12-20T17:40:38Z` – `17:40:45Z`, 7 seconds).
- **Independent `shasum -a 256 -c` checks:** `PACKAGE.sha256` (60/60 OK, exit 0) and `verify/INPUTS.sha256` (39/39 OK, exit 0).
- **Closed package, receipt, controls & verbatim contract:** PASS (all 60 hashed entries verified; 7 malformed manifest & 6 simulated TeX log negative controls rejected; `"unfiled": true`, `"review": {"status": "pending"}`; Contract line 3 exact match in `STATUS.md`, `HANDOFF.md`, `paper/comparison.tex`).
- **Diagnostics & controls:** `diagnostics/exact.py` PASS (20/20 rational pairs + 20 controls rejected, matches `verify/exact.log`); `diagnostics/numeric.py` PASS (18/18 float pairs + 18 controls rejected, matches `verify/numeric.log`).
- **Dual serial `pdflatex` rebuilds & layout:** PASS (3 passes each, stable `.aux`, 0 final warnings/bad boxes/missing glyphs/undefined references, 0 Type 3 fonts, 13 numbered results in order, 33 pages raster/margin verified, byte-identical to `paper/main.pdf`, matches `verify/build.log`).

### 7.2 Independent Clean `pdflatex` Rebuild, `cmp`, & Cross-Reference Audit
- Compiled the 8 `.tex` files independently in `tmp/indep_pdf/` (3 passes, `env -i`, `SOURCE_DATE_EPOCH=1797724800`, `-no-shell-escape`, log `logs/indep_pdflatex.log`):
  - `cmp aux2.bak aux3.bak` $\to$ **EXIT 0** (stable `.aux`, 75 labels, 13 theorems in exact order 1–13).
  - `cmp tmp/indep_pdf/main.pdf target/paper/main.pdf` $\to$ **EXIT 0 (BYTE-IDENTICAL)**, SHA-256 `9dfcf3745b28ba78b67fff5686c0ce5897953a69eb19c4cfe01d51a27718ebb5`.
  - Final `main.log` defect grep (`!`, `warning`, `overfull`, `underfull`, `missing character`, `undefined reference`, `multiply defined`, `fatal error`): **0 hits**.
  - `pdfinfo`: 33 pages, US Letter; `pdffonts`: 0 Type 3 fonts.
- `scripts/phase_b_check_refs.py` (`logs/phase_b_refs.log`): Verified **100%** of equation numbers, page links, and `verify/AUDIT.md` v2 line-number links against `main.aux` and `paper/*.tex`.

### 7.3 Rung 7 Overclaiming Check
**ZERO Rung 7 overclaiming.** `paper/main.tex`, `paper/comparison.tex`, `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md` consistently report **"Rung 7 remains open"** / **"Rung 7 OPEN"**, label all project inputs provisional, give diagnostics zero proof weight, and keep `milestone.json` unfiled with pending review.

---

## 8. UTC Timeline & Target Hash/Stat Invariance Proof

### 8.1 Exact UTC Timeline (`logs/timeline.log`)
| Milestone | UTC Timestamp | Evidence File |
|---|---|---|
| Target START SHA-256 & stat pinned (61 files) | `2026-12-20T16:57:37Z` – `16:57:38Z` | `hashes/START_SHA256.txt`, `hashes/START_STAT.txt` |
| Blind Python verification Part 1 (`blind_verify.py`, exit 0) | `2026-12-20T17:16:26Z` | `scripts/blind_verify.py`, `logs/blind_verify.log` |
| Blind Python verification Part 2 (`blind_verify_nonlinear_echo.py`, exit 0) | `2026-12-20T17:18:07Z` | `scripts/blind_verify_nonlinear_echo.py`, `logs/blind_verify_part2.log` |
| Phase A Blind Verdicts & hashes frozen | `2026-12-20T17:38:53Z` | `blind/BLIND_VERDICTS.md`, `hashes/BLIND_FREEZE_SHA256.txt` |
| Phase B Unblinded inspection started | `2026-12-20T17:39:02Z` | `logs/timeline.log` |
| Isolated replay (`sh verify/reproduce.sh --with-inputs`, exit 0) | `2026-12-20T17:40:38Z` – `17:40:45Z` | `logs/replay.log` |
| Independent clean 3-pass `pdflatex` + `cmp` (exit 0) | `2026-12-20T17:40:57Z` – `17:40:59Z` | `logs/indep_pdflatex.log` |
| Target END SHA-256 & stat pinned & confirmed 100% identical | `2026-12-20T17:44:51Z` – `17:44:52Z` | `hashes/END_SHA256.txt`, `hashes/END_STAT.txt` |

### 8.2 Blind Freeze SHA-256 Digest (`hashes/BLIND_FREEZE_SHA256.txt`)
```text
f1ad48b179f1d28be5a48144463aa49c0c8950d5fdab7b14c6aa65592bea406a  blind/BLIND_VERDICTS.md
b0352d57c689cadfec84d9aeddc42a396f5a90240b352908008e37927bb0243b  scripts/blind_verify.py
1ff273db1badef7f9ceccf4a3428ff6b63a4d1f0e73bd64876c9559008e626e  scripts/blind_verify_nonlinear_echo.py
014927af9325e61cca13bc637fde205ece868798a1ad9b06842d7fa743fafbad  logs/blind_verify.log
afb2b752c747fc73461d1221ec8419c8dff0e75808e6704ccf829f07d5332a00  logs/blind_verify_part2.log
```

### 8.3 Target Hash & Stat Invariance Proof (61/61 Files — 100% Identical)
```text
START_SHA256.txt SHA-256: dfae1b348527bde2c11aaae7a8df5fb2cd5f06c7b60b055c051ac9c9b64ceaa0
END_SHA256.txt   SHA-256: dfae1b348527bde2c11aaae7a8df5fb2cd5f06c7b60b055c051ac9c9b64ceaa0
cmp START_SHA256.txt END_SHA256.txt -> EXIT 0 (100% IDENTICAL)

START_STAT.txt   SHA-256: a08db652955353f6728a781ed01c9171517535156523f757a70e08806e744900
END_STAT.txt     SHA-256: a08db652955353f6728a781ed01c9171517535156523f757a70e08806e744900
cmp START_STAT.txt END_STAT.txt     -> EXIT 0 (100% IDENTICAL: mode, size, mtime, path)
```
