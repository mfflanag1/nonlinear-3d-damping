# INDEPENDENT BLIND HOSTILE CROSS-MODEL AUDIT REPORT
## Frontier C · 15D — Two flight times and stationary selection at index $k = 2$

- **Target Package (STRICTLY READ-ONLY):** `/Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_k2_surface_kernel_test/`
- **Audit Output Directory:** `/Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_15d_k2_surface_gemini_20261219/`
- **Independent Auditor Model Family:** 3rd independent model family (Gemini, blind hostile audit of Codex-authored package)
- **Audit Date (UTC):** 2026-12-20 (`01:41:43Z` – `02:23Z`)
- **Overall Mathematical Verdict:** **PASS WITH MINOR LOCAL REVISIONS (0 Fatal, 0 Serious Gaps, 1 Local Repairable Gap, 2 Formal/Technical Slips, 5 Editorial Notes)**
- **Package / Replay / Scope Verdict:** **PASS** (21/21 `PACKAGE.sha256` OK, 10/10 `INPUTS.sha256` OK, isolated `sh verify/reproduce.sh --with-inputs` EXIT 0, 0 final TeX warnings, `cmp` byte-identical 31-page PDF, zero stray scratch files, zero Rung 7 overclaiming, 22/22 START vs END SHA-256 and `stat` 100% identical).

---

## 1. Executive Summary & Explicit Severity Counts

Every single line of all 7 LaTeX source modules (`main.tex`, `trace.tex`, `static.tex`, `oriented.tex`, `coupling.tex`, `sphericalmean.tex`, `selection.tex`; 2,460 lines total), all **17 numbered results** (plus Remark 18), and all **34 labeled equations** were audited strictly blind in Phase A prior to opening any metadata, handoff, self-audit, or verification script. Independent single-threaded Python (`sympy`/`mpmath`/`numpy`) scripts independently integrated the continued inward $k=2$ Lane–Emden ODE through the blowup to the second simple zero, confirmed $C_- > 9/50 > C_+$ and the growing imaginary-ray minima, numerically verified the two-circuit $Q^5$ residues (with $k=3/2, 5/2$ zero-residue negative controls), integrated the complex return-map ODE to verify the degree-5 commutator in $x = D^{-5/9}$ and the exact return-variation identity, verified the oriented $(T, B)$ leading term and $|j|^{2/11}$ scaling, and checked the nonlinear coupling, spherical-mean virtual measure, Corollary 16 launch-gap, and half-line selection identities (with odd-order negative control).

### Final Severity Counts (`F / SG / LRG / FS / ES`)

| Code | Category | Count | Summary |
| --- | --- | ---: | --- |
| **F** | Fatal Error | **0** | None. All 17 numbered results hold as stated. |
| **SG** | Serious Gap | **0** | None. All core analytic continuations, signed radial barriers, commutator distortion bounds, uniform path clearances, variational uniqueness, oriented separation, scattering estimates, and half-line moment arguments are mathematically sound. |
| **LRG** | Local / Repairable Gap | **1** | **LRG-1** (Corollary 16, `paper/sphericalmean.tex:234-243`): See §2. |
| **FS** | Formal / Technical Slip | **2** | **FS-1** (Theorem 12, `paper/coupling.tex:137-140`, eq. `(5.3)`); **FS-2** (Theorem 13, `paper/coupling.tex:239-250`): See §2. |
| **ES** | Editorial / Expositional Note | **5** | **ES-1** (Lemma 6, `static.tex:72`), **ES-2** (Lemma 9, `static.tex:347-349`), **ES-3** (Theorem 10, `oriented.tex:79-82, 203-204`), **ES-4** (Theorem 1 & Proposition 4, `trace.tex:348-364, 501-529`), **ES-5** (Theorem 17, `selection.tex:208-216`): See §2. |

*(All 8 findings above were recorded identically in the pre-unblinding frozen file `blind/BLIND_VERDICTS.md`, SHA-256 `75c4a5910dd45878b26db551994e590526e85b2b2df756c138722f5e7cf6146d`.)*

---

## 2. Detailed Findings (`LRG / FS / ES`)

