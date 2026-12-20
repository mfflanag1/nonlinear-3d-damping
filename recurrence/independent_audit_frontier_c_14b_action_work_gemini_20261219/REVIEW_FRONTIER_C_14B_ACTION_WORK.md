# Independent Cross-Model Adversarial Audit Report: Frontier C · Shot 14B (`frontier_c_action_work_and_echo_closure`)

- **Target package:** `recurrence/frontier_c_action_work_and_echo_closure/` (*Signed action transport and a longer quadratic window in a compact star*, Frontier C · Shot 14B, produced by Codex, 19 December 2026)
- **Independent auditor:** 3rd independent model family — **Gemini Neon (XHigh)** (with 4 parallel blind read-only subagents + 3 fresh single-threaded blind Python verification scripts)
- **Audit directory:** `recurrence/independent_audit_frontier_c_14b_action_work_gemini_20261219/`
- **Protocol:** Strict two-phase blind-then-unblinded hostile audit under full read-only isolation (zero `git` commands, zero `/tmp` writes, zero target/sibling mutations, `TMPDIR` inside audit dir, single-threaded `python3 -B`)
- **Final Overall Verdict:** **VERIFIED — MATHEMATICALLY SOUND & REPRODUCIBLE (PASS WITH 1 MINOR STATEMENT REPAIR & 1 HARMLESS SIGN TYPO)**

---

## 1. Executive Summary & Explicit Severity Counts (`F / SG / LRG / FS / ES`)

### Taxonomy Definitions
- **F (Fatal):** Unfixable proof failure, false main theorem, or broken core mechanism.
- **SG (Serious Gap):** Major missing proof step or unjustified substantive bound.
- **LRG (Local Repairable Gap):** Missing explicit hypothesis or localized gap trivially repairable without altering the proof.
- **FS (Formal Slip / Minor Math Typo):** Sign typo, index/range mismatch, or non-sharp stated bound with zero impact on downstream validity.
- **ES (Expository / Stylistic):** Minor wording, notation reuse, or parenthetical clarity observation.

### Explicit Severity Counts

| Audit Phase | **F** (Fatal) | **SG** (Serious Gap) | **LRG** (Local Repairable Gap) | **FS** (Formal Slip) | **ES** (Expository / Stylistic) |
|---|---:|---:|---:|---:|---:|
| **Phase A (Strictly Blind — Frozen)** | **0** | **0** | **1** | **5** | **10** |
| **Phase B (Unblinded / Reconciled Final)** | **0** | **0** | **1** | **5** | **9** *(ES-8 resolved via `angle_time` Thm 7)* |

### Key Conclusions
1. **Zero Fatal Flaws and Zero Serious Gaps:** All 12 numbered results (Theorems 1, 2, 12; Propositions 3, 4, 5, 10; Corollary 6; Lemmas 7, 8, 9, 11) and all labeled equations are mathematically sound, subject to the explicitly declared spectral premise `\eqref{eq:R}` (mode exclusion at $k \in \{3/2, 2\}$) and explicitly flagged provisional sibling inputs (`[angle]`, `[levels]`, `[shot]`).
2. **Genuine Defects Caught Blind (Missed by Package Self-Audit & Diagnostics):**
   - **[LRG-1]** `paper/extension.tex:8–24` — **Theorem 12 omits the explicit small-$d$ hypothesis** ("for sufficiently small $d$"), which is mathematically required for $\Lambda = \log(2/d) > 0$, shell scaling $L^{-1/3} \gg d^{2/3}$, absorption $C\Lambda^3 d^{1/10} \ll 1$, and negativity of the causal energy $E_{P_t} \le -a/2 + Cd < 0$. (Trivial 4-word repair.)
   - **[FS-1]** `paper/main.tex:1178` — **Genuine sign typo in `[Q^0]` of Lemma 11:** the printed equation writes `+\sigma[J]` where exact finite-interval integration by parts with $z = \lambda + i\sigma$ gives `-\sigma[J]`. Confirmed symbolically and numerically (`scripts/blind_deep_analytic_checks.py`: error `3.13e-09` for `-\sigma[J]` vs. `0.1752` for printed `+\sigma[J]`). Zero downstream impact because line 1181 immediately applies the triangle inequality term-by-term.
   - **[FS-2]** `paper/extension.tex:15, 20, 241–242` — Absorption proves $Z \le C\Lambda^3$, which implies the stated $\Lambda^4$ bound with one unused factor of $\Lambda$ (inherited conservatively from `angle_time` Theorem 7).
3. **100% Bit-Exact Offline Reproducibility & Zero Overclaiming:**
   - All 19 `PACKAGE.sha256` entries, 18 `milestone.json` evidence hashes, and 21 `verify/INPUTS.sha256` entries pass (`ec=0`).
   - Isolated `sh verify/reproduce.sh --with-inputs` passes (`ec=0`), reproducing **3,783 exact comparisons (+ 3,783 rejected controls)** and **68 numerical comparisons (+ 68 rejected controls)** byte-for-byte, compiling two fresh serial 3-pass `pdflatex` builds with **0 final TeX warnings** (27 pages, 75 labels), leaving **zero stray `.replay.*`/`.work` files**, and matching archived `paper/main.pdf` byte-for-byte (`cmp ec=0`, SHA-256 `f9127e7e69064cb222f905def46402eb90e756c187637922b51c6a30eda89214`).
   - **Zero Rung 7 overclaiming:** `paper/main.tex`, `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md` all explicitly state **Rung 7 is open**, preserve the verbatim third contract line from `CONTRACT.md`, and flag all sibling inputs as provisional.
