# INDEPENDENT CROSS-MODEL HOSTILE AUDIT REPORT: FRONTIER C · 16C (`recurrence/frontier_c_superpolynomial_3d_beats/`)

- **Target Package:** `recurrence/frontier_c_superpolynomial_3d_beats/` — *Arbitrary finite powers in a compact stellar beat train* (Frontier C · 16C, 19 December 2026)
- **Producer Audited:** Codex
- **Independent Auditor:** Gemini (3rd independent model family; strict blind hostile audit protocol)
- **Audit Directory:** `recurrence/independent_audit_frontier_c_16c_3d_beats_gemini_20261219/`
- **Isolation Guarantee:** Zero `git` commands executed; zero `/tmp` files written (`TMPDIR` kept inside audit directory, zero shell here-docs); target package and all sibling directories kept strictly read-only (`START == END` on all 22 SHA-256 digests and `stat` records).

---

## 1. Executive Verdict & Explicit Severity Counts

| Severity Category | Count | Definition |
|---|---:|---|
| **F** (Fatal) | **0** | Core theorem/proposition false or unrepairably broken |
| **SG** (Serious Gap) | **0** | Major missing argument or broken step affecting mathematical validity |
| **LRG** (Local Repairable Gap) | **0** | Localized mathematical gap requiring a non-trivial proof repair |
| **FS** (Formal Slip) | **4** | Minor omitted standing hypothesis, boundary index, or compressed valid step |
| **ES** (Editorial Slip) | **3** | Purely expository shorthand, implicit norm name, or local notation compression |

### Overall Verdict: **PASS (MATHEMATICALLY SOUND & REPRODUCIBLE, CONDITIONAL ON DECLARED PROVISIONAL INPUTS)**

1. **Mathematical soundness (Phase A, strictly blind):** Every new analytic construction, algebraic identity, sign, commutator threshold, weight duality argument, exponent allocation, and honest infinite-order obstruction in all 7 `paper/*.tex` modules (`11` numbered results, `37` labeled equations) survived independent hostile line-by-line verification (primary pass + 3 parallel blind read-only subagent passes) and 3 fresh single-threaded blind Python verification scripts with adversarial negative controls. Zero Fatal errors, zero Serious Gaps, and zero Local Repairable Gaps were found. Four minor Formal Slips (`FS-1`–`FS-4`) and three Editorial Slips (`ES-1`–`ES-3`) were recorded and frozen prior to unblinding.
2. **Provisional input boundary:** Theorem 1 (Section 6) and Corollary 11 depend on explicitly flagged local analytic drafts (`10B`, `11A`, `13B`, `15C`, pinned in `verify/INPUTS.sha256`). Phase B verified that all 15 cited sections/lemmas/propositions/theorems match the exact numbered results and hypotheses in the pinned sibling `.tex` files, and all new 16C results are proved cleanly within `paper/*.tex`.
3. **Reproducibility & scope honesty (Phase B, unblinded):** All 21 `PACKAGE.sha256` hashes and all 32 `verify/INPUTS.sha256` hashes verified `OK`. Isolated serial replay (`sh verify/reproduce.sh --with-inputs`) passed completely with two clean 3-pass `pdflatex` rebuilds, `0` final TeX warnings / bad boxes / missing glyphs, byte-identical PDF confirmed via `cmp`, and zero stray `.test.*`/`.replay.*`/`.work` directories left behind. Zero Rung 7, C-NEG, all-time recurrence, or super-polynomial-physical-time overclaiming appears anywhere in the manuscript or metadata.

---

## 2. Full Result-by-Result Verdict Table

All 11 numbered results, 4 unnumbered technical sections, and 37 labeled equations (`1.1–1.3`, `2.1–2.7`, `3.1–3.3`, `4.1–4.5`, `5.1–5.7`, `6.1–6.7`, `7.1–7.2`, `8.1–8.3`) were audited line-by-line:

