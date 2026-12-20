# Frontier C (Independent Gemini Attack) — All-Time C-NEG Mechanisms: Status

**Contract decision:** **Rung 7 remains explicitly OPEN.**

This packet records an independent mathematical attack (third model family, strictly isolated inside `recurrence/frontier_c_gemini_alltime_cneg_mechanisms/`) on **Target C-NEG** in the literal phase-$C^1$ contract topology for 3D classical gravitational Vlasov–Poisson around a pure isotropic compact Lane–Emden star $f_0(E) = a_0(E_0 - E)_+^k$.

## Operative Contract (Line 3 Verbatim)

The operative line 3 of `../angle_time/notes/CONTRACT.md` reads verbatim:

Started 15 December 2026, 04:09 UTC. Target checkpoint 06:39 UTC. See the original project instructions in handoff/CODEX.md. The forward decision concerns classical gravitational Vlasov–Poisson in three space dimensions with no external point mass. Fix a pure isotropic compact Lane–Emden reference with kinetic index \(1<k<7/2\). Match mass and remove center and momentum drift. Use phase \(C^1\) initial smallness, connected positivity, one compact phase box common to the sequence and the entire future. A negative witness needs arbitrarily small data, each with two sequences of times tending to infinity on that same orbit with an absolute positive spatial \(L^2\) force gap after optimizing translations and rotations independently. The positive route requires actual convergence to an identified equilibrium on a stated open set of initial data.

## What Was Tested and Proved

Three candidate routes toward an all-time non-converging pure-star witness in phase $C^1$ were tested ruthlessly:
1. **Frequency lowering ($\omega_0 \le \Sigma/2$)** to evade the $2\omega_0 = \Omega$ Fermi golden rule (FGR) continuum resonance across $1 < k < 7/2$ or under $W^{1,\infty}$-small equilibrium perturbations / dilute tails.
2. **Zero-radiation equilibrium modification ($\tilde G(\tilde h) = 0$)** by a phase-$C^1$-small (or bare-$C^1$ non-Dini / $W^{1,\infty}$ / Casimir-leaf) equilibrium $\tilde f_0$ near $f_0$ at $1 < k \le 1 + 10^{-4}$.
3. **Unflattened bare-$C^1$ or shifted-equilibrium periodic breathers** around the radial gap mode (the door left explicitly open by Shot 14A Theorems 19–20).

All three routes hit sharp, purely analytic obstructions, while uncovering a genuine **phase-$C^1$ non-lower-semicontinuity / resonant-shielding dichotomy** for the FGR functional $G(h)$. All cited prior project manuscripts are treated explicitly as **provisional inputs**, and **zero** floating-point or numerical calculations enter any proof.

### Summary of the 13 Numbered Analytic Results (`paper/main.pdf`)

