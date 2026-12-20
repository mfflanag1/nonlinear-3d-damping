# Independent Blind Hostile Cross-Model Audit: Frontier C · Shot 14B (`frontier_c_action_work_and_echo_closure`)

- **Target Package (Read-Only):** `recurrence/frontier_c_action_work_and_echo_closure/` (Frontier C · Shot 14B — *"Signed action transport and a longer quadratic window in a compact star"*, Codex draft, 19 December 2026)
- **Audit Directory:** `recurrence/independent_audit_frontier_c_14b_action_work_gemini_20261220/`
- **Auditor:** Independent 3rd model family (Gemini Neon, extra-high reasoning) auditing Codex
- **Protocol:** Strict two-phase blind hostile audit (Phase A: read **only** `paper/*.tex`, independent blind Python symbolic/numerical verification, cryptographic freeze of `blind/BLIND_VERDICTS.md` before unblinding; Phase B: inspect metadata/diagnostics/verify scripts, isolated full replay with `--with-inputs`, byte-identical PDF verification via `cmp`, END hash & stat invariance proof)
- **Isolation Attestation:** Zero `git` commands executed; zero `/tmp` files written (`TMPDIR` pinned inside audit directory; zero shell here-docs); zero registry/handoff edits; target package and all sibling directories remained strictly read-only throughout (`START_SHA256 == END_SHA256` and `START_STAT == END_STAT`, 20/20 files byte- and stat-identical).

---

## 1. Executive Verdict & Severity Counts (Blind vs. Final)

**Overall Audit Verdict:** **PASS — ANALYTICALLY SOUND (Conditional on explicit radial mode exclusion $\given$ and explicitly flagged provisional project inputs), REPRODUCIBLE BIT-FOR-BIT, ZERO RUNG 7 OVERCLAIMING.**

Every single line of all six TeX files (2,209 total lines), all 12 numbered results, and all 59 labeled equations (75 total `\label`s) were audited line-by-line by the lead auditor plus three parallel blind hostile section auditors and verified by three fresh single-threaded blind Python scripts. No Fatal (**F**) or Serious Gap (**SG**) issues were found in either Phase A (blind) or Phase B (unblinded). One genuine algebraic sign slip (`+\sigma[J]` where exact algebra yields `-\sigma[J]` in Lemma 11, `paper/main.tex:1179`) was caught strictly blind and confirmed numerically (`0.258` vs `1.44e-8`); it is harmless to all downstream estimates because absolute values are taken immediately. Two minor Local Repairable Gaps (**LRG**), five Formal Slips (**FS**), and three Editorial/Sign Slips (**ES**) are catalogued below.

### Explicit Severity Counts

| Severity Category | Code | Blind Count (Phase A Freeze) | Final Count (Post-Phase B) | Delta |
|---|---|---:|---:|---:|
| **Fatal** | **F** | **0** | **0** | 0 |
| **Serious Gap** | **SG** | **0** | **0** | 0 |
| **Local Repairable Gap** | **LRG** | **2** | **2** | 0 |
| **Formal Slip** | **FS** | **5** | **5** | 0 |
| **Editorial / Sign Slip** | **ES** | **3** | **3** | 0 |
| **Total Non-Fatal Findings** | — | **10** | **10** | 0 |

---

## 2. Result-by-Result Audit Table (All 12 Numbered Results + Section 8 & Package)

