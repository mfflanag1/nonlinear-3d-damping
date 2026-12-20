# INDEPENDENT BLIND HOSTILE CROSS-MODEL AUDIT — FRONTIER C · 21B (`frontier_c_dynamic_resonant_shielding`)

- **Target Package:** `recurrence/frontier_c_dynamic_resonant_shielding/` (Codex draft, 19 December 2026)
- **Independent Auditor:** 3rd independent model family (Gemini, high-reasoning tier)
- **Protocol:** Strict two-phase blind hostile audit (Phase A strictly blind on `paper/*.tex` only, frozen and SHA-256 hashed before unblinding; Phase B unblinded inspection + isolated replay mirroring relative paths + byte-identical PDF `cmp` + START/END SHA-256 & `stat` invariance)
- **Strict Isolation Compliance:** Zero `git` commands; zero writes to `/tmp` (`TMPDIR` kept inside audit directory, zero shell here-docs); zero edits to target, sibling directories, shared registries, or handoffs.

---

## 1. Executive Verdict & Explicit Severity Counts (Blind vs Final)

**FINAL AUDIT VERDICT:** **PASS (CONDITIONAL ANALYTIC DRAFT SOUND — 0 FATAL, 0 SUBSTANTIAL GAPS, 1 LOCAL REPAIRABLE GAP, 6 FORMAL SLIPS, 9 EDITORIAL NOTES; REPLAY & BYTE-IDENTICAL PDF VERIFIED; ZERO RUNG 7 OVERCLAIMING).**

| Severity Code | Meaning | Phase A (Blind) Count | Phase B (Final) Count | Delta |
|---|---|---:|---:|---:|
| **F** | Fatal error / false theorem / broken proof | **0** | **0** | 0 |
| **SG** | Substantial gap / missing non-trivial argument | **0** | **0** | 0 |
| **LRG** | Local repairable gap (inaccurate justification, true conclusion, 1-line fix) | **1** | **1** | 0 |
| **FS** | Formal / minor slip (omitted norm/quantifier or verbal factor slip) | **6** | **6** | 0 |
| **ES** | Editorial / style note (cross-reference, local symbol reuse, phrasing) | **9** | **9** | 0 |

