# INDEPENDENT STRICT BLIND HOSTILE CROSS-MODEL AUDIT REPORT
## Frontier C · `13A` — Resonant-Layer O'Neil Trapping vs. FGR (`1 < k <= 1 + 10^{-4}`)

- **Target Package (read-only):** `recurrence/frontier_c_resonant_layer_trapping_vs_fgr/`
- **Audit Directory (exclusive write root):** `recurrence/independent_audit_frontier_c_13a_trapping_fgr_gemini_20261220/`
- **Auditor / Producer Cross-Model Pair:** Independent 3rd model family (Gemini, high-effort reasoning + 3 parallel read-only blind hostile auditor subagents + fresh single-threaded Python symbolic/numerical checks) auditing Codex (`Frontier C Shot 13A`, 19 December 2026).
- **Protocol Executed:** Strict 4-step protocol — (1) START SHA-256 + `stat` pinning -> (2) Phase A strictly blind TeX-only audit (`paper/*.tex` only, 1,858 lines) + blind Python checks + immutable `BLIND_FREEZE` -> (3) Phase B unblinded package inspection + isolated mirror replay (`sh verify/reproduce.sh --with-inputs`) + standalone `build.sh` & `cmp` -> (4) END SHA-256 + `stat` invariance proof.

---

## 1. Executive Verdict & Explicit Finding Counts (`F / SG / LRG / FS / ES`)

### Overall Verdict: **CONDITIONALLY CERTIFIED / PASS WITH MINOR REVISIONS**
The mathematical core of Frontier C `13A` — all **17 numbered results** (`Theorem 1` through `Corollary 17`), all **49 labeled equations**, and all **7 campaign checks** (explicitly concluding **Rung 7 remains open**) — is **mathematically sound** (contingent on the explicitly flagged provisional analytic inputs from Releases 45, 50, and Shot 11B, and the stated outgoing sign hypothesis $\Gamma > 0$). **Zero fatal errors (F) and zero serious structural gaps (SG)** were found by four independent hostile reading passes (lead auditor + 3 parallel blind subagents) and 10 independent single-threaded blind Python symbolic/numerical checks.

Three localized non-fatal defects (**1 LRG**, **2 FS**) and **7 TeX + 1 companion-doc editorial nits (8 ES)** were identified and documented with explicit counterexamples (for the two literal statement slips) and 1-line surgical fixes. None of these affects the truth or downstream usability of `13A` (as cited by `14A` and `16B v2`), because every actual application inside the paper stays strictly within the intended domain (spherical comparisons $b$, positive reduced sections $\{f_J > 0\}$, radial star with $E_0 - U_0(0) = 1 > 0$).

### Severity Taxonomy & Explicit Counts (Blind vs. Final)

| Code | Meaning | Blind Phase A (`paper/*.tex` only) | Final Phase B (Full Package) | Delta (Unblinded − Blind) |
|---|---|---:|---:|---|
| **F** | Fatal error (false main theorem or irredeemably broken proof) | **0** | **0** | `0` |
| **SG** | Serious gap (unproved nontrivial structural step requiring major new work) | **0** | **0** | `0` |
| **LRG** | Local rigor gap (localized incomplete justification; true & repairable in 1–2 lines) | **1** | **1** | `0` (`LRG-1`) |
| **FS** | Formulation slip (missing domain qualifier / standing hypothesis making literal wording too broad) | **2** | **2** | `0` (`FS-1`, `FS-2`) |
| **ES** | Editorial / stylistic slip (quantifier/wording polish, compressed citation, minor symbol overload) | **7** | **8** | `+1` (`ES-8` in `HANDOFF.md:13`) |
| **Total** | | **10** | **11** | **`+1 ES` (non-TeX doc only)** |