| # | Result | Label & TeX Location | Blind Verdict | Final Verdict | Findings | Independent Verification Summary |
|---:|---|---|---|---|---|---|
| 1 | **Theorem 1** (Quadratic window, $\gamma < 122/149$) | `th:cost`, `paper/main.tex:160` (proof `main.tex:1287–1356`) | **PASS** | **PASS** | Inherits `ES-1` (harmless) & `FS-5`; conditional on $\given$ & provisional inputs | Exact rational balancing $a=9/149$, $b=5/9$, $\gamma=122/149$ verified (`blind_check_2`); all 7 auxiliary margins strictly positive (`44/149`, `41/298`, `95/149`, `172/447`, `40/149`, `95/149`, `122/9 < 15`); bootstrap startup on $[0, N^3]$ ($\delta N^6 = \delta^{95/149}\to 0$) and $C_1$ closure verified |
| 2 | **Theorem 2** (Uniform signed action-work & law bound, $d/(1+\mathrm{lag})+d^{5/3}$) | `th:V`, `paper/main.tex:232` (proof `main.tex:241–346`) | **PASS** | **PASS** | `FS-3`, `ES-2`; relies on provisional `[shot, §8]` stopped well | $f|e-e(f)|^2 \le C B(e,f)$ verified for $k=3/2, 2$ (`blind_check_1`); apocenter comparison $\min\{\sqrt h, h/\sqrt I\}$ verified down to $j=0$ via $j/r_c^2\le C$; Taylor expansion across $e_c$ yields $O(d^2)$ in $L^1(d\beta)$; $h=d^{2/3}$ circle split yields $d^{5/3}$ |
| 3 | **Proposition 3** (Sharp $d^2$ projected law for $C^2$ tests) | `prop:smooth`, `paper/law.tex:5` (proof `law.tex:11–100`) | **PASS** | **PASS** | `FS-3` | $G''\in C^{2,1}$ for $k=3/2$; exact $a_e, c_e$ verified to $1.1\times 10^{-10}$ / $5.6\times 10^{-7}$ on both Lane–Emden stars (`blind_check_1`); $a\ge c/2$ cancellation removes $c^{-1}$ as $c\to 0$; BV energy-shift lift $O(d)$ for $p$; lower-bound $+2\pi\eta^2 t^2$ sign & $A_e>0$ verified |
| 4 | **Proposition 4** (Moving-well causal Birkhoff identity) | `prop:bir`, `paper/main.tex:418` (proof `main.tex:429–441`) | **PASS** | **PASS** | None | All signs in $(\pa_t+D_P)\Phi^L = B_t^P-R_t^L$, \eqref{eq:bir}, and \eqref{eq:pole} verified analytically & on a moving-well radial Plummer ODE to $3.9\times 10^{-8}$ (`blind_check_2`, `blind_check_3`) |
| 5 | **Proposition 5** (Sharp resonant test of correction) | `prop:res`, `paper/main.tex:466` (proof `main.tex:475–496`) | **PASS (minor LRG)** | **PASS (minor LRG)** | `LRG-2`, `FS-4` | Exact cancellation of $\Theta(\xi)$ at $\xi=m\Omega_*$ giving $-imV_m$ verified (`blind_check_2`); $\pa_a\Omega_*, \pa_c\Omega_* < 0$ verified on both Lane–Emden stars (`blind_check_1`); 2-line justifications of $\pa_c\Omega_*<0$ at $\ell=0$ and non-resonant $O(1)$ sum in real forcing omitted |
| 6 | **Corollary 6** (Conditional all-future tail criterion) | `cor:tail`, `paper/main.tex:543` (proof `main.tex:558–615`) | **PASS** | **PASS** | `FS-4`, `ES-2` | $D_P\mathcal A_P b=b$ and all 3 signs of \eqref{eq:slow} verified on moving-well ODE to $4.1\times 10^{-7}$ (`blind_check_3`); chord formulas \eqref{eq:turn} & $2G''=4\pi\rho+m/r^3$ verified to $3.8\times 10^{-6}$ (`blind_check_1`); radial $C^4\implies G'''\in L^\infty$ down to $s=0$; barrier continuity covers zero-height boundary labels |
| 7 | **Lemma 7** (Time tails from both turns) | `lem:tails`, `paper/tails.tex:1–175` | **PASS** | **PASS** | `FS-5` | $(a,x)$ Jacobian $(c-a)J(a,c)$; \eqref{eq:coeff} reversal $c(a,x)-s\gtrsim A-a$; pericenter derivative $O(c^{-1/2})$; cutoff Lipschitz uniformity; pointwise-in-$x$ operator-norm majorant in $L^q_x$ ($1<q<2$); Young $3/2-1/q$; non-UMD-avoiding PV estimate; Volterra dressing all verified |
| 8 | **Lemma 8** (Outgoing test at finite resolution) | `lem:out`, `paper/main.tex:690` (`paper/trace.tex`, `paper/weighted.tex`) | **PASS** | **PASS** | `FS-5` | Cutoff loss $\int_0^{2/N} u^{3-k}\,du \lesssim N^{-2}$; radial $L^\infty$ Hessian \eqref{eq:tracecur}; twice-diff Volterra \eqref{eq:tracevol}; weighted norm \eqref{eq:weighted} & $\int_{a\le r^2\le c(a,x)}(c-a)\,da \le R_*^2 r^2$ verified numerically (`blind_check_1`); temporal trace \eqref{eq:temporaltrace} & $\pa_w q_N$ verified |
| 9 | **Lemma 9** (Transported pairing) | `lem:pair`, `paper/main.tex:800` (proof `main.tex:812–875`) | **PASS** | **PASS** | None | $T_y = p_*(\max\{e(y), E_{\min}(\ell)\}, \ell)$ independent of $w$; $|1-1/\nu_y| \lesssim |\E-e(y)|$ global; no $t$-growth in $\pa_w Q$; oriented integral & lower-endpoint cancellation on both $\E\le e_c$ and $\E>e_c$ verified |
| 10 | **Proposition 10** (Concentration estimate) | `prop:tilt`, `paper/main.tex:888` (proof `main.tex:898–1011`) | **PASS** | **PASS** | `FS-5` | $\chi_{N^4}b$ $1/2$-Hölder bound; Taylor \eqref{eq:tilt} $O(|\delta u|^{5/2})$ globally across $e_c$ (`blind_check_1`); exact algebraic identity \eqref{eq:coerc} verified to $1.78\times 10^{-15}$ (`blind_check_2`); bad-strip factor-of-2 inequality verified (`max ratio = 1.991 <= 2.0`, `blind_check_1`) |
| 11 | **Lemma 11** (Two portions of height strip) | `lem:source`, `paper/main.tex:1089` (proof `main.tex:1095–1286`) | **PASS (1 harmless sign slip)** | **PASS (1 harmless sign slip)** | **`ES-1`** (`+\sigma[J]` $\to$ `-\sigma[J]` at `main.tex:1179`) | \eqref{eq:resolve} signs verified (`4.1e-8`); `[Q^0]` sign slip caught blind & confirmed (`0.258` vs `1.44e-8`); \eqref{eq:poleint}, \eqref{eq:length}, \eqref{eq:Abel} ($b<4$), \eqref{eq:spread}, and good-strip $W\delta F=\delta^{40/149}\to 0$ all verified (`blind_check_2`) |
| 12 | **Theorem 12** (Longer support confinement, $d^{-13/10}\Lambda^{-4}$) | `th:support`, `paper/extension.tex:8` (proof `extension.tex:25–268`) | **PASS (minor LRG)** | **PASS (minor LRG)** | `LRG-1`, `FS-1`, `FS-2`, `ES-3` | Central-loss $p_\rho w g^2$ signs; 1D Hardy/Sobolev & dynamic tail \eqref{eq:dynamictail} $L^{-1/6}$; double-pole \eqref{eq:pole1}–\eqref{eq:pole2} & $W^{1,\infty}_w$ regularity of $\chi$ at $k=3/2$; exact $J_n'$ signs & real-frequency cancellation verified (`6.1e-7`, `blind_check_2`); optimal $K=S^{1/6}$, $H=d^{-3/5}$, $d^{-13/10}$ verified |
| — | **Section 8 & Package** (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/*`, `diagnostics/*`) | `paper/main.tex:1354–1407` & package root | **PASS (TeX)** | **PASS (Full)** | None | Explicitly marks **Rung 7 OPEN** everywhere; Contract line 3 verbatim in `STATUS.md` & `HANDOFF.md`; `review.status = "pending"`, `unfiled = true`; 19 package hashes, 18 receipt hashes, 21 input hashes verified; 3,783 exact + 68 numerical paired controls pass; 0 final TeX warnings; byte-identical PDF via `cmp` |

---

## 3. Detailed Catalogue of All Findings

### Local Repairable Gaps (`LRG = 2`)

1. **`LRG-1` — Bounded-$d$ branch in first-passage contradiction & implicit small-$d$ quantifier relative to launch margin (`paper/extension.tex:17–24, 251–268`, Theorem 12):**
   - **(a) Bounded-$d$ contradiction branch (`extension.tex:251–263`):** Passing along a sequence of putative exits in time $D_m = o(d_m^{-13/10}\Lambda_m^{-4})$ to a band $\mathcal B$ and invoking $\mathrm{width} \le C(\mathcal B) d_m \Lambda_m^4 (\sqrt{H_m} + D_m/\sqrt{H_m})$ contradicts positive width only when $d_m \to 0$ (since $d_m\sqrt{H_m} = d_m^{7/10}$ stays bounded away from $0$ if $d_m \ge d_0 > 0$). *Repair (1 sentence):* If $d_m \ge d_0 > 0$ along a subsequence, then $D_m = o(d_m^{-13/10}\Lambda_m^{-4}) \to 0$, contradicting uniform short-time energy continuity $|\Delta E_*| \le C D_m$.
   - **(b) Small-$d$ quantifier relative to launch margin (`extension.tex:17–21, 264–268`):** Transferring a stellar negative margin $E_* \le -a/2$ to a negative margin in the causal well $P_t$ via $\|U-U_*\|_\infty \le C d$ (and obtaining a fixed action ceiling with strict slack) requires $d$ sufficiently small depending on $a$ (e.g., $Cd < a/2$). *Repair:* State explicitly in Theorem 12 that $d$ is sufficiently small depending on the fixed negative launch margin.

2. **`LRG-2` — Omitted 2-line justifications in Proposition 5 (`paper/main.tex:476–496`):**
   - **(a)** At `main.tex:476–478`, "at fixed $\ell=0$ the outer turn frequency derivative is strictly negative" is asserted without proof or citation (citation to `[angle, Section 2]` appears only later in `paper/tails.tex:19`). *Repair:* Cite `[angle, Section 2]` or note in two lines from \eqref{eq:turn} that $\rho_*' < 0 \implies G''' < 0 \implies \pa_c p_* > 0$.
   - **(b)** At `main.tex:494–495`, passing to real forcing $\operatorname{Re}(V e^{-i\xi t + i\alpha})$ omits verifying that non-resonant pairs $(k, \pm\xi) \ne (\pm m, \mp\xi)$ have $|b| \ge \Omega_*$, hence $M'(b) = O(b^{-2}) = O(1)$, so by smoothness of $V$ they sum to $O(1)$ and cannot cancel the $O(L^2)$ resonant pair in $\pa_I \Phi_t^L$.

