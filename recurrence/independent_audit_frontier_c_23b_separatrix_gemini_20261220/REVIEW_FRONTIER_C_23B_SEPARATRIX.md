# Independent Hostile Cross-Model Audit Report — Frontier C / 23B

**Target Package:** `recurrence/frontier_c_vrr_autonomous_two_integral_cycle/`  
**Manuscript:** *Stellar beats and separatrix splitting in the radial layer — Autonomous Poisson feedback in a pure index-two star* (`paper/main.pdf`, 24 pages, 9 TeX sources, 1,820 lines)  
**Producer Audited:** Codex (Frontier C 23B, 20 December 2026)  
**Independent Auditor:** Gemini (3rd independent model family; strict blind-first hostile cross-model protocol)  
**Audit Directory:** `recurrence/independent_audit_frontier_c_23b_separatrix_gemini_20261220/`  
**Audit Date (UTC):** 2026-12-20 (`16:28:41Z` – `17:00Z`)

---

## 1. Executive Verdict & Severity Counts

**OVERALL VERDICT: MATHEMATICALLY SOUND — PASS WITH LOCAL REPAIRS (0 Fatal Flaws, 0 Serious Gaps).**

Every core theorem, proposition, lemma, algebraic constant, sign, scaling law, limiting calculation, numerical check, and scope boundary in Frontier C 23B survives hostile line-by-line audit, independent blind symbolic/numerical verification, and isolated offline replay:
- **Theorem 2** exact self-generated $\ell=4$ launch coefficient $-25\,\mathsf{P}_4(W_0^2)/256$ (giving $+\frac{25}{256}$ in $(L_4, Z)_{\mathcal H}$ by the gravitational sign) and multiplier $\delta^2\log(1/\sqrt\delta)$: **VERIFIED EXACT** (SymPy Laurent residue + direct contour integration).
- **Theorems 3, 4, 5** autonomous 3D Vlasov–Poisson tracking on $0\le t\le S/\delta$, strong inner match through $t=\delta^{-3/4+\eta}$, and $N$ non-rigid beat windows with fitted spatial $L^2$ force gap $c\varepsilon\delta$: **VERIFIED SOUND** (with local repairable omissions in quantifiers, explicit spatial-evenness invocations, coercivity split phrasing, and $S$-dependence).
- **Proposition 6** exact reversible $\ell=4$ work $\mathcal W_4 = -\frac12[\|U_4\|_{\mathcal H}^2]_{t_1}^{t_2}$, opposite-sign kinetic work, cubic coefficient $-8t^2 b_2' h_1^2 J^{-2} n_3^2 Q$, and acceleration $\mathsf{P}_4\ddot V(0) = +\varepsilon^3\mathsf{P}_4\mathcal V[[b,\mathcal C b],\mathcal C b]$: **VERIFIED EXACT**.
- **Theorems 7 & 8** high-energy splitting of 22B's frozen angular separatrix at $h^2\log(1/h)$ (Eq. 7.3) and $\tau^2$ (Eq. 7.4), Table 8.1 reproduced to all 7 decimal digits, direct perturbed trajectory separation $(F_u - F_s)/\rho = 0.0672103$ vs predicted $\mathcal S_{m/2}(e_2^4) = 0.0672113$ (ratio $0.999985$), negative controls $\mathcal S(e_1^2)=\mathcal S(W^2)=0$, complex-strip analyticity in $D_*>1$, $D_*\downarrow 1$ and $b\to\infty$ ($1/2$) limits: **VERIFIED EXACT**.
- **Theorem 9** universal breakdown of every fixed smooth continuation of 22B's action coefficient through the first beat ($\ge c\delta$ physical tube rms / $\ge c\delta^{3/2}$ phase volume error): **VERIFIED SOUND** (with **1 concrete exponent oversight `LRG-1`** in the unnumbered shrinking-interval remark at the end of the proof, `consequences.tex` L138–143, which the author's own `verify/AUDIT.md` also missed).
- **Rung 7 Compliance & Reproducibility:** **ZERO Rung 7 overclaiming** (`Rung 7 OPEN` across TeX, `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`); 37/37 pinned sibling inputs match live workspace bytes; 67/67 diagnostic paired checks + `--negative` fault injections pass; 0 final TeX warnings and 0 bad boxes; fresh 3-pass `pdflatex` PDF is **byte-identical** (`cmp` exit 0) to archived `paper/main.pdf`; 62/62 target files are **100% hash- and stat-invariant**.

