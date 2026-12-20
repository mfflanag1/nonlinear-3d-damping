# Independent Hostile Cross-Model Audit — Frontier C · 17D (`frontier_c_smooth_target_3d_beats_past_delta2`)

- **Audit Date (UTC):** 2026-12-20
- **Auditor:** Independent 3rd-family cross-model hostile audit (Gemini auditing Codex)
- **Target Package (strictly read-only):** `recurrence/frontier_c_smooth_target_3d_beats_past_delta2/`
- **Audit Workspace (sole write location):** `recurrence/independent_audit_frontier_c_17d_3d_beats_gemini_20261219/`
- **Protocol:** Strict two-phase blind-then-unblinded hostile audit with cryptographic START/BLIND_FREEZE/END pinning, independent single-threaded blind Python verification, and fully isolated replay (`sh verify/reproduce.sh --with-inputs`).

---

## 1. Executive Verdict & Severity Tally (Blind vs. Final)

**FINAL VERDICT: PASS — MATHEMATICALLY SOUND CORE, REPRODUCIBLE BYTE-FOR-BYTE, ZERO RUNG 7 OVERCLAIMING.**

Every core mathematical claim of Frontier C · 17D survives hostile adversarial scrutiny:
- Arbitrary prescribed finite horizon $T \ge \delta^{-1}$ smooth annular 3D non-rigid beats on **all** pure isotropic Lane–Emden stars $1 < k < 7/2$ in one common compact phase box $\K$ through $T$;
- Exact exponents for both rows of Theorem~\ref{thm:main}:
  - Row 1 (polynomial): $d = 2\lceil C_0\sqrt{T}\rceil$, $A = T^{-6}$, guaranteed fitted force gap $\ge c T^{-55/8}$ (at $T = \delta^{-3}$, gap $\ge c \delta^{165/8}$);
  - Row 2 (fixed degree): $d = 2$, $A = T^{-6}\exp(-\kappa T)$, guaranteed fitted force gap $\ge c T^{-6}\exp(-\kappa T)$;
- **Zero CAP, zero mode exclusion, zero prior tracking imports** (self-contained proof using only Pfaffelmoser global classical existence/uniqueness \cite{pf});
- Exact mass matching ($M$), zero position/momentum/angular-momentum moments, connected positivity on $\{E < e_a\}$ and its characteristic image, $C^1$ launch smallness $\|f(0)-f_*-\delta H\|_{C^1}\le C T^{-2}$ (arbitrary fixed Gevrey order $\sigma > 1$ for $f(0)-f_*$), non-axisymmetry at peaks (max zonal overlap $\le \sqrt{3}/2 < 1$), and true $\SO \times \R^3$ non-rigidity between peaks and troughs;
- All three auxiliary propositions (Proposition~\ref{prop:window} free frequency window $C_\varphi D T^{-2}$, Proposition~\ref{prop:cost} interior radial phase cost $\ge c\sqrt{\delta}\eps^{3/2}$ across all time-scale ratios $\eta$, Proposition~\ref{prop:polar} compressed polar commutator failure at $r = 2|u|+1$) are mathematically airtight;
- Byte-identical isolated replay (`sh verify/reproduce.sh --with-inputs` exit 0, `cmp` exit 0 on `paper/main.pdf`, 0 final TeX warnings, all 15+42 hashes closed) and zero Rung 7 overclaiming.

| Severity Code | Meaning | Blind Count (Frozen Phase A) | Final Count (Post-Phase B) | Delta |
|---------------|---------|-----------------------------:|---------------------------:|------:|
| **F** | Fatal flaw invalidating a main theorem or core claim | **0** | **0** | 0 |
| **SG** | Serious gap requiring missing substantive machinery | **0** | **0** | 0 |
| **LRG** | Local/repairable gap (quantifier-order / standalone-lemma hypothesis omission; repairs cleanly without altering main theorem or proof architecture) | **3** | **3** | 0 |
| **FS** | Formal slip (minor statement imprecision, vacuity edge case, or implicit routine qualifier) | **4** | **4** | 0 |
| **ES** | Editorial / style note (purely expository polish, zero logical impact) | **5** | **5** | 0 |

