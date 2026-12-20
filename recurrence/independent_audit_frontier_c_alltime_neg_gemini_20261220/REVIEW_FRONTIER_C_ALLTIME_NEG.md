# Independent Blind Hostile Cross-Model Audit: `frontier_c_alltime_negative_witness`

**Target package:** `recurrence/frontier_c_alltime_negative_witness/` (Frontier C · Shot 10B, *"Nonlinear beat clocks in a compact collisionless star"*, authored by Codex, dated 19 December 2026)  
**Auditor:** Independent third model family (Gemini, deep-reasoning configuration; three read-only blind section-audit subagents + independent lead-auditor verification + fresh blind Python symbolic/numerical verification + isolated replay)  
**Audit directory (sole write target):** `recurrence/independent_audit_frontier_c_alltime_neg_gemini_20261220/`  
**Audit date (UTC):** 2026-12-20 (`17:46:47Z` – `18:43:30Z`)

---

## 1. Executive Verdict & Explicit Severity Counts (Blind & Final)

**FINAL VERDICT: PASS — MATHEMATICALLY SOUND, REPLAY-IDENTICAL, ZERO RUNG 7 OVERCLAIMING.**

All 15 numbered theorems, lemmas, propositions, and corollaries, all 43 labeled equations, and all unnumbered proofs in `paper/main.tex` (1,906 lines, 26 pages) withstand hostile line-by-line verification and independent symbolic/numerical testing. Package integrity, closed inventory, 19 read-only sibling input hashes, deterministic exact/numeric diagnostics and negative controls, clean 3-pass `pdflatex -no-shell-escape` compilation (0 warnings/bad boxes), and byte-identical PDF reproduction via `cmp` all pass in a fully isolated mirror copy. Every claim across `paper/main.tex`, `STATUS.md`, `HANDOFF.md`, `milestone.json`, and `verify/AUDIT.md` accurately marks **Rung 7 as OPEN** with zero overclaiming.

### Explicit F / SG / LRG / FS / ES Counts

| Severity Code | Meaning | Blind Count (Frozen Phase A) | Final Count (Post-Unblind Phase B) | Delta |
|---|---|---:|---:|---:|
| **F** | Fatal error / false core statement / irredeemable proof failure | **0** | **0** | 0 |
| **SG** | Substantive / Serious Gap (missing nontrivial lemma/step) | **0** | **0** | 0 |
| **LRG** | Locally Repairable Gap (genuine local gap needing a patch) | **0** | **0** | 0 |
| **FS** | Framing / Formal Slip (overclaim, scope mismatch, or formal formula slip) | **0** | **0** | 0 |
| **ES** | Editorial / Expository Slip (minor quantifier/continuity precision or compression) | **8** | **8** | 0 |

---

## 2. Isolation & Protocol Compliance

- **Zero git commands executed**; zero shared registries, handoffs, or sibling directories modified.
- **Zero `/tmp` files written**: `TMPDIR` pointed to `independent_audit_frontier_c_alltime_neg_gemini_20261220/tmp` (and `$PWD`/build subdir inside `replay/` during `reproduce.sh`); no shell here-docs were used; all scripts were written via file writes and run with redirected logs.
- **Target & siblings strictly read-only**: Confirmed cryptographically via byte-identical START and END SHA-256 and `lstat` (size, `mtime_ns`, octal mode) manifests across all 15 files in `frontier_c_alltime_negative_witness/`.
- **Strict Phase A blindness**: Only `paper/main.tex` was read during Phase A. `blind/BLIND_VERDICTS.md` and all blind Python scripts/logs were cryptographically frozen into `hashes/BLIND_FREEZE_SHA256.txt` at `2026-12-20T18:41:26Z` *before* reading `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/*`, `PACKAGE.sha256`, or any sibling input. All 11 frozen Phase A files remained byte-identical through audit completion (`shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt` -> all `OK`).

---

## 3. Full Result-by-Result Verification Table

