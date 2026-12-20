# Frontier C (Independent Gemini Attack) — All-Time C-NEG Mechanisms: Handoff

## Operative Contract (Line 3 Verbatim)

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

**Status:** **Rung 7 remains explicitly OPEN.** All prior project manuscripts cited (`shot3`, `shot4`, `shot7`, `shot14a`, `paper4b`) are treated explicitly as provisional inputs. Zero floating-point or numerical calculations enter any proof.

## Package Inventory and Conventions

- `paper/main.tex` & deterministic `paper/main.pdf` (29 pages, 74 unique labels, 0 TeX warnings across 3 passes, verified byte-identical across two fresh serial builds).
- `diagnostics/exact.py` & `diagnostics/exact.log` (172 exact rational checks, 12 paired failing controls).
- `diagnostics/numerical.py` & `diagnostics/numerical.log` (78 numerical checks, 4 paired failing controls).
- `verify/reproduce.sh`, `verify/replay.py`, `verify/AUDIT.md`, `verify/build.log`, `verify/INPUTS.sha256`, `PACKAGE.sha256`, and unfiled local `milestone.json`.

### Key Analytic Conventions (`paper/main.tex`)

- Pure Lane–Emden star: $p = k + 3/2 \in (5/2, 5)$, $y = E_0 - U_0$, $y(0) = 1$, $y'(0) = 0$, $-(r^2 y')' = r^2\varrho$, $\varrho = y_+^p$, $q(r) = m(r)/r^3 = -y'(r)/r$, $w = -\partial_E f_0 = k a_0(E_0 - E)_+^{k-1}$.
- Energy space: $X = \dot H^1_{\rm rad}(\mathbb{R}^3)$ with $(u, v)_X = \int_0^\infty r^2 u'(r)\overline{v'(r)}\dd r$ (linear in first slot), so $(U_g, \psi)_X = -\int g\bar\psi\dd x\dd\mathbf{v}$.
- Turning-point geometry: $A(s) = 2s(E_0 - U_0(\sqrt{s}))$, $-2A''(s) = \varrho(\sqrt{s}) + q(\sqrt{s})$, $Q_1(s) = (-A)[a, s, b]$, $\mathcal{T}(a,b) = \int_0^\pi Q_1(a + (b-a)\sin^2(\alpha/2))^{-1/2}\dd\alpha$, $\Omega = 2\pi/\mathcal{T}$, $L_\mu = 2\pi^2 \mathcal{T}(b-a) Q_1(a) Q_1(b)$.
- Resonant trace space: $A_* \in (0, R^2)$ solves $\Omega(A_*, A_*) = \lambda = 2\omega_0$; $Y_\lambda = L^2([0, A_*], \dd\sigma_\lambda)$ with $\dd\sigma_\lambda = \rho_\lambda(a)\dd a$, $\rho_\lambda(a) = \pi\lambda w L_\mu(a, b(a))/|\Omega_b(a, b(a))|$; $T v = v_1|_{\Omega=\lambda}$, $b_* = B_1|_{\Omega=\lambda}$, $P = 1 - K_{\mathrm{pv}}$, $P_{00} = \Pi_{\ker T} P \Pi_{\ker T}$.

## Architecture of the 13 Results (What to Preserve)

1. **Universal Spectral Placement (`thm:floor`, `lem:ef`, `prop:w1inf_floor`):**
   - Purely elementary Emden–Fowler proof ($\mathcal{U} + 3\mathcal{V} > 3$, $\mathcal{U} + \mathcal{V} > 1$, $\mathcal{U}(1 + \frac{p}{5}\mathcal{V}) < 3$) shows $\Sigma^2 < \frac13(20/27)^{1/4} < (\Omega_c/2)^2$ for **all** $1 \le k < 7/2$, while $\varrho \le 3q$ gives $b(0) \le 3/4$ and $\omega_0 > \Sigma/2$.
   - Preserve the exact sharpness remark after Proposition 3: for $W^{1,\infty}$-small perturbations inside a larger box $\mathcal{B}_0$, no gap mode can exist in $(0, \tilde\Sigma/2]$, yet anisotropic $C^1$-small tails on a curve $\tilde\Omega = \Omega_1 < \Sigma/2$ *can* create a tail gap mode inside $(\tilde\Sigma/2, \tilde\Sigma)$ (which still obeys $2\tilde\omega_0 > \tilde\Sigma$).
2. **Infinite Codimension & $W^{1,\infty}$-Open Zero-Trace Obstruction (`prop:codim`, `lem:boot`, `thm:open`, `cor:forced_div`):**
   - $\operatorname{codim}_X P(\ker T) = \infty$ (and at every overtone $m \ge 2$).
   - Crucially, Theorem 6 requires **zero Dini regularity**: under $\tilde T\tilde W + \tilde b_* = 0$, Lemma 5 gives an $O(|x-\tilde\lambda|^{1/2})$ modulus for $\tilde B_1$ using only $\tilde f_0 \in W^{1,\infty}$, which combines with the $O(|x-\tilde\lambda|^{1/16})$ modulus of $v \in X$ into an integrable $|x-\tilde\lambda|^{-15/16}$ majorant for the Lebesgue integral.
