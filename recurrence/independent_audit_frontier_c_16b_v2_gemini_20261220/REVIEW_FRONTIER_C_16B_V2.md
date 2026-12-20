# Independent Blind Hostile Closure Audit Report — Frontier C · `16B v2` (`frontier_c_d5_sign_and_beyond_bounce_v2`)

- **Audited Package:** `recurrence/frontier_c_d5_sign_and_beyond_bounce_v2/` (Frontier C · `16B v2` — *Radiation and folded resonant layers in a pure star*, REPAIR B)
- **Producer Audited:** Codex (19 December 2026)
- **Independent Auditor:** Gemini (3rd independent model family; strict blind-then-unblinded hostile closure audit)
- **Audit Directory:** `recurrence/independent_audit_frontier_c_16b_v2_gemini_20261220/`
- **Protocol Integrity:** Zero modifications to target or any sibling directory (all 30 target files verified 100% SHA-256 and `stat` [size, `mtime_ns`, mode] identical from START to END); zero `git` commands executed; zero `/tmp` writes (`TMPDIR` isolated inside audit directory; zero shell here-docs); Phase A strictly blind (`paper/*.tex` only) frozen and SHA-256 hashed prior to opening any non-TeX file.

---

## 1. Executive Verdict & Explicit Severity Tally

**OVERALL VERDICT: CLEAN PASS (`0 F / 0 SG / 0 LRG / 0 FS`) — FULL CLOSURE OF ALL v1 FINDINGS WITH ZERO REGRESSIONS.**

1. **Complete Closure of Gemini's v1 Audit (`REVIEW_FRONTIER_C_16B_D5_SIGN.md`):**
   - **LRGs:** **4 / 4 CLOSED** (`LRG-1`, `LRG-3`, `LRG-4`, `LRG-5`; plus former blind `LRG-2` = `FS-15` closed).
     - In particular, **`LRG-1`** (the genuine false radial-force interpolation `7/10` / `17/20` with `D^{2/5}` in `v1/paper/bounce.tex` and the matching `(1+exponent)/2 <= strong` bug in `v1/diagnostics/bounce.py:74`) is rigorously fixed via **Repair B** throughout `paper/bounce.tex` (`17/20 = (3/10)(1/2) + (7/10)(1)`, `A^{13/20} D^{7/20}`, window factor `H_*^{73/40} A = c^{73/40} \eps^{7/40-\delta} = o_c(1)` for all `0 < \delta < 1/10`), `diagnostics/bounce.py` (including an exact ball-density counterexample test reproducing both v1 exponent shortfalls `-2\delta/5` and `-\delta/10` plus 4 new rejected mutations), and `verify/check.py` (automated `repaired(tex)` regression checks).
     - **`LRG-3`**, **`LRG-4`**, and **`LRG-5`** in `paper/material.tex` are all rigorously closed: slice bounds moved before contraction with explicit citations to `14A` and `13A`; self-contained local analytic tail proof; non-separable $L^\infty$ continuation fixed via cutoff + Banach-valued Bernstein polynomials; full-system `(W)` proof expanded with uniform energy threshold, prior finiteness before Young absorption, dominated convergence, and absolute summability.
   - **Formal Slips (`FS`):** **15 / 15 CLOSED** (`FS-1` through `FS-15`) with **0 regressions**.
   - **Editorial / Engineering Slips (`ES`):** **12 CLOSED** (`ES-1`–`ES-10`, `ES-17`, `ES-18`), **6 INTENTIONALLY DEFERRED** (`ES-11`–`ES-16` in the frozen v1/v3 native C certificate, explicitly documented in `verify/AUDIT.md:21`, zero soundness impact), **0 OPEN**.
2. **Mathematics & Blind Verification (`paper/*.tex`, all 1,803 lines audited line-by-line):**
   - Every sign, factor of $2$ and $\pi$, divided-difference inequality, unitary/resolvent identity (`S_p = 1 + 2i Q_p`), rational $D_5$ and $D_9$ coefficient (`1/6720`, `67/17920`, `247/14336`, `41/645120`), radial interpolation (`A^{9/10}`, `(r')^{17/20} |F_R| \lesssim A^{13/20} D^{7/20}`), adjoint weight (`r_x^{-7/20}`, `r_x^{-17/20}`), sliding-window exponent (`67/30 > 66/30`), and pendulum spectral/Paley–Wiener step verified from first principles.
   - Fresh single-threaded blind Python checks (`scripts/blind_checks.py`, `scripts/blind_check_mat.py`) independently solved the $k=1$ Lane–Emden ODE (`a_c = 2.0759125278`, arc mass `34.7768`, endpoint `19.741177` vs `-\int\nu d\sigma_\lambda = 19.741401`, `\max\kappa = 0.2505`), verified all `bounce.tex` rational exponents via `fractions.Fraction`, reproduced all pendulum midpoint table entries (`4.783, 1.824, 3.419` and `4.780, 1.857, 3.436`) and Verlet `8` sign changes exactly, and verified the `material.tex` incoming-detuning identity `M_1(s) = \int_0^s \mathcal B_1(v;s)\,dv` to `1.066\times 10^{-7}`.
