# Independent Blind Hostile Cross-Model Audit — Frontier C `22B` Stream A (`frontier_c_vrr_inner_layer_matching`)

- **Audit Model Family:** Gemini (independent 3rd model family auditing Codex Stream A `22B`)
- **Target Package (strictly read-only):** `recurrence/frontier_c_vrr_inner_layer_matching/`
- **Audit Workspace (all outputs confined here):** `recurrence/independent_audit_frontier_c_22b_vrr_inner_gemini_20261220/`
- **Protocol:** Strict two-phase blind-then-unblinded hostile audit; zero git commands; zero `/tmp` writes (`TMPDIR` confined to audit workspace); zero edits to target or sibling directories.
- **Overall Verdict:** **PASS — MATHEMATICALLY SOUND & FULLY REPRODUCIBLE (Rung 7 OPEN, Zero Overclaiming)**

---

## 1. Executive Summary & Explicit Severity Counts (Blind vs Final)

| Severity Category | Code | Phase A (Blind, Frozen) | Phase B (Final, Unblinded) | Delta |
|---|---|---:|---:|---:|
| Fatal error (false theorem or broken proof) | **F** | **0** | **0** | 0 |
| Serious gap (missing essential hypothesis or unproved core step) | **SG** | **0** | **0** | 0 |
| False statement (wrong constant, sign, or formula) | **FS** | **0** | **0** | 0 |
| Local rigor gap (locally fixable 1–2 sentence clarification/quantifier) | **LRG** | **15** | **15** | 0 |
| Editorial / notation reuse / minor phrasing | **ES** | **10** | **10** | 0 |

**Summary assessment:** Every one of the 12 numbered results (Propositions 1 and 9; Lemmas 3 and 7; Theorems 2, 4, 5, 6, 8, 10, and 11; Corollary 12) plus Section 1's static polarization/regularity setup, Subsection 7.3's moving-window work loop, and Section 8's scope/limits summary **survived hostile line-by-line mathematical verification and independent symbolic/numerical testing without a single fatal error, serious gap, or wrong constant/sign**. Unblinding confirmed byte-identical PDF reproducibility (`cmp` exit 0, 0 final TeX warnings/bad boxes, 23 pages, 53 unique labels), 48/48 closed package hashes, 28/28 live sibling input hash matches, 24/24 exact rational checks + 24 failing controls, 20/20 numerical checks + 20 failing controls, 3/3 negative tamper controls failing as required, and strict adherence to **Rung 7 OPEN** with zero overclaiming.

---

## 2. Full Result-by-Result Verification Table

