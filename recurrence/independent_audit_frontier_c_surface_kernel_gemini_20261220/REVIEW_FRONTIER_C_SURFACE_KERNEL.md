# Strict Blind Hostile Cross-Model Audit Report: `recurrence/frontier_c_k2_surface_kernel_test/`

- **Package Audited:** `recurrence/frontier_c_k2_surface_kernel_test/` (*Frontier C / 15D — Two flight times and stationary selection at index two*, Codex draft dated 19 December 2026)
- **Independent Auditor:** 3rd independent model family (Gemini, high-reasoning audit pass) auditing Codex
- **Audit Mode:** Strict blind hostile Phase A (`paper/*.tex` ONLY) with SHA-256 freeze prior to Phase B unblinding and isolated replay
- **Audit Directory:** `recurrence/independent_audit_frontier_c_surface_kernel_gemini_20261220/`
- **Overall Verdict:** **PASS WITH 1 LOCALLY REPAIRABLE GAP (LRG-1 in Corollary 16 / `cor:cup-gap`). ZERO Fatal (F) defects, ZERO Serious Gaps (SG), ZERO Rung 7 overclaiming, 100% reproducible byte-identical PDF & closed-inventory replay, and 100% target hash/stat invariance.**

---

## 1. Executive Severity Tally (Blind vs. Final)

| Code | Severity Definition | Blind Count (Phase A Frozen) | Final Count (Phase B Unblinded) | Delta (Final − Blind) |
|---|---|---:|---:|---:|
| **F** | Fatal (false theorem / unfixable proof breakdown) | **0** | **0** | 0 |
| **SG** | Serious Gap (major unproved load-bearing claim / structural hole) | **0** | **0** | 0 |
| **LRG** | Locally Repairable Gap (missing/invalid step, fixable locally without altering theorem) | **1** | **1** | 0 |
| **FS** | Formal Slip (minor precision, quantifier order, omitted constant dependence, mild compression) | **10** | **10** | 0 |
| **ES** | Editorial / Stylistic (clarity, wording, signposting; zero mathematical impact) | **6** | **6** | 0 |