### Explicit F / SG / LRG / FS / ES Counts (Blind vs. Final)

| Severity Code | Definition | Phase A (Blind) | Phase B Delta | Final Count |
|---|---|---:|---:|---:|
| **F** | Fatal flaw (false theorem, counterexample, broken core mechanism) | **0** | 0 | **0** |
| **SG** | Serious gap (nontrivial non-local gap needing substantial new mathematics) | **0** | 0 | **0** |
| **LRG** | Local repairable gap (missing quantifier/hypothesis, local invalid step, unstated symmetry) | **8** | 0 | **8** |
| **FS** | Formal / statement-interface / framing slip (statement vs. proof phrasing, verbal factor, topology) | **5** | 0 | **5** |
| **ES** | Editorial / stylistic (symbol overloading, terse exposition, cross-references, polish) | **11** | 0 | **11** |

---

## 2. Full Result-by-Result Verification Table

| Result | TeX Source & Lines | Blind Status | Final Status | Key Checks & Findings |
|---|---|---|---|---|
| **Lemma 1** (Free geometry: $P,\gamma\in C^2(E,J^2)$, $\pi\le\Delta\le 2\pi-c_0$, sublevel $O(s^\kappa)$) | `paper/setup.tex` L38–86 | PASS | PASS | Exact $\mathcal B''=U_*'/(2r)+2\pi\rho_* > 0$, $\mathcal B'''<0$, $C^{5,1/2}$ edge, $J^2=ubC(0)$, Binet Sturm comparison, analyticity on $J\ge J_0$, divided-difference sublevel bound; verified directly on $n=7/2$ Lane–Emden ODE (`blind_check_3`). Polarization gap (1.2) radial weight $3(U_*'/r+4\pi\rho_*)/(r^2 s^3)$ & ratio sup $3/4<1$ verified exact. Findings: `ES-1`, `ES-2`. |
| **Theorem 2** (Launch $\ell=4$ field $\delta^2\log(1/h)L_4$, exact coeff $-25\mathsf P_4(W_0^2)/256$) | `paper/launch.tex` L126–175 | PASS (minor LRG) | PASS (minor LRG) | SymPy exact residues `(1, d_C/4, -15d_C^2/64 - S_2/32)`, (2.3)–(2.4), circle averages, `<D_A>_{n|e}=(-25W_0^2+76e^tA^2e-22S_2)/256`, total mean $0$, Poisson sign flip to $+25/256$ in (2.10), direct contour numerics (`err=2.65e-7`), $L^s$ compactness ($6/5<s<3/2$), Abel nonvanishing (`blind_check_1`). Findings: `LRG-5`, `ES-3`. |
| **Theorem 3** (Autonomous 3D Vlasov–Poisson tracking on $0\le t\le S/\delta$, confinement ceiling) | `paper/outer.tex` L3–234 | PASS (local LRGs) | PASS (local LRGs) | Planar layer potential TV bound ($|s|^{-1/2}$ Hessian, $\partial_s^2 W$ finite measure), Picard $C^\infty_{\tau,n} C^{1,\beta}_\lambda$, small-divisor averaging (3.3), Fenchel stability (3.4), moving visit estimate (3.6) and $T_f u$ identity verified sound. Findings: `LRG-2`, `LRG-3`, `LRG-4`, `FS-4`, `ES-1`, `ES-5`, `ES-6`. |
| **Theorem 4** (Strong inner tube match through $t=\delta^{-3/4+\eta}$, $0<\eta<1/4$) | `paper/early.tex` L3–232 | PASS (local LRGs) | PASS (local LRGs) | Exact $\mathcal L l, \mathcal L k, \mathcal L b'$ cancellations, (4.2) $|A_J\overline T+T_C|\le CJ$ through $r_+\to 0$, plane Fourier orders $\{0,\pm 2\}$ of $F^0$, small divisor $e^{\pm 2i\Delta}-1$ vanishing only at $J=0$, rotation-derivative bound on $Z_h$, moving-field identity (4.6), Gronwall closing at $\tau=h^{1/2+2\eta}$. Findings: `LRG-6`, `LRG-7`, `LRG-8`, `ES-1`, `ES-4`. |
| **Theorem 5** (Interior beats: $N$ window pairs with fitted $c\varepsilon\delta$ spatial $L^2$ force gap) | `paper/beats.tex` L8–114 | PASS | PASS | Positive compact $\psi G_2\psi$ distinct eigenvalues $\lambda_1>\lambda_2>0$, $\mathcal L_d = d\partial_\phi\mathcal C$ sign and rotation $R_{-\lambda_i\tau}$, cubic expansion (5.2)–(5.3), odd linear background translation projection preserving rotational gap. Findings: `ES-5`, `ES-11`. |
| **Proposition 6** (Reversible $\ell=4$ work $\mathcal W_4=-\frac12[\|U_4\|_{\mathcal H}^2]_{t_1}^{t_2}$) | `paper/beats.tex` L116–182 | PASS (minor FS) | PASS (minor FS) | Exact $\mathcal W_\ell$ and opposite-sign kinetic force work (`blind_check_3`), SymPy verified nested bracket $-8t^2 b_2' h_1^2 J^{-2} n_3^2 Q$, $\mathfrak b$-pairing elimination of nonlocal $\mathcal V$, and Eq. (5.6) $+\varepsilon^3\mathsf P_4\mathcal V[[b,\mathcal C b],\mathcal C b]$ (`blind_check_1`). Findings: `FS-5`, `ES-7`. |
| **Theorem 7** (High-energy splitting functional $\mathcal S$ on Neumann separatrix) | `paper/split.tex` L16–289 | PASS (minor FS) | PASS (minor FS) | SymPy `{H_*,F}=0`, resolvent identity, pulse ODEs (6.3), shift $m$ (6.4), return map $y\mapsto y-2m$ (6.5), pulse sum sign (6.7), Table 8.1 reproduced to all 7 digits, direct perturbed $(F_u-F_s)/\rho = 0.0672103$ vs $0.0672113$ (ratio `0.999985`), negative controls $\mathcal S(e_1^2)=\mathcal S(W^2)=0$, complex-strip analyticity in $D_*>1$, $D_*\downarrow 1$ & $b\to\infty\to 1/2$ limits (`blind_check_2`). Findings: `FS-1`, `ES-8`, `ES-9`. |
| **Theorem 8** (Realizing launch $h^2\log(1/h) s_{\rm in}$ and slow $\tau^2 s_{\rm out}$ splittings) | `paper/selection.tex` L14–172 | PASS (minor FS) | PASS (minor FS) | SymPy sphere brackets (7.2), $K_4^0$ Green kernel $r_<^4/(9r_>^5)$ (`err=6.7e-16`), exact formulas (7.3) $s_{\rm in}$ & (7.4) $s_{\rm out}$, proportional-$A$ negative control (`-1.03e-11`), witness `diag(-1,2,-1)/3`, sum-zero plane nonvanishing (`-0.1257`), $j\downarrow 0$ amplification, discrete zero sets in $D_*>1$ (`blind_check_1`, `3`, `4`). Findings: `FS-2`, `ES-10`. |
| **Theorem 9** (Breakdown of every smooth continuation on first beat: $\ge c\delta$ rms / $\ge c\delta^{3/2}$ vol) | `paper/consequences.tex` L11–147 | PASS (1 LRG in remark, 1 FS) | PASS (1 LRG in remark, 1 FS) | Hardy/tube bounds, weak form (8.2), exact affine conversion $\lambda_2^2+K\lambda_2-C=(\lambda_2-\lambda_1)(\lambda_2-\lambda_3)F$, finite-passage $C^2_\tau$ argument, radial phase independence, §8.1 clocks/work & budget $T_{\rm end}=o(\delta^{-3/2})$. **Key finding `LRG-1`** in shrinking-interval remark (L138–143); also `FS-3`. |
| **Main overview, Table 8.1 & §9 Contract/Rung 7** | `paper/main.tex` L1–147 | PASS | PASS | Summary table scalings ($c\delta$ rms, $c\delta^{3/2}$ volume, $O_N(\sqrt\delta)$ $C^1$) verified; Table 8.1 verified to 7 digits independently; verbatim Contract Line 3 & all 7 Rung 7 clauses (`Rung 7 OPEN`) verified accurate. Finding: `ES-11`. |

---

## 3. Detailed Catalogue of Findings & Concrete Repairs

### A. Local Repairable Gaps (8 LRGs)

1. **`LRG-1` — `paper/consequences.tex`, L138–143 (Theorem 9 proof, shrinking-interval remark — exponent mismatch $h^{1/2}$ vs. $s^2$):**
   - *Issue:* Line 139 proves $c s^2 \le C_B[(1+h/s)r_\delta([s,2s]) + \delta^\beta + h^{1/2} + h/s]$ using $1/2$-Hölder regularity of $\nabla V$ (L141), and line 143 asserts: *"In particular for $s = \delta^\sigma$ with $0 < \sigma < \min(\beta/2, 1/6)$ one has $r_\delta([s,2s]) \ge c'\delta^{2\sigma}$."* Since $h = \delta^{1/2}$, the term $h^{1/2} = \delta^{1/4}$ is $o(s^2) = o(\delta^{2\sigma})$ **only for $\sigma < 1/8$**, NOT $\sigma < 1/6$. Whenever $\beta > 1/4$ and $\sigma \in [1/8, \min(\beta/2, 1/6))$, $h^{1/2} = \delta^{1/4}$ dominates $c s^2 = c\delta^{2\sigma}$, so line 139 fails to yield any positive lower bound on $r_\delta([s,2s])$.
   - *Impact:* Affects only this extra remark at the end of Theorem 9's proof; does **not** affect the statement of Theorem 9 (`th:floor`) or §8.1.
   - *Local repair:* Replace $1/2$-Hölder with uniform $C^{1,\gamma}$ regularity of $V = \mathcal V a$ for any $\gamma \in (2/3, 1)$ (already established in `launch.tex` L77, e.g., $\gamma = 3/4 \implies h^{3/4} = \delta^{3/8} \ll \delta^{1/3} < \delta^{2\sigma}$ for all $\sigma < 1/6$); alternatively restrict $\sigma < \min(\beta/2, 1/8)$ (which still excludes $O(\delta^{3/2})$ physical tube rms error since $1 + 2\sigma < 5/4 < 3/2$).

2. **`LRG-2` — `paper/outer.tex`, L3–14 (Theorem 3 statement — missing small-$\delta$ quantifier):**
   - *Issue:* Theorem 3 omits *"for all sufficiently small $\delta > 0$ (depending on $S$ and the data)"*, which is required to exclude both the phase stop $\|d_g\|_2 = 1$ (L185–186) and ceiling contact (L231–233).
   - *Local repair:* Insert the small-$\delta$ quantifier in Theorem 3 (matching Theorem 5, `beats.tex` L14–15).

3. **`LRG-3` — `paper/outer.tex`, L143–156 (Theorem 3 proof — unstated spatial evenness for even gap (1.2)):**
   - *Issue:* Applies the **even** spatial gap \eqref{eq:gap} (via $P_m$) to $U = V_g - V$ without noting that $U$ is spatially even (odd $\ell=1$ translations have zero gap in \eqref{eq:gap}).
   - *Local repair:* Note in one sentence that simultaneous inversion $(x,v)\mapsto(-x,-v)$ holds for $f(0)$, is preserved by classical 3D Vlasov–Poisson, and holds for $V$, so $U$ is spatially even.

4. **`LRG-4` — `paper/outer.tex`, L233 & L162 (Theorem 3 proof — $S$-dependence in energy drift & Gronwall):**
   - *Issue:* Line 233 states energy drift $o(1) + O(\delta S)$ with an apparently $S$-independent constant, whereas §3.1 only establishes exponential-in-$S$ bounds on $\|\nabla_n a\|_\infty$ and hence $\|\dot V\|_\infty \le C_S$, giving $O_S(\delta)$. Similarly L162 writes $C\sqrt{\log(2/\rho)}$ instead of $C_S\sqrt{\log(2/\rho)}$ from \eqref{eq:blog} (L184 correctly restores $C_S$). Harmless since $S$ is fixed before $\delta\to 0$.
   - *Local repair:* Write $O_S(\delta)$ on L233 and $C_S$ on L162.

5. **`LRG-5` — `paper/launch.tex`, L126–134 (Theorem 2 — bottom endpoint $E=U_*(0)$ and $\mathsf P_{\ge 6}$ statement):**
   - *Issue:* (a) The integral \eqref{eq:L4} extends to $E=U_*(0)$, whereas `setup.tex` L127 established boundedness of $R_\lambda$ in $\mathcal H_\ell^*$ only "away from the bottom". (b) *"There is no higher degree at this logarithmic order"* is informal.
   - *Local repair:* Note $|R_{E,0} Z_4|\le C(E-U_*(0))^{-1/4}\|Z_4\|_{\mathcal H}$ and $W_0 = O((E-U_*(0))(1+|\log(E-U_*(0))|))$ by \eqref{eq:vreg}, making \eqref{eq:L4} manifestly bounded on $\mathcal H$; state explicitly $\mathsf P_{\ge 6} V_g(0)/(h^2\log(1/h))\to 0$ in $\mathcal H$.

6. **`LRG-6` — `paper/early.tex`, L166–184 (Theorem 4 coercivity \eqref{eq:coerc} — split threshold and quantifiers):**
   - *Issue:* (a) *"Below the allowance use \eqref{eq:cost} and the box"* is ambiguous: if read as $\mathcal R \le C_1 h^{2+2\kappa}$, then $\mathcal E + C_1 h^{2+2\kappa} = \mathcal R - \frac12\|U\|_{\mathcal H}^2 + C_1 h^{2+2\kappa}$ can be negative when $C_{\rm box} > 6$. Splitting at $\mathcal R \le h^{2+2\kappa}$ and choosing $C_1 > C_{\rm box} + 1$ guarantees positivity and closes the bound. (b) Omits explicit quantifiers $0 < h \le h_0(\kappa)$, $\tau\in[0,1]$, and trajectory assumption (height conservation).
   - *Local repair:* State the threshold $\mathcal R \le h^{2+2\kappa}$, $C_1 > C_{\rm box}+1$, and quantifiers $h \le h_0(\kappa)$, $\tau\in[0,1]$ along the launched trajectory.

7. **`LRG-7` — `paper/early.tex`, L181–184 (Theorem 4 coercivity \eqref{eq:coerc} — unstated spatial evenness of $U_\psi$):**
   - *Issue:* Invokes duality in the even spatial gap \eqref{eq:gap} on the weak limit $U_\psi$ without noting $(-x,-v)$-invariance of $f(t)$, $B^l_h$ (including $G, \widetilde M_h, F^0, Z_h$), and $V^l$.
   - *Local repair:* Add one sentence verifying $(-x,-v)$-invariance of $X_w, T, Q_i, G, \widetilde M_h, F^0, Z_h$, so $d_g$ is even in $(x,v)$ and $U_\psi$ is spatially even.

8. **`LRG-8` — `paper/early.tex`, L73 & L189–198 (Theorem 4 — $v_i\in C^2(0,\infty)$ across $r=R_*$ and $C^1$ IBP):**
   - *Issue:* (a) L73 uses second derivatives of $Q_i$ on the enlarged band $E\le e'$ (crossing $r=R_*$), whereas `launch.tex` \eqref{eq:vreg} stated $v_i\in C^2$ only "near zero". (b) L189–198 uses Poisson-bracket IBPs with $B^l_h\in C^1_c$ and $V^l\in C^{1,\beta}$.
   - *Local repair:* Note $v_i\in C^2(0,\infty)$ globally because $\rho_q\in C^0(0,\infty)$ vanishes as $O((R_*-r)_+^{5/2})$ at $R_*$; note $C^1$ mollification of $B^l_h$ justifies the bracket IBPs in \eqref{eq:energy}.

### B. Formal / Statement-Interface / Framing Issues (5 FSs)

1. **`FS-1` (`paper/split.tex`, L24–25 vs. L158–160):** Theorem 7 states *"smoothly varying reference quadratics"*, whereas Theorem 8(1) uses sequential convergence as $h\to 0$; Theorem 7's proof (L158–160) already proves the sequential/convergent statement. Align statement with proof.
2. **`FS-2` (`paper/selection.tex`, L16–18 vs. L170 & `consequences.tex`, L76–78):** Theorem 8 states *"at a high angular energy above the action cutoff"*, whereas Theorem 9 requires $K$ large enough that $M_C = -1/(2K)+O(K^{-2})\ne 0$; §7.4 L170 already proves *"arbitrarily high levels"*. Strengthen Theorem 8 statement to *"at arbitrarily high angular energies above the action cutoff"*.
3. **`FS-3` (`paper/consequences.tex`, L23–24 vs. L90–98, L122–126):** Clarify *"profiles twice continuously differentiable in slow time with these phase derivatives"* explicitly as $C^2_\tau C^1_{e,Y}$ (matching the $C^1$ Taylor expansion on L124).
4. **`FS-4` (`paper/outer.tex`, L137–140):** Verbal identification of the last term $\frac12\int qB$ of $\mathcal M$ as $\int a^2/p + \int a\mathcal C a$ omits the factor $\frac12$ (the factor $\frac12$ is used correctly in L150–155).
5. **`FS-5` (`paper/beats.tex`, L130–132, L136–162):** Proposition 6 leaves the topology on *"every open set"* unstated (valid from $L^\infty$ through $C_c^\infty$), compresses the affine-line step $b_0 + \theta\tilde b$ from the bivariate $(s_1,s_2)$ homogeneous cubic, and should note the two extra patches $P_1', P_2'$ are fixed before $N$.

### C. Editorial / Stylistic Issues (11 ESs)

`ES-1` symbol overloading across sections ($\kappa,\beta,b,C$); `ES-2` `setup.tex` L106 "squared ratio"; `ES-3` `launch.tex` L26 $\Psi(E,\mathscr J)$ $c$-independence; `ES-4` `early.tex` L71 conservative log on $\nabla(E_G, A_J\overline T+T_C)$; `ES-5` unanchored cross-references (`outer.tex` L23, `beats.tex` L52 & L68); `ES-6` `outer.tex` minor exposition compressions (L84–86 strip convention, L124–156 $\mathcal M(0)=O(h)$ & $\|w\|_\infty\le C$, L134–135 Cauchy–Schwarz, L194 conservative $\log^2(2/l)$); `ES-7` `beats.tex` L174–177 $\ell\ge 6$ is $O_T(\varepsilon^{10})$; `ES-8` `split.tex` L219–227 explicit sentence for finitely many small shifts in $\mathcal D(D_*)$; `ES-9` `split.tex` L84–88 projective ratios wording; `ES-10` `selection.tex` L158–162 & L22–24 wording polish; `ES-11` `main.tex` L121 clarify $N$ in Clause 4.

---

## 4. Blind-vs-Unblinded Diff

Comparing the cryptographically frozen Phase A verdict (`blind/BLIND_VERDICTS.md`, SHA-256 `c5139b79bba073c0348b6a1bc5eb1a89126dfea2d91c38fd91baad1600301a97`, frozen at `16:57:30Z`) against Phase B unblinded materials (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, `diagnostics/*`, `verify/*`, `verify/inputs/*`):

1. **Zero count changes:** `F: 0 -> 0`, `SG: 0 -> 0`, `LRG: 8 -> 8`, `FS: 5 -> 5`, `ES: 11 -> 11`.
2. **Real oversight caught blind that the author's internal audit missed:** `verify/AUDIT.md` L32 states *"For shrinking windows the extra time cost $h/s$ yields the restriction $\sigma < 1/6$, in addition to the scaled field rate."* Like `consequences.tex` L138–143, `verify/AUDIT.md` overlooked the $h^{1/2} = \delta^{1/4}$ term arising from $1/2$-Hölder regularity of $\nabla V$, which requires $\sigma < 1/8$ unless upgraded to $C^{1,\gamma}$ ($\gamma > 2/3$) from `launch.tex` L77 (**`LRG-1`**).
3. **Confirmation of author's intended symmetry for `LRG-3` & `LRG-7`:** `verify/AUDIT.md` L16 explicitly writes *"The static gap excludes spatial degree one by inversion."* This confirms the author relied on simultaneous inversion symmetry when invoking the even spatial gap (1.2) in Theorems 3 and 4, confirming that omitting this remark in `outer.tex` L143–156 and `early.tex` L181–184 is purely a local exposition/proof omission (`LRG-3`, `LRG-7`).
4. **Cross-paper interface consistency with 22B:** Direct inspection of pinned `verify/inputs/frontier_c_vrr_inner_layer_matching/paper/action.tex` confirms exact compatibility of $C = c B_{\rm 22B}$, the contour integral $\mathscr J$, and the tail coefficients $(1, d/4, -15d^2/64 - S_2/32)$ and $(-d/2, 13d^2/32 + S_2/16)$.
5. **Diagnostics & documentation quality:** All 3 diagnostic scripts (`exact.py`, `separatrix.py`, `star.py`) perform genuine independent cross-checks (rational arithmetic, RK4 vs. desingularized pulses, Lane–Emden collocation vs. Neumann iteration) with real paired failing controls and `--negative` fault injections; zero tautological checks and zero Rung 7 overclaims across all Markdown, JSON, and TeX files.

---

## 5. Independent Blind Python Verification (Phase A)

All four standalone blind scripts were written from scratch before unblinding and executed single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit dir):