| # | Result | Source File & Lines | Blind Verdict | Final Verdict | Independent Verification Highlights |
|---|---|---|---|---|---|
| — | Sec. 1 Setup, polarization (1.1), $C^{1,\beta}$ lifts & torque, $a_1$ (1.2) | `paper/matching.tex` L23–130 | **PASS** (LRG-1; ES-1) | **PASS** (LRG-1; ES-1) | Coercivity on $\HH_{\mathrm{even}}$, Peter–Weyl / increment-splitting $C^{1,\beta}$ lifts & torque at $0$, $a_1 = -[a_0, H_J]$ sign & $U_{a_1}=0$ verified. |
| 1 | **Proposition 1** (Stationary extension & overlap) | `paper/matching.tex` L161–211 | **PASS** (LRG-2; ES-2) | **PASS** (LRG-2; ES-2) | SymPy: canonical $\{K,B\}=0$ on $T^*S^2$ (diagonal & dense non-traceless $A$), $e\times\adj(A)e=-A(e\times Ae)$, $M-H=Q/(2K)$, $\mathcal D_n Q=(e\times\nabla_e W)\cdot\nabla_n^{S^2} H$; DOP853 `max|dK|=2.48e-13`, `max|dB|=1.08e-14`. |
| 2 | **Theorem 2** (True 3D flow phase accuracy $O(\delta^{(3+c)/2})$ through $\delta^{-(1+c)/2}$) | `paper/lift.tex` L44–71, L140–353 | **PASS** (LRG-5,6; ES-3,4,5,6) | **PASS** (LRG-5,6; ES-3,4,5,6) | $L^{6/5}$ field cost $O(h^{3/2})$, coercivity (3.6) via even static gap & Rellich compactness, exact derivative (3.7) verified term-by-term, $\sqrt{\log(2/h)}$ velocity-gradient bound, Gronwall & $c<\min(\kappa,b/3,1/4)$, support stop, uniform norm limit verified. |
| 3 | **Lemma 3** (Finite-flight remainder) | `paper/lift.tex` L73–138 | **PASS** (LRG-3,4) | **PASS** (LRG-3,4) | 3D Plummer orbits (`blind_check_4`): $|X_1+x_0|\le 1.5\times 10^{-11}$, $D\overline V=\gamma L\cdot\overline T$ (`<2.2e-10`), $DC_J=\gamma L\cdot T_C$ (`<3.3e-11`), $DG=T-\overline T+O(J)$, $|T_C+A_J\overline T|=O(\sqrt J)$ down to center $r_+\to 0$; all four bounds in (3.3) verified. |
| 4 | **Theorem 4** (Projected slow transport & flux law $\partial_\tau M+\partial_k J_K=0$) | `paper/constraint.tex` L38–169 | **PASS** (LRG-7,8; ES-4) | **PASS** (LRG-7,8; ES-4) | Weak eq (4.2), Hardy + velocity-cone tube bound, $s\mapsto -s$ parity from velocity reversal $\mathcal T$, $O(h)$ parity alternative, (4.3) flux law, and $-\frac{p}{2}\langle\mathbf 1_{W<k}\partial_\tau\operatorname{Var}_s(V)\rangle$ variance term all verified. |
| 5 | **Theorem 5** (Scalar rigidity & bare defect $-\frac{7\dot S_2}{60k}-\frac{\dot S_3}{63k^2}$) | `paper/constraint.tex` L176–286 | **PASS** | **PASS** | Exact rational $SO(3)$ moment engine for general noncommuting traceless $(A,\dot A)$ (`blind_check_1`): every coefficient exact (`-7/30`, `-1/20`, `2/63`, `-11/105`, defect `-7/(60k)` & `-1/(63k^2)`, `-13/630`, `-1/30`, `-2/63`, `-89/6300`, `-89/210`, diagnostic `6/7`, `99/35`, `-178/175`). Obstruction remark verified. |
| 6 | **Theorem 6** (Prescribed rotating tagged power $8\pi\Omega^3(1-\ell)\delta^5\int P_0 w_0\mathcal J\dd E$) | `paper/work.tex` L35–73, L173–292 | **PASS** (LRG-11,12; ES-8,9,10) | **PASS** (LRG-11,12; ES-8,9,10) | SymPy: $\mathcal J(E)=\frac{1}{2\alpha^2}(\frac{2k_c^2}{3}-\frac{8k_c a}{15}+\frac{6a^2}{35})>0$ (discriminant $-272/1575<0$). Reduced ODE (`blind_check_3`, $N=4000$): $\langle Z Z_f\rangle\to 0$, exact $\ell=1$ invariance (`inv_err=5.5e-8`), $(1-\ell)\mathcal J$ sign flip (`+0.229, 0.000, -0.231` at $\eta=0.015$). 3D Plummer orbit (`blind_check_6`): $\Delta H_{\rm lab}=\int\partial_t(\delta V^{\rm rot})\dd t=+\delta\Omega\Delta L_z$ to `6.5e-12`. |
| 7 | **Lemma 7** (Radial normal form) | `paper/work.tex` L80–171 | **PASS** (LRG-9,10) | **PASS** (LRG-9,10) | 3D Plummer (`blind_check_4`): $I=I_r+J/2$ gives $I_E=P/(2\pi)$ (`1.8e-10`), $I_J=-J\Gamma/(2\pi)$ (`3.6e-12`), $(I-I_0)/J^2\to -\Gamma/(4\pi)$. Degree count, sole degree-3 survival $-h^2\Omega L_z$, $h^7 R_2$, and (5.4) verified. |
| 8 | **Theorem 8** (Non-rigid changing-eigenvalue cycle $\frac{8\pi^2}{\mathcal T}(1-\ell)\mathcal C\delta^5$) | `paper/pulsation.tex` L37–192 | **PASS** (LRG-11,13; ES-9,10) | **PASS** (LRG-11,13; ES-9,10) | Sign chain $j'=+hr_\tau$, $\omega_0 d_0=D_1$, $\Delta z_0=-h\Delta D_1+O(h^2)$, equatorial $\langle D_1^2\rangle_\vartheta=\frac{(\alpha a\dot\beta(0))^2}{8\omega_c^4}j^2+O(j^3)$, strict positivity $\mathcal C>0$ verified. Exact Verlet ODE over $m_x\in[0.6,1.2]$ (`blind_check_3`, $N=16128$): at $h=0.050$, `ell=0,1,2` yield `+8.383e-6, +5.4e-9, -8.372e-6` vs predicted `±8.372e-6` (`0.1%`). |
| 9 | **Proposition 9** (Smooth fast contour action $\mathscr J$ through separatrix) | `paper/action.tex` L30–205 | **PASS** (LRG-14; ES-7,9) | **PASS** (LRG-14; ES-7,9) | SymPy (`blind_check_2`): (7.2) $K-c\mathscr J^2=-d/2+(13d^2/32+S_2/16)/K+O(K^{-2})$ and spheroconical identity exact. Numerics: $\mathscr J=2(J_1+J_2)$ to `6.2e-14` AT separatrix $b=a_2$; $\Phi_{\mathscr J}^{2\pi}=\mathrm{Id}$ on $T^*S^2$ (and $\Phi_{\mathscr J}^\pi(e,Y)=(-e,Y)$, hence $\mathrm{Id}$ on $T^*\mathbb{RP}^2$ at $\pi$) to `3.1e-15` across all 5 regimes including $b=a_2$ & double eigenvalues; (7.3) $\int_0^{2\pi}\partial_\tau\mathscr J\circ\Phi_{\mathscr J}^v\dd v=0$ to `~1e-14`. |
| 10 | **Theorem 10** (Angular action balance & two-integral preparation) | `paper/action.tex` L184–222 | **PASS** | **PASS** | Exact frame-mean cancellation $\frac{13}{32}\cdot\frac{2}{15}+\frac{1}{16}=\frac{7}{60}$; `blind_check_5` verifies $m/p=K-c\mathscr J^2$ annihilates Theorem 5's $K$-test, $d$-test, AND $d^2$-test identically through $O(k^{-2})$ for generic changing eigenvalues ($\dot S_2,\dot S_3\ne 0$). |
| 11 | **Theorem 11** (Strong angular transport on slow interval) | `paper/action.tex` L224–271 | **PASS** | **PASS** | Norm conservation + polarization + uniform norm limit via (7.3) verified. Reduced-flow ODE (`blind_check_2`) crossing the angular separatrix gives $\max|\mathscr J(\tau)-\mathscr J(0)| = 8.69\times 10^{-4}, 3.48\times 10^{-4}, 1.46\times 10^{-4}$ for $h=0.12, 0.05, 0.02$ (clean linear $O(h)$ across separatrix crossings while $K$ varies by $\sim 0.4$). |
| 12 | **Corollary 12** (Prescribed 3D slow cycle strong return) | `paper/action.tex` L273–358 | **PASS** (LRG-15) | **PASS** (LRG-15) | Nonaxisymmetric normal form, $(E-E_0(I))/h^2=K-V_s+o(1)$, growing launch cutoff + backward-flight localization, zero leading integrated $K$-current, and $o(\delta^3)$ radially weighted work verified. |
| — | Subsec. 7.3 Moving energy window (7.7) & explicit loop | `paper/action.tex` L359–395 | **PASS** | **PASS** | Exact $-4\pi^2$ prefactor/sign; SymPy verifies $\int_0^1(z^2-1/3)^3\dd z=16/945$ and inner integral $-2\pi b\langle v_2^2\rangle_s(16/945)$ giving net sign $\operatorname{sgn}(b)$. |
| — | Sec. 8 Persistence and limits | `paper/work.tex` L325–395 | **PASS** | **PASS** | Summary table, 20B/21A comparisons, and explicit openness of Rung 7 verified with zero overclaiming. |

