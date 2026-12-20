# STRICT BLIND HOSTILE CROSS-MODEL AUDIT REPORT — FRONTIER C / 22A (`frontier_c_k2_modulated_equilibrium_sharpness`)

- **Target Package (Strictly Read-Only):** `recurrence/frontier_c_k2_modulated_equilibrium_sharpness/` (61 files, Flagship `22A`: *Damping after equilibrium selection in a spherical star*, 20 December 2026)
- **Audit Directory:** `recurrence/independent_audit_frontier_c_22a_modulated_sharpness_gemini_20261220/`
- **Independent Auditor:** 3rd independent model family (Gemini, high-effort reasoning) auditing Codex draft
- **Protocol:** Two-phase strict blind-then-unblinded hostile audit; zero git commands; zero `/tmp` writes (`TMPDIR` confined to audit directory); zero edits to target, sibling packages, or shared registries.
- **Overall Verdict:** **PASS (CONDITIONAL ON DECLARED PROVISIONAL PROJECT IMPORTS — 0 Fatal Flaws, 0 Serious Gaps).** Every single one of the 13 numbered results (Theorems 1, 6, 9, 13; Propositions 2, 5, 7, 8, 12; Lemmas 3, 4, 10, 11) survived hostile line-by-line mathematical verification, fresh single-threaded symbolic/numerical verification on the exact $k=2$ ($n=7/2$) Lane–Emden star, and full isolated offline replay (`sh verify/reproduce.sh --with-inputs` + independent clean `pdflatex` rebuild with byte-identical PDF via `cmp`). Only minor local hypothesis/summary precision slips (`LRG`), quantifier/pullback clarifications (`FS`), and terse expositions (`ES`) were identified; none affects any theorem statement, quantitative exponent, or sign. **Zero Rung 7 overclaiming.**

---

## 1. Explicit Finding Counts (Blind Phase A vs. Final Phase B)

| Severity | Definition | Blind Phase A Count | Final Phase B Count | Net Change (Phase A $\to$ Phase B) |
|---|---|---:|---:|---|
| **F** | Fatal flaw / counterexample / broken proof | **0** | **0** | `0` (unchanged) |
| **SG** | Serious gap / unproved substantive step | **0** | **0** | `0` (unchanged) |
| **LRG** | Local repairable gap / hypothesis or summary omission | **5** | **3** | `-2` (`LRG-2` & `LRG-4` resolved/downgraded by bundled `[cut]` snapshot) |
| **FS** | Formal / misleading / quantifier / precision slip | **4** | **4** | `0` (all 4 confirmed) |
| **ES** | Editorial / terse justification / notation slip | **10** | **12** | `+2` (`LRG-2(a)` and `LRG-4` reclassified to `ES-11`, `ES-12`; `LRG-2(b)` retracted completely) |

> **Scope Caveat (Conditional Status):** As explicitly stated in `main.tex`, `STATUS.md`, `HANDOFF.md`, and `verify/AUDIT.md`, 22A's theorems are conditional on provisional upstream project manuscripts (`[cut]` Stream B v2, `[well]` 15A v2, `[sixteen]` 16A, `[twenty]` 20A v2, plus radial restrictions of 16D/17C in Proposition 8) and unvalidated spectral/period certificates (`(R)`, static gap $\|\M\|<1$, paired/central period signs, bottom-edge form bound). This audit verified the **internal completeness and correctness of 22A** and checked that every cited upstream theorem/lemma/proposition number and stated property matches the bundled frozen snapshots in `verify/inputs/`, without recursively auditing the proofs or certificates of those upstream manuscripts.

---

## 2. Full Result-by-Result Verification Table (All 13 Numbered Results)