3. **Native C FLINT/Arb Certificate & Upstream Cross-Check (`0 F / 0 SG / 0 LRG / 0 FS`):**
   - `native/{balls.h,orbits.h,sign.c,f.dat,cheb84.dat}` and `results/sign.log` are byte-identical to v1 (and `balls.h`/`orbits.h` byte-identical to `v3`; `f.dat` bit-for-bit identical to `v3/verify/models.dat` row 6).
   - Independent compilation at 128 and 192 bits with `-std=c11 -O3 -Wall -Wextra -Werror -ftrapv -fno-modules -fno-fast-math` confirmed: `otool -L` links **only** `libflint.24.0.dylib` and `libSystem.B.dylib`; `nm -u` imports exactly 57 symbols with **0 direct `libm` calls**; `flint_set_num_threads(1)` and `flint_get_num_threads() == 1` enforced at entry and exit; both 128- and 192-bit logs are byte-identical to `results/sign.log`.
   - Both Phase A blind flags (`FS-1` on $J^2\in[0,2.66]$ and `FS-2` on $\|g_t\|_w^2$) resolved cleanly in Phase B against `native/sign.c:162`, `v3` §§4–5 (`curve.c:224–240`), and `v1` §§4, 4.2, eq. `(4.6)`.
4. **Full Isolated Replay & Non-Overclaiming:**
   - `sh verify/reproduce.sh --higher --with-inputs` ran cleanly inside isolated `replay/` mirroring all 99 read-only sibling inputs (`EXIT=0`, 32s): closed membership & SHA-256 verified before and after (29 package files, 28 receipt evidence items, 99 sibling pins, verbatim Contract Line 3), 128- and 192-bit native builds byte-identical, all three diagnostic suites matched archived logs and rejected all mutations (`7` in `material.py`, `14` in `bounce.py`, `4` in `principal.py`), and two fresh 3-pass `pdflatex` builds produced **0 final TeX warnings/bad boxes/missing characters** and byte-identical 23-page PDFs matching `paper/main.pdf` (`71eb222457404833cd2c934ce7d1d9fce6480c7614d0d6efeda1d5fa5a95c913`) via `cmp`.
   - **Zero Rung 7 overclaiming:** Open status of local field gate `(2.2)`, `(W)`, `(G)`, transfer test `(5.2)`, damping-scale horizon $t=c\varepsilon^{-2}$, independent review of v2 (`review.status = "pending"`, `unfiled = true`), and **Rung 7 OPEN** are all stated with complete candor.

### Explicit Severity Counts (Phase A Blind vs Phase B Final)

| Phase / Scope | **F** (Fatal) | **SG** (Serious Gap) | **LRG** (Local Repairable Gap) | **FS** (Formal Slip) | **ES** (Editorial / Engineering Slip) |
|---|---:|---:|---:|---:|---:|
| **Phase A — Strictly Blind (`paper/*.tex` only, frozen)** | **0** | **0** | **0** | **2** | **4** |
| **Phase B — Unblinded Delta (Native C, `v1`/`v3` inputs, Replay)** | 0 | 0 | 0 | **-2** *(Blind `FS-1` $\to$ `ES-5` via `sign.c:162` & `v3` §4; Blind `FS-2` resolved verbatim via `v1` eq. `(4.6)` & §§4, 4.2)* | **+7** *(+1 downgraded `FS-1` $\to$ `ES-5`; +6 intentionally deferred v1/v3 frozen-C defensive notes `ES-6..11`)* |
| **FINAL COMBINED UNBLINDED COUNTS** | **0** | **0** | **0** | **0** | **11** *(5 minor TeX ES + 6 frozen-C defensive ES)* |

---

## 2. Full Result-by-Result Verdict Table