---

## 2. Detailed Findings Catalog (All Identified in Strictly Blind Phase A)

### Fatal Flaws (F): 0
None.

### Serious Gaps (SG): 0
None.

### Local / Repairable Gaps (LRG): 3

1. **LRG-1 — Quantifier-order inversion on the secondary near-radial bound in Theorem~\ref{thm:main} for $1 < k < 2$** (`paper/main.tex`, lines 91–95, 117–118 vs. lines 646–649)
   - **Issue:** In Theorem~\ref{thm:main}, the constants $c, C, C_0, \kappa$ and the threshold *"Given any sufficiently small $\delta > 0$ and any finite $T \ge \delta^{-1}$"* are fixed *before* line 117 states: *"On any fixed band $E \le e_0 - \eta_0$, $\eta_0 > 0$, $J \le j_0$ with $j_0 > 0$ sufficiently small the last bound improves to $C T^{-3/2}\log T$ and $H = 0$."* For $1 < k < 2$, $F_*''(E) = k(k-1)c_*(e_0 - E)^{k-2} \to \infty$ as $E \uparrow e_0$. If $\eta_0 > 0$ is selected *after* $\delta, T$ are fixed (e.g., $\eta_0 = 2 T^{-7/2}$), then $|F_*'(E_0) - F_*'(E)| \asymp T^{-7(k-1)/2} \gg C T^{-3/2}\log T$ whenever $1 < k < 10/7$ (and $E_0$ can cross $e_0$ if $\eta_0 \le C T^{-7/2}$). Witnessed numerically in `scripts/blind_check_4_full_annular_mc_and_quantifier.py` at $k = 1.1$: the ratio $|F_*'(E_0) - F_*'(E)|/(T^{-3/2}\log T)$ diverges as $3.42 \to 3.41\times 10^2 \to 4.54\times 10^4$ over $T = 10^2, 10^4, 10^6$.
   - **Impact:** Does NOT affect \eqref{launch}, global \eqref{box}, \eqref{gap}, \eqref{observation}, or $2 \le k < 7/2$.
   - **Exact Repair:** Clarify in Theorem~\ref{thm:main} that for each fixed $\eta_0 > 0$, the smallness threshold $\delta \le \delta_0(\eta_0)$ depends on $\eta_0$ (keeping $C$ uniform once $T^2 \log T \ge C' \eta_0^{k-2}$), aligning with the proof's intended reading *"for fixed $\eta_0 > 0$"* (line 646) and `STATUS.md` / `HANDOFF.md`.

2. **LRG-2 — Missing $T \ge 1$ hypothesis in standalone Lemma~\ref{lem:flow}** (`paper/main.tex`, lines 278–285; inherited by Lemma~\ref{lem:spin}, line 422)
   - **Issue:** Lemma~\ref{lem:flow} bounds the perturbed flow displacement by $C T^2 a_0$ and derivative by $C T$ on an interval of length $\le T$. Literally for $0 < T \ll 1$, $\|D\Psi^{s,s}\| = \|I\| = 1 \not\le C T$ and $\|D\Phi^\tau\| \le C(1 + |\tau|)$ produces displacement $C T(1+T) a_0$ rather than $C T^2 a_0$.
   - **Impact:** Harmless in Sections 3–5 where $T \ge \delta^{-1} \gg 1$.
   - **Exact Repair:** Add $T \ge 1$ to Lemma~\ref{lem:flow} (or write $1 + T$ in place of $T$).

3. **LRG-3 — Standalone Lemma~\ref{lem:spin} omits the negative-energy sublevel confinement hypothesis** (`paper/main.tex`, lines 377–390)
   - **Issue:** Line 383 states *"Use a fixed phase box for all supports"* without explicitly stipulating that the actual and auxiliary trajectories stay within the fixed negative-energy sublevel $\{E \le e_c < 0\}$ required to invoke Lemma~\ref{lem:flow}.
   - **Impact:** Section 4 (lines 530–532, 545–550) explicitly enforces the negative-energy sublevel and excludes exit via $|\Delta E| \le C T a_0$, so Theorem~\ref{thm:main} is unaffected.
   - **Exact Repair:** Replace *"fixed phase box"* by *"fixed negative-energy sublevel"* in the standalone hypotheses of Lemma~\ref{lem:spin}.

### Formal Slips (FS): 4

1. **FS-1 — Vacuity of \eqref{gap} on $T \in [\delta^{-1}, \pi\delta^{-1})$** (`paper/main.tex`, lines 52–56, 94, 119–124, 134): At $T = \delta^{-1}$, the first trough time $\pi/\delta > T$ lies outside $[0, T]$, making \eqref{gap} vacuously true (though honestly quantified as *"for which the two times lie in $[0, T]$"* and line 134 notes $\lfloor \delta T/(2\pi)\rfloor$ cycles). Requiring $T \ge \pi\delta^{-1}$ (or $2\pi\delta^{-1}$) eliminates vacuity relative to the Abstract prose.
2. **FS-2 — Minor standalone phrasing slips in Lemmas~\ref{lem:flow} and \ref{lem:spin}** (`paper/main.tex`, lines 280, 380–383, 405–408): Lemma~\ref{lem:flow} uses asymptotic notation "$T^4 a_0 + T^2 a_1 = o(1)$" instead of an explicit small threshold $\le \eta_*$; Lemma~\ref{lem:spin} applies Lemma~\ref{lem:flow} to $\mathcal P F_f$ while deferring the justification that $\mathcal P$ preserves $(a_0, a_1)$ and fixes $-\nabla U_*$ to Section 4 (line 544), and omits repeating *"nonnegative"* from \eqref{tidal} (line 361) for outside populations of combined mass $\le A$ (satisfied in the application since $a_\pm \ge 0$).
3. **FS-3 — Implicit routine qualifiers in Proposition~\ref{prop:window}** (`paper/main.tex`, lines 755–768): $T > 0$ is implicit; the two-line deduction relies on $K(0) \ne 0$ (satisfied by nonnegative nonzero $\varphi$, proof line 786) and rescales the constant to $C'_\varphi = (1+o(1)) C_\varphi / |K(0)|$.
4. **FS-4 — Implicit routine qualifiers in Proposition~\ref{prop:polar}** (`paper/main.tex`, lines 1044, 1073, 1115): $u \in \mathbb Z \setminus \{0\}$ and measurability of $a(s,z)$ are implicit; line 1115 writes $(\alpha\psi + \psi'/D)^2$ implicitly taking $\psi$ real-valued.

### Editorial / Style Notes (ES): 5

1. **ES-1** (`paper/main.tex`, line 57 vs. 90–129 & 505–518): Arbitrary fixed Gevrey order $\sigma > 1$ for $f(0)-f_*$ is proved in Section 3 and highlighted in the Abstract, but omitted from Theorem~\ref{thm:main}.
2. **ES-2** (`paper/main.tex`, line 117): Terminology collision: "band" is used for an interior $(E,J)$ region at line 117 versus exterior frequency annuli $a_\pm$ elsewhere.
3. **ES-3** (`paper/main.tex`, line 67): *"arbitrary ratios of the forcing and radial time scales"* refers strictly to $\eta = \delta / h'$ (the ratio of radial-layer torque/precession time scale $(h')^{-1}$ to forcing time scale $\delta^{-1}$), not the $O(1)$ radial orbital period $P$.
4. **ES-4** (`paper/main.tex`, line 866): *"primitive of the numerator"* refers to the integrand prefactor $v(U_*^{-1}(u))/U_*'(U_*^{-1}(u))$ multiplying $(E-u)^{-1/2}$.
5. **ES-5** (`paper/main.tex`, line 562): Choosing $\kappa > C + 2$ in Row 2 is conservatively stronger than required ($\kappa > C/2 + 2$ already yields $e^{-2T}$ at $d = 2$).