| Result | Location | Scope & Proven Statement |
|---|---|---|
| **Theorem 1** | Sec. 2 | Universal spectral floor $\omega_0 > \Sigma/2$ ($b(0) \le 3/4$) for every compact spherical steady state with $w \ge 0$, $\varrho \le 3q$, $\Omega > \Sigma$ a.e. on $\{w > 0\}$; closed-form Emden–Fowler cutoff bound $\Sigma^2 \le \Omega_{\rm circ}(E_0)^2 < (20/27)^{1/4}/3 < (\Omega_c/2)^2$ for **all** $1 \le k < 7/2$; hence $\Sigma < 2\omega_0 < 2\Sigma < \Omega_c$ and every overtone $m\omega_0$ ($m \ge 2$) meets $\ge 1$ ($\asymp m$) interior resonant arcs. |
| **Lemma 2** | Sec. 2 | Exact Emden–Fowler invariants $\mathcal{U} + 3\mathcal{V} > 3$ ($\mathcal{V} \le 1$), $\mathcal{U} + \mathcal{V} > 1$, and $\mathcal{U}(1 + \frac{p}{5}\mathcal{V}) < 3$ for all $5/2 \le p < 5$. |
| **Proposition 3** | Sec. 2 | $W^{1,\infty}$ stability of the $\tilde\Sigma/2$ floor at $1 < k \le 1+10^{-4}$ inside a common compact box $\mathcal{B}_0$ (monotone or non-monotone, with or without dilute exterior tails); includes a sharpness remark showing anisotropic $C^1$-small tails can create tail gap modes in $(\tilde\Sigma/2, \tilde\Sigma)$, which still obey $2\tilde\omega_0 > \tilde\Sigma$. |
| **Proposition 4** | Sec. 3 | Exact infinite codimension $\operatorname{codim}_X P(\ker T) = \infty$ via explicit dual injection $Y_0 = T(\ker P)^\perp \hookrightarrow \mathcal{R}^\perp$, and $\operatorname{codim}_X P_m(\ker T_m) = \infty$ at every overtone $m \ge 2$. |
| **Lemma 5** | Sec. 4 | Uniform $W^{1,\infty}$ orbital-lift bootstrap and $O(|x-\tilde\lambda|^{1/2})$ modulus for $\tilde B_1$ under bare $\tilde f_0 \in W^{1,\infty}$ (no Dini regularity or $C^4$ potential needed). |
| **Theorem 6** | Sec. 4 | **Open phase-$W^{1,\infty}$ zero-trace obstruction:** under provisional pure-star hypotheses $Z = \ker P \cap \ker T = \{0\}$ and $G(h) > 0$, no spherical equilibrium $\tilde f_0$ supported in $\{E \le E_0 + \varepsilon_0\}$ with $\|\tilde f_0 - f_0\|_{W^{1,\infty}} < \delta_0$ solves the zero-radiation equations (ordinary Lebesgue integral, zero Dini hypothesis). |
| **Corollary 7** | Sec. 4 | Universal forced Laplace phase blowup $\lim_{\mu\downarrow 0}\|u(\mu)\|_{L^2_{\tilde w}} = +\infty$ for every equilibrium in the $\delta_0$-ball with $\tilde w \ge 0$ and $\tilde w \ge c_{\rm res} > 0$ near $\tilde\Omega = \tilde\lambda$. |
| **Lemma 8** | Sec. 5 | Exact self-consistent resonant-shielding equilibria (regular-interior $C^{2,1}$ family $\eta > 0$ via Schauder in $C^{5,1/4}_{\rm rad}([0,R_{\rm int}])$ + nonlinear ODE surface bootstrap + exact mass rescaling $\kappa = M/M_*$; bare-$C^1$ non-Dini equilibrium $\eta = 0$ via self-absorbing modulus of continuity), satisfying all six static contract clauses. |
| **Lemma 9** | Sec. 5 | Dense range of $\tilde T$ (apocenter Volterra–Abel reduction using only $\tilde U_0 \in C^4_{\rm rad}$) and exact shielding decomposition $1 - \tilde K_{\tilde\lambda+\mathrm{i}\mu} = \tilde P_*(\mu) + \tilde T^*(M_{\tilde\gamma(\mu)} - \mathrm{i})\tilde T$ with $\gamma_0(\mu) \asymp \sigma_0 \log\log(1/\mu)$ at $\eta = 0$. |
| **Theorem 10** | Sec. 5 | **Phase-$C^1$ resonant-shielding dichotomy** governed by $P_{00} = \Pi_{\ker T} P \Pi_{\ker T}$: (a) if $\ker P_{00} = \{0\}$, $\inf_{\|\tilde f_0 - f_0\|_{C^1} < \delta} \tilde G(\tilde h) = 0$ (FGR fails phase-$C^1$ lower semicontinuity!), yet $0$ is never attained; (b) on bare-$C^1$ non-Dini $\tilde f_{\sigma_0, h_*, 0}$, if $\ker \tilde P_{*,00} = \{0\}$ (automatic for small perturbations when $P > 0$ on $X$), the upper-half-plane trace vanishes as $\mu \downarrow 0$ while $\|u(\mu)\|_{L^2_{\tilde w}}^2 \ge c/[\mu(\sigma_0\log\log(1/\mu))^2] \to +\infty$ (and diverges in all cases by Corollary 7); (c) nontrivial $\ker P_{00}$ with non-orthogonal $e_c$ imposes a sharp shielding-invariant floor $|(e_c, v)_X|^2/\|y_{\rm t}\|^2$. |
| **Proposition 11** | Sec. 6 | Uniform $C^4/C^3$ collar regularity for both Shot 7 Theorem 20 Casimir-leaf equilibria and Lemma 8 regular/bare-$C^1$ shielding equilibria. |
| **Theorem 12** | Sec. 6 | **Exclusion of bare-$C^1$, non-Dini, and shifted-equilibrium breathers:** under $Z = \{0\}$ and $G(h) > 0$, no sequence of exact periodic spherical $W^{1,\infty}$ solutions supported in $\mathcal{C}$ with $O_{C^2}(\varepsilon_n^2)$ remainders can bifurcate around any $W^{1,\infty}$-nearby equilibria $\tilde f_n \to f_0$ with uniform $C^4/C^3$ collar bounds (for arbitrary $\varepsilon_n / \|\tilde f_n - f_0\|_{W^{1,\infty}}$). |
| **Corollary 13** | Sec. 6 | First-order force exclusion around regular shifted equilibria ($C^1 \cap W^{2,1} \cap C^{2,1}(\mathcal{N})$, covering both Shot 7 Thm 20 and Lemma 8(a)), and Crandall–Rabinowitz / Lyapunov–Schmidt $C^2$-in-$\varepsilon$ periodic branch obstruction around any $C^1$ equilibrium in the $\delta_0$-ball with $\tilde w > 0$ on $\tilde\Omega = \tilde\lambda$ and $C^4/C^3$ collar bounds (supported in $\mathcal{C}$ throughout the period). |