### Formal Slips (`FS = 5`)

1. **`FS-1` — Unstated slack weakening from proved $\Lambda^3$ to stated $\Lambda^4$ (`paper/extension.tex:15, 20, 246–253, 262`; `paper/main.tex:70, 1357`):**
   - The absorption inequality at `extension.tex:246–248` yields $Z \le C\Lambda^3$, proving $|E_*(t+h)-E_*(t)| \le C d\sqrt{1+h}\,\Lambda^3$ and confinement through $c d^{-13/10}\Lambda^{-3}$. The theorem statement and first-passage display report $\Lambda^4$ / $\Lambda^{-4}$ without noting the slack weakening $\Lambda^3 \lesssim \Lambda^4$ (valid for $d \le 1$). *(Phase B unblinding revealed this mirrors `angle_time/paper/main.tex:1181`, which explicitly wrote "$Z \le C\Lambda^3$, in particular \eqref{larger}" with $\Lambda^4$.)*
2. **`FS-2` — Minor implicit justifications in Theorem 12 (`paper/extension.tex:43, 56–88, 103`):**
   - Bare assertion "The support in velocity is uniformly bounded" (`L43`, globally true in $t$ from force/energy bounds, needs 1-sentence justification/citation); implicit $|J|=L\ge 1$ carried from \eqref{eq:statwindow} into \eqref{eq:centerw} and borderline $\rho=L^{-1/3}=1$ at $L=1$ vs $0<\rho<1$ (`L56, L82`); brief wording clarification for bounded maximizing time $t_*$ when $h\ge 1$ (`L103`).
