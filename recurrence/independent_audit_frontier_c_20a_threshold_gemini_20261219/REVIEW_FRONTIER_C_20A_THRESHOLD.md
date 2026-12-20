# INDEPENDENT STRICT BLIND HOSTILE CROSS-MODEL AUDIT — FRONTIER C · 20A

**Target Package (READ-ONLY):** `recurrence/frontier_c_k2_sharp_damping_echo_threshold/`
**Package Author / Producer:** Codex (`Frontier C, 20A, 2026-12-19`)
**Independent Auditor (3rd Model Family):** Gemini Neon (XHigh)
**Audit Directory:** `recurrence/independent_audit_frontier_c_20a_threshold_gemini_20261219/`
**Audit Protocol:** Strict Blind Phase A (`paper/main.tex` & `paper/echo.tex` ONLY + independent blind Python symbolic/numerical verification + SHA-256 freeze of `blind/BLIND_VERDICTS.md`) followed by Unblinded Phase B (metadata, `verify/AUDIT.md`, diagnostics, sibling import cross-checks across all 5 predecessor packages, and isolated replay).
**Isolation Compliance:** ZERO git commands run; ZERO `/tmp` files written (`TMPDIR` confined to audit directory, no shell here-docs); target package and all sibling directories kept strictly read-only (`START == END` SHA-256 and `stat` invariance confirmed 100%).

---

## 1. Executive Verdict & Severity Counts

### Summary Counts (`F / SG / LRG / FS / ES`)

| Severity | Definition | Phase A (Blind, Frozen) | Phase B (Final) | Diff (Blind → Final) |
|---|---|---:|---:|---|
| **F** | Fatal mathematical flaw (falsifies a theorem or breaks proof beyond local repair) | **0** | **0** | `0` |
| **SG** | Serious gap (major unproved step or missing structural hypothesis) | **0** | **0** | `0` |
| **LRG** | Localized repairable gap (genuine mathematical imprecision, loose numerical constant, or missing minor quantifier fixable locally) | **5** | **4** | `-1` (`LRG-3` resolved by unblinding `17C` §3 → `ES-12`) |
| **FS** | Framing / Scope issue (Rung 7 overclaiming, hidden unconditional claim, diagnostic used as proof) | **0** | **0** | `0` |
| **ES** | Editorial / Stylistic / Packaging precision note | **11** | **13** | `+2` (`ES-12` downgraded from `LRG-3`; `ES-13` non-math replay relocatability) |

### Overall Assessment for Packaging the Flagship $k=2$ Paper

**CONDITIONAL PASS — READY FOR PACKAGING AFTER 4 MINOR LOCAL REPAIRS (`0 F`, `0 SG`, `4 LRG`, `0 FS`, `13 ES`).**