**Headline Assessment:**
1. **Mathematical Soundness:** Every core argument across all 7 TeX modules (2,460 lines, 31 pages, 17 numbered results + Remark 18, 34 labeled equations) was audited line-by-line from first principles and cross-checked with fresh single-threaded exact-rational and numerical ODE/contour scripts. All major analytic constructions — including the $k=2$ ($p=7/2$) real blowup continuation and rational barriers $C_- > 9/50 > C_+$, the two double-circuit flight periods $P_j = Q_j^5 b_j$, the imaginary-ray large minima and noncommuting degree-5 return holonomy, the iterated-commutator distortion recursion and partial-word tree bounds, the $\mathbb{C}^2$ uniqueness set, the oriented reading separation and outer-turn linear independence, the uniform Cartesian shear bound $Z_t = (-1)^n \exp(n C_0 [L]_\times) Z_{t-nT}$, the maximal-function / stopping-time / Sobolev population bounds and optimal prescribed-force $d^{5/2}$ scaling, the noncrossing weak/strong scattering and free mixing, the virtual-measure absorption for spherical interior means, and the independent half-line iterated-forward-difference selection proof — are **mathematically sound**.
2. **One Genuine Locally Repairable Gap (`LRG-1`):** In Corollary 16 (`cor:cup-gap`, `paper/sphericalmean.tex:231-243`), the analytic continuation from the shrinking interval $I_h = \{c_1 h \le r^2 Y(0) \le c_2 h\}$ to a fixed interior interval $I$ omits two essential steps: (a) passing first to a **whole-line late limit** before convolving with a nonzero compact-frequency Schwartz kernel (whose physical-time support is all of $\mathbb{R}$, not $[0,\infty)$), and (b) explicitly invoking the **oriented (spherical-polynomial) readings `\eqref{eq:angle-read}`** (checking holomorphy and bounded imaginary parts of $\phi_y(r)$ away from $r=0$) so as to identify the full 3D noncrossing spatial density (not merely its spherical average) before invoking Theorem 15 (`thm:cup-spherical`). Both repairs are purely local (3–4 sentences) and require zero changes to the corollary statement.
3. **Zero Rung 7 Overclaiming:** Both `paper/main.tex` (Abstract, Section 1, Section 8 "The seven checks") and all unblinded package records (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`) explicitly declare **Rung 7 remains open**, clearly label all future-decay and sublevel hypotheses as unproved conditional assumptions, separate prescribed-force sharpness from self-consistent dynamics, and keep `milestone.json` unfiled with `review.status = "pending"`.
4. **Isolated Replay & Byte-Identical Reproduction:** `sh verify/reproduce.sh --with-inputs` passed 100% inside isolated `replay/` mirroring read-only sibling paths: 21/21 closed local hashes, 10/10 read-only input hashes, verbatim Line 3 contract match, byte-identical diagnostic logs with all corrupted controls rejected, 0 final TeX warnings / bad boxes across 3 passes, and **byte-for-byte identical PDF** (`de4ff0fec9b343ec7c76d55ab702470268ab8d453549fc2c68de1c78b5206ad8`) confirmed both by `replay.py` and standalone `cmp -l`.

---

## 2. Full Result-by-Result Verification Table (All 17 Numbered Results + Context)

Equation numbering follows the compiled PDF (`verify/build.log`: 34 labeled equations across Sections 2–7: `2.1`–`2.10`, `3.1`–`3.4`, `4.1`–`4.7`, `5.1`–`5.6`, `6.1`–`6.2`, `7.1`–`7.5`).

| # | Result / Label | Page | Source File & Lines | Labeled Eqs Covered | Blind Verdict | Final Verdict | Independent Verification Summary |
|---:|---|---:|---|---|---|---|---|
| — | Sec. 1 & Sec. 8 (Setting, Seven Checks) | 1, 30–31 | `paper/main.tex:1-170` | — | **PASS** (`ES-1`) | **PASS** (`ES-1`) | Accurate scope, zero Rung 7 overclaim, verbatim contract clause verified in Phase B. |
| 1 | **Theorem 1** (`th:trace-dyn`) — Separation at nonzero temporal frequencies | 2 | `paper/trace.tex:25-39, 255-339` | `(2.1)`, `(2.2)`, `(2.9)` | **PASS** (`FS-2`, `ES-2`) | **PASS** (`FS-2`, `ES-2`) | Fourier convention $\widehat H(\lambda)=\int e^{-i\lambda t} H(t)\,dt$, $C^2_\lambda$ pushforward `(2.9)`, leg sign separation, and countable dense frequency tests verified. |
| 2 | **Lemma 2** (`lem:t-blow`) — Passage through a real blowup | 3 | `paper/trace.tex:76-207` | `(2.3)`–`(2.7)` | **PASS** (`FS-1`) | **PASS** (`FS-1`) | All rational identities ($A=\frac{24}{65}, B=\frac{88}{325}, D=\frac{32}{169}, C=\frac{9}{50}, d_\pm, g_\pm$, discriminant margins, $u=1$ barriers, $w_+(u)$ Taylor $c_7=-\frac{27}{400}<-\frac{7}{200}$) verified exactly via `Fraction`; independent DOP853 continuation confirms $R=9.535805$, $r_p=1.047772$, $r_2=0.055141$, $a_2=40.3524$, $C_-=0.323345 > 0.18 > C_+=0.102450$. |
| 3 | **Lemma 3** (`lem:t-period`) — Flight periods | 5 | `paper/trace.tex:209-253` | `(2.8)` | **PASS** (`FS-1`) | **PASS** (`FS-1`) | Winding $=2$ restores $v_y$ and cancels connectors; residue at $m=5$ verified symbolically and by direct complex contour ODE integration around both $r_1=R$ and $r_2$ (monodromy error $\le 5\times 10^{-14}$, $\mathrm{Re}\,\Delta\tau \le 5\times 10^{-13}$). |
| 4 | **Proposition 4** (`prop:t-limit`) — Stationarity of each late limit | 7 | `paper/trace.tex:341-532` | `(2.10)` | **PASS** (`ES-2`) | **PASS** (`ES-2`) | $P''(s)=\frac12(4\pi\rho_*+m_*/r^3)>0$ with $P'''<0$, $T_z>0$, noncrossing mixing, Lipschitz outer-flight flux pullback, and $B\le C H d^{5/2} B$ in $L^\infty_{t,x}$ verified. |
| 5 | **Theorem 5** (`th:static`) — Static injectivity | 9 | `paper/static.tex:10-34, 346-451` | `(3.1)` | **PASS** (`FS-3`, `ES-3`) | **PASS** (`FS-3`, `ES-3`) | Trimming at $W=1$ with $|W|\ge 1$, uniform $|1/Y|+|1/(r^2Y)|$ bound, distinct accumulating germs $Y_{n_k}\to Y_0$, generic-$r$ 1-variable identity theorem, mixed moments, and Stone–Weierstrass verified. |
| 6 | **Lemma 6** (`lem:s-min`) — Large minima on the imaginary ray | 9 | `paper/static.tex:35-94` | — | **PASS** | **PASS** | Descending $\eta=-1$ comparison against $s^{-18}P_-$, integral formula for $C_\eta(m)-C_\eta(m')$, and strict growth of $C_-(m)-C_+(m)$ verified; independent ODE continuation confirms $m_1=0.736593 < m_2=1.217489 < m_3=1.614186$. |
| 7 | **Lemma 7** (`lem:s-hol`) — Two noncommuting returns | 10 | `paper/static.tex:96-190` | `(3.2)` | **PASS** | **PASS** | Exact rational verification of $A=\frac{8a}{13}, B=\frac{36a}{13}, C=h+\frac{4a^2}{13}$, $H_1,H_2,H_3$, $J^3$ coeff $\frac{4aB^2}{27}=\frac{5184}{21125}$, $(1+\frac{5BJ_\gamma}{18}x)^{18/5}$, rotation $\zeta=e^{4\pi i/9}$, and degree-5 commutator $2\beta\delta(\zeta-\zeta^3)$; independently verified via complex DOP853 integration (`err = 2.03e-16` on rotation symmetry, `2.07e-2` rel err on commutator at $|x|=0.005$). |
| 8 | **Lemma 8** (`lem:s-comm`) — Uniform control of iterated commutators | 11 | `paper/static.tex:192-299` | `(3.3)`, `(3.4)` | **PASS** | **PASS** | Fibonacci degrees $k_n=k_{n-1}+k_{n-2}-1$, partial-word 4-ary tree bound ($\le 4\sum E_j \le 6\sum E_j$), exact integral difference formula for $p_n(z)$, distortion recursion `(3.4)`, and summable excess factors verified. |
| 9 | **Lemma 9** (`lem:s-unique`) — Uniqueness set for two complex variables | 13 | `paper/static.tex:301-344` | — | **PASS** (`ES-3`) | **PASS** (`ES-3`) | Variation identity $\frac{d}{dW}\log(p\,\partial_D p)=a\frac{dt}{dW}$, $e^{aq_n}=(1+p_n/z)^{-23/5}(1+p_n')$ verified symbolically and numerically (`6.36e-10` residual); $|q_n/p_n|\asymp k_n$ contradiction holds (including degree-0 $L_m$). |
| 10 | **Theorem 10** (`th:oriented`) — The oriented reading at $k=2$ | 14 | `paper/oriented.tex:1-250` | `(4.1)`–`(4.7)` | **PASS** (`FS-4`, `FS-5`, `FS-6`, `ES-4`) | **PASS** (`FS-4`, `FS-5`, `FS-6`, `ES-4`) | Frame signs ($-\sigma\phi_y$, $G_{+,j}+G_{-,-j}=0$), ODE `(4.3)`, leading period `(4.4)` verified numerically (`0.66%` / `0.57%` at $\xi=5\times 10^{-3}$, ratio $B/T$ vs $X_z$ to `9.4e-4`), conjugate-backward paths, polynomial separation `(4.6)`, scaling `(4.7)`, Stone–Weierstrass, and outer-turn linear independence verified. |
| 11 | **Lemma 11** (`lem:cup-shear`) — Uniform sensitivity | 18 | `paper/coupling.tex:17-84` | — | **PASS** | **PASS** | $P''\in C^2([0,R^2])$ for $1<k<7/2$, exact Jacobian $-\frac14 P''(a)^2$ at $h=0$, rotation identity $Z_t=(-1)^n\exp(nC_0[L]_\times)Z_{t-nT}$ verified numerically on 3D moderate-$\ell$ (`1.68e-10`) and near-radial (`2.59e-12`) orbits, and sharpness verified. |
| 12 | **Theorem 12** (`thm:cup-force`) — Interior leakage & outer feedback (+ sharpness) | 19 | `paper/coupling.tex:85-169` | `(5.1)`–`(5.3)` | **PASS** (`FS-7`) | **PASS** (`FS-7`) | Midpoint-ball maximal bound, Poisson duality, global `(5.1)`, interior stopping-time + $L^{6/5}$ Sobolev `(5.2)`, excursion `(5.3)`, and optimal prescribed-force $d^{5/2}$ scaling verified. |
| 13 | **Theorem 13** (`thm:cup-scatter`) — Scattering on all noncrossing orbits | 20 | `paper/coupling.tex:171-349` | `(5.4)`, `(5.5)` | **PASS** (`FS-8`, `ES-5`) | **PASS** (`FS-8`, `ES-5`) | Action-angle chart, exit volume $C_K L_S^2$, weak-star limits under `(5.4)`, backward-Gronwall strong $L^1$ convergence under `(5.5)`, circular epicyclic/angular free mixing, and $s\log(e/s)$ space-time modulus verified. |
| 14 | **Corollary 14** (`cor:cup-diameter`) — Late fields with unrestricted angular momentum | 22 | `paper/coupling.tex:351-526` | `(5.6)` | **PASS** | **PASS** | Osgood/Yudovich uniqueness from $s\log(e/s)$, virtual measures $\mu^i_\pm$, exterior frame signs, complex turn loop ($k\in\{3/2,5/2\}$ or margin $R-a\ge\eta_0$), and `(5.6)` verified. |
| 15 | **Theorem 15** (`thm:cup-spherical`) — Selection from a spherical interior mean | 24 | `paper/sphericalmean.tex:1-207` | `(6.1)`, `(6.2)` | **PASS** (`FS-9`, `ES-5`) | **PASS** (`FS-9`, `ES-5`) | Exact sign match between `(6.2)` and virtual measure test ($2\pi^2$ prefactor), frozen spherical field $\bar F=\Pi F^1(0)$, Lipschitz absorption $B\le C H d^{5/2}B$, identification, and arbitrary-mean bound `(6.1)` verified. |
| 16 | **Corollary 16** (`cor:cup-gap`) — Launch with both small and large angular momenta | 26 | `paper/sphericalmean.tex:209-244` | — | **PASS WITH LRG-1** | **PASS WITH LRG-1** | Core pinning from $V(b)<E_c-h$ ($\kappa>L+2R^2$), noncrossing gap $\ell\ge L'h$, and shrinking interval $I_h$ verified numerically; proof omits two locally repairable steps (`LRG-1`, lines 231–243). |
| 17 | **Theorem 17** (`th:selection`) — Selection at the pure index two (half-line) + Remark 18 | 27–30 | `paper/selection.tex:1-287` | `(7.1)`–`(7.5)` | **PASS** (`FS-10`, `ES-6`) | **PASS** (`FS-10`, `ES-6`) | Rapid $L^\infty$ bound, noncrossing scattering, filtered comparisons `(7.2)`–`(7.4)`, harmonic measure + 3-circles propagation, iterated forward-difference identity `(7.5)` verified numerically to `7.65e-12`, backward integration, and $(P_1^2,P_2^2)$ moment uniqueness verified. |

---

## 3. Detailed Defect Ledger

### Locally Repairable Gaps (`LRG = 1`)

- **`LRG-1` (`paper/sphericalmean.tex:231-243`, Proof of Corollary 16 / `cor:cup-gap`):**
  Two linked steps are omitted in the analytic continuation from the shrinking interval $I_h = \{c_1 h \le r^2 Y(0) \le c_2 h\}$ to a fixed compact interior interval $I \subset (0, R)$:
  1. *Passing to a whole-line late limit prior to compact-frequency time-smoothing:* Lines 232–238 convolve the vanishing core reading on $I_h$ with a Schwartz kernel of compact Fourier support. Because any nonzero compact-frequency kernel is entire and cannot have compact support in physical time, exact vanishing of the convolution requires the unsmoothed core reading to vanish on the **entire real time line $\mathbb{R}$**, not merely on $[0,\infty)$ (arbitrary negative-time extensions of crossing traces for $f(t)$ would contaminate the convolution).  
     *Local repair:* State explicitly at line 232 that one works on any whole-line late limit $f^1$ (which exists by Theorem 13 / Corollary 14 since core pinning trivially implies `\eqref{eq:cup-integral}`, and whose noncrossing population is the limiting noncrossing mean). On $f^1$, the core reading against $f_*$ vanishes on all of $\mathbb{R} \times I_h$.
  2. *Explicitly invoking the oriented (spherical-polynomial) readings:* Corollary 16 assumes no spherical symmetry, and invoking the final clause of Theorem 15 (`thm:cup-spherical`) requires the full 3D **spatial density** of the limiting noncrossing population on $\mathcal{D}$ (not merely its spherical average) to agree with $f_* \mathbf{1}_{\mathcal{D}}$ on $|x| \in I$. Lines 232–242 refer only to "each time-smoothed reading" and check only positivity of radial speeds.  
     *Local repair:* Apply the analytic continuation to the oriented readings `\eqref{eq:angle-read}` for every spherical polynomial $P$. For each fixed small $h > 0$, on $J_h = [\sqrt{c_1 h / Y(0)}, \max I] \subset (0, b)$, $r$ is bounded away from $0$ and $v_y(r)$ stays uniformly positive across all crossing labels ($\ell \le J_b$, $u_0 = O(h)$); hence both $\tau_y(r)$ and $\phi_y(r)$ continue holomorphically with uniformly bounded imaginary parts on a small complex neighborhood of $J_h$. Undoing smoothing and applying polynomial approximation identifies the full 3D crossing reading—and by Poisson's equation the full 3D noncrossing spatial density—with that of $f_*$ on $|x| \in I$.

### Formal Slips (`FS = 10`)

1. **`FS-1` (`paper/trace.tex:63-74, 204-211`):** The real $C^2$ descending branch reaching $r_2$ in Lemma 2 is implicitly identified with the $\sqrt{z}$-analytic local germ `\eqref{eq:t-local}` in Lemma 3. Immediately justified by Picard–Lindelöf uniqueness for $(Y(r_2), Y'(r_2)) = (0, a_2)$ since $Y \mapsto Y_+^{7/2}$ is $C^3$ at $0$.
2. **`FS-2` (`paper/trace.tex:18, 26-38, 255-259`):** Theorem 1 states `\eqref{eq:t-reading}` "in distributions on the time line and the interior interval" while line 18 calls it a "compact interior interval" (distributions act on its open interior); places the $\delta_0$ quantifier after $G_\pm, \mathcal{Y}$; and leaves temperedness in $t$ implicit when convolving with a non-compactly-supported Schwartz kernel against an arbitrary time-independent RHS.
3. **`FS-3` (`paper/static.tex:364-391`):** Trimming connectors at $W=1$ relies on the post-loop solution being single-valued on $|W| \le \rho |D_{\rm in}|^{2/9}$, whereas the outgoing germ is single-valued on $|W| \le \rho_0 |D_{\rm out}|^{2/9}$. Immediately repaired by specifying $\rho < \rho_0/2$ (valid since $D_{\rm out}/D_{\rm in} = 1 + O(|x_0|)$).
4. **`FS-4` (`paper/oriented.tex:29-38, 42`):** Theorem 10 omits explicit "measurable (complex-valued)" and "in distributions" qualifiers in its statement (clear from preamble and proof) and writes informally "any static reading".
5. **`FS-5` (`paper/oriented.tex:78-82, 87-94, 111-112`):** Uniform $\delta_0$ down to $\xi = 0$ on a connected polydisk $\{|\xi| < 2|\xi_0|\} \times U$ and independence of the common sign $\sigma_0$ across all returns $n$ are slightly compressed (both follow immediately from $|W| \ge 1$ and $t = t_0^{\rm init} + O(|x_0|)$).
6. **`FS-6` (`paper/oriented.tex:225-226`):** Image disjointness for $\{j \ne 0, \ell > 0\}$ mentions only the $j=0$ image, omitting $\{\ell = 0, j \ne 0\}$ (which maps to the same point $(1,1,\dots)$ and carries zero Lebesgue measure).
7. **`FS-7` (`paper/coupling.tex:87-91, 107-111`):** Theorem 12 omits $t \ge S$ in defining $I_D, J_D$ (with backward counterpart by time reversal) and omits noting that the constants $C$ in `\eqref{eq:cup-out}` also depend on $C_1$ (not only $C_2$).
8. **`FS-8` (`paper/coupling.tex:185-197`):** Theorem 13 omits "$d$ sufficiently small" from its standalone statement (needed so $\mathcal{D} = \{E_* < E_c, \gamma > 0\}$ excludes orbits outside $b$; relies on global `main.tex:61`).
9. **`FS-9` (`paper/sphericalmean.tex:180-183`):** Inserting $f_*$ into $\mathcal{L}$ changes the height bound from $H$ to $\max(H, \|f_*\|_\infty)$ (harmless for small $d$ depending on the star and $H$).
10. **`FS-10` (`paper/selection.tex:119-121`):** $\ell = O(d)$ holds on $\{E_* \le E_c, r \ge b\}$ rather than all of $\{E_* \le E_c\}$, and the converse $r_{\rm out} < b \Rightarrow \gamma > 0$ implicitly invokes strict convexity of $P(s)$ from `trace.tex`.

### Editorial / Stylistic (`ES = 6`)

1. **`ES-1` (`paper/main.tex:58-62`):** Summary sentence attributes a single stationary limit to Proposition 4 before noting its combination with Theorem 5; line 62 says "free radial interval containing $b$" (strictly in interior; grazing is null).
2. **`ES-2` (`paper/trace.tex:307-311, 486`):** Clarify that Fourier series truncation in `\eqref{eq:t-push}` is in the last two variables (or uses a frequency cutoff); clarify at line 486 that $C_1$ is uniform from the fixed star rather than flow-dependent.
3. **`ES-3` (`paper/static.tex:301-344, 411-413`):** Signpost that Lemma 9 is used in Section 4 (`oriented.tex`); refine lines 342–343 for the degree-0 case $L_m(\epsilon, w) = c\epsilon^m$ (bounded away from $0$, still contradicting $o(1)$); note "$1/r$ bounded" alongside $1/Y$ at line 412.
4. **`ES-4` (`paper/oriented.tex:53, 188-196, 231-242`):** "For this paragraph" $\to$ "For this subsection" at line 53; mild compression in finite-cover shrinking (lines 188–196), identifying $y$ with $(u_0, \ell)$ (line 231), and zero-free clearance from $I$ to the smallest outer turn (lines 234–242).
5. **`ES-5` (`paper/coupling.tex:194`, `paper/sphericalmean.tex:21-22, 42-43, 168`):** Minor forward reference to 3D whole-line limits at `coupling.tex:194`; disambiguate "returning to itself along arbitrarily late translates" (whole-trajectory translates $F(\cdot + T_n) \to F(\cdot)$) and "even one spherical late snapshot" (in a late limit, $\liminf \|(1-\Pi)F(t)\|_2 = 0$); unnecessary "exceptional times" sentence at `sphericalmean.tex:168`.
6. **`ES-6` (`paper/selection.tex:109-114, 268`):** Make zero extension for $t < 0$ explicit on total/noncrossing/crossing readings; clarify "trace measures" at line 268 denotes weighted measures $g_+^\infty v_y(r_0)^{-1}\,dy$.

---

## 4. Independent Blind Python Verification Summary (Phase A)

Three fresh single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -u -B`, `TMPDIR` inside audit dir) scripts were written from scratch during Phase A before unblinding:

