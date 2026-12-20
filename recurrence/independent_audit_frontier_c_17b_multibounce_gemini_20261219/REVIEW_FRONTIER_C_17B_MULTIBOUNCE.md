# Independent Cross-Model Hostile Audit: Frontier C · 17B (`frontier_c_16b_multibounce_closure`)

- **Target Package (Strictly Read-Only):** `recurrence/frontier_c_16b_multibounce_closure/`
- **Audit Workspace:** `recurrence/independent_audit_frontier_c_17b_multibounce_gemini_20261219/`
- **Auditor:** Independent 3rd model family (Gemini Neon XHigh) auditing Codex draft, with 3 parallel blind read-only subagent audits (`waves.tex`, `spectrum.tex`, `feedback.tex` + `main.tex`) and an independent single-threaded blind Python verification suite (`scripts/blind_verify_17b.py`).
- **Audit Protocol:** Strict two-phase blind-then-unblinded audit. Phase A opened **only** `paper/*.tex` and froze + SHA-256 hashed `blind/BLIND_VERDICTS.md` (`b4905ac3dc90d7ee0ccaf744ecad59cc2ba4caf99f200b4a9ef46f5dff7fe6b7`) **prior** to inspecting any unblinded file (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/*`, `diagnostics/*`, `PACKAGE.sha256`, `paper/main.pdf`). Zero `git` commands executed; zero `/tmp` writes; 100% START-to-END target hash and `stat` invariance verified.

---

## Executive Verdict & Severity Counts

| Code | Severity Category | Blind Count | Unblinded Final Count |
|---|---|---:|---:|
| **F** | Fatal flaw (breaks main theorem / unrepairable) | **0** | **0** |
| **SG** | Serious gap (major unverified pillar / non-local repair) | **0** | **0** |
| **LRG** | Local repairable gap (false intermediate inequality with verified self-contained local repair) | **1** | **1** |
| **FS** | Formalization slip (true statement; implicit justification locally closable in 1–4 lines) | **13** | **13** |
| **ES** | Editorial / notational slip (minor wording or quantifier polish) | **9** | **9** |

**Overall Mathematical Assessment: ACCEPT SUBJECT TO 1 MINOR LOCAL REPAIR (LRG-1) + OPTIONAL FS/ES POLISH.**

- **Theorem 1, Lemma 2, and Corollary 3 (`waves.tex`)** are **completely sound** (`F=0, SG=0, LRG=0`): they genuinely discharge 16B's wave hypothesis `(W)` on every fixed finite interval `[0,S]` with uniqueness, exponential summability, and one slow derivative past folded material levels, requiring neither spectral exclusion `(G)` nor `G > 0`.
- **Proposition 4 (`spectrum.tex`)** is **completely sound** (`F=0, SG=0, LRG=0`): trace-norm continuity $O(t\log(2/t))$ and diameter functional continuity $O(\sqrt{t})$ at $k \downarrow 1$ are airtight and numerically confirmed on the $n = 5/2$ polytrope.
- **Theorem 5 (`spectrum.tex`)** has a **TRUE statement** (reducing `(G)` to the single scalar edge trace condition `(E)` at $\Sigma = \Omega(E_0,0)$ and yielding $|z|^2 = \varepsilon^2 - \varepsilon^3\mathcal{H}(s)/N + O_{S,\delta}(\varepsilon^{7/2-\delta})$), **but its proof contains 1 genuine Local Repairable Gap (`LRG-1`)** missed by the author audit (`verify/AUDIT.md`): the claimed force interpolation $(r')^{7/10}|F| \lesssim A^{3/5}(\|KR\|_X + \varepsilon A)^{2/5}$ (`spectrum.tex:583–585`) and eq. `(3.9)` (`\eqref{sp:velocity}`, `spectrum.tex:554–556`) are **algebraically and physically false** as stated (violated by an explicit smooth zero-mass radial density shell by a diverging factor $\varepsilon^{-\delta/8} \to \infty$ for every $\delta \in (0, 1/10)$). Replacing the exponent pair $(3/5, 2/5)$ with the true $(3/10, 7/10)$ interpolation $(r')^{17/20}|F| \lesssim A^{13/20}(\|KR\|_X + \varepsilon A)^{7/20}$ and replacing $H^{9/5}A = o_c(1)$ by $H^{73/40}A = c^{73/40}\varepsilon^{7/40-\delta} = o_c(1)$ (`7/40 = 0.175 > 1/10`) completely repairs the proof in 3 lines with **zero change** to Theorem 5's statement, the $r_x^{17/20}$ weight, or `[16B]` Lemma 4.
- **Proposition 6, Theorem 7, and Theorem 8 (`feedback.tex`)** are **completely sound** (`F=0, SG=0, LRG=0`): every single sign, factor of $2$ and $\pi$, Plancherel power $2\sqrt{\pi}n^{3/2}(v-t_0)$, $\log(2+\sqrt{3})$ threshold, and every explicit integer constant in Theorem 8's finite-cutoff signed criterion (`C=64(1+\sup|c_r|)`, `5x^2`, `24`, `32`, `16\pi^2+1`, `b_*^{\rm err}`, `R_{ab}`) checks out exactly.
- **Reproduction, Packaging & Honesty (`Phase B`):** Isolated `sh verify/reproduce.sh --with-inputs` passed with exit code 0 (`17/17` package hashes, `16/16` evidence bindings, `32/32` read-only input hashes, verbatim contract line 3, all paired diagnostics + rejected controls, 2 clean 3-pass `pdflatex` builds, `0` TeX warnings/bad boxes/missing characters, byte-identical PDF verified both inside `check.py` and via direct `cmp`, `0` stray `.replay.*`/`.work` files). **Zero Rung 7 or O'Neil turnover overclaiming** anywhere in the package (`Rung 7 remains open`).

---

## Full Result-by-Result Verdict Table

| Result | Compiled Ref & Source | Verdict | Findings | Key Independent Verification Notes |
|---|---|---|---|---|
| **Theorem 1** (Continuation on every finite interval) | Thm. 1, eq. `(2.1)`, `waves.tex:10–611` | **PASS** | FS-1..FS-7, ES-1..ES-3 | Discharges `(W)` on every `[0,S]` without `(G)` or `G>0`. Verified `wv:b` smoothly extends across `n=0`, three-tier `J^2/J^3` recursion `(2.10)–(2.14)`, `(2R)^{1/3}` short-interval induction `(2.16)`, exponential restart `(2.17)–(2.19)`, exact `b=e^\tau` dilation symmetry `(err 1.03e-13)`, and `H^{7/4}\hookrightarrow C^{1,1/8}` interpolation. |
| **Lemma 2** (Two bounds for a row of the response) | Lem. 2, eqs. `(2.2)–(2.5)`, `waves.tex:49–128` | **PASS** | FS-1, FS-2, ES-1, ES-2 | Both `p^{-3/8}` (`L^2_1 \to L^2_L`) and `p^{-2}\sqrt{D(p)}` (`L^2_L \to L^\infty`) verified from exact sine formula `r^2(J_j^*)' = -\sin(j\theta)/(\pi j)`, linear-in-`L` squared norm, `\sum_{P|p}P\cdot P^{-5/4}=D(p)`, and variation Cauchy integral with `\beta=\min(k-1,1/32)`. |
| **Corollary 3** (Temporal approximation of the work) | Cor. 3, `waves.tex:612–657` | **PASS** | FS-7 | Unitarity of `1+2iQ_p` on unforced rows isolates `\mathcal{H}'` to `M_2`; `C^1_s(Y_2)` exponential convergence yields `C^2[0,S]` work error `O(e^{-cD_0})` and `C^1_s C^1_{x,v}` field error. |
| **Proposition 4** (Continuity in trace norm at radial edge) | Prop. 4, eq. `(3.1)`, `spectrum.tex:50–191` | **PASS** | ES-4 | `\|\mathcal{K}^{(k)}-\mathcal{K}^{(1)}\|_{\mathfrak{S}_1} \le Ct\log(2/t)` and `\|\mathcal{L}^{(k)}-\mathcal{L}^{(1)}\|_{X^*} \le C\sqrt{t}` verified analytically and on numerical `n=5/2` Lane–Emden polytrope (`R_1=5.355275`, `R_1^2=28.679<29`, `-2B''=Y_+^{5/2}-2Y'>0.013`, `\|G_r-G_{r'}\|_X^2=|1/r-1/r'|`). |
| **Theorem 5** (One endpoint suffices for comparison) | Thm. 5, eqs. `(E)`, `(3.2)–(3.14)`, `spectrum.tex:195–824` | **PASS WITH 1 LRG** | **LRG-1**, FS-8..FS-10, ES-5 | Statement **TRUE**. Point cutoffs `(3.2)`, signed detuning `(3.6)` before norms, non-symplectic clock pushforward `(3.7)–(3.8)` with `\rho=\varepsilon^{1/4}`, moment recovery `(3.14)`, and `\mathcal{E}'` cancellation all exact. **LRG-1** in `(3.9)` (`sp:velocity`), line `584`, and `(3.13)` (`sp:fourier`) has verified 3-line local repair. |
| **Proposition 6** (Interval of strict loss) | Prop. 6, eqs. `(4.1)–(4.2)`, `feedback.tex:23–44` | **PASS** | FS-11, FS-12 | Scattering symmetry `S_2\overline{r_*}=r_*`, work-rate identity `(4.1)`, incoming-detuning bound `|M_2(s)|\le\frac{|\nu|}{2}\int_0^s E_u` (re-derived from first principles & verified numerically), Picard `\sinh(\alpha s)/\alpha`, and `\alpha s = \log(2+\sqrt{3})` all exact. |
| **Theorem 7** (Imposed-wave error obstruction) | Thm. 7, eq. `(4.3)`, `feedback.tex:69–112` | **PASS** | FS-11, ES-6 | Plancherel bounds `2\sqrt{\pi}\|q_1-r_*\|_{L^2}` and `2\sqrt{\pi}n^{3/2}(v-t_0)\|q_n\|_{L^2(0,t_0)}` verified to 8 digits; affine minimization and Fatou yield `\liminf \Delta(s)^2/s \ge 2\lambda\int_D |r_*|^2 d\sigma_\lambda > 0`, killing 16B's imposed test at large `b`. |
| **Theorem 8** (Converging signed feedback test) | Thm. 8, eqs. `(4.4)–(4.5)`, `feedback.tex:157–245` | **PASS** | FS-13, ES-7, ES-9 | Every explicit constant (`L_*`, `C=64(1+\sup|c_r|)`, `T^2-16\pi^2\rho^2`, `5x^2`, `24`, `32`, `b_*^{\rm err}`, `(16\pi^2+1)\rho^2`, `R_{ab}=\pi^{-1}\sqrt{2G(b-a)\mathcal{D}(S)}`, physical rebound `\lambda(\tilde D_{ab}-R_{ab})\varepsilon^3/N`) verified exactly. |
| **Section 5 & Packaging** (Finite checks, scope, contract) | Sec. 5, `main.tex:173–242`, `STATUS.md`, `HANDOFF.md`, `verify/*` | **PASS** | ES-8 | `(3+4i)/5`, `293/77`, and artificial-ray energies `4.839649, 4.834870, 4.828614` (`budget_err <= 1.1e-13`) independently reproduced blind from prose; full `reproduce.sh --with-inputs` passed cleanly; zero Rung 7 / turnover overclaiming. |

---

## Detailed Analysis of LRG-1 (`spectrum.tex`)

### 1. Exact Location & Error
- `paper/spectrum.tex:554–556` (compiled eq. `(3.9)`, `\label{sp:velocity}`):
  $$H^{-1/2}\|r_x^{17/20}\nabla\Omega\cdot Y\|_{L^2(I;L^\infty)} \lesssim \varepsilon^2 + A^{3/5}(H^{-1/2}d_I)^{2/5} + o_c(\varepsilon^2).$$
- `paper/spectrum.tex:575–585`: From the **valid** radial force bound
  $$|F(r')| \lesssim \min\Big\{B_1 := A^{2/3},\; B_2 := A(r')^{-1/2},\; B_3 := (r')^{-1}A^{1/2}D^{1/2}\Big\},\qquad D := \|KR\|_X + \varepsilon A,$$
  lines 583–585 claim *"Interpolation of the first two gives $(r')^{7/20}|F| \lesssim A^{9/10}$ and of the last two gives $(r')^{7/10}|F| \lesssim A^{3/5}(\|KR\|_X+\varepsilon A)^{2/5}$."*
- `paper/spectrum.tex:692–699` (proof of compiled eq. `(3.13)`, `\label{sp:fourier}`): propagates $A^{3/5}(H^{-1/2}d_I)^{2/5}$ and cites $H^{9/5}A = o_c(1)$.

While the first interpolation $B_1^{3/10}B_2^{7/10} = (r')^{-7/20}A^{9/10}$ is exact, the second interpolation is **algebraically false**: for any $\theta \in [0,1]$,
$$B_2^{1-\theta} B_3^\theta = (r')^{-\frac{1+\theta}{2}} A^{1 - \frac{\theta}{2}} D^{\frac{\theta}{2}}.$$
Matching $D^{2/5}$ requires $\theta = 4/5$ (weights $(1/5, 4/5)$), which gives $(r')^{\mathbf{9/10}}|F| \lesssim A^{3/5}D^{2/5}$, **not** $(r')^{7/10}|F|$. (Conversely, weights $(3/5, 2/5)$ give $(r')^{7/10}|F| \lesssim A^{4/5}D^{1/5}$; the text plugged the output exponents $(3/5, 2/5)$ into the $r'$-exponents $(-1/2, -1)$.)

### 2. Explicit Counterexample (Abstract and Physical Radial Density Shell)
For any $\alpha \in [1/2, 1]$ and $D \ge \varepsilon A \gg A^{5/3}$, $\sup_{r'>0} (r')^\alpha \min(B_1, B_2, B_3) = A^{3/2-\alpha}D^{\alpha-1/2}$ is attained at $r' = r_2 = D/A$ (where $B_2 = B_3$).
- **Line 584 ($\alpha = 7/10$):** At $A = \varepsilon^2, D = \varepsilon^3, r' = \varepsilon$, LHS/RHS $= \varepsilon^{-0.2} \to \infty$ (verified to 9 digits in `scripts/blind_verify_17b.py` Test 4[A]).
- **Eq. `(3.9)` (`sp:velocity`, $\alpha = 17/20$, including $+\varepsilon^2$ on the RHS):** Take $\delta \in (0, 1/10)$, $A = \varepsilon^{2-\delta}$, $D = \varepsilon^5 A^{-3/2} = \varepsilon^{2 + 3\delta/2}$ (so $A^{3/5}D^{2/5} = \varepsilon^2$), and $r_2 = D/A = \varepsilon^{5\delta/2}$. Construct the smooth zero-total-mass radial density shell supported on $[r_2/2, r_2]$:
  $$\rho(r) = c_0 r^{-2}\sin\!\left(\frac{2\pi(r - r_2/2)}{r_2/2}\right),\qquad \|\rho\|_{L^2(\mathbb{R}^3)} = A.$$
  Then $\int_{\mathbb{R}^3}\rho\,dx = 0$, the enclosed mass is $m(r) \propto (1-\cos(2\pi t))$ (so $F(r) = 0$ outside $[r_2/2, r_2]$), $\|U\|_X \asymp D$, and $\sup_r r^{17/20}|F(r)| \asymp A^{13/20}D^{7/20} = \varepsilon^{2-\delta/8} \gg 2\varepsilon^2 = \varepsilon^2 + A^{3/5}D^{2/5}$, diverging as $\varepsilon^{-\delta/8} \to \infty$ (verified in `scripts/blind_verify_17b.py` Test 4[B2]: for $\delta = 0.08$, ratio rises monotonically `0.7872 -> 0.8631 -> 0.9464` across $\varepsilon = 10^{-8}, 10^{-12}, 10^{-16}$, matching $\varepsilon^{-0.01}$ exactly).

### 3. Verified Local 3-Line Repair (Preferred — Zero Changes to Theorem 5 Statement or `[16B]` Lemma 4)
Take $\theta = 7/10$ in $B_2^{1-\theta}B_3^\theta$, keeping the exact weight $r_x^{17/20}$ of `[16B]` Lemma 4:
1. **`spectrum.tex:583–585`:** Replace `$(r')^{7/10}|F|\lesssim A^{3/5}(\|KR\|_X+\varepsilon A)^{2/5}$` with `$(r')^{17/20}|F|\lesssim A^{13/20}(\|KR\|_X+\varepsilon A)^{7/20}$`.
2. **`spectrum.tex:555–556` (`(3.9)`) & `spectrum.tex:694`:** Replace `$A^{3/5}(H^{-1/2}d_I)^{2/5}$` with `$A^{13/20}(H^{-1/2}d_I)^{7/20}$`.
3. **`spectrum.tex:699`:** Replace `$H^{9/5}A=o_c(1)$` with `$H^{73/40}A=o_c(1)$`.

**Verification of all affected bounds for every $0 < \delta < 1/10$:**
- Weight transfer $r_x^{17/20} \to (r')^{17/20}$: $\varepsilon^{17/20}A^{2/3} = \varepsilon^{131/60 - 2\delta/3} \le \varepsilon^{127/60} = o(\varepsilon^2)$.
- Internal $\varepsilon A$ piece: $A^{13/20}(\varepsilon A)^{7/20} = \varepsilon^{7/20}A = \varepsilon^{47/20-\delta} \le \varepsilon^{9/4} = o(\varepsilon^2)$.
- Time Hölder on $I$: $H^{-1/2}\|\|KR\|_X^{7/20}\|_{L^2(I)} \le (H^{-1/2}d_I)^{7/20}$ (since $7/10 < 2$).
- Closure in `(3.13)` (`sp:fourier`): By Young with $(20/13, 20/7)$ and $m \le A$,
  $$H^2 m A^{13/20}(H^{-1/2}d_I)^{7/20} = H^{73/40} m A^{13/20} d_I^{7/20} \le (H^{73/40}A)(m + d_I),$$
  and $H^{73/40}A = c^{73/40}\varepsilon^{7/40 - \delta} = o_c(1)$ with strict positive margin $7/40 - \delta > 3/40 = 0.075 > 0$.

*(Alternative repair: keep $A^{3/5}(H^{-1/2}d_I)^{2/5}$ and $H^{9/5}A = o_c(1)$ and raise $r_x^{17/20} \to r_x^{9/10}$ on lines 554, 584, 684, 687 since $r_x^{-9/5}(a')^{-1/2}$ still integrates to $(a')^{-9/10} \in L^1(da')$; Repair 1 is strictly cleaner because it leaves `[16B]` Lemma 4 completely untouched.)*

---

## Catalogue of Formalization Slips (FS — 13) & Editorial Slips (ES — 9)

### Formalization Slips (all mathematically true, locally closable in 1–4 lines)
1. **FS-1 (`waves.tex:25–26, 77, 125–126`):** Uniform boundedness of $A_p^\dagger$ without `(G)` (large-$p$ invertibility from $\|K(p\omega)\|\to 0$ plus finitely many Fredholm index-0 low-$p$ rows) and the 1-line check $\ker A_p^* = \ker P_p \cap \ker T_p \subset \ker T_p$ are left implicit.
2. **FS-2 (`waves.tex:102–120`):** Non-common slices near the circular boundary $b = a$ and upper band edge $x = \Omega_{\max}$ (plus pole-free $j < 0$) are left implicit in Lemma 2's increment bound for $F_j(x)$.
3. **FS-3 (`waves.tex:206, 263, 350, 465`):** Finiteness of $|r_*|_{2,L}$ and $|r_*|_{2,\infty}$ (and kernel-projection invariance of $r_*$) are left implicit from `(1.1)` and Lemma 2.
4. **FS-4 (`waves.tex:244, 249, 325`):** A priori finiteness of $\int_0^S T_{L,d}^2\,dt$ (including $p > D_0$ on the finitely many active rays $P \le D_0$) before the stopping-time bootstrap, and $K \ge 1$ so $\vartheta \ge 1$, are left implicit.
5. **FS-5 (`waves.tex:520–523, 561–576`):** Bochner/Pettis measurability into non-separable $L^\infty$ (valid because $Q_p^{D_0}$ maps separable $L^2(L\,d\sigma_x)$ into a separable closed subspace of $L^\infty$).
6. **FS-6 (`waves.tex:533–543, 555–557`):** $d$-dependence of $C$ in the labelwise $r' = -Cr$ step (polynomial bounds are needed for all $d$, while the exponential trace bound needs only one fixed $d=2$ to obtain a common radius $r_1$).
7. **FS-7 (`waves.tex:598, 637–641`):** Limit labelwise polynomial/$H^2_s$ bounds in Corollary 3's prescribed-wave `(2.21)` (via weak lower semicontinuity or putting $f^* = f^{D_0}$) and $\int_0^S \mathcal{I}_d(M)^2 < \infty$ in uniqueness for solutions in `(W)`.
8. **FS-8 (`spectrum.tex:404–409`):** In `(3.6)`, $\psi = \psi_r = J_0\theta - P\omega t$ varies with $\theta$ inside the orbital integral rather than being fixed (proof holds identically at fixed $s,t,y$ since $\psi_r(\theta,t)$ is independent of $x$ and $y$).
9. **FS-9 (`spectrum.tex:686–687`):** Squaring the multiplier derivative gives $|j\Omega-\zeta|^{-4}$; factoring out $\sup_j|j\Omega-\zeta|^{-2} \le H^2$ yields $H^2\sum r_x^{-17/10}(a')^{-1/2}|j\Omega-\zeta|^{-2} = O(H^3)$, square root $O(H^{3/2})$.
10. **FS-10 (`spectrum.tex:278–280`):** Deleting only the singular central harmonic in `(3.2)` implicitly relies on non-singular harmonics having $O(1)$ gradient near $\xi=0$ (true by smooth one-period resolvent formula).
11. **FS-11 (`feedback.tex:24, 39, 94–101, 117`):** Nonvanishing of $\nu$ a.e. on the principal slice (from `[14A]` clock/twist inputs) is unstated, yet needed in Theorem 7 (both for $\nu^{n+1}|r_*|^2 r_*^n \ne 0$ and for $k_0 > 0$ on $D$) and in Proposition 6 to exclude $\alpha = 0$ in $\sinh(\alpha s)/\alpha$.
12. **FS-12 (`feedback.tex:18`):** Reality of $P_2, T, c, b_*$ (by pericenter symmetry $r(-\theta)=r(\theta)$ and reality of $h$) is unstated when asserting $S_2\overline{r_*} = r_*$.
13. **FS-13 (`feedback.tex:199–236`):** Extending the half-line energy identity and continuity of $s \mapsto y(s)$ from finite-$D_0$ smooth-$\chi$ truncations (`waves.tex`) to the uncut full solution $f$ and piecewise-linear $b_n \in W^{1,\infty}(\mathbb{R}\setminus\{0\})$ in Theorem 8 is left implicit (valid via $E_{L,3}(f) < \infty$ and continuity of $b_n$ at $|\eta|=|n|$, or passage from $f^{D_0}-\tilde f$).

### Editorial Slips (9)
- **ES-1 (`waves.tex:94–95`):** Verbal omission of already-factored-out $j^{-2}\asymp p^{-2}$ in `(2.5)` explanation.
- **ES-2 (`waves.tex:101`):** Loose factor $(1+|j|)$ in Lemma 2 increment bound (actual derivation yields $O(h^\beta)$).
- **ES-3 (`waves.tex:229–234`):** Implicit $T_1 \le T_L$ (from $L \ge 1$) in `(2.11)`.
- **ES-4 (`spectrum.tex:136–150`):** Implicit treatment of $j=1$ off the corner neighborhood in Proposition 4 (same bound as $j\ge 2$).
- **ES-5 (`spectrum.tex:23–25`):** Phrasing of "missing direction has dimension at most one" (means $\operatorname{codim}_{\ker A(\Sigma)}(\ker A(\Sigma)\cap\ker\mathcal{L})\le 1$).
- **ES-6 (`feedback.tex:66`):** Unintroduced ray subscript $r$ in $B_r(s)$.
- **ES-7 (`feedback.tex:208–209`):** "direct differentiation" for piecewise-linear $b_n$ (piecewise differentiation).
- **ES-8 (`main.tex:189`):** Implicit reuse of $P_2=2, T_2=1$ in the `293/77` forced-row check.
- **ES-9 (`feedback.tex:171, 187–190`):** Quantifier scope ($S$ fixed vs quantified over $S, D_0$) in the final equivalence sentence of Theorem 8.

---

## Independent Blind Python Verification (`scripts/blind_verify_17b.py`)

Executed single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit dir; full log in `logs/blind_verify_17b.log`):
1. **Test 1 (`waves.tex`):** Verified `(2.2)` divisor sums for $R=2\dots 20000$ ($\sum_{p\le R} D(p)/p / \log(2R) \le 3.151 < \zeta(5/4)\approx 4.595$), tail bounds for $b\in\{0.5, 1, 2, 4\}$, Lemma 2 rational exponents, `(2.9)` multiplier difference across ALL sign combinations including $n=0$ and sign flips (smooth max `1.671`, Theorem 8 piecewise-linear max `0.871 <= gamma = 0.9 < 2`), and 1D Sobolev interpolation (`7/4 > 13/8`).
2. **Test 2 (`waves.tex` dilation + `feedback.tex` Prop. 6):** Verified nonlinear cylinder dilation symmetry $u^\tau(s,\psi,y) = b u(bs,\psi,y/b)$ to `1.03e-13` and $M_m^\tau(s) = b^2 M_m(bs)$ to `3.4e-14`/`4.8e-15`; verified our blind-derived exact incoming-detuning integral formula (`diff <= 8.4e-4` at 40 midpoint steps) and $|M_m(s)| \le \frac{1}{2}m|\nu|\int_0^s E_u$.
3. **Test 3 (`spectrum.tex` Prop. 4):** Solved $n=5/2$ Lane–Emden polytrope ($R_1 = 5.355275$, $R_1^2 = 28.678976 < 29$), verified $-2Y'(s)$ integral identity (`2.91e-9`), $-2B''(s) = Y_+^{5/2} - 2Y'(s) \ge 0.01318 > 0$ (`err 8.53e-6`), $O(t)$ profile/radius convergence at $t = 10^{-2}, 10^{-3}, 10^{-4}$, $\|G_r - G_{r'}\|_X^2 = |1/r - 1/r'|$ (`<1e-7`), and $O(t\log(2/t))$ corner integral.
4. **Test 4 (`spectrum.tex` LRG-1 & Repair):** Demonstrated exact $\varepsilon^{-0.2}$ divergence of line 584, exact $\varepsilon^{-\delta/8}$ divergence of eq. `(3.9)` both abstractly and on a smooth zero-mass radial shell, verified all 3 exponents of Repair 1 (`17/20; 13/20, 7/20; H^{73/40}A`), and verified all other 10 exponent chains in `spectrum.tex` at $\delta = 1/10$.
5. **Test 5 (`feedback.tex`):** Verified general matrix scattering unitarity $S_2^* S_2 = I$ (`1.7e-15`), $S_2\overline{r_*}=r_*$ (`6.8e-16`), exact flux identity (`0.00e+00`) + negative controls ($I-2iQ_2$ defect `12.38`, wrong conjugation defect `0.456`), $\cosh(\log(2+\sqrt{3})) = 2$ (`-2.2e-16`), Theorem 7 Plancherel constants to 8 significant digits (`0.86747075` and `2.83637075`), and Theorem 8 skew/trial-source algebraic bounds (`max ratios 0.556, 0.310 <= 1`).
6. **Test 6 (`main.tex` Sec. 5):** Independently reproduced `(3+4i)/5`, `293/77`, and the artificial-ray test (`4.839649`, `4.834870`, `4.828614`, diffs `<= 1.6e-7`, budget errors `<= 1.1e-13 < 10^{-9}`, reversed-jump rejection defect `2.715`) blindly from prose alone!

---

## Blind-vs-Unblinded Diff

| Aspect | Phase A (Strictly Blind) | Phase B (Unblinded) | Diff / Impact |
|---|---|---|---|
| **Severity counts** | `F=0, SG=0, LRG=1, FS=13, ES=9` | `F=0, SG=0, LRG=1, FS=13, ES=9` | **Zero verdict changes.** |
| **LRG-1 (`spectrum.tex:554–556, 583–585, 692–699`)** | Caught independently by both main auditor & Spectrum subagent; counterexample verified numerically. (Note: in frozen `blind/BLIND_VERDICTS.md` we did not yet know compiled PDF eq. numbers; unblinding `main.aux` confirmed `\eqref{sp:velocity}` is compiled eq. `(3.9)` and `\eqref{sp:fourier}` is `(3.13)`.) | **Not caught** by `verify/AUDIT.md`, `HANDOFF.md`, or `diagnostics/exact.py`. | **Substantive cross-model audit value-add:** caught an arithmetic interpolation error & false displayed estimate that passed the author audit. |
| **Artificial-ray lattice check (`main.tex:209–221`)** | Independently deduced integer detuning lattice `\eta_k = kh` and matched `4.839649, 4.834870, 4.828614` to `<= 1.6e-7` (`budget_err <= 1.1e-13`). | Confirmed `diagnostics/flux.py` uses exact integer lattice `j in [0, n-1]` crossing `0` and produces identical output byte-for-byte. | **Exact blind-to-code agreement.** |
| **Scope, Honesty & Contract** | Verified `main.tex` explicitly states `(E)` is open, no physical turnover pair is found, `S` is fixed finite, and **Rung 7 remains open**. | Confirmed `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md` match `main.tex` faithfully with verbatim contract line 3 and `unfiled: true`, `review.status: pending`. | **Zero overclaiming anywhere.** |

---

## Phase B: Isolated Replay & Integrity Verification

All checks ran inside `replay/` mirroring relative paths of `frontier_c_16b_multibounce_closure/` plus the 32 read-only sibling files from `verify/INPUTS.sha256` (zero writes outside audit dir):
- **Isolated `sh verify/reproduce.sh --with-inputs`:** **EXIT CODE 0** (`logs/reproduce.log`):
  - `PASS 17 package hashes and 16 evidence bindings` (pre- and post-run)
  - `PASS 32 read-only input hashes and verbatim contract` (pre- and post-run)
  - `diagnostics/exact.py`: all 7 rational checks PASS, all 7 altered controls REJECT, `293/77` and `24-shell singular lower sum = 9`, byte-identical to `diagnostics/exact.log`
  - `diagnostics/flux.py`: all 3 lattice runs PASS (`4.839649, 4.834870, 4.828614`, error `< 1e-9`), reversed jump REJECT, byte-identical to `diagnostics/flux.log`
  - Two consecutive clean 3-pass `pdflatex -no-shell-escape` builds: auxiliary files stable between pass 2 and pass 3, **0 warnings, 0 bad boxes, 0 missing characters**, 24 pages with text, raster ink, and clear trim margins, 58 distinct TeX labels, 5 bibliography entries, both matching `paper/main.pdf` byte-for-byte (`67d04a6322b2a080ec681820c080aa4a85816620dd6a7eeaccb0d490db3e9467`)
  - **Zero stray `.replay.*` or `.work` directories** left behind.
- **Direct read-only manifest & explicit `cmp` cross-check:**
  - `shasum -a 256 -c PACKAGE.sha256` on target: **17/17 OK** (exit 0, `logs/package_sha256_check.log`)
  - `shasum -a 256 -c verify/INPUTS.sha256` on target: **32/32 OK** (exit 0, `logs/inputs_sha256_check.log`)
  - Direct 3-pass `pdflatex` into `replay/direct_pdf_cmp/` + `cmp` against archived `paper/main.pdf`: **EXIT CODE 0 (byte-identical)**, `FINAL_TEX_WARN_COUNT=0`.

---

## UTC Timeline (`logs/timeline.log`)

| UTC Timestamp | Milestone |
|---|---|
| `2026-12-20T02:53:20Z` | `START_AUDIT` — Audit directory initialized; START SHA-256 and `stat` pinned for all 18 target files. |
| `2026-12-20T02:53Z–03:18Z` | Phase A strictly blind: read all 4 `paper/*.tex` modules line by line; ran 3 parallel blind hostile subagents; wrote & ran `scripts/blind_verify_17b.py` (all 6 tests passed; LRG-1 & physical counterexample verified). |
| `2026-12-20T03:18:54Z` | `BLIND_FREEZE_COMPLETE` — Wrote, `chmod 444`'d, and SHA-256 hashed `blind/BLIND_VERDICTS.md` into `hashes/BLIND_FREEZE_SHA256.txt`. |
| `2026-12-20T03:19:01Z` | `PHASE_B_UNBLIND_START` — Unblinded `STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/*`, `diagnostics/*`. |
| `2026-12-20T03:19:38Z` | `ISOLATED_REPLAY_START` — Copied target + 32 sibling inputs into `replay/` and launched `sh verify/reproduce.sh --with-inputs`. |
| `2026-12-20T03:19:43Z` | `ISOLATED_REPLAY_END_RC_0` — Full serial offline replay passed with exit code 0 and zero stray files. |
| `2026-12-20T03:19:59Z` | `DIRECT_CMP_AND_HASH_VERIFY_DONE` — Direct `PACKAGE.sha256` (17/17), `INPUTS.sha256` (32/32), 0 final TeX warnings, and explicit `cmp` byte-identical PDF verified. |
| `2026-12-20T03:20:22Z` | `END_HASH_VERIFY_SHA0_STAT0_BLIND0` — END SHA-256 and `stat` pinned and confirmed 100% identical to START; `BLIND_FREEZE_SHA256.txt` re-verified OK. |

---

## Cryptographic Integrity Tables

### Blind Freeze Digest (`hashes/BLIND_FREEZE_SHA256.txt` & `hashes/BLIND_SCRIPTS_SHA256.txt`)

| File | SHA-256 | Post-Audit Check |
|---|---|---|
| `blind/BLIND_VERDICTS.md` | `b4905ac3dc90d7ee0ccaf744ecad59cc2ba4caf99f200b4a9ef46f5dff7fe6b7` | `OK` (unchanged, `chmod 444`) |
| `scripts/blind_verify_17b.py` | `328022a0d8e62e4a4282d8d7fc39e922b3c6ef8eb78247cb5ea38b6455a7cce8` | Verified |
| `logs/blind_verify_17b.log` | `1e5aee69c494c288f2828c0d3e3e2905a08d839eae9e7ba319304cbd5db3c7d6` | Verified |

### Target Package START vs END SHA-256 & `stat` Table (18/18 Files 100% Identical)

`diff -u hashes/START_SHA256.txt hashes/END_SHA256.txt` → exit 0 (empty); `diff -u hashes/START_STAT.txt hashes/END_STAT.txt` → exit 0 (empty).

| File (in `recurrence/frontier_c_16b_multibounce_closure/`) | Size (bytes) | mtime (epoch) | START = END SHA-256 | Status |
|---|---:|---:|---|---|
| `./HANDOFF.md` | 7258 | 1797734112 | `793e8433b824a6846e3666e6574683518bb2272e7ff79d1a6010267400eda565` | IDENTICAL |
| `./PACKAGE.sha256` | 1416 | 1797734247 | `2abe2c7c76d46477eb4548ef83edc52ceb86754393d19f180c9d167a0e9f6c74` | IDENTICAL |
| `./STATUS.md` | 6071 | 1797734066 | `2f9155562e9d64adc0b677756c147a4240606f29de1b89c48ec9938396afef9e` | IDENTICAL |
| `./diagnostics/exact.log` | 519 | 1797733200 | `d00f53b16b11f9636b3c8efd42e93752f6db055be3732a954c07a59450d0b05d` | IDENTICAL |
| `./diagnostics/exact.py` | 2918 | 1797733200 | `dc38d9c7f5b1eb16cdb2c9addfa02d1aafe57b55397c861b4819b02d63ae4cf5` | IDENTICAL |
| `./diagnostics/flux.log` | 287 | 1797733201 | `459a50d5ddd58e971c95bd415deb0308af8c80491e1082fa754ea09b57edd294` | IDENTICAL |
| `./diagnostics/flux.py` | 2658 | 1797733200 | `bb4dfeefc7b527de226cc655e20285a912058f4adc51b98388f4255fca65ef28` | IDENTICAL |
| `./milestone.json` | 9424 | 1797734247 | `fceba0e519df2ec7e1b31fd39e4981cb376591d1651240f86823cf66b34a5fbb` | IDENTICAL |
| `./paper/feedback.tex` | 11014 | 1797732954 | `dd5ee22998da9710b3f748c4873f36b0a4284f2ec7133334182c377e53f867ae` | IDENTICAL |
| `./paper/main.pdf` | 502948 | 1797733778 | `67d04a6322b2a080ec681820c080aa4a85816620dd6a7eeaccb0d490db3e9467` | IDENTICAL |
| `./paper/main.tex` | 11702 | 1797733767 | `570d555434cf3aedc4490031fb3fe11553b51c612c42975b6aed49af9d288e9f` | IDENTICAL |
| `./paper/spectrum.tex` | 37198 | 1797733695 | `fd691b02ea3a6abfbc124b477e40dd08dcf215989481f7c5bc9040f885f4c480` | IDENTICAL |
| `./paper/waves.tex` | 28443 | 1797732940 | `cf6852e644d6b32a449514920d3025d6a1edaede0513f2261ad4b7044cdac98e` | IDENTICAL |
| `./verify/AUDIT.md` | 5714 | 1797734196 | `da00b62533ef989d2d6df04a113b8772bbec5d7055ee7dc03d6b4b41c4913334` | IDENTICAL |
| `./verify/INPUTS.sha256` | 3935 | 1797733685 | `b64296dfb59708b0cd4ccfda4a1af04919e5817f42cbecb1d927457000f4d978` | IDENTICAL |
| `./verify/build.log` | 273 | 1797733778 | `6552ac3ea28b732ed1a1ba719d2b92a63d0e5bc666b43f9e2f4e62287de966f6` | IDENTICAL |
| `./verify/check.py` | 7465 | 1797733695 | `1f807cb7de7b9e504337ef1eef521b0214b34e123234dda98ea4212eed58668f` | IDENTICAL |
| `./verify/reproduce.sh` | 298 | 1797733134 | `55924912116f8a7c9dc9a8b554b2a05ff6d5d4a7c7cbb6bd946b31529cb70f0d` | IDENTICAL |