1. **Decisive Referee Check #1 (Exact Same-Class Horizon Matching):** **SURVIVED HOSTILE AUDIT.**
   - **Theorem 1 & Corollary 2** (unconditional on spectral/linear premises) establish a rock-solid truncated virial energy-deficit lower bound $\sup_{t\in[s,s+1]} d_Y(U_f(t), U_*) \ge c_*\min(1, \Delta)$ on *every* unit interval in $L^2, L^\infty, H^1$ modulo arbitrary translations and rotations, allowing escaping tails. Every critical sign ($\nabla^2\phi \le 2\,\mathrm{Id}$, $4K_f + 2W_f = -4\Delta + 2(W_* - W_f)$, exterior $L^\infty$ nonpositivity $m(r) \le M_*$, and eq. `(2.2)` $\Delta = -\int Eh + (8\pi)^{-1}\|\nabla U_h\|_2^2$) verified analytically and numerically to $10^{-13}$–$10^{-15}$ on the $n = 3.5$ Lane–Emden polytrope.
   - **Theorem 3** (conditional on explicitly verified `\cite{cut}` Theorem 4 & §2.2 imports) matches the positive damping horizon and virial breakdown horizon **exact up to constants (no log loss)** in the *exact same regularity class*: $\gamma = 1/\beta$ on regular mean-free spherical balls ($q \ge 13$ in $H^q$ or $W^{q,\infty}$, or fixed Gevrey $\sigma > 1$) in $L^2$ for $1 \le \beta \le 5/2$ and $\gamma = 1$ in $H^1$ ($\beta = 1$), as well as in the defining-energy class `(3.1)` (including a genuine free-boundary moving-surface upper test). The transverse-shift exclusion of $H^{5/2}$ and $W^{3,\infty}$ is exact.
   - On full balls (spherical or 3D) for every $\beta > 0$, and on regular mean-free balls for $\beta > q$ (even against arbitrary static fits), the optimal horizon is **exact $\gamma = 0$** (modulo two localized repairs in Corollary 9's proof, `LRG-1` and `LRG-2`).

2. **Decisive Referee Check #2 (Referee-Proof Bedrossian Quantifiers):** **SURVIVED HOSTILE AUDIT.**
   - **Theorem 4 & Lemmas 5–6** (conditional on explicitly verified `16D` & `17C` imports) have the exact referee-proof quantifier order: fix $q, X, \epsilon > 0, P > 0$ first $\implies$ fix $a, p, \rho, d, y_j, D_0, A, F$ independently of $\delta$ $\implies$ for *every* sufficiently small exact radius $\delta > 0$, IVT produces an autonomous launch (spherical or purely degree-2 nonradial) with $\|h\|_X = \delta$ exact and $\|h\|_{C^1} \le C\delta$, yielding fitted gap $\ge c\delta(1+s_{d-1})^{-q}\log^P(1/\delta)$ in $L^2, L^\infty, H^1$ against $U_*$, quiet time $s_-$, and complete linear prediction $U_* + V(s_j)$.
   - **Corollary 7** rigorously locates the exact first failure on this constructed family to $(dL + M)/(d-1) + o(L)$ (with polylogarithmic uncertainty in time), while honestly noting this does not minimize over the entire norm ball.
   - **Theorem 8** defeats every finite modulus $C(r_0)$ at every fixed sufficiently small exact radius $r_0$ against arbitrary static fits $Q_h$ for all $\beta > q$ ($q \ge 1$) and at equality $\beta = q$ for $q \ge 2 - \zeta_*$ (cleverly using integrated time-norm averaging on $I_1$ and $[L/2, L/2+1]$ to avoid shrinking $u_0$).
   - **Proposition 11 & §6.1–6.2** give an independent, exact derivation of the one-sided Hardy model $\widehat M(\eta) = -4\pi\eta^{-3}\mathbf 1_{\eta>0}$ and ordered scalar integral prefactor $(2\pi)^r (K-r)^{r-3} K^3 / (\prod m_j)^2$, confirming every crossing table row and exposing the norm-renormalization discrepancy of high-frequency launches in `\cite{edge}`.

3. **Zero Rung 7 Overclaiming (`0 FS`):** Across `paper/main.tex`, `paper/echo.tex`, `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, and `diagnostics/*`, every conditional dependency is disclosed, Rung 7 is explicitly left open, verbatim Contract line 3 is preserved, and zero diagnostic script is treated as a proof input.

---

## 2. Full Result-by-Result Verification Table

| # | Result (`label`) | Location | Blind Status | Final Status | Summary of Adversarial Verification & Issues |
|---|---|---|---|---|---|
| 1 | **Theorem 1** (`th:virial`) Energy deficit | `main.tex:125–182` | VERIFIED (`ES-4`) | **VERIFIED** (`ES-4`) | Unconditional. Shell formula $W_f = -\int m\,dm/r = -\frac12\int m^2 r^{-2}dr$, $\nabla^2\phi \le 2\,\mathrm{Id}$, $4K_f+2W_f = -4\Delta + 2(W_*-W_f)$, exterior $L^\infty$ nonpositivity allowing escaping tails, odd-field reflection + translation bound $c\min(1,|2a|)$, $H^1$ from $L^2$. Numerically verified on $n=3.5$ Lane–Emden with escaping shell. |
| 2 | **Corollary 2** (`co:balls`) Fixed radii and powers | `main.tex:184–249` | VERIFIED (`ES-5,7`) | **VERIFIED** (`ES-5,7`) | Unconditional. Exact eq. `(2.2)` $\Delta = -\int Eh + (8\pi)^{-1}\|\nabla U_h\|_2^2$; $h_1$ ($\Delta_1\ge cr$), $h_2\propto D((x\cdot v)\psi)$ ($\Pi h_2=0$, zero moments, $\int|x|^2 h_2 = -2\int(x\cdot v)^2\psi < 0$, $\Delta_2>0$); Gevrey $G^\rho_c \subset G^\sigma_\lambda$ ($\rho<\sigma$); short-time $H^1\to H^2_x\hookrightarrow L^\infty$ uniform lower bound; $\psi(E,J)L_3$ zero-density remark verified. |
| 3 | **Theorem 3** (`th:match`) Equal-ball comparison + §3 remarks | `main.tex:283–402` | VERIFIED cond. (`ES-6,7`) | **VERIFIED cond.** (`ES-6,7`) | Conditional on `\cite{cut}` Thm 4 & §2.2 (imports verified exact in Phase B). Submersion $\mathcal I=(|x|^2,|v|^2,x\cdot v)$ with free transitive $SO(3)$ fibers; $H^{13}(\R^6)\hookrightarrow W^{3,\infty}(\R^6)$ and quadratic $u$; $H^1$ density bound $\|\rho_g(t)\|_2\le Cd(1+t)^{-1}$ via $(1-\Pi)$ Duhamel + $31/25>1$ integrability; moving-surface test numerically verified ($c_d=O(\epsilon^2+d^2)$, $\Delta\ge cd^2$); Newton $d^{5/3}$ & $L^\infty$ gap $1/3$ at $\beta=1$; $H^{5/2}$ Gagliardo blowup $\int_0^\eta\int_0^\eta(u+v)^{-2}du\,dv=\infty$ exact. |
| 4 | **Theorem 4** (`th:logecho`) Logarithmic amplification | `echo.tex:74–108, 387–449` | VERIFIED cond. (`ES-9`) | **VERIFIED cond.** (`ES-9`) | Conditional on `16D`/`17C` (verified exact in Phase B). Referee-proof quantifier order; $a+pq=q+\epsilon$, $p>1$, $\varepsilon M^q = bL^q = L^{-1}(\log L)^{q+\epsilon}$, $\|h\|_{C^1}\le C\delta$ ($\forall q\ge 1$), exact $\|h\|_X=\delta$ via IVT; $t_{j+1}=(mt_j+M)/(m-1)$; Gevrey $p/\rho>1$; pointwise $D_2^{1/3}E_2^{2/3}$ ($\sigma<2c$); fitted $d_Y(U_f(s_j), U_*+V(s_j))$ airtight even for $r=2$ via $d_{L^2}$ triangle + eq. `(4.7)` + $B_{2R}$ mass cutoff. |
| 5 | **Lemma 5** (`lem:quantreduce`) Nonlinear reduction | `echo.tex:195–269` | VERIFIED cond. | **VERIFIED cond.** | Conditional on `17C` Prop 5 & Lem 7 (character-for-character match in Phase B). $K = C_2 e^{C_3\kappa} = T^{o(1)}$ ($a<1$); short-flight $TY_0^{2/3} \le T^{-1/3+1.6u_0+o(1)}$; field error $-\lambda_0+3.1u_0+o(1) < -0.69\lambda_0 < 0$; high degrees $>T^{10}$ via eq. `(4.5)` + $\mathcal A_L$ shift $\le 2$ + angular Poincaré; all 3 low-freq ($\le -u'/4, -2u'/5, -13u'/20$) and all 5 high-freq (upper end $-3/16 + u'/2 + \sigma + e < -0.1665 < 0$) exponents verified. |
| 6 | **Lemma 6** (`lem:quantprofiles`) Translating returns + field conversion | `echo.tex:271–385` | VERIFIED cond. (`ES-11`) | **VERIFIED cond.** (`ES-11,12`) | Conditional on `16D` §3 & `17C` §5 (exact match in Phase B). Exact recursion signs/factors; all error exponents strictly negative for $H=L^{1/32}, R=L^{1/8}$ ($H^2/L=L^{-15/16}$, $\sqrt{H/L}=L^{-31/64}$, $\sqrt{H/R}=L^{-3/64}$, $\sqrt{H}(H+M)/L\approx L^{-61/64}$, nonparallel $\sqrt{H}R^2 L^{-1/2}=L^{-15/64}$); parallel map $|n|^{-3/2}|l|^{-1/2}$ summable; spectral separation; exterior/interior harmonic energy ratio $(j+1)/j\le 2$ in eq. `(4.7)` and moment-cutoff fitting bound exact. |
| 7 | **Corollary 7** (`cor:packetfirst`) First failure on family | `echo.tex:450–481` | VERIFIED cond. | **VERIFIED cond.** | $j=\lfloor z/a\rfloor+1 \in \{1,\dots,d-1\}$ satisfies $a(j-1)\le z < aj$; $Rc_1 > a(d-1)$ controls $i\ge j$ tails on $[0, t_j-(\log L)^R]$; $s_-=L/2 < s_j$ defeats any static $Q(h,S)$ on $[0,S]$; $z=0$ gives $(dL+M)/(d-1) + o(L)$. |
| 8 | **Theorem 8** (`th:fixedradius`) Fixed launch radius | `echo.tex:485–611` | VERIFIED w/ `LRG-2` (`ES-10`) | **VERIFIED w/ `LRG-2`** (`ES-10`) | Part (i) ($\beta=q\ge 2-\zeta_*$, $d=2$): $\|h\|_{C^1}\to 0$ at fixed $r_0$, time-norm averaging avoids shrinking $u_0$. Part (ii) ($\beta>q$, $q\ge 1$): single-pulse dyadic bootstrap ($N\ge 6$, $D_1^{2-N}$, smoothing $\ell=c_1/D_1$, harmonic mean-value remainder $O(\ell)$, $O(b^2)$ linear error, sharp $\|\nabla B\|_{L^\infty\cap H^1}\le Cb$) airtight for large $L$, with **`LRG-2`** at the fixed-$L$ interface to Corollary 9. |
| 9 | **Corollary 9** (`co:strict`) Strictly faster exponents | `echo.tex:613–643` | VERIFIED w/ `LRG-1,2` | **VERIFIED w/ `LRG-1,2`** | Statement ($T_C(\delta)\asymp 1$ for $\beta>q$, fixed large $C$, arbitrary static fit) is **TRUE** and cleanly repairable, but proof contains **`LRG-1`** (`"less than a quarter"` too loose for fitted distance since $c_{\mathrm{fit}}/\sqrt{4\pi}\le 0.01412 \ll 0.25$) and **`LRG-2`** (fixed-$L$ uniformity in $0<r_0<r_*$ needs $r_*$ shrunk after fixing $K_0$). |
| 10 | **Proposition 10** (`pr:3D`) Uniform 3D lower horizon | `main.tex:408–491` | VERIFIED w/ `LRG-3,4` | **VERIFIED w/ `LRG-4`** (`ES-12`) | Conditional on `17C` §§1,3,4,6 (verified exact in Phase B; global bi-Lipschitz frequency charts in `17C` §3 resolved blind `LRG-3` → `ES-12`!). Free force $O_K((1+t)^{-1})$, global uniform Hölder multiplier (`17C` §6), pointwise $2\theta/3$, log-Lipschitz chord ODE, two-visit volume $Cr^3\min(1,(r/|t-s|)^3)$, Schur test integral $=3$ ($\log^{5/4}\le \log^2$), angular Poincaré tail $T^{-19/2}u$, bootstrap $(1/2+\xi)(2-\lambda_0)<1$ verified; **`LRG-4`** retained (small-$\delta$ quantifier, $\delta_0$-shrinking inside proof, conflation at lines 483–484). |
| 11 | **Proposition 11** (`pr:hardy`) & §6.1–6.2 | `main.tex:493–661` | VERIFIED (`ES-3,8`) | **VERIFIED** (`ES-3,8`) | Scalar model $\widehat M(\eta)=-4\pi\eta^{-3}\mathbf 1_{\eta>0}$ verified by exact oscillatory quadrature ($3.8\times 10^{-5}$ rel err, one-sided to $4.8\times 10^{-7}$); Prop 11 exact prefactor $(2\pi)^r(K-r)^{r-3}K^3/(\prod m_j)^2$ verified by 1D/2D/3D direct quadrature for 6 $(K,r)$ pairs; all 5 crossing table rows, $\delta t^{-3}/(1+\delta t)$ control, §6.2 renormalization (`\cite{edge}` Thm 11 verified exact in Phase B), and Gevrey lower bounds verified. |
| 12 | **Section 7 Summary Table** | `main.tex:663–715` | VERIFIED w/ `LRG-5` (`ES-9`) | **VERIFIED w/ `LRG-5`** (`ES-9`) | Rows 1, 2, 4, 5 consistent and Rung-6 honest; Row 3 retains **`LRG-5`** (missing `"order > 1"` on fixed Gevrey, where $\sigma=1$ is $\{0\}$ with horizon $\infty$). |

---

## 3. Detailed Final Issue List (`4 LRG`, `13 ES`)

### Localized Repairable Gaps (`4 LRG`) — All Fixable in 1–2 Sentences Without Changing Any Theorem Statement

1. **`LRG-1` — Corollary 9 (`paper/echo.tex:622–627`): `"less than a quarter of that value"` fails quantitatively for fitted distance $d_Y$.**
   - *Algebraic & numerical proof:* Passing from $\|B(s_{\mathrm{last}})\|_{\mathcal H}$ and $\|B(s_{\mathrm{quiet}})\|_{\mathcal H}$ to fitted distance $d_{L^2}(U_f(s_{\mathrm{last}}), U_f(s_{\mathrm{quiet}}))$ via the spherical reference $U_*$ (`echo.tex:378–384`) yields
     $$d_{L^2}(U_f(s_{\mathrm{last}}), U_f(s_{\mathrm{quiet}})) \ge c_{\mathrm{fit}}\|B(s_{\mathrm{last}})\|_{\mathcal H} - \sqrt{4\pi}\|B(s_{\mathrm{quiet}})\|_{\mathcal H}.$$
     Direct numerical evaluation of the moment-cutoff fitting constant from `echo.tex:380–384` on the $n=3.5$ Lane–Emden $k=2$ polytrope (`scripts/blind_audit_checks.py`) gives $C_{\mathrm{fit}} \ge 69.80$, hence $c_{\mathrm{fit}}/\sqrt{4\pi} \le 0.01412 \ll 1/4 = 0.25$ (further compounded if the pulse window width $2D_0$ differs from the quiet window width $1$). Thus a $1/4$ ratio does not keep the difference positive.
   - *Repair:* Because $\|V_d\|_{\mathcal X(J_-)} = O(L^{-c_0}) \to 0$ as $L\to\infty$, replace `"less than a quarter of that value"` with `"less than \eta times that value, for a fixed \eta > 0 sufficiently small depending on the fitting constant and window widths"` (or use equal-width windows).

2. **`LRG-2` — Theorem 8 (`paper/echo.tex:545, 576`) vs. Corollary 9 (`paper/echo.tex:620–622`): Uniformity in $0 < r_0 < r_*$ at fixed $L$.**
   - *Proof of gap:* In Theorem 8's single-pulse proof, the dyadic rough-term sum $C K_0 b \sum_{D_1\ge 1} D_1^{2-N} \le C' K_0 r_0 L^{-q}$ is made $< 1/4$ by taking `"large L at fixed K_0"` (`echo.tex:545`), and support contact is excluded via `"The integrated force is O(b)"` (`echo.tex:576`). Corollary 9 then invokes the single-pulse proof at a fixed $L = L(C)$ (chosen only from the linear translation limit and $C$) while asserting `"The prefix and nonlinear error constants there are uniform in 0 < r_0 < r_*"` (`echo.tex:620–621`), without noting that $r_*$ is shrunk after fixing $K_0$ (or requiring $L \ge L_0(K_0)$).
   - *Repair (zero circularity):* In Theorem 8, $c_1$ and $K_0$ depend solely on the free decay constant $C_0$ and box constants, completely independently of $r_*$ and $L$. Shrinking $r_*$ after fixing $K_0$ (writing `"for r_* sufficiently small (or large L) at fixed K_0"` at line 545 and noting $O(b)=O(r_*)$ at line 576) makes the bootstrap uniform across all $0 < r_0 < r_*$ and all $L \ge 1$.

3. **`LRG-4` — Proposition 10 (`paper/main.tex:410–417, 450, 483–484`): Small-$\delta$ quantifier, modifying $\delta_0$ inside the proof, and conflated exponent reduction.**
   - *Three linked localized slips:*
     1. Proposition 10 omits an explicit `"for all sufficiently small \delta > 0"` quantifier (required when absorbing norm-comparison constants $C_X > 1$ into $\xi$ in $u^{-1/2-\xi'} \ge \delta^{-1/2-\xi}$).
     2. Line 450 writes `"One can decrease \delta_0 to keep an interior height margin there"`, altering a ball parameter fixed in Section 1 (`main.tex:78`). While consistent with choosing $\delta_0$ small relative to $\inf_K f_*$ upfront (as used in `17C` §6 `general.tex:78–107`), decreasing $\delta_0$ is actually unnecessary for the $k=2$ polytrope Casimir $\Phi(s) = -e_c s + \frac23 a_*^{-1/2} s^{3/2}$, since writing $a=(f_*+h)^{1/2}\ge 0$ and $b=f_*^{1/2}\ge c_K^{1/2}$ yields the exact algebraic identity $a^3 - b^3 - \frac32 b(a^2-b^2) = h^2\frac{a+b/2}{(a+b)^2} \le c_K^{-1/2} h^2$ for *all* $f_*+h \ge 0$ (even down to $0$).
     3. Lines 483–484 (`"Decreasing the decay exponent and \xi to absorb fixed norm comparisons"`) conflate two separate reductions: decreasing $\alpha_0$ is needed to absorb the $O(u^{1+2c/3})$ nonlinear error at $t = T$ ($\alpha_0(1/2+\xi') \le 2c/3$), while decreasing $\xi$ absorbs $C_X$ in the horizon comparison.
   - *Repair:* Add `"for all sufficiently small \delta > 0"`, use the exact $s^{3/2}$ bound (or fix $\delta_0 < \frac12\inf_K f_*$ in Section 1), and state the two exponent reductions separately.

4. **`LRG-5` — Section 7 Summary Table, Row 3 (`paper/main.tex:673–675`): Missing `"order > 1"` on fixed Gevrey.**
   - *Issue:* Row 3 claims `"L^2 power at least 1/2+\xi, at most 1/\alpha_0 to the star"` for `"q \ge 1 or fixed Gevrey"`, omitting `"order > 1"` (included in Row 2, and avoided in `STATUS.md` line 25 via `"all nontrivial X"`). Since compactly supported $G^1_\lambda$ is $\{0\}$ (Section 1), its horizon is $\infty$, violating the upper bound at $\sigma = 1$.
   - *Repair:* Change `"fixed Gevrey"` to `"fixed Gevrey order > 1"`.

### Editorial / Precision / Packaging Notes (`13 ES`)

- **`ES-1`** (`main.tex:59`): $a_* > 0$ implicit in $f_* = a_*(e_c - E)_+^2$.
- **`ES-2`** (`main.tex:63`): $\Pi D b = 0$ for smooth compact tests implicitly requires support in the bound-orbit region $\{E < 0\}$.
- **`ES-3`** (`main.tex:75, 500, 525`): Line 75 calls the $\R^6$ phase-space Fourier transform `"unitary spatial Fourier normalization"`, and §6.1 line 500 switches silently to the unnormalized 1D Fourier transform ($\widehat M(\eta) = -4\pi\eta^{-3}\mathbf 1_{\eta>0}$) before stating `"without normalization"` at line 525.
- **`ES-4`** (`main.tex:126`): Theorem 1 leaves `"nonnegative classical"` implicit from Section 1 ($f\ge 0$ is needed for $0 \le m(r) \le M_*$ and monotonicity).
- **`ES-5`** (`main.tex:242`): Nonspherical remark writes $\psi(E, J) L_3$ without defining $J = |\mathbf L|$.
- **`ES-6`** (`main.tex:361`): `"ordered disjoint energy intervals"` in Theorem 3's moving-surface test can explicitly specify $b_-$ at lower energy than $b_+$.
- **`ES-7`** (`main.tex:192, 283`): Small-$\delta$ quantifier left implicit in Corollary 2's consequence sentences and Theorem 3 (`0 < d < d_0` implicit in `(3.1)–(3.2)`).
- **`ES-8`** (`main.tex:594, 634`): §6.2 uses $Q = (d/K)\operatorname{Re}(A e^{iK(\theta - T_*\Omega)})$ from `\cite{edge}` without explicitly stating $T_*$ is fixed independent of $K$ (confirmed fixed in `edge/paper/horizons.tex:20–32`).
- **`ES-9`** (`main.tex:682`, `echo.tex:59`): Table Row 5 leaves finite-regularity spaces $C^1, W^{q,\infty}, H^q$ implicit for the arbitrary-static-fit claim; `echo.tex:59` leaves Euclidean/Frobenius norms implicit for $SO(3)$ invariance of $L^\infty, H^1$ in $d_Y$.
- **`ES-10`** (`echo.tex:502, 520`): Theorem 8 Part (i) writes `"Keep M as above"` with no $\epsilon$ in scope (any fixed $p > \rho > 1$ works); Part (ii) writes $v_d$ without explicitly fixing $d$ (e.g. $d=2$).
- **`ES-11`** (`echo.tex:287`): Lemma 6 writes $\overline{a_{r,0}}$ on a real function (harmless `17C` notation carryover).
- **`ES-12`** *(downgraded from Blind `LRG-3`)* (`echo.tex:25`): `echo.tex:25` cites `"17C, Sections 5--6"` for regular interior charts, whereas the global bi-Lipschitz frequency chart $\det D_I\Omega \ne 0$ is recorded in `17C` Section 3 (`slices.tex:12–27`, already cited in `echo.tex:11` and `main.tex:410`).
- **`ES-13`** *(Phase B packaging note)* (`verify/replay.py:133` & `milestone.json`): `replay.py`'s `receipt()` checks `Path(entry["path"]).relative_to(ROOT)` against hardcoded absolute workspace paths in `milestone.json` (documented in `verify/AUDIT.md:21`), causing unmodified `sh verify/reproduce.sh --with-inputs` to exit `1` inside a relocated mirror directory even when all hashes and inputs are intact.

---

## 4. Blind-vs-Unblinded Diff

| Item | Phase A (Blind) Verdict | Phase B (Unblinded) Verdict | Cause of Change |
|---|---|---|---|
| **Blind `LRG-3`** (`main.tex:92–97, 410, 420–430`) | `LRG` (unstated $\det D_I\Omega\ne 0$ on $K$ + suspected section citation mismatch between Prop 10 and `echo.tex`) | **Downgraded to `ES-12`** | Unblinding `17C/paper/slices.tex:12–27` confirmed global bi-Lipschitz frequency charts with bounded inverse Jacobian on every compact interior region $K$, validating Proposition 10's citation of `17C` Sections 1, 3, 4, 6. Only `echo.tex:25`'s shorthand remains an editorial polish (`ES-12`). |
| **Blind `LRG-1, 2, 4, 5`** | `4 LRG` | **Retained (`4 LRG`)** | Confirmed genuine; none of the four were caught by `verify/AUDIT.md` (which focused on reproducibility and internal consistency). |
| **External conditional imports (`cut`, `16A`, `16D`, `17C`, `edge`)** | Flagged as unverified in Phase A | **ALL 5 VERIFIED EXACT** | Every theorem/lemma/proposition/section number, regularity exponent, decay rate, free velocity bound, global Hölder multiplier bound, Lemma 7 frequency display, and `edge` Thm 11 formula matches on-disk sibling sources character-for-character. |
| **Replay relocatability (`verify/replay.py:133`)** | Not visible in Phase A | **Added as `ES-13`** | Observed when running literal `sh verify/reproduce.sh --with-inputs` in isolated mirror `replay/`. Non-math packaging artifact; full non-destructive isolated replay passed 100%. |
| **Rung 7 framing (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `AUDIT.md`)** | `0 FS` (TeX only) | **`0 FS` confirmed across entire package** | Zero Rung 7 overclaiming; verbatim Contract line 3 matches `../angle_time/notes/CONTRACT.md` line 3 identically. |

---

## 5. Independent Blind Numerical & Symbolic Audit Summary (Phase A)

All Phase A scripts ran single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`) before unblinding:
1. **`scripts/blind_audit_checks.py`** (`logs/blind_audit_checks.log`) — **35/35 PASS**:
   - Solved the $n = 3.5$ Lane–Emden ODE ($k = 2$ polytrope) to $10^{-12}$ ($R_* = 9.5358053442$, $M_* = 1.8905570934$, $e_c = -0.1982587758$); verified shell formula $W_* = -\int m\,dm/r = -\frac12\int m^2 r^{-2}dr$ and stationary virial $4K_* + 2W_* = -2.91\times 10^{-13}$.
   - Verified Theorem 1 Hessian $\nabla^2\phi \le 2\,\mathrm{Id}$, escaping-tail $L^2$ and $L^\infty$ bounds on $W_* - W_f$, exterior nonpositivity, virial force bound, and monotonicity $M_* - m(R) \le C_R e_{L^2}$.
   - Verified Corollary 2 eq. `(2.2)` exact energy identity (error $1.52\times 10^{-15}$) and negative control $\Delta < 0$.
   - Verified Theorem 3 $u$-reconstruction, moving-surface energy pairing sign, Newton splitting slope $5/3$, $L^\infty$ gap $1/3$, and $H^{5/2}$ blow-up integral $\int_\epsilon^1\int_\epsilon^1(u+v)^{-2}du\,dv \sim \log(1/\epsilon)$.
   - Verified Theorem 4 parameter identities, $C^1$ ratio exponent, $t_j$ raising/lowering recursions; Lemma 5 short-flight, field, low-freq ($-1/4, -2/5, -0.65$), and all 5 high-freq exponents; Lemma 6 power-saving exponents ($-15/16, -31/64, -3/64, -61/64, -15/64$); Corollary 7 exact rational index $j = \lfloor z/a\rfloor + 1$; Theorem 8 dyadic exponents; **Corollary 9 hostile quantitative check** ($c_{\mathrm{fit}}/\sqrt{4\pi} \le 0.01412 \ll 0.25$ confirming `LRG-1`).
   - Verified Proposition 10 Schur kernel row integral $= 3$.
   - Verified §6.1 scalar model $\widehat M(\eta) = -4\pi\eta^{-3}\mathbf 1_{\eta>0}$ via exact oscillatory quadrature (rel err $3.80\times 10^{-5}$ at $\eta=+80$, one-sided ratio $4.84\times 10^{-7}$ at $\eta=-80$); verified Proposition 11 exact prefactor and phase by direct 1D/2D/3D quadrature for $(K,r)\in\{(2,1),(3,1),(5,1),(3,2),(4,2),(5,3)\}$; verified all 5 Hardy crossing table rows and $\delta t^{-3}/(1+\delta t)$ negative control.
2. **`scripts/blind_moving_surface_and_translation.py`** (`logs/blind_moving_surface_and_translation.log`) — **9/9 PASS**:
   - Verified Theorem 1 translation lower bound $\|F_*(\cdot + v) - F_*\|_Y / \min(1,|v|) > 0$ across $|v|\in[10^{-3}, 20]$ in both $L^2$ ($\min = 1.3802$) and $L^\infty$ ($\min = 0.2669$).
   - Verified Corollary 2 $h_2 = D((x\cdot v)\psi)$ in full 3D $(r, v_r, v_\perp)$ phase quadrature: $|{\rm mass}|/L^1 = 3.14\times 10^{-8}$, $|\int E h_2|/L^1 = 1.90\times 10^{-8}$, $\int |x|^2 h_2 = -2\int(x\cdot v)^2\psi = -8.351042\times 10^{-3}$ (7-digit agreement), $\Delta_2 = 6.6586\times 10^{-7} > 0$.
   - Verified Theorem 3 moving-surface mass equation in full $(r, v_r, v_\perp)$ quadrature across $d\in\{10^{-2}, 5\times 10^{-3}, 2\times 10^{-3}\}$: $|c_d| \le 10^{-6}$ and $-\int E(f(0)-f_*)/d^2 = 0.014838$ (6-digit stability across $d$).
   - Verified eq. `(4.7)` exterior/interior harmonic energy ratio $(j+1)/j \le 2$ for $j = 1\dots 49$.

---

## 6. Isolated Replay Verification Summary (Phase B)

Target package + all 47 read-only pinned sibling input files were mirrored into `replay/` preserving exact relative paths:
1. **Raw relocated `sh verify/reproduce.sh --with-inputs`** (`logs/raw_relocated_replay.log`): exited `1` exclusively at `verify/replay.py:133` (`Path(entry["path"]).relative_to(ROOT)` against absolute workspace paths in `milestone.json`, recorded as `ES-13`).
2. **Full non-destructive isolated replay** (`scripts/run_isolated_replay.py`, `logs/isolated_replay.log`) keeping all 17 package files in `replay/frontier_c_k2_sharp_damping_echo_threshold/` 100% byte-identical to source:
   - Closed 16-file `PACKAGE.sha256` inventory + `milestone.json` SHA-256 digests (checked against original root) + malformed-manifest negative controls: **PASS**
   - All 47 pinned read-only sibling inputs in `verify/INPUTS.sha256` + verbatim Contract line 3 in `STATUS.md` and `HANDOFF.md`: **PASS**
   - `diagnostics/exact.py` and `diagnostics/numeric.py` (including all paired negative controls) matched `verify/exact.log` and `verify/numeric.log` **byte-for-byte**: **PASS**
   - Dual 3-pass `pdflatex` rebuilds via untouched `verify/build.sh` (`SOURCE_DATE_EPOCH=1797681600`, `-no-shell-escape`, `pass2.aux == main.aux`): **0 final TeX warnings, 0 overfull/underfull boxes, 0 missing glyphs, 0 undefined references**: **PASS**
   - Poppler rasterization of all **17 pages** (ink & margin checks) + `verify/build.log` byte-for-byte match: **PASS**
   - **Byte-identical PDF** verified via BOTH internal check and `cmp -s` against original `paper/main.pdf` (SHA-256 `4f0161f93445c6476fa622ca740c2858c96b653ccc30ab348edbdafe1ce5b787`): **PASS**
   - Post-cleanup closed tree + `verify/INPUTS.sha256` invariance: **PASS**

---

## 7. UTC Timeline & Target Hash/Stat Invariance Confirmation

### UTC Audit Timeline (`logs/UTC_TIMELINE.txt`)
| Event | UTC Timestamp |
|---|---|
| Phase 0 — START SHA-256 & `stat` pinned (`hashes/START_*.txt`) | `2026-12-20T05:01:47Z` |
| Phase A — Blind read of `paper/main.tex` & `paper/echo.tex` started | `2026-12-20T05:01:55Z` |
| Phase A — Blind Python suite (`blind_audit_checks.py`, 35/35 PASS) | `2026-12-20T05:22:00Z` |
| Phase A — Blind 3D phase-space suite (`blind_moving_surface_and_translation.py`, 9/9 PASS) | `2026-12-20T05:23:45Z` |
| Phase A — **BLIND FREEZE** (`blind/BLIND_VERDICTS.md` locked & hashed) | `2026-12-20T05:24:58Z` |
| Phase B — Unblind started (metadata, `AUDIT.md`, diagnostics, sibling imports) | `2026-12-20T05:25:09Z` |
| Phase B — Isolated `replay/` staged & verified (`0` warnings, byte-identical PDF) | `2026-12-20T05:26:11Z` – `2026-12-20T05:26:18Z` |
| Phase B — Sibling import cross-check completed (all 5 packages exact) | `2026-12-20T05:38:03Z` |
| Phase C — END SHA-256 & `stat` pinned (`hashes/END_*.txt`) | `2026-12-20T05:38:31Z` |

### Hash & Stat Invariance Proof
- **Target File Count:** `17` files (`hashes/START_SHA256.txt` & `hashes/END_SHA256.txt`).
- **SHA-256 Invariance:** `cmp -s hashes/START_SHA256.txt hashes/END_SHA256.txt` → **`IDENTICAL`** (0 diffs across all 17 files).
- **Stat Invariance (mode, size, mtime, path):** `cmp -s hashes/START_STAT.txt hashes/END_STAT.txt` → **`IDENTICAL`** (0 diffs across all 17 files).
- **Blind Freeze Integrity:** `shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt` → `./BLIND_VERDICTS.md: OK` (`e3b0f6e1cd08c91256b0d6985eba46e32abf2d5878e43f98f723776e6991852c`).