| Result / Section | Location | Phase A (Blind) | Phase B (Final) | Key Findings & Independent Verification |
|---|---|---|---|---|
| **§1 Setup, Outgoing `(1.1)`, Resonant `(1.2)–(1.5)`** | `paper/main.tex:48–178` | **PASS** | **PASS** | All Vlasov–Poisson signs, Lane–Emden $w_0 = 15/(64\pi^2\sqrt{2})$, $[e,e]_*=N=2\lambda^2$, $A_p = P_p - iT_p^*T_p$, Lie expansion $(B,C,d_t)$, exact work-rate identity, and exact short-time $D_5, D_9$ coefficients in `(1.5)` re-derived from scratch with zero discrepancy. |
| **Theorem 1 (`thm:sign`) & §2** | `paper/sign.tex:1–375` | PASS (2 FS, 2 ES) | **PASS (`0 F/SG/LRG/FS`; `ES-1,4,5`)** | Blind `FS-1` (`sign.tex:194–195`) resolved via `native/sign.c:162` (`d\le.1` directly uses `.230<f<.248`) and `v3` §4 (`curve.c:224–240` proves $J^2\in[0,2.66]$ globally) $\to$ downgraded to `ES-5`. Blind `FS-2` (`sign.tex:77–84`) resolved verbatim via `v1` eq. `(4.6)` ($> .27786$) and `v1` §§4, 4.2 (`0.277869`, `3\cdot 10^{-14}`, `16`, `11`, `8\cdot 10^{-31}`). All formulas ($\chi\in(.3012,.3015)$, $\chi^2/\chi^4/\chi^6$, divided differences, diagonal IBP, $\kappa<.261$, 24-sector polygon, 169-node GL exactness, unitary $S_p=1+2iQ_p$, $D_{9,\rm u}$ majorant, reciprocal-law limit `(-6.4e-6, -6.8e-8)`), independent $k=1$ ODE check, and 128/192-bit native C replay **100% VERIFIED**. |
| **Proposition 2 (`mat:work`) & §3** | `paper/material.tex:1–309` | **PASS (`ES-2`)** | **PASS (`0 F/SG/LRG/FS`; `ES-2`)** | All v1 LRGs (`LRG-3,4,5`) and `FS-5..9` and `ES-1,2` closed cleanly. Slice bounds `T_p:X\to L^\infty`, `Q_p:L^1\to L^\infty`, incoming-detuning identity `(3.3)`, restart `(3.4)`, local analytic tail proof, non-separable cutoff+Bernstein continuation at $T_{\max}$, reality of $P_2,T,c,b_*$ via velocity reversal, `(3.5)` work derivative, full-system `(W)` summability & DCT, and cubic bound `(3.1)` all verified. Blind Python test verified `M_1 = \int_0^s \mathcal B_1(v;s)\,dv` to `1.066\times 10^{-7}`. |
| **Lemma 4 (`bounce:window`)** | `paper/bounce.tex:396–529` | **PASS** | **PASS (`0 F/SG/LRG/FS`)** | **Repair B verified airtight:** `(r')^{17/20}|F_R|\lesssim A^{13/20}(\|KR\|_X+\eps A)^{7/20}`, time Hölder gives `(H_*^{-1/2}d_I)^{7/20}`, window mixed term `H_*^{73/40}A = c^{73/40}\eps^{7/40-\delta} = o_c(1)` for all $0<\delta<1/10$ (margin $\ge 3/40$). Free inverse `(4.7)`, adjoint bounds `(4.8)` (`r_x^{-7/20} G_1`, `r_x^{-17/20} G_2`), and kernel projection under `(G)` all verified from scratch. |
| **Theorem 3 (`bounce:main`) & §4** | `paper/bounce.tex:1–641` | **PASS (`ES-3,4`)** | **PASS (`0 F/SG/LRG/FS`; `ES-3,4`)** | Full characteristic displacement `b` ($\det=1$ past folds), exact cancellation of $\pm\eps^2\sum\beta_r DH$, `C^3` generators $\mathcal S_j$ at origin, second canonical frame `M=\exp(\{\mathscr B,\cdot\})`, orbital mean `\|K\Pi_0 R\|_X=o(\sqrt\eps A)`, $1/L_\eps$ ball-averaging trick, coercivity of $\mathcal E$, induction on $\le 1+S/c$ windows, endpoint energy $O_{S,\delta}(\eps^{7/2-\delta})$, and sliding-window error $O_{S,p,\delta}(\eps^{1/5-\delta})$ (`67/30 > 66/30`) all verified. |
| **Proposition 5 (`bounce:over`) & Transfer Test `(5.2)`** | `paper/bounce.tex:643–812` | **PASS** | **PASS (`0 F/SG/LRG/FS`)** | Exact pendulum spectral representation `(5.1)`, separatrix inverse moments (explicit libration elliptic substitution added in v2), full-arc $m=1$ inverse moment ($\kappa/\nu^2=2|r_*|/|\nu|$), Laplace/Paley–Wiener sign-change proof, transfer inequality `|\sqrt{\mathcal H}-\sqrt{\mathcal H^0}|\le\Delta(s)`, and midpoint/Verlet numerical checks (`4.783, 1.824, 3.419` / `4.780, 1.857, 3.436` / 8 folds, det `1.0000000000000000`) all independently reproduced. |
| **§5 Finite Comparison & §6 Decision** | `paper/main.tex:182–307` | **PASS** | **PASS (`0 F/SG/LRG/FS`)** | Rescaled PDE, lattice kick/source/streaming, discrete Parseval increment (`3.087115` vs `3.087117`), `principal.py --compare` against `v3/verify/scout.py` (within `1e-6`), reciprocal-law scale limit $2\Gamma c/(1+2\Gamma c)$, verbatim Contract Line 3, and **Rung 7 OPEN** all verified. |

---

## 3. Complete v1-to-v2 Closure Audit Table (All 4 LRGs + 15 FS + 18 ES)

Cross-checked via `diff -ru` (`logs/v1_v2_diff.txt`, 1,324 lines across 17 modified files; all 13 unchanged files byte-identical to v1) against `independent_audit_frontier_c_16b_d5_sign_gemini_20261219/REVIEW_FRONTIER_C_16B_D5_SIGN.md` and pinned sibling predecessors (`14A`, `15B`, `13A`, `v1`, `v3`).

