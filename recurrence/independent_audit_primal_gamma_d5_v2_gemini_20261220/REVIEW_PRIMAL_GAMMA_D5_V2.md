# Independent Hostile Closure Audit Report — `frontier_c_primal_gamma_and_d5_cert_v2`

- **Audit Verdict:** **PASS — SPOTLESS `0 F / 0 SG / 0 LRG / 0 FS` (FLAGSHIP RELEASE READY)**
- **Auditor:** Independent Third Model Family (Gemini, high-effort reasoning) auditing Codex revision `v2`
- **Target Package:** `/Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_primal_gamma_and_d5_cert_v2/`
- **Audit Workspace (Isolated):** `/Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_primal_gamma_d5_v2_gemini_20261220/`
- **Audit Date (UTC):** `2026-12-20` (`06:08:25Z` – `14:32:09Z`)
- **Theorem 1 Certified Physical Results (Unconditional on Stated Premises, $1 < k \le 1 + 10^{-14}$):**
  - $\operatorname{Re}(A_2 V, V)_X \ge 0.22\,\|V\|_X^2$ for all $V \in X$
  - $\|W_{\rm u} - W_{\rm app}\|_X < 0.300 < 0.350$ (margin $> 0.050$)
  - Physical radiation coefficient $G \in [0.1085302,\, 0.3378723] > 0 \implies \Gamma(h) = \lambda G / (2\lambda^2) > 0$
  - Physical fifth-order coefficient $D_5 \in [-0.0008846904,\, -0.0000099602] < 0$
  - **Rung 7 Scope:** Explicitly **OPEN** throughout paper, `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md` — **zero overclaiming**.

---

## 1. Explicit Severity Counts (Blind vs. Final)

| Severity | Phase A (Strictly Blind) | Phase B (Final Unblinded) | Interpretation |
|---|---:|---:|---|
| **F** (Fatal) | **0** | **0** | Zero fatal mathematical, logical, or computational flaws. |
| **SG** (Serious Gap) | **0** | **0** | Zero serious gaps in analytic proof or certified computation. |
| **LRG** (Load-Bearing Rigor Gap) | **0** | **0** | All 8/8 v1 LRGs genuinely fixed; zero new LRGs introduced. |
| **FS** (Formalization / Technical Slip) | **0** | **0** | All 10/10 v1 FS genuinely fixed; zero new FS introduced. |
| **ES** (Exposition / Benign Hygiene Note) | **1** | **5** | 1 blind exposition note (`ES-B1`, confirmed inherited from v8 §12.1) + 4 benign C hygiene notes (`ES-C1`..`ES-C4`); zero impact on soundness or certification. |

**Blind Freeze Integrity:** Phase A read **only** `paper/main.tex` (1,472 lines) and ran `blind/verify_blind_math.py` (`50 PASS / 0 FAIL`, including exact rational `Fraction` verification of the Chebyshev–beta moment recurrence and 3 negative controls). `blind/BLIND_VERDICTS.md` was frozen and hashed into `hashes/BLIND_FREEZE_SHA256.txt` at `2026-12-20T06:30:48Z` **before** opening any file outside `paper/main.tex`:

```text
186246efa1aac697cd61680bfff0dae4b08ebd28a5a029a232167421d69ec63a  blind/BLIND_VERDICTS.md
f3432e87ebd5d3c23965a96eb4d09ca9b01ee217b5ae3c202dc87e9cecaf0294  blind/verify_blind_math.py
2466f4ac5fd2dfcb9c7e3b65eb8eb8c00cd7d56f3c7ff9eda9eda3138da3051f  blind/verify_blind_math.log
```

---

## 2. v1-to-v2 Closure Verification Tables (`LRG-1..LRG-8`, `FS-1..FS-10`, `ES-1..ES-17`)

Every single one of the **35 findings** (**8 LRGs + 10 FS + 17 ES**) from Gemini's v1 audit (`independent_audit_primal_gamma_d5_gemini_20261219/REVIEW_PRIMAL_GAMMA_D5.md`) was independently audited against v2's TeX, native C FLINT/Arb code, exact Python checkers, and mutation controls. **35 / 35 are genuinely closed with 0 missed, 0 partial fixes, and 0 regressions.**