| Script | Exit | Key Independent Verifications |
|---|---:|---|
| `scripts/blind_check_1_launch_and_brackets.py` | 0 | SymPy exact residues `1, dC/4, -15dC^2/64 - S2/32`; Eq. (2.3)–(2.4); `adj(A)=A^2-(S2/2)I`; `e x adj(A) e = -A(e x A e)`; circle averages `<u_n>=-W0/2`, `<u_n^2>=(3W0^2+2S2-4e^tA^2e)/8`; `<D_A>_{n|e}=(-25W0^2+76e^tA^2e-22S2)/256`; total mean `0`; direct contour integration (`err=2.65e-7`); Prop 6 `-8t^2`; Eq. (5.1) rotation sign; Eq. (5.6); Eq. (7.2) both brackets; affine conversion `\lambda_2^2+K\lambda_2-C=(\lambda_2-\lambda_1)(\lambda_2-\lambda_3)F`. |
| `scripts/blind_check_2_splitting_and_table.py` | 0 | SymPy `{H_*,F}=0`, Hamilton eqs, resolvent identity, `{F,e_2^4}`; Table 8.1 reproduced to all 7 decimal digits (`D_*=1.25`: `1.4911198 / 0.1068057 / 0.0672113`; `D_*=3.00`: `0.9809952 / 0.1720503 / 0.0127943`); return map `y->y-2m` (`diff=7.6e-13`); negative controls `S(e_1^2)=-7.1e-15`, `S(W^2)=-1.4e-11`; **direct perturbed branch splitting** (`H_*+rho e_2^4`, `rho=1e-4`): `(F_u-F_s)/rho = 0.06721031` vs `0.06721133` (`ratio=0.999985`); `D_*->1` (`74.496` vs `74.535`) and `b->inf` (`0.4980 -> 0.5`). |
| `scripts/blind_check_3_lane_emden_and_work.py` | 0 | $k=2$ ($n=7/2$) Lane–Emden (`R_*=9.53580534`, `M=1.89055709`, `e_c=-0.19825878`); `B''>0` strictly decreasing; radial gap sup `0.750000 < 1`; circular `\Delta in [3.203, 5.766]`; Eq. (1.1) `P,\Delta` match orbit ODE to `1e-8`; `K_4^0` kernel `r_<^4/(9r_>^5)` (`err=6.66e-16`); Prop 6 reversible work & opposite-sign kinetic force work. |
| `scripts/blind_check_4_formulas_73_74_and_controls.py` | 0 | Witness `diag(-1,2,-1)/3` yields `e_2^4` mod deg $\le 2$; negative control `S_y(W_*^2)=-1.025e-11` (proportional `A(E)` annihilates `s_in`); sum-zero plane witness `S_y({n_1n_2n_3,Q_v}_s)=-0.1256657 != 0`. |