| # | Result (`\label`) | `main.tex` Lines | PDF Page | Blind Verdict | Final Verdict | Findings | Core Verification Summary |
|---|---|---:|---:|---|---|---|---|
| 1 | **Theorem 1** (`main`): Confinement and a shifted clock | 81–113, 1184–1268 | 1, 15–17 | **PASS** | **PASS** | `ES-1`, `ES-5` | Verified `\eqref{speeds}`–`\eqref{horiz}`, rotation sign $R_{-\nu_i\tau}$ in `\eqref{field}` (proved to $C\delta\ep^{11/4}\le C\delta\ep^{5/2}$), $f_{\rm app}$ cancellation $Dq[B_1]=-D\J\RR B_1$, $U_{f_{\rm uncut}}=U_*+\Phi$ (via oddness of $d_0,B_2$ in $v$), $L^2$ bounds on all 4 source terms (crucially $\bn{u_t}_\HH=O(\ep)$ via $\RR d_0=0$), work integral $O(\ep^{3/4}\log^2(2/\delta))=o(1)$, rotation-invariant $\mathcal F$, rigid-fit translation removal ($|b'|\le 4R_K$ and $>4R_K$), and unshifted clock failure at $\tau=jP_0\ll S$. |
| 2 | **Lemma 2** (`strip`): Strips and charts | 185–260 | 3–4 | **PASS** | **PASS** | None | Verified `\eqref{turn}`–`\eqref{advance}`, $B\in C^4$ through $r=R$ for all $1<k<7/2$ ($p=k+3/2\in(5/2,5)$), $-B'''\ge c>0$, chart/inverse polynomial derivative costs, $O(\rho)$ excluded volume, exact $\sqrt d$ Jacobian cancellation in the central wedge, Pohozaev primitive $>0 \implies v_s'>0 \implies H'<0$, and Binet dilation derivative $\pa_\lambda\Delta>0$ continuous up to $b'=1$. |
| — | **Sec 3 Unnumbered**: Coercivity of $\mathfrak b$ & static response | 261–329 | 4 | **PASS** | **PASS** | None | Verified radial Antonov proof ($l_0=rv_r$, $D^2 l_0=-(4\pi\rho_*+U_*'/r)l_0$, smooth $g_1=g/l_0$ across simple turns, $\int w v_r^2\,dv=\rho_*$, ratio $\le 3/4<1$) and $l\ge 2$ proof ($u_0=U_*'$ solves $(S_1-W)u_0=0$, uniform gap $S_l-W\ge\gamma S_l$); verified all $4\pi,8\pi^2$ normalizations in `\eqref{forms}`–`\eqref{Gl}`, `\eqref{budget0}`, and global $C^1$ potential bound for bounded $A$. |
| 3 | **Lemma 3** (`angular`): Angular regularity | 331–374 | 5 | **PASS** | **PASS** | None | Verified $k_l$, pair density $\le C\min(t,t')^2(1+\log^+(1/|t-t'|))$ (slope $\ge |t-t'|/(2R)$), $\|Uk_l\|_2\le C l^{-2}\sqrt{\log(2l)}$, $W(k_l)^{1/2}\le C l^{-3/2}$, $\sup_s\|(H_0)_l\|_{L^2_\sg}\le C l^{-3}\sqrt{\log(2l)}a_l$, and Cauchy–Schwarz convergence for all 3 bounds in `\eqref{tails}` (including $\big(\sum_{l=2}^N l^{-1}\log(2l)\big)^{1/2}\asymp\log(2N)$) for both weighted and unweighted inputs. |
| 4 | **Lemma 4** (`spec`): Spectral separation | 380–465 | 5–6 | **PASS** | **PASS** | None | Verified Gram kernel continuity to circles, $D_l^{-1}-S_l^{-1}=O(r_2)$, limiting $l=2$ matrix (prefactor $1$, off-diag $9.26\times 10^{-4}<10^{-3}$), even $l\ge 4$ bound $(l/2)\cdot 20p_l^2/(2l+1)\le 5/8$ (attained at $l=4$), uniform $O(l^{-2})$ tail, strict positivity $u_1>0$, interior $C^1$ up to edges, $\int u_1^2u_2^2J^{-2}\,d\mu>0$, and radial functional $\ell\in S_2^*$ via $|v(r)|\le r^{-1/2}S_2(v)^{1/2}$ yielding nonzero pairings with both eigenvectors. |
| 5 | **Proposition 5** (`res`): Residual and distributions | 491–556 | 7 | **PASS** | **PASS** | `ES-2` | Verified `\eqref{slow}`, $D_\lambda B_1=LB_1$, $D_\lambda B_2=[B_1,GB_1]$, exact projection $4/7$, $\eta_i=-\kappa\lambda_{3-i}$ (relative speed increase $(\lambda_1-\lambda_2)(1+\kappa\ep^2)$), spectral separation on all 8 $(\Lambda,l)$ channels in `\eqref{cubic}` ($2\lambda_2-\lambda_1>0.77 L_0$), $C^1$ regularity of $B_3$, parity/zero-mean and non-resonance of all 14 Fourier modes in `\eqref{quartic}`, $O(\ep^5)$ residual, and $O(\ep^5|\tau|)$ distribution drift. |
| 6 | **Theorem 6** (`stable`): A quadratic correction to the error | 562–688 | 8–9 | **PASS** | **PASS** | `ES-2`, `ES-3` | Verified $\|\nabla_n H\|_\infty\le C\ep$ via $Gd_0=0$; homological operator $K(\tau)$ in `\eqref{hom}` is real, strictly separated on $1-P_\beta$ ($P_\beta$ opposite order $\mp 2$), $K,K^*:L^2\to L^2(d\mu;H^1(\Sph))$; parity projections remove any parity requirement on $K_1$; matched-line cubic $Y$ and degree-4 primitive $\Phi$ with exact $P_\ep$-periodicity of $\int\Phi(B)\,d\sg$ replacing $\ep^5\tau$ by $C\ep^5$; regularized Gronwall on `\eqref{goodE}` closes $r_e\le C\ep^{11/4}<\ep$. |
| 7 | **Lemma 7** (`block`): Signed block estimate | 756–892 | 10–12 | **PASS** | **PASS** | `ES-4` | Verified launch `\eqref{launch}` ($C^1_c$, exact positive set $\B$, zero mass & first moments), conserved $C_\delta$ `\eqref{cost}` & exterior $L^1$ bound $O(\delta^\beta)$ ($\beta=(k-1)/(k+1)$), `\eqref{block1}` via $N_1,q,v_0$ and coercivity, $j=0$ mode $B_0=[P,\cdot]$ (sign verified), skew pieces $(\lambda B_j+B_j\lambda)/2$, 4D anisotropic dual scaling $N_2\epsilon_1^{-3}$ in `\eqref{comm}`, symmetry of $\mathsf S_j=-\ii\chi_j B_j/(\xi_j w)$ and exact $\xi_j w$ cancellation, and positivity of all exponents at $v_1=\delta^{1/200}$. |
| 8 | **Lemma 8** (`budget`): A budget for the transported test | 894–965 | 12–13 | **PASS** | **PASS** | `ES-4` | Verified smoothed $V_t^\rho$, polarization, exact logarithmic estimate $\|\ind_{J>\rho}J^{-1}\nabla_n C_*\varphi\|_2\le C\sqrt{\log(2/\rho)}\|\varphi\|_\HH$ giving `\eqref{adia}`, $q_1$ clipping ($a_3<1/(2(k+1))$), Chebyshev $L^1$ error $O(\sqrt\xi+\delta\xi^{-k-1}+\delta^\beta)$, `\eqref{budget0}` and square completion proving `\eqref{pairing}`, plus slow standing-wave remark (lines 967–981) under Sec 3's inversion symmetry. |
| 9 | **Lemma 9** (`strain`): Cancellation of first-order strain & block closure | 982–1133 | 13–15 | **PASS** | **PASS** | `ES-5` | Verified `\eqref{smooth}` ($N^2\rho^6\asymp\rho^4$, moving one rotation derivative onto kernel for $C\log(2/\rho)$), global continuous time-1 normal form $\mathrm{Id}+\ep Y_1$ eliminating $\ep X_1$ with no per-block growth ($R_0=C\exp(C\ep^2 S)$), variational bounds `\eqref{test}`, block telescoping & `\eqref{agree}`, and active-edge Lipschitz extension of $\G B_1,\G B_3$ closing `\eqref{smallstrain}`, `\eqref{track}`, and $M_0$ without circularity. |
| 10 | **Lemma 10** (`work`): Two-time Newton bound | 1139–1182 | 15–16 | **PASS** | **PASS** | None | Verified $|w|\le d'$ bound $Cd'$, $|w|>d'$ bound $4k(w)$, $|\ddot w|\le C\Lambda(|w|+d')$ for all $|w|\ge 0$, piece length $\le c/\sqrt\Lambda$, intersection phase volume $Cr^3\min(1,(r'/h')^3)$, dyadic sum $\le C/(d'+h')$, $L^2$ norm $(l'\Lambda)^{1/2}$, and Duhamel restart summing to $C(1+L')A'\Lambda$ (with $\Lambda^{1/4}$ margin). |
| 11 | **Theorem 11** (`sweep`): Swept actions & sharpness | 1269–1499 | 17–20 | **PASS** | **PASS** | `ES-6` | Verified canonical $(\theta,I),(\varphi,j)$ across $j=0$ ($I=I_r+|j|/2$, $I_j=-jT\alpha/(2\pi)$), exact $\mathcal D_h$ and $\mathcal D_h P_h=+\sigma_h w\pa_\tau\mathcal V_h$, order-by-order $b_h+hb_{1,h}$ expansion (every $O(h^2)$ term odd in $\theta$, remainder $O(h^3+h\sigma_h)$), weak identity $\int Q\pa_\tau b=0$, $s_*=\frac{4}{\pi}\sqrt{A/\alpha_0}$, densities $\pi,2\pi$, $s_\tau|_e=-s_e\langle W_\tau\rangle_e$, $\pa_\tau Q|_s=0$, $s_e\to+\infty$ flattening $Q$ on all 3 regions, consequences (1)–(2), launch equatorial/half-turn symmetry, and smooth $O(|y|^{-2})$ outer-matched test profile ($A^2/(8e)$ verified). |
| 12 | **Theorem 12** (`cover`): All-index band overlap | 1500–1627 | 20–21 | **PASS** | **PASS** | `ES-7` | Verified exact ODEs for $H(t)$ and $\log P^2$, exact Bernstein identity (0 difference across all 7 coefficients $(37538,\dots,719)$), $H_c<59/76<7/9$, $H<3-(20/9)t$, slack $\frac{20}{9}t^2$ in $\frac{d\log P^2}{dt}<-10/9$, $P_c/P_*<e^{-5/9}<3/5$, Sturm comparison $\pi\le\Delta<2\pi$, strict branch overlaps for $l=1$, even $l\ge 2$, odd $l\ge 3$, compactness of $\mathcal K_1 q=v\cdot\nabla U_{wq}$ on $L^2(w\,dz)$, and Fredholm essential spectrum invariance under compact perturbation. |
| 13 | **Proposition 13** (`line`): Required nonlinear trace | 1629–1675 | 21–22 | **PASS** | **PASS** | `ES-7` | Verified projection of $\pa_t g'+Dg'=-wD\J U'-\{g',U'\}$ onto $(l,m)$ and $(-1,2)$ at $\xi_{-1,2}=2\alpha J=\omega$ carries factor $-\ii\omega w(E)$, boundary term $O(\|g'\|_\infty/T')\to 0$, radial phase $\exp(\ii(2\varphi_{\rm phys}-\omega t'))\to 1$ a.e., Abel inversion $\int_{U_*(0)}^{b'}(b'-E)^{-1/2}A(E)\,dE=\pi\int_0^{r_+(b')}v(r)\,dr$ with integrable $U_*'(r(u))^{-1}\asymp(u-U_*(0))^{-1/2}$, yielding `\eqref{bracket}` for all even $l\ge 2$. |
| 14 | **Theorem 14** (`visit`): Area obstruction & gradient cost | 1676–1800 | 22–24 | **PASS** | **PASS** | `ES-8` | Verified unique effective-well minimum, global area-preserving $C^1$ diffeomorphism of $(0,\infty)\times\R$ at fixed $j>0$, grid/window constants ($I_0/3, 3I_0/4, I_0/2, 5\eta, 6\eta$), all Jordan-curve cases excluding interior/annular/straddling placement, open measurability condition using fixed $D_N^{\rm low}(j)$, FTC + Chebyshev + H\"older yielding `\eqref{filament}` and $L^{p'}$ gradient blowup. |
| 15 | **Corollary 15** (`clusters`): Two clusters on the launch leaf | 1802–1824 | 24 | **PASS** | **PASS** | None | Verified strong $L^2$ convergence ($d_i\to 0$) from conserved $\|f(t)\|_2=\|f(0)\|_2=\|f_i\|_2$ under both weak $L^2$ convergence and mass-action-law convergence (via compact cutoff approximation of $b_i$). |
| — | **Section 13** (`decision`): The seven checks | 1825–1906 | 25–26 | **PASS** | **PASS** | None | Checks 1–5 accurately match Theorem 1; Checks 6 & 7 explicitly marked **Open**; concludes unambiguously **"Rung 7 remains open."** Zero overclaiming. |

---

## 4. Independent Blind Python Verification Summary (Phase A)

All blind verification scripts were written from scratch against `paper/main.tex` alone, executed single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, `TMPDIR` inside audit dir), and exited with code `0` prior to blind freeze:

1. **`scripts/blind_check_1_polytrope_and_bands.py`** (`logs/blind_check_1.log`):
   - **SymPy Theorem 12 verification:** Exact difference `0` on the 7-coefficient Bernstein identity `(37538, 701577, 637097, 43630, 14102, 108865, 719)`; verified $D_*(t)$ decreases from $137$ to $76$; $B_0(1)=59/76<7/9$; $B_0(t)<3-(20/9)t$ on $(0,1]$; exact algebraic slack $\frac{20}{9}t^2$ in $\frac{d\log P^2}{dt}<-10/9$; $1+\frac{5}{9}+\frac{25}{162}=\frac{277}{162}>\frac{5}{3}$; all $l=1$, even $l\ge 2$, odd $l\ge 3$ branch overlaps (confirming sharp boundary equality $((1+1)\frac{4}{3}-1)\frac{3}{5}=1$, strict for $Q_c<4/3, P_c/P_*<3/5$).
   - **Direct Lane–Emden numerical integration** across $k\in\{1.05, 1.50, 2.00, 2.50, 3.00, 3.40\}$ ($p\in[2.55, 4.90]$): confirmed Pohozaev positivity, $v_s'>0$, $H'<0$, $B'''<0$, radial coercivity ratio $\le 0.75000<1$, positive barrier margin everywhere (tightest `2.69e-07` near $t\downarrow 0$ at $k=1.05$), $H_c\in[0.00006, 0.73593]<59/76$, $P_c/P_*\in[0.00287, 0.45020]<0.6$, and direct Binet quadrature confirming $\pi<\Delta<2\pi$ and $\pa_\lambda\Delta(\lambda,b')>0$.
2. **`scripts/blind_check_2_spectral_ansatz_stability.py`** (`logs/blind_check_2.log`) & **`blind_check_2b_frequency_shift.py`** (`logs/blind_check_2b.log`):
   - **Lemma 4 exact checks:** $20p_2^2/5=1$, $l=2$ off-diagonal $9.264\times 10^{-4}<10^{-3}$, $\max_{\text{even }l\ge 4}(l/2)\cdot 20p_l^2/(2l+1)=0.625=5/8$, $2\lambda_2-\lambda_1>0.77 L_0$.
   - **Proposition 5 full SymPy verification:** Verified $[Q_1,Q_2]$, $D_\lambda B_1=LB_1$, $D_\lambda B_2=[B_1,GB_1]$, exact projection $4/7$, exact 3rd-order decomposition into 4 frequencies & $l\in\{2,4\}$, exact secular cancellation $\eta_1=-\kappa\lambda_2$, 4th-order oddness & zero sphere mean, non-resonance of all 14 Fourier modes in `\eqref{quartic}`, and exact rotation equivariance ($m_\phi+k_1+k_2=0$ for all 14 modes, proving exact $P_\ep$-periodicity of $\int\Phi(B)\,d\sg$).
   - **Direct 2-patch sphere-bracket PDE/ODE simulation** ($\dot A=[A,GA]$ on Gauss–Legendre $\times$ FFT grid over 4 beat periods):
     - Exact prediction: $\eta_1=-\kappa\lambda_2=-0.164571$, $\eta_2=-\kappa\lambda_1=-0.182857$, $\eta_1-\eta_2=+\kappa(\lambda_1-\lambda_2)=+0.018286$.
     - Observed at $\ep=0.04$: $\eta_1=-0.164792$, $\eta_2=-0.181661$, diff $=+0.016869$.
     - Observed at $\ep=0.02$: $\eta_1=-0.164645$, $\eta_2=-0.182570$, diff $=+0.017925$ (errors drop by $\approx 4\times$, confirming clean $O(\ep^2)$ convergence to the exact analytical shifts!).
     - Control run (`include_B2_init=False`): relative shift flips to $-0.504$, independently confirming the preparation dependence stated in Theorem 1 and Proposition 5.
3. **`scripts/blind_check_3_layer_arc_exponents.py`** (`logs/blind_check_3.log`):
   - Exact rational arithmetic verification of every exponent in Lemmas 7, 8, 9, and the Proof of Theorem 1 (all Lemma 7 costs strictly positive powers of $\delta$, tightest $\delta^{1/200}$).
   - Exact SymPy & numerical checks of Theorem 11 ($s_*=\frac{4}{\pi}\sqrt{A/\alpha_0}$, large-$e$ expansion $H-\alpha_0 s^2/2 = A^2/(8e)+O(e^{-3})=O(|y|^{-2})$, $s_\tau|_e=-s_e\langle W_\tau\rangle_e$ in passing to `4.03e-10` and libration to `2.78e-07`, $\mathcal D_h(b_h+hb_{1,h})$ $\theta$-parity), Proposition 13 (Abel kernel $=\pi$), and Theorem 14 (grid/height separation inequalities).

---

## 5. Phase B Unblinded Audit & Isolated Replay Verification

After freezing Phase A at `2026-12-20T18:41:26Z`, all metadata, diagnostics, verification scripts, and manifests were read and replayed in a clean isolated mirror (`replay/`) containing copies of all 15 package files and all 19 read-only sibling inputs from `verify/INPUTS.sha256` at matching relative paths:

| Check | Command / Script | Result |
|---|---|---|
| Read-only sibling inputs pre-check (19 files) | `scripts/setup_isolated_replay.py` (`logs/replay_setup.log`) | **PASS** — all 19 SHA-256 hashes match `verify/INPUTS.sha256` |
| Isolated full replay (`--with-inputs`) | `sh verify/reproduce.sh --with-inputs` (`logs/reproduce_with_inputs.log`) | **PASS** — 14 package hashes + closed inventory, 19 inputs + verbatim contract line 3, pending receipt + 13 evidence hashes, exact & numeric logs reproduced byte-for-byte, 26 pages, clean final TeX log, byte-identical PDF, 15 results, 43 equations, 26 nonblank rendered pages |
| Isolated standalone replay | `sh verify/reproduce.sh` (`logs/reproduce_standalone.log`) | **PASS** — identical pass without external inputs |
| Independent 3-pass `pdflatex` + explicit `cmp -s` | `scripts/verify_replay_extras.py` (`logs/replay_extras.log`) | **PASS** — `0` TeX warning/bad-box/undef-ref matches; `cmp -s` exit `0` vs target `paper/main.pdf` (both SHA-256 `a17665229e1627a66227229c0ae6c891d92488d530ae6af323d500f217101851`) |
| Page & equation anchor audit | `scripts/verify_replay_extras.py` & `main.aux` check | **PASS** — all 16 `#page=N` links across `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md` and all 5 equation numbers `(1.1), (5.2), (6.4), (7.1), (8.6)` match `main.aux` exactly |
| Diagnostics & controls review | Code inspection of `verify/exact.py`, `verify/numeric.py` | **PASS** — pure stdlib Python, genuine negative controls (wrong barrier numerator 58/60, omitted torque/shift/field/primitive, reversed shift, matched zero denominator, missing equal-area grid probe, $H=0.8$, $-1/3$ action tail, rigid bar, decaying envelope), never imported into proofs |
| Zero Rung 7 overclaiming & receipt hygiene | `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/AUDIT.md`, `paper/main.tex` Sec 13 | **PASS** — every document explicitly states **Rung 7 remains open**, `unfiled: true`, `review.status: pending`, `base_revision: 0`, no shared queue or external review claimed |

---

## 6. Minor Findings (`ES-1`–`ES-8`) & Blind-vs-Unblinded Diff

### Minor Editorial / Expository Slips (`ES`, 0 mathematical impact)

1. **`ES-1` (Theorem 1, lines 81–113):** Constants $c, C>0$ in `\eqref{field}`, `\eqref{force}`, and line 111 are not explicitly quantified in the theorem header, and "in this interval" (line 106) refers back to $[0, T_\delta]$ in line 97.
2. **`ES-2` (Proposition 5, lines 487–496; Theorem 6, lines 562–572):** Standalone statements omit explicit boundedness/smallness quantifiers on $\ep$: bounded $\ep$ (e.g. $0<\ep\le 1$) is needed for the $\ep^6, \ep^7$ residual terms in Proposition 5, and sufficiently small $\ep>0$ is needed in Theorem 6 for spectral separation of $L-\ii\om_\beta$, comparability $\mathcal E\asymp r_e^2$, and closing $r_e\le\ep$. (Automatically satisfied in the Theorem 1 application.)
3. **`ES-3` (Theorem 6, lines 567, 616–620):** "piecewise in time" leaves $L^2$-continuity of $Z(\tau)$ across breakpoints implicit (used for global constancy of $\int\Phi(Z)\,d\sg$ and gluing `\eqref{goodE}`); lines 616–620 also leave the exact parity-projection identities $(\dot e_-, K e_+)=(\dot e, K e_+)$ and $(e_-, K\dot e_+)=(K^* e_-, \dot e)$ (which remove any need for parity on $K_1$) implicit.
4. **`ES-4` (Section 7, lines 774–775, 799–803, 866, 967–981):** Minor compressions in Lemma 7 (implicit citation of the already-proved exterior pairing $O(\delta^{2\beta/3})$ at lines 799–803, and implicit $j\leftrightarrow -j$ reality pairing at line 866); the slow standing-wave remark (lines 967–981) does not explicitly remind the reader that Section 3's standing simultaneous-inversion symmetry (line 262) remains in force.
5. **`ES-5` (Sections 7–9, lines 741 vs 985, 1210–1214):** Minor reuse of the symbol $\rho$ (chart-threshold parameter in Sec 7 vs smoothing scale $\rho=\delta^q$ in Sec 8); lines 1210–1214 leave implicit the decomposition $-\nabla U_{\rm err}=F_{g'}-F_{f_{\rm rem}}$ and absorption of the already-proved cutoff force work $C T_\delta \delta (\rho')^{1/3}\le C T_\delta \delta \ep^3$ into $C(1+T_\delta)\delta\ep^{11/4}\log(2/\delta)$.
6. **`ES-6` (Section 10, lines 1281, 1326, 1376):** "$V_h\to V$ locally in $C^1_\tau C_x^3$" is used in the Bochner sense $C^1(\tau; C^3_{\rm loc}(x))$ for $\pa_\tau\pa_\varphi V_h$; "continuously differentiable in $(\varphi,y)$ with continuous derivatives" (line 1326) is slightly redundant; Morse persistence of the single-component libration topology in $I$ near $I_0$ for small $h$ (line 1376) is left slightly implicit.
7. **`ES-7` (Section 11, lines 1588–1589, 1630, 1661):** For odd $l\ge 3$, "the dipole branches complete the cover" compresses the specific overlap $(2Q_c-1)P_c<P_*$ of $(2,-1)$ with $(2,-3)$; Proposition 13 implicitly assumes bounded initial data per member ($\|g'\|_\infty<\infty$) and a compact band $K'$ reaching down to $J=0$ so $J_\omega\in K'$.
8. **`ES-8` (Section 12, lines 1701–1703, 1798):** Positive mass of $P_2$ is implicit via "bound region" (automatic for $P_1$); the fixed-$j$ chain rule $|\pa_r\tilde f|\le |\nabla_x f|+(j/r^2)|\nabla_v f|$ (bounded on regular annuli since $r\ge r_{\min}>0$) is concisely absorbed into "bounded angular chart derivatives".

### Blind-vs-Unblinded Diff

- **Verdict changes (Blind -> Final):** **None (0 changes).** Every result verdict (`15/15 PASS`, `F=0, SG=0, LRG=0, FS=0, ES=8`) remained completely unchanged after unblinding.
- **Comparison with author `verify/AUDIT.md`:**
  - The author audit (`verify/AUDIT.md`) accurately highlights the same core technical load-bearing steps we independently scrutinized (radial coercivity, Gram kernel limit and first-column radial overlap, $4/7$ projection and zero-mean $B_2$, opposite-order exclusion in `\eqref{hom}` and periodic non-accumulation of the cubic height primitive, signed fast-mode identity, continuous coordinate normal form across blocks, two-time Newton work exponent $3/4$, pendulum action blowup, 7-coefficient Bernstein barrier, and equal-area grid probe in Theorem 14).
  - Our blind audit additionally documented the 8 minor `ES` statement-precision/expository notes (`ES-1`–`ES-8`, notably the omitted small-$\ep$/bounded-$\ep$ quantifiers in Proposition 5 / Theorem 6 and implicit $L^2$-continuity across piecewise-in-time breakpoints in Theorem 6) which are not noted in `verify/AUDIT.md`, and independently verified the nonlinear frequency shifts $\eta_1,\eta_2$ via a live 2-patch sphere-bracket PDE/ODE time integration (which `verify/exact.py` and `verify/numeric.py` did not perform).
  - Unblinding revealed **zero** new defects in `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/*`, `PACKAGE.sha256`, or `verify/INPUTS.sha256`.

---

## 7. UTC Audit Timeline

From `hashes/TIMELINE.log` (all timestamps UTC):

| UTC Timestamp | Milestone | Details |
|---|---|---|
| `2026-12-20T17:46:47Z` | `PIN_START` | Hashed & statted all 15 target files into `hashes/START_SHA256.txt` (`7c50798d...`) and `hashes/START_STAT.txt` (`40546796...`) |
| `2026-12-20T17:47Z` – `18:40Z` | `PHASE_A_BLIND` | Strictly blind read of all 1,906 lines of `paper/main.tex` only; 3 read-only blind section-audit subagents (Sec 1–6 completed `18:28:33Z`, Sec 7–9 completed `18:32:45Z`, Sec 10–13 completed `18:38:18Z`); 3 fresh single-threaded blind Python verification suites all passed (exit 0) |
| `2026-12-20T18:41:26Z` | `BLIND_FREEZE` | Froze `blind/BLIND_VERDICTS.md` (`89c2cdb3...`) + 10 blind scripts/logs into `hashes/BLIND_FREEZE_SHA256.txt` (`08bf0cf4...`) |
| `2026-12-20T18:41Z` – `18:42Z` | `PHASE_B_UNBLIND` | Read `STATUS.md`, `HANDOFF.md`, `milestone.json`, `verify/*`, `PACKAGE.sha256`, `verify/INPUTS.sha256` |
| `2026-12-20T18:42:28Z` | `ISOLATED_REPLAY_STAGED` | Copied 15 package files + 19 verified read-only sibling inputs into isolated `replay/` |
| `2026-12-20T18:42Z` – `18:43:04Z` | `REPLAY_EXTRAS_VERIFIED` | Ran `sh verify/reproduce.sh --with-inputs`, standalone `sh verify/reproduce.sh`, and independent 3-pass `pdflatex` + `cmp -s` (`cmp=0`, `warnings=0`, PDF SHA-256 `a1766522...`, all 16 `#page=N` and 5 eq anchors verified) |
| `2026-12-20T18:43:30Z` | `PIN_END` | Hashed & statted all 15 target files into `hashes/END_SHA256.txt` & `hashes/END_STAT.txt`; verified `cmp -s` byte-identical to START and all 11 frozen Phase A files `OK` |

---

## 8. Hash & Stat Invariance Proof

- `hashes/START_SHA256.txt` SHA-256: `7c50798dcfba212101467217882e91b032f2ed8fa6e3ac6a44492beae7e7adf0`
- `hashes/END_SHA256.txt`   SHA-256: `7c50798dcfba212101467217882e91b032f2ed8fa6e3ac6a44492beae7e7adf0` (**IDENTICAL**, `cmp -s` exit `0`)
- `hashes/START_STAT.txt`   SHA-256: `4054679632bc26a8adf9a4bdd934834facf9a5011ed42366df9c4703bd62f9e8`
- `hashes/END_STAT.txt`     SHA-256: `4054679632bc26a8adf9a4bdd934834facf9a5011ed42366df9c4703bd62f9e8` (**IDENTICAL**, `cmp -s` exit `0`)
- `hashes/BLIND_FREEZE_SHA256.txt` SHA-256: `08bf0cf40a3a613c6970d6893f41cde75fce794f00ea89a922dee485133db468` (all 11 frozen Phase A files verified `OK` at audit end)

### Complete 15-File Target Invariance Table (`frontier_c_alltime_negative_witness/`)

| File | Bytes | Mode | `mtime` (UTC) | SHA-256 (START = END) | Match |
|---|---:|---|---|---|---|
| `HANDOFF.md` | 4,932 | `0o644` | `2026-12-19T18:56:19.242078Z` | `d47a52aecd7b346dcecad8c05f337e35f3da4b1919130c0696f0c3f57599d4ab` | IDENTICAL |
| `PACKAGE.sha256` | 1,150 | `0o644` | `2026-12-19T18:58:51.321444Z` | `bb231f9d9e657a01539407db406fe222794dfb5153be5292e97fadde4a226927` | IDENTICAL |
| `STATUS.md` | 6,598 | `0o644` | `2026-12-19T18:55:46.575455Z` | `2ac6495bd4a6f59abf4ede806b9e7d5398dd2b0a5e029ceb4abe789cff0fe721` | IDENTICAL |
| `milestone.json` | 5,662 | `0o644` | `2026-12-19T18:58:51.320072Z` | `0782bba6e32da64225cbde0b4fc56d2ca78d779bc7624a4848b9fc8e3360984c` | IDENTICAL |
| `paper/main.pdf` | 510,364 | `0o644` | `2026-12-19T18:54:41.043349Z` | `a17665229e1627a66227229c0ae6c891d92488d530ae6af323d500f217101851` | IDENTICAL |
| `paper/main.tex` | 95,301 | `0o644` | `2026-12-19T18:53:23.998177Z` | `4cd51d70d6a85fab1e96603c6245d4091101209e52c059c1d0297f9f4a14aaae` | IDENTICAL |
| `verify/AUDIT.md` | 10,795 | `0o644` | `2026-12-19T18:58:51.265032Z` | `11fd820cbbdf9396114be68d21700e0ec49beb3f08170cc6fc115623b482c68c` | IDENTICAL |
| `verify/INPUTS.sha256` | 2,084 | `0o644` | `2026-12-19T18:53:42.141051Z` | `063a1041f4cc99501b8737b3ae1e4bd2949c975800fe046d4e4e95961c866920` | IDENTICAL |
| `verify/build.sh` | 938 | `0o644` | `2026-12-19T18:48:59.879011Z` | `b1055a6cb29e14ead63c90ca5d5f16683159e81b86ffea68472494da327bced2` | IDENTICAL |
| `verify/exact.log` | 817 | `0o644` | `2026-12-19T18:56:36.528136Z` | `2c9081c2f456a250a6c373c118f8975610450d92a589aed6a127963df806bff7` | IDENTICAL |
| `verify/exact.py` | 7,788 | `0o644` | `2026-12-19T18:56:36.417613Z` | `0471ee082671285dc977e58a02bf3fd43d0e79f39de90b876fc594b8551411d6` | IDENTICAL |
| `verify/numeric.log` | 1,707 | `0o644` | `2026-12-19T18:54:41.034389Z` | `e14aa78e00e53220ec492fbfa6c1594f0e196776c73e44a6d716027cba7f2b40` | IDENTICAL |
| `verify/numeric.py` | 4,533 | `0o644` | `2026-12-19T18:51:28.320679Z` | `f7258ff275b34451d9fce2d1fc7264b053b2f25f30b67d70195c13454d297beb` | IDENTICAL |
| `verify/replay.py` | 6,583 | `0o644` | `2026-12-19T18:54:49.397865Z` | `fde82b3531e77e3082de6ffaac1e47cbfd141675e5a5c77e7e7ad7bb2f83394a` | IDENTICAL |
| `verify/reproduce.sh` | 456 | `0o644` | `2026-12-19T18:54:40.626667Z` | `b3430d608321043e7029fc9333826693c96ee2a6507a26274c378d96d2e7edb8` | IDENTICAL |
