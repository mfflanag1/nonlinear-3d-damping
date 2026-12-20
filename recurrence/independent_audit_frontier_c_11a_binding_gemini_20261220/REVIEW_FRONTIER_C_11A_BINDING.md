# Independent Blind Hostile Cross-Model Audit Report
## Frontier C · Shot 11A — Zero Low-Band & Binding (`recurrence/frontier_c_zero_lowband_and_binding/`)

- **Audited Package:** `recurrence/frontier_c_zero_lowband_and_binding/` (15 files; manuscript `paper/main.tex`, 1,670 lines, 22 PDF pages, 16 numbered results, 49 labeled equations; producer recorded in `milestone.json` as Codex, Frontier C Shot 11A, 2026-12-19)
- **Auditor:** Independent 3rd model family (Gemini, high-reasoning mode, parallelized with 3 blind read-only hostile subagents + 3 independent blind single-threaded Python verification scripts)
- **Audit Directory:** `recurrence/independent_audit_frontier_c_11a_binding_gemini_20261220/`
- **Audit Protocol:** Strict Blind Phase A (`paper/main.tex` only, frozen & SHA-256 pinned before unblinding) $\to$ Unblinded Phase B (full metadata/verify/replay inspection in isolated `replay/`) $\to$ END hash & stat invariance proof
- **Isolation Compliance:** ZERO `git` commands executed; ZERO `/tmp` files written (`TMPDIR` pinned inside audit dir, zero here-docs); ZERO modifications to target, sibling inputs, shared registry, or handoff files.

---

## 1. Executive Verdict & Explicit Severity Counts (Blind vs. Final)

### Overall Disposition
**CONDITIONAL / REVISION REQUIRED ON THEOREM 3 (1 Serious Gap in Proof Construction; 0 Fatal Errors).**

The mathematical architecture of Shot 11A is unusually strong, disciplined, and mostly airtight across Sections 2, 4, 5, and 6 — all $4\pi$ normalizations, signs, Birkhoff normal form circle-mean cancellations, dyadic/Hölder exponents, divided-difference turn Jacobians, circular degeneracies in Lemma 10, small-$r$ velocity strip estimates in Lemma 11, radial acceleration subtractions in Lemma 12, the exact $-4\pi$ fixed-law variation formula in Lemma 13, and cone preservation in Corollary 15 were verified both analytically and numerically (to $10^{-15}$ where exact).

However, **strict blind hostile review caught one unmistakable Serious Gap (`SG-1`) in the proof of Theorem 3 (`th:surface`, lines 411–455)** that escaped first-party review:
- As written, the boundary trajectory ($r_b(0) = r_0 = R_* - s$, $w_b(0) = v_0$, $j=0$) starts **faster than both packets** $p_+$ ($w_+(0) \approx +0.5 v_0$) and $p_-$ ($w_-(0) \approx -0.5 v_0$) from the same radius $r_0$.
- Consequently, on the claimed window $1/10 \le g_* t / v_0 \le 1/5$, $r_-(t) < r_+(t) < r_b(t)$ strictly: the boundary path is **strictly above both packets**, not between them, giving packet contribution **$0$** rather than $\lambda$ (and identically $0$ up to the turn if $\supp p_+ \subset (r_0 - s/100, r_0)$).
- **Phase B revelation:** Unblinding revealed that Codex's own diagnostic script (`verify/exact.py`, lines 58–65) encoded the **exact same backwards inequality** (`sep = 2*t*Q(49,100) - Q(1,100) > Q(2,25)`, asserting $r_b > r_+$, with comment `# A packet faster than the probe violates the ordering`), explaining why all 786 first-party rational checks passed while missing `SG-1`!
- **Not Fatal:** Theorem 3's statement itself is **TRUE** and repairable by separating the initial launch radii of the boundary point and the packets (two explicit repairs verified analytically and numerically on the $k=2$ Lane–Emden polytrope).

### Explicit Severity Counts (Blind Frozen vs. Final Unblinded)