---

## 6. Phase B Isolated Replay, Reproducibility & Rung 7 Check

1. **Live Sibling Input Cross-Check (`logs/live_inputs_check.log`):** All **37/37** pinned entries in `verify/INPUTS.sha256` match the live workspace sibling files byte-for-byte (`MATCH=37 MISMATCH=0 MISSING=0`).
2. **Isolated Replay (`logs/replay_reproduce.log`):** Copied target and mirrored sibling inputs into `replay/` and ran `sh verify/reproduce.sh --with-inputs`:
   - Exit code: **`0`**
   - Closed inventory (before & after builds): `PASS 23B | 61 closed files, 37 pinned inputs, 23 receipt hashes, contract and clauses`
   - Diagnostics & fault injections:
     - `exact.py`: `19 rational comparisons and 19 failing controls | injected fault rejected`
     - `separatrix.py`: `22 numerical comparisons and 22 failing controls | injected fault rejected`
     - `star.py`: `26 finite comparisons and 26 failing controls | injected fault rejected`
     - Total: **67/67 paired checks + 3/3 `--negative` fault injections passed**
   - Dual fresh 3-pass builds: `PASS fresh build first`, `PASS fresh build second`, `PASS archived PDF equals both fresh builds.`
3. **Independent `pdflatex` + `cmp` Verification (`logs/independent_pdflatex.log`):**
   - Fresh 3-pass `pdflatex -no-shell-escape` build into `replay/fresh_pdf_check/`: exit `0`, **0 final TeX warnings / bad boxes**, 24 pages.
   - Direct `cmp -s replay/fresh_pdf_check/main.pdf <target>/paper/main.pdf`: **exit `0` (byte-identical)**, both SHA-256 `7a38afed095b714e3f7c62f8f2a4e95e83f2de90845de478143b2304110fa7d2`.