### Local / Repairable Gap (`LRG = 1`)
- **LRG-1 — Corollary 16 (`paper/sphericalmean.tex`, lines 234–243):**
  - *Issue:* The proof writes *"The core reading against the star vanishes there. Although the interval shrinks, each time-smoothed reading with compact frequency support continues analytically from it to any fixed compact interior interval for sufficiently small $h$... Undo smoothing by an approximate identity. Thus on the fixed interval the crossing spatial reading still agrees with the star, hence so does the noncrossing spatial density by Poisson's equation."* Because the solution $f(t)$ is given only on the half-line $t \ge 0$ and a bandlimited Schwartz kernel cannot have compact time support (Paley–Wiener), applying compact-frequency-support time smoothing directly to $f(t)$ on $t \ge 0$ incurs a nonzero $t < 0$ boundary error. Furthermore, because Corollary 16 is a three-dimensional (nonspherical) statement feeding into Theorem 15, the continuation must be applied to the **oriented** (spherical-polynomial-weighted) core reading `(4.1)` for every spherical polynomial $P$, not just the spherical radial mass density.
  - *Why local & trivially repairable (zero impact on validity):* Passing first to any whole-line late limit $f^\infty(t)$ ($t \in \mathbb R$) from Theorem 13 / Corollary 14 (which has $F^\infty \equiv F_*$ on $|x| \le b$, the exact same stationary limiting noncrossing population on $\mathcal D$ supported in $\ell \ge L' h$ for $f^\infty - f_*$, and vanishes in its oriented crossing reading against $f_*$ identically on $\mathbb R \times I_h$), bandlimited Schwartz smoothing has zero boundary tail, continues analytically in $r$ from $I_h$ to the pre-fixed compact interval $I \subset (0, R)$ for each fixed small $h$, and recovers equality of the 3D spatial density of the limiting noncrossing population with $f_* \mathbf{1}_{\mathcal D}$ on $I$. Choosing $I$ before $h$ avoids any circularity with Theorem 15's threshold $d_0(I)$. A 2-sentence clarification fully closes this compression.

### Formal / Technical Slips (`FS = 2`)
- **FS-1 — Theorem 12 (`paper/coupling.tex`, lines 137–140, eq. `(5.3)` / `eq:cup-out`):**
  - The statement writes *"for some fixed $C_2$ depending on $C_1$"*, whereas the multiplicative constant $C$ in `(5.3)` also depends on $C_1$ (the proof at line 174 uses velocities $O_{C_1}(\sqrt d)$, yielding $A = C(C_1) H_g d^{3/2}$, and $\int_S^t (t-s)\,ds \le \frac12 C_1^2 d$). Every downstream application fixes $C_1$ first, so no proof step fails, but the statement should read *"for fixed $C, C_2$ depending on $C_1$"*.
- **FS-2 — Theorem 13 (`paper/coupling.tex`, lines 239–250):**
  - The theorem defines $\mathcal D = \{E_* < E_c,\ \gamma > 0\}$ and claims free mixing on the connected regular domain without repeating *"for sufficiently small $d$"* in the theorem statement (unlike Theorem 12, Corollary 14, Theorem 15, and Theorem 17). Small $d$ ($b > r_{\rm circ}^{\max}$) is genuinely needed so that $\mathcal D \subset \{|x| < b\}$ and the regular $(e,\ell)$ region is connected; the theorem relies implicitly on Section 1's global standing declaration (`paper/main.tex:44`). Repeating *"for small $d$"* in Theorem 13's statement makes it self-contained.

### Editorial / Expositional Notes (`ES = 5`)
- **ES-1 — Lemma 6 (`paper/static.tex:72`):** *"the common first three coefficients"* refers to the three subleading coefficients $A, B, D$ of $P_\eta^0(s) = 1 + \eta A s^5 + B s^{10} + \eta D s^{15}$ (four terms including the leading $1$).
- **ES-2 — Lemma 9 (`paper/static.tex:347-349`):** *"The left side evaluates a nonzero polynomial at arguments whose modulus tends to infinity, a contradiction."* When $L_m(X, T) = c_0 X^m$ ($c_0 \ne 0$), $T \mapsto L_m(\epsilon, T) = c_0 \epsilon^m$ is a nonzero *constant* polynomial rather than diverging; it still contradicts $o(1)$ because $\epsilon > 0$ and $L_m$ is homogeneous and nonzero.
- **ES-3 — Theorem 10 (`paper/oriented.tex:79-82, 203-204`):** A half-sentence noting that $\sqrt{C_*} e^{-2t/5} W$ is single-valued and nonvanishing along all trimmed return paths clarifies immediately why the $\sqrt Y$ sign is common across all returns $n$; at line 203, noting that $\{j \ne 0, \ell > 0\}$ is disjoint from $\{j=0\} \cup \{\ell=0\}$ (both mapping to $\mathbf 1$) is slightly sharper than mentioning only $\{j=0\}$.
- **ES-4 — Theorem 1 & Proposition 4 (`paper/trace.tex:348-364, 501-529`):** Standard implicit steps that hold rigorously when spelled out: working on an enlarged compact band $K' \supset\supset \operatorname{supp}\widehat\psi$ (or using the cutoff factor $\widehat\psi$ in $T_\sigma$); measurable selector $c_\sigma(y) = \int_0^1 G_\sigma(t,y)\,dt$ + Fubini for joint a.e. time-independence; choosing $C_1$ to bound backward as well as forward exterior transit times; noting that pre-departure core containment $\operatorname{supp} f(t_k - \eta) \subset \{E_* \le E_c\}$ ensures $y \in \mathcal Y$ even though $E_*$ is not conserved for $r > b$.
- **ES-5 — Theorem 17 (`paper/selection.tex:208-216`):** Connecting the closed subdisk $B_0$ inside the upper half-disk to the basepoint $r_0$ of the circuit $\Gamma$ uses homotopy inside the initial holomorphy disk about $r_0$ before chaining three-circles disks along $\Gamma$.

---

## 3. Complete 17/17 Result-by-Result Verdict Table

| # | Result & Label (Compiled Page) | Source File | Blind Verdict | Final Verdict | Independent Verification Summary |
| --- | --- | --- | --- | --- | --- |
| 1 | **Theorem 1** (`th:trace-dyn`, p. 2) — Separation at nonzero temporal frequencies | `trace.tex` | PASS (ES-4) | **PASS** (ES-4) | Schwartz smoothing, horizontal-strip $L^1$ bounds via 2 IBPs, exact Fourier shift sign $e^{-\sigma\lambda P_j}$, $C^2$ box approximation `(2.9)`, leg/label localization, measurable initial $\tau_y$ handling verified. |
| 2 | **Lemma 2** (`lem:t-blow`, p. 3) — Passage through a real blowup | `trace.tex` | PASS | **PASS** | Exact rational verification of `eq:t-u`, `eq:t-w`, `eq:t-coeff` ($A=24/65, B=88/325, D=32/169$, zero $s^{18}, s^{19}$ forcing), exact $w_-$ zero-discriminant subsolution, exact $w_+$ small-$u$ series $\frac{16}{25}u^2 + \frac{6}{5}u^{9/2} - \frac{27}{400}u^7 < U_{\rm sup}$, exact pairs $(d_\pm, g_\pm)$ and cross-multiplications (ratios $1.1882$, $1.0156$), Sturm root-free check on $[0,1]$, boundary matching at $u=1$, and bootstrap near $u=0$. Independently integrated $k=2$ Lane–Emden ODE ($c=1, Y(0)=1$, 35-digit mpmath): $R = 9.535805344245$, $r_p = 1.047771741196$, $r_2 = 0.055141257042$ ($Y'(r_2)=+40.3522>0$), $C_- = 0.35477193 > 9/50 = 0.18 > C_+ = 0.13387547$. |
| 3 | **Lemma 3** (`lem:t-period`, p. 5) — Flight periods | `trace.tex` | PASS | **PASS** | Winding number 2 of $D_y$ on $|w|=\sqrt{\rho_j}$, speed restoration, connecting-path cancellation, zero residue for $m<5$, exact $m=5$ residue $-7\kappa_j/(64 a_j^3)$ confirmed symbolically and by 70-digit complex contour integration at $r_1=R$ (ratio `0.9999998`) and $r_2$ (ratio `1.00000065`). Negative controls at $k=3/2$ ($p=3$) and $k=5/2$ ($p=4$) give $<10^{-30}$. Real-analytic chart $(P_1^{1/5}, P_2^{1/5})$ verified. |
| 4 | **Proposition 4** (`prop:t-limit`, p. 7) — Stationarity of each late limit | `trace.tex` | PASS (ES-4) | **PASS** (ES-4) | Simultaneous rotation averaging, Lipschitz radial force bounds, weak-star compactness + flow transport, noncrossing orbital mean via $T(u,z)$ and $T_z>0$, flux measure $4\pi^2 dt\,de\,d\ell$, inner-turn equality $G_+=G_-$, Lipschitz flux change of variables, and outer-flight contraction $B \le C H d^{5/2} B$ verified. |
| 5 | **Theorem 5** (`th:static`, p. 9) — Static injectivity | `static.tex` | PASS | **PASS** | Acyclic parameter selection, trimmed paths keeping $|W|\ge 1$ and uniform bound on $|1/Y|+|1/(r^2 Y)|$ across all words, continuation through blowups in $s$, distinct converging germs at $W=1$, interior accumulation point in the holomorphy disk of $z\mapsto \mathcal F(z, z/r^2)$, vanishing mixed moments $\implies \mu=0$, and trivial returned kernel verified. |
| 6 | **Lemma 6** (`lem:s-min`, p. 9) — Large minima on the imaginary ray | `static.tex` | PASS (ES-1) | **PASS** (ES-1) | Blowup sign flip, barrier comparison to $m_1>0$, exact exponential difference formula for $C_\eta(m)-C_\eta(m')$, continuity/strict decrease of $C_\pm$, and increasing gap $C_-(m)-C_+(m)$ verified analytically and by 35-digit mpmath integration ($m_1=0.7366 < m_2=1.2175 < m_3=1.6142 < m_4=1.9746 < m_5=2.3134$; gaps $1.224 < 4.202 < 9.470 < 17.459 < 28.563$). |
| 7 | **Lemma 7** (`lem:s-hol`, p. 10) — Two noncommuting returns | `static.tex` | PASS | **PASS** | Exact symbolic check of `(3.2)`, $H_1, H_2, dH_3$, IBP cancellation ($A=2B/9$), $4aB^2/27 = 192a^3/169$, $(1+5BJ_\gamma x/18)^{18/5}$ match through $x^3$, rotation $w\mapsto e^{2\pi i/9}w \implies x\mapsto\zeta x$ ($\zeta=e^{4\pi i/9}$), and degree-5 commutator $2\beta\delta(\zeta-\zeta^3)x^5$ verified symbolically and by Richardson-extrapolated 30-digit ODE integration on two adjacent-root loops (exact $O(|x|)$ convergence to $1.000$ across $|x|=10^{-2}, 3\times 10^{-3}, 10^{-3}$). |
| 8 | **Lemma 8** (`lem:s-comm`, p. 11) — Uniform control of iterated commutators | `static.tex` | PASS | **PASS** | Degree recursion $k_n = k_{n-1}+k_{n-2}-1$ and exact leading sign $(k_i-k_j)$ verified symbolically; shrinking disks $R_n = 3/2+1/(2(n+1))$ with both $(p_n, q_n)$ bounded by $E_n = C_0\epsilon 4^{-n}$; exact DP check shows max multiplicity of every $E_j$ along any partial-word path is $3 \le 6$; exact integral commutator identity, distortion recursion $H_n, B_n$, and summability of excess/additive terms verified. |
| 9 | **Lemma 9** (`lem:s-unique`, p. 13) — A uniqueness set for two complex variables | `static.tex` | PASS (ES-2) | **PASS** (ES-2) | Exact variational identity $\frac{d}{dW}\log(p\,\partial_D p) = a\frac{dt}{dW}$ and scaled identity $e^{aq_n(z)} = (1+p_n/z)^{-23/5}(1+p_n')$ verified symbolically and numerically to $1.9\times 10^{-14}$; maximum-principle decay $|p_n|\le E_n(2/3)^{k_n}$, $|q_n/p_n|\asymp k_n$, and contradiction against $L_m(\epsilon, q_n/p_n)=o(1)$ (including $\deg_T L_m = 0$) verified. |
| 10 | **Theorem 10** (`th:oriented`, p. 14) — The oriented reading at $k=2$ | `oriented.tex` | PASS (ES-3) | **PASS** (ES-3) | Orbital frame & $-\sigma\phi_y$ rotation signs verified on concrete 3D orbits; `(4.3)` and `(4.4)` $(T, B) = c(t_0)\xi^3 Q_z^5(1, X_z) + O(\xi^4)$ verified symbolically and by 70-digit complex contour integration (`T_num/T_pred = 1.000010`, `(B/T)/X_z = 0.9999998`); complex conjugate multipliers via reversed conjugate path; Lemma 9 + $\xi\to 0$ continuation to `(4.6)`; multiplicity-6 edge case & Jacobian injectivity verified; Stone–Weierstrass + Borel projection to $(\operatorname{sgn}(j), |j|^{2/11}(u_0,\ell))$ + outer-turn singularity stripping verified. |
| 11 | **Lemma 11** (`lem:cup-shear`, p. 18) — Uniform sensitivity, including circular and radial orbits | `coupling.tex` | PASS | **PASS** | $P''(s) = \frac12(4\pi\rho_* + m_*/r^3) \in C^2([0,R^2])$ for all $1<k<7/2$, exact $\ell=0$ singularity removal $\Delta = \pi + \sqrt\ell C_0$, circular Jacobian $\det\frac{\partial(e,\ell)}{\partial(a,h^2)}|_{h=0} = -P''(a)^2/4$, rotation formula $Z_t = (-1)^n \exp(n C_0[L]_\times) Z_{t-nT}$ with Duhamel bound, and sharpness verified. |
| 12 | **Theorem 12** (`thm:cup-force`, p. 19) — Interior leakage and outer feedback | `coupling.tex` | PASS (FS-1) | **PASS** (FS-1) | Maximal-function Poisson duality, global bound `(5.1)`, grazing strip + stopping time + Sobolev $5/6$ interpolation `(5.2)`, excursion bound `(5.3)` ($d^{5/2}$, with FS-1 noting $C = C(C_1)$), and optimal-power prescribed-force lower-bound example verified. |
| 13 | **Theorem 13** (`thm:cup-scatter`, p. 20) — Scattering on all noncrossing orbits | `coupling.tex` | PASS (FS-2) | **PASS** (FS-2) | Action-angle charts, exit volume $C_K L_S^2$, weak-star convergence of $f(t, Z_t(\cdot))$ and $f(t)|_{\mathcal D}$ under `(5.4)`, backward Gronwall strong $L^1$ convergence under `(5.5)`, analytic free mixing via circular frequency limits, and log-Lipschitz space-time modulus $C s\log(e/s)$ verified (FS-2 notes implicit standing small-$d$ assumption from Section 1). |
| 14 | **Corollary 14** (`cor:cup-diameter`, p. 22) — Late fields with unrestricted angular momentum | `coupling.tex` | PASS | **PASS** | Osgood uniqueness, Part (1) via Thm 13 + Prop 4, Part (2) virtual measures $\mu_\pm^i$, outer-turn frame signs $n_\pm$, analytic continuation for $k=3/2, 5/2$ and margin $R-a\ge\eta_0$, loop sign reversal, real-axis boundary average eliminating $a<r$, and potential pairing with `(5.3)` verified. |
| 15 | **Theorem 15** (`thm:cup-spherical`, p. 24) — Selection from a spherical interior mean | `sphericalmean.tex` | PASS | **PASS** | Application of Thm 10 to $\mathcal L$ giving `(6.2)`, frozen radial field $\bar F = \Pi F^1(0)$, virtual measures $\bar\mu^i$ with exact opposite azimuth sign matching $A_{+,m} + A_{-,-m}$ and flux constant $2\pi^2$, absorption $B \le C H d^{5/2} B$, $F_*$ identification when noncrossing spatial density is stellar on $I$, and arbitrary-mean bound `(6.1)` verified. |
| 16 | **Corollary 16** (`cor:cup-gap`, p. 26) — A launch with both small and large angular momenta | `sphericalmean.tex` | PASS (LRG-1) | **PASS** (LRG-1) | Statement **true**; all launch-gap inequalities ($V'(R)C>1$ core pinning, $\kappa - 2R^2 > L$ crossing condition, shrinking interval $c_1 h \le r^2 Y(0) \le c_2 h$ excluding $\ell \ge L'h$ and traversed by all crossings) verified symbolically and numerically on the exact $k=2$ star. **LRG-1:** Proof requires 2-sentence clarification passing explicitly to a whole-line late limit $f^\infty$ before bandlimited Schwartz smoothing and continuing the oriented reading to pre-fixed $I$. |
| 17 | **Theorem 17** (`th:selection`, p. 27) — Selection at the pure index two | `selection.tex` | PASS (ES-5) | **PASS** (ES-5) | Rapid $L^\infty$ core decay from Lipschitz + `(7.1)`, asymptotic noncrossing coordinates $(y_\infty, \theta_\infty)$, noncrossing cutoff `(7.3)` (verified $\gamma \ge 0$ forces $|x|\le b$ on $\operatorname{supp} f$), transverse PDE `(7.4)` and $e$-IBP with bounded endpoint terms (no late gradient of $f$), harmonic-measure + three-circles continuation, iterated forward differences `(7.5)` for even $n$ (plus odd-$n$ negative control), integration from $\infty$, and moment uniqueness via $(P_1^2, P_2^2)$ verified. Remark 18 (p. 30) accurate. |

*(All 34 labeled equations — 2.1–2.10, 3.1–3.4, 4.1–4.7, 5.1–5.6, 6.1–6.2, 7.1–7.5 — verified individually.)*

---

## 4. Independent Blind Symbolic & Numerical Verification Suite (`blind/scripts/`)

All 4 blind scripts ran strictly single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -u -B`, `TMPDIR` inside audit directory) **before unblinding** and exited with code `0`:

| Script | Exit | Independent Quantitative & Control Results |
| --- | ---: | --- |
| `blind_check_01_trace_barriers_and_ode.py` | 0 | Exact symbolic proof of `eq:t-u`, `eq:t-w`, `P_eta^0`, zero $s^{18}, s^{19}$ forcing, $w_-$ zero-discriminant subsolution, $w_+$ small-$u$ series (`-27/400 < -7/200`), exact $(d_\pm, g_\pm)$ cross-multiplication ratios (`1.188173`, `1.015601`), Sturm root-free check on $[0,1]$, and $m=5$ residue `-7*kappa_j/(64*a_j^3)`. Independent 35-digit cancellation-free mpmath integration of $k=2$ Lane–Emden ($c=1, Y(0)=1$): **$R = 9.5358053442449797$**, **$Y'(R) = -0.0207909839393305$**, **$r_p = 1.047771741196224$**, **$r_2 = 0.0551412570422308$** ($Y'(r_2) = +40.352204 > 0$), **$C_- = 0.3547719311401469 > 9/50 = 0.18 > C_+ = 0.1338754745486745$**. First five imaginary-ray minima (Lemma 6): $m_1 = 0.736595 < m_2 = 1.217491 < m_3 = 1.614188 < m_4 = 1.974619 < m_5 = 2.313361$ with strictly growing gaps $1.2239 < 4.2020 < 9.4702 < 17.4594 < 28.5631$. |
| `blind_check_02_static_commutators_and_oriented.py` | 0 | Exact symbolic verification of `eq:s-H`, $H_1, H_2, dH_3$, IBP cancellation, `4aB^2/27 = 192a^3/169`, $(1+5BJ_\gamma x/18)^{18/5}$ match, rotation $x \mapsto \zeta x$, commutator $2\beta\delta(\zeta-\zeta^3)x^5$, Lemma 8 sign $(k_i - k_j)$, exact DP partial-word multiplicity bound $\max = 3 \le 6$, and Lemma 9 variational exponent $-23/5$. Richardson-extrapolated 30-digit ODE integration along concrete adjacent-root loops: $|J_\gamma| = 1.6448355364748$, $|L_\gamma| = 0.99577893362958$; ratio $(f_0\circ f_1 - f_1\circ f_0)/(2\beta\delta(\zeta-\zeta^3)x^5)$ equals `0.9784 - 0.0349j` ($|x|=10^{-2}$), `0.9936 - 0.0107j` ($|x|=3\times 10^{-3}$), `0.9979 - 0.0036j` ($|x|=10^{-3}$) (exact $O(|x|)$ convergence!); variational identity `|lhs/rhs - 1| = 1.92e-14`. Exact symbolic verification of `eq:or-ode`, `eq:or-lead`, and $|j|^{2/11}$ scaling. |
| `blind_check_03_coupling_selection_exponents.py` | 0 | Exact symbolic check of $P''(s)$, circular Jacobian $-P''(a)^2/4$, circular frequencies, $d^{5/2}$ optimal-power lower-bound scaling, concrete 3D orbit azimuth signs for both `oriented.tex` and `sphericalmean.tex`, exact `eq:transverse`, exact even-$n$ `eq:moment` residual `= 0`, and odd-$n=1$ negative control (leading term `-20*i*P1*(cm5 - cp5)` cancels for $H_+ = H_-$, confirming even $n$ is essential). |
| `blind_check_04_edge_cases_and_controls.py` | 0 | 70-digit complex contour integration of Lemma 3 at $r_1 = R$ (ratio `0.9999998023`) and $r_2$ (ratio `1.00000065`), plus negative controls at $k=3/2$ ($p=3$) and $k=5/2$ ($p=4$) giving $|I|/|Q^5| < 2.1\times 10^{-30}$. 70-digit complex contour integration of `eq:or-ode` for $(T, B)$: `T_num/T_pred = 1.000010`, `B_num/B_pred = 1.000010`, `(B/T)/X_z = 0.99999983`. Multiplicity-6 Jacobian check (`-55/2 j l^(9/2) lam sig u0^4 != 0`) and Corollary 16 launch-gap geometry verified on the exact $k=2$ star ($R=9.5358$, $V'(R)=0.0103955$, $V'(R)C = 1.0687 > 1$, $\kappa - 2R^2 = 12.5 > L = 10$). |

---

## 5. Blind-vs-Unblinded Comparison (Phase A vs. Phase B Diff)

Comparing frozen Phase A `blind/BLIND_VERDICTS.md` against Phase B `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, `verify/trace_checks.{py,log}`, `verify/flight_checks.{py,log}`, and `verify/build.log`:

1. **Full Agreement on Core Results, Inventory, & Scope:**
   - Exact 17/17 match on numbered result inventory (`th:trace-dyn` through `th:selection`) and 34/34 labeled equations.
   - Exact numerical cross-confirmation across completely independent contours: package `trace_checks.log` reports `Im J = -1.6448355`, `Im L = -0.9957789`; our blind script `blind_check_02` (using a different piecewise adjacent-root loop) independently obtained `|J_gamma| = 1.6448355364748`, `|L_gamma| = 0.99577893362958` (exact 7-digit match).
   - Complete alignment on Rung 7 discipline: `paper/main.tex`, `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md` all state unambiguously that **C-NEG and Rung 7 remain open**, `unfiled: true`, `review.status = "pending"`, no numerical check enters any proof, and no convergence on an open set of initial data is claimed.
   - No blind verdict changed upon unblinding (`0` revisions to any of the 17/17 blind verdicts).
2. **Additional Findings Identified Only by Independent Blind Audit (Absent from `verify/AUDIT.md`):**
   - `verify/AUDIT.md` did not note **LRG-1** (Corollary 16's compressed half-line vs. whole-line late limit + oriented reading step before bandlimited Schwartz smoothing), **FS-1** (Theorem 12's omitted $C_1$-dependence of $C$ in `(5.3)`), **FS-2** (Theorem 13's reliance on Section 1's standing small-$d$ assumption without repeating it in the theorem statement), or **ES-1–ES-5**.
3. **Additional Independent Verification Beyond Package Diagnostics:**
   - Package `verify/trace_checks.py` checks polynomial barriers and one model ODE contour, but never integrates the full $k=2$ Lane–Emden radial star ODE through the blowup to the second positive zero $r_2$ or computes the imaginary-ray minima $m_j$. Our blind `blind_check_01` independently integrated the actual $k=2$ Lane–Emden star ($R \approx 9.5358 \to r_p \approx 1.0478 \to r_2 \approx 0.05514$), confirming $C_- \approx 0.3548 > 0.18 > C_+ \approx 0.1339$ and $m_1 < \dots < m_5$ directly on the true PDE/ODE.
   - Toolchain note: `verify/AUDIT.md` recorded Python `3.15.0`; our isolated replay ran on Python `3.10.14` (with `pdfTeX 1.40.29` TeX Live 2026 and `Poppler 26.02.0`) and still matched all diagnostic logs, `build.log`, and `paper/main.pdf` byte for byte.

---

## 6. Phase B Isolated Replay, Hash & Zero-Warning Checks

All Phase B checks ran on an isolated copy inside `replay/` mirroring the relative paths of the 10 read-only sibling inputs (with sibling copies `chmod -R a-w`), while leaving the original target directory and all sibling directories untouched:

- **Direct Read-Only `PACKAGE.sha256` Check on Original Target:** **21/21 OK** (`logs/orig_package_sha256_check.log`).
- **Direct Read-Only `verify/INPUTS.sha256` Check on Original Siblings:** **10/10 OK** (`logs/orig_inputs_sha256_check.log`).
- **Isolated `sh verify/reproduce.sh --with-inputs`:** **EXIT 0** (`logs/replay_reproduce.log`):
  - Closed inventory of 21 hashes, pending local evidence (`milestone.json`), and 10 input hashes with verbatim contract line match in `paper/main.tex` and `STATUS.md`: **PASS**.
  - `trace_checks.py` and failing controls (empty stderr, byte-identical stdout to `verify/trace_checks.log`): **PASS**.
  - `flight_checks.py` and failing controls (empty stderr, byte-identical stdout to `verify/flight_checks.log`): **PASS**.
  - Serial rebuild `one` and rebuild `two` (3 pdfLaTeX passes each, stable `.aux`, 31 extracted/rendered non-empty pages, 17 results, 34 labeled equations, byte-identical `build.log` and `paper/main.pdf`): **PASS**.
  - Post-replay closed inventory check: **PASS**.
  - Zero stray `.replay.*`, `.work*`, or `.build*` directories left behind: **PASS**.
- **Extra Independent PDF Build + `cmp -l` Against Original Target `paper/main.pdf`:**
  - `CMP_PDF_BYTE_IDENTICAL=PASS` (`de4ff0fec9b343ec7c76d55ab702470268ab8d453549fc2c68de1c78b5206ad8`).
  - `ZERO_TEX_WARNINGS=PASS` (0 warnings, 0 overfull/underfull boxes, 0 missing characters, 0 undefined references).
- **Zero Rung 7 Overclaiming:** Confirmed across all prose, tables, receipts, and PDF text.
- **Strict Isolation Compliance:** Zero `git` commands executed; zero `/tmp` files written (`TMPDIR` kept inside audit directory, zero shell here-docs used); `blind/` frozen read-only prior to unblinding and verified intact (`9/9 OK`).

---

## 7. UTC Timeline

| UTC Timestamp | Milestone |
| --- | --- |
| `2026-12-20T01:41:43Z` | `START_AUDIT` — Audit directories created; START SHA-256 and `stat` pinned for all 22 target files |
| `2026-12-20T01:41:52Z` | `PHASE_A_BLIND_START` — Strict blind audit of `paper/*.tex` (all 7 modules, 2,460 lines) + 4 parallel blind adversarial subagents + 4 blind Python/sympy/mpmath verification scripts |
| `2026-12-20T02:19:56Z` | `PHASE_A_BLIND_FREEZE` — `blind/BLIND_VERDICTS.md` written; entire `blind/` frozen read-only and hashed into `hashes/BLIND_FREEZE_SHA256.txt` |
| `2026-12-20T02:20:02Z` | `PHASE_B_UNBLIND_START` — Unblinded; inspected `STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/*` |
| `2026-12-20T02:20:40Z` | `PHASE_B_REPLAY_START` — Verified 21/21 `PACKAGE.sha256` + 10/10 `INPUTS.sha256` directly; populated isolated `replay/` and ran `sh verify/reproduce.sh --with-inputs` + extra PDF build & `cmp` |
| `2026-12-20T02:20:48Z` | `PHASE_B_REPLAY_END` — All replay, diagnostic, zero-warning, and byte-identical PDF checks passed |
| `2026-12-20T02:21:05Z` | `END_HASH_PIN` — Pinned END SHA-256 and `stat` for all 22 target files; confirmed 100% identical to START and confirmed `blind/` freeze integrity (`9/9 OK`) |

---

## 8. Cryptographic Immutability Verification (START vs. END SHA-256 & `stat`)

`diff -u hashes/START_SHA256.txt hashes/END_SHA256.txt` and `diff -u hashes/START_STAT.txt hashes/END_STAT.txt` both returned **0 bytes (100% IDENTICAL)** across all 22 files in `recurrence/frontier_c_k2_surface_kernel_test/`:

| Relative Path | Size (bytes) | Mtime (UTC) | START = END SHA-256 | Match |
| --- | ---: | --- | --- | :---: |
| `./HANDOFF.md` | 7,819 | `2026-12-19T18:44:34Z` | `f7b5ce8396bdaa7f60a50b0d606204fd3cc0b128f3a9e456153802ff695c1137` | IDENTICAL |
| `./PACKAGE.sha256` | 1,770 | `2026-12-19T18:47:35Z` | `7d810856b0b6d790707feb27a688fcc26f75e829e32942501c6ed7bbafef27fc` | IDENTICAL |
| `./STATUS.md` | 6,931 | `2026-12-19T18:42:32Z` | `ffaf02a3475dc2a67303f4d83b058c421faac008cddb4c18abcdbc7377660eec` | IDENTICAL |
| `./milestone.json` | 9,616 | `2026-12-19T18:47:35Z` | `754588a1b8d818a5a4e64746da0640a2f6e30918ee883b7655f68bf8d2421779` | IDENTICAL |
| `./paper/coupling.tex` | 25,437 | `2026-12-19T18:22:09Z` | `353b316a9c79609beb3bc5f4667d3d5b5b9b500d98ec7d1e2619a6cd10d16280` | IDENTICAL |
| `./paper/main.pdf` | 519,340 | `2026-12-19T18:43:21Z` | `de4ff0fec9b343ec7c76d55ab702470268ab8d453549fc2c68de1c78b5206ad8` | IDENTICAL |
| `./paper/main.tex` | 9,134 | `2026-12-19T18:41:00Z` | `0aa6c7b60c2ebb791d6debfc3429ee20d5655757f179c4865a3b35d9c81cee1d` | IDENTICAL |
| `./paper/oriented.tex` | 11,753 | `2026-12-19T18:31:50Z` | `437373084931044bd91a5994a4917cb34f576d8d6e6d29e64557815733a7d8ef` | IDENTICAL |
| `./paper/selection.tex` | 14,679 | `2026-12-19T18:35:47Z` | `f33b96772286b2b3810c25e08f55c20224448a573b16660a089fcaac64e0f657` | IDENTICAL |
| `./paper/sphericalmean.tex` | 11,619 | `2026-12-19T18:43:11Z` | `2c40caf290c0feac8a4852bacc8cc246e7323521d91ea3c73feb64e547d389b0` | IDENTICAL |
| `./paper/static.tex` | 19,018 | `2026-12-19T18:18:24Z` | `8675755f5b6d6e65d481ff5a45444d77a2eff44f38615b11932d8586b33fdb29` | IDENTICAL |
| `./paper/trace.tex` | 24,484 | `2026-12-19T18:41:00Z` | `a34b3b9e60863e361deba8b4456048e60bc75a227aa0d0a27ee99290ef77fb36` | IDENTICAL |
| `./verify/AUDIT.md` | 6,765 | `2026-12-19T18:45:59Z` | `793f82637b43fd17339bc11aa2ebe3c4895daf20e983fe20bbd68c8c394b6fc7` | IDENTICAL |
| `./verify/INPUTS.sha256` | 1,146 | `2026-12-19T18:36:43Z` | `a686492110ba1020cffd421c81993901eba6200e683abd0b544427d5e01ca527` | IDENTICAL |
| `./verify/build.log` | 813 | `2026-12-19T18:43:21Z` | `48f231e699219eb6face321fd31502e2c9288afd29977c932934466a4784b8d5` | IDENTICAL |
| `./verify/build.sh` | 1,334 | `2026-12-19T18:29:15Z` | `c2cc8d215939ecf0df04725bd6556755c27a3b428fbdb0b6ec4d1f93c9179f06` | IDENTICAL |
| `./verify/flight_checks.log` | 786 | `2026-12-19T18:43:21Z` | `7589e1c33397a28548df38c1c021727766b9cb0c83f94cff223a24d4ff23352a` | IDENTICAL |
| `./verify/flight_checks.py` | 4,479 | `2026-12-19T18:41:00Z` | `5566295ec03325e3ae0bbe289e84c127d4be613688bd00e3efa78f16734fb25b` | IDENTICAL |
| `./verify/replay.py` | 6,696 | `2026-12-19T18:36:43Z` | `b7ea25783629cff8e3e814e3af87d72d611e3065c8497edf012c56417ff7014c` | IDENTICAL |
| `./verify/reproduce.sh` | 378 | `2026-12-19T18:36:43Z` | `041193a7260465c1222cd3274d88f4924446661d1867c11ea8ce8dddefe749fd` | IDENTICAL |
| `./verify/trace_checks.log` | 746 | `2026-12-19T18:43:21Z` | `9aa610c288746c7cc689ac6950e742cd2c799916ab7dbd274422493d0e2be090` | IDENTICAL |
| `./verify/trace_checks.py` | 7,436 | `2026-12-19T18:22:56Z` | `d8278e99501f5af18185b5593f2be4dd3a168beb7808f0ffa620ac0153f95a4f` | IDENTICAL |

### Pre-Unblinding Blind Freeze Hashes (`hashes/BLIND_FREEZE_SHA256.txt`, Verified 9/9 OK Post-Audit)

| Frozen File (`blind/`) | SHA-256 |
| --- | --- |
| `./BLIND_VERDICTS.md` | `75c4a5910dd45878b26db551994e590526e85b2b2df756c138722f5e7cf6146d` |
| `./logs/blind_check_01.log` | `32461abfaed40eacadcc0673ac0bb08328d9a587ac42350fb89e280e55b6b228` |
| `./logs/blind_check_02.log` | `b8dea323be4e20637ac6d5204ae8e3aa996753b05edf2745aabaf0896c6a7244` |
| `./logs/blind_check_03.log` | `d54ea5d54bd762666b5d8b81075b4df432c6cf4239935deca8f68834a66815cd` |
| `./logs/blind_check_04.log` | `7ea620a4c5c83d6b3697dd8e9f4bb685140c49c0a98150e78543f44dbe34f4df` |
| `./scripts/blind_check_01_trace_barriers_and_ode.py` | `343c260fe3c15a96207b36d4d0419ef93172893a7f2d0a84ed88387c6aea29ab` |
| `./scripts/blind_check_02_static_commutators_and_oriented.py` | `83db0c76dd5fa117ab3d8bccc869ee3156bb510d76ff16e7aa23930551b72d7f` |
| `./scripts/blind_check_03_coupling_selection_exponents.py` | `9ed4d3c85b1b4c0a54043c198bb167ef720332ddbc4ddba1ccde73d3de7c5ab7` |
| `./scripts/blind_check_04_edge_cases_and_controls.py` | `686a5616d414733416e484a90a6f5406c4fadc6edd961b34b7d5c53d9d941aef` |
