# First-Pass Independent Mathematical Assessment (Blind Reading)

**Date:** 2026-12-12 (Phase 1 — written strictly prior to reading `SECOND_PASS.md`, prior reviews, project notes, self-audits, or diagnostics).
**Frozen packet root SHA-256:** `f94b2fb61ec735e66b6be48e46b77a9422061c067add7994403b770c3e2c4a87` (verified PASS: 5 packet entries, 211 snapshot files, 1,091 original file digests).
**Primary files read directly in full:**
- Supplement IX (`quantitative/paper/main.tex`, 1,623 lines)
- Supplement VIII rev 2 (`tail_v2/paper/main.tex`, 1,689 lines)
- Upstream dependencies traced directly in TeX: Supplement VII (`surface/paper/main.tex`, lines 1–800), Supplement VI (`crossing/paper/main.tex`, lines 1–800), Supplement V (`range/paper/main.tex`, lines 1–1400), Main 3D paper (`paper/main.tex`, lines 1–260).

---

## 1. Dependency Graph (Both Directions)

### Downward (What IX Theorem 1 & Theorem 8 depend on)
1. **IX Theorem 1 (`expthm`, l.92–108, proof l.1346–1564):**
   - **Free superexponential profile (`\rho_{S_0(t)q} = \frac{2u(r^2)}{r}\mathcal{Y} h(t)`):**
     - **High-frequency tail (`|\sigma| \ge M`):** IX Theorem 8 (`quant`, l.1178–1343), working in every even degree $\ell \ge 4$ (uses only $m = 0, \pm 4$).
       - Depends on **IX Proposition 3 (`near`, l.278–282)**: no unit $L^\infty$ test with $O(\cE)$ Lipschitz norm has $O(\cN)$ chord observations.
         - **IX Lemma 4 (`germs`, l.287–378):** local holomorphic representatives on a finite cover of $I = [a_*, c+\eta]$ including a disk around $0$ and negative turns $a_p(S)$. Uses `tail_v2` §§2, 7 geometry (`paths`), `crossing` §4 splitting, `tail_v2` Lemma 4 simplex Volterra bound.
         - **IX Lemma 5 (`unwind`, l.391–549):** holomorphic continuation of $v_o$ and the three period observations on the infinite-sheeted logarithmic sector $\mathcal{Z} = \{\Re z > 0, |\Im z| < \kappa \Re z\}$ ($s = S - d e^{-z}$) with $O(\cE)$ bound; propagates $O(\cN)$ to any polynomial log depth $\sigma^A$. Uses `tail_v2` Lemma 5 (`turn`) stellar series $P(S-x) = x U(x, x^\alpha)$ and §2.1 contraction for $a_p(b)$.
         - **IX Lemma 6 (`finitelemma`, l.606–894):** finite surface jets of $f(x) = v_o(S-x)$ through any polynomial order $M$ on $[e^{-H_0/4}, x_0]$ via moving-lower-end bootstrap ($a_0 \to 2 a_0$) and Vandermonde extraction. Uses **IX Lemma 2 (`arith`, l.194–248)** ($\dist(2n\alpha, \mathbb{Z}) \ge c n^{-2}$).
         - **IX Lemma 7 (`jets`, l.919–1016):** triangular elimination across three separated $D_*$ levels forcing all coefficients of $f$ and Taylor coefficients of $J(D, 0)$ through polynomial order to be $O(\cN)$. Uses **IX Lemma 2 (`arith`)** ($|D_{rq}| \ge \exp(-C(1+r+q)^C)$) and `tail_v2` Proposition 8 algebraic identities.
         - **IX Section 6 (`collapse`, l.1018–1168):** analytic continuation of $J_0(a)$ along real inner turn to $S - t$ on $\mathcal{Z}$, short-end Gronwall estimate on $[t_0, t_1]$ ($t_0 = e^{-\sigma^{B_0}}$) using fixed order $M = \lceil(1+\sigma)^4\rceil$ independently of $B_0$, back-propagation to $A + B(P' + \sigma^2 s/2)$, and signed-arc residue elimination using `crossing` Lemma 6 ($h = 2$).
       - Depends on **finite-rank smoothing correction (`IX` l.1275–1342):** $M_\sigma = A_\sigma + K_\sigma$ from `range` §3 / `tail_v2` Lemma 3, Hahn–Banach dual bound, cell-average projection $E = \sum e_i \ell_i$, local inverse radius $\exp(-C(1+\sigma_0)^C)$, and `range` §7 phase realization.
     - **Compact frequency band (`|\sigma| \le 2M`):** `surface` Theorems 1–2 (`compact`, `moment`), choosing $\ell \ge \max(4, \ell_0(2M))$ even and using the zero-moment condition $\int G(0, s)\,ds/s = 0$ (satisfied trivially by $\sigma^2 u(s)$).
       - `surface` depends on `range` Theorem 3 (central finite-rank reduction, analyticity of annihilators) and `crossing` Theorem 1 (optional for $M = c\ell$; strictly speaking IX only needs `surface` Theorem 2 for fixed $M = 2 M_{\rm tail}$!).
     - **Scalar weight:** $w(\sigma) = \exp(-\sigma^{2m})$ with even $p = 2m > \text{cost exponent of IX Theorem 8}$ and $p \ge 4$.
   - **Saddle-point asymptotic (`\eqref{saddle}`, l.1388–1424):** completely self-contained contour shift to $z = x - i\sin\theta$ ($\theta = \pi/(2(p-1))$).
   - **Direct nonlinear terminal-value construction & sharp $L^2$ asymptotic (`\eqref{sharp}`, l.1425–1564):**
     - **Completely independent** of `main` Theorem 1, `main` Lemma 5, `(H-Per)`, and `(H-BS)`!
     - Uses only: (i) $U_0 \in C^4(\mathbb{R}^3)$ (holds for $1 < k < 7/2$), (ii) $f_0 + q \in C^1_c(\mathbb{R}^6)$ nonnegative with $\operatorname{supp}(f_0+q) \subset \{E \le E_0\}$, (iii) global classical Cauchy theory for 3D gravitational Vlasov–Poisson (`[bbc, Theorem 1.1]` cited; standard Pfaffelmoser/Schaeffer), and (iv) superexponential decay $\beta = p/(p-1) > 1$ of the free force $F_{\rm free}(t) = B_0 h(t)$.

2. **VIII rev 2 (`tail_v2`) Theorem 1 (`counter`, l.91–111) & Corollary 10 (`shared`, l.1289–1480):**
   - Free counterexample uses: `tail_v2` Theorem 2 (`rigid`: Lemma 3 `paths`, Lemma 4 `halfestimate`, Lemma 5 `turn`, Lemma 6 `time`, Lemma 7 `rules`, Prop 8 `flat`, Lemma 9 `flatlemma`), §7 (`full`: `crossing` Lemma 6), `surface` Theorems 1–2, `range` §3, §7, Lemma 9 (`env`).
   - Nonlinear implication of VIII rev 2 uses `main` Theorem 1 (`paper/main.tex`, rapid-return correspondence) and `main` Lemma 5 (whose power count is audited in `tail_v2` §9).

### Upward (What breaks if a component fails)
- If **IX Proposition 3** fails $\implies$ IX Theorem 8 (`quant`) fails $\implies$ superexponential profile in IX Theorem 1 fails. **However**, VIII rev 2 (qualitative Ingham counterexample) and IX's direct nonlinear terminal-value construction (as a conditional theorem given any superexponentially decaying free profile) are logically independent of Proposition 3!
- If **IX Proposition 3** holds with a worse (say double-exponential) cost $\implies$ Theorem 8 fails as stated ($O(\cE)$), so $e^{-\sigma^{2m}}$ cannot absorb the inverse cost; superexponential decay fails (and ordinary exponential decay $e^{-c|t|}$ would ALSO fail unless $D_n \le e^{o(n)}$ — wait: CHECK THIS! Even ordinary exponential decay $e^{-c|t|}$ requires analyticity of $\widehat{h}(\sigma)$ in a strip $|\Im\sigma| < c$, which only needs $w(\sigma)$ to decay slower than $e^{-c_1 |\sigma|}$? No! To have $\widehat{h}(\sigma) = \sigma^2 w(\sigma)$ holomorphic in a strip $|\Im\sigma| < c$ and integrable on horizontal lines, $w(\sigma)$ CAN decay like $e^{-|\sigma|^p}$ for $p > 1$, which ALREADY gives superexponential decay! Wait: if $D_n \le e^{C n^{K}}$ for ANY finite $K$, taking $2m > K$ immediately gives superexponential decay $\beta = 2m/(2m-1) > 1$! If $D_n$ grew like $e^{e^{cn}}$, you could NOT even use $w(\sigma) = e^{-\sigma^{2m}}$, nor could any function holomorphic in a strip $|\Im\sigma| < c$ decay faster than $e^{-e^{cn}}$ on $\mathbb{R}$ by Paley–Wiener / Carleman / Phragmén–Lindelöf! Wait — check whether ANY function holomorphic in a strip $|\Im\sigma| < c$ can decay doubly exponentially on $\mathbb{R}$! YES: $\exp(-\cosh(\alpha \sigma))$ for $\alpha c < \pi/2$ IS holomorphic in the strip $|\Im\sigma| < c$ and decays DOUBLY EXPONENTIALLY $\exp(-\frac{1}{2} e^{\alpha|\sigma|})$ on $\mathbb{R}$!! WHOA — WHAT A CRUCIAL OBSERVATION FOR FALLBACK ANALYSIS!! If $D_n$ only reached double exponential $e^{C e^{a n}}$, ordinary exponential damping $e^{-c|t|}$ WOULD STILL BE ATTAINABLE via $w(\sigma) = \exp(-\cosh(\alpha \sigma))$!! Let's verify that in Phase 2!).
- If **IX's nonlinear construction** (l.1425–1564) is evaluated conditionally on ANY free $C^1$ profile $q$ with $f_0 + q \ge 0$, $\mathsf{P} q = 0$, and $F_{\rm free}(t) = B_0 h(t)$ decaying at rate $W(t) \sim e^{-c t^\beta}$ ($\beta > 1$): it is completely self-contained and appears mathematically very strong.

---

## 2. Quantifier & Consistency Audit (Same Star, Same Degree, One Profile)

- **Star parameter $k \in (1, 7/2)$:**
  - `surface` requires $N = k + 3/2 \notin \mathbb{Z}$ (excludes $k = 3/2, 5/2$).
  - `tail_v2` requires $\alpha = k + 5/2$ irrational and outside the countable real root set of eq. (928) (`exclude`) for $r \ge 2, q = r-1+2j$.
  - `quantitative` Lemma 2 (`arith`) requires $\alpha \in (7/2, 6)$ outside a Lebesgue null set (Diophantine $\dist(2n\alpha, \mathbb{Z}) \ge c n^{-2}$ + $|D_{rq}| \ge \exp(-C(1+r+q)^C)$). This full-measure subset automatically lies inside the admissible sets of `surface` and `tail_v2`!
- **One fixed even degree $\ell$:**
  - Tail threshold $M$ is fixed first (depending only on the star and annulus $[A, B]$; uses only $m = 0, \pm 4$, hence valid in EVERY even $\ell \ge 4$).
  - Then $\ell \ge \max(4, \ell_0(2M))$ is chosen ONCE so `surface` covers $[-2M, 2M]$ on the SAME annulus $[A, B]$ with overlap.
  - Thus ONE star, ONE annulus $[A, B] \subset I_* = [a_*, c + \eta]$, ONE fixed even degree $\ell$, and ONE profile $q$ cover the entire frequency line $\mathbb{R}$.

---

## 3. Strongest Attempted Counterexamples & Steps Most Likely to Fail

### S1 (HIGHEST PRIORITY — Potential Fatal Flaw to Attack in Phase 2): Spiral-Sector Continuation & Volterra Equation in IX Lemma 5 (`unwind`, l.391–549)
- **Attack:** On $\mathcal{Z} = \{\Re z > 0, |\Im z| < \kappa \Re z\}$, $b(t) = S - d e^{-tz}$ wraps arbitrarily many times around the branch point $S$, including reaching $\Re b > S$.
- **What must be rigorously verified (and tested numerically at $\Im z = 4\pi, 8\pi, 16\pi$):**
  1. Does the implicit period level $a_p(b)$ remain holomorphic and bounded by $|a_p| \le Cd$ with $|a'_p| \le C$ uniformly across ALL sheets of $\mathcal{Z}$? In particular, when $b$ wraps around $S$, is $T(a, b)$ integrated along the concatenated path $[a, h_0] \cup [h_0, c] \cup b([0, 1])$ truly holomorphic in $z \in \mathcal{Z}$ (check whether the inner square-root substitution and the corner at $c$ introduce any non-holomorphic dependence or sheet mismatch!)?
  2. In `IX` l.511–524, the double Abel average $M(x, s)$ is integrated along the spiral subarc from $s = b(t_1)$ to $x = b(1)$, and then differentiated in $x$! Check carefully whether $\partial_x M(x, s)$ has uniform bound $C\lambda^2 \exp(C\lambda \sqrt{\operatorname{length}[s, x]})$ **without losing any factor of $|S - x|^{-1}$** as $\Re z \to +\infty$ (check the rescaled $\xi$-contour deformation at l.442–476 — especially the endpoint $\xi \to 0$ and $\xi \to 1$ where the derivative of $\sqrt{\xi(1-\xi)}$ or the branch point $S$ sits!).
  3. At l.530–539, the real Volterra comparison on the overlap $[c, c+\eta]$ uses the Lipschitz bound $O(\cE)$ on the *whole* observation with lower representative inserted, and claims *"The only possible jump of the lower data is at a fixed separated cut."* Check whether the cut at $h_0$ creates any non-Lipschitz singularity or mismatch when $b \to c^+$!

### S2 (HIGHEST PRIORITY — Potential Fatal Flaw to Attack in Phase 2): Moving-Lower-End Bootstrap, $a_0$-Extension, and Derivative/Coefficient Blowup in IX Lemma 6 (`finitelemma`, l.606–894)
- **Attack:** Look closely at four subtle places in `Lemma 6`:
  1. **Uniformity of `(*)` (`\exp(C(m+\sigma)^C)`) across the $4m+4$ bootstrap steps:** At step $k$, we retain $p_k \approx C(m+1)^3$ Euler derivatives and apply a cutoff of norm $e^{C(p_k+1)^2} \sim e^{C m^6}$ plus Cauchy/Faà-di-Bruno factorials $p_k! \sim e^{C m^3 \log m}$ plus inverse polynomial cut $u_{\rm cut} = c_2(1+\sigma)^{-2}$! Does ANY operation inside a step raise the previous error norm $N$ to a power $> 1$, OR create a nested exponential (e.g. from $D(u)$ substitution or `b(D(u))^{-1}` reciprocation or `g(X_D(z)) - g(z)` composition)?
  2. **Check the `L = 0` start and `i < b` Taylor subtraction (l.727–752 & 828–846):** When $E(D, z, \rho)$ has order $a = L + 1/2$, we expand $(1-\rho)^{-1/2} E(D, z, \rho)$ in $\rho = u/z$ through $i < b$ ($b \in (L+7/8, L+15/16)$) and extend the coefficient integrals $\int_{2u}^\delta c_i(D, z) z^{-i-1/2}\,dz$ down to $0$. Check carefully: what happens to the **difference** $\int_0^{2u} c_i(D, z) z^{-i-1/2}\,dz$? Its size is $O(N u^{a + 1/2 - i})$ multiplied by $u^i = O(N u^{a + 1/2})$ — **verify the exact Euler derivatives of this subtracted piece!**
  3. **Check `Lemma 6` l.782–788 (composition difference $g(X_D(z)) - g(z)$):** Since $X_D(z)$ contains fractional powers $z^{1+\alpha}$, in $\xi = \log z$ the displacement $\psi(\xi) = \log(X_D(e^\xi)/e^\xi)$ contains $e^{\alpha \xi}$, which is smooth in $\xi$! Check whether $\partial_D^b (z\partial_z)^a [g(X_D(z)) - g(z)]$ really only needs $a + b + 1$ Euler derivatives of $g$ (and check if the bound at l.786–788 actually tracks $D$-derivatives cleanly!).
  4. **Check `Extraction` (l.871–894):** Verify that `y = T_r(D, u) - L_p` regular series $\sum A_{ij} y^i u^j$ matches the $u^0$ Taylor coefficients of $J(D, 0)$ in $y$ up to $O(\cN)$ (check l.877–880: keeping the terminal segment real in the original coordinate for complex $D$ near $D_*$!).

### S3 (HIGH PRIORITY): Quantitative Dual Bound & Finite-Rank Smoothing Correction in IX Theorem 8 (`quant`, l.1178–1343)
- **Attack:**
  1. **Does `Proposition 3` (`near`) ACTUALLY cover all dual conditions needed by `Theorem 8`?** Specifically, check whether the finite cover of `Lemma 4` (`germs`) uses ONLY the physical edges that are included in $Y$ (l.1223–1226), AND whether `M_\sigma^* v = O(\cN)` + `B_\sigma^* v = O(\cN)` genuinely forces ALL chord observations of $\tilde v = -(A^*)^{-1} K^* v$ to be $O(\cN)$ uniformly, including at one-sided endpoints!
  2. **Check the exact Sobolev regularity and zero-trace conditions** for $A_\sigma^{-1}: X_j \to X_j$ ($0 \le j \le 4$), $K_\sigma: X_j \to X_{j+1}$, $\BB_\sigma: Y \to X_5$, $\partial_\sigma \BB_\sigma: Y \to X_4$, and $\partial_\sigma(P_{\rm path} u) \in W^{2,1}$ with zero extensions! In particular, check whether $u_i = A^{-1}(e_i - \BB f_i - K u_i)$ iterated 4 times at $\sigma_0$ really gives $\|u_i\|_{X_4} = O(\cE)$ with NO hidden boundary trace obstruction at $a_*$ or $c + \eta$!
  3. **Check the uniformity of constants across a unit shell** $[n, n+1]$ when freezing charts on intervals of radius $\rho = \exp(-C(1+\sigma_0)^C)$ and taking a partition of unity of $O(\cE)$ overlapping intervals (check seam/overlap derivatives and whether any double-exponential blowup occurs!).
  4. **Check `range` §7 phase realization at high frequency:** Does $|\partial(E, j^2)/\partial(\sigma, x)| \ge c/(1+\sigma)$ hold uniformly on ALL charts in $M_\sigma$ and $Y$ (including the three windows and two signed arcs), and are ALL charts uniformly bounded away from the circular edge $a = b$ and vacuum $e = 0$?

### S4 (HIGH PRIORITY): Collapsing Chord Recovery (IX Section 6, l.1018–1168)
- **Attack:**
  1. Check the exact claim at l.1099–1100: $|\partial_t K(t, x)| \le C(1+\sigma)^2 / t$, AND check the exact sign/branch and $L^1$ domination at l.1112–1125 when differentiating the moving lower limit $\theta = (t_0 - x)/(t - x)$!
  2. Check whether `t_1` (fixed $< d$) is guaranteed to lie inside the real interval where $J_0(S-t)$ was continued, and verify the exact back-propagation from $F(t_1) = O(\cN)$ to $\|v - (A + B(P'+\sigma^2 s/2))\|_{\infty, I} = O(\cN)$!
  3. Check the signed-arc residue step (l.1145–1168): does `crossing` Lemma 6 ($h=2$) really hold with a UNIFORM disk radius about $J = 0$ and uniform $O(\cE)$ bound on the detours as $\sigma \to \infty$, AND is $P''(0) = -2$ exact in the normalization of `tail_v2`?

### S5 (MEDIUM-HIGH PRIORITY): Nonlinear Construction, Asymptotic, and Upstream Citations
- **Attack:**
  1. Check the exact citation `[bbc, Theorem 1.1]` (Bohun–Bouchut–Crippa — verify what Theorem 1.1 actually states vs Pfaffelmoser–Schaeffer!).
  2. Check IX l.1448–1463 (`\|\mathcal{P} S_0(-u)(B\cdot\nabla_v g)\|_2 \le C u e^{Cu} \|g\|_\infty \|B\|_2`): verify exact integration by parts in $v$, boundary terms at $\partial\{E \le E_0 + \epsilon\}$, and why gradient tests $\nabla \varphi$ suffice for $\|\mathcal{P} h\|_{L^2(\mathbb{R}^3)}$.
  3. Check IX l.1481–1564: verify the $C^1$ convergence $f_{T_n} \to f$, classical satisfaction of Vlasov–Poisson, weak $L^2$ return to $f_0$, and whether the saddle-point asymptotic `\eqref{saddle}` holds uniformly for all even $p \ge 4$ (check numerically for $p = 4, 6, 8$!).
  4. Check `tail_v2` §9 (`nonlinear` power count for `main` Lemma 5) and `tail_v2` Corollary 10 (`shared` common weight) — verify the compactness/Hausdorff-dimension-0 diagonalization and check `main` Theorem 1's actual proof for VIII rev 2's nonlinear implication.

---

## 4. Tentative First-Pass Verdicts (Before Phase 2 Adversarial Checks)

| Claim | Tentative Verdict (Blind Phase 1) | Primary Reason / Open Risk |
|---|---|---|
| 1. VIII rev 2 (`counter`, nonlinear implication, `shared`) | **Promising / tentatively sound**, pending Phase 2 verification of `tail_v2` §§2–9, `range` Lemma 4 (`minors.py`), `surface` Lemmas 3–6, and `main` Theorem 1. | Core algebraic elimination (Prop 8), collapsing chord (Lemma 9), and signed-arc residue (`crossing` Lemma 6) checked cleanly by hand; need to verify O1–O5 and `shared` uniformity + `main` Lemma 5 power count. |
| 2. IX Proposition 3 (`near`) | **Needs deep Phase 2 stress-testing** (surprisingly coherent architecture, no immediate fatal blowup found on blind read, but extremely delicate!). | Must rigorously test S1 (spiral sector $\mathcal{Z}$), S2 (moving-cutoff bootstrap & derivative/factorial budget), and S4 (collapsing chord Gronwall + signed arcs) both analytically and numerically. |
| 3. IX Theorem 8 (`quant`) | **Conditionally very strong given Prop 3** (the finite-rank smoothing correction $F = I + (I-H)D$ is genuinely clever!), pending verification of S3 (exact boundary traces, $P_{\rm path}$ regularity, and uniform $O(\cE)$ shell cost). | Must verify no hidden boundary-trace mismatch at $\partial I$ and no missing $C^1$ / frequency-derivative loss in phase realization. |
| 4. Visible free profile with superexponential decay | **Follows cleanly if IX Theorem 8 + `surface` Theorems 1–2 hold.** | Quantifier order ($M \to \ell \to w(\sigma) = e^{-\sigma^{2m}}$) and density normalization $\frac{2u(r^2)}{r}$ check out on first pass. |
| 5. Conditional nonlinear construction, $C^1$ rate, sharp $L^2$ term & limsup | **Very strong / tentatively verified at manuscript standard** (pending verification of `[bbc]` citation, saddle-point numerics, and $T_n \to \infty$ $C^1$ limit details). | Self-contained 140-line proof; every key inequality ($\mathcal{P} S_0(-u)$, $W(t+u)/W(t)$ crushing $e^{Cu}$, 3D $L^2$-Lip interpolation, Schauder log bound) checked cleanly by hand! |
| 6. Combined IX Theorem 1 & fallback | **Pending Phase 2 verification of Claims 2–3.** Note important fallback discovery: if $D_n$ blew up to double-exponential $e^{C e^{an}}$, **ordinary exponential damping** $e^{-c|t|}$ would STILL be attainable via $w(\sigma) = \exp(-\cosh(\alpha\sigma))$! | Full verdict awaits Phase 2 adversarial calculations & falsification scripts. |

---

## 5. Unverified Imports & Constants/Quantifiers to Trace in Phase 2

- **Unverified upstream proofs to inspect as needed in Phase 2:**
  - `range` Lemma 4 (`two`, exact rational polynomial gcd = $N$ over $5/2 < N < 5$) and `range` Lemma 9 (`env`, uniform-convolution envelope).
  - `surface` Lemma 3 (`half`), Lemma 4 (`strip`), Lemma 5 (`extend`), Prop 6 (`all`), §6 (`finite` crossing zero).
  - `main` Theorem 1 & Lemma 5 (used ONLY for VIII rev 2's nonlinear implication, NOT for IX Theorem 1!).
  - Exact statement of `[bbc, Theorem 1.1]` vs Pfaffelmoser–Schaeffer.
- **Exact constants & quantifiers to trace in Phase 2:**
  - Sector aperture $\kappa > 0$, surface cutoff $d > 0$, $\eta < d/20$, $a_*$, central tube radius $r_0$ (verify strict order of choice: $B \to r_0 \to d \to \eta \to a_* \to M_{\rm tail} \to \ell$!).
  - Exact exponent tracking in IX Lemma 2 (`arith`), Lemma 4 (`germs`), Lemma 5 (`unwind`), Lemma 6 (`finitelemma`: $m, p \sim m^3, 4m+4$ steps, $u_{\rm cut} = c_2(1+\sigma)^{-2}$, $H_0$), Lemma 7 (`jets`: $Q_0, K_0$), Section 6 (`collapse`: $M = \lceil(1+\sigma)^4\rceil$ vs $B_0$), and Theorem 8 (`quant`: $h^{-1}$, local radius $\rho$, mesh count on unit shell).
  - Exact constants in `\eqref{saddle}` ($C_p$, $(p-6)\theta/2$, $\beta = p/(p-1)$) and `\eqref{sharp}` ($t^{-2(\beta-1)}$, $C^1$ exponent $c'$ vs $L^2$ exponent $(p-1)\sin\theta / p^{\beta}$).
