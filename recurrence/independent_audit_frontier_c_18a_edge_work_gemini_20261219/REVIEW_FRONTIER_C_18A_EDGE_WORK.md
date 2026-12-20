# Independent Hostile Cross-Model Audit Report — Frontier C · 18A

**Target Package:** [`frontier_c_edge_condition_e_and_turnover/`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/)
**Audit Directory:** [`independent_audit_frontier_c_18a_edge_work_gemini_20261219/`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_18a_edge_work_gemini_20261219/)
**Producer Audited:** Codex (Frontier C · 18A, 2026-12-19)
**Independent Auditor (3rd Model Family):** Gemini Neon XHigh (with 3 parallel blind Phase A math auditors, 2 parallel unblinded Phase B C/cross-milestone auditors, independent single-threaded Python/`mpmath` verification scripts, and full isolated offline replay)
**Audit Date (UTC):** 2026-12-20 (`03:44:53Z` – `04:43Z`)

---

## 1. Executive Summary & Overall Verdict

**OVERALL VERDICT: PASS (INTERNAL 18A MATHEMATICS, NATIVE C FLINT/ARB ENCLOSURE, AND ISOLATED REPLAY ALL VERIFIED SOUND; 1 INHERITED UPSTREAM `LRG` IN PINNED 17B AFFECTS COROLLARY 5).**

1. **First Radial Threshold & Condition (E) (Lemma 1, Theorem 2, Lemma 3, Proposition 4, `native/*`):** **UNCONDITIONALLY CERTIFIED.**
   - Every analytical step (profile Bernstein/ODE energy bounds, two-label clock monotonicity/convexity and corner derivatives, singular velocity majorant, Sylvester/Schur-complement inertia with $4 - 3 = 1$, Poincaré + Cauchy–Schwarz + $H^1_0$-orthogonality without any factor-of-2 loss, and trace-class Lipschitz bound $\|\mathcal K_{1+t} - \mathcal K_1\|_{\mathfrak S_1} \le 10^{110} t$) survived hostile first-principles re-derivation with **0 F / 0 SG / 0 LRG**.
   - Every line of all 6 native C files (`balls.h`, `profile.h`, `homology.h`, `clock.h`, `velocity.h`, `edge.c`) plus `native/check.py` survived line-by-line hostile audit with **0 F / 0 SG / 0 LRG / 0 FS**: zero `float`/`double`, zero `<math.h>` or `libm` symbols (64 `nm -u` imports verified; `otool -L` links only `libflint.24.0.dylib` and `libSystem.B.dylib`), `flint_set_num_threads(1)` enforced and re-verified at entry and exit, exact outward rounding everywhere, complete gap-free coverage of $k \in [1, 1.0001]$, $0 \le a \le b \le 29$, $r \in [0, 11/2]$, and $z \in [0, 1]$, and byte-identical 128-bit and 192-bit logs matching archived `native/edge.log`.
   - Independent 22-digit Python/`mpmath` recomputation confirmed every interval in `native/edge.log` encloses both $k = 1$ and $k = 1.0001$ (central and outer velocity tail bounds match to the exact 1-ULP $2^{-24}$ bracket), and converged independent Galerkin spectra give $\lambda_1(\mathcal K_1) \approx 1.37355 > 1.05$, $\lambda_2(\mathcal K_1) \approx 0.35024 < 0.95$, $\|(1-\mathcal K_1)^{-1}\| \approx 2.677 < 20$ (and $\lambda_1(\mathcal K_{1.0001}) \approx 1.37362$, $\lambda_2(\mathcal K_{1.0001}) \approx 0.35023$).
2. **Full-Feedback Coupled Nonlinear Resonant Work (Theorem 6) & Tests (Theorem 7, Lemma 8, Theorem 9, Propositions 10–11):** **MATHEMATICALLY SOUND (0 F, 0 SG, 5 minor internal citation/regularity LRGs).**
   - Every core identity in Theorem 6 survived hostile re-derivation and multi-regime numerical stress testing: moving Fourier jump of width $d_*$ and floor $\lambda G\min(s,d_*)/4$, exact energy balance $H'(x) = 1 - \operatorname{Im}\int M_2 r_*\,d\sigma_\lambda/(\pi G)$ via $S_2\bar r_* = r_*$ with all overtones cancelling identically, segment-integral restart identity with factor $|\nu|/2$, Volterra bound $H(x) \ge \sin x$ on $[0, \pi/2]$ and $H'(x) \ge 2 - \cosh x$, backward reversal $u^R(v,y,\psi) = u(s-v,y,-\psi)$ mapping to disjoint half-axes ($\eta > 0$ vs $\eta < 0$), $\|P_x\|_2^2 \le 4 H(x)$, trapezoid/triangular test \eqref{eq:floor}, and uniform limit inferior mean $\ge 1/\sqrt{12}$.
   - Theorem 7 ($e^{-128S}$ and conditional $10^{-110000}$ barrier, exact $\log_{10} \approx -112545.86$), Lemma 8, Theorem 9 (all boundary signs, unitarity factors, and commutator $|\eta||b_n\Lambda_n^2 - b_j\Lambda_j^2| \le W|n-j|\Lambda_n\Lambda_j$ for all $n, j \in \mathbb Z$), Proposition 10 (exact sum $\sum_{d\ge 1} d^4/2^{d-1} = 300$, $B = 600\pi A Z D^4$), and Proposition 11 (exact rational checks in `wave/start.py` + `wave/start.dat` yielding $\rho_S^2 > 2^{-1086}$ and $\mathcal D(S) > 1$) all verified exact.