3. **Phase-$C^1$ Resonant-Shielding Dichotomy (`lem:schauder`, `lem:decomp`, `thm:shield`):**
   - **Key surprise:** Theorem 6 rules out $\tilde G(\tilde h) = 0$ in an entire $W^{1,\infty}$-ball, yet when $\ker P_{00} = \{0\}$, $\inf_{\|\tilde f_0 - f_0\|_{C^1} < \delta} \tilde G(\tilde h) = 0$!
   - **Preserve two delicate proof mechanisms** (both refined during adversarial audit):
     - In `lem:schauder` Step 3, work in $\mathcal{X} = C^2_{\rm rad}([0,R_1]) \cap C^4_{\rm rad}([0,R_{\rm int}])$ with compact convex set $\mathcal{K}_\eta$ bounded by $[u^{(5)}]_{C^{0,1/4}([0,R_{\rm int}])} \le M_\eta$, using Glaeser's inequality + exact recombined 2nd/3rd-order circular chain rules, $r^3 \asymp a^{3/2}$ cancellation of $A_U^{(5)} = O(s^{-11/8})$ at $a=0$, and Landau–Kolmogorov absorption of all $\eta$-dependent lower-order terms. This yields $\tilde U_0 \in C^{5,1/4}_{\rm rad}([0,R_{\rm int}])$ and $\tilde f_0 \in C^{2,1}(\{E_{\tilde U} < E_0\}) \cap W^{2,1}(\mathbb{R}^6)$, followed by nonlinear ODE bootstrap across the moving surface $\tilde R$.
     - In `thm:shield`(a), **do not** perturb $\Pi_{\ker\tilde T}\tilde P_*\Pi_{\ker\tilde T}$ under indefinite $P$ (which is discontinuous under Hilbert–Schmidt $\tilde T \to T$, demonstrated by our exact rational failing control in `diagnostics/exact.py`!). Instead, fix $\gamma_*$ large on the *unperturbed* pure star $f_0$ first, then take $\sigma_0 \downarrow 0$ choosing $\eta(\sigma_0)$ via IVT so $\gamma_0(0) \equiv \gamma_*$, giving norm convergence directly to the invertible operator $P + (\gamma_* - \mathrm{i})T^*T$.
     - In `lem:decomp`(a), stay in $s = r^2$ and substitute $u = \tilde b(a)$ (never differentiating $\tilde b$) so $\hat K(s, u)$ is genuinely $C^2$ in $s$ using only $\tilde U_0 \in C^4_{\rm rad}$.
4. **Shifted-Equilibrium & Bare-$C^1$ Breather Exclusions (`prop:collar`, `thm:breather`, `cor:bif`):**
   - Uniform $W^{3,\infty}(\mathcal{C})$ bound on $\tilde S_n$ from $\|\tilde U_n\|_{C^4} + \|\tilde h_n\|_{C^3} \le M$ via B-spline $y$-integral differentiation of $\partial_b^2\tilde Q_1$ plus circular/radial/central cancellations.
   - Works for arbitrary ratio $\varepsilon_n / \|\tilde f_n - f_0\|_{W^{1,\infty}}$ and non-$C^1$ $W^{1,\infty}$ equilibria (via $\tilde f_n = f_0 + (\tilde f_n - f_0)$ and uniform continuity of $\nabla f_0$).
   - Covers both Shot 7 Theorem 20 Casimir-leaf equilibria (using the exact $-\frac12|j|$ cancellation $\partial_j I_P + \frac12\operatorname{sgn}(j) = O(j)$) and Lemma 8(a)–(b) shielding equilibria.

## Concrete Reentry Paths

1. **Test dynamic survival of resonant shielding (Theorem 10(a)–(b)):** Our numerical diagnostic on the actual $k = 1.0001$ star finds $\min\sigma(P) \approx 0.3185 > 0$, placing the star firmly in the regular-$P_{00}$ regime where phase-$C^1$-small dips suppress $\tilde G(\tilde h)$ arbitrarily close to $0$ (by $> 3\times 10^3$ at $\gamma_0 = 10^5$). Investigate whether the nonlinear Vlasov flow around a shielded equilibrium $\tilde f_{\sigma_0, h_*, \eta}$ (or bare-$C^1$ $\eta = 0$) sustains long-lived oscillations beyond the unperturbed FGR timescale $\varepsilon^{-2}$, or whether trapping / phase-mixing across the thin strip of width $\eta$ rapidly erodes the shielding dip and restores $O(1)$ damping.
2. **Non-periodic / force-periodic / non-radial routes:** Theorem 12 rules out exact distribution-periodic mode-like radial breathers; it leaves open (i) exact time-periodic forces with non-periodic filamenting $f$, (ii) quasi-periodic or intermittent recurrence in phase $C^1$, (iii) non-radial ($l \ge 1$) dynamics outside the spherical sector, and (iv) C-POS convergence mechanisms at $1 < k \le 1 + 10^{-4}$ (which must handle the undamped radial gap mode and the non-lower-semicontinuity of $G$ in phase $C^1$!).
3. **Certifying $Z = \{0\}$, $G(h) > 0$, and $P > 0$ analytically:** Separate from this packet; any continuum proof of $P > 0$ on $X$ immediately makes $\ker P_{00} = \{0\}$ and $\ker \tilde P_{*,00} = \{0\}$ unconditional in Theorem 10(a)–(b).