### Key Upstream Citations Check (Relevance to `14A` and `16B v2`)
- **Autonomous energy loss & persistence (`Theorem 1`):** Leading secular loss $\Delta |z|^2 = -2\Gamma\varepsilon^4 T + o(\varepsilon^4 T)$ and $\Delta I = -2\Gamma\varepsilon^4 T + o(\varepsilon^4 T)$ for $T = o(\varepsilon^{-4/5})$, plus confinement, $z(t) = \varepsilon e^{-i\omega t} + O(\varepsilon^{5/4})$, $I(t) = \varepsilon^2 + O(\varepsilon^{5/2})$, and fitted force gap $\ge c\varepsilon$ through $T_* = c_*\varepsilon^{-1}\log(1/\varepsilon)$ are **fully verified** (exact factor $2\lambda G(h)$, exact cubic periodic cancellation, exact Abel $H_0 = \varepsilon^{-2/3}$ bootstrap, exact 1D $\int |\dot x|/\sqrt{|x|}\,dt$ confinement bound).
- **Short-period obstruction (`Proposition 7`):** Separation $\ge c_2\varepsilon^2\sqrt{t}$ from the launch circle and exclusion of periods $\le c_1\varepsilon^{-4/5}$ are **fully verified**.
- **Resonant-layer echoes, redressing, and Poisson obstruction (`Propositions 9–10`, `Theorem 11`, `Lemma 12`, `Theorem 13`, `Proposition 14`):** Exact coefficients $M_1 = \frac{i\pi}{48}\nu^2|q_0|^2 q_0 s^4$, $M_2 = -\frac{i\pi}{720}\nu^3|q_0|^2 q_0^2 s^6$, frozen work $-\frac{\lambda s^5}{120}\int \nu^2|r_*|^4\,d\sigma$, unitary scattering matrix $\mathcal S = 1+2iQ_\lambda$ with $\mathcal S\overline{r_*} = r_*$, redressed work $-\frac{\lambda s^5}{120}\operatorname{Re}\int \nu^2|r_*|^2 r_*^2\,d\sigma$ (indefinite sign!), and Abel-Volterra injectivity of $T_n^*$ are **fully verified both analytically and numerically**.
- **Conditional damping exclusion (`Lemma 15`, `Theorem 16`, `Corollary 17`):** Exact circular-orbit polynomial $5(V''')^2 - 3V''V'''' > 0$ on $(0,3)\times[0,6]$, exact $O(\varepsilon^2)$ cancellation in $\mathcal J_q = F_q + \varepsilon^2(P_t + g_q\Psi_t)$, sharp exponent $(2 - \frac{2}{m+2})\frac{m+2}{m+1} = 2$, Diophantine overtone separation $(N')^{-D_*}$, and normalized defect limit $\frac{2\Gamma c_0'}{1+2\Gamma c_0'}$ are **fully verified**.
- **Zero Rung 7 overclaiming:** Every manuscript and metadata file (`main.tex:259`, `STATUS.md:3`, `HANDOFF.md:3`, `verify/AUDIT.md:19`, `milestone.json`) explicitly records that **Rung 7 remains open** and that independent review is pending.

---

## 2. Complete Result-by-Result Verification Table (All 17 Numbered Results + Sec. 8)

