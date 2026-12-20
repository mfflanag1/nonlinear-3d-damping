# Strict Blind Hostile Cross-Model Audit — Frontier C · Shot 10A (`Self-consistent Poisson & Wall 3`)

- **Target package (strictly read-only):** `recurrence/frontier_c_selfconsistent_poisson_and_wall3/`
- **Producer audited:** Codex (`Frontier C Shot 10A, 2026-12-19`)
- **Independent auditor (3rd model family):** Gemini (high-effort adversarial blind audit + 3 parallel read-only blind subagent passes + 4 fresh single-threaded blind Python verification suites + isolated package replay)
- **Audit workspace (all outputs isolated here):** `recurrence/independent_audit_frontier_c_10a_wall3_gemini_20261220/`
- **Final overall verdict:** **PASS — MATHEMATICALLY SOUND & REPRODUCIBLE (WITH 3 LOCALLY REPAIRABLE SETUP/SUBSTEP GAPS AND 2 FORMULATION SLIPS; 0 FATAL ERRORS, 0 SERIOUS GAPS, 0 RUNG 7 OVERCLAIMS).**

---

## 1. Explicit Verdict Counts (Blind vs. Final)

### Severity Taxonomy
- **F (Fatal):** Main theorem false or proof irreparably broken.
- **SG (Serious Gap):** Substantial unproved step or missing hypothesis endangering a main claim or requiring a major new proof ingredient.
- **LRG (Locally Repairable Gap):** Genuine mathematical gap, unstated metric/topology setup, or omitted local analytic substep repairable in-place without changing the theorem or proof architecture.
- **FS (Formulation Slip):** Imprecise literal statement (e.g., omitted standard hypothesis that holds at all downstream call sites, or slightly under-specified secondary clause) trivially repaired by tightening wording.
- **ES (Editorial / Expository Slip):** Minor wording, regularity-overstatement, notation-reuse, or cross-reference polish with zero mathematical error.

### Summary Table

| Severity | Blind Count (Phase A, frozen `2026-12-20T19:34:41Z`) | Final Count (Phase B, unblinded) | Delta (Final − Blind) |
|---|---:|---:|---:|
| **F** (Fatal) | **0** | **0** | `0` |
| **SG** (Serious Gap) | **0** | **0** | `0` |
| **LRG** (Locally Repairable Gap) | **3** | **3** | `0` |
| **FS** (Formulation Slip) | **2** | **2** | `0` |
| **ES** (Editorial / Expository Slip) | **7** | **7** | `0` |

**Key conclusion:** Every core analytical argument in the 25-page, 1,916-line manuscript—all 17 numbered results and all 62 labeled equations—survived independent hostile scrutiny with **zero Fatal flaws, zero Serious Gaps, zero sign/factor/exponent errors, zero Rung 7 overclaims, and 100% deterministic byte-for-byte PDF + diagnostic replay**. Unblinding confirmed that the author's first-party audit (`verify/AUDIT.md`) did not catch the 3 `LRG`s, 2 `FS`s (including the literal counterexample to Lemma 1's second claim without compact support), or 7 `ES`s identified in Phase A, while introducing zero new defects in metadata, diagnostics, controls, or build reproducibility.

---

## 2. Complete Result-by-Result Verdict Table (All 17 Numbered Results & 62 Labeled Equations)