---

## 3. Targeted Adversarial Stress-Tests & Blind Python Verification Suite

All six blind Python scripts were written from scratch during Phase A (reading only `paper/*.tex`), executed single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`), and frozen prior to unblinding:

1. **[blind_check_1_frozen_and_rigidity.py](scripts/blind_check_1_frozen_and_rigidity.py)** ([log](logs/blind_check_1.log)) — **Targets (a) & (b):**
   - Verified canonical Poisson bracket $\{K, B\} = 0$ on $T^*S^2$ symbolically in SymPy for both general symbolic diagonal $A$ and dense non-traceless symmetric $A$, plus $e\times\adj(A)e = -A(e\times Ae)$, $M-H=Q/(2K)$, $\mathcal D_n Q=(e\times\nabla_e W)\cdot\nabla_n^{S^2} H$, and numerical DOP853 conservation `max|dK| = 2.48e-13`, `max|dB| = 1.08e-14`.
   - Built an independent exact-rational $SO(3)$ moment engine (conditional $S^1$ Wick pairings + exact $S^2$ moments) and verified every single rational constant in Theorem 5 for general noncommuting traceless symmetric $(A, \dot A)$: bare defect $-\frac{7\dot S_2}{60k} - \frac{\dot S_3}{63k^2}$, $d$-test $k^{-1}$ coeff $-\frac{13\dot S_3}{630}$, $\partial_k F_0$ factor $-\frac{\dot S_2}{30} - \frac{2\dot S_3}{63k}$, $k^{-2}$ coeff $-\frac{89}{6300} S_2\dot S_2$ (which holds identically even before setting $\dot S_3 = 0$), forced limit $k^2\partial_k F_0 \to -\frac{89}{210} S_2$, and diagnostic $A=\dot A=\operatorname{diag}(-1,-1,2)$ (`<a_n Q W>=6/7`, `<Q^2>=99/35`, `lhs=-178/175`, `S_2\dot S_2=72`).
2. **[blind_check_2_action_and_separatrix.py](scripts/blind_check_2_action_and_separatrix.py)** ([log](logs/blind_check_2.log)) — **Target (c) & Subsec. 7.3:**
   - Verified Laurent series (7.2) symbolically up to $O(K^{-2})$ (`K - c J_scr^2 = -d/2 + (13 d^2/32 + S_2/16)/K + (-S_2 d/16 - S_3/48 - 45 d^3/64)/K^2 + O(K^{-3})`) and the spheroconical resolvent identity.
   - Verified contour $\mathscr J = 2(J_1 + J_2)$ to `1.5e-13` (below separatrix), `6.2e-14` (**right on the separatrix** $b = a_2$), and `3.1e-14` (above separatrix).
   - Verified exact Hamiltonian vector field of $C = c B$ symbolically and integrated $\Phi_{\mathscr J}^v$ over $[0, \pi]$ and $[0, 2\pi]$ across all 5 regimes (below sep, AT separatrix $b=a_2$, above sep, double eigenvalue $a_1=a_2<a_3$, double eigenvalue $a_1<a_2=a_3$): $|\Phi_{\mathscr J}^{2\pi}(e,Y) - (e,Y)| \le 3.6\times 10^{-15}$ and $|\Phi_{\mathscr J}^{\pi}(e,Y) - (-e,Y)| \le 6.6\times 10^{-15}$ in every regime.
   - Verified Eq. (7.3) $\int_0^{2\pi} \partial_\tau \mathscr J \circ \Phi_{\mathscr J}^v \dd v = 0$ to `~1e-14` for generic non-diagonal changing-eigenvalue $\dot A$ across all 5 regimes.
   - Simulated Theorem 11's reduced slow flow across actual angular separatrix crossings: $\max|\mathscr J(\tau)-\mathscr J(0)| = 8.69\times 10^{-4}, 3.48\times 10^{-4}, 1.46\times 10^{-4}$ for $h = 0.12, 0.05, 0.02$ (linear $O(h)$!) while $K$ varied by $\sim 0.4$.
   - Verified Subsection 7.3's $\int_0^1 (z^2 - 1/3)^3 \dd z = 16/945$ and moving-window loop integral $-2\pi b \langle v_2^2\rangle_s (16/945)$.
3. **[blind_check_3_work_and_pulsation.py](scripts/blind_check_3_work_and_pulsation.py)** ([log](logs/blind_check_3.log)) — **Target (d):**
   - Verified Theorem 6's $\mathcal J(E)$ symbolically (`discriminant = -272/1575 < 0`), dephasing $\langle Z Z_f\rangle \to 0$ (`+0.0886 -> +0.0443 -> +0.0315`), exact $\ell=1$ invariance (`inv_err < 6e-8`), and $(1-\ell)\mathcal J$ sign flip (`+0.229, 0.000, -0.231` at $\eta=0.015$ vs asymptotic $\pm 0.261$).
   - Verified Theorem 8's equatorial expansion $\langle D_1^2\rangle_\vartheta = \frac{(\alpha a\dot\beta(0))^2}{8\omega_c^4} j^2 + O(j^3)$, full sign chain, and symplectic Verlet ODE ensemble over $m_x \in [0.6, 1.2]$ ($N = 16128$): `h=0.050` yields `(+8.383e-6, +5.4e-9, -8.372e-6)` vs predicted `±8.372e-6` (`0.1%` match, confirming `+`, `0`, `-` signs for $\ell = 0, 1, 2$ with identical leading data, and highlighting why $m_x$-integration is essential for dephasing!).
4. **[blind_check_4_3d_polytrope_and_normal_form.py](scripts/blind_check_4_3d_polytrope_and_normal_form.py)** ([log](logs/blind_check_4.log)) — **Lemmas 3 & 7 in 3D Plummer Potential:**
   - Verified $I = I_r + J/2$ satisfies $I_E = P/(2\pi)$ (`1.8e-10`), $I_J = -J\Gamma/(2\pi)$ (`3.6e-12`), and $(I(E,J)-I(E,0))/J^2 \to -\Gamma/(4\pi)$.
   - Verified Lemma 3 finite-flight identities on generic 3D orbits: $|X_1 + x_0| \le 1.5\times 10^{-11}$, $|D\overline V - \gamma L\cdot\overline T| \le 2.2\times 10^{-10}$, $|DC_J - \gamma L\cdot T_C| \le 3.3\times 10^{-11}$, $DG = T - \overline T + O(J)$, and $|T_C + A_J\overline T| = O(\sqrt J)$ down to the center $r_+ \to 0$.
5. **[blind_check_5_deep_crosschecks.py](scripts/blind_check_5_deep_crosschecks.py)** ([log](logs/blind_check_5.log)) — **Cross-Check of Theorem 5 vs Theorem 10:**
   - Verified symbolically that $m/p = K - c\mathscr J^2$ expanded through $O(k^{-2})$ annihilates Theorem 5's $K$-test, $d$-test, AND $d^2$-test **identically** at orders $k^0, k^{-1}, k^{-2}$ for generic noncommuting traceless $(A, \dot A)$ with $\dot S_2 \ne 0, \dot S_3 \ne 0$.
6. **[blind_check_6_3d_physical_work.py](scripts/blind_check_6_3d_physical_work.py)** ([log](logs/blind_check_6.log)) — **3D Physical Rotating Jacobi & Work Identity:**
   - Integrated an actual 3D Plummer orbit in $E + \delta V^{\rm rot}(\delta t, x)$ over $T_\delta = \pi/(\Omega\delta)$ and verified $\Delta H_{\rm lab} = \int_0^{T_\delta} \partial_t(\delta V^{\rm rot})\dd t = +\delta\Omega\Delta L_z$ to `6.5e-12`.

---

## 4. Complete Itemized Catalog of Local Rigor Gaps (LRG: 15) & Editorial Notes (ES: 10)

Every LRG below is minor and locally fixable in 1–2 sentences without altering any theorem statement or proof architecture:

1. **LRG-1 (`paper/matching.tex` L79–82):** Coercivity and uniqueness of $(V,Z)_\HH - \int p(1-\Pi)V(1-\Pi)Z\dd z$ hold on $\HH_{\mathrm{even}}$ (not unrestricted $\HH$, where $\operatorname{span}\{\nabla U_*\} \subset \HH_{\mathrm{odd}}$ lies in the kernel); explicitly restrict $V, Z \in \HH_{\mathrm{even}}$ (matching L44).
2. **LRG-2 (`paper/matching.tex` L186–187):** $\mathcal D_n Q = (e\times\nabla_e W)\cdot\nabla_n H$ requires $\nabla_n$ to denote the spherical (tangential) gradient on $S^2$ ($-An + a_n n$), not the ambient Euclidean gradient ($-An$).
3. **LRG-3 (`paper/lift.tex` L40, L123–133):** Choosing $K_0$ uniformly large for $0<h<1/2$ specifically requires $K_0 > 1 + \sup|\overline V| + \sup(\gamma |G|^2)$ so $K_h \ge K_0 \implies |Y_c| \sim |Y| \ge c > 0$.
4. **LRG-4 (`paper/lift.tex` L78–88, L133–137):** $|M_h - H_J| \le C\min(1, h^2/J^2)$ holds for $J>0$ a.e.; the large-$J/h$ expansion has a nonzero $O(h^2/J)$ piece absorbed into $C_2$ and $O(h^2/J^2)$ via $J \le J_{\max}$ on the compact band; $|\nabla_z C_2| \le C J^{-3}$ is used at L168 without explicit statement in Lemma 3.
5. **LRG-5 (`paper/lift.tex` L151–282):** Implicit "for $h$ sufficiently small" quantifiers in Subsections 3.2–3.3 (`\|Z_h\|_{C^1} \le h^{-1/4}`, mollification buffer, $\supp k_h \subset \{\zeta \equiv 1\}$, contradiction proof of (3.6)).
6. **LRG-6 (`paper/lift.tex` L280–281):** Preservation of inversion-evenness along the classical VP flow (making $d_0$ inversion-even and $U_{d_0}$ even for the even static gap) is used implicitly.
7. **LRG-7 (`paper/constraint.tex` L13–15 vs L33):** Theorem 4 implicitly requires $V \in L^2_\tau \HH$ globally to form $\|V_g - V\|_{L^2_\tau \HH}$.
8. **LRG-8 (`paper/constraint.tex` L114–121):** In the $O(h)$ alternative of Theorem 4, $m$ must be pulled back via the exact $h$-dependent radial chart $\Phi_h$ so physical velocity reversal $\mathcal T$ acts strictly as $(s, Y) \mapsto (-s, -Y)$.
9. **LRG-9 (`paper/work.tex` L119–121 vs L170–171):** Lemma 7's degree-counting bracket count relies on $\{s, L\}=0$ and $\{s, e\}=O(1)$, which are stated later at L170–171.
10. **LRG-10 (`paper/work.tex` L130–132, L148–153):** Smooth cutoffs in Lemma 7 should be chosen as functions of $(I, |L|^2)$ so they preserve azimuthal order $0$ as well as inversion.
11. **LRG-11 (`paper/work.tex` L164–165; `paper/pulsation.tex` L71–75):** Tube-invariance stopping time should stop simultaneously at the $E_0(I)$ band boundary (excluded by $\Delta I = O(h^5)$) and the large $R$-tube boundary.
12. **LRG-12 (`paper/work.tex` L214–233):** In Subsection 5.2 for the true flow, zero-divisor and critical sets in $(I, I_\theta, m_x)$ have null 3D measure by joint continuity + Fubini in $I$ (left implicit in "works smoothly with $I$ as parameter").
13. **LRG-13 (`paper/pulsation.tex` L21–22, L37–40, L145, L179):** Quantifier on "small" $j_+ > 0$ depending on the parameter domain and $\beta$ (needed for both $\partial_{m_x}\int\omega_\tau\dd\tau > 0$ and $\partial_j(\langle D_1^2\rangle_\vartheta/\omega_0) > 0$).
14. **LRG-14 (`paper/action.tex` L197–201):** Terse variation-of-constants proof of (7.3) omits the one-line Duhamel identity $\partial_v((\partial_\tau(g\circ\Phi_\tau^v))\circ\Phi_\tau^{-v}) = \{g, (\partial_\tau\mathscr J)\circ\Phi_\tau^{-v}\}$.
15. **LRG-15 (`paper/action.tex` L342–356):** Corollary 12 omits the one-sentence bridge noting that once $R(h)$ exceeds the backward-flight tube of $T_{\rm obs}$, the growing-cutoff launch coincides identically with the fixed-cutoff launch on all trajectories arriving in $T_{\rm obs}$.

**Editorial / Notation Notes (ES: 10):**
1. `matching.tex` L31: $a_* > 0$ implicit.
2. `matching.tex` L189–191: $\delta Q/(\alpha J^2)$ is the correction in $M = m/p$ (carries factor $p$ in $g$).
3. `lift.tex` L169 vs L199: parameter $r$ reused with two values in Subsection 3.2.
4. `lift.tex` L44 vs `constraint.tex` L51 & L132: local symbol reuse of $M$ and $M_h$ across sections.
5. `lift.tex` L51–53: $f(0) \ge 0$ implicit in Theorem 2 statement.
6. `lift.tex` L253: $0 < \kappa < 1/3$ has harmless extra margin ($< 1/2$ works).
7. `action.tex` L160–162: elliptical phrasing "Existence of such a level is automatic here..." (means lying above the equatorial value is automatic on high levels $\widetilde K > |a|$).
8. `work.tex` L34–35: implicit extension of $f_{\rm tag}(0)$ by zero outside the chart of Lemma 7.
9. Visual proximity of $J, \mathcal J, \mathscr J, J_1, J_2, J_K, j$.
10. Local reuse of $B / \mathcal B_h / B_h$ and $\Phi / \Phi^t / \Phi_{\mathscr J}^v$ across sections.

---

## 5. Phase B Unblinded Audit & Isolated Replay Verification

After freezing `blind/BLIND_VERDICTS.md` (`2026-12-20T16:34:09Z`), we unblinded `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, `PACKAGE.sha256`, `verify/INPUTS.sha256`, `verify/reproduce.sh`, `verify/replay.py`, `verify/build.log`, and `diagnostics/{exact,numerical}.{py,log}`.