| Severity | Definition | Blind Count (Frozen `19:39:02Z`) | Final Count (Manuscript) | Phase B Companion Diagnostic Note |
|---|---|---:|---:|---|
| **F** | Fatal error (falsifies result / unfixable) | **0** | **0** | Unchanged (`0`) |
| **SG** | Serious Gap (core proof construction/inequality false as written; theorem true via modified construction) | **1** | **1** | Confirmed & amplified by `verify/exact.py` L58–65 & `verify/AUDIT.md` L15 |
| **LRG** | Locally Repairable Gap (omitted hypothesis used by proof, locally fixable without altering construction) | **5** | **5** | Unchanged (`5`) |
| **FS** | Formal/Formula Slip (minor quantifier/conjugation/article/standalone-lemma slip) | **4** | **4** | Unchanged (`4`) |
| **ES** | Editorial/Expository Slip (suppressed constant dependence / wording imprecision) | **6** | **6** | Unchanged (`6`) |

> **Rung 7 Scope & Overclaiming Verdict:** **ZERO OVERCLAIMING.** Every artifact (`paper/main.tex`, `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`) explicitly records **"Rung 7 remains OPEN"**, flags `[nine, ten]` as provisional project drafts, marks `milestone.json` as `"unfiled": true` and `"review": {"status": "pending"}`, and accurately matches the Rung 7 quantifiers in `../angle_time/notes/CONTRACT.md`.

---

## 2. Full Result-by-Result Audit Table (All 16 Numbered Results + Auxiliary Equations)