| # | Result (`\label`) | `paper/main.tex` Lines | PDF Page | Labeled Equations Checked | Blind Verdict | Final Verdict | Findings & Verification Notes |
|---:|---|---:|---:|---|---|---|---|
| 1 | **Lemma 1** (`lem:gap`, Radial gap) | 169–205 | 2 | `(2.2)` `eq:gap`, `(2.3)` `eq:curv` (also `(1.1)`–`(1.4)`, `(2.1)`) | **FS** | **FS** | Core $3/4$ Antonov/radial gap proof and Lane–Emden bound $2B_*'' \ge \frac{4}{3}(4\pi\rho_*)$ solid (verified numerically for $k=1.5,2.0,2.5$). **`FS-1`:** 2nd claim (line 175) omits *"supported in"* for $p_i$; explicit counterexample ($\int p_i |D_i-\Pi_* D_i|^2 \dd z \to +\infty$ with $P_i=U_*$, $\|p_i-p_*\|_\infty=\eps_i\to 0$) verified in `blind/verify_lemma1_counterexample.py` ($\ge 122.09 \gg 7/8$ at $\eps_i=10^{-4}$). Zero downstream impact since all invocations (Sec. 3.2, Lemma 11, Sec. 7.3) are compactly supported in a common negative-energy region. Also `ES-4`. |
| 2 | **Proposition 2** (`prop:stable`, Global smallness) | 207–264 | 3 | `(2.4)` `eq:stable`, `(2.5)` `eq:ec` | **PASS** | **PASS** | Casimir–energy identity, $C''(y) \ge C''(M_f) > 0$ for $k > 1$, $L^{5/3}$ tail ($a^{6/5}, a^{4/3}, a^{5/3}$), weak limit vanishing on $\{f_*=0\}$ via $k>1$, Casimir orthogonality to $\Pi_* D$, and velocity-bounded $\delta^{2/3}$ force split all verified airtight. `ES-5` (symbol `c_0`). |
| 3 | **Theorem 3** (`th:escape`, Escape from initially negative energies) | 266–324 | 4 | `(2.6)` `eq:launch`, `(2.7)` `eq:escape` | **PASS** | **PASS** | Exact margins ($9/8 < 5/4 < 3/2$), shell gap ($7/8 - 0.54\times 3/2 = 0.065 > 0$), mass-reserved bump/bridge, positive-mass outward continuation, and ODE simulation (`blind/verify_sec1_to_5.py`) all pass. `ES-2` (line 297 misleading parenthetical *"or the lower mass fraction"*). |
| 4 | **Lemma 4** (`lem:flow`, Comparisons and transport) | 364–432 | 5 | `(3.3)` `eq:poly`, `(3.4)` `eq:conc` (also `(3.1)` `eq:mass`, `(3.2)` `eq:period`) | **PASS** | **PASS** | Length-$L$ slice conservation + interior residence gives $m_P/r^3 \ge c$; Schur unitary triangularization of $N=\mathcal{R}^{-1}D\Phi_T^P$ gives uniform $(1+|s|)^5$ (verified on Plummer 6×6 monodromy in `blind/verify_deep_edge_cases.py`, kernel fixation $8\times 10^{-9}$); concentration split balances at $\eta=\delta^{1/7}, b_0=\delta^{2/7}$. `ES-1` (line 415 *"smooth off the center"* vs. $C^2$ off center). |
| 5 | **Lemma 5** (`lem:prefix`, Prefix estimate) | 503–554 | 7 | `(3.7)` `eq:prefix` (also `(3.5)` `eq:localband`, `(3.6)` `eq:duhamel`) | **PASS** | **PASS** | Oriented Duhamel signs, $\chi'$ pairing, $+S_P(\omega)$ multiplier (verified to $7.66\times 10^{-15}$ in `blind/verify_sec1_to_5.py`), $C\lambda^3 w_{12}(\lambda s)$ kernel scaling, largest-step bound $l^9 2^{1-l} w_8$, Schwartz high-pass ratio $(1-\wh\chi)/(1-\wh K_0)^n - 1$, constant-extension boundary strips, and $2/3$-subadditivity all airtight. |
| 6 | **Theorem 6** (`th:pulse`, Exclusion of isolated compact profiles) | 636–680 | 8 | `(4.5)` `eq:leak` (also `(4.1)`–`(4.4)`) | **PASS** | **PASS** | Reaction identities `(4.1)`–`(4.4)`, action-current odd-$w$ counterexample, $p>N+4$ tail iteration on $[-L/2,L/2]$, Paley–Wiener nonvanishing of $\chi'*W$, and $N=2$ window summation (valid for arbitrary $m \ge 1$) all solid. `ES-3` (line 673 implicit $L_W \ge \max(1, B)$). |
| 7 | **Theorem 7** (`th:box`, Work before first loss of binding) | 703–761 | 9 | `(5.1)` `eq:box`, `(5.2)` `eq:K`, `(5.3)` `eq:work`, `(5.4)` `eq:center` | **PASS** | **PASS** | Box `(5.2)`, signed work identity `(5.3)` ($\dot E_{P_t} = Y - w H'$), unimodal center-crossing measure $|\{r\le s\}|\le C s$, boundary strips of width 2 costing $O(\delta^{2/3})$, Lemma 5 prefix absorption, and Hölder $(3, 3/2)$ with $W_i=(1+i)^2\log^b(2+i)$ ($b>2$) all airtight. |
| 8 | **Lemma 8** (`lem:trace`, A signed trace on a moving particle) | 763–844 | 10 | `(5.5)` `eq:trace`, `(5.6)` `eq:twoterms` | **PASS** | **PASS** | Dyadic smooth/remainder split, even mollifier giving zero-mean odd $K_h$ and Lipschitz $O(h)$ primitive $P_h$, velocity split at $\alpha=\sqrt{h/s}$, kinetic IBP on all 4 terms ($s h \alpha + h^2/\alpha \implies s^{1/2} h^{3/2}$), and dyadic summation ($b^{2/3}$ at $\mu=0$, $b^{3/4}$ for $2/3<\mu\le 1$) verified analytically & numerically. `ES-6` (line 831 $b\in(c^2,1]$). |
| 9 | **Theorem 9** (`th:wave`, A flat energy law and a forced oscillation) | 854–878 (proof Secs. 6.1–7.5, 888–1469) | 11 | `(6.1)`–`(6.9)`, `(7.2)`, `(7.4)`, `(7.7)`–`(7.9)` | **PASS** | **PASS** | Flattening `(6.3)` with $B_1$-independent $G_\eta''$, exact Abel core `(6.4)`–`(6.5)` ($\pi\omega^3/\sqrt{s}$ verified against 3D velocity integral to $3.2\times 10^{-7}$ in `blind/verify_sec6_to_9.py`), $p=-G_E\ge 0$ & plateau `(6.6)`, phase $C^1$ convergence, $q\in C^2$ & `(6.8)`, Hermite–Genocchi `(6.9)` & $m=1$ gap ($B_1$ before $\eta$), causal filter commutation, Sec. 7.3 unfiltered bound `(7.7)` (exact sign verified), Sec. 7.4 linear-in-$t$ scalar gradient `(7.8)`–`(7.9)`, and Sec. 7.5 DAG bootstrap ($T \le c_0\eps^{-2/5}$, $\eps^{8/5}$, all balances exact to $10^{-16}$) all airtight. `ES-5`, `ES-6`. |
| 10 | **Lemma 10** (`lem:res`, Response of the crossing orbits) | 1083–1154 | 14 | `(7.1)` `eq:primitive` | **PASS** | **PASS** | Exact turn Jacobian $(c-a)B[a,a,c]B[a,c,c]$ verified to $10^{-8}$, uniform $C^{0,1/2}$ bound on $A_{-m}$ down to $a=0$ via $u^{-1/4}$ against arcsine density, $p\in C^{0,\alpha}$ ($\alpha=\min(1,k-1)$), zero extension at all boundaries, and symmetric $b(0)$-subtraction + $\int_0^X(\sin s)/s\,\dd s$ all airtight. `ES-5`. |
| 11 | **Lemma 11** (`lem:rearrange`, Monotone rearrangement with a plateau) | 1193–1246 | 16 | `(7.3)` `eq:coercive` | **PASS** | **PASS** | Pointwise convex remainder $D(z) \ge c|b-f_0|^2$, dual bound killing weak limit $v_0$ on plateau $\{p=0\}$, strict injectivity of $E \mapsto G(E,l)$ on $\{p>0\}$ via generalized inverse, Casimir orthogonality to $\Pi_P D_0$, and Lemma 1 ($7/8$ gap) all airtight. `ES-5`. |
| 12 | **Lemma 12** (`lem:project`, Projected rearrangement) | 1270–1334 | 17 | `(7.5)` `eq:proj`, `(7.6)` `eq:quarter` | **PASS** | **PASS** | $(a+c, ac)$ midpoint/half-difference regularity cancelling $(c-a)$, relative radius bound $|r-r'|/\min(r,r') \lesssim |E-q|^{1/2}$, exact oriented identity $\int(b-f_0)\bar Z = \iint_{E'}^E p[\bar Z(E)-\bar Z(q)]$, and Hölder $(8/3, 4, 8/3)$ using $(E-u_0)^{-2/3} \in L^1_{\rm loc}(\R^6)$ giving $D_b^{5/8} = (B_s^*)^{5/4}$ all airtight. `ES-5`. |
| 13 | **Lemma 13** (`lem:contact`, Contact estimate) | 1542–1632 | 20 | `(8.6)` `eq:contact`, `(8.7)` `eq:signed`, `(8.8)` `eq:product`, `(8.9)` `eq:grazing` (also `(8.1)`–`(8.5)`) | **PASS** | **PASS** | Action measure `(8.1)` & variations `(8.2)`, signed circular subtraction `(8.7)`, $O(d)$ turn displacement uniform up to circles & $a\to 0$, quadratic chord gap `(8.8)`, kernel bound $\le C\sqrt{\min(x,y)/(x+y)}$ (verified max ratio `2.69` across extreme turns in `blind/verify_deep_edge_cases.py`), exact grazing integral `(8.9)` ($\frac{4}{9}+\frac{2}{3}\log(L_0^2/h)$ verified to $10^{-6}$), and $f(s)+\kappa s^2$ density of strict contacts all airtight. `FS-2` (informal *"subpassage"*), `ES-7`. |
| 14 | **Lemma 14** (`lem:response`, Fixed-law response) | 1639–1736 | 21 | `(9.1)` `eq:secant`, `(9.2)` `eq:shape`, `(9.3)` `eq:compact` | **LRG** | **LRG** | All signs & formulas verified on both harmonic well (analytical exact $+2\pi r\rho(r)$) and curved non-harmonic Plummer well (`-1.901875` vs. `-1.902136`, rel. diff $1.37\times 10^{-4}$ in `blind/verify_deep_edge_cases.py`), $1/2$-Hölder annular density, odd-$k_0$ cancellation at $r=0$, and weak-* limit all solid. **`LRG-2`:** common orbital ball along segments $P_\tau$ should explicitly enclose $E_P \le -d_1/2$. **`LRG-3`:** $C^1$ IBP for $\{b, G_0\}$ needs smooth approximation of $G_0$, and paragraph 1 cites `(3.3)` before paragraph 2 verifies annular density regularity (presentation order only). Also `ES-7`. |
| 15 | **Lemma 15** (`lem:direction`, No nonzero continuous direction) | 1739–1765 | 23 | `(9.4)` `eq:direction` | **PASS** | **PASS** | Shrinking harmonic intervals, $s^{3/4}$ concavity bound $|Z'(r)| \le \max(|Z'(a)|,|Z'(b)|)$ (verified over 1,000 random trials including $a=0$), uniform convergence to $g$, and radial-gap contradiction $\|Z\|_\HH^2 \le \frac{3}{4}\|Z\|_\HH^2$ all airtight. `ES-7` (line 1754 cites `(6.9)` instead of lines 1002 & 1018). |
| 16 | **Theorem 16** (`th:contact`, First exits at generic fields) | 1767–1830 | 23 | `(9.5)` `eq:exit`, `(9.6)` `eq:splitting` | **LRG** | **LRG** | Baire dense $G_\delta$ of locally persistent rational harmonic intervals, weak-* visiting law limit, splitting `(9.6)`, dense contact limit, $C=1$ first-exit passages, and Arzelà–Ascoli singleton criterion all mathematically sound. **`LRG-1`:** metric topology on pair space $(P,b)$ unspecified (repair: `(uniform force) × (weak-* L^\infty(d\beta))` + closures of interval images). **`LRG-3`:** varying-$b_i$ limit should explicitly restrict $\dd\beta$ integral to $\{E^P \le -d_1\}$ inside the rectangle and note $\Omega_{P_i} \to \Omega_P$. |
| 17 | **Corollary 17** (`cor:arc`, A field arc with arbitrary fibers) | 1832–1868 | 24 | — | **FS** | **FS** | Full-arc Tietze extension + last-hit/first-hit passage construction, countable isolated points of closed parameter sets, norm differentiability contradiction, and scalar AC constancy all completely solid. **`FS-2`:** lines 1848–1850 summary of *"the local passage property needed for the second assertion"* omits explicitly naming the visiting endpoint fields $P(t_1), P(t_2)$ (which the full-arc proof *does* prove). Also `ES-7` (line 1832). |

**Equations coverage:** All 62 numbered/labeled equations across Sections 1–9 (`(1.1)`–`(1.4)`, `(2.1)`–`(2.7)`, `(3.1)`–`(3.7)`, `(4.1)`–`(4.5)`, `(5.1)`–`(5.6)`, `(6.1)`–`(6.9)`, `(7.1)`–`(7.9)`, `(8.1)`–`(8.9)`, `(9.1)`–`(9.6)`) were individually checked; **0 false equations and 0 sign/factor/exponent errors** were found.

---

## 3. Detailed Actionable Findings & Exact Local Repairs

### Locally Repairable Gaps (`LRG`: 3)

1. **`LRG-1` — Unspecified metric topology on the limiting pair space $(P,b)$** (`paper/main.tex` Sec. 8 lines 1476–1484; Thm. 16 lines 1796, 1825–1827).
   - *Gap:* Hausdorff limits and Blaschke compactness on pairs $(P,b)$ require an explicit metric topology on the law component $b$, and images of compact time intervals require either continuity of the pair trajectory or taking closures before Hausdorff limits.
   - *Repair (1 sentence):* Equip bounded laws $b$ with the metrizable weak-* topology on a closed ball of $L^\infty(\dd\beta)$ (since $L^1(\dd\beta)$ is separable), equip $(P,b)$ with the product metric `(uniform force) × (weak-* L^\infty)`, and define passages as Hausdorff limits of closures $\overline{\Gamma([a_k, c_k])}$.

2. **`LRG-2` — Common orbital ball radius along segments $P_\tau$** (`paper/main.tex` Sec. 8 lines 1477, 1509–1512; Lemma 14 lines 1641–1647, 1675, 1697).
   - *Gap:* If the common orbital ball $B_{R_0}$ were taken minimally around $\bigcup \supp \rho_P$, then along $P_\tau = P + \tau(Q-P)$ with $Q > P$ inside $B_{R_0}$, $\partial_\tau E^{P_\tau} = \Pi_{P_\tau}(Q-P) > 0$ can push outer turns slightly past $R_0$.
   - *Repair (1 sentence):* Explicitly require $B_{R_0}$ to contain all orbits in the enlarged negative-energy region $E_P \le -d_1/2$ (preserving `(3.1)` since $m_P(r)/r^3 = M/r^3 \ge M/R_0^3$ in the vacuum exterior, matching Sec. 3.1 line 346).

3. **`LRG-3` — Omitted local analytic substeps in Lemma 14 & Theorem 16** (`paper/main.tex` lines 1665–1700, 1796, 1810–1820).
   - *Gap:* (a) In Theorem 16's varying-$b_i$ limit, the $\dd\beta$ integral over *"the fixed rectangle in $\dd\beta$"* (line 1796) reaches unbound energies in its upper corner where `(3.3)` and uniform $\Omega_{P_i}$ fail; it must be restricted to the common negative-energy subset $\{E^P(I,j) \le -d_1\}$ inside that rectangle (where all $b_i, b$ are supported and $\Omega_{P_i} \to \Omega_P$ pointwise). (b) In Lemma 14 (lines 1671–1674), canceling mixed partials of $G_0$ in $\int\{b, G_0\} D \dd z = -\int b \nabla D \cdot \nabla_v G_0 \dd z$ for $Z \in C^1$ uses smooth approximation of $Z$ or $G_0$; also paragraph 1 invokes `(3.3)` before paragraph 2 proves annular density regularity (no circularity, presentation order only).
   - *Repair (2 sentences):* Restrict the $\dd\beta$ integration domain in Theorem 16 to $\{E^P \le -d_1\}$ (noting $\Omega_{P_i} \to \Omega_P$), and add one phrase on smooth approximation of $Z$ in Lemma 14.

### Formulation Slips (`FS`: 2)

1. **`FS-1` — Missing compact-support hypothesis in Lemma 1 (`lem:gap`, 2nd claim, line 174–177).**
   - *Issue:* Literally reading *"uniformly bounded on a common compact negative-energy region, converging in measure to $p_*$"* admits a counterexample with $P_i \equiv U_*$, $p_i = p_* + \eps_i \one_{\{-2\eta_i < E_* < -\eta_i\}}$ ($\eta_i = \eps_i^4$), and $D_i(r) = c R_i^{-1/2}\psi(r/R_i)$ ($R_i = M/\eta_i$, $\|D_i\|_\HH = 1$), giving $\|p_i - p_*\|_\infty = \eps_i \to 0$ yet $\int p_i |D_i - \Pi_* D_i|^2 \dd z \gtrsim \eps_i^{-1} \to +\infty$ (`blind/verify_lemma1_counterexample.py`).
   - *Impact & Repair:* Zero impact on any downstream theorem (all call sites have $p_i$ supported in a common compact negative-energy region). Replace *"uniformly bounded on"* with *"supported and uniformly bounded in"*.

2. **`FS-2` — Under-specified "local passage property" in Corollary 17 (`cor:arc`, lines 1835–1837, 1848–1850) & informal "subpassage" (lines 1534, 1553).**
   - *Issue:* Lines 1848–1850 summarize the local passage property for relatively open subarcs without explicitly stating that the passage has visiting endpoint fields $P(t_1), P(t_2)$ (which the full-arc proof in lines 1845–1848 *does* establish). Also *"subpassage"* is used informally.
   - *Repair:* Add *"with visiting endpoint fields $P(t_1), P(t_2)$"* at line 1849, and define *"subpassage"* in one phrase at line 1534 (limiting passage extracted from subintervals $[a_k', c_k'] \subset [a_k, c_k]$).

### Editorial / Expository Slips (`ES`: 7)

1. **`ES-1` (Lemma 4, line 415):** Replace *"wells smooth off the center"* with *"wells $C^2$ off the center"* to match Sec. 3.1 line 340 (*"continuous density on annuli"*).
2. **`ES-2` (Theorem 3, line 297):** Remove or clarify *"or the lower mass fraction multiplying $f_*$"*, since $(1-\theta)U_* > U_*$ raises rather than lowers the stellar potential (uniform convergence of potentials already suffices).
3. **`ES-3` (Theorem 6, line 673):** Explicitly state $L_W \ge \max(1, B)$ so $\supp W \subset (-B, B) \subset [-L, L]$ and $L^{-(p-3/2)} \le L^{-N}$.
4. **`ES-4` (Sec. 1 line 100 vs. Lemma 1 line 188 / Sec. 3.2 line 488):** Note real vs. complexified sesquilinear $\HH$ inner product convention.
5. **`ES-5` (Disjoint symbol reuse):** `c_0` reused across Prop. 2 (line 246), Thm. 9 / Sec. 7.5 (lines 74, 870, 1418–1463), and Sec. 6.2 / Lemma 10 (lines 1033–1136); `q` reused across Lemma 1, Sec. 6, and Lemmas 11–12.
6. **`ES-6` (Compressed justifications in Secs. 5–7):** Lemma 8 line 831 ($b \in (c^2, 1]$ regime); Sec. 6.1 line 963 ($b_E = O(1)$ term also uses $g(a) = O(\eta^2)$); Sec. 7 line 1069 (core patch $0 < a < c < \min(\eta^2, B_1\eta^2/\omega^2)$); Sec. 7.5 line 1452 (initial causal strip $[0, 2n]$ cites Paragraph 1's $B$-independent bound $G_s \le C\eps(1+s)$).
7. **`ES-7` (Minor wording/reference slips in Secs. 8–9):** Line 1493 (fixed labels vs. fixed $z$ in `(8.2)`); line 1554 (contact-neighborhood dependence of $C_{P,r_0,\kappa}$ and $0<d\ll 1$); line 1662 (inherited $Z_i$ regularity in `(9.3)`); line 1754 (cites `(6.9)` instead of lines 1002 & 1018 for $-q_*'>0$); line 1832 (Cor. 17 inherits Sec. 8 hypotheses & small $\epsilon_0$).

---

## 4. Blind-vs-Unblinded Diff

| Dimension | Phase A (Strictly Blind, `paper/main.tex` only) | Phase B (Unblinded: `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/*`, replay) | Diff / Assessment |
|---|---|---|---|
| **Verdict counts (`F / SG / LRG / FS / ES`)** | `0 / 0 / 3 / 2 / 7` | `0 / 0 / 3 / 2 / 7` | **Zero drift (`0 / 0 / 0 / 0 / 0`).** Unblinding did not overturn any blind verdict or introduce any new mathematical flaw. |
| **Author self-audit (`verify/AUDIT.md`) comparison** | Identified `FS-1` (with explicit verified counterexample), `LRG-1`, `LRG-2`, `LRG-3`, `FS-2`, and `ES-1`–`ES-7`. | `verify/AUDIT.md` checked the 11 main equation blocks accurately, noted no fatal flaws, and did not list `FS-1`, `FS-2`, `LRG-1`–`LRG-3`, or `ES-1`–`ES-7`. | Cross-model blind audit caught 5 genuine non-fatal precision/setup gaps (`3 LRG + 2 FS`) and 7 editorial slips missed by first-party self-audit, while independently confirming 100% of the author's core proof architecture. |
| **Diagnostics & controls** | 4 fresh independent single-threaded blind Python scripts (`verify_sec1_to_5.py`, `verify_sec6_to_9.py`, `verify_deep_edge_cases.py`, `verify_lemma1_counterexample.py`), all RC=0. | Package contains `verify/exact.py` (375 rational tests + 375 rejected false controls) and `verify/numerical.py` (63 quadrature tests + 63 rejected false controls), plus `verify/check.py` structural validator. | Independent blind scripts additionally tested non-harmonic Plummer 6×6 monodromy (Lemma 4), non-harmonic Plummer fixed-law response `(9.2)` vs. `(9.3)` (Lemma 14, rel. diff $1.37\times 10^{-4}$), extreme-turn grazing kernel (Lemma 13), Lane–Emden polytropes $k=1.5,2.0,2.5$, and the Lemma 1 counterexample (`FS-1`). Package tests are non-tautological, deterministic, and explicitly disclaim any proof role. |
| **Rung 7 & scope discipline** | `paper/main.tex` explicitly states *"Rung 7 remains open"* (line 152) and carefully bounds every theorem's quantifiers (Abstract, Sec. 1, Sec. 10). | `STATUS.md`, `HANDOFF.md`, `milestone.json` (`"unfiled": true`, `"status": "pending"`), `verify/AUDIT.md`, and `verify/check.py` all consistently state **Rung 7 remains OPEN**, cite Shot 8 v3 & Shot 9 as provisional inputs, and forbid overclaiming. | **Zero Rung 7 overclaiming anywhere in the package.** All PDF page anchors in `STATUS.md` and `HANDOFF.md` match `verify/check.py`'s compiled page map. |
| **Reproducibility & closed hashes** | Not inspected in Phase A. | Isolated replay `sh verify/reproduce.sh --with-inputs` + independent 3-pass `pdflatex` + direct `cmp` against target `paper/main.pdf`. | **100% PASS** (details in Section 5 below). |

---

## 5. Isolated Replay, Closed Hashes, TeX Warnings & Byte-Identical PDF Verification

Copied `recurrence/frontier_c_selfconsistent_poisson_and_wall3/` plus the 5 read-only sibling files pinned in `verify/INPUTS.sha256` (`../angle_time/notes/CONTRACT.md`, `../frontier_c_sub_half_passage/{STATUS.md,HANDOFF.md,paper/main.tex}`, `../frontier_c_complete_cubic_echo_v3/STATUS.md`) into `replay/` inside the audit directory, preserving exact relative paths.

| Verification Gate | Command / Check | Result | Evidence Log |
|---|---|---|---|
| **Package manifest (`PACKAGE.sha256`)** | `shasum -a 256 -c PACKAGE.sha256` (14 files) | **PASS** (14/14 OK) | `logs/replay.log` |
| **Sibling input manifest (`verify/INPUTS.sha256`)** | `shasum -a 256 -c verify/INPUTS.sha256` (5 files) | **PASS** (5/5 OK) | `logs/replay.log` |
| **Pending receipt & internal link check** | `python3 -B verify/check.py --package` | **PASS** (`Local evidence and unfiled pending receipt OK.`) | `logs/replay.log` |
| **Exact rational suite + false controls** | `python3 -B verify/exact.py` + `cmp` vs. `verify/exact.log` | **PASS** (`375 rational comparisons and 375 false controls`, byte-identical log) | `logs/replay.log` |
| **Numerical suite + false controls** | `python3 -B verify/numerical.py` + `cmp` vs. `verify/numerical.log` | **PASS** (`63 numerical comparisons and 63 false controls`, byte-identical log) | `logs/replay.log` |
| **Full package replay script** | `sh verify/reproduce.sh --with-inputs` (two 3-pass builds) | **PASS** (`RC=0`, `Two fresh builds match paper/main.pdf byte for byte.`) | `logs/replay.log` |
| **Independent 3-pass `pdflatex` warnings check** | Direct 3-pass `pdflatex` into `replay/independent_tex_check/` + regex grep on `main.log` | **PASS** (`WARN_COUNT=0`: zero warnings, bad boxes, missing chars, or undefined refs) | `replay/independent_tex_check/main.log` |
| **Direct byte-identical PDF `cmp` vs. target** | `cmp replay/independent_tex_check/main.pdf <target>/paper/main.pdf` | **PASS** (`CMP_RC=0`, SHA-256 `95ab1d74adcc5421c55118aeed0f326c43015f8b83bad040e5708a107cc86177`) | `logs/timeline.txt` |
| **Replay hygiene** | Checked for leftover `.replay.*` dirs, zero `/tmp` usage, zero `git` calls | **PASS** (`LEFTOVER_REPLAY_DIRS=0`) | `logs/timeline.txt` |

---

## 6. UTC Timeline

Recorded in `logs/timeline.txt`:

| UTC Timestamp | Audit Event |
|---|---|
| `2026-12-20T19:09:31Z` | `AUDIT_START` — Audit directory initialized; `TMPDIR` set inside audit dir; single-threaded env vars pinned. |
| `2026-12-20T19:09:31Z` | `START_HASH_AND_STAT_PINNED` — Pinned SHA-256 and `lstat` (`size`, `mtime_ns`, `mode`, `kind`) of all 15 target files into `hashes/START_SHA256.txt` and `hashes/START_STAT.txt`. |
| `2026-12-20T19:09:31Z` – `2026-12-20T19:34:41Z` | **PHASE A (STRICTLY BLIND)** — Read all 1,916 lines of `paper/main.tex` ONLY; ran 3 parallel read-only blind hostile subagents (Secs. 1–4, 5–7, 8–10) + full independent pass; executed 4 fresh single-threaded blind Python verification suites (all RC=0). |
| `2026-12-20T19:34:41Z` | `BLIND_FREEZE_COMPLETE` — Wrote `blind/BLIND_VERDICTS.md` (`a0f4a5073b0f46b4bc48cda44fc4344a6890e26bc1c07646d4011695732fa8a9`) and froze all 9 blind artifacts in `hashes/BLIND_FREEZE_SHA256.txt`. |
| `2026-12-20T19:34:49Z` | `PHASE_B_UNBLIND_START` — Unblinded; inspected `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, `PACKAGE.sha256`, `verify/INPUTS.sha256`, `verify/*`. |
| `2026-12-20T19:35:40Z` | `REPLAY_SETUP_AND_RUN_START` — Copied target + 5 read-only sibling inputs into `replay/` mirroring relative paths; launched `sh verify/reproduce.sh --with-inputs`. |
| `2026-12-20T19:35:45Z` | `REPLAY_COMPLETE_RC_0` — Full package replay exited `0` (all hashes, controls, builds, and PDF byte equality passed). |
| `2026-12-20T19:35:59Z` | `INDEPENDENT_TEX_CMP_COMPLETE_RC_0_WARN_0` — Independent 3-pass `pdflatex` verified `0` warnings and `cmp` exit `0` against original read-only target `paper/main.pdf`. |
| `2026-12-20T19:36:09Z` | `END_HASH_AND_STAT_PINNED_SHA_CMP_0_STAT_CMP_0_FREEZE_0` — Pinned `hashes/END_SHA256.txt` and `hashes/END_STAT.txt`; confirmed bit-for-bit identity with `START_*` and intact blind freeze. |

---

## 7. Hash & Stat Invariance Proof (100% Read-Only Target Verification)

### Snapshot Comparison Digests
- `cmp hashes/START_SHA256.txt hashes/END_SHA256.txt` -> **exit `0` (byte-identical)**
  - `START_SHA256.txt` SHA-256: `1ffcdadb9de1b9ee062e0066cb558d6ca7dab94ff4a6cf94b823ad3bc2b919a9`
  - `END_SHA256.txt`   SHA-256: `1ffcdadb9de1b9ee062e0066cb558d6ca7dab94ff4a6cf94b823ad3bc2b919a9`
- `cmp hashes/START_STAT.txt hashes/END_STAT.txt` -> **exit `0` (byte-identical)**
  - `START_STAT.txt` SHA-256: `fc227a533a29c668cbbc4c572d46509af58ebac3b48f45cd4933856a67a36e1c`
  - `END_STAT.txt`   SHA-256: `fc227a533a29c668cbbc4c572d46509af58ebac3b48f45cd4933856a67a36e1c`
- `shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt` -> **exit `0` (9/9 blind artifacts intact)**

### Complete 15-File Target Invariance Table (`START == END`)

| File (relative to target root) | SHA-256 (`START == END`) | Size (bytes) | `mtime_ns` (`START == END`) | Mode |
|---|---|---:|---:|---|
| `HANDOFF.md` | `a35130af093b7ebde2df90dc60c1d2c85dbd0fa8843e0a87e5cc743aea7386b6` | 7054 | `1797707456231313884` | `0o644` |
| `PACKAGE.sha256` | `91e64faff125e6700c8e815a791b7ebab612187ed5181167cf6f9bf0d740a08f` | 1154 | `1797707570563639194` | `0o644` |
| `STATUS.md` | `cbef0f22a61333e3158303d4d8802c2d185e3c83c990b3953a1d835732addaf3` | 4974 | `1797707417648671004` | `0o644` |
| `milestone.json` | `f65ce13d603d42e4f2ee85c26cc76e58223c81f44054a087c5cc0e195c9b6508` | 5800 | `1797707570562953768` | `0o644` |
| `paper/main.pdf` | `95ab1d74adcc5421c55118aeed0f326c43015f8b83bad040e5708a107cc86177` | 453290 | `1797707345214465866` | `0o644` |
| `paper/main.tex` | `d86052192430bd3d33794bb5388ecb5e0301db7f59a875640577ee9db7508aae` | 91856 | `1797707342556264091` | `0o644` |
| `verify/AUDIT.md` | `9dfc268263482a73221f22f323ec6f9c7fdfa96be607d6602614ad90b02bee88` | 8329 | `1797707503566624385` | `0o644` |
| `verify/INPUTS.sha256` | `d7b2de0affa51d3ed34264adcad47008ab7405613654814a926232577e040c41` | 538 | `1797705664904850845` | `0o644` |
| `verify/build.log` | `da71c889f7f7084a845a05663bcb7d00368344e39d580afb2cb659b1f31083e4` | 297 | `1797707344717792670` | `0o644` |
| `verify/check.py` | `73b26552deb9bd2c47ffc4220d0e3065488edcedc79fa0f9fd656d55891cbd64` | 5065 | `1797707342556441010` | `0o644` |
| `verify/exact.log` | `5fca0a3d6c46df374e2edcf195bd9a89f746594ade6cd50e8b95dc73b93c1167` | 760 | `1797707344752343122` | `0o644` |
| `verify/exact.py` | `9c1515377e308aa844663774c2b5a0935a005d3eb72bb6c9ad066fba00eca1df` | 5551 | `1797707189284393463` | `0o644` |
| `verify/numerical.log` | `0dee07f9697f53420a10c58d30c5f79f3dbdd9a315be64a6358751bcdbd363e3` | 743 | `1797707345208161019` | `0o644` |
| `verify/numerical.py` | `a0fddfbfe38bd197b345dc9c99803171c822b0a5009cd57bf6efc6f4b31622da` | 6975 | `1797707246291406896` | `0o644` |
| `verify/reproduce.sh` | `d723fdfb62e9c5d35976bb5ca7e359588eaa70237de26b894a2a28e238c04471` | 2107 | `1797707570529247996` | `0o644` |

**Isolation compliance summary:** Zero `git` commands executed; zero files written to `/tmp` (`TMPDIR` pinned inside audit directory; no shell heredocs used); zero modifications to target, sibling directories, registries, or handoffs.
