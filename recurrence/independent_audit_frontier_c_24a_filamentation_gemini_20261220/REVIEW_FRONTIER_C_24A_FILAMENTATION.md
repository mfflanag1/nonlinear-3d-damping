# Independent Blind Hostile Cross-Model Audit — Frontier C / 24A (`Material contours, quiet intervals and stellar filamentation`)

- **Target Package (read-only throughout):** `recurrence/frontier_c_qualitative_cpos_mourre_dichotomy/`
- **Producer Audited:** Codex (Frontier C 24A, 20 December 2026)
- **Independent Auditor (3rd model family):** Gemini Neon (XHigh reasoning)
- **Audit Directory:** `recurrence/independent_audit_frontier_c_24a_filamentation_gemini_20261220/`
- **Audit Date (UTC):** 2026-12-20

---

## 1. Executive Verdict & Severity Counts (Blind vs Final)

**Overall Assessment: MATHEMATICALLY STRONG DRAFT — ALL 16 NUMBERED STATEMENTS TRUE; ALL FLAGSHIP THEOREMS SOUND; 3 LOCALIZED/REPAIRABLE PROOF GAPS (INCLUDING ONE GENUINE ARITHMETIC EXPONENT ERROR IN THEOREM 13 MISSED BY THE PACKAGE'S OWN INTERNAL AUDIT); PACKAGING, REPLAY & SCOPE DISCIPLINE EXEMPLARY (ZERO RUNG 7 OVERCLAIMING).**

Every single line of `paper/main.tex` (1,957 lines, 16 numbered results, 56 numbered equations) was audited strictly blind in Phase A before opening any non-TeX file, backed by four independent single-threaded Python verification scripts. The flagship results of 24A — **Theorem 3** (folded material-contour first-derivative positive commutator) & **Corollary 4**; **Theorems 6–7** & **Corollaries 8, 11** (whole-star force-relaxation-requires-filamentation dichotomy for all $1 < k < 7/2$ **without** spectral assumptions); **Theorems 10 & 12** (rate-free instantaneous-well and force-only overlapping-block selection criteria); **Lemma 15** & **Theorem 16** (whole-star escape from every fixed $C^{1,\alpha}$ bound for $1/2 < \alpha \le 1$ at $k = 2$ without future confinement or interior retention) — all hold rigorously.

However, the blind hostile audit caught **one genuine, undeniable mathematical error in a written proof** (**LRG-1**, **Theorem 13**, L1456–L1471: $T\eta^{3/2} = c_0\eta^{5/6} \gg \eta$ blows up relative to $\eta$ by $\eta^{-1/6}$ as $\eta \to 0$, breaking the undressed Duhamel closure as written) and **two additional localized proof gaps** (**LRG-2**, **Corollary 8(1)**, L962–L967: swapped limit order on length-$L$ blocks; **LRG-3**, **Lemma 1**, L179–L184: omitted explicit closed-band coverage hypothesis in the upper nested-circle comparison). Crucially, **Theorem 13's statement remains true** and admits a clean 5-line repair using the exact dressed variable $u = Nh + pNB$ already proved in Theorem 16 under identical hypotheses, with **zero downstream contamination** of any other result in the manuscript. Notably, **both LRG-1 and LRG-2 were missed by Codex's internal `verify/AUDIT.md` and `diagnostics/check.py`**.

### Severity Taxonomy & Counts

- **F (Fatal Flaw):** Statement false or core proof irreparably broken under stated hypotheses.
- **SG (Serious Gap):** Major unproved claim or broken proof step whose repair requires substantial new machinery/hypotheses or compromises flagship conclusions.
- **LRG (Localized / Repairable Gap):** Genuine mathematical error or omitted step in a written proof (breaking an explicit written deduction as stated), strictly localized with a self-contained repair under the paper's stated hypotheses and zero downstream collapse.
- **FS (Fragile / Condensed Step):** Mathematically valid step omitting subtle technical justification (Fubini, operator domain, global regularity, $\ell\to 0$ continuity, orientation, Friedrichs commutator, contraction domain) verified valid upon full reconstruction.
- **ES (Editorial / Scope Slip):** Minor wording, notation, constant-dependence, or prose-reference slip without mathematical impact.

| Category | Phase A (Strictly Blind) | Phase B (Final Unblinded) | Blind → Final Delta |
|---|---:|---:|---:|
| **F** (Fatal Flaw) | **0** | **0** | **0** |
| **SG** (Serious Gap) | **0** | **0** | **0** |
| **LRG** (Localized / Repairable Gap) | **3** | **3** | **0** |
| **FS** (Fragile / Condensed Step) | **7** | **7** | **0** |
| **ES** (Editorial / Scope Slip) | **9** | **9** | **0** |

*Note on LRG-1 classification:* Viewed strictly on its written proof lines L1456–L1471 in isolation, Theorem 13 contains a literally false asymptotic deduction ($c_0\eta^{5/6} \le C\eta$). It is classified as a **high-priority LRG** (rather than F or SG) because (a) the stated theorem is true, (b) zero other results depend on the broken lines, and (c) the complete 5-line repair ($u = Nh + pNB$) already appears inside this manuscript (Section 8.3, Theorem 16) using the exact same hypotheses.

---

## 2. Full Result-by-Result Audit Table (All 16 Numbered Results + Sec. 9)

| # | Result (`\label`) | `main.tex` Lines | PDF Page | Blind Verdict | Final Verdict | Findings | Key Mathematical Verification Notes |
|---:|---|---|---:|---|---|---|---|
| 1 | **Lemma 1** (`stability`) + static comparison | L168–290 | 2 | Statement Sound / LRG-3 | **Statement Sound / LRG-3** | LRG-3, FS-1, ES-2 | Sorted launch `(2.1)`, coercivity `(2.2)` via $C_*^*$ duality ($k>1$), Antonov $3/4$ gap `(2.3)` (blind check $\le 0.590 \le 0.75$ at $k=2$), sharper static comparison `(2.4)`–`(2.5)` all verified. Upper nested-circle bound implicitly assumes closed-band coverage of $\{f>0\}$ (LRG-3; satisfied in all downstream uses via Sec. 5's negative band). |
| 2 | **Lemma 2** (`weak`) | L299–348 | 4 | Sound | **Sound** | FS-2 | Energy-norm unitarity under `(2.3)`, Hilbert–Schmidt mean-ergodic vanishing via finite-rank approximation under (R), nonlinear-to-linear weak limit & flat-$L^2$ uniqueness verified. |
| 3 | **Theorem 3** (`mourre`) [Flagship] | L411–518 | 6 | Sound | **Sound** | FS-3 | Action-angle folded-contour commutator verified analytically & numerically on severely folded contour ($\min\theta_\alpha=-1.025$): exact $Q'$ `(3.7)` (diff $1.9\times 10^{-11}$), two positive terms `(3.8)`, Stokes field disintegration (diff $2.2\times 10^{-6}$), $L_0^2\le 2L_1\le 4L_1$, $|\chi(Y)-\chi(I)|^2\le 9K^2L_2+32K^2L_1$, endpoint `(3.5)` (diff $5.6\times 10^{-17}$), forward correction `(3.6)`. |
| 4 | **Corollary 4** (`escape`) | L529–594 | 7 | Sound | **Sound** | FS-4, ES-3, ES-4 | Patch retention `(4.2)` $\implies$ `(4.3)` & modulus `(4.4)` ($C^{1,\alpha}$, $\log^{-b}$, $C^1$), uniform gradient $\implies$ height bound, and $g_n$ cone-interpolation counterexample scaling $\|\nabla g_n\|_3^2/\|g_n\|_2 \asymp n^{1-\alpha}$ all verified. |
| 5 | **Lemma 5** (`twist`) | L650–689 | 9 | Sound | **Sound** | ES-5 | Lane–Emden $P_*''>0, P_*'''<0$ verified across $k\in[1.2,3.3]$ (incl. $s=0$, edge $r=R_*$, vacuum). Peano kernel $k_u(z)$, $c$-derivative IBP (diff $\le 3.8\times 10^{-8}$), weighted average $\le C(1-z)^{-1/2}$ ($\max\approx 2.015$), $p_0=17/8$, $h_c=\eta^{8/15}$ ($\xi/d\lesssim\eta^{8/255}=o(1)$) exact. |
| 6 | **Theorem 6** (`angular`) [Flagship] | L690–769 | 9 | Sound | **Sound** | FS-5 | Whole-star oscillating circle `(5.5)` for all $1<k<7/2$ WITHOUT spectral assumption verified: $V_\ell\le Ch_c^2/(h_c+\sqrt\ell)$, $\int V_\ell\lesssim h_c^2$, $\int V_\ell^2\lesssim h_c^4\log(2/h_c)$, uniform $1/k$-Hölder $e_\ell$, exterior $\{b=0,f>0\}$ splitting via $f\le v_0+(|f-b|-v_0)_+$ & L730, contradiction with `(2.5)` ($32/15>2$). |
| 7 | **Theorem 7** (`pair`) [Flagship] | L780–932 | 10 | Sound | **Sound** | FS-6 | Two-endpoint linear gradient cost `(6.2)` on quiet windows $\nu_J\le c_\eta T^{-3}/\log(2+T)$ without spectral assumption verified: mean-well extension, residence `(6.3)` (excursions + Cartesian chord; blind check $\max\le 2.00\,b$), force `(6.4)`, dyadic work `(6.5)`, $(s,u)$ crossing chart, phase lift `(6.6)` ($T\Delta=O(1)$, $T\nu_J^{2/5}\to 0$), angle matching. |
| 8 | **Corollary 8** (`alternatives`) [Flagship] | L933–986 | 12 | Statement Sound / LRG-2 | **Statement Sound / LRG-2** | LRG-2 | All 3 items (incl. $\sqrt{4\pi}$ fitted distance & $\beta/3$ exponent) and post-Cor 8 stationary cluster obstruction are TRUE. Written proof of item (1) (L962–967) swaps limit order on length-$L$ blocks; 2-line repair via $M\gg L$ tiling first. |
| 9 | **Lemma 9** (`projection`) | L994–1102 | 13 | Sound | **Sound** | ES-6 | Instantaneous well $P=U_{\Pi_P f}$, $O(1+|\tau|)$ radius derivative, Schwartz averaging, $3/4+o(1)$ contraction, $B\lesssim m$ refinement, $\Var_\HH(P;J)$, energy & virial identities `(7.3)` (blind check rel err $10^{-12}$–$10^{-6}$ across $k\in[1.2,3.3]$) verified. |
| 10 | **Theorem 10** (`selection`) [Flagship] | L1103–1202 | 14 | Sound | **Sound** | ES-7 | Both rate-free sufficient criteria (1) $\int_0^\infty\|R\|_\HH dt<\infty$ and (2) stopped $\sum\Phi(D_i/\delta)\le C_0$ verified in full: scaled force/potential bounds, well switch $M D_i^{2/3}\ll M\Phi(D_i/M)$, bootstrap $K^{1/3}(1+\log K)^{2/3}\delta + C\delta + O_{C_0}(K\delta^{5/3}) < K\delta/2$ closes cleanly. |
| 11 | **Corollary 11** (`fulllimit`) [Flagship] | L1203–1256 | 16 | Sound | **Sound** | — | Full-tail gradient divergence `(7.7)`, mollification of $P''$ in $L^p$ ($p>2$) for $C^{1,1}$ wells, unit phase interpolation, 22A dyadic $\rho>1$ comparison & $2^{2^j}$ sequence remark all verified with zero issues. |
| 12 | **Theorem 12** (`obscriterion`) [Flagship] | L1273–1400 | 17 | Sound | **Sound** | FS-7 | Force-only overlapping block test `(7.9)` without projection/height stop/normalization verified: truncated last unit $W_{i-1}$ trick ($\le 2B_{i-1}(S)$), first-unit Gronwall, convergence $U\to W$, long-time averages $\rightharpoonup G_\infty$, $P(t)\to W$, $G_t\rightharpoonup G_\infty$, reverse comparison `(7.10)` & $\Phi$ subadditivity verified. |
| 13 | **Theorem 13** (`early`) | L1427–1514 | 19 | Statement Sound / **LRG-1** (Broken Exponent) | **Statement Sound / LRG-1** | **LRG-1** | **Genuine proof error:** At $T=c_0\eta^{-2/3}$ with $\|U_{\Pi h}\|_\HH\le C\eta^{3/2}$, the undressed $L^1_t$ source term in L1456–1468 is $T\eta^{3/2}=c_0\eta^{5/6}\gg\eta$ (diverging as $c_0\eta^{-1/6}\to\infty$), invalidating the written deduction of $X\le C\eta$, $\|Nh\|_2\ge c\eta$, and `(8.3)`. Statement is **TRUE**; 5-line repair via Theorem 16's dressed variable $u=Nh+pNB$ under identical hypotheses restores the proof verbatim. Zero downstream impact. |
| 14 | **Corollary 14** (`smooth`) | L1532–1589 | 20 | Sound | **Sound** | ES-8 | Profile convergence $S(-t)g(t)\to a_+\ne 0$, linear-in-$t$ $L^1$ bound & $\mu$-modulus second-difference + segment-subdivision lower bound `(8.6)` verified. |
| 15 | **Lemma 15** (`shell`) | L1599–1702 | 21 | Sound | **Sound** | — | Fourier slice bound `(8.9)` ($\sum 1/|m|=O(1)$), central dual `(8.8)` ($q_0^{3/2}$), shell increment $R^4 l^2\log(\mathrm e/l)$ + dyadic chaining, coupled group bisection ($O(\mathfrak l)$ depths $\times \sqrt{\mathfrak l}$ + $O(1)$ diagonal triangles of side $\sqrt{r_0}$) giving `(8.7)` ($\mathfrak l^{3/2}$) verified with zero issues. |
| 16 | **Theorem 16** (`holder`) [Flagship] | L1703–1841 | 22 | Sound | **Sound** | — | Whole-star escape from every fixed $C^{1,\alpha}$ bound ($1/2<\alpha\le 1$) at $k=2$ WITHOUT future confinement or interior retention verified 100%: $b_\alpha=(15+6\alpha)/(20+14\alpha)$, dressed variable $u=Nh+pNB$ `(8.11)` cancelling $-pDB$, two-scale bounds `(8.12)` ($p_1=\frac{1}{1+\alpha}, p_2=\frac{5}{5+2\alpha}$), $r_0=\eta^2$ split closing $Y/\eta\ll 1$, central exclusion via `(8.8)`, localized forward-shift shear test ($C_{q_0}\|\nabla h\|_2$, zero commutator with $N$), $\alpha=1/2$ meeting point, and free shear sharpness check all exact. |
| — | **Section 9** (`decision`) | L1842–1957 | 23–25 | Sound / Zero Overclaiming | **Sound / Zero Overclaiming** | ES-9 | Explicitly states "Rung 7 remains open" (Abstract & Sec. 9 item 7); Contract line 3 verbatim; 7-clause assessment & hypothesis table accurate; scalar bump energy-surface counterexamples verified. |

---

## 3. Detailed Catalogue of Findings & Repairs

### 3.1 Localized / Repairable Gaps (LRG = 3)

#### **LRG-1 (High Priority) — Theorem 13 (`\label{early}`, `paper/main.tex` L1456–L1471): Undressed Static-Source Exponent Blowup**
- **Location & Written Claim:** Theorem 13 fixes $T = c_0\eta^{-2/3}$ (L1431) and proves $\|U_{\Pi h}\|_\HH \le C\eta^{3/2}$ (L1443). Lines 1456–1471 write the equation for $Nh$ with source $-pDU_{\Pi h} + N[A'\partial_w h]$, estimate its $L^1([0,T];L^2)$ norm by $C(T\eta^{3/2} + X\|M\|_{L^2_t})$, obtain
  $$X + \sup_{[0,T]}\|Nh - L(t)h_0\|_2 \le C\big(\eta + T\eta^{3/2} + X\|M\|_{L^2_t}\big)$$
  (with the first $\eta$ omitted for the supremum alone), and conclude: *"If $\|M\|_{L^2_t}$ is a sufficiently small fixed number then $X\le C\eta$ and $\|Nh\|_2\ge c\eta$ throughout by the inverse group bound and $\|h_0\|_2\asymp\eta$."*
- **Refutation of Written Step:** Because $T = c_0\eta^{-2/3}$,
  $$T\eta^{3/2} = c_0\eta^{-2/3 + 3/2} = c_0\eta^{5/6} \gg \eta, \qquad \frac{T\eta^{3/2}}{\eta} = c_0\eta^{-1/6} \longrightarrow +\infty \quad (\eta \to 0).$$
  Consequently, the written inequality yields only $X \lesssim \eta^{5/6}$ (not $C\eta$) and $\sup_{[0,T]}\|Nh - L(t)h_0\|_2 \lesssim \eta^{5/6} \gg \eta \asymp \|L(t)h_0\|_2$, so neither $X\le C\eta$, nor $\|Nh\|_2 \ge c\eta$, nor `(8.3)` (`\eqref{freecomp}`) follows as written. (The undressed argument only closes up to $T \le c\eta^{-1/2}$.)
- **Complete 5-Line Repair (Zero New Hypotheses):** Use the exact dressed variable already introduced in Section 8.3 (Theorem 16, L1727–1740): let $\mathcal M Z = U_{-pNZ}$ ($\|\mathcal M\|_{\HH\to\HH}\le 3/4$ by `(2.3)`), $B = (1-\mathcal M)^{-1}U_{\Pi h}$, $u = Nh + pNB$, so $A = U_u + B$ and $u(0) = h_0$. Then $\|B\|_\HH \lesssim \eta^{3/2}$, $\|u - Nh\|_2 = \|pNB\|_2 \lesssim \eta^{3/2}$, and
  $$\|B\|_{L^2([0,T];\HH)} \le \sqrt{T}\sup_{[0,T]}\|B\|_\HH \lesssim (c_0\eta^{-2/3})^{1/2}\eta^{3/2} = c_0^{1/2}\eta^{7/6} \ll \eta.$$
  With $F = A'\partial_w h$, $\|F\|_2 \lesssim \|A\|_\HH M$ and $\|\dot B\|_\HH \lesssim \|F\|_2$, the dressed equation $(\partial_t + D)u = -pDU_u + NF + pN\dot B$ cancels $-pDB$ identically. Duhamel + `(8.1)` give $\|U_u\|_{L^2([0,T];\HH)} \le C(\eta + X\|M\|_{L^2_t})$ and $\sup_{[0,T]}\|u - L(t)h_0\|_2 \le CX\|M\|_{L^2_t}$. Adding $\|B\|_{L^2_t\HH} \lesssim \eta^{7/6}$ yields $X \le C(\eta + \eta^{7/6} + X\|M\|_{L^2_t})$, restoring $X\le C\eta$, $\|Nh\|_2 \ge \|u\|_2 - C\eta^{3/2} \ge c'\eta$, and (via free Duhamel on $(\partial_t+D)Nh = -pDA + N[A'\partial_w h]$ on a piece $I$ with $\|A\|_{L^2(I;\HH)}\le C\eta/\sqrt{n}$) `(8.3)` verbatim.
- **Downstream Impact:** None. Sections 1–7 are independent of Section 8; Corollary 14 and Lemma 15 do not use Theorem 13; Theorem 16 already uses the dressed variable $u = Nh + pNB$.

#### **LRG-2 — Corollary 8(1) (`\label{alternatives}`, `paper/main.tex` L962–L967): Swapped Limit Order in Upper Banach Density Proof**
- **Location & Written Claim:** Lines 962–967 state: *"In each length-$L$ block the good small-gradient times have diameter at most $T_0$. Divide by $L$, discard exceptional starts and then send $L$ to infinity."*
- **Refutation of Written Step:** Let $G_K = \{t:\|\nabla f(t)\|_\infty \le K\}$ and let $E_L$ be the set of exceptional starts for window length $L$. On a single length-$L$ block $[a, a+L]$, $|G_K\cap[a,a+L]|/L \le T_0/L + |E_L\cap[a,a+L]|/L$. Because $E_L$ depends on $L$, knowing $d^*(E_L) = 0$ for each fixed $L$ does **not** imply $\sup_{a\ge 0}|E_L\cap[a,a+L]|/L \to 0$ (even for bounded $E_L = [0, 2L]$ under the first hypothesis, the supremum at $a=0$ equals $1$ for every $L$).
- **2-Line Repair:** Fix $L > 2T_0$ first; cover an arbitrary long block $[a, a+M]$ ($M \gg L$) by $\lceil M/L\rceil$ blocks of length $L$ to get
  $$\frac{|G_K\cap[a,a+M]|}{M} \le \frac{\lceil M/L\rceil T_0}{M} + \frac{|E_L\cap[a,a+M]|}{M}.$$
  Take $\limsup_{M\to\infty}\sup_{a\ge 0}$ **first** (using $d^*(E_L)=0$ to eliminate the second term), obtaining $d^*(G_K) \le T_0/L$, and **then** send $L\to\infty$.

#### **LRG-3 — Lemma 1 (`\label{stability}`, `paper/main.tex` L179–L184 & L211–L215): Implicit Closed-Band Coverage in Upper Nested-Circle Comparison**
- **Location & Issue:** Lemma 1 is stated *"On a confined prefix"* without future slack. Its upper nested-circle comparison (*"It is at most this minimum plus $b$ if this and all larger circles up to the end of the occupied band have oscillation at most $b$. Here the interiors are nested energy sublevels containing the bottom of a single well."*) implicitly requires that the entire positive set $\{f>0\}$ at that $\ell$ be covered by the union of closed energy sublevels of $W$ (excluding unbound $e_W \ge 0$ mass outside all closed circles).
- **1-Line Repair:** Explicitly add the hypothesis that $\{f>0\}$ at that $\ell$ lies within the union of the nested closed energy sublevels of $W$. (Every downstream application—Theorem 6—already establishes $e_U \le e_b < 0$ on the entire occupied set via Section 5's negative band.)

---

### 3.2 Fragile / Condensed Steps (FS = 7; All Verified Mathematically Valid)

| ID | Location | Compressed Step & Verification |
|---|---|---|
| **FS-1** | Lem. 1, L227–231 | Fubini justification for $\int p(Du)Z = -\int pu(DZ)$ in Antonov $3/4$ gap `(2.3)`. **Verified:** Tonelli on nonnegative Sturm–Liouville RHS gives $\int p\rho_*|u|^2 < \infty$, while $\int pw^2|Z'|^2/\rho_* \le 4\pi\|Z\|_\HH^2 < \infty$, so Cauchy–Schwarz gives $p|u||DZ|\in L^1$. |
| **FS-2** | Lem. 2, L313–315 & L346–349 | Domain check $pU_u\in\operatorname{Dom}(D)$ in unitarity ($U_u\in H^2_{\mathrm{loc}}$ radial $\implies \int p|DU_u|^2 \le 4\pi\|\rho_*\|_\infty\|U_u\|_\HH^2$) and time-dependent free-flow test $\psi(\tau,z)=\phi(\Phi_{t-\tau}^*(z))$ in flat-$L^2$ uniqueness ($U_*\in C^{4,1/2+}(\R^3)$ globally for all $1<k<7/2$). **Both verified.** |
| **FS-3** | Sec. 3, L381–386 & L410–418 | Continuity of $-\omega_I(I,\ell)>0$ down to $\ell\to 0^+$ despite $\sqrt\ell$ cusp in $I(E,\ell)$ ($\partial_E a\to 0$, $\mathcal T_*$ and $\partial_E\mathcal T_*$ smooth down to $\ell=0$), and positive orientation / winding $+1$ of $\partial D_y(s)$ when $s>0$ (global orientation-preserving fixed-$\ell$ diffeomorphism $\Phi_s$). **Both verified.** |
| **FS-4** | Cor. 4, L537–547 | Implicit monotonicity of $\mu$ in difference-quotient bound and dependence of lower threshold $T_0$ ("for $T$ larger than a fixed constant") on $(J,\kappa)$ via Lemma 2's $L(J,\kappa)$. **Verified.** |
| **FS-5** | Thm. 6, L729–730 & L746–756 | Terse linkage in bounding $\int_{\{b=0,f>0\}} f\,dz$: implicitly splits $f = |f-b| \le v_0 + (|f-b|-v_0)_+$ and applies L730's $L^1$ inner-disk excess bound $O(h_c^4\log(2/h_c))$. **Verified exact.** |
| **FS-6** | Thm. 7, L874–895 | $(s,u)$ crossing proof omits explicitly displaying $\partial_\ell a = (dP[a,a,c])^{-1} = O_\eta(1)$ and $\partial_\ell c = -(dP[a,c,c])^{-1} = O_\eta(1)$, and understates the ODE RHS as "Lipschitz in $s$" while invoking classical IFT (for classical solutions $P''$ is continuous & bounded, so the RHS is $C^1$). **Verified exact.** |
| **FS-7** | Thm. 12, L1378–1389 vs Lem. 9, L1072–1075 | Flow invariance of weak stationary cluster $\mu\in L^\infty_c$ in merely $C^{1,1}$ well $W$ compresses Friedrichs commutator / DiPerna–Lions; applying Lemma 9's contraction to $(P(t),W)$ uses the small $C^{1,1}$ contraction domain (L1054–1071) rather than the $t$-dependent $\HH$-ball of radius $C_0 m(t)$ (L1074). **Both verified valid.** |

---

### 3.3 Editorial / Scope Slips (ES = 9)

1. **ES-1 (Sec. 1, L147):** *"on a regular patch"* omits *"with the local twist `(3.1)`"* (present in Abstract L65).
2. **ES-2 (Lem. 1, L190):** *"and all other rays are unchanged"* should read *"and outside the enlarged perturbed patch $f(0)=f_*$ is unchanged."*
3. **ES-3 (Cor. 4, L561):** *"For $k=2$ a modulus of $\nabla f$ suffices after adding $Cl$ for the star."* On a neighborhood of interior $K_J\Subset\{E<e_c\}$, $f_*$ is $C^\infty$ for **all** $1<k<7/2$ (only global $C^{1,\alpha}$ across $E=e_c$ needs $k\ge 2$), and substituting $\mu_f(l)+Cl$ adds $Cl/\eta$ in `(4.4)` (absorbed in the $C^{1,\alpha}$ and log specializations).
4. **ES-4 (Cor. 4, L544–547):** Constants in $C\eta^{-1/(1+\alpha)}$, $C_b\eta^{-1}[\log(1/\eta)]^{-b}$, and $C/\eta$ also depend on $(J,\kappa,K)$.
5. **ES-5 (Sec. 5, L614):** Calls the stellar flow *"smooth"*, whereas $\nabla U_*\in C^{3,k-1}$ at $r=R_*$ for non-integer $k\in(1,7/2)$ (amply $C^{1,1}$ for Gronwall).
6. **ES-6 (Lem. 9, L1015):** Writes *"`(5.1)`'s expression in potential derivatives is $2(sW(\sqrt s))''=(3W'/r+W'')/2$"* — the algebraic identity is exact and equals $P''(s)$, which is **half** of `(5.1)`'s LHS $2P''(s)=4\pi\rho_f+m_W/r^3$.
7. **ES-7 (Thm. 10, L1122):** The proved all-future height bound *"$C\delta$"* has $C=K/2$ depending on $C_0$.
8. **ES-8 (Cor. 14, L1532–1543 & L1570–1585):** Main statement omits *"for sufficiently small $\delta$"* (needed to absorb $o(\delta)$ from `(8.5)`; stated only in the *"In particular"* sentence L1542–1543), and the L1570 display writes $\|\nabla h\|_{L^1(K_a)}$ before L1584 clarifies slack inside $K_a$.
9. **ES-9 (Sec. 9, L1858):** Scalar bump counterexample sets $a'=\eps r$, making the implicit constant in $|P'|\lesssim\eps r$ depend on fixed $B$ (taking $a'=(\eps/B)r$ removes $B$-dependence).

---

## 4. Independent Blind Python Verification Summary (Phase A)

All four blind scripts were executed single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit dir, runtime $< 10\text{ s}$ total) prior to blind freeze; all exited with code 0:

1. **`scripts/blind_check_1_core_identities.py`** (`logs/blind_check_1.log`):
   - Solved Lane–Emden ODE for $k\in\{1.2,1.5,2.0,2.5,3.0,3.3\}$ ($n\in[2.7,4.8]$): verified $P_*''>0$, $P_*'''<0$ everywhere on $[0,R_{\mathrm{orb}}^2]$ (incl. $s=0$, edge $r=R_*$, vacuum), and $|(3U_*'/r+U_*'')/2 - P_*''| = 1.11\times 10^{-16}$.
   - Verified Antonov $3/4$ gap `(2.3)` on $k=2$ star for 3 radial test potentials: ratios $0.58976, 0.58745, 0.30853 \le 0.75$.
   - Verified Theorem 3 on a **severely folded** contour ($\min\theta_\alpha = -1.025 < 0$, $\max\theta_\alpha = 2.076$): $\langle I\theta_\alpha\rangle = 1.4000000000$, endpoint $Q$ identity diff $= 5.55\times 10^{-17}$, exact $Q'$ `(3.7)` vs RK4 finite difference $= 1.94\times 10^{-11}$, two positive terms `(3.8)` ($0.02311 + 0.02190 = 0.04502$ vs $0.04499$), Stokes field formula ($0.004229$ vs $0.004227$), $L_0^2/L_1 \le 2.0000 \le 4$, $|\chi(Y)-\chi(I)|^2/(9K^2L_2+32K^2L_1) \le 0.3751 \le 1$.
   - Verified Lemma 5 divided-difference kernel $k_u(z)$ and $c$-derivative IBP (diff $\le 3.83\times 10^{-8}$), weighted average $\max_z \sqrt{1-z}\int |(zk_u)'|\frac{du}{\sqrt{u(1-u)}} = 2.0148$, exponents ($z^{-4/9}, (1-z)^{-17/18}$, margins $1/15, 2/15 > 0$), Theorem 6 $V_\ell$ integrals, and Theorem 7 $T\Delta \approx 2.15$, $T\nu^{2/5}\to 0$ across $T\in[10,10^9]$.
2. **`scripts/blind_check_2_well_and_escape.py`** (`logs/blind_check_2.log`):
   - Verified Lemma 9 virial identity $\EE(f_*)=-\|U_*\|_\HH^2/4$ across $k\in[1.2,3.3]$ (rel err $6.9\times 10^{-12}$ to $1.5\times 10^{-6}$).
   - Verified $\Phi(u)=[u\log(\mathrm e+1/u)]^{2/3}$ monotonicity, concavity of $u\log(\mathrm e+1/u)$, subadditivity ($\max\text{ ratio }1.000000$), scaling $\Phi(au)\le a^{2/3}(1+|\log a|)^{2/3}\Phi(u)$, 22A dyadic $\rho>1$ & $2^{2^j}$ sequence ($\sum \Phi(2^{-3j})=0.6828$).
   - Verified Cor. 4 $g_n$ scaling, Thm. 13 shear check, Cor. 14 $-4$ second-difference factor, Lem. 15 shell increment $R^4l^2\log(\mathrm e/l)$ & central dual $q_0^{3/2}$, Thm. 16 $b_\alpha, p_1, p_2$ ($b_\alpha[1+p_2(1+\alpha)]=1.500000$ and $\alpha=1/2$ meeting point), and Sec. 9 scalar bump counterexample.
3. **`scripts/blind_check_3_residence_and_reverse.py`** (`logs/blind_check_3.log`):
   - Verified Theorem 7 residence bound `(6.3)` across 6 adversarial trajectories (exact radial, tiny $\ell$, grazing oscillators, high-speed crossings) at $b\in\{0.2,0.05,0.01,0.002\}$: $\max (\int_{r<b}|w|dt)/b = 1.999$.
   - Verified force bound `(6.4)`, Theorem 10 bootstrap closure ($K=33668.2, \delta=3.54\times 10^{-4} \implies \text{ratio } 0.4934 < 0.5$), and Theorem 12 full/truncated overlapping block inequalities ($\max 0.318 \le \sqrt{2}$, $\max 0.834 \le 2$).
4. **`scripts/blind_check_4_findings.py`** (`logs/blind_check_4.log`):
   - Quantitatively demonstrated **LRG-1** (Theorem 13 undressed $T\eta^{3/2}/\eta = c_0\eta^{-1/6}$ growing to $10.0$ at $\eta=10^{-12}$ vs dressed $\sqrt{T}\eta^{3/2}/\eta = c_0^{1/2}\eta^{1/6} = 3.16\times 10^{-3} \to 0$) and **LRG-2** (Corollary 8(1) direct length-$L$ fraction $=1.000$ for bounded $E_L=[0,2L]$ vs $M\gg L$ tiling bound converging to $T_0/L$).

---

## 5. Phase B Unblinded Verification & Isolated Replay

After cryptographically freezing Phase A (`blind/BLIND_VERDICTS.md`, SHA-256 `fee07c84189cf7e464fedc208a195cb96745a1b01ad6e0f6a6ac3b4591c6a6e2`), all metadata and verification files were audited (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, `diagnostics/check.py`, `diagnostics/check.log`, `verify/replay.py`, `verify/reproduce.sh`, `verify/build.log`, `PACKAGE.sha256`, `verify/INPUTS.sha256`) and a clean standalone copy was replayed inside `replay/frontier_c_qualitative_cpos_mourre_dichotomy/`:

| Verification Gate | Result | Evidence |
|---|---|---|
| Isolated `sh verify/reproduce.sh --with-inputs` | **PASS (exit 0)** | `logs/reproduce.log` (10 s runtime) |
| Closed package hashes (`PACKAGE.sha256`) | **PASS (59 entries + manifest = 60 files)** | Exact match, zero symlinks/stray/hidden files |
| Bundled inputs (`verify/INPUTS.sha256`) | **PASS (47 digests + 11 source anchors)** | Pinned digest `28b0b919...`; spot-checked `CONTRACT.md`, `angle_time` `\label{approx}`, `17A` `\label{eq:observe}`, `4B v3` `100000` |
| Diagnostics & negative controls | **PASS (188 checks + 24 failing mutants)** | Byte-identical stdout to `diagnostics/check.log` |
| Independent 3-pass `pdflatex` build & `cmp` | **PASS (`TEX_EXIT=0`, `CMP_EXIT=0`)** | Byte-identical 25-page PDF (`f5ce42f5acfd0e2947b3bf42838c4911c7480fdbfe363c642c0401a3e233dbcf`) in `replay_pdf_cmp/main.pdf` vs distributed `paper/main.pdf` |
| Final TeX warnings / bad boxes / undefined refs | **PASS (0 warnings)** | `FINAL_WARN_COUNT=0` (verified independently from `replay_pdf_cmp/main.log`) |
| Rung 7 overclaiming check | **PASS (ZERO overclaiming)** | `paper/main.tex`, `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md` all explicitly state *"Rung 7 remains open"*, quote Contract line 3 verbatim, and keep receipt `unfiled: true`, `review: pending`, `base_revision: 0` |

---

## 6. Blind-vs-Unblinded Diff

- **Severity Counts & Verdicts:** **0 changes** between frozen blind Phase A (`F=0, SG=0, LRG=3, FS=7, ES=9`) and final Phase B (`F=0, SG=0, LRG=3, FS=7, ES=9`).
- **Value Added by Blind 3rd-Family Audit (Missed by Codex's Internal `verify/AUDIT.md` & `diagnostics/check.py`):**
  1. **LRG-1 (Theorem 13, L1456–L1471):** Completely missed by `verify/AUDIT.md` (Sec. 6 item 2) and `diagnostics/check.py` (which checked `2 - 3*(2/3) == 0` for the final power and checked `dressing` for Theorem 16, but never checked $T\eta^{3/2}$ vs $\eta$ in Theorem 13!).
  2. **LRG-2 (Corollary 8(1), L962–L967):** Strikingly, `verify/AUDIT.md` (Sec. 4 bullet 4) states the *intended* right limit order (*"Only after taking the upper time fraction does the larger length tend to infinity"*), whereas `paper/main.tex` L962–967 omits the outer $[a,a+M]$ ($M\gg L$) block tiling and writes *"Divide by $L$, discard exceptional starts and then send $L$ to infinity"*, swapping the limits.
  3. **LRG-3 (Lemma 1, L179–L184):** `verify/AUDIT.md` (Sec. 1 bullet 6) relies on *"all larger occupied circles"*, whereas Lemma 1's opening statement does not explicitly hypothesize closed-band coverage of $\{f>0\}$.
  4. **All 7 FS and 9 ES items** (including ES-6 Lemma 9 L1015 factor-of-2 prose reference to `(5.1)`, ES-3 Corollary 4 L561 $k=2$ vs all $1<k<7/2$ on interior $K_J$, ES-8 Corollary 14 omitted small-$\delta$ quantifier, and ES-9 Section 9 $B$-dependence) were caught blind and absent from `verify/AUDIT.md`.

---

## 7. UTC Audit Timeline (`logs/timeline.log`)

| UTC Timestamp | Event |
|---|---|
| `2026-12-20T17:53:51Z` | `AUDIT_START` |
| `2026-12-20T17:53:52Z` | `START_HASHES_PINNED` (all 60 target files SHA-256 + stat pinned) |
| `2026-12-20T17:54:00Z` | `PHASE_A_BLIND_TEX_READ_START` (`paper/main.tex` ONLY) |
| `2026-12-20T18:24:12Z` | `BLIND_PYTHON_SCRIPTS_START` |
| `2026-12-20T18:24:13Z` | `BLIND_PYTHON_SCRIPTS_END` (4 independent scripts verified) |
| `2026-12-20T18:56:19Z` | `PHASE_A_BLIND_FROZEN` (`blind/BLIND_VERDICTS.md` + `hashes/BLIND_FREEZE_SHA256.txt`) |
| `2026-12-20T18:56:30Z` | `PHASE_B_UNBLIND_START` |
| `2026-12-20T18:57:01Z` | `REPLAY_START` (`sh verify/reproduce.sh --with-inputs` in isolated `replay/`) |
| `2026-12-20T18:57:11Z` | `REPLAY_END` (exit 0) |
| `2026-12-20T18:57:35Z` | `INDEPENDENT_PDF_CMP_DONE` (`cmp` exit 0, 0 final TeX warnings) |
| `2026-12-20T18:58:05Z` | `END_HASHES_PINNED_AND_VERIFIED` (100% START==END invariance + blind freeze integrity) |

---

## 8. Isolation & Hash Invariance Proof

- **Zero git commands run**; zero shared registry or handoff files touched; zero `/tmp` files written (`TMPDIR` kept strictly inside audit directory; no shell here-docs used).
- **Target directory (`frontier_c_qualitative_cpos_mourre_dichotomy/`, 60 files) 100% invariant (bit-for-bit content, size, mtime, and mode):**
  - `hashes/START_SHA256.txt` SHA-256: `91da4d7ba906aa118998b2acaf8888df1226ffa56b53d1bdf11c91c11fb20c44`
  - `hashes/END_SHA256.txt` SHA-256:   `91da4d7ba906aa118998b2acaf8888df1226ffa56b53d1bdf11c91c11fb20c44` (`cmp` exit **0**)
  - `hashes/START_STAT.txt` SHA-256:   `e1e7d96a7f802b7ddff03c5fe56831b521dc3b7ac5dd5139702cd9e5ecde8aaf`
  - `hashes/END_STAT.txt` SHA-256:     `e1e7d96a7f802b7ddff03c5fe56831b521dc3b7ac5dd5139702cd9e5ecde8aaf` (`cmp` exit **0**)
- **Phase A Blind Freeze Integrity:** `shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt` exited **0** (`blind/BLIND_VERDICTS.md` = `fee07c84189cf7e464fedc208a195cb96745a1b01ad6e0f6a6ac3b4591c6a6e2`, all 4 blind scripts and 4 blind logs untouched since `2026-12-20T18:56:19Z`).
