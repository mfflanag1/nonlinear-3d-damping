# INDEPENDENT BLIND HOSTILE CROSS-MODEL AUDIT: `recurrence/frontier_c_ultra_closure_attempt/`

**Audit Date:** 20 December 2026 (UTC)  
**Independent Auditor:** Gemini (3rd independent model family, auditing Codex Ultra output)  
**Target Directory (kept strictly read-only):** `recurrence/frontier_c_ultra_closure_attempt/` (94 files total; 93 manifest entries + `PACKAGE.sha256`)  
**Audit Output Directory:** `recurrence/independent_audit_frontier_c_ultra_dipoles_gemini_20261220/`

---

## 1. Executive Verdict & Package Scope Finding

**OVERALL VERDICT: PASS — MATHEMATICALLY SOUND, REPRODUCIBLE, ZERO RUNG 7 OVERCLAIMING.**

### Crucial Package Scope Discovery (Established Strictly Blind in Phase A, Confirmed in Phase B)
The target directory `recurrence/frontier_c_ultra_closure_attempt/` contains **two self-contained, cryptographically sealed editions**:
1. **Active Manuscript (Edition 2, `paper/main.tex`, 1,466 lines, 18 pp., SHA-256 `03645ff2...`):**  
   *Departure from screened Kepler clouds on arbitrary late intervals*.  
   This supersedes Edition 1 by removing both the phase $L^2$-size bound and the $\ell \in \{0,1\}$ angular truncation assumption, proving unconditional lower bounds $\inf_{t_0 \ge 0}\int_{t_0}^{t_0+S/\delta} D_\delta(t)\,dt \ge c_S$ on **every** interval of length $S/\delta$ (including arbitrarily late starts) for two separately screened dipole pairs (Theorem 1, Corollary 11), a quantitative initial-time quadrupole departure rate (Theorem 12), a single fixed $C^\infty_c$ cubic-screened band construction valid for all $S > 0$ (Theorem 13), and $L^1$ perturbation / finite-truncation robustness (Corollary 14).
2. **Archived Companion Manuscript (Edition 1, `verify/inputs/edition1/paper/main.tex`, 1,182 lines, 15 pp., SHA-256 `aad03caf...`):**  
   *Screened dipoles and quadrupole generation outside a compact star*.  
   This corresponds to the parenthetical synopsis in the audit prompt (Theorem 1 Kepler $\mathrm{SO}(4)$ averaging & $\ell=0,1$ stationarity, Corollary 2 finite weak-test detection of $\ell \ge 2$, Theorem 3 screened dipole pairs + connected positive bridge + irreducible $O(\delta^2)$ transport defect + formula (1.4) $r^{-2}$ vs $r^{-3}$ quadrupole derivatives).

To maintain **100% blind protocol integrity**, Phase A opened **ONLY** active `paper/main.tex` (never touching `verify/inputs/edition1/` or any file in `verify/*`, `diagnostics/*`, `STATUS.md`, `HANDOFF.md`, or `milestone.json`) and froze [blind/BLIND_VERDICTS.md](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_ultra_dipoles_gemini_20261220/blind/BLIND_VERDICTS.md) + [hashes/BLIND_FREEZE_SHA256.txt](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_ultra_dipoles_gemini_20261220/hashes/BLIND_FREEZE_SHA256.txt) before unblinding. Phase B then audited all package metadata, diagnostics, isolated replays of **both** Edition 2 and archived Edition 1, **and** performed a full line-by-line hostile audit of archived Edition 1 (`verify/inputs/edition1/paper/main.tex`).

**Both editions are mathematically rigorous with 0 Fatal flaws (F), 0 Serious Gaps (SG), and 0 Local Repairable Gaps (LRG).**

---

## 2. Explicit Defect Counts (F / SG / LRG / FS / ES) — Blind vs Final

Severity taxonomy (fixed prior to unblinding):
- **F** = Fatal error (false theorem, broken proof architecture, unfixable mathematical flaw)
- **SG** = Serious Gap (major missing step or unstated essential hypothesis requiring substantial new mathematics)
- **LRG** = Local Repairable Gap (localized proof omission requiring a non-trivial local lemma/repair)
- **FS** = Formal Slip (minor quantifier/causal/compression imprecision whose mathematical claim holds cleanly)
- **ES** = Editorial Slip (minor wording/notation ambiguity with zero impact on validity)