| # | Result / Section | Label & Location | Blind Verdict | Unblinded Verdict | Findings | Key Verified Checks |
|---|---|---|---|---|---|---|
| 1 | **Theorem 1** (Finite trains of arbitrary contrast order) | `\label{main}`, `paper/main.tex` L44–77; proof `paper/physical.tex` L3–272 | **PASS** (cond. on `[10,11,13,15]`) | **PASS** (all cited inputs matched) | `FS-4` | Clock (1.1) $T_\delta = b\delta^{-1-mb}\log(1/\delta)$; launch (6.1) zero mass/center/momentum, connected positivity $\mathcal B$, $\|f(0)-f_*\|_{C^1}=O(\delta^{1/2})$; stopped block/budget (6.2) & exterior $L^1$ mass $O(\delta^{(k-1)/(k+1)})$; transported test (6.3) using $D_n\Psi_{\rm raw}$ without needing $C^2_s$ on $P$; exponent allocation (6.4) with $N=100M$, $b_0=p_0/[100(N+2)]$, $mb < p_0/10^4 \le 1/160000$; non-circular block induction (6.5)–(6.6); work bound (6.7) *before* harmonic extraction with ONE common energy ceiling $e_0 < e_b < 0$ independent of $m$; $SO(3)$-invariant extraction $\mathcal F(V)$ & translation moment test giving (1.2)–(1.3). |
| 2 | **Lemma 2** (Two isolated lines) | `\label{spec}`, `paper/preparation.tex` L65–137 | **PASS** | **PASS** | `ES-1` | Free kernel $(r_</r_>)^l/((2l+1)r_>)$; masses $\mu(D_i)=\frac{2d+1}{p_d^2}R_i L_0 c_i$; $2\times 2$ matrix & polarization error $O_l(R_2)$; uniform tail $\|G_l\|/L_0 \le C_d/l^2$; exact consecutive ratio $\frac{(l+1)^2(2l+1)}{l(l+2)(2l+5)} = 1 - \frac{4l^2+6l-1}{l(l+2)(2l+5)} < 1$ (verified symbolically & on exact $P_l(0)^2$); $q_*, \eta, R, c_K$ margins giving (2.3) & $G_2\mathbf 1 > 0$; first-hitting monotonicity & rectangle convergence. |
| 3 | **Proposition 3** (Prepared motion) | `\label{prep}`, `paper/preparation.tex` L148–266 | **PASS** | **PASS** | `FS-2`, `FS-3` | Sectoral modes $Q_\alpha=(1-z^2)^{d/2}\cos(d\phi-d\alpha)$ (even for even $d$); antipodal bracket flip $[\text{even},\text{even}]=\text{odd} \implies GB_2^{\rm osc}=0$; steady quadrupole $GB_2|_{\rho=(1,1)}=A_{\rm ax}(G_2\mathbf 1)P_2(z)$; spectral inversion incl. even orders $j\ge 4$; pole-fixing Lie pullback $P$ with exact $\frac{1}{2}\langle[V,w_1]\rangle_\theta = \frac{dz(1-z^2)^{d-1}}{2J}\sum_i\lambda_i u_i^2$; exact $C_s = 3A_{\rm ax}(G_2\mathbf 1)/J$ and $H_2(s,z)$ (exact $\ell^1$ norm $=2^{d-2}d^2$); $\partial_z s_0 \ge c\varepsilon^2$; small divisor (2.7) on $|p|\le 2K$. |
| — | **Section 3** (Reduction to nonzero longitude orders) | `paper/preparation.tex` L268–396 | **PASS** | **PASS** | `ES-3` | Bootstrap (3.1); axial flow variation $R_0=1+\varepsilon^2 S$, $S R_0^4 \le C\varepsilon^{-5M}$, $\|y\|_{C^1_n} \le C\varepsilon^{19M}$; axial $H_n^{-2}$ bound via $C^{0,1/4}$ embedding & $19M/4 > 4M$; nonlinear bracket $\le CF$; $\mathcal J = -\mathrm i\operatorname{sgn}(-\mathrm i D)$ ($\mathcal J|D|^{1/2}=-|D|^{-1/2}D$); tangent columns $T_b$, $N_T^2=0$, $U_T=((1-2\Pi_T)(1-2P_0))^{1/2}$, (3.2)–(3.3). |
| 4 | **Lemma 4** (Positive commutator for axial transport) | `\label{esc:positive}`, `paper/escape.tex` L26–86 | **PASS** | **PASS** | None | Skew-adjoint $A$ with $\|A\|\le 2$ ($u\ne 0 \implies q_l < 1/2$); exact matrix identity (4.2) verified symbolically & to $10^{-16}$ including boundary $l=|u|$; exact $q_l^2 - q_{l-1}^2 = \frac{4(u^2-1/4)}{(2l-1)(2l+1)(2l+3)}$; weight bounds $0 < a_{l+1}\le 10(r+1)w_l/l$, $|a_{l+1}-2a_l+a_{l-1}|\le 100(r+1)^3 w_l/l^3$ verified to 900-digit Decimal precision across $M=1,2,3$ and $l\in[d,10W]$; coercivity (4.1) at $d=10^4(r+1)^2$; exact $[T,z]=2(q_l^2-q_{l-1}^2)$ and $[A,h(z)]$ bound. |
| 5 | **Proposition 5** (Integrated high degree estimate) | `\label{esc:integrated}`, `paper/escape.tex` L88–223 | **PASS** | **PASS** | None | Self-adjoint multiplier $-\mathrm i\operatorname{sgn}(u)A$ yields exact sign $+|u|[A,s_0]$; compression $Qs_0DQ-s_0D$ & finite-rank $R$ suppressed by $b_l \le C\varepsilon^{25M}$ below $\varepsilon^{-9/4}$ and angular smoothing above; (4.4) verified in all 3 degree regimes; $w^{-1/2}\Lambda^j \asymp_r \Lambda^j + L^{r/2}\Lambda^{j-r/2}$ duality for $w^{1/2}\Lambda^{3/2}\mathcal V v$; absorption $9/4 > 2$ giving (4.5); exact pole identity $\sum_{i=1}^2\|n_i y\|^2 = \|Ty\|^2 + \sum_l \frac{4u^2-1}{(2l-1)(2l+3)}|y_l|^2$ (verified to $10^{-16}$); commutators with $T, n_i$ giving (4.3); upper cutoff $W$ deletion $C S W^{-1}X_0^2$. |
| 6 | **Lemma 6** (Graph with localized error) | `\label{graph}`, `paper/graph.tex` L51–271 | **PASS** | **PASS** | `ES-3` | Weak norms & (5.4); tight Taylor support $|p|\le 5i$; vanishing of $X$ through order $1$ ($u_1\perp u_2$, $\pm d$ cannot bridge opposite signs, $Q U_1 Q=0$); Schur norm $\sqrt{uv}/(u+v)\le 1/2$; tight $P_*=5(2+j_*)$; first $M$ steps Neumann convergence on $|p|\le B_*$; growing support $h=8M$, $2-\beta=1/8$, dyadic shell inverse $\mathcal I_K$ & induction (5.5); 5-derivative gain on $\widehat T_{\rm p}$ at cost $\varepsilon^{-\beta}$; low-degree leakage $J_*=32\cdot 2^h$ with exact exponent $(1+\beta-11/4)J_*-\beta 2^h = (4-\beta)2^h = \frac{17}{8}2^{8M} > M+2$. |
| 7 | **Proposition 7** (Angular tracking) | `\label{angular}`, `paper/graph.tex` L275–419 | **PASS** | **PASS** | None | Weight equivalence (5.6); exact moving metric identity (5.7) $\frac{d}{d\tau}(v,M_C v)=2(v,E_C v)+2\operatorname{Re}(v,(1-C)f_{\rm e})$ verified algebraically & numerically to $2\times 10^{-15}$ plus 3 negative controls; $T_{\rm p}$ & $v'\to x'$ integrated error exponent $11/2-\beta-2=13/8>0$; single phase derivative on $X_{\rm g}$ via pole-fixing of $P^{-1}$, Hadamard factorization $\varepsilon(n_1 V_1+n_2 V_2)$, and disjoint longitude shifts of $n_j y_\pm$, yielding $\varepsilon^{7/8}\log(2/\varepsilon)=o(1)$; closure $X_0\le CSF$ and $Y\le \varepsilon^{24M+2}$. |
| — | **Section 7.1** (Finite estimate limits) | `paper/boundary.tex` L1–94 | **PASS** | **PASS** | None | Summary table consistent with Secs 2–6; crude constant recursion $1+C_i\le(1+D_m)^{2^i-1}$; exact $\|Q_0\|_{L^2_\sigma}^2 = \frac{1}{4}\int_{-1}^1(1-z^2)^d dz \le \frac{\sqrt\pi}{4\sqrt d}$, $\lambda_i \le Cd^{-3}$, limiting contrast $/(\delta\varepsilon)\le Cd^{-7/4}$, slow period $\ge c d^3(1+B_*+N)$; physical power bound $mb < p_0/10^4 \le 1/160000$, $T_\delta \le \delta^{-1-1/10^4}\log(1/\delta)$. |
| 8 | **Proposition 8** (Sharp asymptotic coefficient) | `\label{polar}`, `paper/boundary.tex` L95–210 | **PASS** | **PASS** | None | $R_l/(b_l l^{-3})\to u^2-\frac{1}{4}-\frac{1}{4}r(r-1)(r-2)$; exact Hardy identity (7.2) verified to $10^{-16}$; $(D_a g)_l/(g_l b_l l^{-3})\to +\frac{1}{4}r(r-2)^2$ for $g_l=l^{1-r/2}$; exact sum $u^2-(r-1)^2/4$ losing coercivity at $r=2|u|+1$ with negative tests for all $r>2|u|+1$ (verified numerically on wide log-boxes for $u=1,2,3$, matching finite-box shift $r(\pi/D_{\log})^2$); north-pole upper test & $[A,h(z)]\to(u^2-(r-1)^2/4)h'(1)$ (verified + south-pole control giving $h'(-1)$). |
| — | **Section 7.3** (15C longitude-chain ceiling) | `paper/boundary.tex` L211–253 | **PASS** | **PASS** | None | Exact charged exponent $(3+4a-4\omega-a_1-m)/2 < (10-m)/2$ for $1<a_1<\dots<a_q=a<2$, $\omega>0$, independent of $q$; formal $a_1=0$ ceiling $(11-m)/2$. |
| 9 | **Proposition 9** (Phase approximation at edge) | `\label{edge:prop}`, `paper/limits.tex` L9–137 | **PASS** | **PASS** | `FS-1`, `ES-2` | Fixed-$m$ lower bound $e/\sqrt\delta\to\infty$ (requiring $(24M+2)b<1/2$) & local smoothing sharpness; uniform central-band $1/2$-H\"older modulus for $s_\pm(E,J)$, $\sqrt{s_+}$, $J/\sqrt{s_+}$, and divided-difference period $T_{\rm r}(E,J)$ (verified numerically across $h\in[10^{-4},10^{-1}]$); bounded central band forces both rectangle side lengths $\ge c\varepsilon^2$ and $J_1\ge c\varepsilon$, yielding $e\ge c\delta\varepsilon^{7/2}$ (under standing $\delta\le 1$, see `FS-1`); both measure criteria verified; exact $\limsup\log T_\delta/\log(1/\delta)\le 2$. |
| 10 | **Proposition 10** (Speed-coordinate singularity) | `\label{range:prop}`, `paper/limits.tex` L139–244 | **PASS** | **PASS** | None | Exact resonance sign $dp\cdot\nu+(a-b')\varepsilon^2\sigma=0$ ($a=d$, $b'=d(1-l)$, $a-b'=dl=d(p_1+p_2)$, $|p|\asymp\varepsilon^{-2}$); $\gamma=0$ bounded uncompressed integral solution via Plancherel; $0<\gamma<1/2$ failure via $1/J_0$-weighted $\sin(N_j v)$ exact orthogonality, finite codimension/compactness/DCT, and $j^{-4}I_j/\rho_j \ge j^4/(1-2\gamma)\to\infty$ (+ negative control at $\gamma=0$). |
| 11 | **Corollary 11** (Relative phase gradient) | `\label{radial:cost}`, `paper/limits.tex` L246–352 | **PASS** (cond. on 15C Thm 13) | **PASS** (15C Thm 13 hypotheses matched verbatim) | None | Radial orbit $a'=2R_2$: free kernel $g_0=S_d^{-1}\ell_{a'}$ satisfies $c_d/a'\le g_0(r')\le C_d/a'$ uniformly on $0<r'\le 2a'/3$ (verified down to $r'=10^{-4}a'$ against exact limit $\frac{2}{\pi d(d+1)a'}$), $S_d(g_0)\le C_d/a'$, tail $(a')^d/(r')^{d+1}$; polarization $S_d(g-g_0)^{1/2}\le C_d\sqrt{a'}$; exact $\ell_{a'}(v_i)=-p_d\int_{D_0}u_i Ug\,d\mu$; eigenvector error $o(\sqrt{q_0})$ gives nonvanishing means for both $i=1,2$; $h'=\sqrt{\delta\varepsilon}$, $\eta'=\delta/h'$, $e_{h'}=C_m\varepsilon^{24M+1}$ yields $|\nabla_{x,v}(f-f_*)|\ge c_m\delta\varepsilon^{-(24M+1)}$ on $J\le C_m\sqrt{\delta\varepsilon}$ where launch increment vanishes. |
| — | **Section 9** (Campaign contract) | `paper/main.tex` L129–183 | **PASS** | **PASS** | None | Verbatim contract line 3 matches `../angle_time/notes/CONTRACT.md`; honest scope table; explicit **"Rung 7 remains open."** |

---

## 3. Detailed Catalog of Minor Findings (`FS` / `ES` Only)

No **F**, **SG**, or **LRG** findings occurred. Every finding below was identified during strictly blind Phase A and frozen in `blind/BLIND_VERDICTS.md`:

1. **`FS-1` (`paper/limits.tex` L35–40 & L121, Proposition 9 / Eq. (8.2)):**
   - *Finding:* The standalone statement of (8.2) reads: *"Assume (8.1), $\alpha \le 1$ and $\mu(D_0) \ge c_0\varepsilon^2$ for fixed $c_0 > 0$. Then $e \ge c\,\delta\varepsilon^{7/2}$."* In the proof (L121), the two-point strip $0 < y < c(\delta\varepsilon)^2$ must fit inside both $\Delta J \ge c_1\varepsilon^2$ and $J_1/2 \ge c_2\varepsilon/2$, which requires $\delta$ to be bounded above (e.g., $\delta \le 1$). Without $\delta \le 1$, taking $f(0) = f_*$ ($\alpha = 0, g^0 = 0$) at fixed $\varepsilon$ and sending $\delta \to \infty$ keeps $e = \|w_* q[B^0]\|_2 \le C$ bounded while $c\delta\varepsilon^{7/2} \to \infty$.
   - *Impact & fix:* Harmless under the paper's standing small-launch assumption $\delta \in (0, 1]$; writing $\delta \le 1$ in the hypotheses (or $e \ge c\min(1,\delta)\varepsilon^{7/2}$, mirroring $\min(1,\delta/\alpha)$ on L79) preserves the `limsup <= 2` deduction unconditionally since $S e = o(1)$ with $m \to \infty$, $\varepsilon \to 0$ automatically forces $\delta \to 0$.
2. **`FS-2` (`paper/preparation.tex` L28 & L46, Section 2.1 / Eq. (2.1)):**
   - *Finding:* Eq. (2.1) writes $\|G_l\| \le C(1+l)^{-3}$ for *"$l$ even, $l \ge 2$"*, omitting $l = 0$, while L46 asserts $G$ gains 3 angular derivatives on $\mathcal L$.
   - *Impact & fix:* Harmless; Antonov coercivity holds at $l = 0$ (translation zero modes are $l = 1$), so $\|G_0\| \le C$, and every input to $G$ in the proof has zero sphere mean (preserved by area-preserving $P$).
3. **`FS-3` (`paper/preparation.tex` L202–211, Proposition 3):**
   - *Finding:* Two compressed steps in the conjugation proof: (i) left-composition $P = P_N \cdots P_2 P_1$ is needed so $(D_\nu P_j)P_j^{-1}$ shifts the current Hamiltonian by $+\varepsilon^j D_\lambda w_j + O(\varepsilon^{j+2})$ leaving lower coefficients fixed; (ii) *"There is no constant line at odd orders"* uses inductive propagation of $p_1+p_2 \equiv j \bmod 2$ through $w_j, P, H, PB$.
   - *Impact & fix:* Both steps hold verbatim; adding one sentence makes the induction explicit.
4. **`FS-4` (`paper/physical.tex` L204–205 & L227–231, Theorem 1 proof / Eq. (6.7)):**
   - *Finding:* The cutoff force supremum bound $\|F_{\Delta f}\|_\infty \le C\delta h_0^{1/3}$ contributes $C T_\delta \delta h_0^{1/3}$ to $|\Delta E|$, which L228 silently absorbs into (6.7) without displaying it separately.
   - *Impact & fix:* Completely valid because $h_0^{1/3} = \delta^{a_*/3}$ and by (6.4), $2Mb < p_0/5000 \le a_*/20000 \ll a_*/3$, so $\delta h_0^{1/3} \ll \delta\varepsilon^{2M}$.
5. **`ES-1` (`paper/preparation.tex` L65–77, Lemma 2):** Statement writes $\lambda_1/\lambda_2 = R + \varepsilon^\beta$ without repeating *"for sufficiently small $\varepsilon > 0$"* (needed for $\varepsilon^\beta < \eta/20$; implicit from L63 and L136).
6. **`ES-2` (`paper/limits.tex` L44–46, Proposition 9):** Second measure criterion writes *"approximated by $U_* + \delta\mathcal R B$ to $o(\delta\varepsilon)$"* without naming the $\mathcal H$ / force-$L^2_x$ norm in the statement (explicit in proof L130).
7. **`ES-3` (`paper/graph.tex` L19–21; `paper/preparation.tex` L324, L348; `paper/physical.tex` L269):** Minor expository shorthands (smooth radial bump on $|p|_2 \in [K, \sqrt 2 K]$ for $\chi_K$; implicit outer $\Pi_\circ$ on $\mathcal M$; implicit boundedness of $w, c_T$ from $C^1_n$ bound; cutoff support convention in large-translation mass test).

---

## 4. Independent Blind Python Verification vs. Package Diagnostics (Blind-vs-Unblinded Diff)

### 4.1 Fresh Single-Threaded Blind Scripts (Phase A, frozen before unblinding)
Executed with `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python3 -B` and `TMPDIR` inside the audit directory:

| Script | Frozen SHA-256 (first 12) | Exit | Verified Claims & Adversarial Negative Controls |
|---|---|---:|---|
| `blind/scripts/verify_commutator_and_polar.py` | `635fef9f31c3` | `0` | SymPy + matrix verification ($<10^{-15}$) of Lemma 4 Eq. (4.2) incl. $l=|u|$, exact $q_l^2 - q_{l-1}^2$, $[T,z]$, pole identity $1 - 2q_l^2 - 2q_{l-1}^2 = \frac{4u^2-1}{(2l-1)(2l+3)}$; 900-digit Decimal verification of Lemma 4 weight difference bounds & coercivity at $d=10^4(r+1)^2$ across $M=1,2,3$, $l\in[d,10W]$; SymPy + `eigh_tridiagonal` verification of Prop 8 Hardy (7.2) & sharp coefficient $u^2-(r-1)^2/4$ across $u=1,2,3$ and $r$ crossing $2|u|+1$ (matching finite-box Dirichlet shift $r(\pi/D_{\log})^2$); Prop 8 polynomial $[A,h(z)] \to h'(1)$ + south-pole alternating negative control yielding $h'(-1)$. |
| `blind/scripts/verify_metric_and_exponents.py` | `e14bb21e3f1a` | `0` | Exact numerical verification ($2.0\times 10^{-15}$) of Prop 7 moving metric identity (5.7) + 3 negative controls (breaking $C\mathcal J = -\mathcal J C$ breaks $T^*\mathcal J T = \mathcal J M_C$ by $0.22$; breaking $C^*=C$ breaks (5.7) by $13.4$; flipping $M_C = 1+C^2$ breaks (5.7) by $144.2$); SymPy verification of Prop 3 Lie average $\langle[V,w_1]\rangle/2$, $H_2(s,z)$, exact $\ell^1$ norm $= 2^{d-2}d^2$, Lemma 2 consecutive ratio on exact $P_l(0)^2$; exact rational (`Fraction`) check of ALL exponent inequalities across Secs 2–8 incl. adversarial grid over $(a_*, a_1, \alpha_0, d_1, m)$, Sec 7.1 $\|Q_0\|^2 \le \frac{\sqrt\pi}{4\sqrt d}$ & $mb < 1/160000$, and Sec 7.3 ceiling $(10-m)/2$. |
| `blind/scripts/verify_limits_and_controls.py` | `baf633f83a6f` | `0` | Numerical verification of Prop 9 central-band uniform $1/2$-H\"older modulus for $r_+=\sqrt{s_+}$, $v_+=J/\sqrt{s_+}$, and divided-difference period $T_{\rm r}(E,J)$ across $h\in[10^{-4},10^{-1}]$, plus tightest $S e = o(1)$ sequence converging to $\log T_\delta/\log(1/\delta) \to 2$; Prop 10 exact resonant line ($0.00$ residual) & $0<\gamma<1/2$ blowup vs $\gamma=0$ control; Cor 11 radial-orbit free kernel $g_0 = S_d^{-1}\ell_{a'}$ verified uniformly down to $r'=10^{-4}a'$ against exact limit $\frac{2}{\pi d(d+1)a'}$ plus outer $(a')^d/(r')^{d+1}$ decay. |

### 4.2 Blind-vs-Unblinded Diff
Comparing frozen `blind/BLIND_VERDICTS.md` against Phase B (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, `verify/exact.py`, `verify/numerical.py`, `verify/build.log`, and pinned sibling inputs):

- **Complete convergence on core results & scope:** Zero verdict reversals. Blind enumeration (`11` numbered results, `37` labeled equations) matches `verify/build.log` identically. Both independent analyses derived the exact same finite-log-annulus Dirichlet correction $+r(\pi/D_{\log})^2$ for Proposition 8 numerical tests.
- **Additional coverage provided by blind Phase A beyond package diagnostics:**
  1. `verify/exact.py` and `verify/numerical.py` did *not* test the moving metric identity (5.7), Proposition 3's exact Lie average / $H_2(s,z)$ / $\ell^1$ norm, or Proposition 9's central-band $1/2$-H\"older turning-point and divided-difference period bounds — all independently verified in our blind Python scripts.
  2. Blind Phase A identified `FS-1` (missing standalone $\delta \le 1$ in Proposition 9 / (8.2)), `FS-2` ($l = 0$ omission in (2.1)), `FS-3` (Prop 3 left-composition and parity propagation), `FS-4` (silent absorption of $C T_\delta \delta h_0^{1/3}$ in (6.7)), and `ES-1`–`ES-3`, none of which were noted in `verify/AUDIT.md`.
  3. Notice one minor diagnostic-only detail in `verify/exact.py` L69 (`M+3*(M-2) < 4*M` for transport loss), whereas `paper/preparation.tex` L286–291 uses $S R_0^4 \le C\varepsilon^{-5M}$ ($M + 4(M-2) = 5M - 8 < 5M$) — both hold and the paper's bound is strictly checked in our blind script 2.
- **Upstream citation cross-check (Phase B only):** Every single one of the 15 specific upstream citations (`10B` §3, Lemmas 2, 3, 4, §7, Lemmas 7, 8, §8, Lemma 10; `11A` Prop 2, Thms 3, 5; `13B` Prop 2, Thm 3, Lemma 4; `15C` §7, Thms 7, 11, 13) was verified directly against the 32 pinned files in `verify/INPUTS.sha256` (`replay/upstream_citations.log`). In particular, `15C` Theorem 13 (`gradient.tex` L128–158) explicitly covers inversion-even potentials of *finitely many positive spherical degrees with zero spherical mean*, matching Corollary 11's hypotheses verbatim.

---

## 5. Phase B Isolated Replay, Hash Checks & Scope Audit

1. **`PACKAGE.sha256` (read-only target):** `21 / 21` files verified `OK` (`replay/package_sha_check.log`).
2. **`verify/INPUTS.sha256` (read-only siblings):** `32 / 32` files verified `OK` (`replay/inputs_sha_check.log`).
3. **Isolated serial replay (`sh verify/reproduce.sh --with-inputs` inside `replay/frontier_c_superpolynomial_3d_beats/`):**
   - Exit code: `0` (`replay/reproduce.log`).
   - Exact & numerical diagnostics + all paired failing controls: `PASS` (empty `stderr`, byte-identical `stdout` to `verify/exact.log` and `verify/numerical.log`).
   - Clean 3-pass `pdflatex` rebuilds (`one` and `two`): `PASS` — 25 pages, stable `.aux`, `0` final TeX warnings / overfull / underfull / missing glyphs / undefined references, byte-identical to `paper/main.pdf` and `verify/build.log`.
   - Stray file check: zero `.test.*`, `.replay.*`, `.work`, or `.build` directories left behind.
4. **Standalone clean build & direct `cmp`:** Clean 3-pass build into `replay/frontier_c_superpolynomial_3d_beats/.build` produced `0` warnings in `main.log` and `cmp` exit `0` against the read-only original `paper/main.pdf` (`.build` removed afterward).
5. **Overclaiming check:** Automated scan + full human reading across all 7 `.tex` files, `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md` confirmed **zero** Rung 7, C-NEG, all-time recurrence, or super-polynomial-physical-time overclaiming, with explicit *"Rung 7 remains open"* statements in all five primary documents and `milestone.json` kept `unfiled: true`, `review: {"status": "pending"}`.

---

## 6. UTC Audit Timeline

From `hashes/TIMELINE.log`:

| UTC Timestamp | Event |
|---|---|
| `2026-12-20T02:37:02Z` | `START_PIN` — began hashing & stat capture of read-only target |
| `2026-12-20T02:37:03Z` | `START_PIN_DONE` — pinned all 22 files into `hashes/START_SHA256.txt` & `START_STAT.txt` |
| `2026-12-20T02:37Z–03:07Z` | Phase A strictly blind: read all 7 `paper/*.tex` modules, ran 3 blind Python scripts + 3 parallel blind subagent audits |
| `2026-12-20T03:08:14Z` | `BLIND_FREEZE_DONE` — wrote `blind/BLIND_VERDICTS.md` and froze 7 files into `hashes/BLIND_FREEZE_SHA256.txt` |
| `2026-12-20T03:08:19Z` | `PHASE_B_UNBLIND_START` — first read of non-`paper/*.tex` package files |
| `2026-12-20T03:09:01Z` | `REPLAY_COPY_START` / `REPLAY_RUN_START` — mirrored target + 32 inputs into `replay/` and ran `sh verify/reproduce.sh --with-inputs` |
| `2026-12-20T03:09:08Z` | `REPLAY_RUN_DONE_RC_0` — isolated serial replay exited `0` |
| `2026-12-20T03:10:10Z` | `END_PIN_START` — re-hashed & re-statted read-only target, re-verified blind freeze |
| `2026-12-20T03:10:11Z` | `END_PIN_DONE` — confirmed `START == END` (0 diff on SHA-256 and stat) and `7/7 OK` on blind freeze |

---

## 7. START vs. END Target Integrity Table & Blind Freeze Hashes

### 7.1 Target Package (`recurrence/frontier_c_superpolynomial_3d_beats/`): 22/22 Files 100% Identical (`START == END`)

| File | Bytes | mtime (UTC) | START == END SHA-256 | Match |
|---|---:|---|---|---|
| `./HANDOFF.md` | 7692 | `2026-12-19T19:25:56Z` | `a9556f6a5d91165bcdc4ecd0125f10efa598fc5f3f45c5930dcb225f35b254df` | IDENTICAL |
| `./PACKAGE.sha256` | 1743 | `2026-12-19T19:28:39Z` | `74ca7337ce2c246a299a1c07978f3617afee62e58f94397a6e0a12cf9da44b04` | IDENTICAL |
| `./STATUS.md` | 6453 | `2026-12-19T19:22:28Z` | `79991ea3f060a87912da09db3fd1fa0957293a4f9eb3dc1d0d9bc0302c7052df` | IDENTICAL |
| `./milestone.json` | 9453 | `2026-12-19T19:28:39Z` | `9943afda812e39748d03df3ad9dbc260d820517a1064cebe1c68c80b911118c1` | IDENTICAL |
| `./paper/boundary.tex` | 10658 | `2026-12-19T19:16:33Z` | `0875ef088f298ce54e91a45d822a1dc1a19c61dfe76dcbcf29a1db12d8bd80b6` | IDENTICAL |
| `./paper/escape.tex` | 9605 | `2026-12-19T18:58:42Z` | `2cda23fc427553cd8fff72127e4e89f6475043ca455e54ce89dee9b7df81e504` | IDENTICAL |
| `./paper/graph.tex` | 17872 | `2026-12-19T19:05:38Z` | `1e8388e0d483888b26ae02a603ebd279783055dacfe42a0e5a90b72b75f66cc0` | IDENTICAL |
| `./paper/limits.tex` | 16461 | `2026-12-19T19:21:42Z` | `f9ef74af9c5c049fc11e519ef0b7c41a752c8794fd08164298d8080eaa49dc32` | IDENTICAL |
| `./paper/main.pdf` | 537728 | `2026-12-19T19:25:18Z` | `8eea3e079af9fa53b7a32a1e046601dcfe44a59806fe8d255407718cb2e0b13f` | IDENTICAL |
| `./paper/main.tex` | 9640 | `2026-12-19T19:08:11Z` | `2b28794ad30ad52f479cd49b2910f72e1529b9232830cc6e81f27e5de4ae5377` | IDENTICAL |
| `./paper/physical.tex` | 12328 | `2026-12-19T19:07:10Z` | `6e6f09873919f41786464926088e8445cd6bd46786471bf3bf6d4e2e25fd2040` | IDENTICAL |
| `./paper/preparation.tex` | 17856 | `2026-12-19T19:10:03Z` | `30808f93b91b33028c203e23dc283f7d6f1c65388e88bf30fc14e41c626f42d6` | IDENTICAL |
| `./verify/AUDIT.md` | 6418 | `2026-12-19T19:27:39Z` | `482f3dbb78297524abffe39b26bfe88b6c1b6421547a153f2e93274c648cb886` | IDENTICAL |
| `./verify/INPUTS.sha256` | 4003 | `2026-12-19T19:19:29Z` | `e76e5b8ded0ead2cdc97d66492fb6606b216d869c99b53c42894aefecb383958` | IDENTICAL |
| `./verify/build.log` | 650 | `2026-12-19T19:25:18Z` | `ae08f90789a04684e93cd05e8340e37b7391021632fff481b8bdb8bdd50a6574` | IDENTICAL |
| `./verify/build.sh` | 1443 | `2026-12-19T19:17:53Z` | `e81fa8b94ae574434ddc06d1bc7068a24e9cb533b9ed1c5b191ec67c57fdd072` | IDENTICAL |
| `./verify/exact.log` | 560 | `2026-12-19T19:21:32Z` | `0044a4b4d40a351b795e5235440fad6ece50f1697c88ca7bad0dcfd2303dae31` | IDENTICAL |
| `./verify/exact.py` | 4539 | `2026-12-19T19:21:32Z` | `74c39346913370384eabe4383fc66a02a698b77b7e0789fcec936f6e7d5ddf82` | IDENTICAL |
| `./verify/numerical.log` | 667 | `2026-12-19T19:21:33Z` | `739fc564a7732a6534b6c090e345d40393aec49f354975c1d8d02298f715d9de` | IDENTICAL |
| `./verify/numerical.py` | 3654 | `2026-12-19T19:21:32Z` | `f1f49aa541894601a385950ef8c6d1865ccf0827d84c35c01605e2a65162d40e` | IDENTICAL |
| `./verify/replay.py` | 8064 | `2026-12-19T19:20:53Z` | `b0fad79bc30c6f84a12af77f8f22764f1ab724741aa228f24a1cc07aa3f6d7b4` | IDENTICAL |
| `./verify/reproduce.sh` | 270 | `2026-12-19T19:17:43Z` | `c1a0416ac04e4301f12ac99f79342e5927f49ae7ec65e8bd6002269b0abcb4f4` | IDENTICAL |

### 7.2 Frozen Blind Directory (`hashes/BLIND_FREEZE_SHA256.txt`, 7/7 OK Post-Audit)

| Blind Artifact | Frozen SHA-256 | Post-Audit Recheck |
|---|---|---|
| `./BLIND_VERDICTS.md` | `9e8fd7213e967737fd3f952e0b21e884acf664748ef6aa12f4ab1edfebdf68fe` | OK |
| `./logs/script1.log` | `0bfd7e87827230fb67323d5d848ae739143f8606c8e4f4fe03de16231741639e` | OK |
| `./logs/script2.log` | `15624d53472336b1a8dd335c9c4618d8d91f4d24b8f4f9711d9a1373021a43eb` | OK |
| `./logs/script3.log` | `99b9485345e756503779b568c3381530e1580f085e5ec9f7e379ebcd06b128a0` | OK |
| `./scripts/verify_commutator_and_polar.py` | `635fef9f31c324f566ea5f3666a9048bddbe960beca0037d027d9d50c060c2c9` | OK |
| `./scripts/verify_limits_and_controls.py` | `baf633f83a6fa338a983e45b376648a520d2b279e86b37cc8ae96dad55e9e250` | OK |
| `./scripts/verify_metric_and_exponents.py` | `e14bb21e3f1aacee51d2cf120944dcd8d54578e736b363f599fb69ba568f8990` | OK |