4. **Target Integrity:** START and END SHA-256 and `stat` (size + mtime) across all 20 target files are **100% identical** (`diff ec=0`).

---

## 2. Full Result-by-Result Verdict Table

| # | Result & Label | File & Lines | Core Content Verified | Phase A Blind Verdict | Phase B Final Verdict | Findings |
|---|---|---|---|---|---|---|
| 1 | **Theorem 1** (`th:cost`, Quadratic window) | `paper/main.tex:125–138, 1180–1226` | $c\Delta^2 \le \sup Q_n(T) \le C_\gamma\Delta^2$ for $T \le \Delta^{-\gamma}$, every $0 < \gamma < 122/149$, cutoff class under `\eqref{eq:R}`; `eq:cost`, `eq:boot`, `eq:finish` | **VERIFIED** (conditional on `\eqref{eq:R}` & provisional inputs) | **VERIFIED** (`angle_time` Thm 7 confinement $9/7 > 122/149$ confirmed) | Inherits `[FS-1]` (harmless); `[ES-8]` resolved |
| 2 | **Theorem 2** (`th:V`, Uniform signed estimate) | `paper/main.tex:190–319` | $\int \|I_t - I_s\|^2 dm_0 \le C_K d^2$ and $\mathcal V(s,t) \le C_K(d/(1+t-s) + d^{5/3})$ before $\sigma$, no `\eqref{eq:R}`; `eq:W`, `eq:V`, `eq:signed`, `eq:meanchange`, `eq:obschange` | **VERIFIED** | **VERIFIED** | `[ES-2]`, `[ES-3]`, `[ES-4]` |
| 3 | **Proposition 3** (`prop:smooth`, Sharp $C^2$ law size) | `paper/law.tex:5–104` | $\mathcal L_2(s,t) \le C_K d^2$ for Cartesian $C^2$ radial tests and sharp attained lower bound $\mathcal L_2(0, t_0) \ge c d^2$ | **VERIFIED** | **VERIFIED** | `[ES-1]`, `[ES-2]` |
| 4 | **Proposition 4** (`prop:bir`, Signed moving-well identity) | `paper/main.tex:346–370` | Finite-history causal Birkhoff corrector $\Phi_t^L(P_t)$ held at current well, exact moving-well identity `eq:bir`, multipliers `eq:pole` | **VERIFIED** | **VERIFIED** | None |
| 5 | **Proposition 5** (`prop:res`, Sharp resonant test) | `paper/main.tex:387–433` | Exact resonant work mode $-i m V_m$ independent of $\theta_0$, obstruction to bounded primitive, $O(L^2)$ shear derivative growth | **VERIFIED** | **VERIFIED** | `[ES-5]` |
| 6 | **Corollary 6** (`cor:tail`, Conditional tail criterion) | `paper/main.tex:449–496` | Instantaneous corrector `eq:slow`, chord formulas `eq:turn`, barrier $\sigma=\infty$, $\mathcal V(s,t)\to 0$ and equilibrium selection under `eq:additional` | **VERIFIED** | **VERIFIED** (Shot 12A Thm 16 / Cor 17 interface confirmed) | None |
| 7 | **Lemma 7** (`lem:tails`, Time tails from both turns) | `paper/tails.tex:1–175` | `eq:tails`, `eq:Ktail`, `eq:coeff`, `eq:shift`, non-UMD PV boundary translation, Volterra half-line truncation | **VERIFIED** | **VERIFIED** | `[FS-3]`, `[ES-6]` |
| 8 | **Lemma 8** (`lem:out`, Outgoing test at finite resolution) | `paper/main.tex:574–657` + `trace.tex` + `weighted.tex` | `eq:qsize`, `eq:qder`, `eq:qtail`, `eq:qlate`, `eq:tracecur`, `eq:tracevol`, dual weight `eq:weighted`, dyadic `eq:temporaltrace` | **VERIFIED** | **VERIFIED** | `[FS-4]`, `[FS-5]`, `[ES-7]` |
| 9 | **Lemma 9** (`lem:pair`, Transported pairing) | `paper/main.tex:800–874` | `eq:pair`, `eq:pairid`, period ratio $\nu_y$, normalized-period $\pa_w Q$, history split at $N^2$, $\delta S N \le N^{-2}$ | **VERIFIED** | **VERIFIED** | `[FS-5]` (shorter-limit note) |
| 10 | **Proposition 10** (`prop:tilt`, Concentration estimate) | `paper/main.tex:876–995` | `eq:bad`, `eq:strong`, `eq:staticpair` ($N^{-4}$), `eq:Ypair`, `eq:tilt` ($O(\|\delta u\|^{5/2})$), `eq:coerc`, $F = C_\rho N^{5/9+\rho}$ | **VERIFIED** | **VERIFIED** | None |
| 11 | **Lemma 11** (`lem:source`, Two portions of height strip) | `paper/main.tex:1058–1178` | `eq:source`, `eq:var`, `eq:resolve`, `eq:fold`, `eq:poleint`, `eq:JK`, `eq:length`, `eq:Abel` ($b < 4$), `eq:spread` | **VERIFIED** (1 harmless sign typo in `[Q^0]`) | **VERIFIED** (`angle_time` Lem 13 interface confirmed) | **`[FS-1]`** |
| 12 | **Theorem 12** (`th:support`, Full-support confinement) | `paper/extension.tex:8–268` | `eq:newpass`, `eq:statforce`–`eq:pole2`, virial `eq:centerw`, dynamic tail `eq:dynamictail` ($L^{-1/6}$), signed $J_n'$ cancellation, $H = d^{-3/5}$, confinement $c d^{-13/10}\Lambda^{-4}$ | **VERIFIED** (missing small-$d$ hypothesis in statement) | **VERIFIED** (`angle_time` Thm 7 & Thm 10 interfaces confirmed) | **`[LRG-1]`**, **`[FS-2]`**, `[ES-9]`, `[ES-10]` |
| — | **Diagnostics & Replay** | `diagnostics/*`, `verify/*`, `PACKAGE.sha256` | 3,783 exact + 68 numerical paired checks/controls, 19 package + 21 input + 18 receipt hashes, 2×3-pass `pdflatex` + `cmp` | *Unopened (Blind)* | **PASS (100% EXACT)** | None |