| Scope | Phase | **F** | **SG** | **LRG** | **FS** | **ES** | Verdict |
|---|---|---:|---:|---:|---:|---:|---|
| **Active Edition 2** (`paper/main.tex`, 14 numbered items) | **Blind (Phase A, frozen)** | **0** | **0** | **0** | **4** | **6** | **PASS (Sound)** |
| **Active Edition 2** (`paper/main.tex`, 14 numbered items) | **Final (Phase B)** | **0** | **0** | **0** | **4** | **6** | **PASS (Sound — zero blind-vs-final drift)** |
| **Archived Edition 1** (`verify/inputs/edition1/paper/main.tex`, 9 numbered items + (1.4)) | **Unblinded (Phase B)** | **0** | **0** | **0** | **0** | **0** | **PASS (Sound)** |
| **Combined Package Total** | **Final** | **0** | **0** | **0** | **4** | **6** | **PASS (Sound)** |

### Exhaustive List of Minor Slips in Active Edition 2 (`paper/main.tex`)
- **FS-1** (Theorem 1(1), ll. 110–118): Nonnegativity and exact positivity set $\{E < e_b\}$ of `eq:launch` hold for sufficiently small $\delta$ (so $(\delta m_\xi + \delta^2 m_b)\psi < f_*$ on $\supp\psi$); item 1 omits an explicit "for sufficiently small $\delta$" qualifier (unlike item 2's $0 < \delta < \delta_S$).
- **FS-2** (Theorem 1(2), ll. 126–128): "with a possibly smaller constant" for distance to the family of actual launch forces may also require shrinking $\delta_S$ (not only $c_S$), since the launch comparison error is $o(\delta)$ uniformly in $\ell$.
- **FS-3** (Section 2.4, ll. 363–365): "Phase transport is volume preserving, so connectivity persists and all integrals of functions of $f$ used below are conserved." Connectivity persists because the classical phase flow is a homeomorphism ($C^1$ diffeomorphism), not because it is volume-preserving (volume preservation yields conservation of Casimir integrals).
- **FS-4** (Proposition 8, ll. 765–767): "The flow of an invariant $C^2$ function commutes with the fast flow..." Strictly true at $C^2$ regularity via symplecticity of the $C^\infty$ Kepler flow + $C^1$ ODE uniqueness (without needing $C^3$ Lie brackets), though compressed.
- **ES-1** (Section 2.4, ll. 332–333): "fourth radial moment integral in the first moment formula" means the first-moment radial integral of the *fourth cloud* (not a fourth-order radial moment).
- **ES-2** (Sections 2.4 & 4, ll. 341–363, 636): $U_* \in C^{4,1/2}(\mathbb{R}^3)$ across $r=R$ (from $k>1 \implies \rho_*\in C^{2,1/2}$), justifying $P_b(E)\in C^4_c \subset C^1_c$ and completeness/$C^1$ regularity of the reference flow, is used implicitly.
- **ES-3** (Lemma 3, ll. 488–497): Joint $C^1$ regularity of $\Psi(t,b)=\int P(x-b)\rho_f(t,x)\,dx$ and the explicit triangle-inequality margin $|\tilde b(t)-b_0(t)| < 3/4 < 1$ for global $C^1$ glueing of local IFT solutions are compressed.
- **ES-4** (Lemma 7, l. 716): "Approximation by finitely many rows" refers to finitely many mean-anomaly Fourier modes $|j|\le N$.
- **ES-5** (Theorem 12, l. 1108): "Here $h(T)$ denotes the physical endpoint" refers to the moving-coordinate density at *physical time* $t=T$ (contrasting slow-time notation $h(\tau)$), not untranslated physical spatial coordinates.
- **ES-6** (Corollary 14, ll. 1373–1377): "for every sufficiently large $N$ depending on $S$" is shorthand since $N$ depends on $(\eta, c)$ from the full estimate, which also depend on the fixed compact phase box and initial $L^\infty$ bound.

*(In archived Edition 1, two routine standard-analysis details left implicit—uniform approximation of $p=-\varphi'(E)\in C^{0,k-1}$ in (2.1) for $1<k<2$, and two-sided Gronwall yielding Lipschitzness of $A(a,\cdot)$ on $[d_0,d_+)$ so the one-sided trace $A(a,d_+-)>0$ exists in Prop. 9—hold immediately and do not constitute slips or gaps.)*

---

## 3. Full Result-by-Result Verification Tables

### 3A. Active Manuscript — Edition 2 (`paper/main.tex`, Audited Strictly Blind in Phase A)

| # | Result (`\label`) | Lines | Blind / Final Verdict | F/SG/LRG/FS/ES | Adversarial & Computational Verification Summary |
|---|---|---:|---|---|---|
| 1 | **Theorem 1** (`th:main`) — Every interval (parts 1, 2, 3) | 110–135, 926–958 | **PASS / PASS** | 0/0/0/2/0 | Polytrope $1<k<7/2$ ($n\in(5/2,5)$, $U_*\in C^{4,1/2}$, $f_{\delta,0}\in C^1_c$); exact normalization & connected positivity $\{E<e_b\}$; joint $(\delta,\xi)$ contradiction sequence yields frozen smooth laws for fixed $S$ (part 3); rigid-fit consequences exact by $\mathrm{SO}(3)\ltimes\mathbb{R}^3$ invariance of comparison family. |
| 2 | **Lemma 2** (`lem:radial`) — Radial Abel/average formulas & $C^2$ regularity | 263–328 | **PASS / PASS** | 0/0/0/0/0 | Exact `eq:volume` ($m_a=8\pi^2 P M^2/(2a^3)$, Jacobian rel err $6.55\times 10^{-9}$), `eq:abel` (direct 3D velocity integral rel err $\le 8.6\times 10^{-9}$), interior/exterior dipole screening ($\le 7.5\times 10^{-10}$), `eq:avg` ($G=L(rU_0)/a$, $G_J=-(J/M)TA$, $\eta=-(d/a)Tb$, rel err $\le 3.0\times 10^{-6}$), `eq:powers` ($s^{1/4}, s^{5/4}, s^{1/4}$), and $V_\ell\in C^{2,1/4}_c(\mathbb{R}^3)$ across $r=Q$ and all turning edges. |
| 3 | **Lemma 3** (`lem:fit`) — Slowly moving $C^1$ center $b(t)$ | 432–505 | **PASS / PASS** | 0/0/0/0/1 | HLS interpolation $\|F_f\|_2^2\le C K^{1/2}$, Hausdorff–Young $L^{5/3}\to L^{5/2}$ + Hölder $(5,5/4)$ modulus $Cs^2 N^3 + CN^{-7/5}$; strict $\eps=D_\delta+\delta^2>D_\delta$ measurable dense selection; contraction uniqueness on $\overline{B(b_0,1)}$ with $3/4<1$ local $C^1$ glueing margin; $|b'|\le C\sqrt{\eps(\delta+\eps^2)}$. |
| 4 | **Proposition 4** (`prop:sat`) — Virial saturation & core non-hiding | 517–596 | **PASS / PASS** | 0/0/0/0/0 | Casimir-energy polarization `eq:budget` (rel err $\le 7.28\times 10^{-16}$) & virial budget `eq:budget0` (rel err $8.44\times 10^{-13}$); localized virial test $\chi(y)(y\cdot v)\kappa_K(v)$ gives exact $K$-uniform remainder $C(\delta+\eps^2)/K^2$; all three core regions ($E\ge e_c+\gamma$, $|E-e_c|<\gamma\subset\{r<2R\}$, $E\le e_c-\gamma\subset\{\chi=0\}$) rigorously exclude hiding. |
| 5 | **Remark 5** — Scope of virial argument | 598–604 | **PASS / PASS** | 0/0/0/0/0 | Accurate summary of logical dependencies; no stability or prior-path claims. |
| 6 | **Lemma 6** (`lem:loc`) — Location & compactness of limit support $\mathcal{K}$ | 629–655 | **PASS / PASS** | 0/0/0/0/1 | $Dg=0\implies$ reference-flow invariance ($F_*\in C^{3,1/2}$ complete); spatial & velocity tightness; connectivity traps orbits in single annulus $I_i$; radial/unbound trajectories excluded; $\mathcal{K}$ compact including circles. |
| 7 | **Lemma 7** (`lem:strong`) — Frequency-averaging strong compactness | 664–731 | **PASS / PASS** | 0/0/0/0/1 | Null circle set omitted via $L^\infty_\tau L^2_z$; $\{h_\delta,V_{\ell_\delta}\}$ rewritten as $L^1$ divergence flux; exact Fourier strip $O_j(\sqrt\eta)$ + complement multiplier $L^2_\sigma$ bound $C_j\sqrt\delta(\eta^{-1/2}+\eta^{-3/2})$ via $s=\delta\sigma+\lambda(Y)$ and Minkowski; $j=0$ $BV\cap L^\infty\hookrightarrow L^2$; strong $L^1$ convergence of unit axes and `eq:density`. |
| 8 | **Proposition 8** (`prop:transport`) — Limiting Hamiltonian transport | 734–792 | **PASS / PASS** | 0/0/0/1/0 | $\Pi$ self-adjoint and $C^2$-preserving through circular orbits in Cartesian coords; Lipschitz axes via invariant cutoff + $\Pi$; $C^2$-level commutation $\Pi\{B,V_\ell\}=\{B,\HH\}$ via symplecticity + $C^1$ ODE uniqueness; cutoff Hamiltonian $\widetilde\HH$ preserves divergence-freeness and $C^1$ flow pushforward on $(0,S)$. |
| 9 | **Lemma 9** (`lem:strip`) — Orientation restriction near $Q$ | 845–891 | **PASS / PASS** | 0/0/0/0/0 | SymPy `0` residual on all brackets $\{L_i,L_j\},\{L_i,e_j\},\{e_i,e_j\}$, $\{u,J\}=w$, $\{u_i,u_j\}=0$, `eq:motion`, `eq:drift` ($C_0=-(J/M)Tb$); full 6D rotating-dipole ODE matches `eq:drift` (rel err $5.11\times 10^{-5}$); strict sign of $b$ on $(p_4^-,Q)$; $1/d$ cancellation in $\eta_J=O(d^{\beta-1})$; $|\ddot d|\le Cd^\beta$ a.e.; increasing-$d$ halving segment stays in $Q-z_0\le q\le Q, d_*\le d\le 2d_*$ inside $(0,S)$ (dynamical escape verified numerically). |
| 10 | **Proposition 10** (`prop:edge`) — Outer layer mass contradiction | 894–925 | **PASS / PASS** | 0/0/0/0/0 | $P_{z_0}\le C\sqrt{z_0/d}$; Archimedes spherical band fraction $\min(1,C\sqrt{z_0/d^\beta})$; Jacobian $(a,d)\mapsto(q,d)$ is $1$; $\int_{z_0}^{D_0} d^{-\beta/2}\,dd=O(1)$ ($\beta=5/4<2$; logarithmic divergence confirmed at $\beta=2$) + $L^2$ absolute continuity gives $o(z_0^{5/4})$ vs required $\asymp z_0^{5/4}$. |
| 11 | **Corollary 11** (`cor:p`) — Range of edge powers $1<\beta<2$ | 960–999 | **PASS / PASS** | 0/0/0/0/0 | Nonempty $P_0\ge 2$ interval for $1<\beta<3/2$ and $P_0=\infty$ for $3/2\le\beta<2$; $C^1$ norm $O(\xi^{\beta-5/2})$; $1-(s_0+\beta)/2>-1$; Hölder exponent $2-3/(2P_0)\ge\beta$; verified numerically across $\beta\in\{1.10,1.25,1.50,1.80\}$. |
| 12 | **Theorem 12** (`th:early`) — Initial intervals & scaled star `eq:scaled` | 1020–1145 | **PASS / PASS** | 0/0/0/0/1 | Scaled star density $\mu\rho_*$ (rel err $3.15\times 10^{-15}$) and $O(\delta^2)$ core cost on Lane–Emden $k=2$; short-time bounds $\int_0^T(\eps+|b'|)dt=o(s^{3/2})$, $\|h-h_0\|_1=O(s)$, `eq:smallmoment`–`eq:derivative`, explicit primitive $D\Psi=B(\Phi-\Pi\Phi)$; $\Pi\Phi=-\pi n^T Q_1 n/(PJ)$ (err $2.78\times 10^{-17}$); SymPy exact Haar average $+2/15 D_1^T Q_1 h_1$; raw 6D Cartesian bracket matches final formula with **exact sign** (rel err $5.89\times 10^{-6}$). |
| 13 | **Theorem 13** (`th:cubic`) — Fixed smooth cubic-screened bands | 1155–1354 | **PASS / PASS** | 0/0/0/0/0 | SymPy exact `eq:cubic` $\frac{3(s+2)}{8} e T(n,n,u)$ ($O(e^3)$ remainder); radial $\ell=3$ Poisson solves $+\Delta U=+4\pi\rho$; 4-copy screening verified to $\le 5.0\times 10^{-16}$ outside/inside and exact $C T_1(y,y,y)$ in gap; $C^\infty_c$ accumulating spherical bumps; exact projection $\pi_y(\supp g)=\supp\rho_g$; smoothness through circles; `eq:circle` exact in SymPy + full 6D circular ODE (rel err $8.0\times 10^{-5}$); exact 14 critical normals (6 axes + 8 diagonals = 7 great circles). |
| 14 | **Corollary 14** (`cor:robust`) — $L^1$ launch perturbation & finite truncation | 1361–1435 | **PASS / PASS** | 0/0/0/0/1 | Energy/Casimir/potential perturbation $o(\delta)$ under fixed box & $L^\infty$ bound; continuous $h(0)=\min(h^0,f^0/\delta)$ transported along $C^1$ flow preserves mass $m+o(1)$ and $\int_{\{h>0\}}(f-\delta h)dz=o(\delta)$ (replacing pointwise $O(\delta^2)$ in Prop. 4 via Markov + Cauchy–Schwarz); finite $N$-bump truncation yields $(\eta/2,c/2)$. |

### 3B. Archived Manuscript — Edition 1 (`verify/inputs/edition1/paper/main.tex`, Audited Unblinded in Phase B)

| # | Result (`\label`) | Lines | Phase B Verdict | F/SG/LRG/FS/ES | Hostile Verification Summary |
|---|---|---:|---|---|---|
| 1 | **Theorem 1** (`th:main`) — Rigidity of the exterior dipole | 99–113, 737–747 | **PROVED** | 0/0/0/0/0 | Kepler $\mathrm{SO}(4)$ averaging on $0\le t\le S/\delta$ with $\|f_\delta-f_*\|_{L^2}\le L\delta$ and $o(\delta^2)$ transport error; permits crossing population, arbitrary core degrees, grazing orbits, and weakened spherical-density non-Kepler vacuum hypothesis; forces strong $L^2([0,S]\times\mathbb{R}^3)$ convergence to stationary radial exterior field. |
| 2 | **Corollary 2** (`cor:finite`) — Finite weak-test detection of $\ell\ge 2$ | 115–134 | **PROVED** | 0/0/0/0/0 | $\mathrm{SO}(3)$-invariant compact exhaustions + $P_{\ge 2}=I-P_0-P_1$ countable dense family + weak compactness contradiction against Thm. 1; properly disclaims effective count. |
| 3 | **Theorem 3** (`th:examples`) — Screened dipole pairs, irreducible $O(\delta^2)$ defect, & formula **(1.4)** (`eq:der`) | 143–170, 749–958 | **PROVED** | 0/0/0/0/0 | Exact interior/exterior screening of both pairs; connected positivity $\{E<E_b\}$; moving-cutoff $C^1$ launch convergence + $O(\delta)$ in $L^\infty$; repeated $O(\delta)$ fitted gaps; irreducible $O(\delta^2)$ integrated transport defect over one slow period; uniform moduli across subsequential limits validating $\lim_{s\downarrow 0}\limsup_{\delta\downarrow 0}$ in (1.4); exact torque split $(-p/15+3/15)=(3-p)/15$ giving nonzero $r^{-2}$ ($p=1$) vs zero $r^{-3}$ ($p=3$) quadrupole derivatives; fitted gap $d_{\rm fit}\ge c s\delta$ on $[s/\delta,2s/\delta]$. |
| 4 | **Lemma 4** (`lem:freq`) — Frequency levels | 218–290 | **PROVED** | 0/0/0/0/0 | Real-analyticity of $(P_r,\Delta)$ on crossing domain despite $r=R$ (since $w_r^2>0$ at $R$); circular, radial ($J\downarrow 0\implies\Delta\to\pi$), grazing ($J\uparrow J_b\implies\Delta\to 2\pi$), and unbound limits verified. |
| 5 | **Proposition 5** (`prop:strong`) — Strong convergence of moments in vacuum | 293–420 | **PROVED** | 0/0/0/0/0 | Fourier strip/complement splitting, zero-row BV compactness, unbound $L^1_\tau$ convergence via positivity on $\mathcal{V}$, weak-strong product passage, and averaged $\mathrm{SO}(4)$ bracket (2.6) preserving $J\,dJ\,d\mu_{\mathrm{SO}(3)}$. |
| 6 | **Lemma 6** (`lem:core`) — Transmission | 431–475 | **PROVED** | 0/0/0/0/0 | Evenness of core response; Hardy positivity via $y=U_*'>0$ and logarithmic cutoffs kills odd $\ell\ge 3$; focus cancellation $\Pi(\theta/r^2)=0$; even multipole formula (3.3). |
| 7 | **Lemma 7** (`lem:three`) — The third angular degree | 496–565 | **PROVED** | 0/0/0/0/0 | $H_2$ degree-3 projection (3.4); exact $H_4$ coefficients $(3/8, 9/16, -3/16)$; weight $-3$ ratio $-7/2$ cancels $-7/J$ yielding $v_3=ev_0$; weight $-1$ forces $J^4 v_0$ affine in $e^2\implies v_0=v_3=0\implies B_1=D_1=0$. |
| 8 | **Lemma 8** (`lem:rad`) — Radial formulas | 615–659 | **PROVED** | 0/0/0/0/0 | $(2+d\partial_d)Tf=Sf$, $G_J=-(J/M)K$, $h=-(d/a)H$, dipole pairing (4.4) with exact sign and $4\pi/3$ cancellation. |
| 9 | **Proposition 9** (`prop:sat`) — Saturation | 661–735 | **PROVED** | 0/0/0/0/0 | Exact derivative $\partial_d(d^2 P_\epsilon)$, $\{|H|\ge\eta\}$ cutoff, nonpositive grazing term in (4.7), completed square (4.8)–(4.9), two-sided Gronwall on $[d_0,d_+)$, and double Fatou contradiction. |

---

## 4. Blind-vs-Unblinded Diff

| Dimension | Phase A (Blind, Frozen `16:48:31Z`) | Phase B (Unblinded) | Diff / Assessment |
|---|---|---|---|
| **Edition 2 Mathematical Verdict** | **0 F / 0 SG / 0 LRG / 4 FS / 6 ES** — PASS | **0 F / 0 SG / 0 LRG / 4 FS / 6 ES** — PASS | **ZERO DIFF.** Unblinding confirmed every blind finding and surfaced zero missed mathematical defects. |
| **Comparison with Internal `verify/AUDIT.md` (Edition 2)** | Independently checked all 14 results + 3 fresh Python scripts; flagged 4 minor FS + 6 minor ES | `verify/AUDIT.md` (same-family Codex internal review: Readers Filament, Bare, Exterior) reports 0 F/SG/LRG, explicitly labels itself non-independent, and notes 9 lines of final precision edits after the 1,457-line pass | **Full mathematical agreement.** Independent blind audit adds 4 minor FS / 6 minor ES polish notes not listed in `verify/AUDIT.md` (none affecting proof validity). |
| **Archived Edition 1 (`verify/inputs/edition1/`)** | Intentionally **UNOPENED** in Phase A (located inside `verify/inputs/`); noted strictly from `\bibitem{first}` in `paper/main.tex` | Full line-by-line audit of `verify/inputs/edition1/paper/main.tex` + `STATUS.md` + `verify/AUDIT.md`: **0 F / 0 SG / 0 LRG / 0 FS / 0 ES**; full agreement with Edition 1's `verify/AUDIT.md` | **Clean separation of phases**; complete verification of all prompt-referenced Edition 1 results in Phase B. |
| **Diagnostics & Replay** | Not opened in Phase A; 3 completely independent blind Python scripts written from `paper/main.tex` alone | Package diagnostics (`exact.py` 38 pairs, `numerical.py` 26 pairs) + `reproduce.sh` pass byte-for-byte on both Edition 2 and Edition 1; negative mutation controls fail as designed | **Full cross-confirmation** between independent blind Python checks and package diagnostics. |

---

## 5. Independent Blind Python Verification Summary (Phase A)

All blind scripts were authored from `paper/main.tex` alone and run single-threaded (`OMP/OPENBLAS/MKL/NUMEXPR_NUM_THREADS=1`, `VECLIB_MAXIMUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit dir, non-unit $M=1.7$):

1. [scripts/blind_verify_kepler_dipole.py](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_ultra_dipoles_gemini_20261220/scripts/blind_verify_kepler_dipole.py) ([log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_ultra_dipoles_gemini_20261220/logs/blind_verify_kepler_dipole.log)):
   - `eq:volume` 6D Jacobian across 25 random points & random $M$: max rel err **`6.551e-09`**.
   - Orbit averages & first spatial moment: max err **`5.358e-15`** / **`6.855e-15`**.
   - Direct 3D velocity integration vs `eq:abel` (4-annulus cloud, $\beta=5/4$ edge at $Q=7.0$, nonzero $\sigma_1$): max rel err **`2.919e-10`** ($\rho_0$) and **`8.606e-09`** ($\rho_1$); interior/inter-band/exterior dipole screening $\le \mathbf{7.51\times 10^{-10}}$; 3D Newtonian convolution rel err $\le \mathbf{1.10\times 10^{-8}}$.
   - `eq:avg` ($G, G_J, \eta$): max rel err **`9.65e-15`** ($G$), **`1.75e-06`** ($G_J$), **`3.02e-06`** ($\eta$, exact sign).
   - `eq:powers`, `eq:bounds`, $C^{2,1/4}$ regularity across $Q$, cutoff $C^1$ scaling $\xi^{-5/4}$, and Corollary 11 across $\beta\in\{1.10,1.25,1.50,1.80\}$: **ALL PASS**.
2. [scripts/blind_verify_brackets_early_cubic.py](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_ultra_dipoles_gemini_20261220/scripts/blind_verify_brackets_early_cubic.py) ([log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_ultra_dipoles_gemini_20261220/logs/blind_verify_brackets_early_cubic.log)):
   - SymPy 1.14.0 exact **`0`** residual for all brackets (`{L,L}`, `{L,e}`, `{e,e}`, `{u,J}=w`, `{u_i,u_j}=0`), `eq:motion`, `eq:drift`, Theorem 12 Haar average ($-1/15+3/15=+2/15$), `eq:cubic` ($\frac{3(s+2)}{8}$), radial $\ell=3$ Poisson ($+\Delta U=+4\pi\rho$), `eq:circle` ($\frac{15 C a_0^3}{8J}T_1(n,n,\cdot)\times n$), and exact 14 critical normals (6 axes + 8 diagonals).
   - Full 6D Kepler + $\delta V_\ell(\tau)$ rotating-dipole ODE (80 orbits, DOP853): matches secular `eq:drift` $\Delta d$ to rel err **`5.111e-05`**.
   - Raw 6D Cartesian bracket $\int\{\Pi\Phi,V_{\ell^0}\}h_0\,dz$ vs Theorem 12 formula: **exact sign**, rel err **`5.891e-06`**.
   - Lane–Emden $k=2$ scaled star `eq:scaled`: density rel err **`3.151e-15`**, core Casimir cost $= O(\delta^2)$.
   - 4-copy cubic screening: interior/exterior $|W_3/(Cr^3)| \le \mathbf{5.02\times 10^{-16}}$, gap $W_3/r^3$ matches $C$ to **`0.00e+00`**; full 6D circular-orbit ODE matches `eq:circle` to rel err **`8.02\times 10^{-5}`**.
3. [scripts/blind_verify_budget_and_edge_trap.py](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_ultra_dipoles_gemini_20261220/scripts/blind_verify_budget_and_edge_trap.py) ([log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_ultra_dipoles_gemini_20261220/logs/blind_verify_budget_and_edge_trap.log)):
   - `eq:budget` polarization exact to **`1.89e-16`–`7.28e-16`**; `eq:budget0` virial equivalence exact to **`8.444e-13`**.
   - Proposition 10 residence scaling verified for $\beta<2$ and logarithmic blow-up confirmed at $\beta=2$; direct secular ODE integration verifies forbidden $q>Q$ escape when Lemma 9's orientation bound is violated.

---

## 6. Isolated Reproduction & Negative Controls (Phase B)

Copied target into isolated `replay/frontier_c_ultra_closure_attempt/` inside the audit directory and executed both reproduction scripts with `TMPDIR` inside the audit directory and single-threaded BLAS:

1. **Edition 2 Replay (`sh verify/reproduce.sh --with-inputs`)** — [logs/replay_edition2.log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_ultra_dipoles_gemini_20261220/logs/replay_edition2.log), exit code **`0`** (4 s):
   - Closed inventory: **`PASS 93 files including 81 archived inputs, verbatim contract and pending receipt`**
   - Diagnostics & paired controls: **`PASS exact diagnostics and paired controls`** (38/38 pairs) and **`PASS numerical diagnostics and paired controls`** (26/26 pairs), byte-identical to archived logs
   - Fresh TeX builds: **`PASS first three passes, stable aux, clean final log`** and **`PASS second three passes, stable aux, clean final log`** (0 final warnings/overfull/underfull/undefined refs)
   - PDF byte identity: **`PASS cmp on both fresh PDFs and the archived PDF`** (`7e8f2dedbf3a4b25197f205826e9c65e94a9566526488e2b360d98d8c6d14557`)
2. **Archived Edition 1 Replay (`verify/inputs/edition1/verify/reproduce.sh --with-inputs`)** — [logs/replay_edition1.log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_ultra_dipoles_gemini_20261220/logs/replay_edition1.log), exit code **`0`** (4 s):
   - **`PASS 46 files including 34 archived inputs, verbatim contract and pending receipt`**, all 25 exact + 12 numerical pairs & controls, 0 final TeX warnings, **`PASS cmp on both fresh PDFs and the archived PDF`**.
3. **Negative Mutation Controls** (on separate disposable copy `replay/neg_control/`, deleted afterward):
   - Added stray file `stray_file.txt` $\implies$ **`FAIL unlisted or missing files ['stray_file.txt']`** ([logs/neg_ctrl_extra.log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_ultra_dipoles_gemini_20261220/logs/neg_ctrl_extra.log))
   - Appended 1 byte to `paper/main.pdf` $\implies$ **`FAIL SHA256 paper/main.pdf`** ([logs/neg_ctrl_pdf.log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_ultra_dipoles_gemini_20261220/logs/neg_ctrl_pdf.log))

---

## 7. Zero Rung 7 / Frontier C Overclaiming Audit

Inspected `paper/main.tex` (Abstract, Section 1, Section 9), `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, and archived Edition 1's `STATUS.md` and `paper/main.tex`:
- **Status honesty:** Every file explicitly declares **"Frontier C and Rung 7 remain OPEN"**.
- **Seven-clause honesty:** `STATUS.md` explicitly marks **Clause 6** (common compact box over the entire future) as **Open** and **Clause 7** (two late sequences on each orbit with an absolute fitted force gap) as **Open**, explicitly stating **"There is no C-POS conclusion."**
- **Mathematical caveats:** `paper/main.tex` explicitly states that departure from the comparison family is compatible with convergence to a different equilibrium, does not establish a second returning sequence, and gives no uniform future confinement bound.
- **Receipt status:** `milestone.json` is strictly local (`"unfiled": true`, `"review": {"status": "pending"}`) with zero shared-registry mutation.
- **Verdict:** **ZERO Rung 7 overclaiming.**

---

## 8. UTC Audit Timeline & Cryptographic Hash Invariance Proof

### UTC Timeline ([logs/timeline_utc.log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_ultra_dipoles_gemini_20261220/logs/timeline_utc.log))
| Timestamp (UTC) | Event |
|---|---|
| `2026-12-20T16:09:59Z` | `START_HASH_PIN` initiated (94 target files) |
| `2026-12-20T16:10:01Z` | `START_HASH_PIN_DONE` (`hashes/START_SHA256.txt`, `hashes/START_STAT.txt`) |
| `2026-12-20T16:10Z–16:48Z` | **Phase A (Strictly Blind):** full line-by-line read of `paper/main.tex`, 2 parallel hostile audit subagents + 1 blind Python verification subagent (3 scripts) |
| `2026-12-20T16:48:31Z` | `BLIND_FREEZE_START` / `BLIND_FREEZE_DONE` (`blind/BLIND_VERDICTS.md` + 3 blind scripts & logs hashed into `hashes/BLIND_FREEZE_SHA256.txt`) |
| `2026-12-20T16:48:41Z` | `PHASE_B_UNBLIND_START` (strictly 10 s after blind freeze) |
| `2026-12-20T16:49:17Z` | `ISOLATED_REPLAY_START` (Edition 2 copy & replay) |
| `2026-12-20T16:49:21Z` | `ISOLATED_REPLAY_ED2_DONE` (PASS, exit 0) |
| `2026-12-20T16:49:30Z` | `ISOLATED_REPLAY_ED1_START` (Archived Edition 1 isolated replay) |
| `2026-12-20T16:49:34Z` | `ISOLATED_REPLAY_ED1_DONE` (PASS, exit 0) |
| `2026-12-20T16:49Z–17:13Z` | Negative mutation controls + full line-by-line Phase B audit of archived Edition 1 |
| `2026-12-20T17:13:51Z` | `END_HASH_PIN_START` |
| `2026-12-20T17:13:52Z` | `END_HASH_PIN_DONE` (`cmp` confirms 100% START == END invariance) |

### Cryptographic Hash & Stat Invariance Proof
- **Target files covered:** **94 / 94** files in `recurrence/frontier_c_ultra_closure_attempt/`
- **`cmp hashes/START_SHA256.txt hashes/END_SHA256.txt`:** **EXIT 0 — 100% IDENTICAL**
  - `START_SHA256.txt` SHA-256: `163de4f6d3f41d3709a6c77d67c3b69aa50ec16735c8c71f611b3356d9281b88`
  - `END_SHA256.txt` SHA-256: `163de4f6d3f41d3709a6c77d67c3b69aa50ec16735c8c71f611b3356d9281b88`
- **`cmp hashes/START_STAT.txt hashes/END_STAT.txt` (size, mtime, mode):** **EXIT 0 — 100% IDENTICAL**
  - `START_STAT.txt` SHA-256: `1f2cc55910666d4d24a3980523b06578e05b4f3533df495914fd8cfc6bae74fa`
  - `END_STAT.txt` SHA-256: `1f2cc55910666d4d24a3980523b06578e05b4f3533df495914fd8cfc6bae74fa`
- **Blind Freeze Anchor (`hashes/BLIND_FREEZE_SHA256.txt`):**
  - `BLIND_FREEZE_SHA256.txt` SHA-256: `e99b54b921f0e0f6c039c0b46b1ce12c836da805af852e7c86620b76aa35f6fd`
  - `blind/BLIND_VERDICTS.md` SHA-256: `4fe9a01bc59645f7252e8f0b3fb3a4ea11d2fb8e4ebfc552aa3569daf81e3147`
- **Isolation Compliance:** Zero `git` commands executed; zero `/tmp` files written (`TMPDIR` pinned inside audit directory throughout); zero shared registry/handoff updates; target and all sibling directories strictly untouched.
