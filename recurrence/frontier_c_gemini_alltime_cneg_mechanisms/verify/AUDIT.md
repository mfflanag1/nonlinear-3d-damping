# Verification and Adversarial Proof Audit (`verify/AUDIT.md`)

**Scope:** Complete internal adversarial audit, companion diagnostic verification, and deterministic PDF build verification for `recurrence/frontier_c_gemini_alltime_cneg_mechanisms/`.
**Honest status:** Internal multi-pass adversarial review completed; **independent external mathematical review remains pending**, and **Rung 7 remains explicitly OPEN**. All cited project drafts are treated as provisional; **zero numerical proof inputs** are used in any proof.

---

## 1. Multi-Pass Adversarial Proof Audit Summary

Three adversarial referee passes were run on `paper/main.tex` (line-by-line audit of all 13 numbered results, checking quantifiers, function spaces, derivatives at radial/circular/surface boundaries, constants, signs, and alignment with `CONTRACT.md` line 3). Every defect found was repaired directly in `paper/main.tex` and re-audited until zero unresolved gaps remained.

### Pass 1 Findings and Repairs
- **`[F1]` (Proposition 3(b)–(c) anisotropic exterior tail):** Original draft claimed no $W^{1,\infty}$-small tail could create a gap mode below $\Sigma/2$. Refuted by an explicit $C^1$-small anisotropic bump along an exterior level curve $\tilde\Omega = \Omega_1 < \Sigma/2$ creating a logarithmic Birman–Schwinger divergence at $z \uparrow \Omega_1 = \tilde\Sigma$.
  - *Repair:* Proved the airtight floor ruling out gap modes in $(0, \tilde\Sigma/2]$ (and $[0, \min((1-\tau)\tilde\Sigma, \Sigma/2 + c_1)]$) via $\tilde a^{-1/2}$ integrability, plus an explicit Sharpness Remark recording the anisotropic tail mode in $(\tilde\Sigma/2, \tilde\Sigma)$ (which still obeys $2\tilde\omega_0 > \tilde\Sigma$).
- **`[F2]` (Theorem 10(a)–(b) perturbation of $\Pi_{\ker\tilde T}\tilde P_*\Pi_{\ker\tilde T}$):** When $P$ is indefinite, $\ker P_{00} = \{0\}$ is NOT open under Hilbert–Schmidt perturbations $\tilde T \to T$ (verified by an exact rational failing control added to `diagnostics/exact.py`).
  - *Repair:* Theorem 10(a) was re-proved by fixing $\gamma_*$ large on the unperturbed pure star $f_0$ first, then taking $\sigma_0 \downarrow 0$ with $\eta(\sigma_0)$ chosen by IVT so $\gamma_0(0) \equiv \gamma_*$, giving operator-norm convergence directly to $P + (\gamma_* - \mathrm{i})T^*T$ without perturbing $\Pi_{\ker\tilde T}$. Theorem 10(b) explicitly hypothesizes $\ker\tilde P_{*,00} = \{0\}$ on the fixed $\tilde f_0$ (noting this holds automatically for small perturbations if $P > 0$ on $X$) and records the qualitative Corollary 7 divergence in general.
- **`[SG1]`–`[SG5]` & `[LRG1]`–`[LRG10]` & `[FS1]`–`[FS5]`:**
  - Replaced $C^4([0, R_1])$ inversion of $(1 - L_{\rm iso})$ (broken at $r = R$ by $y_+^{p-3}$) with $\mathcal{X} = C^2_{\rm rad}([0, R_1]) \cap C^4_{\rm rad}([0, R_{\rm int}])$ plus post-fixed-point nonlinear ODE surface bootstrap through $\tilde R$.
  - Added explicit $\tilde w \ge 0$ and $\tilde w \ge c_{\rm res} > 0$ near $\tilde\Omega = \tilde\lambda$ in Corollary 7 with proof of $1 - \tilde K_{\tilde\lambda+\mathrm{i}\mu}$ invertibility.
  - Corrected missing factor $4\pi$ in Lemma 8, missing $(\tilde\lambda + x)$ and $\kappa$-rescaling in Lemma 9(b), BV $L^1$-scaling proof in Lemma 5, $\tilde D_n \tilde S_n$ notation in Theorem 12, and $C^1 \cap W^{2,1} \cap C^{2,1}(\mathcal{N})$ hypotheses in Corollary 13(a)–(b).
  - Corrected exact Taylor coefficients in Lemma 2 (`U[2]` = $p(19p - 25)/1050$, $F = -\frac{p(8p-5)}{525}r^4 + O(r^6)$), caught independently by `diagnostics/exact.py`.