3. **`FS-3` — Standing smallness & boundedness quantifiers in Theorem 2 and Proposition 3 (`paper/main.tex:232–240, 291–293`; `paper/law.tex:5–11`):**
   - Small-$d$ assumption (used for $d^{2/3}\le d^{1/2}$, $d^{7/4}\le d^{5/3}$, $e_c+C_2 d<0$, small $\eta$) is only stated in the Section 2 preamble/Theorem 1 rather than in Theorem 2 and Proposition 3; boundedness of $h$ on the fixed band is implicit in the $\min\{\sqrt h, h/\sqrt I\}$ display (`main.tex:291–293`).
4. **`FS-4` — Minor precision omissions in Proposition 5 and Corollary 6 (`paper/main.tex:473, 483, 548, 592`):**
   - Proposition 5 needs $t > L + 4L_0$ (not merely after the $4L_0$ launch strip) for $\Phi_t^L$ to match \eqref{eq:pole} identically, and leaves $\pa_I$ implicit in "differentiated corrector"; Corollary 6 omits the domain/Cartesian qualifier in $a(t), b(t)$ (`L548`) and refers to "the endpoint correction" (singular) at `L592` whereas integrating \eqref{eq:slow} over $[t_1, t_2]$ involves two endpoint terms ($2 C_h \sup a < h_0$).
