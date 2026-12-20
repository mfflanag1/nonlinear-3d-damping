# STRICT BLIND HOSTILE CROSS-MODEL AUDIT REPORT — Frontier C (`23C`)

- **Target Package:** `recurrence/frontier_c_c1_nondini_connected_bridge/` (*Non-Dini shells on a half-line and the cost of a positive bridge*)
- **Producer Audited:** Codex (Frontier C, `23C`, 20 December 2026)
- **Independent Auditor (3rd Model Family):** Gemini Neon (XHigh) (coordinator + two parallel blind hostile read-only subagents for Sections 1–4 and Sections 5–6/`geometry.tex` + independent single-threaded blind Python verification)
- **Audit Directory:** `/Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_23c_nondini_bridge_gemini_20261220/`
- **Overall Verdict:** **PASS — MATHEMATICALLY SOUND & REPRODUCIBLY VERIFIED (0 Fatal, 0 Serious Gaps; 4 Local Rigor Gaps, 4 Formal/Statement Slips, 4 Editorial/Style Notes; 0 Rung 7 overclaiming; 100% target hash/stat invariance).**

---

## 1. Explicit Severity Counts (Blind vs. Final)

### Taxonomy
- **F (Fatal):** Mathematical error invalidating a stated result or creating an unrepairable proof breakdown.
- **SG (Serious Gap):** Substantive proof gap, wrong sign/exponent/constant, or missing essential hypothesis requiring nontrivial repair.
- **LRG (Local Rigor Gap):** Localized justification inaccuracy or compressed proof step cleanly repairable in 1–2 sentences without altering any result.
- **FS (Formal / Statement / Scope Slip):** Minor statement wording ambiguity, omitted standing regularity hypothesis, or inherited target-class hypothesis.
- **ES (Editorial / Style):** Minor wording precision or symbol overloading with zero mathematical effect.

| Severity | Blind Count (Frozen `17:11:37Z`) | Final Count (Unblinded) | Delta |
|---|---:|---:|---:|
| **F** (Fatal) | **0** | **0** | 0 |
| **SG** (Serious Gap) | **0** | **0** | 0 |
| **LRG** (Local Rigor Gap) | **4** | **4** | 0 |
| **FS** (Formal / Statement / Scope Slip) | **4** | **4** | 0 |
| **ES** (Editorial / Style) | **4** | **4** | 0 |

---

## 2. Full Result-by-Result Verification Table (All 15 Numbered Results + All 24 Labeled Equations)