## Contract Clause Audit (7 Clauses of `CONTRACT.md` Line 3)

| # | Clause | Status |
|---|---|---|
| 1 | Classical isolated 3D Vlasov–Poisson, no external point mass | Satisfied (spherical classical flow). |
| 2 | Fixed pure isotropic compact Lane–Emden reference, $1 < k < 7/2$ | Theorem 1 covers all $1 < k < 7/2$; Theorems 6, 10, 12 fix $1 < k \le 1 + 10^{-4}$. |
| 3 | Matched mass, zero center and momentum drift | Exact for all Lemma 8 equilibria via exact mass rescaling $\kappa = M/M_*$ and spherical symmetry. |
| 4 | Phase $C^1$ initial smallness | Exact for Lemma 8(a)–(b); open zero-trace obstruction proved in $W^{1,\infty} \supset C^1$ (Theorem 6). |
| 5 | Connected positivity | Exact in Lemma 8 ($\Phi \ge 0$ preserves $\{E_{\tilde U} < E_0\}$). |
| 6 | One common compact phase box for sequence and entire future | Satisfied statically by Lemma 8; dynamic all-future box for non-stationary orbits remains **OPEN**. |
| 7 | Infinite-time decision (C-NEG paired late sequences or C-POS open basin) | **OPEN.** Mode-like periodic breathers around $f_0$, Casimir-leaf, and bare-$C^1$ shielding equilibria are excluded under $Z=\{0\}, G(h)>0$; no non-periodic all-time witness or open convergence basin is proved. |

## Independent Companion Diagnostics (ZERO Proof Inputs)

- `diagnostics/exact.py` (`diagnostics/exact.log`): **172 exact rational checks passed, 12 paired failing controls verified** (`cutoff_4th = 20/27`, `shot4_ratio_sq = 32/71`, regular-$P_{00}$ shielding $G(1000) < 2\times 10^{-5} G(0)$, singular-$P_{00}$ shielding-invariant floor $5625/116$, Young absorption constants $1/8, 66$, and indefinite-$P$ vs positive-definite-$P$ perturbation stability of $P_{00}$).
- `diagnostics/numerical.py` (`diagnostics/numerical.log`): **78 numerical checks passed, 4 paired failing controls verified** (Lane–Emden $k$-scan on $[0.5, 3.4]$ finding gap-mode merge at $k_{\rm cross} \in (1.23, 1.25)$, actual $k = 1.0001$ star discretized $P, T, P_{00}$ with $\min\sigma(P) \approx 0.3185 > 0$, shielding suppression $1.74\times 10^{-3} \to 5.09\times 10^{-7}$, bare-$C^1$ non-Dini Hilbert transform $\gamma_0(\mu) \sim \frac{2\sigma_0}{\pi}\log\log(1/\mu)$, and exact turning-point transversality $\partial_{\tilde j} x_{\max} = \Omega_{a,b}/Q_1 < 0$).

## Remaining Open Doors

1. **Continuum certification of $Z = \{0\}$, $G(h) > 0$, and $P > 0$ (or $\ker P_{00} = \{0\}$)** on the pure star at $1 < k \le 1+10^{-4}$ (assumed provisionally here; not duplicated from sibling FGR work).
2. **Dynamic resonant shielding on an actual evolving orbit** (whether an arbitrarily tiny $\tilde G(\tilde h) > 0$ from Theorem 10(a) can sustain long-lived or recurrent oscillations before nonlinear detuning/re-mixing breaks the narrow strip of width $h_*$ or $\eta$, or whether filamentation destroys the shielding dip in finite time).
3. **Non-periodic / quasi-periodic / filamenting force-periodic solutions** (Theorem 12 excludes exact distribution-periodic mode-like solutions, not exact force-periodic flows with non-periodic filamenting $f$, nor multi-frequency KAM/recurrent transfers, nor non-radial $l \ge 1$ dynamics).
4. **Anisotropic exterior-tail gap modes** in $(\tilde\Sigma/2, \tilde\Sigma)$ (Remark after Proposition 3; still subject to $2\tilde\omega_0 > \tilde\Sigma$).

## Offline Deterministic Replay

From `recurrence/frontier_c_gemini_alltime_cneg_mechanisms/`:

```sh
sh verify/reproduce.sh --with-inputs
```

(or `sh verify/reproduce.sh` for self-contained offline checks without reading external input files). Independent mathematical review remains required before treating any result as established.