5. **`FS-5` — Minor precision notes in Sections 4–5 (`paper/tails.tex:69, 98, 139`; `paper/trace.tex:75, 111, 134`; `paper/main.tex:699, 962`):**
   - (a) `tails.tex:139` applies \eqref{eq:shift} ($0<h\le 1$) to total shift $2v$ on $0<v<1$ (trivially split at $x$); (b) `tails.tex:98` states a strictly looser $Cn^{-1}a^{-1/2}|x-x_c(a)|^{-1/2}$ majorant (actually $n^{-2}$); (c) `trace.tex:111` introduces $T\ge 1$ while `L134` invokes \eqref{eq:weighted} for $T\ge 2$ (covering $[0,2]$ directly); (d) `main.tex:699` states $\|q_N\|_\infty \lesssim N^{1/2+\rho}$ while `trace.tex:75` proves $N^\rho$ (explicitly noted "in particular"); (e) `main.tex:962` compresses $\|Y\|_\infty \lesssim 1$ into `\eqref{eq:stable}`.

### Editorial / Sign Slips (`ES = 3`)

1. **`ES-1` — Genuine sign error in transformed replacement identity (`paper/main.tex:1178–1179`, Lemma 11):**
   - **Printed:** `[Q^0] = \frac{e^{i\lambda W}J(W)-J(0)}{W} + \sigma[J] + iz[K] + [Q^y]`.
   - **Exact derivation:** From $\pa_t J = -iz(J+K) - Q^y + Q^0$ (which is exact), $Q^0 = \pa_t J + izJ + izK + Q^y$. With $[b](\lambda)=W^{-1}\int_0^W e^{i\lambda t}b(t)\,dt$ and $z = \lambda + i\sigma$,
     $$[\pa_t J] + iz[J] = \frac{e^{i\lambda W}J(W)-J(0)}{W} - i\lambda[J] + i(\lambda+i\sigma)[J] = \frac{e^{i\lambda W}J(W)-J(0)}{W} - \sigma[J].$$
   - **Numerical confirmation (`blind_check_2`):** Printed `+\sigma[J]` gives residual `2.579e-1`; corrected `-\sigma[J]` gives `1.442e-8`.
   - **Impact:** Zero effect on Lemma 11 or Theorem 1, since absolute values of individual terms are taken immediately at `main.tex:1181`.
2. **`ES-2` — Abstract wording & omitted final algebraic step (`paper/main.tex:79–80, 252`):**
   - Abstract `L79–80` implies the finite-lag causal normal form with resonant remainder yields Corollary 6, whereas Corollary 6 uses the instantaneous normal form $F_t = \mathcal A_P B_t^P$ of Subsection 3.1; in Theorem 2 (`L252`), the final step $u(1+x^{1/k}) = (e_c-e) + (f/a_*)^{1/k} \le C$ is left implicit.