### 3.1 Local Repairable Gaps (`4 / 4 CLOSED` + former blind `LRG-2` = `FS-15`)

| v1 ID | Core v1 Defect | Exact v2 Fix Location & Substance | Closure Grade |
|---|---|---|---|
| **LRG-1** | False radial interpolation `r_x^{7/10}|F_R|\lesssim A^{3/5}D^{2/5}` (`v1/bounce.tex:397`), false `(4.8)` (`v1/bounce.tex:346–349`), stale `H_*^{9/5}A`, and wrong check `(1+exponent)/2 <= strong` in `v1/diagnostics/bounce.py:74`. | **Repair B** throughout: `bounce.tex:357–360, 406–418, 511–519` (`(r')^{17/20}|F_R|\lesssim A^{13/20}D^{7/20}`, `A\eps^{7/20}=o(\eps^2)`, `H_*^{73/40}A=c^{73/40}\eps^{7/40-\delta}=o_c(1)`); `diagnostics/bounce.py:60–108` (`Q(1,2)+exponent<=strong`, `window=Q(73,40)`, exact `ball_scaling` counterexample reproducing `-2\delta/5` & `-\delta/10` v1 violations + 4 new rejected mutations); `verify/check.py:120–125, 138–141` (`repaired(tex)` regression guard). Zero stale `3/5, 2/5, 7/10, 9/5` exponents remain. | **CLOSED** *(0 regressions)* |
| **LRG-2** *(v1 Phase B $\to$ FS-15)* | Undefined "probability correction" & omitted surface tail (`v1/sign.tex:75–78`). | Closed in `sign.tex:78–85` (see `FS-15` below); verified verbatim against `v1` §§4, 4.2. | **CLOSED** *(0 regressions)* |
| **LRG-3** | One-sentence full-system `(W)` addendum in Prop. 2 omitted characteristic smoothness, prior finiteness before Young absorption, $\lim_{\eta\downarrow 0}$–$\sum_m$ interchange, and absolute summability. | `material.tex:16–20` defines `(W)` up front; `material.tex:249–276` (`\paragraph{Full system under (W).}`) proves all four steps rigorously via exponential decay in $P$, uniform energy threshold, prior uniform convergence/boundedness of `(1.4)`, summable $O_S(\eta)$ Gaussian transport error, and DCT. | **CLOSED** *(0 regressions)* |
| **LRG-4** | Continuation at $T_{\max}$ invoked $L^2_s L^\infty_{\rm label}$ smooth approximation of an arbitrary bounded measurable extension (invalid by non-separability of $L^\infty$). | `material.tex:188–206` equips $\mathcal B = \prod_{p\le D_*} L^\infty(\Sigma_p)$, smoothly cuts off $q\in C([0,T_{\max});\mathcal B)$ on the last $d$ units of time, and uses Banach-valued Bernstein polynomials (uniform convergence by uniform continuity, norm $\le R$ by convexity) + Cauchy–Schwarz/Plancherel + segment bound. | **CLOSED** *(0 regressions)* |
| **LRG-5** | Contraction invoked $Q_p:L^\infty\to L^\infty$ before proving `T_p:X\to L^\infty`/`Q_p:L^1\to L^\infty`; omitted $\sigma_p(\Sigma_p)<\infty$, $A_p^\dagger\in\mathcal B(X)$, $b_*\in L^\infty$ citations; forward-referenced §4 for analytic `M_m` equivalence. | `material.tex:40–57` proves slice/operator bounds BEFORE contraction with verified citations (`14A` §3.1/Lemma 3, Thm 1/§3.2; `13A` §2); `material.tex:98–109` proves analytic/$C^1_s C^1_\psi$ `M_m` tail equivalence locally with zero forward dependency on §4. | **CLOSED** *(0 regressions)* |

### 3.2 Formal Slips (`15 / 15 CLOSED`)