### Reproducibility & Integrity Results ([replay_full.log](logs/replay_full.log), [pdf_cmp_and_neg.log](logs/pdf_cmp_and_neg.log))

- **Live sibling input cross-check:** **28/28** files pinned in `verify/INPUTS.sha256` match the live read-only sibling files in `recurrence/` and `angle_time/notes/CONTRACT.md` byte-for-byte (`MATCH_LIVE` 28/28).
- **Isolated `sh verify/reproduce.sh --with-inputs`:** Exited **`0`**:
  - `PASS 22B A | 48 closed files, 28 pinned inputs, 19 receipt hashes, contract and clauses` (verified both pre- and post-build)
  - `PASS exact | 24 rational comparisons, 24 failing controls` (byte-identical to `diagnostics/exact.log`)
  - `PASS numerical | 20 independent comparisons, 20 failing controls` (byte-identical to `diagnostics/numerical.log`)
  - `PASS fresh build first` & `PASS fresh build second`: `pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026)`, `Final warnings 0. Bad boxes 0. 23 pages rendered. 53 unique labels.`
  - `SHA256 6834d71616216cc053bbbb5e9088b13e257767697c54a8c08073eb98f7fdbbf3  paper/main.pdf`
- **Independent 3-pass `pdflatex` + explicit `cmp`:**
  - `cmp -s replay_pdf_cmp/main.pdf target/paper/main.pdf` exited **`0`** (**byte-identical**, `460184 bytes`).
  - Final `.log` grep for warnings / overfull / underfull / undefined refs / missing chars / multiply defined labels: **`0` lines**.