1. **`blind/scripts/verify_trace_symbolic_and_ode.py`** (`logs/blind_verify_trace.log`):
   - Exact `Fraction` proof of Emden–Fowler signs ($\eta = \pm 1$), blowup expansion $A=\frac{24}{65}, B=\frac{88}{325}, D=\frac{32}{169}$, $0<u\le 1$ sub/supersolutions (exact discriminant $=0$; $w_+$ exact $u^7$ coefficient $-\frac{27}{400} < -\frac{7}{200}$), and $u\ge 1$ polynomial barriers $P_\pm, L_\pm$ ($d_+=\frac{29897}{1318200}$, $g_+=\frac{705691}{2856100}$, $d_-=\frac{1643}{26364}$, $g_-=\frac{20483}{171366}$, strict discriminant margins $>0$, $P_+(1)=\frac{152721}{84500}>\frac{361}{200}$, $P_-(1)=\frac{3347}{4225}<\frac45$).
   - Independent DOP853 integration of $k=2$ Lane–Emden ($c=1, Y(0)=1$): $R = 9.5358053442$, $Y'(R) = -0.0207909839$, blowup $r_p = 1.0477717424$, second zero $r_2 = 0.0551409052$ with $a_2 = 40.3524181049 > 0$, exact free coefficients $C_- = 0.3233447233 > \frac{9}{50} > C_+ = 0.1024498550$, and double-circuit contour periods $P_1, P_2$ matching Lemma 3.