### Pass 2 Findings and Repairs
- **`[FATAL]` (Lemma 8 Step 3 compactness & $\mathcal{K}_\eta$ invariance):** Bare $C^5_{\rm rad}$ fails to integrate $\partial_s^3 A_U''$ against $w^{1/2}\dd w$ at $a = 0$, equal radii $\rho_0$ failed $\lambda'$-invariance, and $C^\infty$ interior smoothness was unproved.
  - *Repair:* Replaced with $\mathcal{K}_\eta = \{(u, \lambda') \in \mathcal{X}\times\mathbb{R} : \|u\|_{\mathcal{X}} \le C_*\sigma_0,\ |\lambda'-\lambda|\le\rho_0,\ [u^{(5)}]_{C^{0,1/4}([0,R_{\rm int}])} \le M_\eta\}$, proving $C^{2,1/2}([0,R_1]) \cap C^{5,1/4}([0,R_{\rm int}])$ precompactness, $r^3 \asymp a^{3/2}$ cancellation of $A_U^{(5)} = O(s^{-11/8})$ near $a = 0$, Landau–Kolmogorov absorption of all $\eta$-dependent lower-order terms, and exact interior $C^{2,1}(\{E_{\tilde U} < E_0\}) \cap W^{2,1}(\mathbb{R}^6)$ regularity (replacing the unproved interior-$C^\infty$ claim everywhere).
- **`[GAP]`s repaired (7 total):**
  1. *Lemma 8 Step 2:* Replaced unproved $h_0''(r_c) > 0$ (which vanishes where $\varrho = q$) with self-contained Glaeser's inequality on $\xi = \sqrt{h_0(r)}$, uniform for all near-circular orbits even if $h_0''(r_c) = 0$.
  2. *Lemma 8 Step 4:* Replaced fixed-$\tau$ modulus inequality with $\Omega_{\rm mod}(\tau) := \sup_j \omega_j(\tau)$ incorporating uniform $C^{0,1/2}$ bound on $I_{2,j}$, $\omega_\psi(C\tau)$, radial $w = K\tau$ split, and circular $\Delta_1 \le \sqrt{\tau}$ split, yielding $L := \lim_{\tau\downarrow 0}\Omega_{\rm mod}(\tau) \le C\sigma_0 L \implies L = 0$.
  3. *Lemma 9(a):* Replaced broken $s = \tilde b(t)$ Volterra substitution ($\tilde b$ is only $C^2$) by staying in $s = r^2$ and setting $u = \tilde b(a)$, making $\hat K(s, u)$ genuinely $C^2$ in $s$ using only $\tilde U_0 \in C^4_{\rm rad}$.
  4. *Theorem 1(c):* Removed invalid cutoff-monotonicity claim (fails at $p = 4.0$); proved $\Omega > \Sigma$ on $\{E < E_0\} = \{w > 0\}$ directly from $\Omega_b < 0$.
  5. *Proposition 11(i):* Added explicit $\sigma$-scale null-density bump and action rearrangement checks ($\delta\rho'' = O(|u|\sigma^{3/2})$, $\delta\tilde\varrho_1' = O(\sigma^2)$) plus exact $-\frac12|j|$ cancellation identity $\partial_j I_P + \frac12\operatorname{sgn}(j) = O(j)$.
  6. *Theorem 12:* Added B-spline $y$-integral proof of $\partial_b^3 \tilde Q_1 = O(\Delta^{-1})$, radial $a^{-1/2}$ cancelled by $J^3 \asymp a^{3/2}$, central $|z|^{-1}$ cancelled by $O(|z|^2)$, $W^{3,\infty}(\mathcal{C})$ bound for $\tilde S_n$, $\|V_n\|_{W^{2,\infty}} \le C\varepsilon_n^2$, and $\Xi_n^t$ stability split for non-$C^1$ $W^{1,\infty}$ equilibria.
  7. *Corollary 13(a)–(b):* Justified $C^1 \cap W^{2,1} \cap C^{2,1}(\mathcal{N})$ for both named classes in (a), and added "supported in $\mathcal{C}$ throughout the period" to (b), Abstract, and Overview.
- **`[SLIP]`s repaired (11 total):** Aligned Abstract/Overview quantitative blowup wording with Theorem 10(b), restricted $W^{1,\infty}$ tail floor sentence in Abstract/Overview to $1 < k \le 1 + 10^{-4}$ in $\mathcal{B}_0$, fixed Shot 14A citation (`Section 3.1`), fixed $C_c^{3,\alpha}([0, A_*))$ in Proposition 4(a), fixed `[0, \omega_0 + c_0/2]` in Proposition 3(c), fixed B-spline typo in Lemma 5, fixed moving-sliver bound in Theorem 6 without $\tilde w \in L^\infty$, fixed sign $U_{\tilde w u(\mu_j) - \tilde C_{\rm q}}$ in Corollary 7, separated $r_{\rm cut}$ from $r_c$, defined $A_*$ and $\rho_\lambda$ explicitly, removed undefined $r_o$ and `Mechanism 1a`, and updated diagnostic equation-number comments.

### Pass 3 Focused Verification Findings and Repairs
- **`[GAP]` (Lemma 8 Step 3 circular-orbit Bullet 2):** Replaced Taylor split $g(m,0) + \frac12 g_{\Delta\Delta}(m,0)\Delta^2 + R$ (which would differentiate $g_{\Delta\Delta}(m,0)$ three times in $m$) with the exact recombined 3rd-order chain rule involving only derivatives of $g$ of order $\le 3$ and explicit even-vanishing brackets.
- **5 small `[SLIP]`s repaired:** Exact identity $\frac12(\Delta^{-1}\mathcal{T}_\Delta(m,\Delta))D''$ in eq. `(5.7)`; factor-of-2 corrections $s_0' = 4U'/(\varrho_U+q_U)$ and $H(s_0,E) = \frac14(\varrho_U+q_U)$; sign `y - u` in Step 3; factor-of-2 $-\tilde A^{(4)}$ in Lemma 9(a) and Theorem 12; and comment `(5.8)` in `diagnostics/numerical.py`.
- **Result:** All 13 numbered results verified `[VERIFIED]` by the adversarial referee after Pass 3 repairs.

---

## 2. Independent Companion Diagnostics (Zero Proof Inputs)

Both diagnostic scripts execute deterministically under `python3 -I -B -W error` and match their archived `.log` files byte-for-byte:

1. **`diagnostics/exact.py` (`diagnostics/exact.log`):**
   - **172 exact rational (`fractions.Fraction` / $\mathbb{Q}[\mathrm{i}]$) checks passed, 12 paired failing controls verified.**
   - Checks: exact Lane–Emden Taylor expansion to $r^{10}$ across $p \in [5/2, 9/2]$ (verifying $F_4 = -p(8p-5)/525 < 0$ and failing control at $p = 1/2$); exact Emden–Fowler inequalities and cutoff ratio $(20/27)^{1/4} < 1$; $b(0) \le 3/4 \implies (\omega_0/\Sigma)^2 > 1/4$ (failing control: hollow $\varrho = 5q$); Robin scaling boundary condition $(r v_{\rm sc})'(R) \ne 0$ including $p = 3$ (failing control: Neumann $v_{\rm sc}'(R) = 0$ at $p = 3$); exact $5\times 5$ / $2\times 5$ rational linear algebra verifying zero-trace invariance, dual constraints, regular-$P_{00}$ shielding suppression ($G(1000) < 2\times 10^{-5} G(0)$), singular-$P_{00}$ shielding-invariant floor ($5625/116$, paired failing control), wrong-sign shielding resonance (paired failing control), Young absorption constants ($1/8$, $66$, paired failing control), and indefinite-$P$ vs positive-definite-$P$ perturbation stability of $P_{00}$ (paired failing control).
2. **`diagnostics/numerical.py` (`diagnostics/numerical.log`):**
   - **78 numerical checks passed, 4 paired failing controls verified.**
   - Checks: high-precision Lane–Emden $k$-scan across $k \in [0.5, 3.4]$ confirming Theorem 1(b) universally and locating gap-mode merger at $k_{\rm cross} \in (1.23, 1.25)$ (failing control: $k = 0.5$ violates $2\Sigma < \Omega_c$); discretized $P, T, P_{00}$ on the actual $k = 1.0001$ pure star confirming $\min\sigma(P) \approx 0.3185 > 0$, $G_{\rm star}(0) \approx 1.74\times 10^{-3}$, and shielding suppression to $G_{\rm star}(10^5) \approx 5.09\times 10^{-7}$ (failing control: negative $\gamma_0$ hits resonance); bare-$C^1$ non-Dini Hilbert transform confirming $\gamma_0(\mu) \sim \frac{2\sigma_0}{\pi}\log\log(1/\mu)$ (failing control: Dini Hölder profile saturates); exact turning-point transversality $\partial_{\tilde j} x_{\max}(r, \tilde j) = \Omega_{a,b}/Q_1 < 0$ across radial, interior, and circular points (failing control: zero-twist harmonic oscillator).

---

## 3. Deterministic TeX Build & Isolation Audit

- **Compiler:** `pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026)` with `-no-shell-escape -interaction=nonstopmode -halt-on-error -file-line-error`, `LC_ALL=C`, `TZ=UTC`, `SOURCE_DATE_EPOCH=1797681600`, `FORCE_SOURCE_DATE=1`.
- **Warnings:** **0** final warnings, **0** overfull/underfull hbox/vbox, **0** missing characters, **0** undefined references, **0** `??` in extracted text.
- **Determinism:** Two fresh serial 3-pass builds produce byte-identical 29-page `paper/main.pdf` (74 unique labels, all 29 pages rendered via `pdftoppm` and verified non-blank).
- **Strict isolation:** Every file created or modified resides solely inside `recurrence/frontier_c_gemini_alltime_cneg_mechanisms/`. Zero predecessor packets, registries, or git state were modified, and zero `git` commands were executed.