---

## 3. Deep Technical Verification of the Four Focus Areas

### 3(a) Theorem 1 — Quadratic Window up to $\gamma < 122/149$ (`main.tex`, `tails.tex`, `weighted.tex`, `trace.tex`)
- **Two-turn slice derivative (`tails.tex`):** Verified Jacobian $d\beta = (c-a)J(a,c)\,da\,dx$ with $J \in C^{1,1}$ ($G \in C^{4,1}$ for $k \in \{3/2, 2\}$), `eq:coeff` ($|V_m| \lesssim n^{-1}a^{-1/4}$ and fixed-$x$ slice reversal giving $\int_0^A a^{-1/4}\sqrt{s/(A-a)}\,da \lesssim s^{3/4}$ and $2\int_0^{R_*} r^{3/2}|V'(r)|\,dr \lesssim \|V\|_\HH$), `eq:shift` via $L^q_x$ Minkowski ($1 < q < 2$) and Young's inequality (exponent $3/2 - 1/q \to 1^-$), non-UMD operator-valued PV boundary translation via $\min(u,v)^{\alpha'}\,dv/v$, and exact Plancherel half-line truncation inequality $\|\widehat{f_+}(\cdot+h)-\widehat{f_+}\|_{L^2_\xi} \le \|\widehat f(\cdot+h)-\widehat f\|_{L^2_\xi}$.
- **Dual radial weight $r^3$ (`weighted.tex`):** Confirmed exact dual pairing $\ip{V}{Z}_\HH = \int_\lambda^{R_*} (r^{1/2}V')(r^{3/2}\overline{Z'})\,dr$, $|Z_m| \lesssim a^{-1/2}/|m|$, reversed integral $\int_0^A a^{-1/2}\sqrt{s/(A-a)}\,da = \pi\sqrt s$, and the weighted free current bound $\int_\R\int_\lambda^{R_*} |J_{\Sp(t)b}(r)|^2 r\,dr\,dt \lesssim (1+|\log\lambda|)\|b\|_2^2$. Critically verified the subtle step at `weighted.tex:61`: even when $c(a,x) \gg r^2$, integrating $(c-a)$ over $a \in [0, r^2]$ has interval length $\le r^2$ and integrand $\le R_*^2$, so $\int_{a\le r^2\le c(a,x)}(c-a)\,da \le R_*^2 r^2$ holds unconditionally!
- **Central trace & outgoing test (`trace.tex`, Lemma 8):** Verified freezing below $\lambda = N^{-2}$, spherical radial Poisson $L^\infty$ Hessian (`eq:tracecur`: $|D'/r| \le \frac{4\pi}{3}\|\rho\|_\infty$, $|D''| \le \frac{20\pi}{3}\|\rho\|_\infty$ — no Calderón–Zygmund failure in spherical symmetry!), twice-differentiated Volterra equation `eq:tracevol` with $\mathcal K(0)D(0)=0$ by velocity oddness, dyadic $\lambda = \min(1,R_*)/(2T)$ temporal trace `eq:temporaltrace` ($O_\rho(N^\rho)$), and normalized-shift derivative bound $\|\pa_w q_N\|_\infty + \|D_* q_N\|_\infty \lesssim_\rho N^{1+\rho}$.
- **Complete linear comparison, cutoffs $N^{-1}, N^{-4}$, tilted convex energy (`lem:pair`, `prop:tilt`):**
  - Dynamic cutoff $N^{-1}$ yields $\|(1-\chi_N)h_0\|_p^2 \lesssim \int_0^{2/N} u^{3-k}\,du \lesssim N^{-2}$ ($k \in \{3/2, 2\}$); static cutoff $N^{-4}$ gives surface volume $O(N^{-4})$, $1/2$-Hölder constant $C N^4$, and cost $N^4 \delta^{1/2} = N^{-2}\delta^{41/298} \ll N^{-2}$.
  - `eq:tilt` remainder $O(|\delta u|^{5/2})$ verified uniformly across $e_c$ for $k=3/2, 2$ (negative control $k=1$ fails as $h^{-1/2}$).
  - Exact algebra of `eq:coerc` verified symbolically and numerically to `7.11e-15` (with sign-flip negative control failing by `0.3095`), giving far-strip cost `eq:bad` $O_\rho(\delta^2 N^{-2+\rho})$ for threshold $F = C_\rho N^{5/9+\rho}$ (verified across all sign orderings; factor-$0.5$ negative control fails with $B=0$).
- **Variable widths, Abel kernel, block sum & simultaneous vanishing at $\gamma = 122/149$ (`lem:source`, proof of Thm 1):**
  - Confirmed `[FS-1]` (`paper/main.tex:1178`: `[Q^0]` displays `+\sigma[J]` instead of `-\sigma[J]`, harmless because line 1181 takes absolute values).
  - Confirmed `eq:Abel` phase-space weight $a^{-b/4}(c-a)^{1-b/2}\,da\,dc$ hits the exact integrability boundary $b = 4$ simultaneously at all 3 singularities ($a/c=0$, $a/c=1$, $c=0$), yielding bad force exponent $-23/9 + 28/(9b) \to -16/9$.
  - Critically confirmed the good-strip denominator stability: $\sup_{\lambda_0 \le |\lambda| \le \sqrt W} |\lambda|/\sigma_\lambda \le C W$ (NOT $W^{3/2}$!), so $W\delta F = \delta^{40/149} \to 0$ (whereas $W^{3/2}\delta F = \delta^{-12/149}$ would have diverged!).
  - Exact rational LP check (`scripts/blind_exponents_and_algebra.py`): $1 - \gamma - 3a = 0$, $1 - \frac32\gamma + (\frac72 + \frac{b}{2})a = 0$, $1 - \frac54\gamma + (\frac32 - 2b)a = 0$ solve uniquely to $(a, b, \gamma) = (9/149, 5/9, 122/149)$ with positive LP dual certificate $31\,\text{eq}_1 + 24\,\text{eq}_2 + 6\,\text{eq}_3 = 61 - \frac{149}{2}\gamma$, and all 13 auxiliary strict inequalities hold with positive exponents. Bootstrap closure from $S = N^3$ ($\delta N^6 = \delta^{95/149} \to 0$) is strictly non-circular.

### 3(b) Theorem 2 & Proposition 3 — Uniform-in-Lag Signed Law & Sharp $C^2$ Lower Bound (`main.tex` §2, `law.tex`)
- Verified `eq:W` signs, $d\beta = 16\pi^3 j\,dj\,dI$, and exact scaled convex ratio $f|e-e(f)|^2/B(e,f) = u\cdot x(1-x^{1/k})^2/(\frac{k}{k+1}x^{1+1/k}-x+\frac{1}{k+1})$ (bounded for $k \in \{3/2, 2\}$ across both $e<e_c$ and $e\ge e_c$).
- Verified Schwartz-kernel exact time mean (`eq:meanchange`), uniform outer-branch scaling $r_+ - r_c \asymp \sqrt I$ down to $j=0$ (confirmed numerically on Lane-Emden $k=3/2, 2$ stars), `eq:obschange`, inverse energy formula $E_P - E_* = +\int_0^1 \mathcal O_{U_*+\tau D} D\,d\tau$, Taylor expansion of $\mathcal O_P^{\rm ph} f_* - \ph(E_*)$ with $O(d^2)$ remainder integral, $O(d^{7/4}) \ll O(d^{5/3})$ replacement against $g(v)$, and conserved height primitive with split $I_* = h = d^{2/3}$ yielding $d^2/\sqrt h + d^{3/2}h^{1/4} = 2 d^{5/3}$.
- Verified Proposition 3: uniform energy-Lipschitz bound on $A(e,j)$ for Cartesian $C^2$ radial $Z$ via $G \in C^{4,1}$, exact $a_e, c_e$ formulas and near-circle cancellation $a_e + c_e = O(1)$, lift cancellation using monotonicity/BV of $p$ in $L^1(de)$ (works even for $k=3/2$!), and the sharp odd-launch lower bound $+2\pi\eta^2 t^2 \int J_{g_1}(r) w^2\zeta A_e\,dz + O(\eta^2 t^3)$ (verified $A_e > 0$ for $Z = r^2$ on actual Lane-Emden $k=3/2, 2$ stars).

### 3(c) Propositions 4–5 & Corollary 6 — Causal Birkhoff Corrector, Resonance & Moving-Well Criterion (`main.tex` §3)
- Verified every sign in Proposition 4 (`eq:bir`) and Corollary 6 (`eq:slow`) both analytically and numerically on an anharmonic quartic moving-well oscillator (`scripts/blind_symbolic_and_numeric_checks.py`: `eq:bir` residual `1.34e-09`, `eq:slow` residual `3.31e-08`, sign-flip negative controls failing by $10^4\times$).
- Verified `eq:pole` multiplier, $O(L^2)$ shear derivative at $b=0$ (error `< 1e-10`), strict negative twist $\pa_I \Omega_* < 0$ near radial axis ($-0.57447$ for $k=3/2$, $-0.41933$ for $k=2$), and exact $\theta_0$-independent resonant work coefficient $-\frac{i}{\Omega_*}[\xi\Theta(\xi) + m\Omega_*(1-\Theta(\xi))]V_m = -i m V_m$ at $\xi = m\Omega_*$ (error `< 1e-14`).
- Verified Corollary 6 chord formulas `eq:turn`, $|G'''| \le \frac12\|P^{(4)}\|_\infty$ and $|(\delta G)''| \le 2\|Y''\|_\infty$ uniformly down to $r=0$, strict barrier proving $\sigma = \infty$, and uniform convergence $\int |I_t - I_s|\,dm_0 \to 0$.

### 3(d) Theorem 12 — Full-Support Confinement to $c d^{-13/10}\log^{-4}(2/d)$ (`extension.tex`)
- Verified localized virial identity for $p_\rho w g^2$ (`eq:centerw`), 1D Sobolev + Hardy $\|r b_o\|_\infty^2 \le 6\|b_o\|_X\|\pa_r b_o\|_X$, and dyadic shell sum balancing $r < L^{-1/3}$ against $R \ge L^{-1/3}$ to give `eq:dynamictail` ($L^{-1/6}$, valid up to $H = d^{-3/5}$ since $L^{-1/3} \ge c d^{1/5} \gg d^{2/3}$ and $L^{-1} \ge d^{3/5} \gg d^{2/3}$).
- Verified one-period resolvent sign, exact double-pole splitting $\pa_w(\eta A_n) = +w\chi\eta Z_n + R_n$ (`eq:pole1`, confirmed numerically with sign-flip negative control blowing up as $\delta_n^{-2}$), Cauchy derivative bound `eq:pole2`, and exact 5-term signed identity for $J_n'$ (`extension.tex:175–179`, verified to `3.33e-16` with all 5 sign-flip negative controls failing!).
- Verified exact clock-period cancellation of $-i n\omega [J_n]_n$ and zero $n\ne 0$ mode of stationary $P w b_s$, all 3 bullet bounds, optimal harmonic split $K = \lfloor S^{1/6}\rfloor$ balancing $d S K + d S^{4/3}/K \to d S^{7/6}$, probe passage $H = d^{-3/5}$ ($d H^{5/3} = 1$, $a_0 = d^{1/10}$), and first-passage contradiction covering the entire closed support (including circular and diameter orbits) through $c d^{-13/10}\log^{-4}(2/d)$, strictly beating `angle_time`'s $9/7$ ($1.300 > 1.2857$).
- Flagged **`[LRG-1]`** (missing explicit "for sufficiently small $d$" in Theorem 12's statement) and **`[FS-2]`** (absorption yields $\Lambda^3$, one $\Lambda$ tighter than stated $\Lambda^4$).

---

## 4. Complete Findings Register (Final Reconciled)

| ID | Severity | Location | Description & Recommended Repair |
|---|---|---|---|
| **LRG-1** | **LRG** | `paper/extension.tex:8–24` | Statement of Theorem 12 (`th:support`) omits "for sufficiently small $d$", which is required for $\Lambda = \log(2/d) > 0$, $L^{-1/3} \gg d^{2/3}$, absorption $C\Lambda^3 d^{1/10} \le 1/2$, and $E_{P_t} \le -a/2 + Cd < 0$. **Repair:** Add "for sufficiently small $d$" to Theorem 12. |
| **FS-1** | **FS** | `paper/main.tex:1178` | Sign typo in `[Q^0]` of Lemma 11: prints `+\sigma[J]` instead of `-\sigma[J]` (since $z = \lambda + i\sigma \implies i(z-\lambda) = -\sigma$). Zero impact on any bound (line 1181 takes moduli). **Repair:** Change `+\sigma[J]` to `-\sigma[J]`. |
| **FS-2** | **FS** | `paper/extension.tex:15, 20, 241–242` | Absorption at line 241 yields $Z \le C\Lambda^3$, stronger by one power of $\Lambda$ than stated $\Lambda^4$ in `\eqref{eq:newpass}` and horizon $c d^{-13/10}\Lambda^{-4}$ (inherited conservatively from `angle_time` Thm 7). Valid for small $d$; could either tighten to $\Lambda^3$ or note $\Lambda^3 \lesssim \Lambda^4$. |
| **FS-3** | **FS** | `paper/tails.tex:104` | Convolving the derivative majorant with $\mathbf 1_{[0,h]}$ bounds $|L_m(x)-L_m(x-h)|$, while $|L_m(x+h)-L_m(x)|$ uses $\mathbf 1_{[-h,0]}$. Identical $L^2_x$ norm by translation invariance. |
| **FS-4** | **FS** | `paper/trace.tex:104` vs `129, 134` | Line 104 writes "$T \ge 1$" for $[T, 2T]$, while line 129 applies `\eqref{eq:weighted}` for $T \ge 2$ and line 134 handles $[0, 2]$ separately. **Repair:** Change "$T \ge 1$" to "$T \ge 2$" at line 104. |
| **FS-5** | **FS** | `paper/main.tex:583, 586, 801–803` | Lemma 8 states $\|q_N\|_\infty \lesssim N^{1/2+\rho}$ and $|\|q_N\|_p^2 - [q_0,q_0]| \lesssim N^{-1+2\rho}$ while the proof achieves $N^\rho$ and $N^{-1}$; also Lemma 9 uses the shorter upper-limit $\min(t,N)$ variant proved in `trace.tex:2–4, 181` rather than stated in Lemma 8. |
| **ES-1..7, 9..10** | **ES** (9 items) | Various (`main.tex`, `law.tex`, `tails.tex`, `weighted.tex`, `extension.tex`) | Minor wording/notation clarities: "compactly supported in $(0,4L_0)$" (`main.tex:145`); repeating small $\Delta$ in Thm 2 / Prop 3 statements (`main.tex:185`, `law.tex:4`); "in the stopped band" (`main.tex:314`); bounded $(h,I)$ parenthetical (`main.tex:243`); $t > L + 4L_0$ for `eq:pole` (`main.tex:402`); symbol $G$ reuse & $O(n^{-2})$ tightness (`tails.tex:87, 94`); $T \in [2,4)$ global bound (`weighted.tex:44`); free static Newton potential $L^\infty$ (`extension.tex:44`); $L\ge 1$, $R\gtrsim 1$, and "phase radius" wording (`extension.tex:23, 52, 82`). *(Phase A item ES-8 resolved in Phase B by verifying `angle_time` Thm 7.)* |

---

## 5. Independent Blind Python Verification Suite (Phase A)

All scripts ran single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR=$AUDIT_DIR/tmp`) and were SHA-256 frozen before unblinding:

| Script | Log & Exit Code | SHA-256 (Script) | What Was Independently Verified (with Negative Controls) |
|---|---|---|---|
| `scripts/blind_exponents_and_algebra.py` | `logs/blind_exponents.log` (`ec=0`) | `8639398d42dc8b027469cefa093610497d380f923af30577fffb27619d57b534` | Exact `Fraction` solution $(a,b,\gamma)=(9/149, 5/9, 122/149)$, LP dual optimality certificate $31\,\text{eq}_1 + 24\,\text{eq}_2 + 6\,\text{eq}_3 = 61 - \frac{149}{2}\gamma$, all 13 auxiliary Thm 1 inequalities (incl. $W\delta F = \delta^{40/149}$ vs $W^{3/2}\delta F = \delta^{-12/149}$), Thm 2 ($5/3, 7/4, 11/6$), and all 18 Thm 12 exponents ($L^{-1/6}, K=S^{1/6}, H=d^{-3/5}, D\sim d^{-13/10}$). |
| `scripts/blind_symbolic_and_numeric_checks.py` | `logs/blind_numeric.log` (`ec=0`) | `603ee240dbb44692187668d8939fb257ae192fb2b52e2ed20e0e1b34ce02be90` | Genuine Lane-Emden $n=3$ ($k=3/2$) and $n=3.5$ ($k=2$) stars; Thm 2 convex ratio & $r_+-r_c \asymp \sqrt I$; Prop 10 `eq:tilt` ($k=1$ neg control fails at `650.15`), strong convexity, bad strip (threshold $0.5|h|$ neg control fails); Prop 3 $a_e, c_e$, near-circle cancellation, $A_e>0$; Prop 4 `eq:bir` (`1.34e-09`) & Cor 6 `eq:slow` (`3.31e-08`) on quartic moving well (sign-flip neg controls fail); Prop 5 twist, `eq:pole`, $O(L^2)$ shear, $-im V_m$; Lem 11 `eq:poleint`; Thm 12 Sobolev+Hardy, `eq:pole1` double-pole cancellation (sign-flip neg control blows up as $\delta^{-2}$), and 5-term $J_n'$ identity (`3.33e-16`, all 5 sign-flip neg controls fail). |
| `scripts/blind_deep_analytic_checks.py` | `logs/blind_deep.log` (`ec=0`) | `c28b5f9a8aef0d631ee0f21e5de7fe9b76f2bbe3b044a145da7e35d50ad9b1ef` | Exact `eq:coerc` algebra (`7.11e-15`, sign-flip neg control fails by `0.3095`); independent detection of **`[FS-1]`** (`main.tex:1178`: `-\sigma[J]` err `3.13e-09` vs printed `+\sigma[J]` err `0.1752`); `eq:Abel` exact $b=4$ threshold on all 3 singularities; `tails.tex` & `weighted.tex` TV/reversed integrals and Young exponent $3/2-1/q$. |

---

## 6. Phase B Unblinded Verification & Isolated Replay Results

1. **Direct Read-Only Manifest Checks:**
   - `shasum -a 256 -c PACKAGE.sha256` in target dir: **19/19 OK (`ec=0`)** (`logs/direct_package_sha256.log`).
   - `shasum -a 256 -c verify/INPUTS.sha256` in target dir: **21/21 OK (`ec=0`)** (`logs/direct_inputs_sha256.log`).
2. **Isolated Replay (`replay/` mirroring exact relative paths of target + all 21 read-only sibling inputs):**
   - Command: `sh verify/reproduce.sh --with-inputs` (`logs/reproduce_with_inputs.log`, **`ec=0`**):
     - `14B | 19 package entries, 18 receipt hashes, 21 inputs verified`
     - `PASS 14B exact: 3783 comparisons and 3783 rejected controls` (byte-identical to `diagnostics/exact.log`)
     - `PASS 14B numerical: 68 comparisons and 68 rejected controls` (byte-identical to `diagnostics/numerical.log`)
     - `14B | pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026)`
     - `Three passes, zero final warnings. 27 pages rendered. 75 labels.`
     - `SHA256 f9127e7e69064cb222f905def46402eb90e756c187637922b51c6a30eda89214  paper/main.pdf`
     - `PASS two fresh serial builds match the archived PDF. Independent proof review pending.`
   - Verified **zero stray `.replay.*` or `.work` directories/files** left in `replay/frontier_c_action_work_and_echo_closure/`.
3. **Independent Standalone 3-Pass Build + `cmp`:**
   - Fresh 3-pass `pdflatex` into `tmp/cmp_build/` with `SOURCE_DATE_EPOCH=1797681600`, `FORCE_SOURCE_DATE=1`, `-no-shell-escape`.
   - Final TeX log check (`tmp/cmp_build/main.log`): **0 warnings / 0 overfull / 0 underfull / 0 undefined references**.
   - `cmp tmp/cmp_build/main.pdf <TARGET>/paper/main.pdf`: **`ec=0` (BYTE-IDENTICAL)**, SHA-256 `f9127e7e69064cb222f905def46402eb90e756c187637922b51c6a30eda89214`.
4. **Sibling Input Interface & Contract Cross-Check (via isolated `replay/` copies):**
   - `angle_time` Theorem 7 (`long`): all-angular-momenta confinement horizon $T_b = \eps^{-9/7}\Lambda^{-4}$ strictly covers Theorem 1's $S \le \delta^{-\gamma}$ ($\gamma < 122/149 < 9/7$) and is strictly beaten by Theorem 12's $c d^{-13/10}\Lambda^{-4}$ ($13/10 > 9/7$).
   - `angle_time` Theorem 10 (`averaged`, `eq:fullrms`) and Lemma 13 (`variable`): exact match to `extension.tex` `eq:statwindow` and `main.tex` `eq:var`.
   - Shot 12A (`frontier_c_pure_star_launch_to_relaxation`): exact match to premise (1.4) / `eq:R`, Target (8.9) / `eq:V`, Theorem 16 (`th:criterion`), and Corollary 17 (`cor:force`).
   - `CONTRACT.md` line 3 appears verbatim in both `STATUS.md` and `HANDOFF.md`; `milestone.json` has `unfiled: true`, `review.status: "pending"`, `base_revision: 0`; **zero Rung 7 overclaiming anywhere**.

---

## 7. Blind-vs-Unblinded Diff

| Dimension | Phase A (Strictly Blind) | Phase B (Unblinded) | Delta / Audit Insight |
|---|---|---|---|
| **Overall mathematical soundness** | Sound (`F=0, SG=0`) | Confirmed sound (`F=0, SG=0`) | 100% agreement; no verdict shift after unblinding. |
| **`[LRG-1]` Theorem 12 missing small-$d$ hypothesis** | Detected blind (`extension.tex:8–24`) | Not flagged in `verify/AUDIT.md`, `STATUS.md`, or `diagnostics/*` | **Genuine blind catch** missed by package self-audit. |
| **`[FS-1]` Lemma 11 `[Q^0]` sign typo (`+\sigma[J]` vs `-\sigma[J]`)** | Detected blind both analytically and via `blind_deep_analytic_checks.py` (`main.tex:1178`) | Not tested in `diagnostics/exact.py` or `diagnostics/numerical.py`, not noted in `verify/AUDIT.md` | **Genuine blind catch** missed by all 3,783+68 package diagnostics. |
| **`[FS-2]` Unused $\Lambda$ factor in Theorem 12 ($\Lambda^3$ proved vs $\Lambda^4$ stated)** | Detected blind (`extension.tex:241`) | Explained upon reading `angle_time` Thm 7 (which states $\Lambda^4$ in its passage bound) | Remains valid conservative slack; origin explained. |
| **`[ES-8]` Confinement citation `angle_time` Thm 7 in Thm 1** | Flagged blind as external interface to verify (`main.tex:786`) | **Resolved:** `angle_time` Thm 7 gives $c d^{-9/7}\Lambda^{-4}$ ($9/7 > 122/149$) | Count of open `ES` items drops from `10` to `9`. |
| **Diagnostics & Replay** | Unopened (blind) | All 3,783 exact + 68 numerical checks, 19+21+18 hashes, 0 TeX warnings, byte-identical PDF `cmp` PASS | Full reproducibility independently verified. |

---

## 8. UTC Audit Timeline

| UTC Timestamp | Milestone |
|---|---|
| `2026-12-20T01:41:00Z` | `START_PIN`: Audit directory created; started pinning START SHA-256 and `stat` of all 20 target files. |
| `2026-12-20T01:41:01Z` | `START_PIN_DONE`: Pinned `hashes/START_SHA256.txt` and `hashes/START_STAT.txt`; listed only `paper/*.tex`. |
| `2026-12-20T01:41Z–01:46Z` | Phase A blind full line-by-line read of all 6 `paper/*.tex` modules; launched 4 parallel blind read-only subagents. |
| `2026-12-20T01:46:38Z` | `BLIND_PYTHON_START`: First run of fresh single-threaded blind Python verification scripts (`blind_exponents_and_algebra.py` PASS; `blind_symbolic_and_numeric_checks.py` refined and re-run to PASS; `blind_deep_analytic_checks.py` detected `[FS-1]` at `main.tex:1178` and passed). |
| `2026-12-20T01:54:20Z` | Block 2 blind subagent returned (independently confirming `[FS-1]` and verifying Thm 1 / Prop 10 / Lem 9, 11). |
| `2026-12-20T02:03:32Z` | Block 1 blind subagent returned (verifying Sec 4, `tails.tex`, `weighted.tex`, `trace.tex`, Lem 7–8). |
| `2026-12-20T02:03:48Z` | Block 4 blind subagent returned (detecting `[LRG-1]` & `[FS-2]`, verifying Thm 12 in `extension.tex`). |
| `2026-12-20T02:15:40Z` | Block 3 blind subagent returned (verifying Thm 2, Props 3–5, Cor 6 in `main.tex` & `law.tex`). |
| `2026-12-20T02:17:07Z` | `PHASE_A_BLIND_FREEZE_DONE`: Wrote `blind/BLIND_VERDICTS.md` (`chmod 444`), froze SHA-256 into `hashes/BLIND_FREEZE_SHA256.txt` (`5982ac2f...41ece`) and scripts/logs into `hashes/BLIND_SCRIPTS_AND_LOGS_SHA256.txt`. |
| `2026-12-20T02:17:16Z` | `PHASE_B_UNBLIND_START`: Unblinded; inspected `STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/*`, `diagnostics/*`. |
| `2026-12-20T02:17:47Z` | `REPLAY_SETUP_START` / `REPLAY_RUN_START`: Verified 19 `PACKAGE.sha256` + 21 `INPUTS.sha256` directly; mirrored target + 21 read-only sibling inputs into isolated `replay/`; launched `sh verify/reproduce.sh --with-inputs`. |
| `2026-12-20T02:17:53Z` | `REPLAY_RUN_DONE ec=0`: Replay passed 100% (3,783 exact + 68 numerical + 2×3-pass PDF builds, 0 warnings, 0 stray files). |
| `2026-12-20T02:17:55Z` | `REPLAY_AND_CMP_DONE ec_rep=0 ec_cmp=0`: Standalone fresh 3-pass `pdflatex` build + `cmp` confirmed byte-identical PDF. |
| `2026-12-20T02:18:30Z` | `END_PIN_DONE ec_sha=0 ec_stat=0 ec_blind=0`: Pinned `hashes/END_SHA256.txt` and `hashes/END_STAT.txt`; verified 100% identity with START and intact blind freeze hash. |

---

## 9. START vs. END Target Integrity Table & Blind Freeze Digest

### Blind Freeze SHA-256 (`hashes/BLIND_FREEZE_SHA256.txt`)
- `5982ac2f19740731aba6cd8b1354d27670292ca31f94d5e535d0fae453741ece  ./BLIND_VERDICTS.md` *(verified intact at END: `OK`)*

### Target Package START vs. END SHA-256 & `stat` (`recurrence/frontier_c_action_work_and_echo_closure/`)
`diff -u hashes/START_SHA256.txt hashes/END_SHA256.txt` → **`ec=0` (empty)**; `diff -u hashes/START_STAT.txt hashes/END_STAT.txt` → **`ec=0` (empty)**.

| File | Size (bytes) | UTC mtime (`START = END`) | SHA-256 (`START = END`) | Match |
|---|---:|---|---|---|
| `./HANDOFF.md` | 4,385 | `2026-12-19T15:27:36Z` | `886fead861c5bebe7543c4f3c8ca82cb0aea4c4e7500f08110d4ea9e4cf9557d` | IDENTICAL |
| `./PACKAGE.sha256` | 1,590 | `2026-12-19T15:29:03Z` | `9d86366d3ac797adda2c899cdea91c13b838e5c7bfa034026918fb6738e359f2` | IDENTICAL |
| `./STATUS.md` | 4,713 | `2026-12-19T15:27:23Z` | `7039e5f13ffab5cb2745b4584457aa9d39778450e36e516441b4e5228c65448b` | IDENTICAL |
| `./diagnostics/exact.log` | 536 | `2026-12-19T15:26:42Z` | `f81a06c23be065cf021b0f1d90dfc23b04414801ebcfa62c9af8b0f8da641de3` | IDENTICAL |
| `./diagnostics/exact.py` | 4,985 | `2026-12-19T15:25:33Z` | `677152aea6e2dcf2534d935bcc2dcd8a2fe7f1d2e61dfa64014e1709cdbde981` | IDENTICAL |
| `./diagnostics/numerical.log` | 335 | `2026-12-19T15:26:43Z` | `6bc50f788e45dd333e873d805ccedfcdbe1b74e4807f1673d589ef93aa1670fd` | IDENTICAL |
| `./diagnostics/numerical.py` | 4,694 | `2026-12-19T15:26:42Z` | `7c915889a14fd9c121cacd9069b7c6eb64d5bd1ea3b42eab2adc456745f667f0` | IDENTICAL |
| `./milestone.json` | 6,996 | `2026-12-19T15:29:03Z` | `73638e04f2aaef885f749d4f62d287e44fef03f449125ef94743eb128c819d56` | IDENTICAL |
| `./paper/extension.tex` | 12,366 | `2026-12-19T15:05:21Z` | `4c8dda1e9e6ceaec2a6a4798e032ca1822a028d2545e02999bda998c77e5145d` | IDENTICAL |
| `./paper/law.tex` | 4,970 | `2026-12-19T15:18:17Z` | `e59642be05938ea78821e3bce42a561c7a27e18a6ccfba495eb01d1f408f007c` | IDENTICAL |
| `./paper/main.pdf` | 494,540 | `2026-12-19T15:28:43Z` | `f9127e7e69064cb222f905def46402eb90e756c187637922b51c6a30eda89214` | IDENTICAL |
| `./paper/main.tex` | 61,400 | `2026-12-19T15:25:07Z` | `f9ada2173ac931f9f2f0529ceac3cbcad9b2f1a20d07676c2f0beba0dbc9799e` | IDENTICAL |
| `./paper/tails.tex` | 8,550 | `2026-12-19T15:21:36Z` | `eb635d0bac66a8f908d74fd55a57a1290b28c84961013a49257c30563b9588bb` | IDENTICAL |
| `./paper/trace.tex` | 7,990 | `2026-12-19T15:25:07Z` | `baa83b15e4683a65327967b2f5de5fddcb1294d9684363f46a0da5eb86eff0ad` | IDENTICAL |
| `./paper/weighted.tex` | 3,581 | `2026-12-19T15:24:38Z` | `d7b5484575cb2a749c31b2119ed6c4803799b18969d4896e60eeb8ad037b9527` | IDENTICAL |
| `./verify/AUDIT.md` | 4,871 | `2026-12-19T15:28:40Z` | `ba3a30005f83456d92de6bb30292040e435a83ded4dab6cb034610297621669a` | IDENTICAL |
| `./verify/INPUTS.sha256` | 2,380 | `2026-12-19T15:04:15Z` | `c40386a4933e4359cc0fb1bb6ad308129ddba2f5d6defc081ed07b4d66d8b57e` | IDENTICAL |
| `./verify/build.log` | 206 | `2026-12-19T15:28:43Z` | `a5b859b7dc5f8fd1367cdb15742960e70859989e13410c7ecd340a37cd2dd7dd` | IDENTICAL |
| `./verify/replay.py` | 7,850 | `2026-12-19T15:28:40Z` | `32a05acd3594b05d4854222898cd61b62f0995e1c2243282289e279a89650c77` | IDENTICAL |
| `./verify/reproduce.sh` | 498 | `2026-12-19T15:28:40Z` | `05c7b00604e17f37ae2a9b93127ec62e1c4f65be0d6e2ef05444ab057ced2787` | IDENTICAL |
