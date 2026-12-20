# Independent Blind Hostile Cross-Model Audit — Frontier C · 19B

**Target Package:** `recurrence/frontier_c_17d_single_orbit_diagonalization/` (*Countably many annular pulses on one stellar orbit*, Frontier C / 19B, 19 December 2026)  
**Audit Directory:** `recurrence/independent_audit_frontier_c_19b_single_orbit_gemini_20261219/`  
**Auditing Model Family:** 3rd independent model family — Gemini Neon (XHigh reasoning), auditing Codex  
**Audit Date (UTC):** 2026-12-20 (`04:09:54Z` – `04:31Z`)  
**Protocol:** Strict two-phase blind hostile audit (Phase A blind TeX + blind Python verification frozen & SHA-256 hashed before Phase B unblinded inspection and isolated offline replay). Zero git commands, zero `/tmp` writes, strict read-only isolation of target and all sibling directories.

---

## 1. Executive Verdict & Severity Counts

**OVERALL VERDICT: PASS (MATHEMATICALLY SOUND & REPRODUCIBLY VERIFIED; ZERO OVERCLAIMING).**

Every numbered result (10/10), every labeled equation (30/30), every regularity chain for $1 < k < 7/2$, every coordinate Jacobian and boundary-degeneracy estimate at $6/7 \le \gamma < 1$, every quantifier ordering, every Section 6 interpolation/scaling/monopole bound, and the full offline reproducible package (`sh verify/reproduce.sh --with-inputs`, byte-identical 17-page PDF, 0 TeX warnings) passed independent hostile verification with **zero mathematical flaws or gaps**. The manuscript and all metadata files candidly confirm that **Rung 7 remains open**.

| Severity Category | Code | Phase A (Blind) Count | Phase B / Final Count | Delta (Final − Blind) |
|---|---|---:|---:|---:|
| Fatal flaw | **F** | **0** | **0** | 0 |
| Serious gap | **SG** | **0** | **0** | 0 |
| Locally repairable gap | **LRG** | **0** | **0** | 0 |
| False / unproven side claim | **FS** | **0** | **0** | 0 |
| Editorial / stylistic / minor compression | **ES** | **9** | **9** | 0 |

*(One external citation threshold — `\|F_f - F_{f_*}\|_\infty \le T^{-17/4}` and `Propositions 6--7` in `\cite{seventeen}` — was explicitly deferred during blind Phase A due to file restrictions and verified 100% exact in Phase B.)*

---

## 2. Adversarial Audit of Core Risk Areas (Items a, b, c)