| # | Result | Label | `main.tex` Lines | PDF Page | Blind Verdict | Final Verdict | Key Verification Notes & Findings |
|---:|---|---|---:|---:|---|---|---|
| 1 | **Theorem 1** (An isolated spectral gap) | `th:gap` | 153–198 | 2 | **LRG** | **LRG** | Proof & Fourier-gap test $\psi_L$ verified analytically + numerically (`blind_extra_checks.py`). **LRG-2**: Statement & train paragraph (L200–208) omit explicit uniform confinement ball $B_R$, fixed $Z_2$, and dependence of $c_W, C_N$ on $R$ ($\|Z_2\|_\HH \gtrsim R^{5/2}$) and $C_0$. |
| 2 | **Proposition 2** (Sharpness test for scalar identity) | `prop:kick` | 269–386 | 3 | **PASS (ES)** | **PASS (ES)** | Moment formulas $-6/(4\pi), -\rho_*$ verified to $10^{-6}$; IFT quadratic $y(a)$, interaction coords, trace $3/2$ nonresonance, Birkhoff normal form circle-mean vanishing verified to $10^{-15}$ for $k=3..7$; $\min(1/4,(1-q)/(2q+1))$ exact (`blind_sec1_2_3.py`). **ES-2** (large $K$, $\theta=0$, $q$-dependent rectangle, initial weights, $L^2_t$ domain). |
| 3 | **Theorem 3** (Surface crossing) | `th:surface` | 400–473 | 5 | **SG** | **SG** | **SG-1**: Lines 411–420 & 448–455 fail as written — $w_b(0)=v_0 > w_+(0) \approx 0.5 v_0 > w_-(0) \approx -0.5 v_0$ from same radius $r_0$ forces $r_-(t) < r_+(t) < r_b(t)$ on $[1/10, 1/5]$ ($\min(r_b-r_{+,\max})/s = +0.0886 > 0$ on $k=2$ polytrope), giving packet contribution $0$ (and $\equiv 0$ up to turn if $\supp p_+ \subset \{r<r_0\}$). Theorem TRUE via two verified repairs (shift $p_\pm$ to $R_*-s/4, w_\pm \approx \pm v_0/4$, or shift $r_b(0)$ to $R_*-2s$). **ES-3** ($O_s(\lambda)$, $k>1$). Phase B confirms `verify/exact.py` L58–65 has the same inverted inequality. |
| 4 | **Theorem 4** (Spatial location of time weight) | `th:weights` | 536–616 | 7 | **PASS (ES)** | **PASS (ES)** | Both (i) ($\mu \in (2/3, 1], \gamma=5/3, p=3/4$, small-scale $4/(6-\mu) > 3/4$) and (ii) (Taylor \eqref{eq:taylor}, $s_0=b^{1/(m+2)}$, $p=(m+1)/(m+2)$, $\gamma=1+2/(m+1)$, $m=1$ no-log trace) verified analytically & symbolically (`blind_sec4_5_6.py`). **ES-4** (`slightly enlarged box`, `finitely many shifted mass terms`, non-integer $S$, implicit $Y$/$b=0$). |
| 5 | **Theorem 5** (A moving lower radius) | `th:rim` | 630–682 | 8 | **PASS (ES)** | **PASS (ES)** | Exact $s^{-2/5}W_{ik}^{-3/5}$ cancellation, $s_i^{5/2}$ & $s_i^2$ sums, $\inf(\beta+2q/3)=2$, and $(1+t)^{-17/6}$ comparison verified (`blind_sec4_5_6.py`). **ES-5** ($\tau$-dependence in statement, fixed-$r$ log factor $\Lambda_i^{\beta+\zeta}$). |
| 6 | **Theorem 6** (Confinement with frozen observation) | `th:frozen` | 710–784 | 9 | **LRG** | **LRG** | Fubini/strip removal, Gronwall, Taylor exponents $p=(2m-1)/(m+3/2) \in [10/9,2)$, $\gamma=4/(2m-1)$, and unweighted \eqref{eq:normtest} verified. **LRG-3**: Statement omits `"for sufficiently small launches"` needed for $O_{L,n}(\delta^{2/3})$ strips, $a-C_n\delta$, $\delta^p$, $u \le R_L/4$, and $b_i \le 1$. |
| 7 | **Proposition 7** (One short visit) | `prop:focus` | 812–913 | 11 | **PASS (ES)** | **PASS (ES)** | Canonical map $\Psi_\alpha$, $j$-slice preservation, first variation \eqref{eq:firstvar}, outward current, $\|U_{p_t}\|_\HH^2 \le M_p \int |p_t|/r\,dz$, $L^2$ Gronwall, smoothing error, free-translation limit, and $p > 2/3, 3/4$ obstructions all verified (`blind_sec4_5_6.py`). **ES-5** ($n$-dependence, $K_{\rm sm}*U_{b-f_*}'$). |
| 8 | **Theorem 8** (Square cost through $\eps^{-1/2}$) | `th:wave` | 923–939, 1236–1294 | 12 | **PASS (ES)** | **PASS (ES)** | Bootstrap, exact retarded identity \eqref{eq:ret} signs & $4\pi$, paired bound \eqref{eq:paired} ($\eps^2 T^3$), causal filter $(L_n D)(t-n)$, and $\eps T^2$ ratio verified (conditional on declared `[ten]` inputs, all cross-checked in Phase B). **ES-6** (filter-dependence of constants in Sec. 5 intro). |
| 9 | **Lemma 9** (Support estimate & plateau buffer) | `lem:buffer` | 1054–1089 | 14 | **FS** | **FS** | Proof (unconditional $G_s+B_s \le C\eps(1+s)$, $|A'(r)| \le Cr^{-1/2}G_s$, residence, backward plateau invariance) sound. **FS-3**: Standalone statement omits `"and \eps>0 sufficiently small (depending on n)"` alongside small $c_0$ (supplied by Theorem 8). |
| 10 | **Lemma 10** (Projection with integrable circular weight) | `lem:project` | 1092–1136 | 14 | **PASS** | **PASS** | Eq. \eqref{eq:third} verified analytically & numerically across $h_0\to 0, l\to 0, E\to u_0$ (max ratio `0.4545`, `blind_extra_checks.py`); exact $(c-a)$ Jacobian cancellation for $h_0^{-1/3}\in L^3$; convex primitive & $(3,3,3)$ Hölder exact. |
| 11 | **Lemma 11** (Velocity estimate on resonant strips) | `lem:fiber` | 1143–1233 | 15 | **PASS (ES)** | **PASS (ES)** | Regularity of $V(\alpha,z)$, chain rule \eqref{eq:chain}, lag bound \eqref{eq:lag}, uniform small-$r$ strip bound \eqref{eq:strip} (verified numerically down to $r=10^{-3}$, `blind_extra_checks.py`), and dyadic sum verified. **ES-6** (`L \ge 1` $\to$ `L \ge \epsilon_2^{-1}` at L1219). |
| 12 | **Lemma 12** (Cancellation about the circle) | `lem:weak` | 1344–1394 | 18 | **PASS** | **PASS** | Eq. \eqref{eq:accel} ($\Pi_Q\dot w=0$ verified to $10^{-14}$), $O(\ell^2)$ expansion, AM–GM $I \le C\ell^2$, $O(h^4)$ bound, and arbitrary interval indicator form all verified (`blind_sec4_5_6.py`). |
| 13 | **Lemma 13** (Compact part of weak exit) | `lem:compact` | 1413–1474 | 19 | **PASS** | **PASS** | Exact $-4\pi$ formula derived via Poisson bracket/Divergence theorem & verified to $10^{-15}$ numerically (`blind_sec4_5_6.py`); $1/2$-Hölder density, $r_i\to r>0$, $r_i\to 0$ evenness & zero-crossing deletion, and $\frac{3}{4}\|Z\|_\HH^2$ contradiction verified. |
| 14 | **Theorem 14** (Weak contact and length bound) | `th:weak` | 1477–1518 | 19 | **PASS** | **PASS** | Weak-* annihilation, strict quadratic contact $F_\sigma$-measurability & DCT, indicator length bound \eqref{eq:length}, and spatial $\xi<4$ test verified (conditional on harmonic transfer). |
| 15 | **Corollary 15** (One persistent core) | `cor:core` | 1551–1586 | 20 | **PASS** | **PASS** | Baire residual persistence, $\|\mathcal T\|\le\kappa<1$, orbitwise covariance cone-preservation sign verified analytically & numerically (`blind_sec4_5_6.py`), Neumann series, and stationary virial energy $-\|P\|_\HH^2/4$ verified. |
| 16 | **Corollary 16** (Arc test without norm differentiability) | `cor:arc` | 1589–1613 | 21 | **FS (ES)** | **FS (ES)** | Countable dense $L^1$ scalar derivative proof sound. **FS-4**: L1599 definite article `"the limiting law"` $\to$ `"a weak-* limiting law"`. **ES-6**: `"embedded field arc ... is constant"` wording. |

### Non-Theorem Labeled Equations & Sections

| Item | Location | Verdict | Summary |
|---|---|---:|---|
| Eq. `(1.2)` `eq:norm` | L85–92 | **LRG-1 + FS-1** | $4\pi$ normalization **exact** (verified to $4.6\times 10^{-8}$); omits definition of $\HH$, inner product, and $D(\infty)=0$ (**LRG-1**); omits complex conjugate bar on $D$ (**FS-1**). |
| Sec. 2.1 (`eq:current`, two-band remark, defect ineq.) | L211–267 | **LRG-5 + ES-1** | Formulas & signs exact; minor hypothesis omissions (`\phi \in C^1` supported in regular chart, $w g_k \ge 0$ & $A'\not\equiv 0$ in two-band remark, $f_{\rm in}=f(t_1)$ in defect ineq. [**LRG-5**]; $\eta$-dependence of $C_V$ in `(2.5)` [**ES-1**]). |
| Eq. `(4.13)` `eq:vol` | L791–804 | **LRG-4** | Proof sound; omits small-launch condition ($C_n\delta \le a/2$), $\mathcal A \subset \supp f(0)$, and $n$-dependence of $C_a$. |
| Eq. `(5.4)` `eq:bands` | L1001–1003 | **FS-2** | Inverted quantifier order (`"Take c_1 small enough that \partial_c\Omega|_a is bounded away from zero..."` — shrinking $c_1$ approaches harmonic core; actual order fixes $c_1$ from pure star, then $B_1$, then $\eta$ small). |
| Section 7 Table (Row 5) | L1639 | **ES-6** | Clarify `"Squared cost"` for `Wave cost` ($\eps^{3/2}$) to contrast with Row 1 (`Root error`). |

---

## 3. Detailed Technical Record of Serious Gap `SG-1` (Theorem 3) & Verified Repairs

1. **Exact Failure in `paper/main.tex` (L411–420, L448–455):**
   - Launch data: boundary point at $r_b(0) = r_0 = R_* - s$, $w_b(0) = v_0 = \sqrt{2(e_c - U_*(r_0))}$, $j=0$; packets $p_+$ in $|r - r_0| < s/100$, $|w/v_0 - 1/2| < 1/100$, $|v_{\rm tan}| < v_0/100$, and $p_-(x,v) = p_+(x,-v)$.
   - Since $w_b(0) = v_0 > 0.51 v_0 \ge w_+(0) > 0 > -0.49 v_0 \ge w_-(0)$, both speed differences $w_b(0) - w_+(0) \ge +0.49 v_0$ and $w_b(0) - w_-(0) \ge +1.49 v_0$ are **positive**.
   - On $1/10 \le g_* t / v_0 \le 1/5$, $r_b(t) - r_+(t) \ge (-0.01 + 0.098 - o(1))s = +0.088 s - o(s) > 0$, so $r_-(t) < r_+(t) < r_b(t)$ strictly.
   - Because the packet contribution to $m_* - m$ at radius $r$ is $\lambda \int (\mathbf{1}_{r_-(t) \le r} - \mathbf{1}_{r_+(t) \le r}) p_+(z)\,dz$, having $r_-(t) < r_+(t) < r_b(t)$ gives $\lambda(1 - 1) = \mathbf{0}$, **not** $\lambda$.
   - For any admissible $p_+$ supported in $(r_0 - s/100, r_0)$, $r_-(t) \le r_+(t) < r_b(t)$ for **all** $t \in [0, 3v_0/(2g_*)]$, giving identically $0$ packet energy gain up to apocenter.
   - Numerical confirmation (`scripts/blind_sec1_2_3.py`, Lane–Emden $k=2$, $R_*=9.535805$, $M=1.890557$, $s=10^{-3}R_*$):
     - On $\tau = g_* t / v_0 \in [0.1, 0.2]$: $\min(r_b - r_{+,\max})/s = +0.088614 > 0$.
     - For $\supp p_+ \subset (r_0 - s/100, r_0)$: $\min_{t \in [0, 3v_0/(2g_*)]}(r_b - r_+)/s = +1.0\times 10^{-4} > 0$.
2. **Two Verified Repairs (Proving Theorem 3 Is True, Not Fatal):**
   - **Repair A (shift packets outward):** Keep $r_b(0) = R_* - s, w_b(0) = v_0, j=0$; place $p_\pm$ at $r_1 = R_* - s/4$ with $|r - r_1| < s/100$, $|w/v_0 \mp 1/4| < 1/100$, $|v_{\rm tan}| < v_0/100$. Verified on $k=2$ polytrope (`scripts/blind_sec1_2_3.py`): energy margin $(e_c - \max E_*)/(g_* s) = 0.1724 > 0$; on $\tau \in [0.35, 0.45]$, $\min(r_{+,\min} - r_b)/s = +0.0553 > 0$, $\min(r_b - r_{-,\max})/s = +0.1096 > 0$, $\min(w_b/v_0) = +0.5494 > 0.5$, and $\Delta E_* / (\lambda s / R_*^2) = +0.2407 > 0$.
   - **Repair B (shift boundary point deeper):** Keep $p_\pm$ at $r_0 = R_* - s, w_\pm \approx \pm v_0/2$; start the boundary point at $r_b(0) = R_* - 2s, w_b(0) = \sqrt{2(e_c - U_*(R_*-2s))} \sim 2\sqrt{g_* s}, j=0$; then $r_-(t) < r_b(t) < r_+(t)$ strictly on $t \in [0.45\sqrt{s/g_*}, 0.65\sqrt{s/g_*}]$ with $w_b \ge 1.35\sqrt{g_* s} > 0$.

---

## 4. Blind-vs-Unblinded Diff (Phase A vs. Phase B)

| Dimension | Phase A (Strictly Blind, Frozen `19:39:02Z`) | Phase B (Unblinded) | Diff / Impact |
|---|---|---|---|
| **Manuscript counts (`F/SG/LRG/FS/ES`)** | `0 / 1 / 5 / 4 / 6` | `0 / 1 / 5 / 4 / 6` | **ZERO change** — every blind finding stood intact under unblinding; no missed fatal/serious issues emerged from metadata or predecessor files. |
| **Theorem 3 (`SG-1`)** | Caught independently by lead auditor + Sec. 1–3 subagent + `blind_sec1_2_3.py`. | `verify/exact.py` L58–65 tested `sep = 2*t*Q(49,100) - Q(1,100) > Q(2,25)` with comment `# A packet faster than the probe violates the ordering`; `verify/AUDIT.md` L15 claimed `"The packet ordering holds before the turn"`. | **Confirmed root cause of author blind spot:** the self-check script encoded the exact same inverted ordering assumption and rejected the correct direction as its planted control. |
| **Predecessor citations (`[nine]`, `[ten]`)** | Treated as declared provisional inputs. | Cross-checked all 25 unique `\cite` entries against mirrored read-only Shot 9 & Shot 10A `paper/main.tex` (`scripts/phase_b_crossref_check.py`). | **100% match:** Every cited Theorem, Proposition, Lemma, Corollary, and Equation number (`(1.3),(5.4),(7.2),(7.4),(7.7),(7.9),(8.5)`) exists at the exact cited number and label. |
| **Reproducibility & Controls** | Not opened in Phase A. | Executed `sh verify/reproduce.sh --with-inputs` in isolated `replay/` mirror + independent 3-pass `pdflatex` build + `cmp` vs original target PDF. | **100% PASS:** All 14 `PACKAGE.sha256` & 8 `INPUTS.sha256` OK; `check.py --package` PASS; 786 rational + 75 numerical checks & controls byte-identical to archived logs; 0 TeX warnings; 22 pages, 16 results, 49 eqs; byte-identical PDF (`cmp` exit 0, SHA-256 `85a472035cfda2e6eadab3ae6f04ee6d4265334629e26e301efd0d0e4c0526bd`). |
| **Rung 7 overclaiming** | Verified zero overclaiming in `paper/main.tex`. | Checked `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, `../angle_time/notes/CONTRACT.md`. | **ZERO overclaiming** across all package documents; `milestone.json` cleanly unfiled & pending. |

---

## 5. UTC Timeline

Recorded automatically in `logs/UTC_TIMELINE.log`:

| UTC Timestamp | Milestone |
|---|---|
| `2026-12-20T19:09:35Z` | Audit directory initialized; pinned `hashes/START_SHA256.txt` and `hashes/START_STAT.txt` (15 target files). |
| `2026-12-20T19:09:48Z` | **PHASE A START** (strictly blind): confirmed `paper/main.tex` sole `.tex` file; read all 1,670 lines; launched 3 parallel blind hostile auditing subagents. |
| `2026-12-20T19:25:10Z` | Ran blind single-threaded Python scripts `blind_sec1_2_3.py` & `blind_sec4_5_6.py` (1st run revealed $O(r^4)/r^3$ BNF extraction contamination & trapezoid precision; upgraded to exact 2D truncated polynomial ring + 40-node Gauss–Legendre). |
| `2026-12-20T19:25:46Z` | Re-ran `blind_sec1_2_3.py` & `blind_sec4_5_6.py`: both exit `0` (verified $4\pi$, BNF circle mean $10^{-15}$, Lemma 13 $-4\pi$ to $10^{-15}$, and Theorem 3 `SG-1` + repair). |
| `2026-12-20T19:27:10Z` | Ran `blind_extra_checks.py` (after `fftshift` fix): exit `0` (verified Theorem 1 spectral gap test, Lemma 10 uniform degenerate ratio `0.4545`, Lemma 11 uniform small-$r$ strip measure to $r=10^{-3}$). |
| `2026-12-20T19:28:18Z` | Received blind audit report from Sec. 4 subagent. |
| `2026-12-20T19:35:56Z` | Received blind audit report from Sec. 5–7 subagent. |
| `2026-12-20T19:37:18Z` | Received blind audit report from Sec. 1–3 subagent (independently confirming `SG-1` in Theorem 3). |
| `2026-12-20T19:39:02Z` | **PHASE A BLIND FREEZE**: Wrote `blind/BLIND_VERDICTS.md` and pinned `hashes/BLIND_FREEZE_SHA256.txt`. |
| `2026-12-20T19:39:12Z` | **PHASE B UNBLIND START**: Opened `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/*`, `PACKAGE.sha256`. |
| `2026-12-20T19:39:58Z` | Copied target + 8 read-only sibling inputs into isolated `replay/` mirror and launched `sh verify/reproduce.sh --with-inputs`. |
| `2026-12-20T19:40:03Z` | Isolated `reproduce.sh --with-inputs` completed (`rc=0`, all hashes/controls/0-warning 22p PDF `cmp` passed). |
| `2026-12-20T19:40:24Z` | Completed predecessor cross-ref check (`phase_b_crossref_check.py`) and 3rd independent 3-pass `pdflatex` build + direct `cmp` vs original target PDF (`rc=0`). |
| `2026-12-20T19:40:53Z` | Pinned `hashes/END_SHA256.txt` and `hashes/END_STAT.txt`; verified `cmp` exit `0` against START. |

---

## 6. Hash Invariance & Blind-Freeze Cryptographic Proof

### Blind Freeze Digest (`hashes/BLIND_FREEZE_SHA256.txt`, pinned `2026-12-20T19:39:02Z` — 10s BEFORE Phase B Unblinding)
```text
1e6ec39c283de657ab88dfb6c7be18bcf4fce8bd8a0b6e7b86b434c437fb2190  blind/BLIND_VERDICTS.md
cdc6fa05919729fdc3c642505100402c937999f5978f57aeecf5d5d931b812c0  scripts/blind_sec1_2_3.py
e2b389b464aeda8024ac531ad6ad80d376be2364dfbd27d499e4335c63d13f28  scripts/blind_sec4_5_6.py
d4c18a141291bab6df3dc2287424b30f537b5f65fd273fd01182f33602db1c19  scripts/blind_extra_checks.py
1ed3ac621b21fce2aafa1354ae0b875af2585dece9cf862d73510f3004e981cc  logs/blind_sec1_2_3.log
2445e779eeb321f3235447130c5b48de0562e685a464d199bd7d9e653de35aab  logs/blind_sec4_5_6.log
b6effd4c4f77335a9203676210ffb0f28a09ca3257ea1237ee1552c71fd7e290  logs/blind_extra_checks.log
```

### Target Package START vs. END Invariance Proof (All 15 Files in `recurrence/frontier_c_zero_lowband_and_binding/`)
- `hashes/START_SHA256.txt` SHA-256: `a963914b7db15b233dfb62e72cb0fb95c6bf7e92ecc0b3a467bdde18573072e4`
- `hashes/END_SHA256.txt`   SHA-256: `a963914b7db15b233dfb62e72cb0fb95c6bf7e92ecc0b3a467bdde18573072e4`
- `cmp hashes/START_SHA256.txt hashes/END_SHA256.txt`: **exit `0` (100% byte-identical)**
- `hashes/START_STAT.txt`   SHA-256: `443a5c0f6e0bf26bffd2f631e44ca58baf704172b7a47a983f8c8f4b4f350737`
- `hashes/END_STAT.txt`     SHA-256: `443a5c0f6e0bf26bffd2f631e44ca58baf704172b7a47a983f8c8f4b4f350737`
- `cmp hashes/START_STAT.txt hashes/END_STAT.txt`: **exit `0` (100% identical mode, byte size, UTC mtime, and path across all 15 files)**

### Archived vs. Replayed PDF Proof
- Target `paper/main.pdf`: `85a472035cfda2e6eadab3ae6f04ee6d4265334629e26e301efd0d0e4c0526bd`
- Isolated `reproduce.sh --with-inputs` builds `one` & `two`: `cmp` exit `0` against `paper/main.pdf` and each other.
- Independent 3-pass build `replay/indep_pdf/main.pdf`: `85a472035cfda2e6eadab3ae6f04ee6d4265334629e26e301efd0d0e4c0526bd` (`cmp` exit `0` against original read-only target `paper/main.pdf`).