2. **`blind/scripts/verify_static_and_oriented.py`** (`logs/blind_verify_static_oriented.log`):
   - Exact `Fraction` verification of Lemma 7 ($H_1, H_2, H_3$, $J_\gamma^3$ coeff $\frac{4aB^2}{27} = \frac{5184}{21125}$, $(1+\frac{5BJ_\gamma}{18}x)^{18/5}$, degree-5 commutator $2\beta\delta(\zeta-\zeta^3)$) and Lemma 9 ($e^{aq_n}=(1+p_n/z)^{-23/5}(1+p_n')$).
   - Independent DOP853 imaginary-ray continuation through three blowups: $m_1 = 0.73659287 < m_2 = 1.21748882 < m_3 = 1.61418631$; complex holonomy integration of `\eqref{eq:s-H}` yielding $|J_\gamma| = 1.644836$, $|L_\gamma| = 0.995779$, rotation symmetry error `2.03e-16`, commutator rel err `2.07e-2` at $|x|=0.005$, and Lemma 9 identity residual `6.36e-10`.
   - Complex contour integration of `\eqref{eq:or-ode}` around $|W|=1$ confirming `\eqref{eq:or-lead}` $(T,B)=c(t_0)\xi^3 Q_z^5(1,X_z)+O(\xi^4)$ to `0.66%` / `0.57%` at $\xi=5\times 10^{-3}$ and $B/T$ vs $X_z$ to `9.37e-4`.
3. **`blind/scripts/verify_coupling_spherical_selection.py`** (`logs/blind_verify_coupling_spherical_selection.log`):
   - Verified $P''(s)=\frac12(4\pi\rho_*+m_*/r^3)$ (`4.09e-6`), exact circular Jacobian $-\frac14 P''(a)^2$, 3D Cartesian rotation formula $Z_{3T} = (-1)^3 \exp(3 C_0 [L]_\times) Z_0$ on moderate-$\ell$ (`1.68e-10`) and near-radial (`2.59e-12`) orbits, Corollary 16 band/margin inequalities on the $k=2$ star, and Theorem 17 order-4 iterated forward-difference identity `\eqref{eq:moment}` to `7.65e-12`.

---

## 5. Phase B Unblinded Audit & Isolated Replay Verification

All 14 non-TeX, non-PDF files in the target package (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/AUDIT.md`, `verify/INPUTS.sha256`, `verify/reproduce.sh`, `verify/replay.py`, `verify/build.sh`, `verify/build.log`, `verify/trace_checks.{py,log}`, `verify/flight_checks.{py,log}`) were inspected after blind freeze, and an isolated copy mirroring the 10 read-only sibling inputs was built inside `replay/`.

- **Toolchain:** Python `3.10.14`, `pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026)`, Poppler `pdfinfo 26.02.0`.
- **Replay Command:** `sh verify/reproduce.sh --with-inputs` (logged to `logs/phase_b_isolated_replay.log`):
  - `PASS closed inventory of 21 hashes, pending local evidence and 10 input hashes with verbatim contract` (checked before AND after rebuilds).
  - `PASS trace_checks and failing controls` (empty stderr, byte-identical stdout to `verify/trace_checks.log`).
  - `PASS flight_checks and failing controls` (empty stderr, byte-identical stdout to `verify/flight_checks.log`).
  - `PASS rebuild one PDF and build record byte-identical` (31 pages, 17 results, 34 labeled equations, stable `.aux`, 0 final warnings / bad boxes / missing glyphs / undefined refs).
  - `PASS rebuild two PDF and build record byte-identical`.
  - `PASS serial offline replay. No independent mathematical review claimed.`
- **Independent Standalone Build + `cmp -l` Verification:**
  - `sh verify/build.sh .../.build` followed by `cmp -l` against read-only target `paper/main.pdf` returned exit code `0` (`CMP_PDF_BYTE_IDENTICAL=PASS`).
  - Both PDFs share exact SHA-256: `de4ff0fec9b343ec7c76d55ab702470268ab8d453549fc2c68de1c78b5206ad8`.
- **Cross-Check of Unblinded Records:** `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md` contain zero Rung 7 overclaiming, accurately describe all hypotheses/limitations, and keep `milestone.json` unfiled (`"unfiled": true`, `"review": {"status": "pending"}`).

---

## 6. Blind-vs-Unblinded Diff

- **Severity Counts:** Identical between Phase A blind freeze and Phase B final report (`F=0, SG=0, LRG=1, FS=10, ES=6`). Zero blind verdicts required revision after unblinding.
- **Comparison with Codex's Self-Audit (`verify/AUDIT.md`):**
  - `verify/AUDIT.md` accurately summarized the proof architecture and limitations, and its stdlib contour check (`Im J = -1.6448355`, `Im L = -0.9957789`) matched our independent blind DOP853 calculation (`|J_gamma| = 1.644836`, `|L_gamma| = 0.995779`) to 7 significant digits.
  - However, `verify/AUDIT.md` did **not** catch **`LRG-1`** (the missing whole-line late-limit step and missing explicit oriented-reading continuation in Corollary 16 / `cor:cup-gap`, `paper/sphericalmean.tex:231-243`), nor the minor slips `FS-1`–`FS-10` and `ES-1`–`ES-6`.
  - Result count notation: `verify/build.log` enumerates 17 labeled theorem-like results (`1`–`17`) and 34 labeled equations (omitting the unlabeled Remark 18 at the end of `paper/selection.tex`); all 17 + Remark 18 + all 34 labeled equations are covered explicitly in Section 2 above.

---

## 7. Complete UTC Timeline

| UTC Timestamp | Milestone / Event |
|---|---|
| `2026-12-20T17:54:23Z` | **Step 1:** Pinned START SHA-256 and stat (`size`, `mtime_ns`, `mode`, `is_link`) for all 22 target files into `hashes/START_SHA256.txt` and `hashes/START_STAT.txt`; listed only `paper/*.tex`. |
| `2026-12-20T17:55Z–18:52Z` | **Step 2 (Phase A Blind):** Read every line of all 7 `paper/*.tex` files strictly blind; executed 3 parallel blind adversarial TeX audit passes (`trace`/`static`, `oriented`/`selection`, `coupling`/`sphericalmean`/`main`) and 3 fresh single-threaded blind Python verification scripts (exact rationals + DOP853 ODE/contour continuations). |
| `2026-12-20T18:53:12Z` | **Blind Freeze:** Wrote `blind/BLIND_VERDICTS.md` and froze SHA-256 digests of verdicts, scripts, and logs in `hashes/BLIND_FREEZE_SHA256.txt` (`BLIND_VERDICTS.md` = `6f1472cb0a9be039ecfdaba54cbdd1a17c5a5e8395ab5abb42e164aa07133711`). |
| `2026-12-20T18:53:20Z–18:54:04Z` | **Step 3a (Phase B Unblinded Inspection):** Read `STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/INPUTS.sha256`, `verify/AUDIT.md`, `verify/reproduce.sh`, `verify/replay.py`, `verify/build.sh`, `verify/build.log`, `verify/trace_checks.{py,log}`, `verify/flight_checks.{py,log}`. |
| `2026-12-20T18:54:05Z–18:54:18Z` | **Step 3b (Isolated Replay):** Copied target + 10 read-only sibling inputs into `replay/`; ran `sh verify/reproduce.sh --with-inputs` (PASS) + standalone `verify/build.sh` + `cmp -l` PDF byte-identity check (PASS). |
| `2026-12-20T18:54:52Z` | **Step 4 (END Pin & Invariance Proof):** Pinned END SHA-256 and stat of all 22 target files into `hashes/END_SHA256.txt` and `hashes/END_STAT.txt`; verified 100% byte-for-byte identity with START and re-verified `BLIND_FREEZE_SHA256.txt`. |

---

## 8. Hash & Stat Invariance Proof and Isolation Compliance

- **Target Directory:** `recurrence/frontier_c_k2_surface_kernel_test/` (22 regular files, 0 symlinks)
- **START vs. END SHA-256 Manifest (`cmp -s` exit 0, `SHA256_INVARIANCE=100%_IDENTICAL`):**
  - `hashes/START_SHA256.txt`: `74e81184826a0a5014973a258af7eb697d3bcfe36923c8cfca53c513ec8f7756`
  - `hashes/END_SHA256.txt`:   `74e81184826a0a5014973a258af7eb697d3bcfe36923c8cfca53c513ec8f7756`
- **START vs. END Stat Manifest — size, mtime_ns, mode, is_link (`cmp -s` exit 0, `STAT_INVARIANCE=100%_IDENTICAL`):**
  - `hashes/START_STAT.txt`: `f36fd595aae93888cce1895ffee433c7228401dca874d94c006dbd8b6e92de74`
  - `hashes/END_STAT.txt`:   `f36fd595aae93888cce1895ffee433c7228401dca874d94c006dbd8b6e92de74`
- **Blind Freeze Integrity (`shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt`):** All 7 frozen blind artifacts (`blind/BLIND_VERDICTS.md`, 3 blind Python scripts, 3 blind logs) verified `OK`.
- **Isolation Checklist:**
  - ZERO git commands executed.
  - ZERO `/tmp` files written (`TMPDIR` pinned inside `$AUDIT/tmp`; no shell here-docs used; all scripts written via `write_file`).
  - ZERO writes to target directory, sibling directories, shared registries, or handoff files.
  - ALL audit outputs written exclusively inside `recurrence/independent_audit_frontier_c_surface_kernel_gemini_20261220/`.