3. **`ES-3` — Local symbol reuse & ambiguous cross-reference pronoun (`paper/extension.tex:155, 164, 251`):**
   - Symbol $D$ is used in Theorem 12's proof both for the resonance denominator (`L155`) and for the passage time (`L251`); "Its" at `L164` ambiguously points to `[angle, Lemma 5]` vs `[angle, Lemma 8]`.

---

## 4. Blind-vs-Unblinded Diff (Phase A Freeze vs. Phase B Findings)

1. **Zero change in verdicts or severity counts:** Every single blind verdict on all 12 numbered results and all counts (`F=0, SG=0, LRG=2, FS=5, ES=3`) remained **100% unchanged** after unblinding (`blind/BLIND_VERDICTS.md` SHA-256 verified intact against `hashes/BLIND_FREEZE_SHA256.txt`).
2. **Diagnostic blind-spot comparison (`ES-1`):** Codex's `diagnostics/exact.py` (3,783 pairs) and `diagnostics/numerical.py` (68 pairs) are cleanly designed and check binding/tilt, oscillator action derivative, kernel moments, exponent balancing (`122/149` and `13/10`), moving-well Birkhoff chain rule, resonant pole/shear, far-strip quadrature, and shear transfer — **but neither diagnostic checks Lemma 11's transformed `[Q^0]` identity at `main.tex:1179`**, explaining why `ES-1` (`+\sigma[J]` vs `-\sigma[J]`) escaped self-testing and was caught independently in our blind Phase A audit.
3. **Unblinded clarification of `FS-1` ($\Lambda^4$ vs $\Lambda^3$):** Inspecting the pinned replay copy of `../angle_time/paper/main.tex:1178–1186` showed that `[angle, Theorem 7]` likewise proves $Z \le C\Lambda^3$ and explicitly states "$Z \le C\Lambda^3$, in particular \eqref{larger}" (with $\Lambda^4$). Thus 14B's `extension.tex` intentionally mirrored `[angle, Theorem 7]`'s conservative $\Lambda^4$ statement, merely omitting the words "in particular".
4. **Unblinded clarification of provisional `[shot]` near-origin stopped-well geometry:** During Phase A, we flagged as an external provisional-input dependency that `eq:stable` alone cannot exclude a small vacuum tube around $r=0$ breaking $m_{P_t}(r)/r^3 \ge c > 0$. Inspecting the pinned replay copy of `../frontier_c_pure_star_launch_to_relaxation/paper/main.tex:1516–1526` confirmed that 12A does **not** deduce this from `eq:stable` alone, instead invoking `[ten, Lemma 4]` (small-$j$ slice area conservation + initial lower population + time averaging over length $L_0$). This remains a provisional upstream dependency, as explicitly declared by 14B.
5. **Metadata & Rung 7 discipline:** `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md` match the manuscript's exact statements with zero inflation, verbatim Contract line 3 in both decision notes, `review.status = "pending"`, `unfiled = true`, and unambiguous **Rung 7 OPEN** framing.

---

## 5. Independent Blind Python Checks & Isolated Phase B Replay Summary

