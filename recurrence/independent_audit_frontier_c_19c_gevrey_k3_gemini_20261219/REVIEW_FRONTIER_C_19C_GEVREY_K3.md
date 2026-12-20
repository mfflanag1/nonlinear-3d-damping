# Independent Hostile Cross-Model Audit — Frontier C · 19C

**Target Package (Read-Only):** `recurrence/frontier_c_inhomogeneous_gevrey_and_k3_damping/`
**Manuscript:** *Curved gliding weights and vacuum echoes in compact stars — Spherical Vlasov–Poisson dynamics through kinetic index three* (19 December 2026, 19 pages, 11 numbered statements, 34 numbered equations, 50 labels)
**Auditor:** Independent 3rd model family (Gemini, cross-model audit of Codex package)
**Protocol:** Strict Blind Phase A (`paper/*.tex` only, frozen & SHA-256 hashed prior to unblinding) followed by Phase B unblinded review & isolated offline replay (`sh verify/reproduce.sh --with-inputs`).
**Isolation:** Zero target/sibling mutations, zero registry/handoff updates, zero `git` commands, zero `/tmp` writes (`TMPDIR` confined to audit directory, no shell here-docs).

---

## 1. Executive Verdict & Defect Counts (Blind vs. Final)

**Overall Verdict:** **PASS** — Every one of the 11 numbered mathematical results and all 34 numbered equations survived hostile line-by-line proof verification and independent single-threaded Python/mpmath numerical & symbolic testing (with paired negative controls). The isolated offline replay reproduced all 4 diagnostic transcripts byte-for-byte, verified all 21 closed package hashes + 16 read-only input pins + verbatim contract line 3, compiled two clean 3-pass `pdflatex` builds with zero final TeX warnings/bad boxes/missing characters, and matched the packaged `paper/main.pdf` byte-for-byte via `cmp`. **Zero Rung 7 overclaiming** was found anywhere in the manuscript or supporting documents.

| Defect Class | Blind (Phase A, Frozen) | Final (Phase B, Unblinded) | Delta |
|---|---:|---:|---:|
| **F** (Fatal error) | **0** | **0** | `0` |
| **SG** (Serious gap) | **0** | **0** | `0` |
| **LRG** (Localized repairable gap) | **0** | **0** | `0` |
| **FS** (Formal slip / sign / typo) | **0** | **0** | `0` |
| **ES** (Editorial / expository suggestion) | **3** | **3** | `0` |

---

## 2. Result-by-Result Verification Table (All 11 Numbered Results)