- **Negative tamper controls (all 3 rejected with `rc=1`):**
  - Unlisted file added → `FAIL | unlisted file UNLISTED.txt`
  - 1-byte tamper in `verify/inputs/angle_time/notes/CONTRACT.md` → `FAIL | package bytes verify/inputs/angle_time/notes/CONTRACT.md`
  - 1-byte tamper in `diagnostics/exact.log` → `FAIL | package bytes diagnostics/exact.log`
- **Zero Rung 7 overclaiming:** `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, and `paper/work.tex` Section 8 all explicitly state **Rung 7 OPEN**, preserve Contract line 3 verbatim, assess all 7 clauses accurately, mark `unfiled: true`, `base_revision: 0`, `review: {"status": "pending"}`, and strictly separate autonomous comparisons (`t <= delta^{-(1+c)/2}`), conditional slow-clock projections, and prescribed-field tagged power laws.

---

## 6. Blind-vs-Unblinded Diff

- **Severity count diff:** **0 changes** across all five categories (`F: 0->0`, `SG: 0->0`, `FS: 0->0`, `LRG: 15->15`, `ES: 10->10`).
- **Diagnostic independence:** Codex's `diagnostics/exact.py` uses quaternion $S^3$ polynomial moments (24 checks + 24 controls), whereas our blind suite independently used canonical $T^*S^2$ SymPy Poisson brackets, an $S^1$-Wick/$S^2$ rational moment engine, full Hamiltonian flow integration of $\Phi_{\mathscr J}^v$ through $b=a_2$, separatrix-crossing Theorem 11 ODEs, 16,128-orbit Theorem 8 Verlet ensembles, and 3D Plummer orbit checks for Lemmas 3 & 7 and Theorem 6. All overlapping quantities match identically.
- **Metadata alignment:** Zero contradictions found between `paper/*.tex` and `STATUS.md`, `HANDOFF.md`, `milestone.json`, or `verify/AUDIT.md`.

---

## 7. UTC Audit Timeline & Cryptographic Hash/Stat Invariance Proof

### UTC Timeline ([logs/timeline_utc.txt](logs/timeline_utc.txt))

| UTC Timestamp | Milestone |
|---|---|
| `2026-12-20T15:55:58Z` | `START_PIN` — Pinned SHA-256 and `stat` (mode, size, mtime, path) of all 49 files in target |
| `2026-12-20T16:34:09Z` | `BLIND_FREEZE` — Froze `blind/BLIND_VERDICTS.md` + 6 blind scripts + 6 blind logs (`hashes/BLIND_FREEZE_SHA256.txt`) |
| `2026-12-20T16:34:18Z` | `UNBLIND_START` — Began reading non-TeX files (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `diagnostics/*`, `verify/*`) |
| `2026-12-20T16:34:47Z` | `REPLAY_START` — Copied target into isolated `replay/` and began live sibling check + `reproduce.sh --with-inputs` |
| `2026-12-20T16:34:54Z` | `REPLAY_DONE rc=0` — Full isolated replay passed |
| `2026-12-20T16:35:11Z` | `PDF_CMP_AND_NEG_DONE` — Independent 3-pass `pdflatex` + `cmp` byte-identical (`0` warnings) & 3/3 negative tamper controls passed |
| `2026-12-20T16:35:27Z` | `END_PIN` — Re-pinned SHA-256 and `stat` of all 49 files in target and verified 100% identity |

### Cryptographic Invariance Proof

- **Blind Freeze Anchor (`hashes/BLIND_FREEZE_SHA256.txt`):**
  - `a93bd8246ca09ba96314bf9cf64d465ad8470a00e1b34120c75add3cdeeca4f0  blind/BLIND_VERDICTS.md`
- **Target Package Invariance (`START` vs `END`, all 49 files under `recurrence/frontier_c_vrr_inner_layer_matching/`):**
  - `hashes/START_SHA256.txt` SHA-256 = `31a44786892cf7dd22eb20d554c944d56a85d758f132fea480fdea9b2c960cb4`
  - `hashes/END_SHA256.txt`   SHA-256 = `31a44786892cf7dd22eb20d554c944d56a85d758f132fea480fdea9b2c960cb4`
  - `cmp -s hashes/START_SHA256.txt hashes/END_SHA256.txt` → **`0` (100% IDENTICAL)**
  - `hashes/START_STAT.txt`   SHA-256 = `0b0e477df5e19596cb88f2aad439f57683dbebf6220af1466d8fec9774d61705`
  - `hashes/END_STAT.txt`     SHA-256 = `0b0e477df5e19596cb88f2aad439f57683dbebf6220af1466d8fec9774d61705`
  - `cmp -s hashes/START_STAT.txt hashes/END_STAT.txt` → **`0` (100% IDENTICAL — mode, size, mtime, path)**