4. **Rung 7 Anti-Overclaiming Check:** Verbatim Contract Line 3 appears exactly once in `STATUS.md`, `HANDOFF.md`, and `paper/main.tex`; all 7 clauses are assessed individually; **`Rung 7 OPEN`** is explicitly declared in all four package documents (`paper/main.tex`, `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`); `milestone.json` has `"unfiled": true`, `"base_revision": 0`, `"review": {"status": "pending"}`.

---

## 7. UTC Timeline

| UTC Timestamp | Milestone |
|---|---|
| `2026-12-20T16:28:41Z` | `START_PIN` initiated on 62 target files |
| `2026-12-20T16:28:42Z` | `START_PIN_DONE` (`START_SHA256.txt`, `START_STAT.txt`) |
| `2026-12-20T16:28:50Z` | `PHASE_A_START` (strictly blind — ONLY `paper/*.tex` opened) |
| `2026-12-20T16:57:30Z` | `PHASE_A_BLIND_FREEZE` (`blind/BLIND_VERDICTS.md` + 4 blind scripts/logs hashed into `hashes/BLIND_FREEZE_SHA256.txt`) |
| `2026-12-20T16:57:42Z` | `PHASE_B_UNBLIND_START` (opened `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/*`, `diagnostics/*`, `PACKAGE.sha256`) |
| `2026-12-20T16:58:22Z` | `PHASE_B_REPLAY_START` (live 37/37 input check + isolated copy + `sh verify/reproduce.sh --with-inputs`) |
| `2026-12-20T16:58:31Z` | `PHASE_B_REPLAY_DONE` (`rc=0`, 67/67 controls, dual fresh builds matched) |
| `2026-12-20T16:58:43Z` | `PHASE_B_CMP_DONE` (`rc_tex=0`, `rc_cmp=0`, `warns=0`, byte-identical PDF confirmed) |
| `2026-12-20T16:59:04Z` | `END_PIN_START` on 62 target files |
| `2026-12-20T16:59:05Z` | `END_PIN_DONE` (`START == END` byte-identical for both SHA-256 and stat) |