3. **Critical Cross-Milestone Finding (`LRG-B1`, Upstream Inherited in Pinned 17B):**
   - Pinned **17B** ([`frontier_c_16b_multibounce_closure/paper/spectrum.tex#L556-L583`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_16b_multibounce_closure/paper/spectrum.tex#L556-L583), pinned in `verify/INPUTS.sha256`) copied verbatim the exact `LRG-1` interpolation-exponent error from **16B** (`bounce.tex:397-400`): interpolating $A(r')^{-1/2}$ and $(r')^{-1} A^{1/2}(\|KR\|_X + \varepsilon A)^{1/2}$ to match $(\|KR\|_X + \varepsilon A)^{2/5}$ forces weights $(\theta, 1-\theta) = (1/5, 4/5)$, giving exponent $(r')^{-9/10}$ — **not** $(r')^{-7/10}$ (and $r_x^{17/20}$ in 17B `(3.9)` does not control $(r')^{9/10}|F|$ as $r' \to 0$).
   - **Blast radius:** Affects **18A Corollary 5** (and physical $|z_{\rm mode}|^2$ transfer statements routed through 17B Theorem 5). **Zero impact** on 18A Theorem 2, Proposition 4, or any matched-system theorem (Theorems 6–7, Lemma 8, Theorem 9, Propositions 10–11). Locally repairable in 17B by raising $r_x^{17/20} \to r_x^{9/10}$ without weakening $0 < \delta < 1/10$; 18A explicitly flags 17B as a provisional project input. Proposition 11 is **100% isolated** from 16B `bounce.tex` (uses only 16B Section 2 & Section 3).
4. **Isolated Offline Replay & Zero Overclaiming:**
   - Full isolated replay `sh verify/reproduce.sh --higher --with-inputs` inside `replay/` exited `0` in `1m43s`: 48/48 pinned read-only inputs verified, 38/38 package hashes and 37/37 evidence bindings verified, verbatim contract line 3 verified, 128- and 192-bit native logs byte-identical, all negative controls rejected, full wave diagnostic and `start.dat` regenerated identically, 0 final TeX warnings/bad boxes/missing characters, and independent clean 3-pass PDF builds byte-identical via `cmp` to archived `paper/main.pdf` (`SHA-256: b04bdae3bd30155b12498d396974fd365ea15887eba9fba5e4b8401b1acd88fa`). Zero overclaiming: Rung 7, physical rebound, outgoing solvability, $G > 0$, and interior point spectrum are all transparently kept open.

---

## 2. Explicit Severity Counts (Phase A Blind, Phase B Delta, Combined)

| Category | Code | Phase A (Blind, Internal 18A) | Phase B Delta (Internal 18A) | Phase B Delta (Upstream Pinned 17B) | Combined Internal 18A | Grand Combined (18A + Upstream) |
|---|---:|---:|---:|---:|---:|---:|
| Fatal Error | **F** | **0** | **0** | **0** | **0** | **0** |
| Serious Gap | **SG** | **0** | **0** | **0** | **0** | **0** |
| Local Repairable Gap | **LRG** | **5** | **0** | **1** (`LRG-B1`) | **5** | **6** |
| Formal Slip | **FS** | **4** | **0** | **0** | **4** | **4** |
| Expositional / Hardening Slip | **ES** | **13** | **7** (`ES-B1..B7`) | **0** | **20** | **20** |

*Note on Phase A freeze integrity:* `blind/BLIND_VERDICTS.md` was written, set read-only (`0444`), and SHA-256 pinned (`bfa312d810aaf10569be8f2e21ea9b54ba24d519761d011d9db9a2fc61cc995e`) into `hashes/BLIND_FREEZE_SHA256.txt` at `2026-12-20T04:15:23Z` strictly before any non-paper file was opened.

---

## 3. Result-by-Result Verdict Table

| # | Result | Source | Phase A Blind Verdict | Phase B Final Verdict | Findings & Key Verification |
|---|---|---|---|---|---|
| 1 | **Lemma 1** (`hom:top`, Odd dilation trial) | [`homology.tex`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/paper/homology.tex) | PASS (`ES-A2,A3,A4`) | **PASS (CERTIFIED)** | All identities & direct velocity square exact; `homology.h` encloses $k\in[1,1.0001]$ with $p\in[2.5,2.5001]$; `mpmath` ratio $947530\cdot 2^{-24}$ ($k=1$), $948445\cdot 2^{-24}$ ($k=1.0001$) inside $[883158,1012338]\cdot 2^{-24}$. |
| 2 | **Theorem 2** (`edge:main`, Spectral separation at first edge) | [`edge.tex`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/paper/edge.tex) | PASS (`FS-A1`, `ES-A4,A5,A6`) | **PASS (CERTIFIED)** | `profile.h`, `clock.h`, `velocity.h`, `edge.c` verified line-by-line (0 libm, 128=192-bit logs, 4 neg pivots $- 3$ border $= 1$, $.945034 < .95$). Independent Galerkin: $\lambda_1 \approx 1.3736 > 1.05$, $\lambda_2 \approx 0.3502 < 0.95$. Discharges 17B Condition (E) with zero normalization mismatch. |
| 3 | **Lemma 3** (`edge:clock`, Two-label clock bound) | [`edge.tex`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/paper/edge.tex) | PASS (`ES-A6`) | **PASS (CERTIFIED)** | `clock.h` covers $0 \le a \le b \le 29$ via 1,097 corner + 1,039 bulk tiles (`ES-B1,B2,B4,B5`). `mpmath` confirms $2^{40}\Sigma_k^2 \in [109922735809,110546515153]$ and negative control $(2, 20.75)$ refutes $d=0.005$ (margin $-0.00286$). |
| 4 | **Proposition 4** (`prop:transfer`, Lipschitz transfer $\le 10^{110} t$) | [`transfer.tex`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/paper/transfer.tex) | PASS (`ES-A1,A4,A7,A8`) | **PASS** | All table bounds, Hölder bound \eqref{eq:holder} via $|\sqrt s-\sqrt{s_*}|\le\sqrt{|s-s_*|}$, singular integrals ($1.379<10$, $6.992\le 8$, $\le 751t \le 2000t$), and Neumann threshold $t = 4\cdot 10^{-112}$ verified exact. |
| 5 | **Corollary 5** (`cor:auto`, Autonomous comparison without (E)) | [`main.tex`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/paper/main.tex) | PASS (pending 17B check) | **CONDITIONAL PASS (Upstream `LRG-B1` in pinned 17B)** | Edge deduction from Theorem 2 is 100% exact, with zero normalization mismatch against 17B; however pinned 17B Theorem 5 (`spectrum.tex:581-583`) inherits 16B `LRG-1` (`7/10` vs `9/10`, locally repairable in 17B). |
| 6 | **Theorem 6** (`thm:windows`, Full-feedback work $H(x)>0$ & $\liminf \ge 1/\sqrt{12}$) | [`work.tex`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/paper/work.tex) | PASS w/ minor LRGs (`LRG-A1,A2`, `FS-A2`, `ES-A9,A10`) | **PASS (minor citation LRGs)** | All signs, conjugations ($S_2\bar r_*=r_*$), overtone cancellations, segment-integral restart ($|\nu|/2$), disjoint-half-axis reversal, Volterra $H\ge\sin x$, and root $1/\sqrt{12}$ verified analytically & numerically. Phase B confirmed 17B Theorem 1's proof supplies the $D_0 \ge 2$ $C^{1,1/8}$ regularity (`LRG-A1,A2` are citation links only). |
| 7 | **Theorem 7** (`thm:cost`, Necessary residual barrier) | [`work.tex`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/paper/work.tex) | PASS w/ minor LRGs (`LRG-A3,A4`, `FS-A3`) | **PASS (minor citation LRGs)** | Exact match with 17B `(4.4)` & Theorem 8 ($L_* \ge 4$, $b_*^{\rm err} \ge 64L_* + 2048L_* J^2$, $E_1 = 4\pi^2\mathcal H/\omega$, $E_1(f-\tilde f)\le L_* y$). Conditional $10^{-110000}$ example verified ($\log_{10} \approx -112545.86$). |
| 8 | **Lemma 8** (`lem:row`, Unweighted row bound) | [`defect.tex`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/paper/defect.tex) | PASS (`FS-A4`, `ES-A12`) | **PASS** | $O(p^{-3/2}\sqrt{\log(2+p)})$ and convergence of $K_1, K_2$ verified against 17B Lemma 2 (including near-central $b < p^{-3}$ cancellation). |
| 9 | **Theorem 9** (`thm:residual`, Endpoint test with interior defect) | [`defect.tex`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/paper/defect.tex) | PASS w/ minor LRG (`LRG-A5`, `ES-A11`) | **PASS** | All boundary/unitarity factors ($-4\gamma T^2 + 8\pi(1-\gamma)dT + 8\pi^2(1-\gamma)d^2$), commutator $|\eta||b_n\Lambda_n^2 - b_j\Lambda_j^2| \le W|n-j|\Lambda_n\Lambda_j$, skew-symmetrization, and comparison verified exact (also checked across 23,409 rational grid points in `diagnostics/identities.py`). |
| 10 | **Proposition 10** (`prop:germ`, Matched polynomial trials) | [`trial.tex`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/paper/trial.tex) | PASS | **PASS** | Path formula \eqref{eq:path} matches 14A (all powers of $P$ cancel), degree count $j\ge n+1$, exact sum $\sum d^4/2^{d-1} = 300$, $B = 600\pi A Z D^4$, $J \le 4V$, and loss margin $-GS/8$ verified exact. |
| 11 | **Section 9** (`sec:experiment`, Finite-grid candidate pair) | [`computation.tex`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/paper/computation.tex) | PASS (diagnostic) | **PASS** | Coarea weight, pole residue, and discrete Parseval factor $rh/(4\pi^2 G_{\rm grid})$ verified exact; `wave/replay.sh` reproduces `reference.log` and `work.dat` byte-for-byte with flux closure $< 2\cdot 10^{-9}$ and 7 mutants rejected. Properly qualified as diagnostic only. |
| 12 | **Proposition 11** (`prop:start`, Two reconstructions fail signed test) | [`wave/obstruction.tex`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/wave/obstruction.tex) | PASS (`ES-A13`) | **PASS (CERTIFIED)** | Pure exact `Fraction` checks in `wave/start.py` on `wave/start.dat` verified (including `t[1] > 1/100`, `yend ≈ 3.56·2^-33`, initial slope `< -2578·2^-34`, 2 mutants rejected). 100% isolated from 16B `bounce.tex` (uses only field-independent 16B Sec. 2 & (3.3)). Every power of 2 down to $\rho_S^2 > 2^{-1086}$ and $\mathcal D(S) > 1$ verified exact. |

---

## 4. Native C FLINT/Arb Line-by-Line Code Audit Table

| File | Lines | Scope | Key Audit Checks | Result | Notes |
|---|---:|---|---|---|---|
| [`native/balls.h`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/native/balls.h) | 68 | Arb arena wrappers, `Y0`, `Y`, `Q0`, `rounded`, `record24`, `start` | 64-bit `_Static_assert`; `used < CAP` guard; `!arb_contains_zero` on `divide`; `arb_is_nonnegative` on `root`; `rounded` checks `arf_is_finite` & `< 2^62` before `ARF_RND_CEIL`/`FLOOR`; `flint_set_num_threads(1)` + `CHECK(flint_get_num_threads()==1)`. | **PASS** | `ES-B3` (defensive `arb_is_finite` in `upper`/`lower`). |
| [`native/profile.h`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/native/profile.h) | 78 | Exact integer Bernstein polynomial positivity on $[0, 1]$ | Exact `fmpz` Bernstein conversion (`j!(n-j)! C(i,j)`) and scaled de Casteljau subdivision (`2^n` common factor, both halves recursed, no dropped leaves); checks $Y_0(0)=1$, $Y_0(1)<-1/500$, $D>0$, $xY_0<1/8$, $\dot Y_0<0$, $|\rho_{\rm c}^2 - Y_0^5| < \eta(\rho_{\rm c}+\eta/4)$ with $m=250000$ ($2.5\cdot 10^6$ in `--tight-profile`, no `long` overflow in $4m^2 \le 2.5\cdot 10^{13}$). 12 leaves. | **PASS** | `ES-B5` (comment naming `H_0`, `delta`). |
| [`native/homology.h`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/native/homology.h) | 69 | Odd dilation trial Lemma 1 over $1 \le k \le 1.0001$ | Encloses full $p\in[2.5, 2.5001]$ via `hull`; cell endpoints on $[0, \sqrt{29}]$ with `n=1024`; vacuum skip & straddling cell `[0, upper(y)]`; `CHECK(hi==(i+1)^2)` certifies last partial cell vacuum; pointwise radii `.00015 s/29`, `.00002`, `.000015`, `.000025`; cross-checks direct velocity square vs IBP & rejects missing field and $c=0$ at `.100`. | **PASS** | Zero issues. |
| [`native/clock.h`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/native/clock.h) | 252 | 128-bit fixed-point $2^{-40}$ clock & two-label bound Lemma 3 | `dn`/`up` arithmetic shift + `fit()`; `quo`/`dl`/`du` exact floor/ceil for all signs; self-certifying `isqrt` postcondition `x^2 <= q < (x+1)^2`; `rsqrt` outward; `table[0..59392]` + `tau[0..8192]` strictly ordered; certifies $28.65 < R^2 < 28.71$ and $.0999 < \Sigma_k^2 < .1006$; gap-free cover $[0,3/4]\times[24,29]$ (1,097 corner tiles) $\cup$ $[0,29]\times[0,24] \cup [3/4,29]\times[24,29]$ (1,039 bulk tiles); all moving-node derivatives & monotonicities exact; negative control at $(2, 20.75)$ rejects $d=0.005$. | **PASS** | `ES-B1, B2, B4, B5` (defensive sign check / `_Static_assert` type / comment clarity). |
| [`native/velocity.h`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/native/velocity.h) | 149 | Singular velocity majorant & bordered FE Sylvester inertia (Theorem 2) | Exact cover $[0, A]\cup[A, B]\cup[B, S_*]\cup[S_*, R_*]$ (`1362` cells, `1407` interior nodes, `3` border); certifies $R < S_*$, $Y_B < .01$, inner $< .001$, outer $< .20$, outer tail $< .0015$, $M_{i0} < 20$, $.94 + 20/(9\cdot 256^2) + .005 < .95$; exact $z$-binning (`63` + `36` halvings + $2^{-42}$ cap, sum $=1$); exact element mass/stiffness/border integrals; strict zero-excluding pivot checks across all 1,410 pivots yielding 4 negative pivots (nodes 307, 770; moments 0, 1; 5 at `--tight-index` $\tau=.82$). | **PASS** | Zero issues. |
| [`native/edge.c`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/native/edge.c) | 25 | Driver, precision & thread guards, control exit guard | `CHECK(BITS==128||BITS==192)`, `start()`, `CHECK(flint_get_num_threads()==1)` before `finish()`, `CHECK(argc==1)` blocks zero exit on any negative control. | **PASS** | Zero issues. |
| [`native/check.py`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/native/check.py) | 139 | Build, `nm -u`, `otool -L`, rational checks, negative controls, 128=192 comparison | Compiles with `-std=c11 -O3 -Wall -Wextra -Werror -ftrapv -fno-modules -fno-fast-math`; independent `nm -u` verified 64 symbols (0 `libm`); `otool -L` verified ONLY `libflint.24.0.dylib` + `libSystem.B.dylib`; synthetic `_sin` & `libm.dylib` injection tests reject; exact `Fraction` turn/Simpson checks + mutants pass; all 3 negative controls rejected at both 128 & 192 bits. | **PASS** | Zero issues. |
| [`native/edge.log`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_edge_condition_e_and_turnover/native/edge.log) | 23 | Archived certified transcript | Byte-identical to fresh 128-bit and 192-bit builds (`cmp` exit 0); every figure matches `paper/edge.tex` and `paper/homology.tex` identically. | **PASS** | Zero issues. |

---

## 5. Independent Python/`mpmath` Recomputation Comparison Table

All recomputations were executed single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`) from scratch via `scripts/phase_b_mpmath_recompute.py` (`logs/phase_b_mpmath_recompute.log`) using `mpmath` 22-digit adaptive ODE integration (`mp.odefun`, `tol=1e-22`) and independent Legendre–Galerkin discretization of $\mathcal K_k$ on $[0, R]$ with cubic corner grading near $t = 0$ and $b = B_{\max}(t)$.

### A. Certified Enclosure Bounds vs Independent 22-Digit `mpmath` Values

| Quantity | Scale | Archived `native/edge.log` Enclosure | Independent `mpmath` ($k = 1.0$) | Independent `mpmath` ($k = 1.0001$) | Enclosed? |
|---|---|---|---:|---:|---|
| Surface $R^2$ | $1$ | $(28.65,\; 28.71)$ | `28.6789752418831` | `28.6815816195276` | **YES** |
| Threshold $\Sigma_k^2$ | $2^{-40}$ | $[109922735809,\; 110546515153]$ | `110239800534.286` | `110223908260.427` | **YES (centered)** |
| Odd norm square $M$ | $2^{-24}$ | $[356122303,\; 359884360]$ | `358003357.502` | `358013376.735` | **YES (centered)** |
| Odd field square $J_V$ | $2^{-24}$ | $[37559116,\; 37795389]$ | `37677232.566` | `37675290.894` | **YES (centered)** |
| Odd excess ratio $(.0999 M - A)/J_V$ | $2^{-24}$ | $[883158,\; 1012338]$ | `947530.425` (`0.056477`) | `948444.854` (`0.056532`) | **YES (centered)** |
| Uncorrected dilation ($c=0$) at $.100$ | $2^{-24}$ | $[-381156,\; -289349]$ | `-335245.119` (`-0.019982`) | `-334474.079` (`-0.019936`) | **YES (centered)** |
| Central velocity tail bound | $2^{-24}$ | $[7144,\; 7145]$ | `7144.7646` (uniform in $k$) | `7144.7646` (uniform in $k$) | **YES (exact 1-ULP)** |
| Outer velocity tail bound | $2^{-24}$ | $[9900,\; 9901]$ | `9900.1730` (uniform in $k$) | `9900.1730` (uniform in $k$) | **YES (exact 1-ULP)** |

### B. Independent Spectrum of $\mathcal K_k = K^{(k)}(\Sigma_k)$ vs Theorem 2 Bounds

| Index $k$ | Grid $(N_t, N_b, N_{\rm ang}, J_{\max})$ | Basis $M$ | $\lambda_1(\mathcal K_k)$ (Thm 2: $>1.05$) | $\lambda_2(\mathcal K_k)$ (Thm 2: $<0.95$) | $\lambda_3(\mathcal K_k)$ | $\lambda_4(\mathcal K_k)$ | $\|(1-\mathcal K_k)^{-1}\|$ (Thm 2: $<20$) |
|---:|---|---:|---:|---:|---:|---:|---:|
| `1.0` | `(48, 64, 96, 28)` | 14 | `1.37384179` | `0.35023090` | `0.17998861` | `0.10947469` | `2.674928` |
| `1.0` | `(48, 64, 96, 28)` | 22 | `1.37384706` | `0.35023271` | `0.18009544` | `0.11022362` | `2.674891` |
| `1.0` | `(64, 80, 128, 36)` | 18 | `1.37354433` | `0.35023524` | `0.18004937` | `0.11021393` | `2.677058` |
| `1.0` | `(64, 80, 128, 36)` | 22 | **`1.37354532`** | **`0.35023528`** | `0.18005263` | `0.11022329` | **`2.677051`** |
| `1.0001` | `(48, 64, 96, 28)` | 14 | `1.37357682` | `0.35022608` | `0.17997665` | `0.10947084` | `2.676826` |
| `1.0001` | `(48, 64, 96, 28)` | 22 | `1.37358206` | `0.35022789` | `0.18008342` | `0.11022053` | `2.676788` |
| `1.0001` | `(64, 80, 128, 36)` | 18 | `1.37362089` | `0.35023087` | `0.18008348` | `0.11021183` | `2.676510` |
| `1.0001` | `(64, 80, 128, 36)` | 22 | **`1.37362193`** | **`0.35023091`** | `0.18008683` | `0.11022118` | **`2.676502`** |

---

## 6. Isolated Replay Verification (`sh verify/reproduce.sh --higher --with-inputs`)

Executed in a clean copy under `replay/frontier_c_edge_condition_e_and_turnover/` alongside regular copies of all 48 read-only sibling inputs from `verify/INPUTS.sha256` (zero symlinks, zero writes outside the audit directory, `TMPDIR` isolated):
- **Exit code:** `0` (`logs/isolated_replay.log`, duration `1m43s`).
- **Package & input integrity:** `PASS 38 package hashes and 37 evidence bindings`; `PASS 48 read-only input hashes and verbatim contract` (checked at both start and end).
- **Native FLINT/Arb (128-bit & 192-bit):**
  - `nm -u`: 64 imports checked, **0 direct `libm` symbols** (also re-verified by direct independent `cc` + `nm -u` into `phase_b/nm_u_128.txt`).
  - `otool -L`: ONLY `libflint.24.0.dylib` and `libSystem.B.dylib` (`phase_b/otool_L_128.txt`).
  - All 3 negative controls (`--tight-profile`, `--excess-slope`, `--tight-index`) rejected at exit code 2 at BOTH 128 and 192 bits.
  - 128-bit log, 192-bit log, and target `native/edge.log` are **byte-identical** via `cmp`.
- **Wave diagnostic & exact rational start test:** `wave/start.py`, `wave/experiment.py`, and `wave/reconstruct.py` reproduced `wave/reference.log`, `wave/work.dat`, and `wave/start.dat` byte-for-byte (7 mutants + 2 launch mutations rejected).
- **Exact algebraic diagnostics:** `diagnostics/identities.py` reproduced `diagnostics/identities.log` byte-for-byte (all 5 suites + mutants).
- **PDF & TeX verification:** Both independent clean 3-pass builds inside replay AND our separate clean 3-pass `pdflatex` build into `phase_b/pdf_build/` produced **0 TeX warnings, 0 bad boxes, 0 missing characters**, 23 ink/trim-verified pages, 51 distinct labels, 7 bibliography entries, and **byte-identical PDF** via `cmp` (`SHA-256: b04bdae3bd30155b12498d396974fd365ea15887eba9fba5e4b8401b1acd88fa`).

---

## 7. Complete Issue Catalog & Blind-vs-Unblinded Diff

### A. Phase A Blind Issues (Frozen in `blind/BLIND_VERDICTS.md`)

- **Local Repairable Gaps (5 — all internal citation/regularity precision gaps):**
  - `LRG-A1` (`paper/work.tex:40-55`, Thm 6): Finiteness of $A_S, B_S$ and uniform-in-label $w_1 = O_S((1+y^2)^{-1})$ cite only `\cite[analytic matching theorem]{14A}`; should explicitly link to global continuation regularity of `\cite{17B}` on $[0,S]$ (including for cutoffs $D_0 \ge 2$) plus $\nu \in L^\infty(\sigma_\lambda)$ and $\sigma_\lambda(\text{slice}) < \infty$ from `\cite{14A}`. *(Phase B confirmed: 17B Thm 1's proof in `waves.tex:29-31, 449-451, 485-490` supplies the $C^{1,1/8}$ regularity for every fixed $D_0 \ge 2$; purely a missing citation link.)*
  - `LRG-A2` (`paper/work.tex:6-12`, `paper/main.tex:166`, Thm 6): State explicitly $\nu \ne 0$ $\sigma_\lambda$-a.e. and $\nu r_* \in L^\infty(\sigma_\lambda)$ for $0 < \alpha < \infty$, and explicitly note that `\cite[Thm.~1]{17B}` also supplies global continuation for every cutoff $D_0 \ge 2$. *(Phase B confirmed available in 17B `waves.tex`.)*
  - `LRG-A3` (`paper/work.tex:246-249`, Thm 7): State explicitly the coercivity bound $E_1(f-\tilde f)(s) \le L_* y(s)$ and constant $L_* = (1-\gamma)^{-1} \ge 4$ from `\cite[Thm.~8]{17B}`. *(Phase B confirmed exact in 17B `feedback.tex:167, 207, 225-230`.)*
  - `LRG-A4` (`paper/work.tex:260-266`, Sec. 6 closing remark): Note explicitly that for $2n > D_0$, all non-principal arcs $(P,J_0) \ne (2,1)$ in $Y_{2n}$ vanish to strictly higher order than $s^{2n+2}$ so they cannot cancel the driven arc in $Q_{2n}\tilde M_{2n}$.
  - `LRG-A5` (`paper/defect.tex:74-78, 100-105, 146`, Thm 9): For infinite-mode trials, state explicitly $\|\Lambda \tilde f(s)\| < \infty$ on the interval and weighted incoming trace $I(\tilde M) \in L^2_{\rm loc}$ (not merely "ordinary $L^2$ traces") to rule out $\infty - \infty$ in $B(x)T - 4\gamma T^2$.
- **Formal Slips (4):**
  - `FS-A1` (`paper/edge.tex:16`, also `STATUS.md:19`): Undefined symbol $\delta_E$ *(Phase B confirmed absent in both 18A and 17B)*.
  - `FS-A2` (`paper/work.tex:24-27`): Missing quantifier "$T \ge 0$" in finite-window statement \eqref{eq:floor}.
  - `FS-A3` (`paper/work.tex:232-234`): "For any $S$" omits "$S > 0$"; "$m_L$" is defined only in prose outside Theorem 6 (`work.tex:198`).
  - `FS-A4` (`paper/defect.tex:48-50`): Symbol $A_p$ used without local definition; $K(p\omega)$ omits $+i0$.
- **Expositional Slips (13):** `ES-A1` (`transfer.tex:76` misdirected citation "proof of Theorem~\ref{edge:main}" $\to$ Lemma~\ref{edge:clock}), `ES-A2` (`homology.tex:30` "odd orbital harmonics"), `ES-A3` (`homology.tex:9-11,36` forward reference to Lemma 3 & "top eigenvalue" before compactness), `ES-A4` (`main.tex:63,66` $K^{(k)}$ superscript & phase-volume normalization), `ES-A5` (`edge.tex:55-56` $Y_0 < 0$ subcase), `ES-A6` (`edge.tex:155,194-195,292` compressed steps), `ES-A7` (`transfer.tex:134` $|\sqrt s - \sqrt{s_*}| \le \sqrt{|s-s_*|}$), `ES-A8` (`transfer.tex:40,101` dummy variable $v$ & redundant citation), `ES-A9` (`work.tex:3` echo $1 < k \le 1+10^{-4}$), `ES-A10` (`work.tex:10-12` scope of "assertions in this section" vs "Physical meaning"), `ES-A11` (`defect.tex:13,64` overloaded $r$), `ES-A12` (`defect.tex:38-45` compressed subcases in Lemma 8), `ES-A13` (`wave/obstruction.tex:49-60` $t_3 \ge 1/100$ — Phase B confirmed `wave/start.py:45` checks even stronger `t[1] > 1/100`).

### B. Phase B Unblinded Delta (New Issues Discovered Only After Unblinding)

- **Upstream Inherited Local Repairable Gap (1 — NOT an internal 18A defect):**
  - `LRG-B1` (**Upstream pinned 17B** [`spectrum.tex:556, 581-583`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_16b_multibounce_closure/paper/spectrum.tex#L556-L583), copied from 16B `bounce.tex:397-400`): Claims interpolating $A(r')^{-1/2}$ and $(r')^{-1} A^{1/2}(\|KR\|_X+\varepsilon A)^{1/2}$ gives $(r')^{7/10}|F| \lesssim A^{3/5}(\|KR\|_X+\varepsilon A)^{2/5}$; true exponent is $(r')^{9/10}$ (weights $1/5, 4/5$, not $3/5, 2/5$), so $r_x^{17/20}$ in 17B `(3.9)` is insufficient as written. Affects 18A Corollary 5 via 17B Theorem 5; locally repairable in 17B by raising $r_x^{17/20} \to r_x^{9/10}$ without changing $0 < \delta < 1/10$. Zero impact on 18A standalone Theorems 2, 4, 6, 7, 8, 9, 10, 11.
- **Internal Native C & Metadata Defensive/Editorial Slips (7):**
  - `ES-B1` (`native/clock.h:62, 88`): Implicit `E.b.h.l - err >= 0` precondition on C `/2` (holds universally with $127\times$ margin).
  - `ES-B2` (`native/clock.h:10-12`): `_Static_assert((-1L>>1)==-1)` checks `long` rather than `Wide` (`__int128`).
  - `ES-B3` (`native/balls.h:31-32`): Defensive `CHECK(arb_is_finite(x))` absent in `upper`/`lower` (all call sites provably finite).
  - `ES-B4` (`native/clock.h:164-168`): Comment says `Q(xd) <= qd.upper` while `rd` uses `qd.l` (code is doubly sound).
  - `ES-B5` (`native/profile.h:56, 65`, `native/clock.h:242`): Comment naming `H_0`, `delta`; `h(0,29)<0` inferred via `Y(28.71)<0`.
  - `ES-B6` (`STATUS.md:29, 32`): Table omits $D_0 \ge 2$ on Theorem 6 row and $m \ge 3$ on Proposition 10 row.
  - `ES-B7` (`HANDOFF.md:31`): Minor phrasing *"Even the stored norm falls..."* (exits strictly increase stored drop relative to flux drop).

### C. Blind-vs-Unblinded Diff Summary
- **Zero reversals** of any Phase A blind verdict: every internal 18A theorem passed blind review and remained verified after inspecting all native C/FLINT/Arb code, Python diagnostics, wave code, and isolated replay.
- **All Phase A "Pending Phase B" items resolved:**
  1. Native C FLINT/Arb proofs (`homology.h`, `profile.h`, `clock.h`, `velocity.h`, `edge.c`) $\to$ **VERIFIED (0 F/SG/LRG/FS)**.
  2. Rational start checks (`wave/start.py` + `wave/start.dat`, including `ES-A13` stencil check `t[1] > 1/100`) $\to$ **VERIFIED**.
  3. Cross-milestone citations (`17B`, `16B`, `14A`, `v1`, `cross`) $\to$ all normalizations, constants, and 16B Proposition 11 isolation **VERIFIED**; `LRG-A1,A2,A3` confirmed to be citation links to results present in 17B; `FS-A1` ($\delta_E$) confirmed undefined in both 18A and 17B; **1 critical upstream inherited defect (`LRG-B1`) discovered in pinned 17B Theorem 5 (`spectrum.tex:581-583`)**, affecting Corollary 5 only.

---

## 8. UTC Timeline & Target Immutability Confirmation

### UTC Timeline ([`logs/TIMELINE_UTC.txt`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_18a_edge_work_gemini_20261219/logs/TIMELINE_UTC.txt))
- `2026-12-20T03:44:53Z` — Audit start & START SHA-256/stat pinned (39/39 target files)
- `2026-12-20T03:45Z–04:15Z` — Phase A strictly blind audit (all 8 `paper/*.tex` + `wave/obstruction.tex`, 3 parallel blind math auditors, 4 blind single-threaded Python/`mpmath` scripts)
- `2026-12-20T04:15:23Z` — Phase A blind freeze (`blind/BLIND_VERDICTS.md`, mode `0444`, SHA-256 `bfa312d810aaf10569be8f2e21ea9b54ba24d519761d011d9db9a2fc61cc995e`)
- `2026-12-20T04:15:34Z` — Phase B unblinded audit start (native C FLINT/Arb line-by-line audit, cross-milestone audit, wave/diagnostics audit, independent 22-digit `mpmath` recomputation)
- `2026-12-20T04:19:15Z` — Isolated replay start (`sh verify/reproduce.sh --higher --with-inputs`)
- `2026-12-20T04:20:57Z` — Isolated replay finished (`REPLAY_EXIT_CODE=0`)
- `2026-12-20T04:42:11Z` — END SHA-256/stat pinned and verified 100% identical to START; blind freeze SHA-256 re-verified `OK`

### Hash & Isolation Confirmation
- **START vs END SHA-256 ([`START_SHA256.txt`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_18a_edge_work_gemini_20261219/hashes/START_SHA256.txt) vs [`END_SHA256.txt`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_18a_edge_work_gemini_20261219/hashes/END_SHA256.txt)):** **100% BYTE-IDENTICAL (`cmp` exit 0, 39/39 files).**
- **START vs END Stat ([`START_STAT.txt`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_18a_edge_work_gemini_20261219/hashes/START_STAT.txt) vs [`END_STAT.txt`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_18a_edge_work_gemini_20261219/hashes/END_STAT.txt)):** **100% BYTE-IDENTICAL (`cmp` exit 0, 39/39 files — identical sizes, mtimes, and permissions).**
- **Blind Freeze ([`BLIND_FREEZE_SHA256.txt`](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_18a_edge_work_gemini_20261219/hashes/BLIND_FREEZE_SHA256.txt)):** `./BLIND_VERDICTS.md: OK`.
- **Strict Isolation:** Zero git commands executed, zero `/tmp` files written, zero shared registry/handoff updates, target and all sibling directories remained strictly read-only throughout.