### Phase A: Fresh Blind Single-Threaded Python Verification (`python3 -B`, `*_NUM_THREADS=1`)
- `scripts/blind_check_1_polytrope_and_action.py` (**PASS**, exit 0): Solved Lane–Emden for $k=3/2$ ($n=3, R_*=6.896849, M=2.018650$) and $k=2$ ($n=3.5, R_*=9.535805, M=1.890676$); verified $2G''=4\pi\rho+m/r^3$ ($\le 3.8\times 10^{-6}$), chord formulas \eqref{eq:turn} ($\le 1.2\times 10^{-12}$), $\pa_a\Omega_*, \pa_c\Omega_* < 0$, $a_e, c_e$ ($\le 5.6\times 10^{-7}$), $C^2$ vs Lip circular-limit $A_e$, $\int_{a\le r^2\le c(a,x)}(c-a)\,da \le R_*^2 r^2$, convex ratio $f|e-e(f)|^2/B$, global $O(|\delta u|^{5/2})$ Taylor remainder \eqref{eq:tilt} across $e_c$, and Prop 10 bad-strip ratio $\le 2.0$ (`1.991`, `1.965`).
- `scripts/blind_check_2_identities_and_exponents.py` (**PASS**, exit 0): Verified \eqref{eq:pole} multiplier & $b=0$ value/derivative, Prop 5 resonant $-im$ cancellation, Cor 6 $D_P\mathcal A_P b=b$, Prop 10 \eqref{eq:coerc} algebra (`1.78e-15`), Section 6 \eqref{eq:resolve} signs (`4.1e-8`), Lemma 11 `[Q^0]` sign slip (`0.258` vs `1.44e-8`), exact rational optimization ($a=9/149, b=5/9, \gamma=122/149$) and all 7 margins, and Theorem 12 real-frequency cancellation (`6.1e-7`) and exact exponents ($H=d^{-3/5}, K=S^{1/6}, T=d^{-13/10}$).
- `scripts/blind_check_3_moving_well_and_labels.py` (**PASS**, exit 0): Verified eq. (2.1) (`2.05e-12`), Prop 4 moving-well eq. (3.2) (`3.89e-8`), and Cor 6 moving-well eq. (3.4) (`4.13e-7`) on a time-dependent radial Plummer ODE; verified all 75 `\label`s, 182 `\ref`/`\eqref`s, 0 missing refs, 0 missing cites across `paper/*.tex`.

### Phase B: Isolated Full Replay (`replay/frontier_c_action_work_and_echo_closure/`)
- Staged exact copy of target (20 files) + exact 21 sibling input files from `verify/INPUTS.sha256` mirroring relative paths inside `replay/`.
- Executed `sh verify/reproduce.sh --with-inputs`:
  - **Exit code:** `0`
  - **Manifests (pre & post):** `14B | 19 package entries, 18 receipt hashes, 21 inputs verified`
  - **Diagnostics & controls:** `PASS 14B exact: 3783 comparisons and 3783 rejected controls`; `PASS 14B numerical: 68 comparisons and 68 rejected controls`
  - **Two fresh serial 3-pass builds:** `pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026)`, `Three passes, zero final warnings. 27 pages rendered. 75 labels.`, byte-for-byte match to archived PDF (`PASS two fresh serial builds match the archived PDF.`).
- Executed independent 3-pass `pdflatex` build into `replay/pdf_cmp_out/` (`SOURCE_DATE_EPOCH=1797681600`, `FORCE_SOURCE_DATE=1`, `LC_ALL=C`, `TZ=UTC`, `-no-shell-escape`):
  - **Independent TeX warning scan (`logs/phase_b_verify.log`):** `INDEP_TEX_LOG_WARNINGS=0`
  - **Direct `cmp` against archived `paper/main.pdf`:** `CMP_EC=0` (byte-identical!)
  - **PDF SHA-256 (both fresh & archived):** `f9127e7e69064cb222f905def46402eb90e756c187637922b51c6a30eda89214`

---

## 6. UTC Timeline