| # | Result | Label & Source | Key Labeled Equations Checked | Blind Verdict | Final Verdict | Findings | Verification Basis |
|---:|---|---|---|---|---|---|---|
| 1 | **Theorem 1** | `main` (`main.tex:193`, proof `horizon.tex:1-171`) | `amp:mode`, `can`, `amp:profile`, `trace`, `quartic`, `fit`, `secular`, `smallwork`, `Fend`, `proj`, `endcoord` | **PASS** (minor polish) | **PASS** (minor polish) | ES-1, ES-6 | Lead + Part 2 line-by-line; Check 10 (1D integral bound); `energy.py` powers. |
| 2 | **Lemma 2** | `moving:frame` (`frame.tex:19`) | `movingeq`, `baseH`, `fieldnorm` | **PASS** (1 LRG) | **PASS** (1 LRG) | **LRG-1** | Lead + Part 1 line-by-line; Check 9 (SymPy Duhamel `diff=0`); edge strip $O(|\xi|^{k+1})$ + radial current verified. |
| 3 | **Lemma 3** | `moving:coercive` (`frame.tex:111`) | `modenergy`, `relcoerc`, `dual` | **PASS** (1 FS) | **PASS** (1 FS) | **FS-2** | Lead + Part 1 line-by-line; Check 6 (strong convexity & Legendre dual across $E=E_0$ at $k=1+10^{-4}$). |
| 4 | **Lemma 4** | `moving:energy` (`frame.tex:166`) | `fullenergy`, `work` | **PASS** (minor polish) | **PASS** (minor polish) | ES-5 | Lead + Part 1 line-by-line; every bracket cancellation sign-checked; `energy.py` `1733/42840` control. |
| 5 | **Lemma 5** | `velslice` (`wave.tex:8`) | `Holder` | **PASS** | **PASS** | — | Lead + Part 1 line-by-line; turning/circular/$r=0$ slice Jacobian; 3D dyadic interpolation $2\alpha/5$; $W, u_{\rm st}, u_{\rm reg} \in C^1$. |
| 6 | **Lemma 6** | `wavebounds` (`wave.tex:124`) | `waves`, `gradcost`, `defect`, `leadingenergy` | **PASS** (minor polish) | **PASS** (minor polish) | ES-5 | Lead + Part 1 line-by-line; signs in $u^{\rm f}, u^{\rm a}$; $\pi/t$-shift bound; exact $2\lambda G(h)$ factor; $\ell(wb)=O(\varepsilon^2)$. |
| 7 | **Proposition 7** | `noreturn` (`returns.tex:9`) | `return:dist` | **PASS** | **PASS** | — | Lead + Part 2 line-by-line; interior strip lower bound; launch-circle Lipschitz bound; diagonal contradiction & backward uniqueness. |
| 8 | **Proposition 8** | `sectiontest` (`returns.tex:60`) | — | **PASS** (1 FS) | **PASS** (1 FS) | **FS-1** (+ ES-8 in `HANDOFF.md`) | Lead + Part 2 line-by-line; critical point uniqueness on $\{f_J > 0\}$ verified; missing domain qualifier on line 64 caught. |
| 9 | **Proposition 9** | `layer:chart` (`pendulum.tex:34`) | `layer:g`, `layer:pde`, `layer:linear` | **PASS** (minor polish) | **PASS** (minor polish) | ES-2 | Lead + Part 3 line-by-line; $\{\theta,\mathcal I\}=1$, $\nu=\lambda\partial_E\Omega|_J$, fast-period averaging + Gronwall, exact transport signs. |
| 10 | **Proposition 10** | `layer:mean` (`pendulum.tex:114`) | `layer:meanid`, `layer:meanwork` | **PASS** | **PASS** | — | Lead + Part 3 line-by-line; $8\pi^3$ volume factor; improper flux cancellation; Check 2 numeric verification & `pendulum.py` crossings vs flux. |
| 11 | **Theorem 11** | `layer:saturation` (`pendulum.tex:176`) | `layer:cost` | **PASS** | **PASS** | — | Lead + Part 3 line-by-line; $|y^2-y_0^2|\le 6|\nu|M$; DCT uniformity; $P_{\rm lib}, P_{\rm rot}$ monotonicity; Check 7 plateau $\|l\|_2^2=3.0922$ vs $s=50$ value $3.0946$. |
| 12 | **Lemma 12** | `layer:echo` (`pendulum.tex:266`) | `layer:m1`, `layer:m2`, `layer:frozencost`, `layer:paths`, `layer:work` | **PASS** | **PASS** | — | Lead + Part 3 line-by-line; Check 2 + `test_m2_exact.py`: SymPy $I_3=s^4/96$, $I_4=s^6/1440$, RK4 $M_1, M_2, \Delta\mathcal H$ verified to $<10^{-3}$ across complex phases & $\pm\nu$; `pendulum.py` exact fractions & Richardson RK4. |
| 13 | **Theorem 13** | `layer:match` (`pendulum.tex:398`) | `layer:extra`, `layer:boundary`, `layer:redress`, `layer:redresscost` | **PASS** (minor polish) | **PASS** (minor polish) | ES-3 | Lead + Part 3 line-by-line; weighted-$C^1$ contraction; Check 3: $\|\mathcal S^*\mathcal S - I\|=5\times 10^{-16}$, $\|\mathcal S\overline{r_*}-r_*\|=1.7\times 10^{-16}$, work coeff rel err $1.6\times 10^{-16}$, explicit indefinite-sign witness. |
| 14 | **Proposition 14** | `layer:poisson` (`pendulum.tex:456`) | — | **PASS** (minor polish) | **PASS** (minor polish) | ES-4 | Lead + Part 3 line-by-line; outgoing flight kernel $K_n(a,z)$, smoothness at $z=a$, Abel inversion + Gronwall injectivity of $T_n^*$. |
| 15 | **Lemma 15** | `layer:noiso` (`confinement.tex:12`) | `layer:type` | **PASS** (minor polish) | **PASS** (minor polish) | ES-7 | Lead + Part 3 line-by-line; Check 1: SymPy exact match (`diff=0`) on $V''/Q_0, rV'''/Q_0, r^2 V''''/Q_0, 5(V''')^2-3V''V'''', c_3$; Lane–Emden $p=2.50005$ RK4 verification. |
| 16 | **Theorem 16** | `layer:finite` (`confinement.tex:110`) | `layer:fieldhyp`, `layer:fieldsize`, `layer:noFGR`, `layer:ratio`, `layer:avg`, `layer:oscbound`, `layer:excursion`, `layer:l2exc` | **PASS** | **PASS** | — | Lead + Part 3 line-by-line; Check 8: anharmonic oscillator $\mathcal J_q$ cancellation $>10^3\times$; exact $L^2$ exponent $(2-\frac{2}{m+2})\frac{m+2}{m+1}=2$; $\eta(f-f_0)=\int_0^{Y_t} uw(E+u)\,du$; $M_4(t)=o(t)$ in \eqref{layer:ratio}. |
| 17 | **Corollary 17** | `many` (`confinement.tex:321`) | — | **PASS** | **PASS** | — | Lead + Part 3 line-by-line; Check 4: removed-pole kernel limit $v-1/2$ & smoothness; Check 5: all exponent & shrinking-margin inequalities across $(m,\kappa,d)$. |
| — | **Section 8** | `decision` (`main.tex:233`) | — | **PASS** | **PASS** | — | Lead + Part 1 + Part 2; Check 10: exact defect identity (`diff=0`); Checks (1)–(7) verified; zero Rung 7 overclaiming. |

---

## 3. Detailed Findings & Surgical Fixes

### LRG-1 (Local Rigor Gap) — `paper/frame.tex:38–44` (Lemma 2 `moving:frame`, $h \in C^3$ at $r = 0$)
- **Exact text:** Lines 39–43 show that $\rho_1 = \int (-w DS)\,dv$ has continuous gradient ($\rho_1 \in C^1(\mathbb R^3)$) without proving a Hölder exponent for $\nabla\rho_1$, and line 43–44 concludes: *"The radial Poisson equation away from zero and interior regularity at zero give $h \in C^3$."*
- **Mathematical critique:** Standard non-radial elliptic interior regularity for $\Delta h = 4\pi \rho_1$ does **not** upgrade $\rho_1 \in C^1$ to $h \in C^3$ (Schauder requires $C^{1,\alpha}$).
- **Why the theorem is unaffected & 1-line surgical fixes:** $h \in C^3(\mathbb R^3)$ holds rigorously via either of two immediate 1-line arguments:
  1. *Radial Poisson at $r = 0$ (requires only radial $\rho_1 \in C^1(\mathbb R^3)$):* Since $\rho_1'(0)=0$, $g(r) = h'(r)/r = \frac{4\pi}{r^3}\int_0^r \rho_1(s)s^2\,ds$ satisfies $g'(r) = \frac{4\pi}{r^4}\int_0^r \rho_1'(s)s^3\,ds \to 0$ and $r g''(r) = 4\pi \rho_1'(r) - 4g'(r) \to 0$ as $r \to 0^+$. Thus every Cartesian third derivative $\partial_i\partial_j\partial_m h(x) = g'(r)(x_m\delta_{ij}+x_j\delta_{im}+x_i\delta_{jm})/r + (rg''(r)-g'(r))x_i x_j x_m / r^3 \to 0$ continuously at $x=0$.
  2. *Strict interior binding near $r = 0$:* Since $E_0 - U_0(0) = 1 > 0$, rescaling $v = \sqrt{2(E_0 - U_0(x))}\,\tilde v$ maps the edge singularity onto the fixed unit sphere $|\tilde v|=1$, so $\rho_1 \in C^{2,\gamma}$ near $r=0$ and Schauder interior regularity gives $h \in C^{4,\gamma} \subset C^3$ near $0$.

### FS-1 (Formulation Slip) — `paper/returns.tex:63–65` (Proposition 8 `sectiontest`)
- **Exact text:** Line 61 states *"the positive part of each such section has exactly one critical point, a strict maximum"* and line 66 refers to *"a positive trapped region"*, but line 64 drops the qualifier and asserts: *"An exact period of the distribution cannot have two distinct fixed points of its stroboscopic map **in that section** with no eigenvalue one."*
- **Explicit counterexample to the literal wording:** Line 55 defines the section as $(r, v_r) \in (0,\infty)\times\mathbb R$ at fixed $J > 0$. On the vacuum region $\{f_J = 0\}$ (and on $\partial\{f_J > 0\}$ because $f_0 \in C^1$ for $k > 1$), $df_J \equiv 0$, so the proof's identity $df_J(dP - 1) = 0$ (`returns.tex:79`) holds identically with no contradiction. An unoccupied ($f_J = 0$) test trajectory plunging into a periodically pulsating spherical star experiences a time-periodic 1-DOF radial Hamiltonian that can generically support Poincaré–Birkhoff chains of alternating nondegenerate elliptic centers and hyperbolic saddles in $\{f_J = 0\}$.
- **Surgical fix:** Change *"in that section"* (`returns.tex:64`) to *"in the positive part of that section"*. (Note: `STATUS.md:13` already states *"in the same positive reduced section"*, whereas `HANDOFF.md:13` repeats the compressed phrase *"in that section"*, logged as `ES-8`.)

### FS-2 (Formulation Slip) — `paper/frame.tex:103, 111–119` (Lemma 3 `moving:coercive`)
- **Exact text:** `frame.tex:103` introduces *"For a real comparison $b$"* and Lemma 3 omits *"spherical"* on $b$, whereas `frame.tex:28` explicitly writes *"for spherical $Z$"* and `frame.tex:95` explicitly restricts $Z$ to spherical rearrangements.
- **Explicit counterexample to the literal wording:** Set $Z = 0$ and $b = A D(v_1) = -A\partial_{x_1} U_0$ ($A \downarrow 0$), a spatial translation mode of the star. Every stated hypothesis of Lemma 3 holds: $b$ is real, $\|Z\|_2 + \|b\|_2 = O(A)$, $\|b\|_\infty = O(A) = o(1)$, and because $b = D(A v_1)$ is an exact coboundary, its orbit mean is **identically zero on every orbit** (closed or precessing). However, $\Delta(\partial_{x_1} U_0) = -4\pi \int w\,\partial_{x_1} U_0\,dv$ gives $K(wb) = -b$, hence $Lb = b + K(wb) \equiv 0$ and $\mathcal D_t(0, b) = 0$, whereas $c\|Z - wb\|_2^2 = c A^2 \|w\partial_{x_1} U_0\|_2^2 \asymp A^2 > 0$, violating \eqref{relcoerc}.
- **Impact & surgical fix:** Harmless to the paper's theorems because all comparisons $b$ built in `wave.tex` are spherical under the standing spherical setting (`main.tex:54`). Add *"spherical"* to $b$ in `frame.tex:103` and `frame.tex:112`.

### ES-1 through ES-8 (Editorial / Expositional Polish)
1. **ES-1 (`paper/main.tex:193–214`, Theorem 1):** Add *"for all sufficiently small $\varepsilon > 0$"* (needed for $T_* > 0$ and \eqref{fit}) and *"a fixed $c > 0$"* (matching Proposition 7 `returns.tex:12`).
2. **ES-2 (`paper/pendulum.tex:39–40`, Proposition 9):** Change *"$C^1$ in the spatial variables with continuous derivatives"* to *"phase variables $(\mathcal I, J, \theta)$"* with joint continuity of $\nabla_{\mathcal I, J, \theta} K$ in $(s, \mathcal I, J, \theta, \chi)$ (used for uniform continuity of $K_\theta$ at `pendulum.tex:70`); note that under Lipschitz $U_\psi$ alone, \eqref{layer:pde} holds along characteristics until $C^1_s C^2_\psi$ is imposed at line 100.
3. **ES-3 (`paper/pendulum.tex:430`, Theorem 13 proof):** Add one line justifying why $b_*$ and $c$ are real before complexification via time-reversal symmetry $S(x,-v) = -\overline{S(x,v)} \implies B(x,-v) = \overline{B(x,v)}, C(x,-v) = \overline{C(x,v)}$.
4. **ES-4 (`paper/pendulum.tex:472`, Proposition 14 proof):** Explicitly cite $\Omega_a < 0$ (so $b'(a) = -\Omega_a/\Omega_b < 0 \implies b(a) \ge A_*$) and $\rho(a) > 0$ on $[0, A_*)$ (so $h_0 = 0 \implies g = 0$ a.e.) from \cite[\S\S3–4]{cross}.
5. **ES-5 (`paper/frame.tex:166–181`, `paper/wave.tex:124–131`):** State $b \in C^1_{t,x,v}$ on the box/collar in Lemma 4; clarify that \eqref{gradcost} side condition $(\varepsilon L_0' \le 1)$ operates in the standing small-$\varepsilon$ regime so $O(\varepsilon)$ shifts remain inside the velocity strip of Lemma 5.
6. **ES-6 (`paper/horizon.tex:10–15, 138–145, 158–167`):** Cite Lemma 6 (`wavebounds`) and Claim 1 of Lemma 3 at line 11; note $\mathcal F_t(Z) \ge 0$ (from Lemma 3 Claim 1) alongside the upper bound $\mathcal F_t(Z) \le CY^2$ at lines 139–142; phrase the cutoff on line 159 as $\chi \equiv 1$ on $B(0, 5R)$ and supported in $B(0, 6R)$.
7. **ES-7 (`paper/confinement.tex:45–59`; `paper/main.tex:77` vs `frame.tex:38, 45`; `main.tex:117` vs `frame.tex:176`):** Note $2p \le 5.0002 < 6$ and $48AB - 3A^2 B = 3AB(16-A) > 0$ in Lemma 15; unify Hölder exponent notation ($\beta$ vs $\gamma$); note harmless symbol reuse of $B$ ($\frac12\{h,S\}$ vs $\|b\|_2$).
8. **ES-8 (`HANDOFF.md:13`, Phase B unblinded only):** Echoes FS-1's compressed phrasing (*"in that section"* instead of *"in the positive part of that section"*, whereas `STATUS.md:13` correctly says *"in the same positive reduced section"*).

---

## 4. Blind-vs-Unblinded Diff (Phase A vs. Phase B)

| Dimension | Blind Phase A (Frozen `2026-12-20T17:16:15Z`) | Unblinded Phase B | Diff / Assessment |
|---|---|---|---|
| **Finding counts (`F/SG/LRG/FS/ES`)** | `0 / 0 / 1 / 2 / 7` | `0 / 0 / 1 / 2 / 8` | **`+1 ES` (`ES-8` in `HANDOFF.md:13`) only.** Zero change to any TeX finding or mathematical verdict. |
| **LRG-1 (`frame.tex:38–44`)** | Caught blind (`C^1` $\not\Rightarrow C^3$ via general elliptic regularity at $r=0$). | Confirmed unaddressed in `AUDIT.md` / `HANDOFF.md`. | Stands unchanged. |
| **FS-1 (`returns.tex:64`)** | Caught blind (`in that section` omits `{f_J > 0}`). | Corroborated by `STATUS.md:13` (writes *"positive reduced section"*) vs `HANDOFF.md:13` (echoes *"in that section"*). | Stands unchanged + `ES-8` added for `HANDOFF.md:13`. |
| **FS-2 (`frame.tex:103, 112`)** | Caught blind (missing *"spherical"* on $b$, translation-mode counterexample $b = A D(v_1)$). | Confirmed; all constructions in `wave.tex` are spherical. | Stands unchanged. |
| **Equation count note** | Rough pre-aux grep estimate did not split multi-label aligns cleanly. | Exact `.aux` count in `replay.py` and `AUDIT.md`: **17 results, 49 labeled equations, 23 pages**. | Mechanical count confirmed exact. |
| **Numerical/symbolic checks** | 3 independent single-threaded blind Python scripts (10 checks: SymPy circular orbit + Lane–Emden RK4, SymPy simplex integrals + exact $L=2$ subtraction + RK4 $M_1, M_2, \Delta\mathcal H, D(s,r)$, 3×5 matrix scattering unitarity + negative-sign witness, kernel limit, Corollary 17 exponents, $k=1+10^{-4}$ Legendre dual, pendulum plateau $s=50$, anharmonic $\mathcal J_q$ cancellation, Duhamel Lie series, 1D integral & Sec. 8 identity). | Package stdlib-only `diagnostics/energy.py` & `diagnostics/pendulum.py` use complementary methods (exact rational work `1733/42840`, Gaussian-vs-triangle convolution, exact rational path fractions `1/48, -1/720`, 3-width Richardson RK4 extrapolation, crossing-count vs flux). | **100% agreement** across completely independent numerical methodologies; zero circularity. |
| **Rung 7 & receipt status** | Blind reading of `main.tex` Sec. 8 found zero overclaiming (*"Rung 7 remains open."*). | Confirmed across `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md`, and `milestone.json` (`"unfiled": true`, `"review": {"status": "pending"}`). | 100% honest scope discipline throughout. |

---

## 5. Isolated Replay & Mechanical Verification Summary

All replay operations were performed strictly inside `independent_audit_frontier_c_13a_trapping_fgr_gemini_20261220/replay/`, mirroring `frontier_c_resonant_layer_trapping_vs_fgr/` alongside read-only copies of all 13 external input files referenced in `verify/INPUTS.sha256`.

- **Host environment:** `Python 3.10.14`, `pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026)`, `Poppler 26.02.0`.
- **Official replay command:** `sh verify/reproduce.sh --with-inputs` (log: `logs/reproduce.log`)
  - Exit code: **`0`**
  - Closed package inventory: **20/20** file hashes verified against `PACKAGE.sha256` (no symlinks, no unlisted files).
  - Read-only sibling inputs: **13/13** file hashes verified against `verify/INPUTS.sha256`, plus verbatim line 3 of `../angle_time/notes/CONTRACT.md` verified in both `paper/main.tex` and `STATUS.md`.
  - Pending local receipt: `milestone.json` verified (`unfiled: true`, `review.status: pending`, `base_revision: 0`, all 19 evidence hashes matched).
  - Diagnostics & negative controls: `diagnostics/energy.py` and `diagnostics/pendulum.py` executed under `python3 -I -B -W error`, matching stored `.log` files byte-for-byte with empty stderr.
  - TeX build & PDF checks: 3-pass `pdflatex -no-shell-escape`, **23 pages** (`612 x 792 pts`), **0** final-pass warnings/errors/underfull/overfull boxes/missing characters/undefined references, **17** result labels in exact order, **49** labeled equations, **23/23** rendered PGM pages non-blank.
- **Explicit standalone `build.sh` + `cmp` check** (log: `logs/explicit_build.log`):
  - `verify/build.sh .build` exit code: **`0`**
  - `grep -icE '(^|[[:space:]])warning([:[:space:]]|$)|underfull|overfull|missing character|undefined reference|^!' .build/main.log` count: **`0`**
  - `cmp replay/frontier_c_resonant_layer_trapping_vs_fgr/.build/main.pdf <read-only-target>/paper/main.pdf` exit code: **`0` (BYTE-IDENTICAL)**
  - Both PDF SHA-256 digests: `94189d52c4c3291432dccaf9cc40e7e592b1be6a5f4538a9e171829080b44353`

---

## 6. UTC Audit Timeline

| UTC Timestamp | Milestone |
|---|---|
| `2026-12-20T16:47:56Z` | `AUDIT_START` — Audit directory initialized; `TMPDIR` confined inside audit dir. |
| `2026-12-20T16:47:56Z` | `START_HASHES_PINNED` — START SHA-256 and `stat` (mode, size, mtime) pinned for all 21 target files. |
| `2026-12-20T16:48Z–17:14Z` | Phase A strictly blind audit: full reading of all 7 `paper/*.tex` files (1,858 lines), 3 parallel read-only blind subagent audits, and 3 single-threaded blind Python verification scripts (10 checks, all PASS). |
| `2026-12-20T17:16:15Z` | `BLIND_FREEZE` — `blind/BLIND_VERDICTS.md` and all 5 blind scripts hashed into `hashes/BLIND_FREEZE_SHA256.txt` before opening any non-TeX file. |
| `2026-12-20T17:16:22Z` | `UNBLIND_START` — Read `STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/*`, `diagnostics/*`. |
| `2026-12-20T17:16:56Z` | `REPLAY_START` — Copied target + 13 mirrored sibling inputs into isolated `replay/` and ran `sh verify/reproduce.sh --with-inputs`, standalone `build.sh`, and `cmp`. |
| `2026-12-20T17:17:02Z` | `REPLAY_DONE` — Replay exit 0, 0 TeX warnings, byte-identical PDF verified via `cmp`. |
| `2026-12-20T17:17:33Z` | `END_HASHES_PINNED` — END SHA-256 and `stat` pinned; 100% invariance verified against START; `BLIND_FREEZE_SHA256.txt` re-verified `OK`. |
| `2026-12-20T17:18:52Z` | `AUDIT_COMPLETE` — Final report written to `REVIEW_FRONTIER_C_13A_TRAPPING_FGR.md`. |

---

## 7. Isolation Compliance & Hash/Stat Invariance Proof

- **Zero git commands executed.**
- **Zero `/tmp` files written** (`TMPDIR` pointed inside audit dir; zero shell here-docs used; all scripts written via `write_file`).
- **Zero modifications to target, sibling directories, shared registries, or handoffs.**
- **Blind freeze immutability:** `shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt` returned exit code `0` (`OK` on all 6 files in `blind/`, including `016fad96bcfd6a9b7c9e519398b8ce747357c91dc32561aab2c19846f6297f07  blind/BLIND_VERDICTS.md`).
- **Target invariance proof:**
  - `cmp hashes/START_SHA256.txt hashes/END_SHA256.txt` -> exit code **`0` (100% IDENTICAL across all 21 files)**
  - `cmp hashes/START_STAT.txt hashes/END_STAT.txt` -> exit code **`0` (100% IDENTICAL mode, size, and mtime across all 21 files)**

### Pinned Target File Table (START === END, All 21 Files)

| File | Mode | Size (bytes) | mtime (epoch) | SHA-256 (START === END) |
|---|---|---:|---:|---|
| `./HANDOFF.md` | `-rw-r--r--` | 6674 | 1797713099 | `a93bc57f1dd5b3a805c524ca0dcc8d6bc422f24826c16a203e70dc70cfa0859d` |
| `./PACKAGE.sha256` | `-rw-r--r--` | 1678 | 1797713290 | `7e2afb288493254919e44eb00b08f630efaf3f33c08660827e1862802253203c` |
| `./STATUS.md` | `-rw-r--r--` | 5234 | 1797712867 | `b01d2a9c197d2fb6e8fc97c86f3662a37b2d39763044547dde52d2f25b9c61e2` |
| `./diagnostics/energy.log` | `-rw-r--r--` | 470 | 1797712601 | `e2c3586809266575986a856bb95eae982b55dfc603a05dade8007da3aca88bc8` |
| `./diagnostics/energy.py` | `-rw-r--r--` | 3611 | 1797712576 | `6b9d444a30cb31e0ca885e2c80fffaf47e8da69a3203701bc85dd39797698bb6` |
| `./diagnostics/pendulum.log` | `-rw-r--r--` | 263 | 1797713187 | `c7f2f74b812c3b100b2ae34f6d2b312b8aaa2c846d92911464672acafcc7b75e` |
| `./diagnostics/pendulum.py` | `-rw-r--r--` | 6131 | 1797713173 | `69c376410cdc9b7651a986e1230a04fd5abfb6c75a6dbccc846b73f0c4daa114` |
| `./milestone.json` | `-rw-r--r--` | 7554 | 1797713290 | `e8fba8aa296bfbafc3c44bdf4f63a557b600d010252980271459111c9bc1fadf` |
| `./paper/confinement.tex` | `-rw-r--r--` | 18554 | 1797712441 | `efaca9f3ace76acc3f3262ebf7f92fd9dbe3e184e609d704dbb29a9651d85e4e` |
| `./paper/frame.tex` | `-rw-r--r--` | 9191 | 1797712032 | `f88b6e0475492b45f052eda657c0ab637e3ea97add743d7347373c5d486ef7ac` |
| `./paper/horizon.tex` | `-rw-r--r--` | 8452 | 1797712823 | `e8edb10273c60e7a3c2d8d702c188b19552bf617d2f87f1883dd84a1b1d478b8` |
| `./paper/main.pdf` | `-rw-r--r--` | 488095 | 1797713266 | `94189d52c4c3291432dccaf9cc40e7e592b1be6a5f4538a9e171829080b44353` |
| `./paper/main.tex` | `-rw-r--r--` | 13577 | 1797712810 | `a08f8568250fb24861f67d2f4d7c0b5761b7806eb97dc12e9cf0fd4bba586f1d` |
| `./paper/pendulum.tex` | `-rw-r--r--` | 23380 | 1797713026 | `d70063eb0d59d69634ca28a4525fc6e5afa85769d2d072921691aa9d10646874` |
| `./paper/returns.tex` | `-rw-r--r--` | 4348 | 1797712519 | `57e88814fe1617bcffdc0a1d5e96bcdd605bc94307575dc7105c44c9f65f850d` |
| `./paper/wave.tex` | `-rw-r--r--` | 9658 | 1797711698 | `dbc2d733453bd91577719bf6317b3c9fc95f4ccfb41e89678bbf7a65a095fdf1` |
| `./verify/AUDIT.md` | `-rw-r--r--` | 6517 | 1797713231 | `24803d1b34638190cc837300ec71947e9f65a2eb6afeabbc9d38fbd06da38e95` |
| `./verify/INPUTS.sha256` | `-rw-r--r--` | 1487 | 1797712742 | `99fa9b25528e5bb7db6f43e7b000b9306bd96e71ddca5ffcd9eec91baf1aac04` |
| `./verify/build.sh` | `-rw-r--r--` | 938 | 1797711797 | `b1055a6cb29e14ead63c90ca5d5f16683159e81b86ffea68472494da327bced2` |
| `./verify/replay.py` | `-rw-r--r--` | 6916 | 1797712867 | `b7598d5635aa6f538bc72a33c3db117ec911f157f531ccdc6906689f2c0c6c27` |
| `./verify/reproduce.sh` | `-rw-r--r--` | 456 | 1797711797 | `b3430d608321043e7029fc9333826693c96ee2a6507a26274c378d96d2e7edb8` |

---

## 8. Audit Artifacts Index (All Confined Inside Audit Directory)

- `REVIEW_FRONTIER_C_13A_TRAPPING_FGR.md` — Final report (this document).
- `blind/BLIND_VERDICTS.md` — Frozen Phase A verdicts (immutable since `2026-12-20T17:16:15Z`).
- `blind/verify_blind.py`, `blind/verify_blind_deep.py`, `blind/test_m2.py`, `blind/test_m2_gauss.py`, `blind/test_m2_exact.py` — Independent single-threaded blind Python verification scripts.
- `hashes/START_SHA256.txt`, `hashes/START_STAT.txt`, `hashes/BLIND_FREEZE_SHA256.txt`, `hashes/END_SHA256.txt`, `hashes/END_STAT.txt` — Cryptographic and metadata invariance proofs.
- `logs/timeline.log`, `logs/blind_verify_1.log`, `logs/blind_verify_2.log`, `logs/test_m2.log`, `logs/test_m2_gauss.log`, `logs/test_m2_exact.log`, `logs/reproduce.log`, `logs/explicit_build.log` — Execution logs.
- `replay/` — Isolated mirror copy of target + 13 read-only sibling inputs + standalone `.build/`.