---

## 3. Full Result-by-Result & Labeled-Equation-by-Equation Verification Table

All 7 numbered results (`thm:main`, `lem:energy`, `lem:flow`, `lem:spin`, `prop:window`, `prop:cost`, `prop:polar`) and all 20 labeled equations (matching `verify/build.log` 1-to-1) were audited line-by-line during blind Phase A and cross-checked with independent Python scripts:

| Result / Eq. | Lines (`main.tex`) | Mathematical Content | Blind Verdict | Final Verdict | Independent Evidence |
|--------------|--------------------|----------------------|---------------|---------------|----------------------|
| **Theorem 1** (`thm:main`) | 90–129 | Smooth annular 3D beats on arbitrary finite $T\ge\delta^{-1}$ for all $1<k<7/2$; Row 1 ($d=2\lceil C_0\sqrt{T}\rceil, A=T^{-6}, \text{gap}\ge c T^{-55/8}$), Row 2 ($d=2, A=T^{-6}e^{-\kappa T}, \text{gap}\ge c T^{-6}e^{-\kappa T}$), mass/moments/positivity, \eqref{launch}, \eqref{box}, near-radial bound, \eqref{gap}, \eqref{observation} | **PASS** (LRG-1, FS-1, ES-1, ES-2) | **PASS** (unchanged) | `blind_check_1`, `2`, `4` |
| Eq. (1.1) `\eqref{launch}` | 109–111 | $\|f(0)-f_*-\delta H\|_{C^1_{x,v}} \le C T^{-2}$ | **VERIFIED** | **VERIFIED** | `blind_check_1` |
| Eq. (1.2) `\eqref{box}` | 113–116 | $\supp f(t)\subset\K$, $\|f(t)-f_*-\delta H\|_{C^1_{x,v}}\le C(T^{-1}+T^{-7\nu/2})$ on $[0,T]$ | **VERIFIED** | **VERIFIED** | `blind_check_1` |
| Eq. (1.3) `\eqref{gap}` | 121–124 | $d_{\rm fit}(F_f(2\pi j/\delta), F_f((2l+1)\pi/\delta)) \ge c A d^{-7/4}$ | **VERIFIED** (FS-1) | **VERIFIED** (FS-1) | `blind_check_1`, `2`, `4` |
| Eq. (2.1) `\eqref{antonov}` | 169–171 | Even generalized Antonov: $\int_\B w|(1-P_E)V|^2 dz \le (1-\gamma)\|V\|_\HH^2$ | **VERIFIED** | **VERIFIED** | `blind_check_1` ($k=1.05..3.25$) |
| **Lemma 2** (`lem:energy`) & Eq. (2.2) `\eqref{est:energy}` | 223–269 | Energy coercivity $\|g-f_*\|_2^2 \le C(\mathcal D(g)+C'b^2)$ and $|\mathcal D(g_0^b)|\le C b^2$ | **VERIFIED** | **VERIFIED** | Complete line-by-line check |
| **Lemma 3** (`lem:flow`) | 273–350 | $\|D\Phi^t\|_\infty \le C(1+|t|)$; perturbed displacement $\le CT^2 a_0$, derivative $\le CT$ under $T^4 a_0+T^2 a_1=o(1)$ | **VERIFIED** (LRG-2, FS-2) | **VERIFIED** (LRG-2, FS-2) | `blind_check_1` ($B\in C^4$, 3 polytrope orbits err $<10^{-6}$) |
| Eq. (2.3) `\eqref{high}` | 354–356 | Cyclic Poincaré: $\|\mathcal Q F_a\|_{L^2_x} \le C d^{-1}\|\mathcal Q a\|_2$ | **VERIFIED** | **VERIFIED** | Complete line-by-line check |
| Eq. (2.4) `\eqref{tidal}` | 362–364 | Tidal screening: $\|\mathcal Q F_a\|_{L^\infty(r\le r_1)} \le C A e^{-cd}$ | **VERIFIED** | **VERIFIED** | Complete line-by-line check |
| **Lemma 4** (`lem:spin`) & Eq. (2.5) `\eqref{spin}` | 377–436 | Core odd transport: $\sup_{[0,T]}(\|F_{h_s}\|_2 + \|\int h_s dv\|_2) \le CT(Ae^{-cd}+B_0)e^{CT/d}$ | **VERIFIED** (LRG-2, LRG-3, FS-2) | **VERIFIED** (LRG-2, LRG-3, FS-2) | `blind_check_2` (meridian reflection) |
| Eq. (3.1) `\eqref{bands}` | 463–468 | Smooth annular launch $a_\pm(0)$, $h=T^{-2}$, $G_d(n)=(n_1+\ii n_2)^d$, Gevrey-$\sigma$ bridge | **VERIFIED** | **VERIFIED** | `blind_check_2`, `4` (Jacobian err $4.1\times 10^{-10}$) |
| Eq. (4.1) `\eqref{stop}` | 541–544 | Bootstrap stopping bounds $a_0 \le T^{-17/4}$, $a_1 \le T^{-3}$ | **VERIFIED** | **VERIFIED** | `blind_check_1` |
| Eq. (4.2) `\eqref{tiny}` | 565–568 | $\|F_{h_s}\|_2 + \|\int h_s dv\|_2 \le C_N \lambda T^{-N}$ (both rows) | **VERIFIED** (ES-5) | **VERIFIED** (ES-5) | `blind_check_1` |
| Eq. (4.3) `\eqref{closing}` | 627–629 | Closed force bounds $a_0 \le C T^{-9/2-m}$, $a_1 \le C_m T^{-7/2-m}\log T$ | **VERIFIED** | **VERIFIED** | `blind_check_1` |
| Eq. (4.4) `\eqref{phase}` | 642–645 | $\sup_{[0,T]}\|f(t)-f_*-\delta H\|_{C^1} \le C_m(T^{-1-m}+T^{-(7/2+m)\nu})$ | **VERIFIED** (LRG-1 in Thm 1) | **VERIFIED** (LRG-1 in Thm 1) | `blind_check_1`, `4` |
| Eq. (5.1) `\eqref{lip}` | 676–679 | Observable Lipschitz bound $\|\mathcal M_d(\rho-\rho')\|_{L^2_\sg} \le C d \|F-F'\|_2$ | **VERIFIED** | **VERIFIED** | Complete line-by-line check |
| Eq. (5.2) `\eqref{observation}` | 700–708 | $\mathcal M_d\rho_f(t) = \frac{A\zeta p_d C_*}{2}\operatorname{Re}[G_d(e^{\ii\omega_+ t}+e^{\ii\omega_- t})] + o_{L^2_\sg}(Ad^{-3/4})$; zonal $\le\sqrt{3}/2$; translation removal | **VERIFIED** | **VERIFIED** | `blind_check_2`, `4` (6D integral err $<10^{-12}$; $\|DF\|_2=4\pi\|\rho\|_2$ err $1.7\times 10^{-12}$) |
| **Proposition 5** (`prop:window`) | 755–768 | Free frequency window upper bound $C_\varphi D T^{-2}$, sharpness, two-line separation | **VERIFIED** (FS-3) | **VERIFIED** (FS-3) | `blind_check_3` |
| Eq. (7.1)–(7.2) `\eqref{Funk}`, `\eqref{outer}` | 812–828 | Radial Funk limit $\Pi V \to \mathcal F W$, interior target $g^o$, $V\in C^1$, Abel inversion | **VERIFIED** (ES-4) | **VERIFIED** (ES-4) | `blind_check_3` (Abel err $4.9\times 10^{-8}$) |
| **Proposition 6** (`prop:cost`), Eq. (7.3)–(7.5) `\eqref{edge}`, `\eqref{dynamic}`, `\eqref{ceiling}` | 874–1038 | Launch cost $\ge c\eps\min(1,\delta\eps/\theta)$; dynamic cost $\gg\sqrt{\delta}\eps^{3/2}$ for all $\eta$; ceiling $T=o(\delta^{-3/2}\eps^{-3/2})$ | **VERIFIED** (ES-3) | **VERIFIED** (ES-3) | `blind_check_3` (torque identity & parities across 20 random frames) |
| **Proposition 7** (`prop:polar`) | 1072–1088 | Compressed polar commutator $\to \bar a'(1)(u^2-(r-1)^2/4)$, failure at $r=2|u|+1$, negative for $r>2|u|+1$ | **VERIFIED** (FS-4) | **VERIFIED** (FS-4) | `blind_check_3` (exact commutator, negative tests, $P_0$ exact to $3.4\times 10^{-25}$) |
| **Section 9** (Contract) | 1160–1212 | Verbatim contract & 7-clause audit table; Rung 7 explicitly open | **VERIFIED** | **VERIFIED** | Cross-checked vs. L1–1159 & `CONTRACT.md` |

---

## 4. Independent Blind Python Verification Summary (Phase A)

All four fresh single-threaded blind Python scripts (`OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit dir) exited with code `0`:

1. **`scripts/blind_check_1_exponents_and_antonov.py`** (`logs/blind_check_1.log`):
   - Exact `fractions.Fraction` verification of all exponent balances across $m \in \{0, 1, 5/2\}$: $a_0 \le T^{-9/2-m}$, $a_1 \le T^{-7/2-m}\log T$, relative band displacement error $d^{9/4}T^2 a_0 = T^{-11/8-m}$, final Row 1 gap $T^{-55/8-m}$, $T=\delta^{-3}\implies \delta^{165/8}$.
   - Negative controls: $A = T^{-5}$ fails Lemma~\ref{lem:flow} ($T^4 a_0 = T^{1/2}$); $A = T^{-11/2}$ fails $o(1)$ ($T^4 a_0 = 1$); $h = T^{-1}$ fails phase coherence ($T h = 1$); $k = 1.01$ requires $m \ge 193/2$ for global $O(\delta)$ $C^1$ closeness.
   - Lane–Emden polytrope RK4 solver across $k \in \{1.05, 1.50, 2.00, 2.75, 3.25\}$ ($n \in [2.55, 4.75]$): verified radial Antonov identity to $< 7\times 10^{-7}$, $\sup_{[0,R]} \frac{4\pi\rho_*}{U_*'/r + 4\pi\rho_*} = 0.7500 < 1$, non-radial $l=1$ zero mode residual $< 2.1\times 10^{-6}$, $B''(y) > 0$, and Lemma~\ref{lem:flow} exact cycle return $\Phi^P = -\exp(\Gamma[L]_\times)$ and $J^2 = ubC(0)$ on regular interior, near-radial, and edge-crossing orbits (position/velocity errors $< 1.2\times 10^{-6}$).
2. **`scripts/blind_check_2_annular_beat_and_so3.py`** (`logs/blind_check_2.log`):
   - Verified Kepler radial moment $C(\omega, e) < 0$ vs. IBP formula to $< 5\times 10^{-16}$, sine moment $< 3\times 10^{-16}$, and 6D phase-volume Jacobian $D(\omega, e)$ against numerical determinant to $4.07\times 10^{-10}$.
   - Verified great-circle average $= P_d(0) Y(n)$ for $d \in \{2, 3, 4, 6, 8\}$, $\phi$-independence of $\|\operatorname{Re}(e^{\ii\phi} G_d)\|_{L^2_\sg}$, exact recurrence $D_{d+1}/D_d = (2d+2)/(2d+1)$ from $D_2 = 4/3$, and zonal overlap bound $\le \sqrt{3}/2$.
   - Verified $\SO$ non-rigidity beat gap at $d=2$ (`2.828427 == ||peak||`) and negative controls: single band is rigidly rotating (exact $\SO$-fit gap $1.43\times 10^{-17}$); odd $d$ kills $P_d(0) = 0$; meridian reflection $R_\Pi$ fixes $x, e_3$, preserves $E, J$, and flips $L_3 \mapsto -L_3$.
3. **`scripts/blind_check_3_polar_and_interior.py`** (`logs/blind_check_3.log`):
   - Verified Proposition~\ref{prop:window} attainment of $D T^{-2}$ and two-line interference decay $|K(200)/K(0)| = 9.73\times 10^{-6}$.
   - Verified Proposition~\ref{prop:cost} Abel double-integral inversion (rel. err $4.93\times 10^{-8}$) and exact torque identity $(e\times\nabla_e W)\cdot\nabla_Y(H_0(Y/|Y|)) = |Y|^{-1}(n\cdot\nabla_e W)((e\times n)\cdot\nabla_n H_0)$ with parities (even in $e$, odd in $Y$) across 20 random frames.
   - Verified Proposition~\ref{prop:polar} exact tridiagonal commutator identity on random complex vectors ($< 10^{-11}$), convergence to $u^2 - (r-1)^2/4$ with negative quotients at $r > 2|u|+1$ ($u=1, r=5 \implies -0.9843$; $u=2, r=7 \implies -2.1868$), exact finite-codimension $P_0$ compression identity ($|\text{comp}-\text{uncomp}| = 3.36\times 10^{-25}$), and negative test for a non-smooth merely left-differentiable $\bar a(z)$ ($-13.6082 < 0$).
4. **`scripts/blind_check_4_full_annular_mc_and_quantifier.py`** (`logs/blind_check_4.log`):
   - Direct full 6D numerical integration of $\mathcal M_d\rho_{a_+ + a_-}^{\rm free}(t)$ at $d = 2, 4$: matches \eqref{observation} to $< 10^{-12}$ at peaks, mid-cycle, and troughs, with exact mass $A$ and zero angular momentum ($< 10^{-13}$).
   - Numerical witness of LRG-1 quantifier-order divergence at $k = 1.1$ when $\eta_0 = 2 T^{-7/2}$ versus convergence $\to 0$ when $\eta_0 = 10^{-3}$ is fixed before $T$.
   - Verified Section 5 identity $\|D F\|_{L^2(\R^3)} = 4\pi \|\rho\|_{L^2(\R^3)}$ (rel. err $1.71\times 10^{-12}$).

---

## 5. Phase B — Unblinded Review, Isolated Replay & Blind-vs-Unblinded Diff

### 5.1 Isolated Replay Results
Target (`16` files) and all `42` read-only sibling files listed in `verify/INPUTS.sha256` were copied into `replay/` mirroring relative paths (zero symlinks, zero modifications to target or siblings):

- **`sh verify/reproduce.sh --with-inputs`** (`logs/reproduce.log`): **EXIT 0**
  - `PASS 15 local files and pending receipt. 42 read-only input hashes and verbatim contract.`
  - `PASS exact diagnostics and failing controls` (byte-identical to `verify/exact.log`)
  - `PASS numerical diagnostics and failing controls` (byte-identical to `verify/numerical.log`)
  - Two independent 3-pass pdfLaTeX clean rebuilds (`one`, `two`): 16 pages (`612 x 792 pts`), stable `.aux`, **0 final TeX warnings, bad boxes, or missing glyphs**, byte-identical to shipped `paper/main.pdf` and `verify/build.log`.
- **Independent clean build + `cmp` against original read-only target PDF** (`logs/independent_build.log`, `logs/pdf_cmp.log`):
  - `INDEPENDENT_BUILD_EXIT=0`, `PDF_CMP_EXIT=0`, `TEX_WARNING_COUNT=0`.
  - Original target `paper/main.pdf` SHA-256: `4dcc6c53883e4215b83c6e88820d4991ebf35d4a432ab4019ddb0a153d9b0af9`
  - Isolated rebuild `.build/main.pdf` SHA-256: `4dcc6c53883e4215b83c6e88820d4991ebf35d4a432ab4019ddb0a153d9b0af9` (**100% byte-identical**).
- **Zero Rung 7 overclaiming verified across all package docs:** `paper/main.tex`, `STATUS.md`, `HANDOFF.md`, `milestone.json` (`unfiled: true`, `review.status: pending`, `base_revision: 0`), and `verify/AUDIT.md` all explicitly state that Rung 7, the all-time future box past $T$, fixed-launch infinite trains, and open-set convergence remain **open**, and that diagnostics supply zero proof inputs.

### 5.2 Blind-vs-Unblinded Diff
| Dimension | Blind Phase A (Frozen at `15:06:45Z`) | Unblinded Phase B | Diff / Reconciliation |
|-----------|---------------------------------------|-------------------|-----------------------|
| Severity counts (`F/SG/LRG/FS/ES`) | `0 / 0 / 3 / 4 / 5` | `0 / 0 / 3 / 4 / 5` | **0 changes** — zero blind verdicts overturned, zero new flaws found in metadata/scripts. |
| Numbered results & labeled equations | 7 results, 20 labeled equations | `verify/build.log`: 7 results, 20 labeled equations | **Exact 1-to-1 match.** |
| LRG-1 (near-radial $\eta_0$ quantifier order) | Flagged in Theorem~\ref{thm:main} for $1<k<2$ | Not flagged in `verify/AUDIT.md`; `STATUS.md` L32 & `HANDOFF.md` L26 confirm intended reading (*"fixed compact interior near-radial band"*) | Confirms blind audit caught a genuine quantifier slip missed by self-audit; confirms intended repair matches author intent. |
| LRG-2 & LRG-3 (standalone Lemma~\ref{lem:flow} $T\ge 1$ & Lemma~\ref{lem:spin} sublevel) | Flagged as standalone hypothesis omissions | Not flagged in `verify/AUDIT.md`; satisfied in Section 4 application | Genuine independent value from hostile blind reading. |
| Diagnostic coverage | Independent 4-script suite (Lane–Emden polytropes $k\in[1.05,3.25]$, full 6D Kepler observable, $P_0$ compression with non-smooth $\bar a$) | `verify/exact.py` + `verify/numerical.py` (quartic model, Rodrigues tails, Taylor jets, rational $P_0$ 1D codim) | Complementary and 100% consistent; both confirm zero proof reliance on diagnostics and genuine failing controls. |
| Rung 7 & scoping discipline | Zero overclaiming in `paper/main.tex` | Zero overclaiming in `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`; verbatim contract line 3 verified | **Exact match.** |

---

## 6. UTC Timeline & Cryptographic Hash Invariance Confirmation

### UTC Audit Timeline
| Event | UTC Timestamp | Evidence File |
|-------|---------------|---------------|
| **START pin** of all 16 target files (SHA-256 + `lstat`) | `2026-12-20T05:26:16Z` | `hashes/START_SHA256.txt`, `hashes/START_STAT.txt`, `hashes/START_UTC.txt` |
| **Phase A** blind line-by-line audit (2 parallel read-only subagents + primary audit) & 4 blind Python scripts | `05:26:16Z` – `15:06:45Z` | `blind/BLIND_VERDICTS.md`, `scripts/blind_check_*.py`, `logs/blind_check_*.log` |
| **BLIND FREEZE** (`chmod 444` + SHA-256 pin before opening any non-TeX file) | `2026-12-20T15:06:45Z` | `hashes/BLIND_FREEZE_SHA256.txt`, `hashes/BLIND_FREEZE_UTC.txt` |
| **Phase B** unblinded review + isolated `replay/` setup + `sh verify/reproduce.sh --with-inputs` + `cmp` PDF | `15:06:45Z` – `15:11:10Z` | `logs/replay_setup.log`, `logs/reproduce.log`, `logs/independent_build.log`, `logs/pdf_cmp.log` |
| **END pin** of all 16 target files (SHA-256 + `lstat`) & invariance check | `2026-12-20T15:11:10Z` | `hashes/END_SHA256.txt`, `hashes/END_STAT.txt`, `hashes/END_UTC.txt` |

### Hash & Isolation Invariance Confirmation
- **Target SHA-256 invariance (`cmp hashes/START_SHA256.txt hashes/END_SHA256.txt`):** **100% IDENTICAL** across all 16 files.
- **Target `lstat` invariance (size, `st_mtime_ns`, mode; `cmp hashes/START_STAT.txt hashes/END_STAT.txt`):** **100% IDENTICAL** across all 16 files.
- **Blind freeze invariance (`blind/BLIND_VERDICTS.md`):** SHA-256 `7b55f9ee75bda77d37f4589a80fed052033e0e4e7cec3d4f93651ea6f0ea08f5` verified unchanged (`BLIND_FREEZE_MATCH=YES`, mode `-r--r--r--`).
- **Strict isolation:** Zero `git` commands executed; zero `/tmp` files written (`TMPDIR` pinned inside audit dir, zero shell here-docs); zero writes to target, sibling directories, or any shared registry/handoff.