| UTC Timestamp | Event |
|---|---|
| `2026-12-20T19:09:45Z` | **START pin:** SHA-256 & stat (`mode`, `size`, `mtime_ns`, `mtime_utc`) of all 20 target files recorded into `hashes/START_SHA256.txt` and `hashes/START_STAT.txt` (`logs/start_pin.log`). |
| `2026-12-20T19:10Z–19:38Z` | **Phase A (Strictly Blind):** Read all 2,209 lines of the 6 `paper/*.tex` files only; spawned 3 parallel read-only blind hostile section auditors (`Sec1-3`, `Sec4-6`, `Sec7-8`; completed at `19:29:36Z`, `19:30:10Z`, `19:36:56Z`); executed 4 independent blind Python verification scripts (`blind_check_1` through `blind_check_4`). |
| `2026-12-20T19:39:23Z` | **BLIND FREEZE:** Wrote `blind/BLIND_VERDICTS.md` and froze SHA-256 digests of blind verdicts, blind scripts, blind logs, and START manifests into `hashes/BLIND_FREEZE_SHA256.txt` BEFORE opening any non-TeX file. |
| `2026-12-20T19:39Z–19:40Z` | **Phase B (Unblinded Inspection):** Read `STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/INPUTS.sha256`, `verify/AUDIT.md`, `verify/replay.py`, `verify/reproduce.sh`, `verify/build.log`, and `diagnostics/*`. |
| `2026-12-20T19:40:08Z–19:40:16Z` | **Isolated Replay & Independent PDF `cmp`:** Staged target + 21 sibling inputs into `replay/`; ran `sh verify/reproduce.sh --with-inputs` (`REPLAY_EC=0`) and independent 3-pass `pdflatex` + `cmp` (`INDEP_PDF_EC=0`, `CMP_EC=0`, `INDEP_TEX_LOG_WARNINGS=0`). |
| `2026-12-20T19:41:00Z` | **END pin & Invariance Proof:** Recorded `hashes/END_SHA256.txt` and `hashes/END_STAT.txt`; verified `START_SHA256 == END_SHA256`, `START_STAT == END_STAT`, and `BLIND_FREEZE_SHA256` 11/11 OK (`logs/invariance_summary.log`). |

---

## 7. Target Hash & Stat Invariance Proof

All 20 files in `recurrence/frontier_c_action_work_and_echo_closure/` were hashed (SHA-256) and stat-pinned (`type`, octal `mode`, exact byte `size`, `mtime_ns`, `mtime_utc`) at `START` (`2026-12-20T19:09:45Z`) and `END` (`2026-12-20T19:41:00Z`):

- `hashes/START_SHA256.txt` SHA-256: `29ae0fe2f1ccf557b33b6199558b82b85878609a3853298115baa5c8ef819528`
- `hashes/END_SHA256.txt`   SHA-256: `29ae0fe2f1ccf557b33b6199558b82b85878609a3853298115baa5c8ef819528` (`cmp` exit code `0` — **100% IDENTICAL**)
- `hashes/START_STAT.txt`   SHA-256: `8ca0e13dd99a0efca4a29bcfc50c915bddeb16bd72f2849e56c2d3f469b2bc15`
- `hashes/END_STAT.txt`     SHA-256: `8ca0e13dd99a0efca4a29bcfc50c915bddeb16bd72f2849e56c2d3f469b2bc15` (`cmp` exit code `0` — **100% IDENTICAL**)
- `hashes/BLIND_FREEZE_SHA256.txt` SHA-256: `1c77cd4074407ead978e7bfea405cb93ec4ff1354f17c8dcafd60077dbf9f496` (`shasum -a 256 -c` exit code `0`, 11/11 files `OK`, including `blind/BLIND_VERDICTS.md` = `e16bf49a0c4d3b04eaef023a4c264d7e7bfa1a423c6dc4b902b069c115627f92`).

### Audit Artifacts Produced (all strictly inside audit directory)
- `REVIEW_FRONTIER_C_14B_ACTION_WORK.md` (this final report)
- `blind/BLIND_VERDICTS.md` (pre-unblinding frozen verdicts)
- `hashes/START_SHA256.txt`, `hashes/START_STAT.txt`, `hashes/BLIND_FREEZE_SHA256.txt`, `hashes/END_SHA256.txt`, `hashes/END_STAT.txt`
- `scripts/pin_hashes.py`, `scripts/blind_check_1_polytrope_and_action.py`, `scripts/blind_check_2_identities_and_exponents.py`, `scripts/blind_check_3_moving_well_and_labels.py`, `scripts/blind_check_4_line_numbers.py`, `scripts/stage_replay.py`, `scripts/phase_b_verify.py`
- `logs/start_pin.log`, `logs/blind_check_1.log`, `logs/blind_check_2.log`, `logs/blind_check_3.log`, `logs/blind_check_4.log`, `logs/replay.log`, `logs/phase_b_verify.log`, `logs/end_pin.log`, `logs/blind_freeze_verify.log`, `logs/invariance_summary.log`
- `replay/` (isolated staging of target + 21 read-only sibling inputs + independent PDF build `replay/pdf_cmp_out/main.pdf`)