### Core High-Risk Claims Specifically Stress-Tested & Confirmed
1. **Theorem 4 & (3.2) ($c - P W_\infty = T^* y_*$, $G(g) \sim D_* / g^2$, $D_* = \|y_*\|_Y^2 > 0$ under $\ker P_{00} = \{0\}$):** **CONFIRMED.** Forward Abel factorization (2.1)–(2.2), Hermite period-flattening multiplier (2.6) using only the $C^1$ period, velocity rescaling on $r < R$ keeping $(1-|v'|^2)^{k-1}$ fixed, double bootstrap $W_\infty \in C^{1,1}$ & $\mathcal V \in C^{2,1}$ (with 3D-integrable $(1-|v'|^2)^{k-2}$ for $k > 1$), reverse Abel formula $y_*(z) = -(2\sqrt z/\rho(z))\int_z^{Z_*} Q''(u)/\sqrt{u-z}\,du$, exact signs/factors, Schur complement positivity for indefinite $P$, and $u r_u \to y_*$ all survive hostile verification and independent Python checks + negative controls.
2. **Theorem 1 & Corollary 2 (Sharp $O(L^2)$ [or $O(L^2/(\log L)^2)$ in true $C^1$] gain, NO universal $\sqrt\eps$ strip-destruction wall; $a = 3/4, 2, 3$):** **CONFIRMED** (modulo **LRG-1** in Lemma 6's $\gamma_{\rm loc}$ step and **FS-1** omitting explicit "$C^1$" in the TeX prose). Because the gap equation cancels the entire $O(\eps)$ potential in the moving frame, the first resonant drive is $O(\eps^2)$, and the shielding logarithm $\frac{2\sigma}{\pi}\log_+\frac{h_*}{\max(\eta, 1/H)}$ comes from the outer shoulders $[1/H, h_*]$ rather than the unresolved core $|y| \le \eta$. Thus $a = 3/4$ ($\eta = \eps^{3/4} \ll \sqrt\eps$) achieves the static leading rate at $H = 1/\eps$, $a = 2$ gives $4\times$ the static rate (both $\to 0$), and $a = 3$ still strongly suppresses radiation even though a positive (in fact $O(1)$) material fraction leaves the moving core at fixed time! Confirmed directly on nonlinear characteristic-transport Vlasov trajectories.
3. **Theorem 9 (Universal lower bound $c\eps^4 H/(1+g)^2$ on $\max_{0\le t\le H}(I(0)-I(t))$ without $g \to \infty$ or $g^2\sqrt d \to 0$):** **CONFIRMED.** Retaining exact launched traces $(g+\zeta)\widetilde T^* M_{a_*} r - \ii \widetilde T^* r$ genuinely eliminates all $O(g\sqrt d)$ error even in the extreme regime $h_*$ fixed, $\sigma \to 0$, $H \to \infty$ with $g \gg d^{-K}$; endpoint test (6.4), $\nabla(l a_*^2) = 2 a_* \nabla(l a_*) - a_*^2\nabla l$, material averaging bound $L(y)$, free-derivative bound $CH|y - y_q|$, radial interpolation $\|\nabla V\|_\infty \lesssim \eps^2 + M^{2/3}$, and hitting-time energy conversion all hold.
4. **Proposition 10 & Section 7.4 (Sharp exit fractions $\min(1, \eps^2/u)$ & $\min(1, \eps/u)$; Cauchy-kernel moving-coordinate energy derivative stability down to $r_H = (\eps^2\sqrt H/g)^{2/3}$):** **CONFIRMED.** Exact Jacobian cancellation $(-\Om_E)\dd E = \dd y$, geometric-mean split at $v = \sqrt{r_H/H} = d_H^{1/3}/H$ ($vH = d_H^{1/3} \to 0$ and $A v^{-3/2} = d_H^{1/2} \to 0$), overlap down to $r_H$, and averaged band exit (7.10) all hold.

---

## 2. Full Result-by-Result Verification Table

*(Equation numbers below are the exact compiled labels verified from `main.aux`.)*

| Result | TeX File & Compiled Page | Blind Verdict | Final Verdict | Key Verification Notes |
|---|---|---|---|---|
| **Theorem 1** (Loss on the evolving orbit) | `paper/results.tex`, `paper/orbit.tex` (pp. 3, 16–21) | PASS (inherits LRG-1 via Lem 6; ES-7) | **PASS** (1 LRG in Lem 6; ES-7) | Exact $2\widetilde\lambda/\widetilde N$ and sign from (4.5) & (5.16); exact periodicity of $\mathscr H(\mathscr T_t F) + 2N\eps^2\operatorname{Re}(\bar x_t l_t)$ avoids $O(\eps^4 H)$ drift; material integral (5.9), Calderón–Zygmund order-$\eps$ pairing $\|\br{wb, Q_t Z}\| \lesssim \eps B_0 M$, launch contour shift, and Gronwall closure under $\eps H \le c_0\log g$ all verified. |
| **Corollary 2** (Power widths & first-passage threshold) | `paper/results.tex`, `paper/consequences.tex` (pp. 3, 24–25) | PASS (FS-1) | **PASS** (FS-1) | Both families ($h_* = e^{-\sqrt L}$ and fixed $h_*$, $\sigma = L^{-1+p}$, $0 < p < 1/5$) satisfy (1.5). Confirmed $a = 3/4, 2, 3$ at $H = 1/\eps$, passage times (1.9), bounce scale (7.1), $S_\eps \le c\log g_1$, slow-time comparison (7.2), and force separation. |
| **Proposition 3** (Motion of labels) | `paper/results.tex`, `paper/consequences.tex` (pp. 4, 25–26) | PASS (ES-9) | **PASS** (ES-9) | Volume preservation + Chebyshev + (1.7) yield (1.10) and strip fraction $O(\eps^4 H/(g^2 u^3)) \to 0$ at $u = H^{-1}$ and in lab coordinates for $u \gg \eps$. |
| **Theorem 4** (Range of constrained residual, $R_\infty = T^* y_*$) | `paper/range.tex` (pp. 4–9) | PASS (ES-5, ES-8) | **PASS** (ES-5, ES-8) | Abel factorization (2.1)–(2.2), adjoint (2.3), solve (2.4), Hermite flattening (2.6), $h \in C^5(r < R)$ via velocity rescaling, double bootstrap $W_\infty \in C^{1,1}$ & $\mathcal V \in C^{2,1}$, and reverse Abel formula for bounded $y_*$ verified analytically and numerically to $10^{-10}$–$10^{-15}$. |
| **Section 3.1** ($G(u) \sim D_*/u^2$, $D_* = \|y_*\|_Y^2 > 0$) | `paper/response.tex` (pp. 9–10) | PASS | **PASS** | Fredholm invertibility of $L_u, P_{00}$ under $\ker P_{00} = 0$, Schur complement positivity, bounds (3.1), $W^u - W_\infty = L_u^{-1} T^* y_*$, and strong limit $u r_u \to y_*$ verified analytically + matrix/negative-control scripts. |
| **Lemma 5** (Two different smallness estimates) | `paper/response.tex` (pp. 10–12) | PASS (FS-5, FS-6, ES-1, ES-6) | **PASS** (FS-5, FS-6, ES-1, ES-6) | Turn formula (3.5), 3-chart $1/2$-Hölder slice density, $O(\sigma\sqrt{h_*}) = O(d)$ Newton bound, $C^{5,1/4}$ continuation, BV weight (3.6) + sawtooth kernel avoiding $d^{k-1}$ loss, and $W^{3,\infty}$ bound on $\widetilde S$ verified. Uniform phase-Lipschitz turns proved non-circularly in `contour.tex:89–96`. |
| **Lemma 6** (Uniform dressed field) | `paper/response.tex` (pp. 12–14) | PASS WITH **LRG-1** | **PASS WITH LRG-1** | Scalar Cauchy integral (3.8) sign ($+u + \zeta$) and $2\sigma/\pi$ factor, sine estimate (S), (3.10) $\|\widetilde T - T\| + \|\widetilde b_* - b_*\| \le C\sqrt d$, comparison (3.9), Neumann inversion, and (3.7) $\|W_z - W^g\|_X = o(g^{-1})$ all hold. **LRG-1** (`response.tex:362–365`): shifting pure turns by $O(d)$ fails near circular end; 1-line fix via shifting $(E, J^2)$ by $O(d)$. |
| **Lemma 7** (Causal comparison: size, forcing, concentration) | `paper/contour.tex` (pp. 14–16) | PASS (ES-2) | **PASS** (ES-2) | Exact consistency of (4.1) with (1.1), static $u_{\rm st}$, (4.4)–(4.8), $1/8$-Hölder turn modulus $\implies |N_z| \lesssim g^{-1/9} \ll g^{-1/40}$, $X$-valued Plancherel Cauchy transform, (4.9) $R_t(y) = (1-e^{-\ii yt})/y$, leading energy $2\lambda\eps^4 t G(g)$, and tiny-strip bound (4.7) verified. |
| **Lemma 8** (Coercivity at rounded-core scale) | `paper/orbit.tex` (pp. 17–19) | PASS | **PASS** | Extension of $F$ below $E_{\min}(J)$, (5.6)–(5.8) using $|\psi'(u)| \lesssim 1/|u|$, and compactness proof (surviving $m \ll A$ because $g^{-2\beta} A^2/m^2 \lesssim 1/(n g^\beta) \to 0$ and $\eps, A$ decay exponentially in $g$) all verified. |
| **Theorem 9** (Uniform floor $c\eps^4 H/(1+g)^2$) | `paper/floor.tex` (pp. 22–24) | PASS (FS-3, ES-4) | **PASS** (FS-3, ES-4) | No $g \to \infty$ or $g^2\sqrt d \to 0$ needed; exact launched traces $(g+\zeta)\widetilde T^* M_{a_*} r - \ii\widetilde T^* r$ avoid all $O(g\sqrt d)$ error; (6.4)–(6.6), $L(y)$, free-derivative $CH|y - y_q|$, $\|\nabla V\|_\infty \lesssim \eps^2 + M^{2/3}$, and hitting-time conversion all verified. |
| **Section 7.1** (Bounded strength $g \to g_b$) | `paper/consequences.tex` (p. 26) | PASS | **PASS** | Uniform $|\widetilde u(\xi)|$ cap at $\operatorname{Im} z = 1/H$ holds even when $\eta \ll 1/H$ ($g_\infty \to \infty$); (7.3) verified. |
| **Section 7.2** (Strong $L^2$ displacement limit) | `paper/consequences.tex` (pp. 26–27) | PASS (ES-3) | **PASS** (ES-3) | Exact sign ($-$) and factor $2\lambda_0$ in (7.4) independently derived and cross-checked with (1.6). |
| **Proposition 10** (Sharp strip exit in moving & lab frames) | `paper/exit.tex` (pp. 27–30) | PASS (FS-2) | **PASS** (FS-2) | Uniform expansion (7.7), secant formula, nonvanishing of $v_1$ & $v_2$ (via $G(0)>0$ Laplace transform), sharp exit fractions (7.5), and constant-ratio integral limit verified analytically & numerically. |
| **Section 7.4** (Cauchy-kernel slope test down to $r_H$, overlap, band exit) | `paper/consequences.tex` (pp. 30–31) | PASS (FS-4, ES-3) | **PASS** (FS-4, ES-3) | Exact Jacobian cancellation $(-\Om_E)\dd E = \dd y$, split $v = \sqrt{r_H/H} = d_H^{1/3}/H$, (7.8)–(7.10), and overlap down to $r_H = A^{2/3}$ verified analytically & numerically. |
| **Section 7.5** (Two clocks, $C^1$ convergence, Rung 7 scope) | `paper/consequences.tex` (pp. 31–32) | PASS (FS-1, ES-9) | **PASS** (FS-1, ES-9) | Frozen pendulum scales, $a = 3/4, 3$ examples, $C^1$ lower bound $c'\sigma$, and explicit open status of Rung 7 verified. |
| **Companion Check & Table 1** | `paper/consequences.tex` (p. 33) | PASS (ES-9) | **PASS** (ES-9) | Rank-one Volterra kernel, energy identity, static value, and all 15 entries of Table 1 reproduced blindly to $\le 5\times 10^{-7}$ (exact 6-decimal match). |

---

## 3. Detailed Itemized Findings & Repairs

### Local Repairable Gap (1)

- **LRG-1 (`paper/response.tex:362–365`, Proof of Lemma 6):**
  - *Quoted text:* `with $\gamma_{\rm loc}=\kappa(-\widetilde\Om_E)\widetilde\beta_0/\widetilde w=1+O(d)$ by \eqref{geo} and \eqref{tw}. Compare $\Om_E$ first at identical turns and then shift the pure analytic turns by $O(d)$.`
  - *Mathematical issue:* Comparing $\widetilde\Om_E$ and $\Om_{0,E}$ at identical turns $(\widetilde a, \widetilde b)$ via (3.5) (`tw`) is valid and gives $O(d)$. However, the second step — shifting the *pure analytic turns* to those of $(\widetilde E, \kappa^2\widetilde J^2)$ by $O(d)$ — **fails at and near the circular endpoint** $\widetilde a = \widetilde b$. There $\widetilde P_{\max}(\widetilde E, \widetilde J^2) = 0$, so the pure radial polynomial $P_0(s) = -2s U_0(\sqrt s) + 2\widetilde E s - \kappa^2\widetilde J^2$ has $P_{0,\max} = O(d)$ of either sign: when $P_{0,\max} < 0$, no real pure turns exist (roots are complex conjugates $s_c \pm \ii O(\sqrt d)$); when $P_{0,\max} > 0$, real pure turns unfold by $O(\sqrt d)$, not $O(d)$.
  - *Exact 1-line repair:* The bound $\gamma_{\rm loc} = 1 + O(d)$ is **true**. At identical turns $(\widetilde a, \widetilde b)$, $|E_0(\widetilde a, \widetilde b) - \widetilde E| + |J_0^2(\widetilde a, \widetilde b) - \kappa^2\widetilde J^2| \lesssim d$. Since $U_0$ is real analytic on the interior, $\Om_{0,E}(E, J^2)$ is analytic in $(E, J^2)$ on an open neighborhood of the pure resonant arc crossing the circular boundary (equivalently symmetric analytic in $(a,b)$, depending smoothly on $(a+b, ab)$). Shifting $(E, J^2)$ by $O(d)$ directly gives $|\Om_{0,E}(E_0(\widetilde a,\widetilde b), J_0^2(\widetilde a,\widetilde b)) - \Om_{0,E}(\widetilde E, \kappa^2\widetilde J^2)| \lesssim d$. (Furthermore, even $\gamma_{\rm loc} = 1 + O(\sqrt d)$ suffices for (3.9).)

### Formal / Minor Slips (6)

1. **FS-1 (`paper/consequences.tex:366–385`; `paper/results.tex:75–77`):** The TeX prose refers to "initial distance" and "convergence to the pure star" without explicitly stating the **$C^1$ norm**. Both the upper bound $C(\sigma + d^{k-1} + \eps^{k-1})$ and the lower bound $c'\sigma$ forcing $\sigma \to 0$ hold specifically in $C^1$ (in $C^0$, $\|f(0)-f_0\|_{C^0} = O(\sigma h_* + d + \eps) \to 0$ even for fixed $\sigma > 0$). *(Unblinding confirmed `STATUS.md:40,66` and `milestone.json` explicitly write "phase $C^1$ convergence".)*
2. **FS-2 (`paper/exit.tex:222–226` & `paper/exit.tex:16`):** The $u/\eps^p \to \infty$ asymptotic $(2u/\eps^p) E_{\rm out}(t,u) \to \int |\Delta_p|\,\dd\nu$ omits the simultaneous requirement $u \to 0$ (contextually inherited from Proposition 10, whose line 16 also leaves $u > 0$ implicit).
3. **FS-3 (`paper/floor.tex:12–13` vs `paper/consequences.tex:40`):** Theorem 9 states $0 < \sigma \le \sigma_*$ (and leaves $\eps > 0$ implicit inside $H_* \le H \le s_*/\eps$), whereas `consequences.tex:40` invokes its proof at $\sigma = 0$. Allowing $0 \le \sigma \le \sigma_*$ and stating $\eps > 0$ directly covers both.
4. **FS-4 (`paper/consequences.tex:265`):** "If $\eta \ge c_1 r_H$, even the test at $r = \eta$ recovers the whole leading static logarithm through $H$" omits the upper bound $\eta \le r_1$ needed to apply (7.8) (automatically met if $r_1 \ge h_0/4$).
5. **FS-5 (`paper/response.tex:81`):** "The simplex average for $Q$ has integrand $-A'' = (\Delta U + U'/r)/2$": factor-of-2 verbal slip. Because $\operatorname{Area}(\Delta_2) = 1/2$, $Q(s) = (-A)[a,s,b] = \iint_{\Delta_2}(-A'')\,\dd t_1\dd t_2$ is the simplex *integral* of $-A''$ (normalized average of $-A''/2$). All displayed formulas are exact.
6. **FS-6 (`paper/response.tex:227`):** "the order-one form of `\eqref{eq:hermite}` with $h \in C^1$" is slightly ambiguous: eliminating the first $\tau$-derivative requires exponent $p = 2$ (not $p = 1$) in $1 - [(e^{\ii\nu\tau}-1)/(e^{\ii\om\tau}-1)]^p$.

### Editorial / Style Notes (9)

- **ES-1 (`paper/response.tex:224`):** "the uniform phase Lipschitz bound on turns proved below" — explicitly citing Section 4 (`paper/contour.tex:89–96`) clarifies the forward reference.
- **ES-2 (`paper/contour.tex:41, 174`):** $\chi_s(y)$ is used as symmetric at line 174 without stating "even" at line 41 (though $\chi_s \equiv 1$ on $|y| \le 3\delta \supset \operatorname{supp}\psi(\cdot/\kappa)$ for small $h_0$ already suffices).
- **ES-3 (`paper/consequences.tex:176, 190, 300`):** Writes $E_t - E_i$ (and $y_t$) at fixed observation time $t = H$ rather than $E_H - E_i$.
- **ES-4 (`paper/floor.tex:129`):** "bounded derivative of $(y+\ii/H)H\varphi(Hy)$" refers to the scaled variable $Hy$ (the $y$-derivative is $O(H)$, matching the claimed $CH|y-y_q|$ bound).
- **ES-5 (`paper/range.tex:41, 135` vs `paper/results.tex:4, 45`):** Local reuse of global symbols $d = L - t$ and $L$ in Section 2 (noted at `range.tex:37`).
- **ES-6 (`paper/response.tex:236`):** "continuous on the full collar" where line 231 and (3.4) refer to the common enlargement.
- **ES-7 (`paper/results.tex:34`):** Static outgoing claim writes "for small $\eps$" although the static problem depends on $(\sigma, h_*, \eta)$ rather than $\eps$ directly (via (1.5)).
- **ES-8 (`paper/range.tex:173`):** Invokes "the $C^1$ period" on the occupied collar up to $E = E_0$ without briefly recalling that $U_0 \in C^{4,1/2}$ globally gives symmetric $\mathcal T(a,b) \in C^{2,1/2} \implies \mathcal T(E, J^2) \in C^1$.
- **ES-9 (`paper/results.tex:93–96`; `paper/consequences.tex:54–76, 370, 427–431`):** Minor contextual polish (collar upper bound on $u$ in Prop 3; regime inheritance in $S_\eps$ paragraph; strict $4\eta < h_*$ for the open shoulder interval at L370; noting $\operatorname{Im} q_\infty = |q_\infty|^2$ in the Companion Check).

---

## 4. Independent Blind Python Verification Summary (Phase A)

All four fresh single-threaded blind Python scripts (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit dir) passed and confirmed every key analytic mechanism and negative control:

| Script | Scope Tested | Key Quantitative Results |
|---|---|---|
| `scripts/blind_check_shielding_and_table1.py` | Table 1 rank-one continuum, indefinite-$P$ operator $L_u = P + (u-\ii)T^*T$, smooth Cauchy integral (3.8), power widths $a=3/4, 1, 2, 3$ | Matched all 15 entries of Table 1 to $\le 4.97\times 10^{-7}$ (exact 6-decimal match). Negative control $s = -0.7$ flipped to enhanced radiation (`0.515687 > 0.500000`). Indefinite $P$ operator gave $u^2 G(u)/D_* = 1.00001094$ at $u = 10^5$ and $\|W^u - (W_\infty + L_u^{-1}T^*y_*)\| = 1.74\times 10^{-9}$; negative controls confirmed $u^2 G(u)$ blowup when $\ker P_{00} \ne 0$ and slower decay ($u^{-4/3}$) when $R_\infty \notin \operatorname{ran} T^*$. Smooth Cauchy integral (3.8) verified $+u + \zeta$ with $|\zeta|/\sigma \le 1.01$ across all 5 regimes. |
| `scripts/blind_check_abel_and_hermite.py` | Theorem 4 Abel factorization (2.1)–(2.2), reverse Abel inversion, $y_*$ majorant boundedness, Hermite multiplier (2.6) | Forward Abel error $\le 8.88\times 10^{-16}$; reverse Abel $Q(u)$ reconstruction error $\le 4.44\times 10^{-15}$; $(TV, y_*)_Y = \int_0^L (Ag)q$ relative error $5.30\times 10^{-10}$; $y_*$ majorants bounded uniformly from $z = 10^{-10}$ to $Z_* - 10^{-6}$. Hermite multiplier matched time-domain integral to $2.9\times 10^{-16}$, matched $1/(\ii(j\Om-\om))$ to $10^{-62}$, with vanishing 1st–3rd $\tau$-derivatives and nonzero 4th derivative. |
| `scripts/blind_check_orbit_exit_slope.py` | Proposition 10 moving & lab exit fractions, Section 7.4 Cauchy-kernel slope test down to $r_H = A^{2/3}$, Theorem 9 material bounds $L(y)$ & $CH|y - y_q|$ | Moving $\min(1, \eps^2/u)$ and lab $\min(1, \eps/u)$ exit fractions matched $\int\min(1, |\Delta_p|/(2q))\dd\nu$ to $10^{-4}$ across $q \in [0.1, 50]$. Slope test $|\mathcal S_t(r) - \mathcal S_0(r)| \ll 1$ for $r \ge r_H$ while $A r^{-3/2}$ blows up ($31.6, 1000$) below $r_H$. Theorem 9 bounds verified across full grid: $\max \text{avg}|R_1|/L(y) \le 1.36$ and $\max |(y+\ii/H)(R_1(y)-R_1(y_q))|/(H|y-y_q|) \le 1.00$. |
| `scripts/blind_check_nonlinear_toy.py` | Direct Liouville-exact nonlinear characteristic-transport 1D Vlasov toy at $\eps = 0.01, H = 40$ ($a = 3/4, 1, 2, 3$) | Unshielded `rad_rate = 0.49348`. At $a = 3/4$ ($\eta < \sqrt\eps$): `rad_rate = 0.17489`, `E_out(t=1) = 0.0019`, `E_out(t=H) = 0.0322`. At $a = 2$: `rad_rate = 0.15284`, `E_out(t=1) = 0.6178`, `E_out(t=H) = 0.9459`. At $a = 3$: `rad_rate = 0.15269`, **`E_out(t=1) = 1.0000`**, **`E_out(t=H) = 1.0000`** — confirming $3.2\times$ radiation suppression despite 100% exit of the rounded core, and saturation at $1/H$ (`|r(a=2) - r(a=3)| = 1.46e-4`). |

---

## 5. Phase B Unblinded Audit & Isolated Replay Verification

All 13 non-TeX files in `recurrence/frontier_c_dynamic_resonant_shielding/` were audited after blind freeze (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/AUDIT.md`, `verify/INPUTS.sha256`, `verify/reproduce.sh`, `verify/replay.py`, `verify/build.log`, `diagnostics/exact.py`, `diagnostics/exact.log`, `diagnostics/numerical.py`, `diagnostics/numerical.log`). The full package and all 24 read-only sibling inputs from `verify/INPUTS.sha256` were copied into `replay/` preserving exact relative paths.

| Replay / Integrity Check | Result | Exact Evidence |
|---|---|---|
| `sh verify/reproduce.sh --with-inputs` (isolated `replay/`) | **PASS (exit 0, 10s)** | `logs/reproduce_with_inputs.log` |
| Closed package & receipt manifests | **PASS** | 22 package entries in `PACKAGE.sha256`, 21 receipt hashes in `milestone.json`, 24 read-only sibling inputs in `verify/INPUTS.sha256`, exact `CONTRACT.md` line 3 in `STATUS.md` & `HANDOFF.md` — verified before and after build |
| `diagnostics/exact.py` vs `exact.log` | **PASS** | `250 rational checks, 163 paired failing controls rejected`, byte-identical log |
| `diagnostics/numerical.py` vs `numerical.log` & Table 1 | **PASS** | `41 checks, 34 paired failing controls rejected`, byte-identical log, all 5 Table 1 rows verified against `paper/consequences.tex` |
| Independent 3-pass `pdflatex` (`replay/fresh_pdf_build/`) | **PASS** | `main.aux` byte-identical between pass 2 and pass 3; **0 final TeX warnings / bad boxes / missing characters / undefined refs**; 33 pages; 88 labels |
| Byte-identical PDF via `cmp` against archived `paper/main.pdf` | **PASS (exit 0)** | `cmp` exit 0; both SHA-256 = `1969713fbe6cc54aefd7fe86c1c671742eb1a9de6c444391aa340d76912cb296` |
| Rung 7 Overclaiming Audit | **PASS (ZERO OVERCLAIMING)** | `paper/main.tex` abstract, `paper/consequences.tex:406`, `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md`, and `milestone.json` all explicitly state **Rung 7 remains OPEN**, fixed-fraction lifetime remains open, receipt is `unfiled: true`, `review.status: "pending"`, and diagnostics supply zero proof inputs. |

---

## 6. Blind-vs-Unblinded Diff

- **Severity Count Diff:** `F: 0 -> 0`, `SG: 0 -> 0`, `LRG: 1 -> 1`, `FS: 6 -> 6`, `ES: 9 -> 9`. **Zero changes** in any mathematical verdict or severity count upon unblinding.
- **Author Self-Audit (`verify/AUDIT.md`) Comparison:** `verify/AUDIT.md` accurately catalogs the key analytic mechanisms and equation numbers, and did **not** identify **LRG-1** (`paper/response.tex:362–365`) or **FS-1** through **FS-6**.
- **Confirmation of FS-1 Intent:** Unblinding `STATUS.md:40,66` and `milestone.json` confirmed they explicitly state "phase $C^1$ convergence" / "phase $C^1$ tolerance", confirming that the missing "$C^1$" qualifier in `paper/results.tex:75–77` and `paper/consequences.tex:366–385` is a pure omission in the TeX prose.
- **Compiled Equation Number Alignment:** During Phase A (prior to running LaTeX), our internal shorthand labels counted two equations inside Lemma 5's `gather` block as one and did not offset Section 7.4 past `exit.tex`'s `(7.5)–(7.7)`. Phase B's `main.aux` confirmed the exact compiled equation numbers (`(3.5)` = `tw`, `(3.8)` = `scalar`, `(3.9)` = `cmp`, `(3.10)` = `arccomp`, `(7.5)` = `exit`, `(7.8)` = `slope`, `(7.9)` = `narrow`, `(7.10)` = `bandexit`), all of which match every citation in `STATUS.md`, `HANDOFF.md`, and `verify/AUDIT.md`.

---

## 7. UTC Timeline & Target Hash/Stat Invariance Confirmation

### UTC Audit Timeline (`logs/timeline.log`)
- `2026-12-20T06:24:02Z` — `UTC_START`: Pinned START SHA-256 & `stat` of all 23 target files (`hashes/START_SHA256.txt`, `hashes/START_STAT.txt`)
- `2026-12-20T06:24Z–14:34Z` — Phase A strictly blind line-by-line audit of all 9 `paper/*.tex` files + 4 independent single-threaded blind Python verification scripts
- `2026-12-20T14:34:51Z` — `UTC_BLIND_FREEZE`: Wrote `blind/BLIND_VERDICTS.md`, locked read-only, and pinned SHA-256 (`34b7ae4978e7e844a6c8d591ffc9dd49f33558a67418ad02988c3cbc5df39063`) in `hashes/BLIND_FREEZE_SHA256.txt`
- `2026-12-20T14:35:06Z` — `UTC_UNBLIND`: Unblinded and audited all 13 remaining target files
- `2026-12-20T14:35:41Z` – `2026-12-20T14:35:51Z` — `UTC_REPLAY`: Isolated mirror copy + `sh verify/reproduce.sh --with-inputs` (exit code 0) + independent 3-pass `pdflatex` & `cmp` verification
- `2026-12-20T14:36:32Z` — `UTC_END_PIN`: Pinned END SHA-256 & `stat` (`hashes/END_SHA256.txt`, `hashes/END_STAT.txt`) and verified 100% identity with START

### Hash & Stat Invariance Confirmation
- **`diff -u hashes/START_SHA256.txt hashes/END_SHA256.txt`:** **EMPTY (exit 0) — 100% IDENTICAL SHA-256 across all 23 files in `recurrence/frontier_c_dynamic_resonant_shielding/`.**
- **`diff -u hashes/START_STAT.txt hashes/END_STAT.txt`:** **EMPTY (exit 0) — 100% IDENTICAL size, mtime, and mode across all 23 files.**
- **`shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt`:** `blind/BLIND_VERDICTS.md: OK` (`34b7ae4978e7e844a6c8d591ffc9dd49f33558a67418ad02988c3cbc5df39063`).
- **Audit Directory Artifacts:** `REVIEW_FRONTIER_C_21B_SHIELDING.md`, `blind/BLIND_VERDICTS.md`, `hashes/{START_SHA256,START_STAT,BLIND_FREEZE_SHA256,END_SHA256,END_STAT}.txt`, `scripts/blind_check_*.py`, `logs/*.log`, `replay/`.