| v1 ID | Core v1 Issue | Exact v2 Fix Location | Closure Grade |
|---|---|---|---|
| **FS-1** | Ambiguous "rebound in recorded cost" phrasing (`v1/main.tex:202–204`). | `main.tex:208–210` clarifies explicitly via `|z|^2=\eps^2-\eps^3\mathcal H/N`. | **CLOSED** |
| **FS-2** | Unspecified orthogonality space (`v1/sign.tex:62–63, 78`). | `sign.tex:62, 85` specifies `$L^2_w$-orthogonal projection` and `\|g\|_w^2=\|g_t\|_w^2-\|g-g_t\|_w^2`. | **CLOSED** |
| **FS-3** | Theorem 1 omitted `\cite{15B}`, $1<k\le 1+10^{-14}$, and native certificate statement. | `sign.tex:32–44` states all three explicitly inside Theorem 1. | **CLOSED** |
| **FS-4** | `\Pi_0` used before definition in `main.tex`. | `main.tex:103–104` defines `\Pi_j` and `\Pi_0` before first use. | **CLOSED** |
| **FS-5** | Undisplayed Gaussian-limit `M_m` definition; omitted `\nu=0` case. | `material.tex:10–15, 72–75` displays `M_m(s)` and explicitly handles `\nu=0`. | **CLOSED** |
| **FS-6** | Compressed nonlinear difference forcing (`v1/material.tex:115–117`). | `material.tex:161–168` displays exact difference PDE. | **CLOSED** |
| **FS-7** | Implicit reality of $P_2,T,c,b_*$ in `(1+2iQ_2)\overline{r_*}=r_*`. | `material.tex:226–234` proves reality via velocity reversal & derives unitarity explicitly. | **CLOSED** |
| **FS-8** | Omitted $a=0$ boundary of `(3.4)` and bounded `|\nu|` on $\Sigma_2$. | `material.tex:55–57, 127–128` handles both explicitly. | **CLOSED** |
| **FS-9** | Unstated upgrade from integrated work formula to $C^1$ derivative `\mathcal H'`. | `material.tex:215–221, 234–237, 274–275` displays integrated formula and continuity/FTC upgrade. | **CLOSED** |
| **FS-10** | Unstated Parseval + subtraction step for $b_{\rm reg}=O_{C^1}(\eps^2)$. | `bounce.tex:117–126` gives full subtraction/separation/Parseval proof. | **CLOSED** |
| **FS-11** | Ambiguous "first parameter derivatives" (`v1/bounce.tex:91–93`). | `bounce.tex:84–87` specifies `first \xi derivatives at fixed (s,y,\psi)`. | **CLOSED** |
| **FS-12** | Unstated velocity-slice non-degeneracy (`L^2_v` without log, `L^1_v` `O(\eps^3 L_\eps)`). | `bounce.tex:180–186, 195–196` cites `-\partial_{|v_\perp|^2}\Omega\gtrsim 1` from `\cite[Lemma~2]{15B}` and proves both bounds. | **CLOSED** |
| **FS-13** | Unstated Antonov coercivity excluding $\tau=0$. | `bounce.tex:32–36` cites `\cite[Lemma~13]{14A}` and Antonov coercivity explicitly. | **CLOSED** |
| **FS-14** | Silent handling of clock endpoints in frequency-freezing $O(\eps^{3+\alpha})$. | `bounce.tex:632–640` applies `\cite[Lemma~2]{15B}` with cutoff $V\equiv 1$ on box and $C^\alpha$ zero extension. | **CLOSED** |
| **FS-15** | Undefined "probability correction" & omitted surface tail (`8\cdot 10^{-31}`). | `sign.tex:78–85` cites `\cite[\S\S4, 4.2]{v1}`, likelihood ratio `3\cdot 10^{-14}`, trial factor `16`, radial mass `< 11`, and `2^2\cdot 2\cdot 10^{-31}=8\cdot 10^{-31}`. | **CLOSED** |

### 3.3 Editorial & Engineering Slips (`12 CLOSED`, `6 INTENTIONALLY DEFERRED`, `0 OPEN`)

| v1 IDs | Substance | Exact v2 Disposition | Closure Grade |
|---|---|---|---|
| **ES-1** | Draft placeholder `\cite[Prop.~on the whole train]{14A}` (`v1/material.tex:155–156`). | Replaced with `\cite[Prop.~6]{14A}` (`material.tex:216`; verified `14A/paper/steady.tex` Prop. 6); guarded by `verify/check.py:124–125, 140`. | **CLOSED** |
| **ES-2–ES-10** | Forward `(W)` & `a,b` reuse (`material.tex`); `|e_b|` interval wording & `d<.25` note (`sign.tex`); Gauss ratio nodes, abstract wording, `\gcd(P,J_0)=1` & lifted `W_p` (`main.tex`); unused spectral remark, libration elliptic substitution, `\rho_j/d_j^{\rm rad}/\rho_{\rm sp}` renaming (`bounce.tex`). | All 9 items patched cleanly across `main.tex`, `sign.tex`, `material.tex`, and `bounce.tex` (verified line-by-line against `logs/v1_v2_diff.txt` and `v3/verify/scout.py`). | **CLOSED** *(9/9)* |
| **ES-11–ES-16** | Defensive C arithmetic notes in `orbits.h` & `sign.c` (`_Static_assert` on `long` vs `Wide`, nonnegative `/2`, unary `-quo`, `thirds` tightening, `maxball` upper `CHECK`, `poly_eval` `|x|<1`). | Intentionally unchanged to preserve frozen v1/v3 native C certificate bytes (enforced by `verify/check.py:75–77, 87–88` and explicitly documented in `verify/AUDIT.md:21`). Zero soundness impact (all mathematical invariants hold with huge margin). | **INTENTIONALLY DEFERRED** *(6/6)* |
| **ES-17** | Hardcoded `/opt/homebrew`, `/Users/maxf/...`, missing `cc nm otool` check (`native/check.py`, `verify/reproduce.sh`). | `FLINT_PREFIX` env var (`native/check.py:52,58`), `cc nm otool` check, `origin_home=$HOME`, and `SCIPY_PYTHON` (`verify/reproduce.sh:17,21,36`). | **CLOSED** |
| **ES-18** | TeX regex in `verify/check.py` did not strip TeX comments. | `re.sub(r"(?<!\\)%[^\n]*", "", content)` added in `verify/check.py:113`. | **CLOSED** |

