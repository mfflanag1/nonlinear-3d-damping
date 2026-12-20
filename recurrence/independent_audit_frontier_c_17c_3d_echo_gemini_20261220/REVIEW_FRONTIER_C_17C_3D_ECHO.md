# Strict Blind Hostile Cross-Model Audit Report — Frontier C · 17C

- **Target package:** `recurrence/frontier_c_nonradial_3d_echo_and_modulation/` (*Jeans equilibria and finite echo chains in a compact star*, Frontier C / 17C, Codex, 19 December 2026, 37 pages, 15 numbered results, 48/49 labeled equations)
- **Auditing model family:** Gemini Neon (XHigh) — 3rd independent model family auditing Codex
- **Audit directory:** `recurrence/independent_audit_frontier_c_17c_3d_echo_gemini_20261220/`
- **Protocol:** Strict two-phase blind audit (Phase A: `paper/*.tex` ONLY, frozen & SHA-256 hashed prior to unblinding; Phase B: unblinded inspection + fully isolated replay of `sh verify/reproduce.sh --with-inputs` + byte-identical PDF `cmp`)
- **Overall Verdict:** **PASS (Conditionally Sound — 0 Fatal Flaws, 0 Serious Gaps, 8 Local Repairable Gaps, 2 Framing/Scope Clarifications, 8 Editorial/Style Notes; Full Reproducibility Confirmed; Zero Rung 7 Overclaiming).**

---

## 1. Explicit Severity Counts (Blind vs. Final)

| Severity Code | Definition | Blind Count (Phase A, Frozen) | Final Count (Phase B) | Delta |
|---|---|---:|---:|---:|
| **F** | Fatal flaw (broken theorem / counterexample / mathematical falsehood) | **0** | **0** | 0 |
| **SG** | Serious gap (major unproven step / broken quantifier) | **0** | **0** | 0 |
| **LRG** | Local repairable gap (1–3 sentence local omission / minor quantifier) | **8** | **8** | 0 |
| **FS** | Framing / scope clarity issue | **2** | **2** | 0 |
| **ES** | Editorial / style / minor notation polish | **8** | **8** | 0 |

**Blind Freeze Integrity:**
- `blind/BLIND_VERDICTS.md` frozen at `2026-12-20T06:42:01Z` with SHA-256 `ddcf2ff8e1113fb374b6af83e6b05b4210e4b04bae28e5d7814b23372fafb601` (verified 100% unchanged after Phase B in `hashes/BLIND_RECHECK_SHA256.txt`).

---

## 2. Full Result-by-Result Audit Table (All 15 Numbered Results + Subsections)