| # | Result | Source (`paper/*.tex`) | PDF Page | Blind Verdict | Final Verdict | Adversarial Verification Summary |
|---:|---|---|---:|---|---|---|
| 1 | **Proposition 1** (`int:weight`): Inhomogeneous subadditive weight $L_t$ & sharp direct pullback ($2s$, $m^{-1/s}$ reuse loss) | `interior.tex` L61–228 | p. 3 | **PASS** (ES-1) | **PASS** (ES-1) | Subadditivity of capped $\min\{\langle\zeta\rangle^\alpha,\langle t\rangle^\alpha\} + \langle n,\eta/(1+t),\nu\rangle^\alpha$ and squeeze $2^{-\alpha/2}\langle\zeta\rangle^{\alpha/2} \le L_t(\zeta) \le 2\langle\zeta\rangle^\alpha$ verified. High-band $|\zeta|>t$ differentiation in $r$ at fixed $(x,z)$ leaves $e^{i\eta x-intx}$ untouched, yielding exact $(1+t)^{1/2}$ from Cauchy–Schwarz in $\eta$. Gliding shift $L_t(n,\eta,\nu) \le \langle t\rangle^\alpha + C\langle n,\eta-nt,\nu\rangle^\alpha$ verified. Sharpness at pericenter-to-crossing via $h_N = a(y)e^{i\phi+iNx+iNr_-(y)}$ verified: exact phase $e^{-3\pi i/4}$ and $N^{-3/2}$ in (2.9), $O(N^{-1})$ remainder via 3 integrations by parts, and $O_M(N^{-M})$ nonstationary band $|\eta|<c_1N^2$. Exact reuse factor $L_{mt}(1,mt,0)/L_t(1,mt,0) \to m^{1/s}$ confirmed. |
| 2 | **Theorem 2** (`int:relay`): Geometrically spaced mixed Duhamel pulses at $t_j = m^j t_0$ | `interior.tex` L256–419, L464–477 | p. 5 | **PASS** (ES-2) | **PASS** (ES-2) | Verified $D = (v_m,v_1) = m^{-3}((-1)^m f''(\pi)-f''(0))+O(m^{-4}) \ne 0$ for large odd $m$ (constructive same-sign sum of strictly positive $f''(0), f''(\pi)$). Exact prefactor $-8\pi q\sigma/n$ in (2.13) and $\gamma = 16\pi(m-1)\sigma D$ re-derived from scratch. Quantifier hierarchy ($m \to \epsilon \to a \to \rho \to t_0$) is clean. Nonresonant tail controlled uniformly by sine Parseval ($O_m(L^{-1/2})$) + Hilbert–Schmidt compact-family Riemann–Lebesgue. Reversed term $e_j$ controlled simultaneously for all $j\ge 0$ via $\|D_t h\|_{C^p} \le C^{p+1}((p+1)!)^B(1+t)^{2p+2}\|h\|_{C^{p+1}}$ giving $\log(2+\|h_j\|_{C^1}) \le C_m((j+1)^3 + (j+1)^2\log(2+t_0)) \ll c t_0^\kappa m^{j\kappa}$. Projection-free variant ($n=0$ channel $\Theta(r,y)/r \in W$) and forward-only analytic-rectangle caveat verified. |
| 3 | **Corollary 3** (`int:cost`): Pulse-reuse obstruction for arbitrary reusable normed spaces | `interior.tex` L421–462 | p. 7 | **PASS** | **PASS** | Direct induction yields $H_j\prod_{i<j}M_i \ge c d^j/\|h_0\|_{X_0}$. Stretched-exponential decay $\exp(O((1+j)^{p+1}) - c_1 c_2 t_0^\beta(m^\beta/R)^j)$ plunges exponentially to $-\infty$ for $1\le R < m^\beta$, contradicting $j\log d + O(1)$ regardless of whether $d < 1$ or $d \ge 1$. Properly scoped (no autonomous orbit lower bound claimed). |
| 4 | **Lemma 4** (`lem:high`): Local response in the presence of other modes | `threshold.tex` L77–156 | p. 9 | **PASS** | **PASS** | Self-contained Antonov coercivity proof verified: $\int p v_i v_j\,dv = \rho_*\delta_{ij}$, $-D^2 s/s = 4\pi\rho_* + m_*(r)/r^3 \ge \frac{4}{3}(4\pi\rho_*)$, $\|G\|_W^2 \le \frac{3}{4}\int|g_{\rm lin}|^2/p$, and energy conservation. Uniform trace bound and $C(1+j)|h|^\gamma$ ($\gamma = \min(1/2,k-1)$) Hölder bound on $D_j(y)$ verified across $a\to 0$, $d\to 0$, and $e\to 0$ (using $C^1$ regularity of $e(a,b) = \frac{1}{2}\int_0^1 F'(a+u(b-a))\,du$ up to $(s_c,s_c)$). Boundary Cauchy norm $O(\log(2+j))$ sums to $\|M(\omega^2)\|=O(\log(2+\omega)/\omega)$. Exact $32\pi^2$ and $-i0$ sign in (3.1) and local distributional Abel limit (3.2) hold without (B) or (P). |
| 5 | **Lemma 5** (`lem:slice`): Paired slice regularity ($C^{2-}, C^{5/2-}, C^{7/2-}$) | `threshold.tex` L165–290 | p. 10 | **PASS** | **PASS** | Verified $b < R_*^2$ separation on compact subintervals of $(\Sigma, X_h)\setminus\{X_c\}$; slot orders $\beta = 1-, 3/2-, 5/2-$ ($W, W_{\rm b}, W_{\rm d}$) and $1/2$ (point); frozen-singularity coordinate $z_0 = a_{\max}(y)-a$ preserving $(z_0)_+^{k-1}$ under all $y$-derivatives; dyadic Littlewood–Paley single integration by parts yielding $\gamma < \beta_1 + \min(1,\beta_2)$; $a=0$ boundary (integrable $\partial_a L_v^{\rm low}$ and $1/N \le L/N$ boundary term); circular dyadic rescaling $d\asymp D$ yielding summable powers $D^{3-\gamma}, D^{4-\gamma}, D^{4-\gamma}, D^{5/2-\gamma}$; local $C^{1,1/2}_r$ ($D^{-3/2}D^2 D^{1/2} = D$) + interpolation giving Cauchy boundary value $W \to W_{\rm d}$ and derivative $W \to W_{\rm b}$. |
| 6 | **Theorem 6** (`th:hardy`): Embedded vacuum harmonic & universal Hardy singularity $H_k(z)$ | `threshold.tex` L328–433, L581–604 | p. 12 | **PASS** | **PASS** | Verified corner slice $D_P(\Sigma+u) = C_* u_+^k v_*\otimes v_* + O(u_+^{k+1/4})$ in trace norm with exact $C_* = 32\pi^2 a_*/(T_0 B_0 A_0^k)$; exact $H_k(z) = -\pi(-z-i0)^k/\sin(\pi k)$ ($k\notin\mathbb Z$) and $H_q(z) = -z^q\log|z|+i\pi z_+^q$ ($q=2,3$); remainder Cauchy bound $O(|z|^{k+\epsilon})$ across all $1<k<7/2$ (including $k-\lfloor k\rfloor = 3/4$); Dirichlet Green kernel $\frac{1}{2}\min(\theta,\theta')(\pi-\max(\theta,\theta'))$ proving $M_b(0):W\to W_{\rm d}$ and $M_b'(0):W\to W_{\rm b}$; 3-insertion Neumann expansion of $K_b$ avoiding any 3rd operator derivative; single resolvent identity yielding unconjugated bilinear $(Z(\omega_*), B_*)H_k(z) + O(|z|^{k+\epsilon})$. Local replacement for (P) (including $\Sigma/d^2$ prime avoidance) verified. |
| 7 | **Corollary 7** (`cor:demod`): Demodulated time-window asymptotic | `threshold.tex` L448–475 | p. 14 | **PASS** | **PASS** | Verified exact distributional Fourier transform (3.10) $\widehat H_k(\xi) = 2\pi\Gamma(k+1)e^{-i\pi k/2}\mathbf 1_{\xi>0}\xi^{-k-1}$ ($\widehat H_3(\xi) = 12\pi i\xi^{-4}$ for $\xi>0$); exact $c_\omega = 2\omega_*/P^2$, $D_* = \Gamma(k+1)e^{-i\pi k/2}c_\omega^k B_*$, quadratic dispersion shift $z = c_\omega u/T + u^2/(P^2T^2)$ producing $O(T^{-k-2}\log T)$ difference, and polynomial/log-scaling annihilation by $\chi \in C_c^\infty(0,\infty)$. |
| 8 | **Corollary 8** (`cor:glide`): Interior loss of $H^{k+1/2}$, $C^{q-1,1}$ ($C^{2,1}$ at $k=3$), and Gevrey blowup | `threshold.tex` L477–537 | p. 14 | **PASS** | **PASS** | Verified glided source $Y_b(x) = \frac{ix}{\pi}\int b(x,\ell)p(E)V_m(x,\ell)\,d\ell$ and distributional Abel limit; pointwise $C^{q-1,1}$ failure at integer $q$ ($C^{2,1}$ at $k=3$) proved cleanly via Taylor's theorem without differentiating $O(|z|^{k+\epsilon})$; dyadic band pairing yielding $\|\widehat g_b(\infty,\cdot)\|_{L^2(L,2L)} \ge c L^{-k-1/2}$ hence failure of $H^{k+1/2}_{\rm loc}$; finite-time tail $ms - \eta \ge ms/2$ at $L = mt/4$ giving $O_N(t^{-N})$ error and (3.12) $c\,t^{-k-1/2}\exp\{\lambda(mt/4)^{1/s}\}$ for all $s\ge 1$. |
| 9 | **Proposition 9** (`prop:excite`): Nonvanishing excitation & observation near radial corner | `threshold.tex` L541–579 | p. 15 | **PASS** | **PASS** | Verified prime selection avoiding $X_c, X_h$; $\ell_0 = P^{-4}$, $e \asymp P^{-1}$, $a = O(P^{-4})$, rescaling $P^{-1}u_P(z/P), P^{-1}v_*(z/P) \to \sin(cz)/z$ ($c = \Omega_0/\sqrt{2(e_c-U_*(0))}$) with $L^2$ majorant $C\min(1,1/z)$; $(u_P, K_* v_*) = \frac{\pi c}{2}P + o(P)$ (strictly positive real part even though $K_*$ is complex); real off-resonant cosine launch + observing product test giving nonzero coefficients. Automatic $A_0>0$ at $a=0$ verified. |
| 10 | **Theorem 10** (`th:echo`): Raw delayed iterates $\delta^{r+1} T^{r-k-1}$ for prescribed & actual linear inputs | `cascade.tex` L38–193 | p. 16 | **PASS** | **PASS** | Verified exact 3-term vertex (4.5), secular coefficient $-4\pi\sigma/n$, $L_j = \frac{8\pi^2}{m_j n_j}\int \mu\Omega_I A V_{n_j}\otimes V_{m_j}(x_0,\ell)\,d\ell$, and telescoping $C_r(q) = \prod_{j=1}^r b_j^{q+j} = (M-r)^{q+r}/(M^q\prod_{j=1}^r m_j)$. Narrow support (4.1) uniquely forces $m=m_0, n=m_0-1$ forward AND $n=n_0, m=n_0+1$ backward. Chebyshev–Markov $\ell$-smoothing, $m=0$ kernel $(r_x/r_\theta)$ shift smoothing, causal boundary $u=-s$, $s<lT/4$ Taylor vanishing, adjoint Jacobian $b^{-1}$ in (4.6), and rank-one concentration linkages $\|V_{n_j}\|_W^2>0$ all verified. |
| 11 | **Corollary 11** (`cor:indices`): Index dependence across $1<k<7/2$ & radial force cap $\min(k+1,5/2)$ | `cascade.tex` L195–208; `main.tex` L124–138; `threshold.tex` L606–623 | p. 18 | **PASS** | **PASS** | Verified exponent $r-k-1$: first strict growth at $r=\lfloor k+1\rfloor+1$ requiring $M\ge r+1$ (so $n_r=M-r\ge 1$ survives $N_0$); constant envelope iff $k\in\mathbb Z$ (order 3 at $k=2$, order 4 at $k=3$); linear growth shifts from order 4 ($k=2$) to order 5 ($k=3$, requiring $M\ge 6$); exponent $4-k>1/2$ for $3<k<7/2$. Spatial density surface power $k+3/2$ ($C^{4,1/2}$ at $k=3$) vs full smooth radial force cap $\min(k+1, 5/2)$ from the moving interior $v=0$ 3D stationary-phase wave ($t^{-3/2}$ density $\to t^{-5/2}$ radial force) cleanly distinguished and properly conditioned on (B), (P), and provisional `\cite{rates}`. |