| # | Label & File | Result Statement Summary | Blind Verdict | Final Verdict | Key Adversarial Checks Passed | Findings |
|---|---|---|---|---|---|---|
| **Thm 1** | `\label{main}` (`main.tex`, `motion.tex`) | Half-line counterexamples for every continuous increasing concave non-Dini $\mu$ on every pure contract star $1<k<7/2$: (1) detached fixed-star $C^{1,\mu}$ shell; (2) connected mass-matched zero-moment single-box orbit with common modulus $C(\mu(h)+h^\nu)$ (and $C^{1,\mu}$ smallness when $h^\nu=o(\mu(h))$); lower modulus $c\mu(h)$; $f(t)\to Q$ in $C^1$; force error $\le C_N(1+t)^{-N}$ and late fitted gap $\ge \exp(-\sqrt{T_j}\log^2 T_j)$ | **VERIFIED** | **VERIFIED** | Non-Dini concave $\mu$ properties (incl. $1/\log\log(e^e+1/h)$, inverse-log powers $\gamma\in(0,1]$, flat-topped $\mu$); necessity & sufficiency of $h^\nu=o(\mu(h))$ for $1<k<2$; lower modulus $c\mu(h)$; optimal radial fitting via $\rho_1*\rho_2$ & Newton shell theorem; time reversal & $\lambda_0^{-5/2}$ scaling; Clause 7 honestly marked failed | Inherits Lemmas 3, 6, 7, 8 & Props 4, 9 |
| **Cor 2** | `\label{tag}` (`main.tex`, `motion.tex`) | Launch-only variant keeping connected launch bounds, support, mass, center, momentum, positivity set, and entire field, with $\|\nabla_{x,v} f(t)\|_\infty \asymp 1+t$ | **VERIFIED** | **VERIFIED** | Exact transport via $W_{t'}^Y(z(t'))=\Phi_{t'-t}W_t^Y(z(t))$; $180^\circ$ rotation $O_x\in SO(3)$ about $\hat x$ commutes with $W_t^Y$ and negates $\mathbf j\perp x \implies \rho_g\equiv 0$; inversion $(-x,-v) \implies$ zero momentum; $P_3(u)=(5u^3-3u)/2$ zero angular momentum option; Jacobian $\pa(r,p)/\pa(\varphi,E)=1/\Omega\neq 0$ rules out turning-point singularity in $\cos\varphi$; $C^2$ launch bound $O(\sigma)$ | None |
| **Lem 3** | `\label{steady}` (`equilibria.tex`) | Self-consistent equilibrium $Q$ with aligned cusp and optional atmosphere ($\eta\ge 0$); $V\in C^4$ on bounded sets; exact core $f_*$ for $\eta=0$; connected $\{E<E_2\}$ for $\eta>0$; \eqref{mean} with $\theta=\min(\nu,1/2)$ | **VERIFIED** | **VERIFIED** | \eqref{period} $-A''(s)=\frac12(4\pi\rho+m/r^3)$ & simplex continuity through circular/radial orbits; penetrating-orbit derivative bound $2(E-V_*)-m/r \ge M/R-2|E_{\rm phys}|$ & \eqref{atm} ($0.65\omega<\Omega<0.85\omega$); strict monotonicity of $r m(r) \implies$ unique radial well; $W^{2,1}$ mollification of $H$ + \eqref{transverse} + radial ODE $\implies V\in C^4$ (even $C^\infty$ near $r=0$); \eqref{mean} $O(\sqrt h)$ strip/concavity split; \eqref{scale} exact | **LRG-2**, **ES-1** |
| **Prop 4** | `\label{modes}` (`poles.tex`) | Infinitely many radial growing linearized modes $\lambda_j=g_j-i\omega_j$ ($g_j\downarrow 0, \omega_j\to\omega$), nonzero $C^1_x$ fields, nonzero first-harmonic coupling at $\omega$, shell-only for $\eta=0$ | **VERIFIED** | **VERIFIED** | \eqref{response} exact $16\pi^3$ & positive sign at frequency minimum ($\Omega_E<0$ flips orientation); \eqref{coercive} exact Antonov/Picone proof with $G_0=r^3 w^3$, $B_0=3(V'/r+4\pi\rho_Q)/(r^2 w^3)$, ratio $\le 3/4$ on core; detached orthogonal block split in $ru'$; exact kernel $-\sin\varphi(r)/(\pi r)$ & infinite rank of $A_0$; \eqref{split}, \eqref{err}, \eqref{small} $D_y=\mu(y)/y$ comparison without regular variation; \eqref{deriv} & finite Schur-complement winding homotopy; $L^2\to L^6\to C^0\to C^1$ bootstrap | **LRG-3**, **ES-4** |
| **Prop 5** | `\label{linear}` (`poles.tex`) | Dini-side linear exclusion of growing radial modes near $\omega$ (and at all frequencies in the isolated shell block) | **VERIFIED** | **VERIFIED** | Dual bound $C/m$ from $\sin(m\varphi)/m$ & orbit difference $C\min(m^{-1},\sqrt h)$; symmetric Cauchy subtraction $\le \pi$; $\int_0^1 \min(m^{-2}, m^{-1}\sqrt h)\,dh/h = O(m^{-2}\log(2m))$ summable | **FS-2** |
| **Lem 6** | `\label{line}` (`inverse.tex`) | Real linear right inverse $\mathcal R_\alpha$ of $I-\LL$ on continuous $|\cdot|_\alpha$ histories for some $\alpha\in[a_1g, a_2g]$, norm $\le \exp(C D(g))$, $D(g)=g^{-1}\log^3(1/g)$, independent of $t_b$ | **VERIFIED** | **VERIFIED** | Radial gradient identity $4\pi\int(|ry'|^2+2|y|^2)dr = 16\pi^2\|\rho_h\|_2^2 \implies \|ry\|_{H^1(0,R_b)}\le C\|h\|_{\mathcal Z}$; $s_{n+1}(B_1A)\le C/n$ & \eqref{kf}; \eqref{trace} via unitary spectral partition + Parseval squared resolvent average; Jensen + Blaschke + Poisson zero-avoiding circle $r_0\in[e^{-a_2g},e^{-a_1g}]$; Woodbury & Weyl inverse bound; two-sided Fourier convolution $c_m-r_0 V c_{m-1}=\delta_{m,0}I$ with 2 IBP; free-group Duhamel + $L^2\to L^6\to C(\KK)\to X$ bootstrap | **LRG-1**, **ES-2**, **ES-4** |
| **Lem 7** | `\label{flow}` (`motion.tex`) | Polynomial growth of $D^j\Phi_s$ ($1\le j\le 3$); volume-preserving pullback $W_t^Y$; exact transport $f_Y=q_0\circ W_t^Y$; \eqref{expand}; $C^2$ closeness to identity | **VERIFIED** | **VERIFIED** | Equivariance $D\Phi_{nT}=O^n M_z^n$; 4 integrals rank 4 on noncircular regular points; 2D kernel spanned by $X_H$ & $\xi_{\mathbf j}$ (independent even at turns); Schur unitary triangularization $\|M_z^n\|\le C(1+|n|)^5$; density/continuity extension + $D^2, D^3\Phi_s$ variations using $V\in C^4$; $u_Y$ & \eqref{expand} signs exact | **LRG-4**, **FS-1** |
| **Lem 8** | `\label{nonlin}` (`motion.tex`) | Nonlinear difference \eqref{lip} $\|\NN(Y)-\NN(Z)\|_X \le C(d_t(Y)+d_t(Z))^\theta d_t(Y-Z)$; exact solutions satisfy $\|Y(t)\|_{C^2_x} \le C d_t(Y)^\theta$ | **VERIFIED** | **VERIFIED** | Chain rule $\nabla q_0\cdot L_t Y = \int_0^\infty U(s) B_1 Y(t-s)\,ds$ exact sign; \eqref{lip} via \eqref{mean}; radial $C^1$ density ($\rho'(0)=0$) $\implies$ Cartesian $C^2_x$ field extending by $0$ at $x=0$ | None |
| **Prop 9** | `\label{step}` (`motion.tex`) | Adding a slower mode to exact $Y^0$ gives exact $Y^1$ arbitrarily close in $[\cdot]_{m_1}$ with exponential past bound and peak contrast \eqref{peak} $\ge 4\exp(-\sqrt T \log^2 T)$ at selectable $T=B_*D+D/g$ | **VERIFIED** | **VERIFIED** | $\|Z_g\|_X \le C g^{-3}$ 3-step bootstrap; contraction \eqref{contraction} in $|h|_\alpha\le b$ via $(1+\theta)g>\alpha$ & right inverse; Picard continuation + Gronwall along NEW flow against uniform $\|\nabla_v f^0\|_\infty$; energy + exact $J$ box bootstrap; $\phi$-averaging & exact asymptotic $\sqrt T\log^2 T / D \sim 4\log^{1/2}(1/g)\to\infty$ | None |
| **Thm 10** | `\label{vacuum}` (`bridge.tex`) | Fixed trapped connected launch with radial density has long-window mean distance \eqref{cost} $\ge d_*$ to any radial detached target family with gap $[a,b]$ and matching mass (and unequal-mass compact targets) | **VERIFIED** | **VERIFIED** | Cross-term centering; \eqref{collar} via monotonicity of $m(t,r)$; decreasing multiplier $b_0$ (+1 on $r\le u$, -1 on $r\ge w$) has $b_0'p^2$ supported ONLY on $(u,w)$ and absorbed into $-C\mathbf 1_{u<r<w}$; $m_B>0$ gives $T_*=4V_b/c$ independent of $m_B$; $m_B=0$ connectedness low/high split without $r=0$ singularity | **FS-4** |
| **Cor 11** | `\label{sharp}` (`bridge.tex`) | Sharp linear scaling $\asymp m_B\downarrow 0$ of \eqref{cost} uniformly over windows for connected solutions vs. detached equilibrium target | **VERIFIED** | **VERIFIED** | $O(\eta)$ $C^2$ potential & $L^\infty$ density shift (including $\lambda_0$ rescaling); turning-point separation $J^2\le m_c R_{\rm core}$ vs $J^2\ge m_c R_{\rm inner}$; atmosphere circular orbit at $r\approx 2R$ below $E_1 \implies m_B\asymp \eta$; common $T_*$ | None |
| **Prop 12** | `\label{neck}` (`geometry.tex`) | Launch-only derivative cost \eqref{neckcost} $d(t)\ge c(1+\|\nabla_{x,v} f(t)\|_{p_0})^{-5/(1-5/p_0)}$ for $5<p_0\le\infty$ without any symmetry | **VERIFIED** | **VERIFIED** | Inner-regular compact path-connected $K\subset\{f(0)>0\}$; 3 compactly supported cutoffs force $K_t$ to cross every 5D slice $S_r\times\R^3$; ray-averaging kernel $C|y|^{-4}$ on 5-ball has $L^{p_0'}$ norm $O(h^{1-5/p_0})$ ($4p_0'<5\iff p_0>5$); slice mass $\ge ch^5$; Chebyshev on $[u,w]$; non-radial spherical-gap target extension exact | None |
| **Prop 13** | `\label{torque}` (`geometry.tex`) | Nonsymmetric accumulated torque $\implies$ \eqref{cost} on late long intervals; unconditionally $\int_0^\infty d(t)^q dt = \infty$ for all $0<q<2/5$ | **VERIFIED** | **VERIFIED** | Centering $|b|\le Ce$ via conserved zero first moments + $\|\nabla G\|_2=4\pi\|\rho_{\rm targ}\|_2\le C$; log-Lipschitz field modulus $Ch(1+|\log h|)$; ball-averaging interpolation $C(h^\alpha+eh^{-3/2})\implies Ce^q$ ($\alpha/(\alpha+3/2)\uparrow 2/5$); $x\times G\equiv 0 \implies$ torque $\le C d(t)^q$; uniform $J(t)\to J_\infty$; non-radial $\dot p=J^2/r^3+\hat x\cdot F_f$; Jensen concavity for $x^q$ ($0<q<1$) | **ES-3** |
| **Prop 14** | `\label{return}` (`bridge.tex`) | Primary resonance hyperbolic fixed point ($I=I_0+O(a)$, stable multiplier $1-c\sqrt a+o(\sqrt a)$) and exponential gradient growth \eqref{stretch}; Paper 4A principal direction test | **VERIFIED** | **VERIFIED** | Canonical $(I,\varphi)$ with $I_E=1/\Omega$; $B(\varphi,I_0)=+\mathcal T c_1\sin\varphi$ exact; IFT fixed point; eigenvalues $1\pm\sqrt{aDb_1}+o(\sqrt a)$ & stable vector $(1,-\sqrt{aDb_1}/D+o(\sqrt a))$ numerically verified to 5 digits; sine test $c_1=-\frac1\pi\int V_1'\sin\varphi\,dr$; Perron–Frobenius positivity & simplicity of $A_{\rm Kep}$ on nested Kepler ranges & unused-$J$ sine test | **FS-3** |
| **Cor 15** | `\label{ordered}` (`bridge.tex`) | Density return on $H^\dagger$-ordered spherical confined launches forces $f(T)=f(0)$, ruling out periodic fields of Prop 14 | **VERIFIED** | **VERIFIED** | Energy conservation + $\rho(T)=\rho(0)\implies$ equal $H^\dagger$ integral; radial area preservation in $8\pi^2 J\,dJ\,dr\,dp$; Fubini in $p$ gives 2D $(r,p)$-area zero for $\{H^\dagger=E_\lambda\}$ unconditionally (at most 2 values of $p$ per $r$); layer-cake excess $\int_{A_T\triangle A_0}|H^\dagger-E_\lambda|\,dr\,dp=0 \implies f(T)=f(0)$ everywhere | None |

**All 24 Labeled Equations Verified Exact:**
`(1.1) nd`, `(1.2) signal`, `(2.1) period`, `(2.2) transverse`, `(2.3) atm`, `(2.4) law`, `(2.5) mean`, `(2.6) scale`, `(3.1) response`, `(3.2) coercive`, `(3.3) split`, `(3.4) err`, `(3.5) small`, `(3.6) deriv`, `(4.1) kf`, `(4.2) trace`, `(5.1) expand`, `(5.2) lip`, `(5.3) peak`, `(5.4) contraction`, `(6.1) cost`, `(6.2) collar`, `(6.3) neckcost`, `(6.4) stretch`.

---

## 3. Detailed Catalog of Findings (All 12 Minor Findings — 0 F, 0 SG)

### Local Rigor Gaps (LRG: 4)
1. **LRG-1 (`paper/inverse.tex`, lines 61–66, Lemma 6):** The text states that both subadditivity and the left/right multiplication bound $\Phi_n(ATB)\le\|A\|\|B\|\Phi_n(T)$ follow from the variational formula $\sup |\sum_{i=1}^n(Te_i,f_i)|$ over two orthonormal systems. While the inequality is completely true and subadditivity is immediate, left/right multiplication does not follow directly by substituting $\{Be_i\}$ and $\{A^*f_i\}$ because those systems need not be orthonormal (and $V(t)$ is non-unitary). *Fix:* Cite $s_j(ATB)\le\|A\|\|B\|s_j(T)$ from the rank-$(j-1)$ approximation characterization and sum over $j\le n$ (or invoke the closed unitary convex hull).
2. **LRG-2 (`paper/equilibria.tex`, lines 124–131, Lemma 3):** Two compressed steps in the equilibrium fixed-point proof: (i) global continuation of $B$ on $[0, R_b]$ without blowup uses $q,\rho_{\rm shell}\ge 0 \implies B'\ge 0 \implies B(r)\ge V_*(0)$, making $B\mapsto\int q(|v|^2/2+B)\,dv$ globally bounded on $[V_*(0),\infty)$; (ii) the contraction operates in the complete $C^2([0,R_b])$ metric using $\|B_1-B_2\|_{C^2}\le C\kappa\|V-W\|_{C^1}\le C\kappa\|V-W\|_{C^2}$. Both hold cleanly.
3. **LRG-3 (`paper/poles.tex`, lines 154–184, Proposition 4):** Section 3.3 sets $\kappa L(y_j)b_j=1$ and runs the cluster argument without explicitly stating "for sufficiently large $j$" up front; smallness of $y_j$ is required for $2y_j\le l$ in \eqref{deriv}, analyticity of the regular remainder on $|w|\le\rho_0$, $c_1\mu(y_j)<L(y_j)/2$ on the complementary block, and smallness of $\|E\|L^2/\mu(y_j)$. Uniqueness of $y_j$ also relies on $\mu(s)\ge s\mu(1)>0$ on $(0,l]$. All hold for large $j$.
4. **LRG-4 (`paper/motion.tex`, lines 88–92, Lemma 7):** Compressed transport justification for $f_Y = q_0\circ W_t^Y$: equating $\lim_{s\to-\infty} q_0(\Phi_{t-s}z_{\rm actual}(s))$ across two times $t_1, t_2$ requires noting that actual trajectories carrying $\supp f_Y$ remain inside the working domain of $W_t^Y$ (and outside trajectories do not enter). Follows in one sentence from the forward-from-$-\infty$ inverse $(W_t^Y)^{-1}$ constructed on lines 84–88 and $W_{t'}^Y(z(t'))=\Phi_{t'-t}W_t^Y(z(t))$ (lines 313–314).

### Formal / Statement / Scope Slips (FS: 4)
1. **FS-1 (`paper/motion.tex`, lines 36–37, Lemma 7):** *"If also the analogous polynomial integral of the $C^2_x$ norm is small, the maps are close in $C^2$."* Literally, this could be read as $\|W_t^Y - W_t^Z\|_{C^2}$ small (which would need $V\in C^5, Y\in C^3_x$). What the proof (`motion.tex:79`) proves and what all downstream steps (`motion.tex:125, 283, 288, 297`) use is that each map $W_t^Y$ is close **to the identity** in $C^2$.
2. **FS-2 (`paper/poles.tex`, lines 201–223, Proposition 5):** Two minor omissions: (i) implicitly assumes the equilibrium potential $V$ of the replaced Dini shell stays $C^2$-close to $V_*$ (automatic for the self-consistent equilibrium since $\|S\|_\infty\le 2\Delta\|\pa_\Omega S\|_\infty$); (ii) the integral on line 219 runs over $(0,1]$, implicitly taking the symmetric interval half-length $\le 1$ (any $[1,L_0]$ piece is absorbed into $C m^{-2}\|\pa_\Omega S\|_\infty$).
3. **FS-3 (`paper/bridge.tex`, lines 139–144, Proposition 14):** Does not explicitly state spatial regularity of $V_1$ (implicitly $V_1\in C^3$, or at least $C^2$, on the patch) or continuity in $t$ of the $o_{C^3}(a)$ error.
4. **FS-4 (`paper/bridge.tex`, lines 22–24 & 68–69, Theorem 10):** The unequal-mass remark's one-line proof (*"integrate the squared monopole difference outside the larger ball"*) uses $b=0$ centering, so it applies to the theorem's standing radial nonnegative target class (for non-radial compact targets, one adds $|b|\to\infty$ $L^2$-orthogonality).

### Editorial / Style (ES: 4)
1. **ES-1 (`paper/equilibria.tex`, lines 25–26):** The 2-simplex has area $1/2$, so the numerical bounds on $D=(-A)[a,s,b]$ carry a factor of $1/2$ relative to $-A''$.
2. **ES-2 (`paper/inverse.tex`, lines 52–53 vs. 75–78):** Symbol $R_b$ is used as spatial cutoff radius and then redefined as resolvent $(I-w(U+S_0))^{-1}$ inside the same proof.
3. **ES-3 (`paper/geometry.tex`, lines 35, 76; `paper/bridge.tex`, line 11):** Symbol $b$ is reused for the outer gap radius of $[a,b]$ and the translation vector $b\in\R^3$ in Proposition 13.
4. **ES-4 (`paper/poles.tex`, line 188; `paper/inverse.tex`, line 146):** Calling $F_h$ *"locally $H^1$"* is slightly understated since $F_h\in H^1(\R^3)$ globally for $\rho_h\in L^2_c(\R^3)$.

---

## 4. Independent Blind Python Verification (Phase A)

- **Script:** [blind_verify.py](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_23c_nondini_bridge_gemini_20261220/scripts/blind_verify.py) (single-threaded `OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit dir)
- **Log:** [blind_verify.log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_23c_nondini_bridge_gemini_20261220/logs/blind_verify.log)
- **Result:** **38/38 PASS, 0 FAIL in 0.53s**, independently verifying:
  - Concavity of $1/\log\log(e^e+1/h)$ on $(0, 0.05]$; \eqref{small} and \eqref{deriv} across $1/\log\log$, flat-topped $\min(0.25, 1/\log(e+1/h))$, and $(\log(e+1/h))^{-0.3}$; \eqref{mean} $O(h^{1/2})$ decay for $1/\log\log$.
  - Lane–Emden polytropes at $k=1.2, 2.0, 3.0$: \eqref{period} $-A''(s)$ to $\le 8\times 10^{-8}$; penetrating bound $-U_*\ge m/r$; \eqref{atm} penetrating radial frequency $\omega_{\rm pen}/\omega \in [0.7498, 0.7500] \subset (0.65, 0.85)$; \eqref{coercive} $B_0$ identity to $4.8\times 10^{-9}$ and core ratio $\le 0.7500$.
  - Lemma 6: $s_n(B_1 A)=O(1/n)$ on discretized radial operator ($\max_{n\le 50} n s_n = 4.176$); discrete Fourier convolution $c_m-r_0 V c_{m-1}=\delta_{m,0}I$ to $1.25\times 10^{-15}$.
  - Proposition 9 & Corollary 2: $\sqrt{T}\log^2 T/((D_*+1)D)$ divergence; $O_x$ reflection negating $\mathbf j$ while preserving $(E,J,p)$ to $10^{-14}$; $P_3$ zero angular momentum to $2.8\times 10^{-17}$.
  - Theorem 10, Propositions 12–14: positive multiplier margins; Kepler+perturbation RK4 period-map hyperbolic eigenvalues matching $1\pm\sqrt{aDb_1}+O(a)$ with relative error halving cleanly as $a\mapsto a/4$ (`0.02817 -> 0.01394 -> 0.00699`); Perron–Frobenius strict positivity, spectral gap (`0.9958`), and unused-$J$ sine test (`+0.0840`) for $A_{\rm Kep}$; exponents $5/(1-5/p_0)$, $2/5$, and $\lambda_0^{-5/2}$.

---

## 5. Phase B Unblinded Package, Diagnostics, Replay & Scope Audit

All unblinded files (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/AUDIT.md`, `verify/INPUTS.sha256`, `verify/reproduce.sh`, `verify/replay.py`, `verify/build.log`, `diagnostics/check.py`, `diagnostics/spectrum.py`, `diagnostics/flow.py`, `diagnostics/tests.log`) were read after the blind freeze.

- **Isolated Replay (`sh verify/reproduce.sh --with-inputs` in `replay/pkg/`):** **EXIT 0** ([replay_standalone.log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_23c_nondini_bridge_gemini_20261220/logs/replay_standalone.log)):
  - `43 payloads | 23 bundled inputs (standalone) | contract and pending local receipt OK`
  - `19 baselines passed, 19 broken variants rejected.` (all 19 fault controls exited with exact code `3` and designated `REJECT` line; byte-identical to shipped `diagnostics/tests.log`)
  - `23C | clean pdfLaTeX build` (`TeX Live 2026`, `Passes 3`, pass-2/pass-3 `.aux` identical, `final warnings and bad boxes 0`, `Pages 20`, text & grayscale raster margin/ink checks on all 20 pages, `Results 15 | equations 24`)
  - `Two independent builds agree with the shipped PDF and ledger.`
  - `17 package controls rejected with the expected failures.`
  - `PASS | no persistent writes | pending independent review`
- **Closed Hash Verification:**
  - Read-only `shasum -a 256 -c PACKAGE.sha256` on target: **43/43 OK** ([package_sha256_check.log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_23c_nondini_bridge_gemini_20261220/logs/package_sha256_check.log)).
  - Read-only `shasum -a 256 -c verify/INPUTS.sha256` against live sibling files in `recurrence/`: **23/23 OK** ([live_siblings_sha256.log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_23c_nondini_bridge_gemini_20261220/logs/live_siblings_sha256.log)).
- **Independent 3-Pass `pdflatex` Rebuild & Direct `cmp`:**
  - `AUX_PASS2_PASS3_IDENTICAL=YES`
  - `PDF_BYTE_IDENTICAL_CMP=YES` (`cmp` exit 0; SHA-256 `c7046d9f90f6dc885ad9cb3b04aedcb77f241f28bf3ec0e2358ce63cfe61fe3e` matching shipped `paper/main.pdf`)
  - `FINAL_TEX_WARNINGS=0`
- **Zero Rung 7 Overclaiming:** Verified across `paper/main.tex`, `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md`. Every document reproduces Contract line 3 verbatim, explicitly marks Clause 7 as **Fails**, states **"Rung 7 remains open"**, keeps `milestone.json` `"unfiled": true` and `"review": {"status": "pending"}`, and explicitly disclaims solving the two-sided, periodic, recurrent, or open-data problems.

---

## 6. Blind-vs-Unblinded Diff

- **Zero changes to any result verdict or severity count (`F=0, SG=0, LRG=4, FS=4, ES=4` unchanged from [BLIND_VERDICTS.md](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_23c_nondini_bridge_gemini_20261220/blind/BLIND_VERDICTS.md)).**
- **Equation-count clerical reconciliation:** `blind/BLIND_VERDICTS.md` enumerated 23 labeled equations (omitting `\label{contraction}`, eq. `(5.4)`, from the comma-separated list even though eq. `(5.4)` was explicitly verified in Proposition 9's blind audit). Unblinding `verify/build.log` confirmed `24` labeled equations (`1.1–1.2`, `2.1–2.6`, `3.1–3.6`, `4.1–4.2`, `5.1–5.4`, `6.1–6.4`), all 24 verified exact.
- **Comparison against author's `verify/AUDIT.md`:** None of our 12 independent minor findings (4 LRG, 4 FS, 4 ES) were previously identified in `verify/AUDIT.md`. Conversely, `verify/AUDIT.md` contains no mathematical claims that contradict our blind audit, and no new F/SG/LRG/FS/ES defects were introduced by the unblinded metadata, diagnostics, or replay harness.

---

## 7. UTC Audit Timeline

| Event | Timestamp (UTC) | Evidence |
|---|---|---|
| START target SHA-256 & stat pinned (44 files) | `2026-12-20T16:47:22Z` | [START_UTC.txt](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_23c_nondini_bridge_gemini_20261220/hashes/START_UTC.txt) |
| Blind verdicts frozen (before any unblinded read) | `2026-12-20T17:11:37Z` | [BLIND_FREEZE_UTC.txt](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_23c_nondini_bridge_gemini_20261220/hashes/BLIND_FREEZE_UTC.txt) |
| Phase B unblinding commenced | `2026-12-20T17:11:48Z` | [UNBLIND_UTC.txt](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_23c_nondini_bridge_gemini_20261220/hashes/UNBLIND_UTC.txt) |
| Isolated replay & independent PDF build started | `2026-12-20T17:12:29Z` | [REPLAY_START_UTC.txt](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_23c_nondini_bridge_gemini_20261220/hashes/REPLAY_START_UTC.txt) |
| Isolated replay & independent PDF `cmp` completed | `2026-12-20T17:12:41Z` | [REPLAY_END_UTC.txt](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_23c_nondini_bridge_gemini_20261220/hashes/REPLAY_END_UTC.txt) |
| END target SHA-256 & stat pinned & verified identical | `2026-12-20T17:17:14Z` | [END_UTC.txt](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_23c_nondini_bridge_gemini_20261220/hashes/END_UTC.txt) |

---

## 8. Cryptographic Hash & Metadata Invariance Proof

- **Isolation Guarantees Honored:** Zero `git` commands executed; zero `/tmp` files written (`TMPDIR` pinned inside audit directory; no shell here-docs); zero writes to target `recurrence/frontier_c_c1_nondini_connected_bridge/`, sibling directories, shared registries, or handoffs.
- **Target File Count:** 44 regular files (43 entries in `PACKAGE.sha256` + `PACKAGE.sha256`).
- **`cmp START_SHA256.txt END_SHA256.txt`:** Exit `0` (**100% BYTE-IDENTICAL**)
- **`cmp START_STAT.txt END_STAT.txt` (`mode`, `size`, `mtime`, `path`):** Exit `0` (**100% METADATA-IDENTICAL**)
- **Blind Freeze Integrity (`shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt`):** `blind/BLIND_VERDICTS.md: OK`, `scripts/blind_verify.py: OK`, `logs/blind_verify.log: OK`.

```text
a4e695f60e7d9ffcb21dc2046663d7e0a2807339bb04afbf359d44cd248131df  hashes/START_SHA256.txt
a4e695f60e7d9ffcb21dc2046663d7e0a2807339bb04afbf359d44cd248131df  hashes/END_SHA256.txt
3c86ecb61b5982ec3b1313d25b63f935f0e258089a042491164148654706b2a0  hashes/START_STAT.txt
3c86ecb61b5982ec3b1313d25b63f935f0e258089a042491164148654706b2a0  hashes/END_STAT.txt
9456950ffaa393d6a4c6c91a545ea5b7683df7bb2a29939343fcd8e6378b22c7  hashes/BLIND_FREEZE_SHA256.txt
db3a68469867be8a77cbd026495f476fd2d7b0358fb8678e8a3b73b00d7bf7b1  blind/BLIND_VERDICTS.md
c7046d9f90f6dc885ad9cb3b04aedcb77f241f28bf3ec0e2358ce63cfe61fe3e  paper/main.pdf (shipped == rebuilt)
```