| # | Result & Label | File & Lines | Mode Exclusion / Linear Inputs? | Blind Verdict | Final Verdict | Key Hostile Verification Highlights |
|---:|---|---|---|---|---|---|
| 1 | **Theorem 1** (`th:jeans`) Calibration by conserved quantities | `jeans.tex:11–141` | **No** (accurately flagged) | SOUND | SOUND | Generalized Antonov ODE `-(g_0'/a)'/g_0 = 3(U_*'/r+4\pi\rho_*)/(r^2 s^3)` & $\int p s^3 d\epsilon = 3\rho_*/(4\pi)$ verified symbolically (`diff=0`) & numerically (ratio $\le 0.75 < 1$); $\ell\ge 2$ $U_*'$ gap; $C_0/\mathcal B$ Fredholm IFT; `\eqref{eq:var}`; $k=2$ polytrope scaling $y_\lambda(r)=\lambda y(\lambda^{5/4}r)$, $M_\lambda = \lambda^{-1/4}M_*$, nonzero $L_e^2$ response. (**ES-1**) |
| 2 | **Corollary 2** (`cor:global`) Stopped global criterion | `jeans.tex:136–178` | **No** | SOUND (LRG-1) | SOUND (LRG-1) | Energy/height/backwards-exit closure and `\eqref{eq:global}` verified for $\beta > 1$; hypothesis explicitly marked unproved. Missing explicit *"for sufficiently small $\delta > 0$"* in statement (**LRG-1**). |
| 3 | **Proposition 3** (`pr:torque`) A smooth torque obstruction (+ Sec 2.2) | `jeans.tex:195–365` | **No** (accurately flagged) | SOUND | SOUND | 6D Poisson bracket `{L_i, L_j} = +\epsilon_{ijk} L_k`, `[P,H]`, skew cancellation of $\int p(N_0 V_A)\{P, V_A\}$, stationary & slow-time dynamical contradiction verified. Sec 2.2 ($\beta>0$ torque contradiction & pure-quadrupole moving-axis non-rigidity via half-turn + uniform angle $\sqrt{3}/2 < 1$ + Cesàro limit) verified. (**ES-2**) |
| 4 | **Lemma 4** (`le:tr`) Traces | `slices.tex:50–316` | **No** (free/geometric) | SOUND (LRG-2, LRG-3) | SOUND (LRG-2, LRG-3) | Enlarged-band geometry verified numerically on exact Lane–Emden $n=7/2$ (`r_c(e_c) = 0.5116 R_* < R_*`, $f_c'' \in [-2.69,-0.11]$, $P''>0$, $U_*(\sqrt s)''<0$); `\eqref{eq:zero}`, `\eqref{eq:high}`, `\eqref{eq:axis}` ($a^{1/8}$ geometric mean), velocity factor $v_j Z$, circular-edge & $J<a^4$ exceptional counts, `\eqref{eq:basic}`, `\eqref{eq:mixed}` (`diff=0`), Schur test & $\epsilon\ll\epsilon_1\ll\epsilon_2$. Omitted 1-line $|k|=1$ step (**LRG-2**) and $P\in C^{5,1/2}$ check across $r=R_*$ (**LRG-3**). (**ES-3, ES-4**) |
| 5 | **Proposition 5** (`pr:rough`) Transferred derivative & orbit means | `rough.tex:17–179` | **No** (free/geometric) | SOUND (LRG-3) | SOUND (LRG-3) | Period differentiation of $(-1)^m \exp(m\Gamma[\mathbf L]_\times)\Phi_u$, `\eqref{eq:local}` ($L^2(I;\HH)$ gain $l J_I(F)$), `\eqref{eq:nonlin}`, `\eqref{eq:fiber}` ($r\ge d$ and $r<d$ including $n+j/2=0$), and orbit-mean bounds `\eqref{eq:regmean}`, `\eqref{eq:fullmean}` (apocenter start, codimension-2 circles, $J>T^{-8}$) verified. Shares **LRG-3**. |
| 6 | **Theorem 6** (`th:chain`) Nonradial returns | `cascade.tex:23–706` | **Yes** (flagged) | SOUND | SOUND | Central $B_H$ & $\partial_J\Omega$ (`diff=0`), azimuthal ($\ell, d\ell$) & pure-quadrupole radial-index families, degree-1 $e_L$, `ec:sizes`, `ec:true`, `ec:field`, `ec:inverse` ($2e^{C_1(d+1)\kappa}$), `ec:red`, strong limits `ec:limits`, exact signs in `ec:phase`/`ec:rec`/`ec:slice`, $t_j=(dL+jM)/(d-j)$, `ec:der`/`ec:nonzero`, `ec:sum`, rigid fit `ec:fit`/`ec:rigid` all verified analytically & via $d=3$ echo simulator. (**ES-6**) |
| 7 | **Lemma 7** (`lem:strongerr`) Nonlinear error on growing prefix | `strongerr.tex:1–214` | **Yes** (via `ec:inverse`, `\cite{sixteend}`) | SOUND (LRG-4, LRG-5) | SOUND (LRG-4, LRG-5) | Every exponent in `ec:unit`, field budget (high angular $\ell>T^{10}$ via $SO(3)$ Clebsch–Gordan), `ec:phasepieces`, `ec:pieceX` (dyadic bisection + mean), `ec:pay` ($N$-dependent partitions via linearity & Liouville unitarity of true characteristic flow $\Psi_{s,S}$), and low/high power counts ($v\in[0,5/4]$) verified in exact rational arithmetic (including arbitrary $b=\tau\varepsilon L^{-h}$). Implicit $M\lesssim T$ (**LRG-4**, holds in `cascade.tex` & `long.tex`) and unstated $(h,\tau)$ inside $\sqrt{\log(1/\rho)}$ (**LRG-5**). (**ES-5**) |
| 8 | **Lemma 8** (`lem:chainangular`) Signs in the plane average | `cascade.tex:407–495` | **No** | SOUND | SOUND | Small-circle $X_1+iX_2$ & $X_3$ (`diff=0`), Jacobi `ec:jac` ($P_a^{(0,2p)}$ verified to $<10^{-12}$, odd $a$ vanish to $<10^{-13}$), Rodrigues raising positivity, $D_m\ge 0$ with positive corner entries, and $P_2 P_s$ diagonal $s(s+1)/((2s-1)(2s+3))$ ($2/7$ at $s=2$) verified. |
| 9 | **Lemma 9** (`lem:chainslice`) One leading radial operator | `cascade.tex:496–598` | **Yes** (compactness of $\widehat{\mathcal R}_{r'}-1$) | SOUND | SOUND | Unitary radial transform $V(t)=t^{-1/2}Z(\log t)$, $T_m:H^q\to H^{q+1/2}$ ($q=1,3$), compact perturbation $s_j(C_m^{r'}-C_m)=o(j^{-3})$, reverse Abel/Volterra right inverse, min–max $s_j(C_m M_w)\ge c_w j^{-3}$ verified analytically and via numerical SVD. |
| 10 | **Corollary 10** (`cor:chainrates`) Uniform rates (+ dipole remark) | `cascade.tex:708–791` | **Yes** (via Thm 6) | SOUND | SOUND | Exact quantifiers ruling out uniform $\beta\ge 1$ in $C^1$ and $\beta\ge s$ in $H^s$ ($s\ge 1$), pure quadrupoles, arbitrary degree-$\ell$ norm concentration via $\tau=\kappa^{-(d-1)/2}$, $h=s(1-\eta)\ge 1-\zeta_*$, Fourier-band lower bound, and pure-dipole remark (selection exclusion + single-pulse $\beta>1$, $\beta>s$) verified. (**ES-7**) |
| 11 | **Theorem 11** (`th:general`) Unprepared mean-free directions | `general.tex:3–155` | **Yes** (flagged) | SOUND (FS-1) | SOUND (FS-1) | Linear decay `eq:linear` (weight $1/8$ H\"older interpolation $\sum_n \sim H^{-5/8}\log^{21/8}(2H)$, fractional Sobolev Plancherel), non-inversion-symmetric $D_f$ coercivity ($\sup\|q\|_2\le C\delta$), $T=\delta^{-1/2-\xi_0}$ bootstrap, and box-$L^2$ calibration variation verified. (**FS-1**, **ES-5**, **ES-8**) |
| 12 | **Proposition 12** (`pr:short`) Short delays relative to age | `long.tex:19–148` | **No** (free/geometric) | SOUND | SOUND | Mean oscillation `eq:meanosc` ($SO(3)$ Haar IBP + radial IBP), `eq:agepair`, Whitney dyadic rectangles, 4-fold $y$-IBP on separated low modes, proportional ray $m\parallel r$ ($D^{-1/2}$ / $D^{-3/2}$ bounds via $r_2\ne 0$ and nonvanishing turn derivatives), and exponential weight sum to $M_0^{-2} + \delta T^{1-c_2}$ verified. |
| 13 | **Theorem 13** (`th:long`) Long interval with static accuracy condition | `long.tex:197–398` | **Yes** (flagged, plus `\cite{sixteend}` finite comparison) | SOUND (FS-1) | SOUND (FS-1) | Launch test `(L)`, `eq:longlaunch`, `eq:launchmean`, weighted causal inverse $w(t)=\exp(-M_0\sqrt{\delta t})$ with $w(T)^{-1}\le T^{u_0/50}$ at $T=c\delta^{-1}\log^2(1/\delta)$, quadratic+static ($3/5$), cubic ($2$), and full-mean ($\delta^{-4/5-\xi_1}$ at $2/5$, $\delta^{-2/3}$ at $3/5$) budgets all verified in exact rational arithmetic. Direct testing of linear moment calibration `eq:jeans` at $U_*$ on $[L_0,T]$ gives $\|P(t)-U_*\|_{\mathcal B}\lesssim Y \ll \delta(1+T)^{-2}$ in the cubic case (requires instantaneous $P(t)$, **FS-1**). |
| 14 | **Theorem 14** (`th:slow`) Evolution on finite slow intervals | `moving.tex:24–308` | **Yes** (flagged in Thm 14; **FS-2** in Abstract) | SOUND (LRG-6, FS-2) | SOUND (LRG-6, FS-2) | Unconfined tail control via $D_{f^c}$ ($\|\rho\|_{5/3}^{5/3}\lesssim D_{f^c}$, $\|U_\rho\|_\HH\lesssim D_{f^c}^{5/6}$, $|\dot z_c|\lesssim \delta^2$), block freezing (`eq:slowactual`, $l=\delta^{-1/5}\implies \delta^{1/5}+\delta^{8/15}=o(1)$), weak limit `eq:slow`, $b\in L^\infty_\tau L^2(K;H^1_\omega)$ via $D^2\mathcal V a\in L^2$, DiPerna–Lions mollification & label-support preservation, smoothing `eq:smoothing` ($H^{-3}\sqrt{\log(2H)}$), log-Lipschitz $\|\nabla_\omega b\|_\infty$, Picard & Ogood/Gronwall uniqueness verified. (**LRG-6**, **FS-2**) |
| 15 | **Corollary 15** (`cor:slowfit`) Change of shape after rigid fits | `moving.tex:281–435` | **Yes** (via Thm 14; **FS-2** in Abstract) | SOUND (LRG-7, LRG-8, FS-2) | SOUND (LRG-7, LRG-8, FS-2) | Degree 1+2 transversality & translation absorption verified (**LRG-7**). Pure quadrupole ($Q_1, Q_2$): divided-difference reverse Abel/Volterra $L^1$ inversion for $h_1\ne 0$ (**LRG-8**), zero first-order field, exact second-order expansion, double-bracket order-2 term $\frac{4pa_2 h_1^2}{J^2}\omega_3^2\partial_{\rm az}^2 Q_2$ (`diff=0`), zero $Q_2$ contamination in $m=\pm 2$, nonzero $\ell=4$ projection ($-1024\pi/315$) & $P_4(0)=3/8$, verified symbolically & via spectral $S^2$ VRR PDE simulation (+ 3 negative controls). |

---

## 3. Hostile Audit of the Three Targeted Attack Surfaces

### (a) Full 3D Non-Radial Direct Damping to $T = c\delta^{-1}\log^2(1/\delta)$ (`slices.tex`, `rough.tex`, `strongerr.tex`, `general.tex`, `long.tex`)
- **Bootstrap exponents & $N$-dependent partitions:** Every single exponent in Lemma 7 (`strongerr.tex`) and all three regimes of Theorem 13 (`long.tex`: quadratic+static test `(L)` to $c\delta^{-1}\log^2(1/\delta)$ at $\alpha=3/5$; cubic test to $c\delta^{-1}\log^2(1/\delta)$ at $\alpha=2$; unrestricted quadratic radius to $\delta^{-4/5-\xi_1}$ at $\alpha=2/5$ and $\delta^{-2/3}$ at $\alpha=3/5$) closes with strictly negative margins verified in exact rational arithmetic. The $N$-dependent time partitions $l(N) = T^{1-u_0}N^{-1/2}$ in `ec:pay` are 100% rigorous because the true characteristic flow $\Psi_{s,S}$ is linear in the source and unitary on $L^2(dz)$ by Liouville's theorem.
- **Weight removal & second logarithm:** In Proposition 12, the proportional-ray gain $D^{-1/2}\cdot D^{-3/2} = D^{-2}$ along $r_2\ne 0$ yields $O(M_0^{-2})$ per dyadic age, absorbing the $g$-interaction independently of $T,\delta$ once $M_0$ is fixed large; then fixing $c>0$ small makes $w(T)^{-1} = \exp(M_0\sqrt{c}\log(1/\delta)) \le T^{u_0/50}$ at $T = c\delta^{-1}\log^2(1/\delta)$, with no circularity between $M_0$ and $c$.
- **Symmetry & box confinement:** No symmetry is imposed on the error $v_0$ or $q$. In Theorem 11, coercivity $\sup\|q\|_2 \le C\delta$ without inversion symmetry is proved cleanly via $D_f$, Casimir orthogonality to functions of energy, the energy-only gap, and exact zero spatial first moment. Box confinement holds on $[0, T]$ by work $\int_0^T \|\nabla B\|_\infty\,ds \lesssim_{\log} TY = o(1)$.
- **Instantaneous calibration $P(t)$ in Row 5 ($\alpha = 2$):** Crucial cross-file check passed! Because Theorem 1 (`jeans.tex:25`) uses purely linear moment constraints $\int(f - H_c)\psi_i(E_P, L_e)\,dz = 0$ (no nonlinear Casimir offset), and on $[L_0, T]$ we have $f = f_* + g + q$ with $\Pi g = 0$ identically, testing at $U_*$ gives $\int g\psi_i(E, L_e)\,dz = 0$ and $\int g(\psi_i(E_P, L_e) - \psi_i(E, L_e))\,dz = O(\delta\|P-U_*\|_{\mathcal B})$ (absorbed by the invertible differential), leaving $\|P(t) - U_*\|_{\mathcal B} \lesssim Y \asymp_{\log} \delta^{7/2 - 3u_0/2} \ll \delta(1+T)^{-2}$. This strictly requires $P = P(t)$ to be the instantaneous calibration rather than static $P(0)$ (**FS-1**).

### (b) Full 3D Bedrossian Echo Cascade on Pure Quadrupoles & $\ell \ge 2$ (`cascade.tex`, `strongerr.tex`)
- **Phase matching & sign audit:** Every sign in `ec:phase`, `ec:rec`, and `ec:slice` ($c_*$, $c_m$) was re-derived from $\{f, h\} = f_x\cdot h_v - f_v\cdot h_x$, $\{\vartheta, a\} = +I$, $\langle U_w, Z\rangle_\HH = -\int w\overline Z\,dz$, and time Fourier transform $\int e^{i\xi t}\,dt$: 100% sign-for-sign exact. The cascade times $t_j = (dL+jM)/(d-j)$ satisfy $(mt_j+M)/(m-1) = t_{j+1}$ with $(t_j+M)/L \to d/m$; the raising branch $k = +k_0$ focuses strictly earlier at $(mt_j-M)/(m+1)$ and vanishes in $X$.
- **Dressed/bare survival & higher angular branches:** Lemma 8 proves nonnegativity of all entries of $D_m$ (including all higher angular branches through $(2d-m)\ell$ or $2+2(d-m)$) and strict positivity of $D_m((m-1)\ell, m\ell)$ (azimuthal) and $D_m(2,2) = 2/7$ (pure quadrupole). Lemma 9 isolates a degree-independent positive operator $C_m = G_m G_m^*$ with $s_j(C_m) = O(j^{-3})$, shows both spatial-degree changes and the compact linear-response dressing $\widehat{\mathcal R}_{r'}(mx_*) - 1$ contribute $o(j^{-3})$, and constructs a reverse-Abel/Volterra right inverse proving $s_j(C_m M_w) \ge c_w j^{-3}$, preventing cancellation by the dressed inverse $\mathcal R$ without assuming positivity of $\widehat{\mathcal R}$.
- **Exact $C^1$ / $H^s$ non-uniform-decay quantifiers & dipole distinction:** Corollary 10 chooses $0 < \eta < \min(\zeta_*/2, 1/(2s))$, $h = s(1-\eta) \ge 1-\zeta_*$, $b = \tau\varepsilon L^{-h}$, $\tau = \kappa^{-(d-1)/2}$, matching $b L^s = \tau\varepsilon M^s$ and forcing $c\tau\kappa^{d-1} \le C'_s$ (contradiction as $\kappa \to \infty$ before $L \to \infty$), ruling out uniform $\beta \ge 1$ in $C^1$ and $\beta \ge s$ in $H^s$ ($s\ge 1$) against arbitrary datum-dependent static $U_{\rm stat}$ modulo independent rigid motions, including pure quadrupoles and launches concentrating asymptotically in any prescribed degree $\ell \ge 1$. For pure dipoles ($\ell = 1$), $|l_2| = 1, k_2 \in \{-1, 0, 1\}$ blocks the first proportional transfer, and a single incoming pulse excludes strict $\beta > 1$ / $\beta > s$ while honestly leaving equality open.

### (c) Section 2 & Theorem 14 / Corollary 15 (Slow-Time VRR Transport, Non-Rigidity & Imported Premises)
- **Slow-time $\tau = \delta t$ VRR plane-normal transport (Theorem 14):** Unconfined tail control via $D_{f^c}$ gives $\|\rho\|_{5/3}^{5/3} \lesssim D_{f^c}$, $\|U_\rho\|_\HH \lesssim D_{f^c}^{5/6}$, $\|U_{g-g_b}\|_\HH \lesssim \delta^{2/3}$, $\|g_b\nabla B\|_2 \lesssim \delta^{2/3}$, and $|\dot z_c| \lesssim \delta^2$ without any support stop. Time-block freezing at $l = \delta^{-1/5}$ gives $O_S(\delta^{1/5} + \delta^{8/15}) = o(1)$. For any $L^2$ weak solution, $D^2 \mathcal V a \in L^2$ yields $b \in L^\infty_\tau L^2(K; H^1_\omega)$, enabling DiPerna–Lions mollification on constant-area charts and label-support preservation. The smoothing estimate `eq:smoothing` ($H^{-3}\sqrt{\log(2H)}$) yields the log-Lipschitz velocity gradient bound and Ogood/Gronwall uniqueness.
- **Torque obstruction, moving-axis non-rigidity & $\ge c\delta$ pure-quadrupole fitted force change (Prop 3, Sec 2.2, Cor 15):** All Poisson brackets, skew cancellations, half-turn translation bounds, uniform angle $\sqrt{3}/2 < 1$ between $Q$ and rotated zonal harmonics, Cesàro averages, divided-difference reverse Abel/Volterra $L^1$ inversion for $h_1 \ne 0$, zero first-order pure-quadrupole field, exact order-2 double bracket $\frac{4pa_2 h_1^2}{J^2}\omega_3^2\partial_{\rm az}^2 Q_2$ (with zero $Q_2$ contamination in $m = \pm 2$), and nonzero $\ell = 4$ projection ($P_4(0) = 3/8$) passed complete symbolic and numerical PDE verification.
- **Exact inventory of imported mode-exclusion & linear premises (`main.tex:110–125`):**
  1. *Occupied real-axis mode exclusion* (unproved spectral hypothesis): $(D - i\xi)b = -pDU_b$ has only $b = 0$ in $L^2(\{E < e_c\}, p^{-1}dz)$ for every $\xi \in \R\setminus\{0\}$ in every angular degree. **Used in:** Theorems 6, 11, 13, 14; Lemmas 7, 9; Corollaries 10, 15. **NOT used in:** Theorem 1, Corollary 2, Proposition 3, Section 2.2, Lemma 4, Proposition 5, Lemma 8, Proposition 12.
  2. *Provisional local manuscripts* pinned in `verify/INPUTS.sha256`:
     - `\cite{real}` (*Release 28 v2*): action-angle geometry on $\{E \le e_c\}$, compact response, static gap, centered linear group, $C^\beta$/$L^\infty$ orbital line-density bounds, degree-1 ground state identity.
     - `\cite{ten}` (*Frontier C 10B*): $C^1$ extension formulas for $P_r, (\Delta-\pi)/J$ via $P(s)$.
     - `\cite{sixteend}` (*Frontier C 16D*): real-axis implication & dipole pole removal (Prop 3), conditional causal inverse $\mathcal R$, future inverse $\mathcal R_\infty$, free sensitivity, radial period derivative sign, short-flight truncated-kernel estimate `(6.3)`, weighted packet bound (Prop 5), finite prescribed-field comparison $\tilde f$ & cubic test (Thm 10).
     - `\cite{sixteena}` (*Frontier C 16A*) & `\cite{well}` (*Frontier C 15A*): background radial/spherical comparisons.
  3. *Published references:* Pfaffelmoser `\cite{pf}` (global 3D classical solutions), Lemou–Méhats–Raphaël `\cite{lmr}` (even Antonov bound reproved self-containedly in Theorem 1).

---

## 4. Detailed Findings Catalogue (Final)

### Local Repairable Gaps (LRG: 8)
1. **LRG-1 (`jeans.tex:136–152`, Corollary 2):** Add explicit quantifier *"for all sufficiently small $\delta > 0$"* to Corollary 2 so $O(\delta)$ energy/height variations stay strictly inside the fixed stops.
2. **LRG-2 (`slices.tex:60, 124–133, 174–295`, Lemma 4):** Add the 1-sentence deduction of the constant-$C$ bound for $\partial_\vartheta Z$ without $\mathbf 1_{|k|\ge K}$ (combine `eq:high` at $K=2$ with `eq:pt` on the $\le 8$ modes $0 < |k| < 2$, giving $\log^2(2H)/H^2 \lesssim 1$ uniformly in $H \ge 1$).
3. **LRG-3 (`slices.tex:22, 136`, `rough.tex:90`, Lemma 4 & Prop 5):** Add 1 sentence justifying $P \in C^4$ and 4 bounded rotating-frame derivatives across $r = R_*$ on the enlarged band ($\rho_* \propto (e_c - U_*)_+^{7/2} \in C^{3,1/2} \implies U_*, P \in C^{5,1/2} \implies x_{\rm rot} \in C^{6,1/2}$).
4. **LRG-4 (`strongerr.tex:20, 106–113`, Lemma 7):** Explicitly state $M \lesssim T$ alongside $\varepsilon(T+M) = O(1)$ on line 20 (satisfied in both `cascade.tex` and `long.tex`), matching the $O(T)$ bound on $|\nabla_v(S(t+M)g_i)|$ in lines 107–113.
5. **LRG-5 (`strongerr.tex:11, 28–33`, Lemma 7):** Note that $\sqrt{\log(1/\rho)}$ with $\rho = CY^{2/3}$ carries $(h,\tau)$-dependence when $b = \tau\varepsilon L^{-h}$, or set $\rho = C\max(Y^{2/3}, T^{-4/3})$ to remove $(h,\tau)$-dependence entirely.
6. **LRG-6 (`moving.tex:24–29, 208–235, 302–304`, Theorem 14):** State the weak formulation of `eq:slow` inside the theorem statement (currently in proof L186–190), note $a_\epsilon \in W^{1,1}_\tau$ for the mollified chain rule, and flag at L302–304 that label-support preservation (L226) justifies applying `eq:smoothing` to $a_1 - a_2$ for arbitrary weak solutions.
7. **LRG-7 (`moving.tex:357–360`, Corollary 15 deg 1+2):** Clarify that $\operatorname{dist}_{\HH}(\mathcal V a(\tau), SO(3)\cdot V_A) \ge c\tau$ holds in ambient $\HH$ via orthogonal projection onto $(T_{V_A}(SO(3)\cdot V_A))^\perp \subset \HH$ (since $\mathcal V a(\tau)$ leaves the 5D fixed-radial-factor subspace).
8. **LRG-8 (`moving.tex:381–383`, Corollary 15 pure quadrupole):** Split the compressed proof of $v_1 \not\equiv 0$ on $(0, b_0)$ into its two steps: $v_1 \equiv 0$ on $(0, b_0) \implies C_* V_1 = 0$ on $\supp a_1 \implies \mathfrak b(V_1, V_1) = 0 \implies V_1 \equiv 0$ globally on $\R^3$, then test `eq:slowV` against $Z = \chi(r)Q_1(\hat x)$ (avoiding nonlocal $\Pi V_1$ coupling from $r > b_0$).

### Framing / Scope Findings (FS: 2)
1. **FS-1 (`general.tex:13–14`, `long.tex:195–196`, `main.tex:167–177`):** Write $P = P(t)$ (the time-dependent instantaneous Jeans calibration from a fixed calibration map of Theorem 1) explicitly, matching `STATUS.md:13`. Reading $P$ as static $P(0)$ would fail Row 5 ($\alpha = 2$), whereas $P(t)$ satisfies all 5 rows rigorously.
2. **FS-2 (`main.tex:38–39`, Abstract):** Include slow-time transport (Theorem 14 & Corollary 15) alongside decay and echoes in the Abstract's mode-exclusion sentence, matching `STATUS.md:7`, Section 1, and Section 8.

### Editorial / Style Notes (ES: 8)
- **ES-1** (`jeans.tex:66–68`): Note probability-area normalization of $Y_{\ell m}$ in $(\ell(\ell+1)-2)\int |V|^2 dr$.
- **ES-2** (`jeans.tex:195–201`): Repeat "zero exterior invariant tangent" (from L191–194) inside Proposition 3.
- **ES-3** (`slices.tex:69–72`): Clarify reference to "full-band logarithmic bounds for $\partial_\vartheta Z$" (statement gives stronger $O(1)$ bound; proof establishes $\log$ bound at L124–133).
- **ES-4** (`slices.tex:77 vs 85, 207 vs 215`): Harmonize "probability-area" vs "area-unit"; note $O(1+Ka) \le C(1+K\sqrt a)$ in circular-edge count.
- **ES-5** (`strongerr.tex:28–35, 77, 176`, `general.tex:125`): Specify unit-length subinterval summation for `\cite[(6.3)]{sixteend}`; introduce $\Psi(E,J)$ before L77; note interior vs endpoint bound on $I \ni t$ at L176.
- **ES-6** (`cascade.tex:125–128, 592`): Clarify $q'\in\mathbb Z_+$ in $J_x/\ell$ separation and "real-valued $\R$-linear functional" at L592.
- **ES-7** (`cascade.tex:751–767`): State $T=2L$ and $\|\nabla B\|_\infty \lesssim bL \ll L^{-3/2}=\rho$ in the pure-dipole remark.
- **ES-8** (`general.tex:52–65`): Clarify $\HH_\ell$-operator norm in H\"older interpolation of orbital line densities.

---

## 5. Independent Blind Python Verification Summary (Phase A)

All four scripts ran single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit directory) strictly prior to blind freeze:
1. `blind/scripts/blind_check_algebra_vrr.py` (`logs/blind_python_checks.log`): Verified Antonov ODE (`diff=0`), `eq:mixed` (`diff=0`), 6D `{L_i, L_j}`, `{Q_2, Q_1}`, `[[Q_2, Q_1], Q_1]`, zero $m=\pm 2$ contamination from `[[Q_2, Q_1], Q_2]`, `<4\omega_3^2\partial_{\rm az}^2 Q_2, Y_{4,2}> = -1024\pi/315`, exact Lane–Emden $n=7/2$ (`R_*=9.535805`, $\max g''<0$, $\min P''>0$, Antonov sup $= 0.75 < 1$, central $B_H$ & $\partial_J\Omega$), and spectral $S^2$ VRR PDE integration (pure quadrupole $\ell=4$ quadratic growth ratio `3.9999` vs `4.0000`, $L^2$ drift $<2\times 10^{-16}$, 3 negative controls $<2\times 10^{-15}$).
2. `blind/scripts/blind_check_cascade_harmonics.py` (`logs/blind_python_checks_23.log`): Verified Lemma 8 small-circle identities (`diff=0`), numerical `ec:jac` ($<10^{-12}$, odd $a < 10^{-13}$), symbolic Jacobi raising positivity, $D_m \ge 0$ & corner positivity, $P_2 P_2$ diagonal $2/7$; Lemma 9 numerical SVD ($j^3 s_j(C_0)$ plateau, $(C_2-C_0)/C_0$ decaying $44\times$ from $j=4$ to $16$, $j^3 s_j(C_0 M_w)$ bounded below); echo signs/times & dipole negative control (`0` solutions).
3. `blind/scripts/blind_check_exponents_and_controls.py` (`logs/blind_python_checks_23.log`): Exact rational-arithmetic verification of every bootstrap exponent in Lemmas 4 & 7, Corollary 10, Theorems 11, 13 (all 3 regimes), and 14.
4. `blind/scripts/blind_check_echo_sim_and_polytrope_orbits.py` (`logs/blind_python_check4.log`): Exact Lane–Emden $n=7/2$ orbit integration (`r_c(e_c) = 0.5116 R_* < R_*`, $f_c'' \in [-2.689, -0.109]$, nonzero Jacobian & $R_y$ even above $e_c$ at $r_+ = 10.25 > R_*$); time-domain $d=3$ nonlinear echo simulator ($L=120, M=15$) showing exact echo peaks at `120.00, 187.75, 391.25` (targets `120.0, 187.5, 390.0`), quiet window $>10^7\times$ smaller, exact doubling ratios `(1.0000, 2.0000, 4.0000)` on $\kappa: 2\to 4$, and zero echoes in both negative controls (`u=0` and defocusing launch).

---

## 6. Phase B Unblinded Audit & Isolated Replay Verification

- **Metadata & Rung 7 honesty check (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`):**
  - Zero Rung 7 overclaiming anywhere: every document states **"Rung 7 remains open"**, **"Independent mathematical review is pending"**, **"No diagnostic supplies a bound in a proof"**, and `milestone.json` is explicitly `unfiled: true`, `base_revision: 0`, `review: {"status": "pending"}`.
  - Verbatim Campaign Contract line 3 matches `../angle_time/notes/CONTRACT.md` across `paper/main.tex`, `STATUS.md`, and `HANDOFF.md`.
- **Isolated replay (`logs/isolated_replay.log`):**
  - Staged all 28 target files + all 86 read-only sibling input files from `verify/INPUTS.sha256` into `replay/` mirroring exact relative paths.
  - Executed `sh verify/reproduce.sh --with-inputs` inside `replay/frontier_c_nonradial_3d_echo_and_modulation/`:
    - Closed SHA-256 verification: **PASS** (27 package files in `PACKAGE.sha256`, unfiled receipt `milestone.json`, 86 sibling files in `verify/INPUTS.sha256`, verbatim contract).
    - Package diagnostics & adverse controls (`exact.py`, `numerical.py`, `echo_exact.py`, `echo_numeric.py` under `python3 -I -B -W error`): **ALL 4 PASS** byte-for-byte with empty stderr.
    - Two clean 3-pass pdfLaTeX rebuilds (`one`, `two`): **BOTH PASS** — 37 pages, stable `.aux`, **0 final warnings, 0 bad boxes, 0 missing glyphs**, byte-identical `verify/build.log` and `paper/main.pdf` (`SHA256 bcdef3dacc9890b0c74bc36e34df9c90b54a987cdf6bc793aacdf9ebf106a704`).
  - Independent 3rd clean build + direct `cmp` against read-only target `paper/main.pdf`: **`CMP_FRESH_BUILD_VS_TARGET_PDF=BYTE_IDENTICAL_OK`**.

---

## 7. Blind-vs-Unblinded Diff

- **Zero verdict changes** between frozen Phase A (`blind/BLIND_VERDICTS.md`) and final Phase B: `F: 0->0`, `SG: 0->0`, `LRG: 8->8`, `FS: 2->2`, `ES: 8->8`.
- **Unblinded corroboration of blind FS findings:**
  - `STATUS.md:13` writes $P(t)$ explicitly whereas `general.tex:13`, `long.tex:195`, and `main.tex:167–177` omit `(t)` (corroborating **FS-1**).
  - `STATUS.md:7` explicitly lists *"The decay, finite echo chains and slow evolution theorem"* as assuming mode exclusion, whereas `main.tex:38–39` Abstract omits slow evolution (corroborating **FS-2**).
- **Label count note:** Blind raw TeX scan found 49 `\label{...}` tags inside equations (including `\tag{L}\label{eq:longlaunch}`), while `verify/build.log` counts 48 `{equation.}` hyperref anchors in `main.aux` because `\tag{L}` uses an AMS custom-tag anchor rather than `equation.7.x` (normal `amsmath` behavior, no defect).
- **Diagnostic alignment:** The package's own `verify/AUDIT.md` flags many of the same technical pinch points audited blind (circular-resonance count in Lemma 4, parallel central coefficient in Prop 5, $N$-dependent partitions in Lemma 7, Volterra right inverse in Lemma 9, compact-label ordering after renormalization in Theorem 14, and pure-quadrupole $\ell=4$ separation in Corollary 15).

---

## 8. UTC Audit Timeline

| UTC Timestamp | Milestone |
|---|---|
| `2026-12-20T06:05:13Z` | Pinned START SHA-256 and stat of all 28 target files (`hashes/START_SHA256.txt`, `hashes/START_STAT.txt`) |
| `2026-12-20T06:05:13Z–06:40:06Z` | Phase A (strictly blind): read every line of all 9 `paper/*.tex` files (3,085 lines); ran 3 parallel blind adversarial subagent audits (Pillars A, B, C) and 4 single-threaded blind Python verification scripts |
| `2026-12-20T06:42:01Z` | Wrote `blind/BLIND_VERDICTS.md` and froze + SHA-256 hashed all 5 files in `blind/` (`hashes/BLIND_FREEZE_SHA256.txt`) prior to unblinding |
| `2026-12-20T06:42:01Z–06:42:50Z` | Phase B (unblinded): inspected `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, `PACKAGE.sha256`, `verify/INPUTS.sha256`, and all 4 package scripts/logs |
| `2026-12-20T06:42:50Z–06:42:59Z` | Staged isolated `replay/` (28 target + 86 sibling input files), ran `sh verify/reproduce.sh --with-inputs` (all PASS), plus 3rd clean build & direct `cmp` vs. target `paper/main.pdf` (`BYTE_IDENTICAL_OK`) |
| `2026-12-20T06:43:24Z` | Pinned END SHA-256 and stat (`hashes/END_SHA256.txt`, `hashes/END_STAT.txt`) and confirmed 100% invariance of target package and blind freeze |

---

## 9. Strict Isolation & Hash Invariance Confirmation

- **Target SHA-256 invariance:** `cmp hashes/START_SHA256.txt hashes/END_SHA256.txt` exited `0` (`TARGET_SHA256_INVARIANCE=100%_IDENTICAL` across all 28 files).
- **Target stat (size, mtime_ns, mode) invariance:** `cmp hashes/START_STAT.txt hashes/END_STAT.txt` exited `0` (`TARGET_STAT_INVARIANCE=100%_IDENTICAL` across all 28 files).
- **Blind freeze integrity:** `cmp hashes/BLIND_FREEZE_SHA256.txt hashes/BLIND_RECHECK_SHA256.txt` exited `0` (`BLIND_FREEZE_INTEGRITY=100%_IDENTICAL` across all 5 files in `blind/`).
- **Zero prohibited side effects:** Zero `git` commands executed; zero `/tmp` files written (`TMPDIR/TEMP/TMP` pinned inside audit directory, zero shell here-docs); zero registry, handoff, target, or sibling modifications.