---

## 3. Independent Blind Python / mpmath Verification & Negative Controls (Phase A)

All three independent verification scripts were authored strictly from `paper/*.tex` during Phase A and executed single-threaded (`python3 -B`, `OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `TMPDIR` inside audit directory):

1. **[blind_check_hardy.py](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_19c_gevrey_k3_gemini_20261219/scripts/blind_check_hardy.py)** ([log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_19c_gevrey_k3_gemini_20261219/logs/blind_check_hardy.log), exit `0`):
   - **50-digit `mpmath` Cauchy transform** $\int_0^1 u^k/(u-z-i0)\,du - H_k(z)$ across $k \in \{1.5, 1.75, 2.0, 2.5, 3.0, 3.25\}$: $\max|\operatorname{Im}| = 0.0$, analytic polynomial-fit residual $\le 2.82\times 10^{-12}$.
   - **Non-integer real-part identity**: error $< 10^{-45}$.
   - **Integer limit** $H_{q+\delta}(z) + z^q/\delta \to H_q(z)$ at $q=2,3$, $z=\pm 0.3$: error $\le 4.11\times 10^{-16}$.
   - **Distributional Fourier transform (3.10) & negative control** across $k \in \{1.5, 2.0, 2.5, 3.0, 3.25\}$: positive-support pairing relative error $1.21\times 10^{-11}$–$2.15\times 10^{-8}$; **negative control** ($\chi \in C_c^\infty(-2,-1)$) ratio $4.82\times 10^{-13}$–$2.69\times 10^{-9}$, confirming exact one-sided support $\mathbf 1_{\xi>0}$.
   - **Corollary 7 nonlinear dispersion** $z = c_\omega u/T + u^2/(P^2 T^2)$ + cubic polynomial at $T=50, 200, 800$: $12.9\times$–$16.0\times$ relative error reduction across $16\times$ increase in $T$.
   - **Corollary 8 regularity loss**: logarithmic $C^{q-1,1}$ blowup at $q=2,3$ ($8.21 \to 54.26$ and $22.63 \to 160.79$ for $h = 10^{-2}\to 10^{-12}$); dyadic $H^{k+1/2}$ pairing verified to $3.91\times 10^{-13}$–$1.59\times 10^{-9}$ across all 5 indices.

2. **[blind_check_lane_emden_and_pulse.py](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_19c_gevrey_k3_gemini_20261219/scripts/blind_check_lane_emden_and_pulse.py)** ([log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_19c_gevrey_k3_gemini_20261219/logs/blind_check_lane_emden_and_pulse.log), exit `0`):
   - **Lane–Emden geometry** for $k \in \{1.5, 2.0, 2.5, 3.0, 3.25\}$: radii $R_* = 6.8968, 9.5358, 14.9715, 31.8365, 66.3871$; $-F''/2 > 0$ strictly decreasing on $[0, R_*^2]$; Antonov ratio $\ge 1.0000$; $X_a, X_b < 0$; $A_0 > 0, B_0 > 0$; Jacobian $|\partial(E,\ell)/\partial(a,b)| = d Q_0 Q_1/2$ verified to $\le 4.62\times 10^{-8}$.
   - **Proposition 1**: subadditivity & squeeze across 15,000 random trials ($s=1.3, 2.0, 3.5$); sharp ratio $L_{mt}/L_t \to m^{1/s}$; pericenter integral (2.9) error drops $2.30\times 10^{-2} \to 1.60\times 10^{-4} \to 2.41\times 10^{-5}$ at $N=100,400,1600$.
   - **Theorem 2 coupling $D=(v_m,v_1)$ & negative control** on $k=3$ Lane–Emden orbit: $m=41 \to 81$ relative error drops $3.98\times 10^{-2} \to 1.01\times 10^{-2}$ (exact $O(m^{-2})$); constant-angular-density **negative control** vanishes to $\le 3.28\times 10^{-10}$.
   - **Proposition 9 rescaling limit** on $k=3$ Lane–Emden ($P=29, 59, 127, 251$): $(u_P, v_*)/P = 0.02248 \to 0.02288$, $\|u_P\|_W^2/P \to 0.02289$, $\|v_*\|_W^2/P \to 0.02291$ vs exact $\pi c/2 = 0.02295$.

3. **[blind_check_cascade.py](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_19c_gevrey_k3_gemini_20261219/scripts/blind_check_cascade.py)** ([log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_19c_gevrey_k3_gemini_20261219/logs/blind_check_cascade.log), exit `0`):
   - **Theorem 2 multi-harmonic pulse-reuse simulation** ($m=5$, $|l|\le 12$, $j=0..4$): exact step ratios `2.2016, 2.2025, 2.2247, 2.2012` vs exact $|\gamma| = 2.2053$; **Corollary 3** incompatibility confirmed ($\log$ gap $-39551.8$ at $j=29$).
   - **Theorem 10 & Corollary 11**: telescoping $C_r(q)$ verified to $< 10^{-13}$; index table & **$M=r$ negative control** ($n_r=0$ killed by $N_0$) verified.
   - **Direct time-domain 3-term vertex (4.5)** (both $\sigma=\pm 1$, harmonics $m_0\pm 2, -m_0$, $M=6$): at $k=2$ ($q=-3$) and $k=3$ ($q=-4$), $T=200 \to 400$ relative error shrinks $6.81\% \to 3.70\%$ ($1.84\times$) and $7.97\% \to 4.45\%$ ($1.79\times$); **negative control** violating narrow support (4.1) triggers a $9.3\%$ parasitic harmonic wave.
   - **3D $v=0$ stationary-phase force cap**: density $L^2$ decay slope `1.4994` (theory `1.5000`) and enclosed-mass force $L^2$ decay slope `2.5093` (theory `2.5000`).

---

## 4. Phase B Unblinded Audit & Isolated Offline Replay

After freezing `blind/` into `hashes/BLIND_FREEZE_SHA256.txt`, all remaining package files (`STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/AUDIT.md`, `verify/INPUTS.sha256`, `verify/reproduce.sh`, `verify/{check,exact,interior,numerical,orbit}.py`, and `verify/{build,exact,interior,numerical,orbit}.log`) were inspected read-only.

### Isolated Replay Execution
The target directory and all 16 read-only predecessor inputs listed in `verify/INPUTS.sha256` were copied into an isolated mirror inside `replay/` preserving exact relative paths (`../../../paper_smooth_rates/main.tex`, `../angle_time/notes/CONTRACT.md`, and sibling Frontier C / `general_k_analytic_stability_v2` packets). Executing `sh verify/reproduce.sh --with-inputs` inside the isolated mirror ([logs/replay.log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_19c_gevrey_k3_gemini_20261219/logs/replay.log)) produced exit code `0`:
- **Closed package hashes & receipt:** `PASS package files 21 receipt evidence 20` (both before and after builds; `milestone.json` confirmed `unfiled: true`, `review.status: pending`).
- **Read-only predecessor pins & contract:** `PASS read-only input hashes 16 and verbatim contract` (exact line 3 match across `STATUS.md`, `HANDOFF.md`, `paper/main.tex`).
- **All 4 package diagnostics & negative controls:** `exact.py` (684 simplex cases + 36 coarea cases + rank-one adjugate), `numerical.py` (Gaussian Hardy across 6 indices + direct Volterra orders 1–5 + secular-factor deletion control), `orbit.py` (Lane–Emden $k=2,2.5,3,3.25$ at two meshes + controls), `interior.py` (exact Chebyshev moments $m=5..49$, enclosed-mass quadrature, half-turn slope, adapted-weight reuse ratio) — all 4 logs matched packaged `verify/*.log` byte-for-byte via `cmp`.
- **Two clean 3-pass `pdflatex` builds:** `PASS zero final TeX warnings, missing characters and bad boxes`, `PASS PDF pages 19 text and grayscale raster`, `PASS labels 50 cited items 5`, `Numbered statements 11 equations 34`.
- **Byte-identical PDF:** `cmp` passed between build 1, build 2, replay `paper/main.pdf`, and read-only target `paper/main.pdf` (`SHA256 bb0310beec41c0805dc4892957c62158839447868ad0ed66085fd76ce1bb6a90`, `PRE_REPLAY_PDF_CMP=0`, `POST_REPLAY_PDF_CMP=0`).
- **Scope / Rung 7 check:** Verbatim `"Rung 7 remains open."` verified in `paper/main.pdf`, `paper/main.tex`, `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md`; Clauses 6 and 7 explicitly marked open; zero overclaiming of global nonlinear damping or autonomous recurrence.

---

## 5. Blind-vs-Unblinded Diff

| Aspect | Blind (Phase A) | Unblinded (Phase B) | Diff / Notes |
|---|---|---|---|
| Verdict on all 11 results | 11/11 **PASS** | 11/11 **PASS** | No change (`0` verdict flips). |
| Defect counts (`F/SG/LRG/FS/ES`) | `0 / 0 / 0 / 0 / 3` | `0 / 0 / 0 / 0 / 3` | No change. |
| Equation numbering check | Verified all 34 labeled equations; in `BLIND_VERDICTS.md` Sec 2 briefly listed `eq:noncollision` as unnumbered (indexing Sec 3 as `(3.4)–(3.11)` instead of `(3.4)–(3.12)`). | `build.log` confirms 34 numbered equations (`16 + 12 + 6`), confirming `eq:noncollision` is `(3.4)` and `STATUS.md`'s citation of `(3.6)–(3.7)` (`eq:B`, `eq:expansion`) is exact. | Minor self-correction in our blind summary's equation-index bookkeeping; no target defect. |
| Critical audit focus points | Independently stressed high-band fixed-$x$ radial derivative, $|\eta|<c_1N^2$, $C^p$ reversed-term induction, $u_+^{k+1/4}$ corner trace error, $a=0$ & $d=0$ endpoints in Lemma 5, 3-insertion $K_b$ expansion, adjoint $b^{-1}$ Jacobian & $m=0$ smoothing. | `verify/AUDIT.md` ("What to audit mathematically") flagged the exact same mathematical risk points. | Full alignment; every risk point was verified independently prior to unblinding. |
| Lane–Emden independent values | `R* = 9.5358, 14.9715, 31.8365, 66.3871`; `Sigma = 0.016570, 4.1724e-3, 4.2693e-4, 4.7056e-5`; `A0/Sigma = 14.67, 24.62, 54.71, 115.2` | `verify/orbit.log`: `radius 9.5358, 14.9715, 31.8365, 66.3871`; `Omega0^2 0.01657, 0.0041724, 0.00042692, 4.699e-05`; `A0/X = 14.7, 24.6, 54.7, 115` | Independent ODE solvers agree to 3–5 significant figures across all four shared indices. |

### Minor Editorial Suggestions (ES, Unchanged from Blind Phase A)
1. **ES-1 (`interior.tex` L69–74, Proposition 1):** Explicitly denote the Gevrey-$s'$ norm $\|e^{\lambda''\langle\zeta\rangle^{1/s'}}\widehat{\cdot}\|_2$ in the statement (currently explicit only in the proof at L211).
2. **ES-2 (`interior.tex` L264, Theorem 2):** Note parenthetically that $d = |\gamma|/2 = O(m^{-2})$ may be $< 1$ for large odd $m$, since $d^j$ is polynomial in $t_j = m^j t_0$ and still contradicts stretched-exponential decay in Corollary 3.
3. **ES-3 (`main.tex` L100 vs `threshold.tex`):** Add one sentence in Section 1 clarifying that $V_j$ is written in whichever regular orbit coordinates ($(x,\ell)$, $(E,\ell)$, $(a,b)$) are active, with $r$ suppressed when viewed in $W$.

---

## 6. UTC Audit Timeline

| UTC Timestamp | Milestone |
|---|---|
| `2026-12-20T05:02:13Z` | `START_AUDIT` / `START_HASHES_PINNED` (22 target files hashed & stat'd) |
| `2026-12-20T05:02:13Z`–`05:22:46Z` | Phase A blind line-by-line audit of `paper/{main,interior,threshold,cascade}.tex` (1,559 lines) |
| `2026-12-20T05:22:46Z`–`05:33:43Z` | Phase A independent blind Python/mpmath runs (`blind_check_hardy.py`, `blind_check_lane_emden_and_pulse.py`, `blind_check_cascade.py` — all exit `0`) |
| `2026-12-20T05:34:37Z` | `PHASE_A_BLIND_FROZEN` (`blind/BLIND_VERDICTS.md` + blind scripts/logs hashed into `hashes/BLIND_FREEZE_SHA256.txt`) |
| `2026-12-20T05:34:44Z` | `PHASE_B_UNBLIND_START` (unblinded read-only inspection of `STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/*`) |
| `2026-12-20T05:35:50Z` | `ISOLATED_REPLAY_SETUP_START` (copied target + 16 read-only inputs into `replay/`) |
| `2026-12-20T05:35:51Z` | `ISOLATED_REPLAY_EXEC_START` (`sh verify/reproduce.sh --with-inputs`) |
| `2026-12-20T05:36:09Z` | `ISOLATED_REPLAY_EXEC_END_RC_0` (exit `0`, byte-identical PDF `cmp=0`) |
| `2026-12-20T05:36:26Z` | `END_HASHES_PINNED` (`START` vs `END` SHA-256 & stat 100% identical, `BLIND_FREEZE_SHA256.txt` verified `OK`) |

---

## 7. Hash & Stat Invariance Confirmation

All 22 files inside `recurrence/frontier_c_inhomogeneous_gevrey_and_k3_damping/` were pinned at START (`hashes/START_SHA256.txt`, `hashes/START_STAT.txt`) and re-pinned at END (`hashes/END_SHA256.txt`, `hashes/END_STAT.txt`) covering SHA-256 digest, mode, byte size, and modification epoch:

- **`START_SHA256.txt` vs `END_SHA256.txt`:** `cmp` exit `0` — **100% IDENTICAL**
  - SHA-256 of both manifests: `ff271220cc75a03dc34acb0bb9beb86bc2b6c714f947f47415696c02018cdc4b`
- **`START_STAT.txt` vs `END_STAT.txt`:** `cmp` exit `0` — **100% IDENTICAL** (zero changes to size, mtime, or permissions on any of the 22 target files)
  - SHA-256 of both manifests: `59251b5ee6a60b87101dc04aa55550f7ee4d12a3a808bb08dafeaade4932ccd0`
- **`BLIND_FREEZE_SHA256.txt` verification:** `shasum -a 256 -c` exit `0` (`OK` on all 7 frozen Phase A artifacts; manifest SHA-256 `6287ab20d4e9c81fbc70c42056ab5667127252c6737682d374cf043c938e6beb`).
- **Isolation confirmation:** Zero `git` commands executed; zero writes to `/tmp`; zero modifications outside `recurrence/independent_audit_frontier_c_19c_gevrey_k3_gemini_20261219/`.