### 2.1 Load-Bearing Rigor Gaps (`LRG-1` .. `LRG-8`) — **8 / 8 CLOSED**

| ID | v1 Audit Defect | v2 Status | Exact v2 Evidence & Independent Verification |
|---|---|---|---|
| **LRG-1** | Sec 6.1 omitted $n \ge 2$ higher sine harmonics in the imaginary residue of $\sigma V / (\tilde d - i0)$ at $\tilde d = 0$. | **CLOSED** | `paper/main.tex:898-912` splits $\sigma V = L_1(V)\sin\theta + P_{\ge 2}(\sigma V)$; at $x=0$, $(-D^2-\lambda^2)(\sigma V)=\sigma D_r$ gives $\|(-D^2-\lambda^2)^{-1}P_{\ge 2}\|=(3\lambda^2)^{-1}=0.95664<.957$, yielding $n\ge 2$ residue $2.3598\cdot 10^{-7}<2.36\cdot 10^{-7}$ and combined $3.8952\cdot 10^{-5}<3.896\cdot 10^{-5}<.00004$. Verified over $\mathbb{Q}$ in `verify/transfers.py:50-58` and mutation-tested in `verify/native.py:148` (`2.36e-7 -> 2.35e-7`, rejected exit 2). |
| **LRG-2** | Sec 6.1 & `jets.h` relied on a pure Markov bound for $|Q_s|\le 150$ on degree-18 $W'/r$ from `< 6` ($0.1364\times 18^2\times 6 = 265.17 > 150$). | **CLOSED** | `paper/main.tex:813-820` uses the direct sum $|Q_s| \le X'(0)\sum_{j=1}^{18} j^2 |c_j| < 1.873 < 150$. `native/jets.h:68-78` computes `dx = 2(L_*+30)/(30 L_*)` and `rate = sum_{i=1}^{18} i^2 |c_i|` for both components, checking `CHECK(arb_lt(bound, d("150")))` and `lt(bound, "1.873")`. Independent $\mathbb{Q}$ check (`scripts/verify_phase_b_extras.py`): `1.8721512235` and `1.7384337103`. Mutation-tested in `verify/native.py:128` (`150 -> 1.87`, rejected exit 2). |
| **LRG-3** | Sec 5 & `thresholds.h` lacked a proved/C-checked pointwise bound $|H_0'|\le .545$ on the deleted core $|x|<10^{-16}$. | **CLOSED** | Double-certified: (i) `paper/main.tex:556-558` derives $|H_0'|\le |h'|+|V_0'|<.49+.055=.545$; (ii) `paper/main.tex:411-418,558-560` proves half-angle trigonometric Bernstein factor $1.0806 < 1.1$ at 1,260 roots; `native/residual.h:72` records `note(28, root(s)*p.h)` across all 1,260 roots on every box; `native/thresholds.h:57` asserts `CHECK(arb_lt(times(d("1.1"), mx[28]), d(".545")))`. Mutation-tested in `verify/native.py:126` (`.545 -> .1`, rejected exit 2). |
| **LRG-4** | Sec 5 dropped a factor of 3 in $\int_{-\T/2}^{\T/2} 3 e^{|t|/3}\,dt = 18(e^{\T/6}-1)$ (`165` vs `488`), breaking `.0011`/`.00034` under loose $\|DS_{V_0}\|_w < 8.5\cdot 10^{-7}$. | **CLOSED** | `paper/main.tex:491-505` tightens $\|DS_{V_0}\|_w < 6.1058\cdot 10^{-7} < 6.11\cdot 10^{-7}$ using $|a_t-1|<1.687\cdot 10^{-7}$ and quadrature $\epsilon\sqrt{107^2+\beta(102)^2}<1.835\cdot 10^{-7}$. `paper/main.tex:506-517` restores $18(e^{20.01/6}-1)=487.41<488$, giving numerator $488\sqrt{2.501}(1.70\cdot 10^{-7})+330(6.11\cdot 10^{-7}) = 0.000332828 < 0.00033283$, hence $<.000979<.0011$ globally and $<.000333<.00034$ on row 4. Same `488` and strip `95 > 18(e^{11/6}-1)` propagated at `paper/main.tex:540-548`. Checked over $\mathbb{Q}$ in `verify/transfers.py:26-47` and mutation-tested in `verify/native.py:147` (`488 -> 165`, rejected exit 2). |
| **LRG-5** | `native/proj.h:33` guarded Clenshaw midpoint `absb(t)` instead of full ball `absb(x)`. | **CLOSED** | `native/proj.h:35-36` executes `B v = positive_part(minus(absb(x), one)); CHECK(arb_lt(v, d("1e-17")));` using full-ball `absb(x)`. Documented at `paper/main.tex:1132`. Mutation-tested with midpoint `1` + radius `1e-4` in `verify/native.py:84,129-130` (rejected exit 2). |
| **LRG-6** | `native/thresholds.h` branched non-conservatively on `arb_is_positive(x)` / `arb_gt(y, d(".2339"))`, risking dropped positive parts on straddling intervals. | **CLOSED** | `native/thresholds.h:4-16` introduces `tail_bin()` (omits ONLY on `arb_is_nonpositive(x)`, otherwise adds `root(positive_part(x))*weight`) and `tail_excess()` (omits ONLY on `arb_le(y, d(".2339"))`, otherwise checks `s < 12` and adds `4.704*root(positive_part(y-.2339))/(1-.0244*s)`). Documented at `paper/main.tex:249-250`. Both straddling cases explicitly tested and mutated in `verify/native.py:86-90,131-133` (both rejected exit 2). |
| **LRG-7** | Sec 4 43,880-cell `+10^{-12}` rational support grid and `curve.h` level bounds were not executed in code. | **CLOSED** | `verify/support.py:14-101` performs exact `Fraction` monomial expansion of `native/curve.h` ($F, F', F''$, divided differences on $[0,3.7]$ and $|l|\le 6$) and exact integer cross-multiplication over all 43,880 cells with `+10^{-12}` across all 7 boxes + `.22`, `.25`, and bootstrap `.21` (438,800 exact comparisons). Wired into `verify/reproduce.sh:33`; 3 grid mutations in `verify/native.py:144-146` (all rejected exit 2). |
| **LRG-8** | `native/proj.h` omitted runtime v8 collar checks on actual `dct()` midpoints `Yc, Qc, Dc`. | **CLOSED** | `native/proj.h:44-71` adds `collar_check()`, executed unconditionally inside `profiles()` (`proj.h:81`, called at `main.c:21`): verifies `SM > end`, `SM - edge < 4e-7`, `end - edge < 2.2e-8`, `|Yc(s_e)| < 1.1e-10`, second $s$-derivatives $< 10$ on $[0, S_*]$, and slopes at BOTH $s_e$ and $S_*$ within `(1e-8, 1e-8, 1e-6)` of `(-q_c(s_e)/2, -3q_c(s_e)/(2s_e), 0)`. Three collar perturbations (`Yc`, `Qc`, `Dc`) mutation-tested in `verify/native.py:134-139` (all rejected exit 2). |

### 2.2 Formalization / Technical Slips (`FS-1` .. `FS-10`) — **10 / 10 CLOSED**

| ID | v1 Audit Slip | v2 Status | Exact v2 Evidence |
|---|---|---|---|
| **FS-1** | Collar upper endpoint $(r_e+2\cdot 10^{-9})^2 > L_*$ pushes $2s/L_*-1$ above $1$ by $7.39\cdot 10^{-10}$. | **CLOSED** | `native/assemble.h:52` asserts `r_0^2 < L_*`; `paper/main.tex:305-315,454,1164-1168` quantifies the $7.4\cdot 10^{-10}$ collar excess and $1.81\cdot 10^{-8}$ excess through $S_*$ (ellipse $1.001$, `jets.h:66` `< 5`, and $|T_j'|<2j^2$ for `cheb84`). |
| **FS-2** | Notational collision of $m_s$ (slice density vs $\partial_s m = t$) and undefined $L_\mu$. | **CLOSED** | `paper/main.tex:129-133` defines $d\mu = L_\mu\,dA\,dB_o$, renames slice density to $m_{\rm sl}=2\gamma/(\pi^2 a)$, and reserves $m_s$ strictly for $\partial_s m = t$. |
| **FS-3** | Implicit mode-count vs max-degree convention for $N, N_u, N_l$. | **CLOSED** | `paper/main.tex:333-335,633` states $N, N_u, N_l$ count modes from the constant (max degrees $N-1, N_u-1, N_l-1$; "26 momentum modes end at degree 25"). |
| **FS-4** | Unstated 4-step bootstrap giving $l\le 2.8, s<12$ on $|d|\le .014$. | **CLOSED** | `paper/main.tex:668-673` writes the explicit chain $l\le 3.7 \Rightarrow u>.21 \Rightarrow l<3 \Rightarrow u>.22 \Rightarrow l<2.8, s<12$, backed by `verify/support.py:41,70`. |
| **FS-5** | Newton prose omitted $|e_N|<10^{-6}$ residual guard for $|\kappa T_{\rm ball}|<6$. | **CLOSED** | `paper/main.tex:1027-1033` explicitly cites `speed.h:47` (`|\kappa T_0|<5.9`, `|e_N|<10^{-6}`) and `domains.h` (`s<12.49`), giving $|\kappa T|<5.900075<6$ and contraction $<1/3$. |
| **FS-6** | Invariant Markov $l$-degree for $R_{o,c}$ typo `40^2/1.85` instead of `57^2/1.85`. | **CLOSED** | `paper/main.tex:955-959` corrects to `57^2/1.85` with explicit degree counts $19+19+19=57$ and $23+1+23=47$. |
| **FS-7** | `balls.h:31`, `arc/balls.h:31`, and `proj.h:23` omitted `arb_is_finite(x)` checks. | **CLOSED** | `CHECK(arb_is_finite(x))` added in `native/balls.h:31-32`, `native/arc/balls.h:31-32`, and `native/proj.h:23`. |
| **FS-8** | `speed.h` missing `_Static_assert` for arithmetic right shift in `prod60`. | **CLOSED** | `native/speed.h:96-97` adds `_Static_assert` for both `long` (`-1L>>1 == -1`) and `__int128` (`(Wide)-1>>60 == -1`). |
| **FS-9** | Box 6 (`k==6`) upper integration cutoff used `y > 1` instead of $y_0(0)$. | **CLOSED** | `native/assemble.h:60-70` sets `upper_energy = k==6 ? dep(zero) : u2`, checks `|upper_energy-1|<1.2e-14`, `|econ|<1+10^{-11}`, `arb_le(y, upper_energy)`; `native/speed.h:126-131` uses `upper_energy` + straddle guard `CHECK(arb_le(y, d(".25")))`. |
| **FS-10** | `speed.h:230` `boundary()` omitted immediate `CHECK(used < CAP)` after `used += N-1`. | **CLOSED** | `native/speed.h:231` now executes `B dvec=slot(); used+=N-1; CHECK(used<CAP);`. |

### 2.3 Editorial Slips (`ES-1` .. `ES-17`) — **17 / 17 CLOSED**

All 17 v1 editorial items (`ES-1` through `ES-17`) were independently verified closed:
- `ES-1` (Thm 1 quantifiers & pre-definitions: `main.tex:48-75`), `ES-2` ($\mathbb{C}$-linearity wording: `main.tex:169-172`), `ES-3` ($F$ monomial signs & v1/v8 attribution: `main.tex:233-236,247`), `ES-4` (`1260` roots for $H, H_s$: `main.tex:411-418`), `ES-5` ($S=12$ on strip: `main.tex:546-548`), `ES-6` ($|x|>.1$ at $u=.35$: `main.tex:547-548`), `ES-7` ($n\ne+1$ in deleted core $<3\cdot 10^{-12}$: `main.tex:600-604`), `ES-8` ($B_o>4, A<5$ proofs: `main.tex:832-839`), `ES-9` (uniform $D_*>.58$: `main.tex:920-924`), `ES-10` ($m_{\rm tot}$ factor $20$: `main.tex:876-880`), `ES-11` (`12.21` & `2.61e-14` headroom: `main.tex:1081,1142`), `ES-12` ($t_s = -(q+\rho)/2$ identity: `main.tex:807-809`), `ES-13` (redundant condition removed: `domains.h:57`), `ES-14` (`arc/sign.c:392` & `caps.log:23` summary string aligned), `ES-15` (dead macros/vars pruned across `profile.h, proj.h, pencil.h, balls.h, disks.h`), `ES-16` (explicit proofs of $w/w_0$, $\|DS_h\|_w<2$, and 6 fixed-$(a,\psi)$ derivatives: `main.tex:111-115,494-496,581-590`), `ES-17` (unit-input `$<3.3\cdot 10^{-9}$` separated from `$8\cdot 10^{-9}$`: `main.tex:209-211`).

---

## 3. Complete Native C FLINT/Arb & Verification Code Audit Table

Every single line of all **18 C/header files**, **4 data files**, and **5 verification scripts** was read and audited:

| File | Lines | Verdict | Verified Key Properties |
|---|---:|---|---|
| `native/balls.h` | 57 | **PASS** | Zero `<math.h>` / zero float; `_Static_assert(sizeof(long)==8)`; `CHECK` aborts exit 2; `used < CAP`; `!arb_contains_zero` on div; `arb_is_nonnegative` on sqrt; `arb_is_finite` in `upper`/`lower` (`FS-7`); `flint_get_num_threads()==1`. |
| `native/curve.h` | 5 | **PASS** | 12 exact decimal strings for $F(l)$; parsed and exact-checked by `verify/support.py`. |
| `native/profile.h` | 50 | **PASS** | Exact Lane-Emden $n=5/2$ order-114 Taylor recurrence; Cauchy error $2^{-107}$ justified by `safe()` on $|z-r|\le 2L$ for comparison & actual profiles. |
| `native/disks.h` | 59 | **PASS** | 62 Taylor disks to $r_e$; `CHECK(nbg==62 && 0<y_1(r_e)<1e-10)`; `depth()` enforces non-straddling panel inclusion; full-ball Clenshaw `cheb()`; $\beta_0 = .087112877324$. |
| `native/proj.h` | 95 | **PASS** | Full-ball `absb(x)` guard at `:35-36` (`LRG-5`); midpoint Clenshaw + `2*(err + |x-t|*D)` rigorous for $n\le 144$; runtime `collar_check()` at `:44-71` (`LRG-8`) called inside `profiles()`; 600-root `profile_check()`. |
| `native/fields.h` | 45 | **PASS** | Exact `readin` with EOF & `fclose` check; Jacobi $P_j^{(1/2,3/2)}/N_j$ ratios exact; `fieldarg(s)` and product-rule `seedfun` ($H, H_s$) exact. |
| `native/pencil.h` | 175 | **PASS** | All 7 box rows match `paper/main.tex` table; exact $X_s^*$ derivatives; exact `+3 m Z_{su}` in `Q_Z` (`:144`). Benign hygiene note `ES-C2` (`:63`). |
| `native/residual.h` | 128 | **PASS** | Certified `sample()` for $L_\beta Z - H$, $\partial_\eta e_c$, $Q_Z$ (`+3 m Z_{su}`), $L_{4\beta}V - d_f Q$ across all 13 columns; exact Chebyshev convolution with `CHECK(up < nl)` and zero truncation; 1,260 roots & exact 420 roots (`i%3==1`). Benign hygiene note `ES-C3` (`:103`). |
| `native/jets.h` | 87 | **PASS** | 1,600-root `probe()` on $s\le 12$ (`6.2e-13, 1.7e-13, 2.1e-19`); exact Faà di Bruno `jet()`; `pole_tests()` ($f-F$ + all $V, Z$ jets); `field_tests()` direct check `X'(0) sum_{i=1}^{18} i^2 |c_i| < 150` & `< 1.873` (`LRG-2`); `other_tests()` (`1.4/du`). Benign note `ES-C1`. |
| `native/thresholds.h` | 61 | **PASS** | Strictly conservative straddling-safe `tail_bin` & `tail_excess` (`LRG-6`); exact $224/640 = 0.35$ split; `z<73, m0<1.45, m1<18, 73/132+.021<.58`; `1.1*mx[28]<.545` (`LRG-3`); all row ceilings match TeX. Benign note `ES-C4` (`:30`). |
| `native/domains.h` | 96 | **PASS** | `depth_check()` 512 intervals (`q < -.01`); exact Taylor `depthdisk()` half-plane univalence; `admissible()` checks all disk/branch/contraction/anchor bounds (`ss < 12.49` on subtraction panels; `1+(s-ds)/a_s > 0.71 > 0`). |
| `native/major.h` | 42 | **PASS** | All weight tuples (`(4,48,11)`, `(4,12,11)`, `(1,48,11)`, `(1,12,11)`, `(1,3,10)`, `(4,1,11)`, `2.7`) and bounds (`1e58`, `3e49`, `3e43`, `5e22`, `5e36`, `1e6`, `2e61`, `2e-14`) match Sec 7 identically. |
| `native/speed.h` | 255 | **PASS** | Exact moment recurrence; certified Newton root (`|kT_0|<5.9`, `|e_N|<1e-6`, `±3|e_N|`); near-zero series + tail `0.068`; full-ball argument guards (`1.000001`, `1.36` with `2.29^k`); `_Static_assert` arithmetic right shift (`FS-8`); `-ftrapv` + `ratio60` range check + `4e-14`/`3e-13` charges; `CHECK(used<CAP)` at `:69,224,231` (`FS-10`); `boundary()` exact 56-pt pressure rule. |
| `native/assemble.h` | 120 | **PASS** | Certified `locate()` brackets; `r_0^2 < L_*` (`FS-1`); `npts <= 90*n` (actual: 70 panels); box-6 `upper_energy = dep(zero)` (`FS-9`); complex residual signs exact (`+Im Y_I` in real defect); Sylvester positive pivots on `0.70 I - (G+G^T)/2`; all squared ceilings match Sec 8. |
| `native/main.c` | 45 | **PASS** | `flint_set_num_threads(1)` & check at entry (`:17`) and exit (`:39,42-43`); Sylvester $2\times 2$ test (`0.78I - M > 0`); final chain (`0.060/0.22 + 0.020 < 0.300`); invokes `signed_arc()`. |
| `native/arc/balls.h` | 61 | **PASS** | Zero `<math.h>`; `arb_is_finite` in `upper`/`lower` (`FS-7`); single-thread check. |
| `native/arc/orbits.h` | 168 | **PASS** | Byte-identical to `16B/native/orbits.h` (`6,657` bytes); `_Static_assert` arithmetic shift; checked $2^{-40}$ outward integer arithmetic. |
| `native/arc/sign.c` | 408 | **PASS** | `flint_set_num_threads(1)` & check at entry (`:331`) and exit (`:404-406`); zero `<math.h>`; radius `.35`; exact `chi^2 G_u` & outward `chi^4 D_{5,u}`; directed rounding `ARF_RND_FLOOR`/`ARF_RND_CEIL`; summary line matches bounds (`ES-14`). |
| `native/{cheb84,f,field,seed}.dat` | — | **PASS** | `cheb84.dat` (`2,276` B) & `f.dat` (`112` B) byte-identical to 16B; `field.dat` (`1.872151`, `1.738434 < 1.873`) & `seed.dat` (`4.836985 < 5`; `4.832543, 0.666752, 0.203750 < 4.84, 0.67, 0.205`) verified over $\mathbb{Q}$. |
| `verify/{support,transfers,check,native}.py`, `reproduce.sh` | 479 | **PASS** | Exact rational `Fraction`/`int` checks; 432-input closure; 19/19 strict mutation controls; deterministic offline dual 3-pass `pdflatex` + `cmp` PDF verification. |

---

## 4. Isolated Replay & Binary Audit Results (`sh verify/reproduce.sh --higher --with-inputs`)

Copied `frontier_c_primal_gamma_and_d5_cert_v2/` and all **432** pinned external files (mode `0444`, zero symlinks) into `replay/` mirroring relative paths, and executed `sh verify/reproduce.sh --higher --with-inputs` with `TMPDIR` confined inside the audit workspace (`logs/replay.log`, **exit 0**):

- **Pinned External Inputs:** `PASS verify/INPUTS.sha256 432` (397 inherited + 34 v1 package files + 1 Gemini v1 report); byte-identical `f.dat` & `cheb84.dat` vs 16B; all 9 `Computed ` outward endpoints byte-identical to v1; campaign contract & `Rung 7 remains OPEN` verified.
- **Exact Support & Transfer Scripts:** `support.py` passed (`43,880` cells with `+1e-12`, `438,800` exact integer comparisons, exact `curve.h` bounds); `transfers.py` passed (`488`, `95`, `DS < 6.11e-7`, `3.896e-5 < .00004`, `.05024 < .060`).
- **Mutation Controls (19 / 19 REJECTED, exit 2):**
  - 5 exact Python controls: `support.py` incomplete grid (`43879`), dropped `+1e-12` depth padding, tightened `.22` momentum (`2.7`); `transfers.py` `488 -> 165`, `2.36e-7 -> 2.35e-7`.
  - 14 native C controls: velocity factor `3.751 -> 7.502`, coercivity `.22 -> .12`, flipped bare sign, trace disk `.35 -> .40`, negated phase column, `Q_Z` mixed derivative `3 -> 2`, `|rH|` cap `.545 -> .1`, `|Q_s|` cap `150 -> 1.87`, Clenshaw ball radius `1e-20 -> 1e-4`, straddling `tail_bin` (`arb_is_nonpositive -> !arb_is_positive`), straddling `tail_excess` (`!arb_le -> arb_gt`), and 3 collar perturbations (`Yc`, `Qc` slope, `Dc` slope).
- **Binary Symbol & Library Audit (`nm -u` & `otool -L`):**
  - Both 128-bit and 192-bit builds (`-std=c11 -O3 -Wall -Wextra -Werror -ftrapv -fno-modules -fno-fast-math`): **83 direct undefined symbols** (whitelisted libc/FLINT/Arb only), **0 direct `libm` symbols**, **2 direct dynamic libraries** (`libflint.24.0.dylib`, `libSystem.B.dylib`).
- **128-bit & 192-bit Production Executions:**
  - `128 bits`: **PASS** in `558.9 s` (`70` radial panels, Gauss `212/128/88`, boxes `1..7`, exact match to `verify/caps.log`).
  - `192 bits`: **PASS** in `1260.3 s` (exact match to `verify/caps.log` and **byte-identical** to 128-bit output).
  - Certified outward-rounded physical enclosures:
    - `Computed physical G at .35 in [1085302,3378723] / 10000000`
    - `Computed physical D5 at .35 in [-8846904,-99602] / 10000000000`
- **Dual 3-Pass LaTeX Builds & Package Closure:**
  - `PASS fresh build first, zero final warnings, PDF byte comparison`
  - `PASS fresh build second, zero final warnings, PDF byte comparison`
  - `cmp` confirmed replay `paper/main.pdf` == target `paper/main.pdf` (SHA-256 `67a148f7431c6cfab0b06be8182342cc9d523216b8943acb25a2f8eac86c2dfd`, 18 pages).
  - `PASS PACKAGE.sha256 35` and `PASS unfiled local receipt, pending review, 34 evidence hashes`.

---

## 5. Minor Non-Load-Bearing Notes (`ES` Only — Zero Impact on Soundness)

1. **`ES-B1` (Blind, `paper/main.tex:292` vs `:454`):** Section 4 reports `proj.h` checks $|Y_c(s_e)| < 1.1\cdot 10^{-10}$, while Section 5 invokes $y_+(r_e) < 10^{-10}$ without citing v8 §12.1. Confirmed in Phase B that v8 §12.1 (line 1348) explicitly states $Y_s < 10^{-10}$ on the collar and `disks.h:36` checks $0 < y_1(r_e) < 10^{-10}$ (actual $y_1(r_e) \approx 7.71\cdot 10^{-11}$), and even $1.11\cdot 10^{-10}$ gives $|H| < 3.6\cdot 10^{-12} \ll 10^{-10}$.
2. **`ES-C1` (`native/jets.h:64-80`, `paper/main.tex:791-793`):** The three `seed.dat` derivative sums `(4.84, 0.67, 0.205)` are stated accurately as "directly from the integers" rather than checked in `jets.h`. Independently verified strictly true over $\mathbb{Q}$ (`4.832543 < 4.84`, `0.666752 < 0.67`, `0.203750 < 0.205`).
3. **`ES-C2` (`native/pencil.h:63`):** Capacity guard checks `NZ + NL0 + 1 < NM` rather than `NZ + PL + 1 < NM`; harmless since `residual.h:118` dynamically allocates `nl = NZ + (pole ? PL : 2) + 1 <= 45 < 55 = NM` and enforces `CHECK(up < nl)`.
4. **`ES-C3` (`native/residual.h:103`):** Inner loop index `j` shadows outer column index `j` (`:85`); valid C11 with zero behavioral impact.
5. **`ES-C4` (`native/thresholds.h:30`):** `tail_test()` assumes $y \le 1$ across `NW` energy bins without an explicit `CHECK(arb_le(y, one))`; harmless since $Y_{\rm hi}(0) = 1$ exact and $Y_{\rm hi}(r_i^2/29) \le 0.999968 < 1$ for all $i \ge 1$.

---

## 6. UTC Audit Timeline

| UTC Timestamp | Milestone |
|---|---|
| `2026-12-20T06:08:25Z` | Pinned START SHA-256 and `lstat` (`size`, `mtime_ns`, `mode`) of all 36 files in `frontier_c_primal_gamma_and_d5_cert_v2/` (`hashes/START_SHA256.txt`, `hashes/START_STAT.txt`). |
| `2026-12-20T06:09Z–06:30Z` | **Phase A (Strictly Blind):** Read all 1,472 lines of `paper/main.tex`; independently derived all operators, signs, Jacobi/Chebyshev recurrences, and error chains; executed `blind/verify_blind_math.py` (`50 PASS / 0 FAIL`). |
| `2026-12-20T06:30:48Z` | Froze `blind/BLIND_VERDICTS.md` (`0 F / 0 SG / 0 LRG / 0 FS / 1 ES`) and pinned SHA-256 into `hashes/BLIND_FREEZE_SHA256.txt` before unblinding. |
| `2026-12-20T06:32:17Z` | **Phase B (Unblinded):** Populated isolated `replay/` (target package + 432 read-only pinned sibling files) and started `sh verify/reproduce.sh --higher --with-inputs`; launched parallel line-by-line native C & v1-closure audits. |
| `2026-12-20T06:39:57Z` | Completed v1-to-v2 closure & `verify/*` audit (`35/35` v1 findings closed, `0` overclaiming, `432/432` inputs & `35/35` package hashes verified). |
| `2026-12-20T06:43:19Z` | Completed line-by-line Native C Part A audit (11 core headers/sources: `0 F / 0 SG / 0 LRG / 0 FS`). |
| `2026-12-20T10:47:23Z` | Isolated full replay finished (`exit 0`: 432 inputs, 19/19 mutants rejected, 128-bit `558.9 s`, 192-bit `1260.3 s`, identical caps, dual 3-pass PDF builds `0` warnings + `cmp` byte-identical). |
| `2026-12-20T14:30Z–14:32:09Z` | Completed firsthand line-by-line Native C Part B audit (`domains.h`, `major.h`, `speed.h`, `assemble.h`, `arc/*`: `0 F / 0 SG / 0 LRG / 0 FS`), exact $\mathbb{Q}$ `field.dat`/`seed.dat` & 16B byte-identity checks, and END hash/stat pinning. |

---

## 7. Target Read-Only Hash & Stat Invariance Proof

All **36 / 36** files in `recurrence/frontier_c_primal_gamma_and_d5_cert_v2/` were hashed (SHA-256) and stat-pinned (`size`, `mtime_ns`, `mode`) at START (`2026-12-20T06:08:25Z`) and END (`2026-12-20T14:32:09Z`), verified byte-identical via `cmp` (`logs/hash_invariance.log`):

- `cmp hashes/START_SHA256.txt hashes/END_SHA256.txt` -> **exit 0 (0 bytes difference; 36/36 SHA-256 digests identical)**
- `cmp hashes/START_STAT.txt hashes/END_STAT.txt` -> **exit 0 (0 bytes difference; 36/36 `size`, `mtime_ns`, `mode` identical)**
- `cmp target/paper/main.pdf replay/.../paper/main.pdf` -> **exit 0 (byte-identical 18-page PDF)**
- Zero git commands executed; zero `/tmp` files written; zero modifications outside the isolated audit directory.