### (a) Theorem 1 & Theorem 7: Backward Scattering, Launch $C^1$ Budget, Connected Positivity, Common Compact Box
- **Sum of band launch $C^1$ norms $\le \delta$:** Verified. Each free tag $\tau_{n,\ell}^{\rm free}(0) = B_{n,\ell}[2 + \cos(\theta + \omega T_n)]$ has $C^1$ norm $O(\eta a_n h_n^{-1} j_n^{-1}(h_n^{-1} + j_n^{-1} + T_n)) = O(\eta T_n^{1+b}(\log T_n)\exp(-T_n^\gamma))$, whose sum over $n \ge 1$ converges super-exponentially to $\le C\eta$. Pulling back by $A_0$ (with $\|D A_0\|_\infty \le 2$ from `(4.10)`) keeps $\sum_{n,\ell} \|\tau_{n,\ell}(0)\|_{C^1} \le C'\eta \le \delta$ for sufficiently small $\eta$.
- **Connected positivity of the inverse image:** Verified. In `(5.1)`, $Q - 2\sum_{n,\ell} B_{n,\ell}$ equals $Q > 0$ outside the regular annulus and $\ge c_Q - C\eta > 0$ inside the annulus (strictly inside $\{E < e_a\}$), while each tag satisfies $2 + \cos(\cdot) \ge 1$. Hence $\{Q + p(t) > 0\} = \{E < e_a\}$ identically. The sublevel $\{E < e_a\}$ contracts to $(0,0)$ via $(x, (1-s)v)$ followed by $((1-s)x, 0)$ (using $U_Q'(r) = m_Q(r)/r^2 \ge 0$), hence is path-connected. In Theorem 7, Banach contraction on $T_y(z) = y - (A_t(z) - z)$ proves $A_t$ is a volume-preserving $C^1$ diffeomorphism from a neighborhood $\mathcal U_1$ of $\K$ onto an open image containing $\{E \le e_a\}$ in its interior, with $A_t^{-1}(\{E \le e_a\}) \subset \operatorname{int}(\K)$. Therefore $\{f(t) > 0\} = A_t^{-1}(\{E < e_a\})$ is connected for all $t \ge 0$.
- **Single common compact phase box for ALL $t \ge 0$ and ALL launch parameters:** Verified with strictly acyclic quantifiers. The radius $R_1 > 4R$ (Lemma 9), the exterior eccentric Kepler ellipse and its small closed label patch, the energy shift $d > 0$ ($e_* + d < 0$), and the fixed box energy $e_b \in (e_* + d, 0)$ depend *only* on the fixed pure star $f_*$ — chosen **before** $\delta$. As $\lambda \to 0$, $U_Q = U_* = -M/r$ outside a fixed radius and $U_Q \to U_*$ uniformly on $\R^3$, so $e_a \to e_* + d$ and $\K \subset \{E_* < e_b\}$ holds uniformly for all small $\delta$. Along actual characteristics, $\frac{d}{ds} E = v \cdot H$ integrates to $O_K(\eta^{2/3})$, keeping every particle strictly inside $\K \subset \{E_* \le e_b\}$ for all $t \ge 0$.
- **Passage to the compact classical $C^1$ limit $N \to \infty$:** Verified. Radial force gradient identity $\nabla_x H_N = -4\pi m_N I - 4\pi(\rho_N - 3m_N) x\otimes x / r^2$ gives zero logarithmic loss and uniform equicontinuity at $x=0$ via $|\rho_N - 3m_N| \le \frac14 L_T r$. Diagonal Arzelà–Ascoli gives $H_N \to H$ locally uniformly in $C^1_x$, hence $\Psi_N^{s,t} \to \Psi^{s,t}$ in $C^1$. Uniformly integrable tail of $\partial_s A_{t,s}^N$ yields $A_{t,N}^N \to A_t = \lim_{s\to\infty} \Phi^{t-s} \circ \Psi^{s,t}$ in $C^1$, preserving $L$, rotations, volume, and the intertwining identity $A_s \Psi^{s,t} = \Phi^{s-t} A_t$. Since $Q \in C^1_c(\R^6)$, pullbacks converge in $C^1_{x,v}$ across the cutoffs and the Vlasov equation yields $C^1_{t,x,v}$ classical convergence.

### (b) Backward Response Near Radial Orbit Degeneracy (ZERO Mode Exclusion, ZERO Cap)
- **Chart and turning-point regularity:** On the regular exterior annulus, $(\partial_J \omega)_{r,w} = \omega_E|_J J/r^2 + \omega_J|_E \ne 0$ uniformly for small $\lambda$, making $(r, w, \omega) \leftrightarrow (\theta, J, \omega)$ a global diffeomorphism through the radial turning points $w = 0$ (Kepler Jacobian determinant $|\partial(r,w)/\partial(\theta,J)|_\omega = J/(\omega r^2) > 0$, verified in `blind_03`).
- **Lemma 5 (Observation boundary):** At fixed $(r, \omega)$, $G_d = \partial_w R_d$ and $B_d = \partial_w V_d$ satisfy $\partial_d G_d = B_d$ identically (even though $J$ varies with $w$, since $\partial_d R_d = V_d$ does not explicitly involve $J$), $|G_d| + |B_d| \ge c > 0$ from the bounded inverse map $(R_{-d}, V_{-d})$, and $|\partial_d B_d| \le C$. Piecewise monotonicity gives $|\{0 \le d \le D : |G_d| < \lambda\}| \le C(1+D)\lambda$ and the dyadic integral $\int_0^{L_j} {\bf 1}_{|G_d|\ge\lambda}|G_d|^{-2}\,\dd d \le C(1+L_j)/\lambda$.
- **Lemma 6 (Exact exponents for $6/7 \le \gamma < 1$):**
  - Change of variables $(r, w) = (R_d(q', u, \omega), V_d(q', u, \omega))$ straightens $\{R_{-d} = q\}$ with smooth invariant volume ratio Jacobian and **no $1/u$ turn singularity**.
  - On $|G_d| \ge \lambda$, $X = \partial_\omega - (\partial_\omega R_d / G_d)\partial_u$ satisfies $X(R_d) = 0$ and $X(\omega) = 1$, avoiding any derivative on the field $y(s, r)$. All 5 terms of $\operatorname{div}_{u,\omega}(\chi_\lambda C_d X)$ are bounded by $C\eta(1+d)^2 |G_d|^{-2}{\bf 1}_{|G_d|\ge\lambda}$.
  - With $D = (1+t)^a$, $a = 1-\gamma$, and $\lambda = (1+t)^{-(1-a)/2}$:
    - Omitted part: $(1+D)^2 \lambda \asymp (1+t)^{(5a-1)/2} = (1+t)^{-\mu}$, $\mu = (1-5a)/2$.
    - Retained part: $(1+D)^3/(t\lambda) \asymp (1+t)^{(5a-1)/2} = (1+t)^{-\mu}$.
    - Bulk + 2nd boundary: $(1+D)^2/t \asymp (1+t)^{2a-1} \le (1+t)^{-\mu}$.
    - Dyadic block weights $B_j = C B (1+t)^a W(t) \exp(-c 2^{j\gamma})$ sum cleanly against $2^{3j}$.
    - Bootstrap closure requires $a \le \mu \iff 7a \le 1 \iff \gamma \ge 6/7$ (with exact balance $a = \mu = 1/7$ at $\gamma = 6/7$, closed by small $\eta$!). Negative control $\gamma < 6/7 \implies a - \mu > 0$ confirmed in `blind_01`.
- **Packet Gevrey exponent:** $b = a/4$, $\alpha = 1/(1+b)$ satisfies $\alpha(1-b) - \gamma = \frac{a(2+a)}{4+a} > 0$ for all $\gamma \in (0, 1)$, ensuring earlier pulses decay strictly faster than $W(T_n)$ (`blind_01`, `blind_04`).
- **Window $S(T) = T + 16 T^a \log T$ and BOTH lower bounds:**
  - By concavity of $x^\gamma$, $S(T)^\gamma - T^\gamma \ge 16\gamma (T/S)^a \log T$. Since $16 \cdot (6/7) = 96/7 \approx 13.714 > 12$, $S^\gamma - T^\gamma \ge 12\log T$ for large $T$ (`blind_01`; negative control $C = 10$ fails). Thus $\sup_{s \ge S} \|H(s)\|_2 = O(\eta T^{a-12} W(T)) = o(\eta W(T))$.
  - Lemma 9 (Exterior test) establishes $|L_u(Y)| \le C_A(1+u)^{-3/2}\|Y\|_2$ for the linear response of the core + atmosphere (including $J = 0$ radial orbits crossing the star and circular orbits inside the analytic atmosphere), with zero $r \to 0$ singularity and sharp $u^{-3/2}$ stationary-phase cancellation at $w = 0$.
  - **Late-quiet comparison `(1.2)`:** Duhamel + Poisson duality + integrability of $(1+u)^{-3/2}$ gives $\max_{u \in [T_n, S(T_n)]} \|H(u)\|_2 \ge c'\eta W(T_n)$; triangle inequality against $s \ge S(T_n)$ and Lemma 8 (`lem:fit`, constant $\frac{1-1/\pi}{2}$) yield $\fit(F_f(u_n), F_f(s)) \ge c\eta W(T_n)$.
  - **Fixed-lag comparison `(1.3)` at $d_0 = \pi/\delta$:** Since $\omega_{n,+1} - \omega_{n,-1} = \delta$, $\cos(\omega_{n,+1} d_0) = -\cos(\omega_{n,-1} d_0)$, cancelling the free moment at $T_n + d_0$ to $O(\delta + 2^{-n} + j_n + h_n(1+d_0))$ while the moment at $T_n$ stays $\asymp |C(\omega_0, J_0)| \ge c_0 > 0$. Subtracting the time-independent linear functional $L_u$ at $T_n$ and $T_n + d_0$ before taking norms, discarding $T_n + u \ge S(T_n)$, maximizing $D(v) = \|H(v+d_0)-H(v)\|_2$ on $[T_n, S(T_n)]$ at $v_n$, and applying Lemma 8 yields $\fit(F_f(v_n), F_f(v_n + \pi/\delta)) \ge c\eta W(T_n)$.

### (c) Section 6 Sharp Tail No-Go
- **Direct force bounds (`prop:tail`):**
  - Velocity-cutoff optimization gives $\|\rho_{h_N}\|_{5/3} \le C k_N^{2/5} K_N^{3/5}$.
  - 3D Sobolev / Hardy–Littlewood–Sobolev gives $\|F_{h_N}\|_2 \le C \|\rho_{h_N}\|_{6/5}$.
  - Exact $L^1$–$L^{5/3}$ Hölder interpolation ($\frac{5}{6} = \frac{7}{12}\cdot 1 + \frac{5}{12}\cdot \frac{3}{5}$) gives $\|F_{h_N}\|_2 \le C k_N^{1/6} m_N^{7/12} K_N^{1/4}$ `(6.1)`.
  - Global energy conservation bounds $K(t)$ uniformly via $\frac12 K \le |\mathcal E(f(0))| + C K^{1/2}$, and nonnegativity gives $K_N \le K$.
  - With common speed bound $|v| \le V$, $K_N \le m_N V^2$ gives $\|F_{h_N}\|_2 \le C k_N^{1/6} m_N^{5/6} V^{1/2}$ `(6.2)`.
  - For spherical tails in $r \ge r_0$, Newton's shell theorem yields $\|F_{h_N}\|_2 \le \sqrt{4\pi/r_0}\, m_N$ `(6.3)`, saturated by thin shells (`blind_01`: ratio `0.999991` at $\varepsilon = 10^{-4}$).
- **Sharpness & negative controls:** Under phase dilation $h_N(x,v) = k_N \phi(x/R_0, v/V)$, `(6.1)` and `(6.2)` match $\|F_{h_N}\|_2 \asymp m_N/\sqrt{R_0}$ with the **unique** scaling-invariant exponent triple $(1/6, 7/12, 1/4)$; perturbing any exponent breaks scaling (`blind_01`, `blind_04`).
- **Width-and-summability & monopole obstruction:** $k_T \le C d_T T^{-1}$ and $m_T \le C d_T T^{-2}$ yield exact bounds $C d_T^{3/4} T^{-4/3}$, $C_V d_T T^{-11/6}$, and $C_{r_0} d_T T^{-2}$. Finite-population equivalence $D = 0 \iff D_N \to 0$ and Gauss's law monopole average $\mu(t,r)/r^2$ are exact (`blind_03`).

---

## 3. Full Result-by-Result & Labeled-Equation Table

| # | Result / Section | Equations Covered | Phase A (Blind) | Phase B / Final | Notes |
|---|---|---|---|---|---|
| 1 | **Theorem 1** (`thm:main`) — Late separation on one orbit | `(1.1)`, `(1.2)`, `(1.3)` | PASS | PASS | All 3 clauses + log-scale remark verified; ES-3 |
| 1a | **Sec. 2.1** — Stationary bridge $Q$ | `(2.1)` | PASS | PASS | Exact mass $M$, $C^4$ potential on balls for all $1 < k < 7/2$ (`blind_02`) |
| 2 | **Lemma 2** (`lem:energy`) — Radial coercivity | `(2.2)` | PASS | PASS | Exact Sturm–Liouville identity & ratio $\le 1-\kappa$ (`blind_02`); $N \in C^2$ for $k > 1$ |
| 3 | **Lemma 3** (`lem:flow`) — Free variation | — | PASS | PASS | Divided difference $C \in C^2$, exact $P, \Delta = \pi + J\Gamma$, 3D + $J=0$ cycle return (`blind_02`, `blind_04`) |
| 4 | **Lemma 4** (`lem:packets`) — Free pulses | `(3.1)`–`(3.6)` | PASS | PASS | Gevrey $1+b$, $\alpha(1-b)>\gamma$, accumulation $C^\infty$, shell bound (`blind_01`, `blind_03`, `blind_04`); ES-5 |
| 5 | **Lemma 5** (`lem:boundary`) — Observation boundary | `(4.1)` | PASS | PASS | Regular chart through $w=0$, $\partial_d G_d = B_d$, measure bound (`blind_03`); ES-2 |
| 6 | **Lemma 6** (`lem:kernel`) — Backward packet response | `(4.2)`–`(4.4)` | PASS | PASS | Vector field $X$, 5-term div bound, dyadic $|G_d|^{-2}$, $\mu=(1-5a)/2 \ge a \iff \gamma \ge 6/7$ (`blind_01`, `blind_03`); ES-1, ES-6 |
| 7 | **Theorem 7** (`thm:scattering`) — Radial scattering | `(4.5)`–`(4.13)` | PASS | PASS | Energy bootstrap, radial $\nabla_x H$, Gronwall $(1+s-t)^5$, Duhamel closure, $C^1$ limit & diffeomorphism $A_t$ |
| 8 | **Lemma 8** (`lem:fit`) — Fitting radial fields | — | PASS | PASS | Fourier radial averaging, $\sin y/y \ge -1/\pi$, constant $(1-1/\pi)/2$ (`blind_01`); ES-4 |
| 9 | **Lemma 9** (`lem:far`) — Exterior test | `(5.3)` | PASS | PASS | $P_*$ down to $J=0$, analytic circular formula, $B_m$ uniform $C^2_w$, $u^{-3/2}$ decay (`blind_02`, `blind_04`); ES-8 |
| 9a | **Sec. 5** — Recovery & half-beat lag | `(5.1)`, `(5.2)` | PASS | PASS | Positive tags, connected $A_t^{-1}(\{E<e_a\})$, $S(T)$ window, $\pi/\delta$ lag subtraction (`blind_01`, `blind_03`); ES-7, ES-9 |
| 10 | **Proposition 10** (`prop:tail`) & Sec. 6 Tail No-Go | `(6.1)`–`(6.3)` | PASS | PASS | Sharp $(k_N^{1/6}, m_N^{7/12}, K_N^{1/4})$, $m_N^{5/6}$, $\sqrt{4\pi/r_0}\, m_N$, width powers, monopole cost (`blind_01`, `blind_03`, `blind_04`); 17D citation $T^{-17/4}$ verified in Phase B; ES-9 |
| 11 | **Sec. 7** — Scope & remaining question | — | PASS | PASS | Explicitly states **Rung 7 remains open**; zero overclaiming; 17D Propositions 6–7 citation verified in Phase B |

*(All 30 labeled equations `(1.1)`–`(1.3)`, `(2.1)`–`(2.2)`, `(3.1)`–`(3.6)`, `(4.1)`–`(4.13)`, `(5.1)`–`(5.3)`, `(6.1)`–`(6.3)` independently verified.)*

---

## 4. Editorial / Minor Compression Notes (ES = 9, Non-Blocking)

1. **ES-1 (`paper/scattering.tex` L178, Lemma 6):** Inner dyadic index $j$ in `$2^j\lambda \le |G_d| < 2^{j+1}\lambda$` collides with outer block index $L_j = 2^j D$ on L175, L181. Renaming the inner index to $k$ removes the clash.
2. **ES-2 (`paper/scattering.tex` L42 vs L148, L178, Lemmas 5–6):** Lemma 5 states `$0 < \lambda < 1$`, while Lemma 6 invokes it up to `$2^{k+1}\lambda < 2$` on the top dyadic shell. Lemma 5's proof already notes the trivial bound for larger $\lambda$; writing `$\lambda > 0$` in Lemma 5 (or stopping the dyadic sum at $1/2$) eliminates the minor statement mismatch.
3. **ES-3 (`paper/main.tex` L103, Theorem 1 item 2):** "have paired mean motions split by $\delta$" refers to the paired band *centers* $\omega_{n,\pm 1}$ (exact $\delta$-translates of width $2h_n \to 0$).
4. **ES-4 (`paper/main.tex` & `paper/scattering.tex`):** Symbols $\lambda, b, a, d, y$ are reused with different local meanings across sections (notably $\lambda$ for bridge amplitude in Sec. 2.1 vs $|G_d|$ threshold in Sec. 4 — `HANDOFF.md` nicely writes $\lambda_0$ for the latter). Locally unambiguous.
5. **ES-5 (`paper/main.tex` L378–383, Lemma 4):** The chain-rule illustration refers to division by $h_n$, tacitly invoking $h_n \le j_n$ (L352) to cover $\chi((J - J_{n,\ell})/j_n)$.
6. **ES-6 (`paper/scattering.tex` L161–167, Lemma 6):** Bounding $\operatorname{div}(\chi_\lambda C_d X)$ by $C\eta(1+d)^2|G_d|^{-2}{\bf 1}_{|G_d|\ge\lambda}$ implicitly uses uniform boundedness $|G_d| \le C$ to absorb $|G_d|^0$ and $|G_d|^{-1}$ terms.
7. **ES-7 (`paper/main.tex` L440, Sec. 5):** Cites "the summable derivative bounds in Lemma~\ref{lem:packets}", which appear in the proof of Lemma 4 (L369–371) rather than its statement.
8. **ES-8 (`paper/main.tex` L592, L602, Lemma 9):** Compresses the two-region $C^4$ convergence $U_Q \to U_*$ (smooth $r^2$-bootstrap at $r=0$ + $k+3/2 > 5/2$ away from $0$) and invokes circular-radius separation $-M/(2E) < -M/(e_*+d)$ on the slightly enlarged interval $[E_1, E_2]$ (true with a factor-of-2 margin).
9. **ES-9 (`paper/main.tex` L666, L672, L719, L819–824, L834):** Shorthand `$o(\eta W(t))$` means as $t \to \infty$ (fixed $\eta$); `$d_T = o(1)$` tacitly assumes $h_i > 0$ and absorbs $K^{1/4}$ into $C$; "tail error $< c_*/2$" refers to $2\sup_t \|F_{h_N}(t)\|_2$.

---

## 5. Independent Phase A Blind Python Verification (Single-Threaded)

All four fresh scripts were executed with `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1 python3 -B` and `TMPDIR` inside the audit directory:

| Script | Log | Exit | Key Quantitative Verifications & Negative Controls |
|---|---|---:|---|
| `scripts/blind_01_exponents_and_algebra.py` | `logs/blind_01.log` | 0 | Exact `Fraction` check of $\gamma \in [6/7,1)$, $\alpha(1-b)-\gamma = \frac{a(2+a)}{4+a} > 0$, $a - \mu \le 0$ (**neg ctrl**: $\gamma \in \{5/6, 11/13, 59/70\} \implies a-\mu > 0$); $S(T)^\gamma - T^\gamma \ge 12\log T$ (**neg ctrl**: $C=10$ fails at $8.571 < 12$); Lemma 8 $\min(\sin y/y) = -0.21723 > -1/\pi$, 3D adversarial ratio $0.3966 \ge 0.3408$; Sec. 6 exact $(1/6, 7/12, 1/4)$ unique scaling, width bounds $(3/4, -4/3)$, $(1, -11/6)$, $(1, -2)$, thin-shell ratio `0.999991`. |
| `scripts/blind_02_lane_emden_and_antonov_flow.py` | `logs/blind_02.log` | 0 | Lane–Emden + bridge ODE solved for $k \in \{1.1, 1.5, 2.5, 3.2\}$, exact mass $M$, $e_c \to e_*$, $a_Q \to 1$; Sturm–Liouville $-(G_0'/A)'/G_0 = B_0$ rel err `3.91e-10`; Antonov ratio `0.750000 < 1`; Lemma 3 period $P$ (`2.69e-12`) and apsidal $\Delta = \pi + J\Gamma$ (`2.31e-13`) vs 3D ODE; Lemma 9 $P_*$ at $J/\sqrt{3MR} \in \{0, 0.5, 0.95\}$ ($\partial_E P_* > 0$) and flat $|I(u)| u^{3/2} \in [0.0431, 0.0441]$ over $u \in [20, 320]$. |
| `scripts/blind_03_scattering_and_pulses.py` | `logs/blind_03.log` | 0 | Kepler chart $(r,w,\omega)\leftrightarrow(\theta,J,\omega)$ verified at turns $w=0$ with exact det $J/(\omega r^2)$; Lemma 5 $\partial_d G_d = B_d$ (`3.91e-07`), $\inf(|G_d|+|B_d|)=1.0$, flat sublevel measure & dyadic $|G_d|^{-2}$ ratios across $\lambda \in [0.02, 0.20]$; Lemma 6 $X(R_d)=0$ (`5.07e-06`) and rough-$y$ IBP rel err `1.49e-05`; Lemma 4 $C(\omega_0,J_0) = -1.2307 < 0$ & half-beat cancellation at $\pi/\delta$ (**neg ctrl**: unsplit frequencies give `0.00e+00` diff at $2\pi/\omega$); Sec. 6 Gauss's law monopole average `0.01228570` vs exact `0.01228571`. |
| `scripts/blind_04_deep_edge_cases.py` | `logs/blind_04.log` | 0 | Lemma 3 radial ($J=0$) cycle return err $\le$ `9.66e-12`, 3D cycle return err `9.48e-12`, $\|D\Phi^t\|_2/(1+t) \in [0.82, 1.16]$ up to $t=200$; Lemma 9 circular period integral through $D_0=0$ (`0.00` at $D_0=0$, $\le$ `1.53e-11` for $D_0 \in [10^{-4}, 2\times 10^{-2}]$); Gevrey bump Fourier decay $\exp(-c|\xi|^\alpha)$; Sec. 6 **neg ctrl** perturbed exponents diverge as $V^{\pm 0.10}$. |

---

## 6. Phase B Unblinded Inspection & Isolated Replay Verification

1. **Metadata & Scope Alignment (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`):**
   - All four documents match `paper/main.tex` and `paper/scattering.tex` accurately with zero discrepancy and **zero Rung 7 overclaiming** (`Rung 7 remains open` verbatim in `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, and `paper/main.tex`; `milestone.json` has `unfiled: true`, `review: {"status": "pending"}`, `base_revision: 0`).
   - Contract line 3 (`../angle_time/notes/CONTRACT.md`) appears verbatim in `STATUS.md`, `HANDOFF.md`, and `paper/main.tex`.
   - Deferred 17D citations verified directly against read-only `../frontier_c_smooth_target_3d_beats_past_delta2/paper/main.tex`: line 542 confirms `$a_0 = \|F_f + \nabla U_*\|_\infty \le T^{-17/4}$`, and lines 874 & 1072 confirm Propositions 6–7 are the interior radial-trace (`prop:cost`) and polar commutator (`prop:polar`) tests.
2. **Closed Hash Inventories (`logs/explicit_shasum_c.log`):**
   - `shasum -a 256 -c PACKAGE.sha256`: **16/16 OK** (exit 0).
   - `shasum -a 256 -c verify/INPUTS.sha256`: **5/5 OK** (exit 0).
3. **Isolated Offline Replay (`logs/isolated_replay.log`):**
   - Target package and all 5 pinned read-only sibling inputs were mirrored into `replay/` preserving exact relative paths (`../angle_time/notes/CONTRACT.md` and `../frontier_c_smooth_target_3d_beats_past_delta2/...`).
   - Executed `sh verify/reproduce.sh --with-inputs` inside `replay/frontier_c_17d_single_orbit_diagonalization/`: **exit code 0**.
   - Confirmed: 16 payload files + pending local receipt + 5 verified inputs + contract line 3; `verify/exact.py` (15/15 PASS + altered controls, byte-identical to `verify/exact.log`, empty stderr); `verify/numerical.py` (12/12 PASS + altered controls, byte-identical to `verify/numerical.log`, empty stderr); two successive clean 3-pass pdfLaTeX builds (`one` and `two`) with stable `.aux`, 17 rendered & ink-checked pages, byte-identical `verify/build.log`, and byte-identical `paper/main.pdf`.
4. **Standalone Build, Direct `cmp` PDF, and Zero-Warning Check (`logs/standalone_build.log`):**
   - Executed `sh verify/build.sh` into `replay/.../.build` and ran `cmp -l` directly against read-only `recurrence/frontier_c_17d_single_orbit_diagonalization/paper/main.pdf`: **exit code 0 (0 differing bytes)**.
   - Both PDFs share SHA-256 `ba61b042ab18483fd9c07989326ce0439f5cd786c62f8e013607990600a53371`.
   - Direct grep of final `.build/main.log` for warnings, overfull/underfull boxes, missing characters, undefined references, or TeX errors: **0 matches**.

---

## 7. Blind-vs-Unblinded Diff

- **Blind freeze integrity:** Verified post-replay via `shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt` — all 9 frozen Phase A files (`blind/BLIND_VERDICTS.md` SHA-256 `dd929711d2ed6eefe45ba2df5fb15faeeaf7abf2df519d28cd85d1c1c0fa5d8a`, `scripts/blind_01`–`04`, `logs/blind_01`–`04`) passed with **exit code 0**.
- **Verdict changes (Phase A → Phase B):** **None.** Every single result verdict (10/10 results + 30/30 equations PASS) and every severity count (`F=0, SG=0, LRG=0, FS=0, ES=9`) remained identical before and after unblinding.
- **New facts resolved in Phase B:**
  1. The single external citation deferred in Phase A (`T^{-17/4}` and `Propositions 6--7` in `\cite{seventeen}`) was verified exact against `frontier_c_smooth_target_3d_beats_past_delta2/paper/main.tex`.
  2. `HANDOFF.md` already adopts `$\lambda_0$` for the Section 4 observation-boundary threshold, matching our blind note ES-4 (`paper/scattering.tex` still reuses `$\lambda$`).
  3. The package's own `verify/exact.py` and `verify/numerical.py` tests (focused on rational Kepler tangent parameterization, endpoint exponents, and local Kepler/Gaussian models) complement rather than duplicate our blind Python suite (which additionally tested full Lane–Emden + bridge ODEs across $1.1 \le k \le 3.2$, Sturm–Liouville Antonov ratios, divided-difference 3D/radial orbits, circular-orbit integrals through $D_0=0$, Gevrey bump Fourier decay, vector-field $X$ IBP on non-smooth $y$, and Gauss's law monopole averages).

---

## 8. UTC Timeline (`logs/TIMELINE_UTC.txt`)

| UTC Timestamp | Event |
|---|---|
| `2026-12-20T04:09:54Z` | `START_PIN` / `START_PIN_DONE` — pinned SHA-256 & stat of all 17 target files into `hashes/START_*.txt` |
| `2026-12-20T04:10Z` – `04:28Z` | Phase A strictly blind line-by-line audit of `paper/main.tex` & `paper/scattering.tex` (lead auditor + 2 parallel read-only blind subagents) |
| `2026-12-20T04:24:38Z` | `BLIND_PYTHON_START` — launched `blind_01`–`blind_03` (`blind_02` refined for $k=3.2$ $d$-scale & midpoint quadrature, re-run clean exit 0) |
| `2026-12-20T04:26:23Z` | `BLIND_04_DONE EC=0` — all 4 blind Python scripts passed (`EC=0`) |
| `2026-12-20T04:29:10Z` | `BLIND_FREEZE_DONE` — wrote `blind/BLIND_VERDICTS.md` and pinned `hashes/BLIND_FREEZE_SHA256.txt` |
| `2026-12-20T04:29:17Z` | `PHASE_B_UNBLIND_START` — opened unblinded package files (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/*`, `PACKAGE.sha256`, `INPUTS.sha256`) & read-only pinned inputs |
| `2026-12-20T04:29:51Z` – `04:29:56Z` | `ISOLATED_REPLAY_START` → `ISOLATED_REPLAY_DONE EC=0` — mirrored into `replay/` and ran `sh verify/reproduce.sh --with-inputs`, plus explicit `shasum -c`, standalone build, and `cmp -l` PDF |
| `2026-12-20T04:30:31Z` | `END_PIN_START` / `END_PIN_DONE SHA_EC=0 STAT_EC=0 BF_EC=0` — pinned `hashes/END_*.txt`, verified 100% START==END invariance and blind-freeze immutability |

---

## 9. Target Hash & Stat Invariance & Isolation Confirmation

- **Target file count:** 17 files in `recurrence/frontier_c_17d_single_orbit_diagonalization/`.
- **SHA-256 invariance:** `diff -u hashes/START_SHA256.txt hashes/END_SHA256.txt` → **exit code 0 (0 differences, 17/17 files identical)**.
- **Stat invariance (size, mtime, mode):** `diff -u hashes/START_STAT.txt hashes/END_STAT.txt` → **exit code 0 (0 differences, 17/17 files identical)**.
- **Isolation compliance:**
  - Zero git commands executed.
  - Zero writes to `/tmp` (all commands set `TMPDIR` inside `independent_audit_frontier_c_19b_single_orbit_gemini_20261219/tmp`, no shell here-docs used, scripts written via `write_file`).
  - Zero writes to target directory, sibling directories, shared registries, or handoffs.
  - All outputs reside exclusively inside `recurrence/independent_audit_frontier_c_19b_single_orbit_gemini_20261219/`.