---

## 4. Residual Editorial Notes in `16B v2` (Final `ES: 11`, Zero Soundness Impact)

- **TeX Editorial Notes (5):**
  1. `ES-1`: Local symbol overloading (`M` as period integral in §2.2, nonlinear moment in §1/§5, and integral moments $M_j$ in `sign.tex:337`; `Q, U, q, Y, \rho, v, \psi, \tau, \alpha, K` reused across sections).
  2. `ES-2`: `material.tex:292` uses single bars `|q_p(s)|_{L^\infty}` instead of double bars `\|q_p(s)\|_{L^\infty}`.
  3. `ES-3`: `bounce.tex:199` `$O(\eps^{2k-1})$` weight-difference bound implicitly relies on $k<3/2$ (satisfied on $1<k\le 1+10^{-4}$).
  4. `ES-4`: Minor expository compressions (`sign.tex:172` conservative pointwise `1/2` vs average `1/4`; `sign.tex:246` implicit $d\ge 0$ clamp on circle-crossing panel; `bounce.tex:210` states $\mathcal S_j=p_j/(-i\tau_j)$ just before `214–223` constructs it non-circularly on the collar; `bounce.tex:648–651` relies implicitly on the sharp $(L')^{3/2}$ adjoint bound of `(4.8)` and uniform $O(\eps^{9/4})$ mean-field bound).
  5. `ES-5` *(downgraded from Blind `FS-1`)*: `sign.tex:194–195` could cite `\cite[\S4]{v3}` for the global cap $J^2\in[0,2.66]$ and mention that `sign.c:162` falls back directly to `.230 < f < .248` for $d\le .1$.
- **Frozen v1/v3 C Defensive Notes (6):** `ES-6`–`ES-11` (= v1 `ES-11`–`ES-16` above, intentionally frozen per `verify/AUDIT.md:21`, plus harmless `mpfr_`/`gmp` allowlist prefixes in `native/check.py:23`).

---

## 5. Native C FLINT/Arb Linkage & Isolated Replay Summary

### 5.1 Independent Native C Linkage Audit (`logs/independent_native_audit.log`)
Compiled `native/sign.c` independently at `BITS=128` and `BITS=192` with `-std=c11 -O3 -Wall -Wextra -Werror -Wno-unused-function -ftrapv -fno-modules -fno-fast-math`:
- **`otool -L` (both `sign-128` and `sign-192`):** `/opt/homebrew/opt/flint/lib/libflint.24.0.dylib` and `/usr/lib/libSystem.B.dylib` **only**.
- **`nm -u` (both `sign-128` and `sign-192`):** Identical 57 undefined symbols (38 FLINT/Arb/Arf/Fmpz calls including `_flint_set_num_threads`, `_flint_get_num_threads`, `_arb_hypgeom_legendre_p_ui_root`, `_arb_sin_pi`, `_arb_cos_pi`; 7 Darwin/compiler-rt symbols; 12 C stdio/stdlib symbols). **Zero direct `libm` symbols and zero `float`/`double` types in source.**
- **Byte-for-byte execution parity:** `cmp results/sign.log out-128.log` PASS; `cmp results/sign.log out-192.log` PASS; `cmp out-128.log out-192.log` PASS.

### 5.2 Isolated Replay (`logs/isolated_replay.log`)
Executed `sh verify/reproduce.sh --higher --with-inputs` inside isolated `replay/frontier_c_d5_sign_and_beyond_bounce_v2/` with read-only copies of all 99 pinned sibling inputs (`EXIT=0`, duration 32s):
- `PASS package files 29 receipt evidence 28` (pre- and post-run)
- `PASS read-only input hashes 99 and verbatim contract` (pre- and post-run; includes all 68 inherited pins, all 30 v1 package files, and the v1 Gemini audit report)
- `128 bits` & `192 bits`: both `nm -u` (57 imports, 0 `libm`) & `otool -L` passed; `128-bit and 192-bit outward interval logs are byte-identical` and match `results/sign.log` byte-for-byte.
- `diagnostics/principal.py --compare`, `diagnostics/material.py`, `diagnostics/bounce.py`: all logs match archived logs byte-for-byte and reject all negative controls (`4 + 7 + 14 = 25` mutations rejected, plus `9` native C controls and `9` harness/log/manuscript controls).
- Double fresh 3-pass `pdflatex` builds: `PASS fresh build first/second, PDF byte comparison`, `PASS zero final TeX warnings, missing characters and bad boxes`, 23 pages (nonempty grayscale rasters verified on all 23 pages), 38 labels, 11 citations, 5 numbered statements (2 theorems, 2 propositions, 1 lemma), 28 equations, byte-identical PDF SHA-256 `71eb222457404833cd2c934ce7d1d9fce6480c7614d0d6efeda1d5fa5a95c913`.
- `PASS serial offline replay`.

---

## 6. UTC Audit Timeline

| Event | UTC Timestamp | Evidence |
|---|---|---|
| Audit start & target START SHA-256 / `stat` pinned (30 files) | `2026-12-20T15:14:58Z` | `hashes/START_SHA256.txt`, `hashes/START_STAT.txt`, `hashes/START_META.txt` |
| Phase A (strictly blind, `paper/*.tex` only) completed & frozen | `2026-12-20T15:54:03Z` | `blind/BLIND_VERDICTS.md`, `hashes/BLIND_FREEZE_SHA256.txt` |
| Phase B unblinded; isolated `replay/` populated & `reproduce.sh --higher --with-inputs` started | `2026-12-20T15:55:25Z` | `logs/isolated_replay.log` |
| Isolated `reproduce.sh --higher --with-inputs` completed (`EXIT=0`, 32s) | `2026-12-20T15:55:57Z` | `logs/isolated_replay.log` |
| Independent native C 128/192-bit build & `nm -u` / `otool -L` audit completed (`EXIT=0`) | `2026-12-20T15:56:02Z` | `logs/independent_native_audit.log` |
| Phase B v1-to-v2 closure audit completed (`4/4` LRG, `15/15` FS, `12/18` ES closed, `6` deferred) | `2026-12-20T16:02:23Z` | `logs/v1_v2_diff.txt`, Section 3 above |
| Phase B native C FLINT/Arb & upstream `v1`/`v3` audit completed (`FS-1, FS-2` resolved) | `2026-12-20T16:14:05Z` | Sections 1 & 5 above |
| Target END SHA-256 / `stat` pinned & verified 100% identical to START; frozen Phase A hashes verified `OK` | `2026-12-20T16:14:30Z` | `hashes/END_SHA256.txt`, `hashes/END_STAT.txt`, `hashes/END_META.txt` |

---

## 7. Hash Invariance & Integrity Proof Tables

### 7.1 Frozen Phase A Blind Artifacts (`hashes/BLIND_FREEZE_SHA256.txt`, verified `OK` at END)

| File (under audit directory) | SHA-256 | END Check |
|---|---|---|
| `blind/BLIND_VERDICTS.md` | `1b3b4b92405e2d63c0d19ec6d42aea3a222643196fa2d41acb03b89736dcac18` | **OK** |
| `scripts/blind_checks.py` | `d8774814f4f29cd03f037baa726ddbfb6355d93d8485d35fe5e8357cc59f368d` | **OK** |
| `scripts/blind_check_mat.py` | `44dcc7bbbd95f8f4055d669b88ded35ccb4934fa23756dc9dfe6f1f456aab164` | **OK** |
| `logs/blind_checks.log` | `445642c67c86d9f20126ac6cddfb19f63dbc94590baad207613052792ae12676` | **OK** |
| `logs/blind_check_mat.log` | `e3b256775b8de9833c357849a536990ce2103ee3fbb7066cb81ffb649f0b1e63` | **OK** |

### 7.2 Target Package START vs END Immutability Table (All 30 Files — `cmp` 100% IDENTICAL)

`cmp hashes/START_SHA256.txt hashes/END_SHA256.txt` -> **EXIT 0 (byte-identical)**  
`cmp hashes/START_STAT.txt hashes/END_STAT.txt` -> **EXIT 0 (byte-identical size, `mtime_ns`, and mode)**

| File (under `frontier_c_d5_sign_and_beyond_bounce_v2/`) | Size (B) | `mtime_ns` | Mode | START & END SHA-256 | Match |
|---|---:|---:|---|---|---|
| `HANDOFF.md` | 7955 | `1797743325963166149` | `0o644` | `7f5e10e02458d08f6580d8baaedc4795d70028b39968dc0f064c5d27a8feb889` | IDENTICAL |
| `PACKAGE.sha256` | 2447 | `1797743461318638016` | `0o644` | `e89b3d9606786ce1f0668db675b1fb8a37366dcbb1545e6c5919131a4eb19529` | IDENTICAL |
| `STATUS.md` | 7470 | `1797743325946787541` | `0o644` | `af99dbba84063f601729c021e62dc3f6f47d1ed730e2af6d1d7741eed95d6389` | IDENTICAL |
| `diagnostics/bounce.log` | 727 | `1797743354704861944` | `0o644` | `e9f590b55ae8b70649e082035eacac21eccc76a4d5fb28f635055ac3e5e59baa` | IDENTICAL |
| `diagnostics/bounce.py` | 7952 | `1797743394562376607` | `0o644` | `006ccb1d542344a26e58bc1f1e750fff637961f9a6adb330d8814b1290274fc9` | IDENTICAL |
| `diagnostics/material.log` | 369 | `1797743014587544264` | `0o644` | `ccb7ba8aed448d159775240dbe70effb649f0b1e631e10c78d964c854446707c` | IDENTICAL |
| `diagnostics/material.py` | 3070 | `1797743014586321987` | `0o644` | `856be823c1dcfd0c6b5aeaf1e25fdb47c0f177884b13c42c9c32a471e98e4aed` | IDENTICAL |
| `diagnostics/principal.log` | 559 | `1797743014587798478` | `0o644` | `192730075e9380f8ec31474c37a4922f3773b92c6bc783f8318a435bea1b1bcd` | IDENTICAL |
| `diagnostics/principal.py` | 4914 | `1797743014586071565` | `0o644` | `a20fda5ac5660671fc2a34ff0f4e5fa55fa8ef94fbc5542fb8e7f5fd4aa6809f` | IDENTICAL |
| `diagnostics/principal16.json` | 7259 | `1797743014588098401` | `0o644` | `447fb2fee8e5ab251dbc1588aad70f84b03f4675205963222039434dd557c548` | IDENTICAL |
| `diagnostics/principal24.json` | 15480 | `1797743014586703204` | `0o644` | `10a8bfaafe22110a38bcd14ebab6dda5ba8b0b14bd8750049e59035ec3719ffa` | IDENTICAL |
| `milestone.json` | 12448 | `1797743461317864402` | `0o644` | `8db39aa45b685d7dbeb4fbe7c3fedc9e1faffb5342c93131ed19159072a343dd` | IDENTICAL |
| `native/balls.h` | 2852 | `1797743014582168563` | `0o644` | `92cefe0ab3238f0fe6021c30fb7b1f41bc392f0355695051e4559c5b7187f837` | IDENTICAL |
| `native/cheb84.dat` | 2276 | `1797743014581196959` | `0o644` | `c3b2802417c580f3d9bb4d52914775c1d9e60b708c02b558b1800c3341a7ca58` | IDENTICAL |
| `native/check.py` | 3776 | `1797743433268782832` | `0o644` | `2166721340374010a00c1df304dfbb9da45adebeabc152cedab1a1145745bb28` | IDENTICAL |
| `native/f.dat` | 112 | `1797743014582485070` | `0o644` | `a1564f8cdf7b001d01befa3c28c0f79d965065fa0c502129476ecbe5177a20cf` | IDENTICAL |
| `native/fit.py` | 1490 | `1797743014580617988` | `0o644` | `a5c1727da5c9239813c83846c130925d22feaa1261ef265fbadc6e91375ce753` | IDENTICAL |
| `native/orbits.h` | 6657 | `1797743014581578634` | `0o644` | `d9ca840311f5606431f3c888ebf0fef52c2ec219dcd1667afff949b22234a219` | IDENTICAL |
| `native/sign.c` | 17987 | `1797743014581883182` | `0o644` | `4e8878f05f751fd9daa92b5caeeb57cedd046145c3ff1af2178b6e1666c88e05` | IDENTICAL |
| `paper/bounce.tex` | 36539 | `1797743223179132182` | `0o644` | `a1c5236d8433881d0cb5ff078c8b998419b670d790d6fecf89ec5b5d8bdb456b` | IDENTICAL |
| `paper/main.pdf` | 501167 | `1797743292561724405` | `0o644` | `71eb222457404833cd2c934ce7d1d9fce6480c7614d0d6efeda1d5fa5a95c913` | IDENTICAL |
| `paper/main.tex` | 15059 | `1797743290147839550` | `0o644` | `73967ffe883de32df65621819f60ec898e5d7645e9c92c7c90d2979ead4ed71c` | IDENTICAL |
| `paper/material.tex` | 14803 | `1797743290168928969` | `0o644` | `b2514a4d7f3edfaefac8ffec75e669f3116946f448ed169630b2d28f54d96d5e` | IDENTICAL |
| `paper/sign.tex` | 16006 | `1797743162041227428` | `0o644` | `9c86ebdbd7a4b751f63867a6f74b0568a59cbd7175108e6cc4059dea8ed1deb0` | IDENTICAL |
| `results/sign.log` | 1386 | `1797743014585563471` | `0o644` | `f1214c2abff75db656cecbcb944ac5622c3cb613973452247668537922ea0cf2` | IDENTICAL |
| `verify/AUDIT.md` | 9933 | `1797743433285989437` | `0o644` | `e9b13adec0d09e557a743f305a7d8ad3093fc46ebcbb31c21fccdcaec5e5a16c` | IDENTICAL |
| `verify/INPUTS.sha256` | 12161 | `1797743292971285907` | `0o644` | `9ebcbd77e62adffc85d1d3144ebdd67aec0d26fae8282d2913a38280b7c1c31f` | IDENTICAL |
| `verify/build.log` | 297 | `1797743292942790908` | `0o644` | `b305df2b0cca1c50851d7e7cf3fc3ae05b82e96571b7dfdd3cdcb7a7d1870936` | IDENTICAL |
| `verify/check.py` | 9362 | `1797743394581750406` | `0o644` | `48e1b41996ddca62511158030bcd753d1c0779e63048d067a3e63b8b4678616f` | IDENTICAL |
| `verify/reproduce.sh` | 3044 | `1797743399877951864` | `0o755` | `ab1f0ed2023cc42a05460cc345f78633816c7de781807d95a4a9f171033c7f9e` | IDENTICAL |