| # | Result (`\label`, Page) | Source File | Blind Verdict | Final Verdict | Findings & Key Verification Notes |
|---:|---|---|---|---|---|
| 1 | **Theorem 1** (`th:positive`, p. 2) — Positive horizons | `main.tex` (proof `selection.tex`) | SOUND | **SOUND** | `FS-1`, `ES-7`. Verified $g(\beta)=\min\{\frac{1}{\beta-1},\frac{3}{\beta+3/2}\}$: $\beta=1 \to D_\delta n^2$, $\beta=3/2 \to D_\delta^{1-}$, $\beta=2 \to D_\delta^{6/7-}$, $\beta=9/4 \to D_\delta^{4/5-}$, $\beta=5/2 \to D_\delta^{2/3-}$ (strictly beating fixed-star $D_\delta^{1/\beta}$ across $[1,5/2]$). Middle term $d^2 t^\beta$ has strict power slack ($2/\beta > g(\beta)$) on $[3/2,5/2]$; Range 2 has strict slack $3/2-\beta > 0$ at $d^{-1}n^2$. Moving vacuum surface stays $C^{1,1}$ across $E=e_c$ with Lipschitz $q$ and common compact phase box. |
| 2 | **Proposition 2** (`lin:main`, p. 3) — Quadratic dynamic field | `linear.tex` | SOUND (1 LRG) | **SOUND (1 LRG)** | `LRG-1` (omission of $\|h_j\|_\infty\lesssim\delta$ from `linear.tex:231-236` summary, needed for line 395; discharged by bundled `[cut, Lem. 5]` or 1-line $j=1$ primitive fix), `ES-1`. Verified double IBP `\eqref{lin:two}`, splits $t^{25/42}, t/2 \to t^{-8/7}$, interpolations $59/35, 19/10$, persistence $5/3+\alpha/3-2/9 = 2+1/225 > 2+1/300$, and dyadic summation to $\delta^2\av t^{-1}\log(2+t)$. |
| 3 | **Lemma 3** (`lin:free`, p. 4) — Free estimate & thin collar | `linear.tex` | SOUND | **SOUND** | Verified $a_y, c_y \ge 0 \implies -\Omega_y = (-\Omega_a)a_y+(-\Omega_c)c_y \asymp 1$ uniformly up to circles/center; $y=|v|^2$ IBP, 3D Hardy on smooth $\mathcal O$, top shell $E=e_c$ trace bound using $\partial_\ell\Omega|_{E=e_c} > 0$ (verified numerically on $k=2$ Lane–Emden star), and collar bound `\eqref{lin:collar}`. |
| 4 | **Lemma 4** (`lin:inverse`, p. 5) — Integrable inverse kernel | `linear.tex` | SOUND | **SOUND** | Verified $(c-a)|\partial_c V_m(r)|$, zero boundary atoms in $\partial_y D_m$, kernel integral ratio $\lesssim r r'$ (verified numerically: max ratio $3.86$), $H^1_\xi(\mathrm{HS})$ scaling $O(\sqrt m)$, convergence $\sum m^{-2}\sqrt m$, and $t(\Gamma*V)$ half-line convolution. |
| 5 | **Proposition 5** (`prop:resid`, p. 9) — Quadratic residual removal | `residual.tex` | SOUND (2 LRG, 1 FS) | **SOUND (1 FS, 4 ES)** | `FS-2` ($K=1$ branch remark), `ES-2`, `ES-3`, `ES-4`, `ES-11` (formerly `LRG-2(a)`), `ES-12` (formerly `LRG-4`). Verified commutator `\eqref{comm}`, surface delta term $-w L' z_b|_{e_c-}\delta_{E=e_c}$ (exact sign), transfer before splitting, fixed-lag small-ball bound `\eqref{smallball}` ($\sqrt{b_1}+\av\tau^{-5/4}$), two-derivative identity `\eqref{double}` (zero boundary measure), $W_{\rm reg}$ collar cutoff, high-harmonic bound $Q/K$, and $T^{7/2}\delta^6 \lesssim_{\rm log} \delta^4 T^{3/2}$ closure. |
| 6 | **Theorem 6** (`th:quad`, p. 16) — Energy, drift & quadratic shift | `selection.tex` | SOUND (1 LRG) | **SOUND** | `ES-5`, `ES-6`, `ES-12`. Verified exact energy/virial identity $\mathscr E(f)=\mathscr E(G_t)-\frac12\|R\|_{\HH}^2$, $\|P\|^2-\|U_*\|^2=2\|U_h\|^2-2\|R\|^2$ (numerical virial err $2.13\times 10^{-9}$), scattering formula `\eqref{half}` and $(U_*,C_2^\infty)_{\HH}=\|U_h\|_{\HH}^2$ (independently cross-checked via exact identity $(1-\M)(rU_*'+2U_*)=U_*$, $J_{rU_*'+2U_*}\equiv 2$), late/initial drift directions, homology scaling $Q_h$ ($|\lambda_h-1|\lesssim d^{16/3}\log^{C_1}(2/d)$, $\|U_{Q_h}-U_*-C_2^\infty\|_{\HH}\lesssim d^3$), and distributional expansion $Q_h = f_*+a_2-pNC_2^\infty+O_{(C^1)^*}(d^3)$. |
| 7 | **Proposition 7** (`cas`, p. 18) — Two incompatible requirements | `selection.tex` | SOUND (1 LRG) | **SOUND (1 LRG)** | `LRG-5` ("nearby compact equilibrium" should specify spherical in well regime, matching `[well, Prop. 3]`). Verified $\int f(0)^2-\int G_t^2=\|f-G_t\|_2^2 \asymp_{h_0}\delta^2$, linear invariant $\int g^2/p-\|L\|_{\HH}^2$, homology $\lambda_h^{-3/2}$ factor, and contraction impossibility for simultaneous cubic energy + launch-projection matching. |
| 8 | **Proposition 8** (`th:transfer`, p. 19) — Transfer at/above order | `returns.tex` | SOUND (1 LRG) | **SOUND (1 LRG)** | `LRG-3` (`\eqref{wellest}` stated at height $C\delta$ instead of general small height $\epsilon$ from `[well, Prop. 3]`), `ES-8` ($d\ge 2$). Verified `\eqref{movemean}`, $O(b^2)$ focused-wave drift, $bL^{-1/2+\zeta_*+\sigma_0+o(1)}=o(b)$ chain drift ($-121/250 < 0$), failure location $(dL+M)/(d-1)+o(L)$, and rigid-fit invariance. |
| 9 | **Theorem 9** (`th:amplification`, p. 20) — Growing echo chain | `amplification.tex` | SOUND (1 LRG, 2 FS) | **SOUND (2 FS)** | `FS-3`, `FS-4`, `ES-9` (`LRG-2(b)` fully retracted after unblinding `[cut, Lem. 1]`). Verified $p_X=\max(5,\gamma_X+2q)$ and $(1+4q)a$ across $q\ge 1$, Gevrey early quiet interval $[0,t_{\rm in}]$, exact echo timings $nt_{j+1}=mt_j+M$, cone preservation over $j_*=\lfloor h_0 N\rfloor\asymp\log L$ steps ($d=o(1)\implies (1-2d)^{j_*}=L^{-o(1)}$, numerically verified on real $k=2$ Lane–Emden traces with `min_cos=0.99948` at $N\nu=0.006$), normalized $W_j/a_j$ $C^{1/4}$ tail control, negligible moving drift $o(bL^{q-\beta})$, rigid-motion fits, and divergence $\ge L^{10^{-6}}$ at $L=\delta^{-1}\log^{p_X+\eta}(1/\delta)$. |
| 10 | **Lemma 10** (`amp:contract`, p. 23) — Sharp weighted contraction | `amplification.tex` | SOUND (2 FS) | **SOUND (2 FS)** | `FS-3` (chain-rule factor $|w'(\xi)|^{1/4}$ in `\eqref{amp:inverse}`), `FS-4` (explicit $j\ge 1$ suppression on $1\le n<\sqrt N$ for absolute $C_0$). Verified exact signs and $2\pi$ cancellations, $C^{1,1/2}$ regularity of $n=0$ mean shear, Schwartz cutoff killing raising branches on $t>s$, weight replacement $L^{-3/4}$ + Schur's test, Taylor series in $u$ with $\sup z^2e^{-z}=4e^{-2}$ and $\sup z^{j+2}e^{-z}/j!\le 0.34(1+j)^2$ yielding $1-ch_0$ (explicit numerical bound $0.896 < 0.95$ at $C_0=15,h_0=0.005$), overlap tail $O(N^{-a}+N^{-3a/2})$, and extra intervals $[v,v']$. |
| 11 | **Lemma 11** (`amp:phase`, p. 25) — Autonomous phase & confinement | `amplification.tex` | SOUND (1 ES) | **SOUND (1 ES)** | `ES-9` (short subinterval $|I''|\le 4$ shortcut in `\eqref{amp:half}`). Verified $D_*\le L^{-2+2\tau}$, weighted field error $L^{2-1/16}D_* b \le b L^{-1/25}$ via $\omega^2$ prefix IBP, $H^{-1/2}_t\HH$ bound on $|I'|\le H=L^{1-3/64}$ ($H^2 Y \le L^{-1/16+2\tau}\ll 1$), $\partial_w Z$ identity, and strict closure (all 5 divided exponents negative: $-1/32, -1/128, -1/2, -1/64+2\tau, -3/128+2\tau$). |
| 12 | **Proposition 12** (`th:switch`, p. 29) — Two-way static/moving transfer | `transfer.tex` | SOUND | **SOUND** | Verified static $\to$ moving on $[0,T/2]$ via $W=U_f(t)$, $C^{1,1}$ well admissibility and $\|\partial_w(S_W(v)Z)\|_2\lesssim(1+|v|)\|Z\|_{\HH}$ (even without $W'''$), frozen Duhamel $|u|(1+|u|)\delta\av t^{-\beta}$, Schwartz mean $\Pi_W=\int\psi(u)S_W(u)\,du$, and `[well, Prop. 3]` contraction; verified moving $\to$ static on $[0,T]$ with factor $C'(1+\delta T)$ and exact energy matching via first identity of `\eqref{energy}`. |
| 13 | **Theorem 13** (`th:criterion`, p. 29) — Spatial-$L^2$ global criterion | `transfer.tex` | SOUND (1 LRG, 1 ES) | **SOUND (1 LRG, 1 ES)** | `LRG-3` (`\eqref{wellest}` height $M=K\delta$), `ES-10` ($M\le 1$ in switching wells + $SO(3)$ test averaging). Verified non-circular $\|G_t-f_*\|_\infty\lesssim M$, interpolation `\eqref{transfer:interp}`, $\alpha\in(\max(2/5,1/(\rho+1/2)),2/3)$ nonempty iff $\rho>1$, $\gamma=(5\alpha-2)/(2-\alpha)<1$, switching ratio $M^\alpha D_i^{2/3-\alpha}\ll 1$, dyadic sum $m^{1-\alpha/2-\rho\alpha}$, backward height bootstrap $C(\delta+K^{1-\alpha}\delta+K\delta^{5/3})$, weak/$\mathcal F$ convergence, $\beta>3/2$ corollary, and sharpness remarks. |

---

## 3. Targeted Hostile Stress-Test Summary (Axes (a)–(d))

### (a) Theorem 1 & Proposition 5: Exponent Formula $g(\beta)$ and Moving Vacuum Surface
- **Exponent formula:** Dividing the residual envelope $\delta\av t^{-5/2} + C_{\rm log}(\delta^2/t + \delta^3 + \delta^4 t^{3/2})$ by $\delta\av t^{-\beta}$ yields three error ratios: $\delta\av t^{\beta-1}$, $\delta^2\av t^\beta$, $\delta^3\av t^{\beta+3/2}$.
  - For $1 \le \beta < 3/2$ at $T = c_\beta\delta^{-1}n^2$ (Range 2, where $C_{\rm log}$ allows $\delta^{-\eta}$), the $\delta$-powers are $2-\beta > 1/2$, $2-\beta > 1/2$, and $3/2-\beta > 0$ — all strictly positive, absorbing both logs and $\delta^{-\eta}$.
  - For $3/2 \le \beta \le 5/2$, $g(\beta) = \min\{1/(\beta-1), 3/(\beta+3/2)\} \le 1$, placing $T = c_\beta\delta^{-g(\beta)}n^{-C_0} \le c_0/\delta$ cleanly in Range 1 (pure logs, no $\delta^{-\eta}$). The crossover occurs at $\beta = 9/4$ ($g(9/4)=4/5$), giving $g(3/2)=1$, $g(2)=6/7$, $g(5/2)=2/3$, strictly exceeding fixed-star $1/\beta$ everywhere, while the middle term $2/\beta$ retains strict power slack ($\ge 1/5$ in $\beta g(\beta)$) across the entire interval.
- **Moving vacuum surface regularity:** At $k=2$, $f_* = a_*(e_c-E)_+^2 \in C^{1,1}$ and $f(t)=a_*(e_c-\mathcal E(t))_+^2 \in C^{1,1}$ across their respective free interfaces, while $g = p h_0 \in C^{0,1}$ vanishes on $\{E=e_c\}$. Thus $q = f-f_*-g$ is globally Lipschitz without jumps across either interface, supported in the enlarged negative band where circles remain strictly interior ($E_{\rm circ}(R_*) > e_c$). In `residual.tex` §3.3, $L'\partial_w z_b$ is decomposed cleanly into interior $L^2$ plus the exact coarea surface measure $-w L' z_b|_{e_c-}\delta_{E=e_c}$ (sign verified via divergence theorem), and the transfer `\eqref{lagR}` on $L'\partial_w(q-z_b)$ is performed globally *before* splitting out the collar $|E-e_c|\le C_1\delta$, introducing zero artificial faces. In §3.5, $W_0 = B_0 q + \frac12 B_0^2 F \in W^{1,\infty}(\R^6)$ globally because $p, C_g$ vanish at $E=e_c$, so the weak product rule `\eqref{double}` creates no boundary measure.
- **Closure subtlety:** In Proposition 5's final closure (`residual.tex:558-563`), absorption of $C_{\rm log} T^{7/4}\delta^3\sqrt{Y_b}$ leaves $C_{\rm log}^2 T^{7/2}\delta^6 = (\delta T)^2 C_{\rm log}^2 \delta^4 T^{3/2}$, which is absorbed into $\lesssim_{\rm log}\delta^4 T^{3/2}$ on BOTH ranges because $\delta T \le c_0$ in Range 1 and $\delta T \le c n^2 \lesssim \mathfrak l^2$ in Range 2.

### (b) Theorem 6 & Proposition 7: Energy Identity, $C_2^\infty$, Homology $Q_h$, and Casimir Incompatibility
- **Exact identities:** $\mathscr E(f) = \mathscr E(G_t) - \frac12\|R(t)\|_{\HH}^2$ follows from $L^2$-orthogonality $\int E_{P(t)}(f-G_t)\,dz = 0$; testing weak stationarity of $G_t$ against $(x\cdot v)\chi$ gives the exact virial identity $\mathscr E(G_t) = -\frac14\|P(t)\|_{\HH}^2$ (verified numerically on the exact $k=2$ Lane–Emden star to relative error $2.13\times 10^{-9}$), yielding $\|P(t)\|_{\HH}^2 - \|U_*\|_{\HH}^2 = 2\|U_h\|_{\HH}^2 - 2\|R(t)\|_{\HH}^2$.
- **Independent spectral cross-check of `\eqref{half}` and $(U_*, C_2^\infty)_{\HH} = \|U_h\|_{\HH}^2$:** Setting $Z_0 = r U_*' + 2 U_*$ satisfies $\Pi Z_0 = 2E \implies J_{Z_0} \equiv 2$ everywhere on $\mathcal O$, and $\Delta((1-\M)Z_0) = 4\pi[(2\rho_* - \int p r U_*'\,dv) + 2\rho_* + \int p r U_*'\,dv - 3\rho_*] = 4\pi\rho_* = \Delta U_*$, hence $(1-\M)(rU_*'+2U_*)=U_*$ identically! Substituting $Z_0$ into `\eqref{half}` recovers $(U_*, C_2^\infty)_{\HH} = \int (h^2-e_\infty^2)/p\,dz = \|U_h\|_{\HH}^2$ independently of the $\alpha\downarrow 0$ expansion, verifying every sign and factor of $2$.
- **Homology static law $Q_h$:** At $s_d = d^{-2/3}$, $Q_h(x,v) = \lambda_h^{-3/2} G_{s_d}(x/\lambda_h, \sqrt{\lambda_h} v)$ with $\lambda_h = \mathscr E(G_{s_d})/\mathscr E(f)$ preserves mass exactly, scales $U_{Q_h}(x)=\lambda_h^{-1}P(s_d,x/\lambda_h)$, matches energy exactly, obeys $|\lambda_h-1|\lesssim\|R(s_d)\|_{\HH}^2\lesssim d^{16/3}\log^{C_1}(2/d)$, and gives $\|U_{Q_h}-U_*-C_2^\infty\|_{\HH}\lesssim d^3$ (using Newton tail cancellation for Lipschitz continuity in $\HH$).
- **Proposition 7:** Exact Casimir drop $\int f(0)^2-\int G_t^2 = \|f-G_t\|_2^2 \asymp_{h_0}\delta^2$ (via linear invariant $\int g^2/p - \|L\|_{\HH}^2 \ge (1-\|\M\|)\int h^2/p$), preserved under homology ($\lambda_h^{-3/2}$), and contraction of $Z\mapsto U_{\Pi_Z f(0)}$ rules out simultaneous cubic matching of energy and launch projection in that very well (clarified to spherical equilibria in the well regime per `LRG-5`).

### (c) Theorem 9, Lemmas 10–11 (CRITICAL NEW MECHANISM): Growing $O(\log L)$-Step Echo Chain
- **Parameter & norm scaling (`amp:size`):** Verified in exact rational arithmetic (`blind_audit_exponents_and_identities.py`) for $H^q$ ($q\ge 1$ real, $\gamma_X=2$) and $W^{q,\infty}/C^1$ ($q\ge 1$ integral, $\gamma_X=3$): $\|h\|_X + \|h\|_{C^1} \lesssim L^{-1} N^{p_X+(1+4q)a}$ with $p_X = \max(5, \gamma_X + 2q)$, where the $\max(5,\cdot)$ arises precisely from $\|g(0)\|_{C^1} \asymp \eps M \asymp L^{-1} N^{5+5a}$ dominating $H^q$ for $1 \le q < 3/2$.
- **Weighted contraction vs. exponential unweighted gain:** Every factor of $2\pi$, sign, and timing identity $nt_{j+1} = mt_j + M$, $t_{j+1}-t_j = (t_j+M)/n$, $\exp[-\lambda(t_j+M)/(nL)] = \omega(t_{j+1})/\omega(t_j)$ verified exactly. In Lemma 10, exact cancellation of $e^2$ in $\eps = e^2 N^2/(c_*\nu L)$ against $\sup_{z>0} z^2 e^{-z} = 4e^{-2}$ gives zeroth-order block norm $(1+2h_0)(1+o(1))(2N/\lambda)^2 = (1+2h_0)(1+o(1))(1+C_0 h_0)^{-2}$, while the $j\ge 1$ Taylor tail in $u = (s+M)/L - 1$ ($|u|\le 2h_0$) is $O(h_0)$ independently of $C_0$, closing $\|\mathcal A\|\le 1-ch_0 < 1$ (explicitly verified: $0.896 < 0.95$ at $C_0=15, h_0=0.005$).
- **Error accumulation across $j_* = \lfloor h_0 N\rfloor \asymp \log L$ steps:**
  - The rank-one cone perturbation $d = O(N^{-a}\sqrt{\log N} + N^{-1}\log N) = o(1)$ yields cumulative norm factor $(1-2d)^{j_*} = \exp(-o(\log L)) = L^{-o(1)}$, preventing exponential collapse while unweighted step factors $\ge e^2$ compound to $\exp((2-o(1))j_*) = L^{q-\beta+\tau-o(1)}$.
  - On real $k=2$ Lane–Emden traces (`blind_audit_lane_emden_and_echo_chain.py`), a 12-step simulation ($m=60\to 48$) explicitly confirmed the necessity and sufficiency of $N\nu = o(1)$: as $N\nu$ decreases from $0.900 \to 0.180 \to 0.030 \to 0.006$, minimum rank-one cone alignment climbs $0.240 \to 0.854 \to 0.989 \to 0.99948$, normalized amplitude $\|W_{j_*}/a_{j_*}\|/\|W_0\|$ converges to $0.9907$, weighted operator scalar stays strictly contractive ($0.7218 < 1$), and unweighted gain reaches $1.41\times 10^{12} > e^{2j_*} = 2.65\times 10^{10}$.
  - Relative localization in $|t-t_{j_*}|\le L^{\tau/2}$ uses the scalar normalization $a_j$, whose telescoping $C^{1/4}$ norm stays $L^{o(1)}$ against lower bound $L^{-o(1)}$, leaving complement fraction $\le L^{-\tau/16+o(1)}\to 0$.
  - Weighted signal $b\|W_{j_*}\| \ge b L^{-2\tau}$ ($\tau=10^{-5}$) cleanly dominates approximation error $b L^{-1/200}$, nonlinear error $b L^{-1/25}$ (Lemma 11), and other translates $b L^{-1/8}$. Unweighting cancels $\omega(t_{j_*})$ and averaging over length $2L^{\tau/2}$ yields $\|B(t_+)\|_{\HH}\gtrsim b L^{q-\beta+\tau/2} \gg L^{10^{-6}}\delta L^{-\beta}$ while $\sup_{[0,T]}\|P-U_*\|_{\HH} = o(bL^{q-\beta})$, defeating **both** static and moving targets (even with independent rigid motions) and pinning the uniform time power to **exactly $1$** on $1 \le \beta \le 3/2$ for all high finite-order balls!

### (d) Proposition 12 & Theorem 13: Two-Way Transfer and Pure Spatial-$L^2$ Criterion
- **Proposition 12:** Static $\to$ moving on $[0,T/2]$ freezes $W = U_f(t)$, uses the Schwartz representation $\Pi_W = \int \psi(u)S_W(u)\,du$, frozen Duhamel $|u|(1+|u|)\delta\av t^{-\beta}$ (verified that $\|\partial_w(S_W(v)Z)\|_2 \lesssim (1+|v|)\|Z\|_{\HH}$ holds with only $C^{1,1}$ regularity on $W$), and `[well, Prop. 3]` contraction. Moving $\to$ static on $[0,T]$ freezes $G_T$ with energy homology, paying $C'(1+\delta T)$ (fixed constant for $T\le c_0/\delta$, ruling out distinct power thresholds $< 1$).
- **Theorem 13:** Pure spatial-$L^2$ dyadic bound $\|R\|_{\X([m,2m])}\le C\delta m^{-\rho}$ ($\rho>1$, or pointwise $\beta > 3/2$) closes the height $M=K\delta$ and support-contact stops without sup-norm inputs: interpolation `\eqref{transfer:interp}` with $\alpha \in (\max(2/5, 1/(\rho+1/2)), 2/3)$ gives trajectory integrability exponent $\gamma = (5\alpha-2)/(2-\alpha) \in (0,1)$, dyadic sum exponent $1-\alpha/2-\rho\alpha < 0$, and well-switching ratio $M^{1/3}(MD_i)^{2/3}/(M^{1-\alpha}D_i^\alpha) = M^\alpha D_i^{2/3-\alpha} \le M^{2/3} \ll 1$, closing the height bootstrap $C(\delta + K^{1-\alpha}\delta + K\delta^{5/3}) < K\delta$ and yielding weak/$\mathcal F$ convergence.

---

## 4. Detailed Findings Catalogue & Blind-vs-Unblinded Diff

### Final Confirmed Findings (Phase B)

#### Local Repairable Gaps (`LRG`, 3 final; down from 5 blind)
1. **LRG-1 (`linear.tex:231-236, 395`):** `linear.tex:395` writes *"Use $D\dot g = -\ddot g - p D L_1$ for the $D$ derivative"* to get $\|D\dot g\|_\infty \lesssim \delta$, requiring $\|h_2\|_\infty \lesssim \delta$, which is omitted from the summary display of `[cut, \S 2.2]` inputs at `linear.tex:231-236`.
   - *Blind-vs-Unblinded Update:* Unblinding bundled `[cut, Lemma 5]` (`result.tex:183-188`) confirmed that $\|h_j(t)\|_\infty \lesssim \delta$ ($0\le j\le 2$) **is** proved in `[cut, \S 2.2]`. The gap is therefore purely a local summary omission in `linear.tex:231-236` (and is also independently bypassable in 1 line by applying $D$ directly to the $j=1$ primitive `\eqref{lin:primitive}`). Retained as `LRG` for internal manuscript self-containedness.
2. **LRG-3 (`main.tex:168-176` `\eqref{wellest}`):** States `\eqref{wellest}` under height $\|f-f_*\|_\infty \le C\delta$ with $\delta$ on the RHS, whereas `returns.tex:3-7, 51-56, 65-74` (chain height / 6D $H^1$-$C^1$ interpolation $\delta^{1/4}$) and `transfer.tex:78-79` (Theorem 13 bootstrap height $M=K\delta$, tracking $K$-independence) invoke it for general small height.
   - *Blind-vs-Unblinded Update:* Unblinding bundled `[well, Prop. 3]` (`main.tex:290-309`) confirmed that Proposition 3 is indeed stated for general small $\epsilon = \|f-f_*\|_\infty$ and $\eta = \|f-\varphi(E_P)\|_\infty$. Retained as `LRG`: `main.tex:168-176` should state `\eqref{wellest}` for general small height $\eta$.
3. **LRG-5 (`selection.tex:215-218, 239-245` Proposition 7):** Final assertion says *"no nearby compact equilibrium"* without qualifying **"spherical ... in the well regime"**, which the `[well, Prop. 3]` contraction requires.
   - *Blind-vs-Unblinded Update:* Confirmed against bundled `[well, Prop. 3]`. Retained as `LRG`.

#### Formal / Quantifier / Precision Slips (`FS`, 4 final; unchanged from 4 blind)
1. **FS-1 (`main.tex:135-149`):** Theorem 1 omits an explicit *"for sufficiently small $\delta > 0$"* quantifier.
2. **FS-2 (`residual.tex:462-473`):** Writing $K = \max(1, \delta^{-2} T^{-3/2})$ and then $T^3 K Q^3 \lesssim_{\rm log}\delta^4 T^{3/2}$ relies silently on $\delta^{-2}T^{-3/2} \ge 1$ holding automatically for small $\delta$ on $T\le c\delta^{-1}n^2$ (the $K=1$ branch would fail that inequality).
3. **FS-3 (`amplification.tex:216-226`):** Proof of `\eqref{amp:inverse}` omits the chain-rule factor $|w'(\xi)|^{1/4} \lesssim (N/m^2)^{1/4}$ when pulling back $C^{1/4}_w$ to $C^{1/4}_\xi$ ($\sum_{m\le C'N} m^{-3/2}N^{1/4} \lesssim N^{1/4}\lesssim_{\log}1$).
4. **FS-4 (`amplification.tex:143, 360-375`):** Absoluteness of $C_0$ on $1\le n < \sqrt N$ for $j\ge 1$ relies on $\sum_{j\ge 1} z^{j+2}e^{-z}(2h_0)^j/j! \le z^2 e^{-(1-2h_0)z} = o(1)$ for $z = \lambda/n > 2\sqrt N$ (explicitly noted only for $j=0$).

#### Editorial / Terse Justifications (`ES`, 12 final; 10 blind + 2 downgraded from LRG)
- **ES-1 (`linear.tex:231`):** Lists unused $j=3$ in $\|L_j\|_{\HH}$ decay.
- **ES-2 (`residual.tex:436`):** Calls initial boundary $W_0(0)$ $O_{\rm log}(TQ^2)$ though $W_0(0)\equiv 0$.
- **ES-3 (`residual.tex:558`):** $\int_0^\infty \|B_2\|_{\HH}\lesssim\delta^2$ implicitly uses dyadic Cauchy--Schwarz on $\|B_2\|_{\X([t,\infty))}$.
- **ES-4 (`residual.tex:246, 332, 344`):** Bounded-part $\X$ bounds implicitly use $L^\infty_t\HH \hookrightarrow \X([0,T])$ at cost $\sqrt T$.
- **ES-5 (`selection.tex:55-60`):** $\sup|w|\lesssim(\Pi w^2)^{1/2}$ is true but unnecessary for the increments $-p S(-s)(DL)J_Z$.
- **ES-6 (`selection.tex:163-168`):** Distributional formula for $Q_h$ with $C^1$ tests implicitly uses smooth approximation for $J_Z$.
- **ES-7 (`selection.tex:195-204`):** Displays the three ratios under *"In the first range"* though they govern Range 2 too.
- **ES-8 (`returns.tex:24-27, 80`):** Proposition 8(ii) should explicitly state $d\ge 2$ and sufficiently large fixed $C$.
- **ES-9 (`amplification.tex:18, 492-501`; `comparison.tex:38`):** Conservative $\lesssim_\eta$ on $L$; trivial $|I''|\le 4$ case in `(amp:half)`; $C$ sufficiently large in `comparison.tex:38`.
- **ES-10 (`transfer.tex:92-94, 118-123`):** Explicit $M\le 1$ for $K$-independence in switching wells; explicit $SO(3)$ averaging of continuous test in weak convergence of $G_t$.
- **ES-11 (Downgraded from blind `LRG-2(a)`, `main.tex:186` vs `residual.tex:263`):** `main.tex:186` enumerates `[cut, Lemmas 1--3, 5--8]` while `residual.tex:263` cites `[cut, Lemmas 10--11]`. Unblinding bundled `[cut]` revealed Lemmas 10–11 (`lem:dualcut`, `lem:freeZcut`) are internal lemmas inside Sections 2.6–2.7 proving `[cut, Theorem 4]` (already listed at `main.tex:189`).
- **ES-12 (Downgraded from blind `LRG-4`, `residual.tex:42` vs `selection.tex:18`):** `residual.tex:42` verbally omits "field" (`\|B\|_{\X}`) from its Range-1 log-free summary sentence. Unblinding bundled `[cut, Theorem 4]` (`result.tex:59`) confirmed `\|B\|_{L^2(0,T_*;\HH)}\le C\delta^2` is explicitly log-free.

#### Retracted Blind Finding (Phase A $\to$ Phase B)
- **Blind `LRG-2(b)` (`amplification.tex:37, 284`) — RETRACTED (Non-Issue):** Blindly reading `main.tex:186` led to thinking `[cut, Lemma 5]` was orbit geometry and that `amplification.tex:284`'s *"by the two frequency signs"* cited an unlisted direct-only premise. Unblinding bundled `[cut]` proved that **`[cut, Lemma 1]` (`lem:tools`, already imported in `amplification.tex:37`) proves $-\Omega_a, -\Omega_c \asymp 1$ unconditionally**, whereas `[cut, Lemma 5]` is `Density and integrated force` (needed only for the direct result). `amplification.tex:37, 284` are **100% accurate**.

---

## 5. Phase B Unblinded Inspection, Isolated Replay & Rung 7 Check

### 5.1 Isolated Replay (`sh verify/reproduce.sh --with-inputs`)
Executed on a clean copy in `replay/` (stdout captured outside `replay/` at `logs/replay.log`):
- **Exit status:** `0` (duration 8s: `2026-12-20T15:53:26Z` – `15:53:34Z`)
- **Closed package & receipt (`PACKAGE.sha256`, `milestone.json`):** PASS (all 60 hashed entries verified; 7 malformed-manifest negative controls rejected; 6 simulated TeX-log defect controls rejected; `"unfiled": true`, `"review": {"status": "pending"}`)
- **Bundled upstream inputs (`verify/INPUTS.sha256`):** PASS (all 39 bundled upstream files match both `INPUTS.sha256` and `PACKAGE.sha256`; independent `shasum -a 256 -c` PASS on both manifests)
- **Campaign Contract line 3 verbatim:** PASS (exact single-line match in `STATUS.md`, `HANDOFF.md`, `paper/comparison.tex`)
- **Diagnostics & negative controls:**
  - `diagnostics/exact.py`: PASS (20 rational pairs + 20 altered controls rejected; byte-identical to `verify/exact.log`)
  - `diagnostics/numeric.py`: PASS (18 float pairs + 18 altered controls rejected; byte-identical to `verify/numeric.log`)
- **PDF build & layout:** PASS (two independent serial 3-pass `pdflatex` builds, stable `.aux`, 0 final warnings / bad boxes / missing glyphs / undefined references, 0 Type 3 fonts, 32-page raster & margin verification, byte-identical to distributed `paper/main.pdf`)

### 5.2 Independent Clean `pdflatex` Rebuild & `cmp`
Separately compiled the 8 `.tex` files from scratch in `tmp/indep_pdf/` (3 passes, clean `env -i`, `SOURCE_DATE_EPOCH=1797724800`, `-no-shell-escape`, log preserved at `logs/indep_pdflatex.log`):
- Pass-2 vs. Pass-3 `main.aux`: **byte-identical**
- Independent build `main.pdf` vs. target `paper/main.pdf`: **BYTE-IDENTICAL (`cmp` exit 0)**
  - SHA-256: `a2b89d7738bfb91d9578f3828c502a4d869f76c42246e47afc12b1bc6eaa920b`
- Final `main.log` warnings/errors/overfull/underfull/undefined refs: **0** (only grep hit on `warning` was `Package: infwarerr ... Providing info/warning/error messages (HO)`)
- All theorem, equation, and page references in `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md` cross-checked against `main.aux`: **100% exact match** (`32` pages).

### 5.3 Upstream Citation Number Verification & Rung 7 Discipline
- `scripts/phase_b_check_upstream_refs.py` (`logs/phase_b_upstream_refs.log`) verified every `\cite[...]{cut|well|sixteen|twenty}` reference in `paper/*.tex` against the actual theorem/lemma/proposition/section numbers of all 4 bundled upstream snapshots: **100% exact numbering match**.
- **Rung 7 overclaiming check:** **ZERO overclaiming.** Every user-facing document (`paper/main.tex`, `paper/comparison.tex`, `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`) explicitly reports **"Rung 7 remains open"** / **"Rung 7 OPEN"**, flags provisional upstream dependencies and unvalidated spectral certificates, gives diagnostics zero proof weight, and keeps `milestone.json` unfiled with pending review.

---

## 6. UTC Timeline & Target Hash/Stat Invariance Proof

### 6.1 Exact UTC Timeline (`logs/timeline.log`)
| Milestone | UTC Timestamp | Evidence File |
|---|---|---|
| Target START SHA-256 & stat pinned (61 files) | `2026-12-20T15:28:13Z` | `hashes/START_SHA256.txt`, `hashes/START_STAT.txt` |
| Phase A Blind Verdicts & scripts/logs frozen | `2026-12-20T15:52:57Z` | `blind/BLIND_VERDICTS.md`, `hashes/BLIND_FREEZE_SHA256.txt` |
| Phase B Unblinded inspection started | `2026-12-20T15:53:05Z` | `logs/timeline.log` |
| Isolated replay started (`sh verify/reproduce.sh --with-inputs`) | `2026-12-20T15:53:26Z` | `logs/replay.log` |
| Isolated replay completed (`RC=0`) | `2026-12-20T15:53:34Z` | `logs/replay.log` |
| Target END SHA-256 & stat pinned & verified identical (61 files) | `2026-12-20T15:55:20Z` | `hashes/END_SHA256.txt`, `hashes/END_STAT.txt` |

### 6.2 Blind Freeze SHA-256 Digest (`hashes/BLIND_FREEZE_SHA256.txt`)
```text
35da8f933078c62681f232fed2cc2b15ab771ea4305bad99037bbaadd9419254  blind/BLIND_VERDICTS.md
1dbe92e44124ae223b99a6b46345df1ba008d52120c3a9c18ce595cfb153cc68  scripts/blind_audit_exponents_and_identities.py
54ad8c31976723d239b2bb1d881b0d7908fc38dcb8438407a96ed2407019d96a  scripts/blind_audit_lane_emden_and_echo_chain.py
857df15233661b0d791d760ce365c0db80f92f9128156e38a5b8c505c6e9f0c0  logs/blind_exponents.log
119256343a17f7f5f91fb614b8b8a58040a795d028a964f28f7579f7875fdef5  logs/blind_lane_emden_echo.log
```

### 6.3 Target Hash & Stat Invariance Proof (61/61 Files — 100% Identical)
```text
START_SHA256.txt SHA-256: 59347e797f2200cf22f9cea9f4af94970b48f673e686248958dbf5d2a28620e6
END_SHA256.txt   SHA-256: 59347e797f2200cf22f9cea9f4af94970b48f673e686248958dbf5d2a28620e6
cmp START_SHA256.txt END_SHA256.txt -> EXIT 0 (100% IDENTICAL)

START_STAT.txt   SHA-256: a55874ac0333204aba690fbf456e1d27ed098b0715780a0e46479339f0cac34c
END_STAT.txt     SHA-256: a55874ac0333204aba690fbf456e1d27ed098b0715780a0e46479339f0cac34c
cmp START_STAT.txt END_STAT.txt     -> EXIT 0 (100% IDENTICAL: mode, size, mtime, path)
```