---

## 8. Hash & Stat Invariance Proof (Strict Read-Only Isolation)

Zero git commands were run. Zero files were written to `/tmp`, the target directory, or any sibling directory. All 62 files in `recurrence/frontier_c_vrr_autonomous_two_integral_cycle/` (61 closed files in `PACKAGE.sha256` plus `PACKAGE.sha256` itself) remained 100% unchanged in both content (SHA-256) and metadata (`size`, `mtime`, `mode`):

```text
START_SHA256.txt : 4ea03e741f83566726ce7c411b5f6b0294a66f00d9b3dd2bb09742f55bf25469  (62 files)
END_SHA256.txt   : 4ea03e741f83566726ce7c411b5f6b0294a66f00d9b3dd2bb09742f55bf25469  (62 files)
cmp -s START_SHA256.txt END_SHA256.txt -> EXIT 0 (100% IDENTICAL)

START_STAT.txt   : 927b2d3b2792fcdc64bf37e6fd0a12b3ae95de82385bd5b5d0f98d1cd0586706  (62 files)
END_STAT.txt     : 927b2d3b2792fcdc64bf37e6fd0a12b3ae95de82385bd5b5d0f98d1cd0586706  (62 files)
cmp -s START_STAT.txt END_STAT.txt -> EXIT 0 (100% IDENTICAL)

BLIND_FREEZE_SHA256.txt : 2352f15a3c3d298d8fb72a73b8618d06655ad6fcd5e252efc11e61e0b57d7583
blind/BLIND_VERDICTS.md : c5139b79bba073c0348b6a1bc5eb1a89126dfea2d91c38fd91baad1600301a97
paper/main.pdf (target & fresh build) : 7a38afed095b714e3f7c62f8f2a4e95e83f2de90845de478143b2304110fa7d2
```
