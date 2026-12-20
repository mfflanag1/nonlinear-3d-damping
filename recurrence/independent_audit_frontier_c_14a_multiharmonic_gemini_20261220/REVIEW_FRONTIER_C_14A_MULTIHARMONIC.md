# Independent Strict Blind Hostile Cross-Model Audit — Frontier C · 14A

- **Target Package:** `recurrence/frontier_c_gap_mode_multiharmonic_closure/` (*Resonant layers of a stellar gap mode: A countable matching problem and tests on the autonomous flow*, Frontier C / 14A, Analytic Draft, 19 December 2026; produced by Codex).
- **Auditor (3rd Independent Model Family):** Gemini Neon (XHigh), operating under strict blind-first isolation with 4 parallel read-only hostile subagents, 4 independent single-threaded blind Python verification scripts, and an isolated offline replay environment.
- **Audit Workspace:** `recurrence/independent_audit_frontier_c_14a_multiharmonic_gemini_20261220/`
- **Isolation Compliance:** Zero git commands executed; zero `/tmp` writes (`TMPDIR` pinned inside audit workspace); zero edits to target or any sibling directory; zero edits to any shared registry or handoff.

---

## 1. Executive Verdict & Explicit Severity Counts (Blind & Final)

**Overall Verdict:** **CONDITIONAL PASS (MATHEMATICALLY SOUND & BYTE-REPRODUCIBLE)** — All 20 numbered results (Theorems 1, 2, 4, 7, 8, 12, 16, 19, 20; Lemmas 3, 9, 10, 13, 18; Propositions 5, 6, 17; Corollaries 11, 14, 15) and Section 9 pass adversarial line-by-line audit, conditional on the explicitly declared provisional external drafts (`\cite{cross,out,eleven,thirteen,angle,levels}`). Zero fatal errors, zero serious gaps, zero framing/scope slips, and **zero Rung 7 overclaiming** (every decision file and manuscript explicitly marks **Rung 7 OPEN**). Isolated replay (`sh verify/reproduce.sh --with-inputs`) passes 100% with closed hashes (28 package entries, 27 receipt hashes, 26 external inputs), exact diagnostic log reproduction (4,243 + 105 paired checks and rejected controls), 0 final TeX warnings across 3 passes, 44 rendered pages, 102 unique labels, and a **byte-identical PDF** verified via `cmp`.

### Severity Rubric
- **F (Fatal):** False theorem, counterexample, or mathematically broken proof with no viable repair.
- **SG (Serious Gap):** Substantive mathematical gap, missing major lemma, or unjustified non-trivial leap.
- **LRG (Locally Repairable Gap):** Genuine minor internal omission, compressed justification, or local scope mismatch inside a proof that is mathematically true and cleanly closed in 1–3 sentences without altering the proof structure.
- **FS (Framing / Scope / Formal Statement Slip):** Statement-vs-proof mismatch, sign/factor/hypothesis error in a statement, or overclaim (including any Rung 7 overclaim). *(Explicitly declared provisional external inputs from `\cite{cross,out,eleven,thirteen,angle,levels}` are tracked in the Provisional External Dependency Ledger rather than counted as framing slips.)*
- **ES (Editorial / Stylistic):** Minor wording imprecision, local notation reuse, or missing internal cross-references.

### Explicit Blind vs. Final Issue Counts

| Category | Phase A (Blind, Frozen `15:43:21Z`) | Phase B (Final, Unblinded) | Delta (Final − Blind) |
|---|---:|---:|---:|
| **F** (Fatal) | **0** | **0** | `0` |
| **SG** (Serious Gap) | **0** | **0** | `0` |
| **LRG** (Locally Repairable Gap) | **4** | **4** | `0` |
| **FS** (Framing / Scope / Formal Slip) | **0** | **0** | `0` |
| **ES** (Editorial / Stylistic) | **7** | **7** | `0` |

---

## 2. Full Result-by-Result Audit Table (All 20 Numbered Results + Section 9)

| # | Result & Label | File & Lines | Blind Verdict | Final Verdict | Findings | Independent Verification Summary |
|---:|---|---|---|---|---|---|
| 1 | **Theorem 1** (`twist`, Uniform twist $-\partial_E\Omega(E,J)|_J \ge c > 0$) | `paper/twist.tex:7-149` | PASS *(cond. `\cite{cross}`)* | **PASS** *(cond. `\cite{cross}`)* | `LRG-1`, `ES-7` | SymPy verified `8zh0`, `(16z/Q)(zh0'+4h0)`, `\phi''(\xi)`, `S_1` ODE & `z_0` limit, `z'''(0)`, `circsign` poly; high-precision Lane–Emden ODE at $k=1, 1+10^{-4}$ verified shape min $>0$, rational bounds ($B<1/2$, diff $<7$), and $-\partial_E\Omega>0$ at $l/l_c=0,0.1,0.5,0.9$ incl. vacuum enlargement. |
| 2 | **Theorem 2** (`cutclock`, Cutoff monotonicity $\partial_{J^2}\Omega(E_0,J) > 0$) | `paper/twist.tex:163-245` | PASS *(cond. `\cite{cross}`)* | **PASS** *(cond. `\cite{cross}`)* | `ES-1`, `ES-7` | SymPy verified `BF(A,B)`, `\dot A,\dot B`, Pohozaev, `\dot b`, `F_B>0`, `F(A,3-3A/5)`, `F(A,0)`, `A^3\partial_A(F/A^2)`, `(Z_0/c^{5/3})'`, `G(z_0)`, `G(R^2)`. ODE verified all 4 table rows, $G(z_0)=2.059<2.2<2.28<2.589=G(R^2)$, and strict cutoff monotonicity on $[0,l_c]$. Phase B verified table error bounds ($15t/10^5$, $2/10^5$) verbatim against `\cite[Lemma 2]{cross}`. |
| 3 | **Lemma 3** (`uniform`, Uniform outer response $K_p, A_p^\dagger, Q_p$) | `paper/match.tex:38-108` | PASS *(cond. `\cite{cross}`)* | **PASS** *(cond. `\cite{cross}`)* | `ES-3` | Re-derived $J_j$ sine bounds ($\|J_j\|\le C|j|^{-1}a^{-1/4}$, $|J_j G_R|\le C|j|^{-1}a^{-1/2}$), $F_j(x)$ H\"older modulus $\beta=\min(k-1,1/32)$, Cauchy bound $Cj^{-2}\log(2+|j|)$, trace-class norm $\to 0$, Fredholm inversion, and $G_R$ supremum bound. |
| 4 | **Theorem 4** (`closure`, Analytic matching & generation of all overtones) | `paper/match.tex:177-386` | PASS *(cond. `\cite{thirteen}`)* | **PASS** *(cond. `\cite{thirteen}`)* | `ES-2` | Verified cylinder scaling & signs, \eqref{path}, $P$-power cancellation ($P^{1-L-(L-1)+2(L-1)}=1$), time-weight bound $e^{2L-D'}$, majorant \eqref{tree}, and \eqref{leadingM}. Independent RK4 characteristic cylinder PDE with Richardson $\delta\to 0$ confirms magnitude, sign $(-1)^{n+1}$, phase $2\pi i$, and $C_n$ for $n=1,2,3$ (`ratios = 0.99999, 1.00007, 0.99740`), plus path $(-1,2)$ (`ratio = 1.0428`), plus exact $C_3$ simplex formula (`1/43008`). |
| 5 | **Proposition 5** (`closedcoeff`, Exact $C_n = \binom{2n}{n-1}/(2^{n+1}(2n+2)!)$) | `paper/coefficients.tex:1-87` | PASS *(unconditional)* | **PASS** *(unconditional)* | None | Direct exact symbolic simplex integration for $n=1,2,3,4$ matches `1/96, 1/1440, 1/43008, 1/2073600` (`diagnostics/exact.py` confirms $n=1..10$). SymPy verified $S(x), T(x), L_1$, $\det[\min(x_i,x_j)]=\prod(x_i-x_{i-1})$ ($q=1..5$), $D(x)$, $F(z)$, and $[z^N]F$ ($N=2..10$). Nystr\"om operator determinant check at $a=0.25$ gives `1.066668` vs `1.066667`. |
| 6 | **Proposition 6** (`train`, Work of the whole train) | `paper/steady.tex:12-60` | PASS | **PASS** | `LRG-2` | Verified uniform kinetic cost $C\sum P B_P^{3/2}$, work identity \eqref{work} numerically on cylinder PDE (`rel err = 9.75e-4`), and exact algebraic cancellation of all $p\ne 2$ rows via \eqref{realrows}. |
| 7 | **Theorem 7** (`steady`, Stationary cylinders with adjusted passing) | `paper/steady.tex:72-190` | PASS *(cond. `\cite{thirteen}`)* | **PASS** *(cond. `\cite{thirteen}`)* | `LRG-3` | Explicit $C_c^\infty((3,5))$ bump realization verified \eqref{passing}--\eqref{abel} (`direct_int == L*B_1(U/L)` to $10^{-11}$, exact slope $\pi\alpha U$, flat trapped core), $\|\cdot\|_\diamond$ weight bound $e^p p^4/\prod(e^{p_i}p_i^4)\le l^4 P^{-4(l-1)}$, nonvanishing of $q_{2,1}$, and $\sum P^{-5}<\infty$ cost. |
| 8 | **Theorem 8** (`alternative`, Persistence on arbitrary log intervals) | `paper/orbit.tex:62-73, 195-461` | PASS *(cond. `\cite{cross,out,eleven,thirteen,angle,levels}`)* | **PASS** *(cond.)* | `ES-7` | Verified \eqref{compact}, weights $\beta_\tau=\gamma/\tau$ ($\beta_{\pm\Omega_{\rm r}}=1$), $\zeta_j$ solvability at $|\tau_j|=\lambda$, uniform coercivity \eqref{equiv}, Hilbert--Schmidt compact averaging, and exact cancellation \eqref{weights} (verified numerically on random Hermitian operators to `6.8e-16` and non-cancelling formula to `8.9e-16`). |
| 9 | **Lemma 9** (`regtest`, Tests for individual eigenfrequencies) | `paper/orbit.tex:77-191` | PASS *(cond. `\cite{cross}`)* | **PASS** *(cond. `\cite{cross}`)* | `ES-4` | Re-derived $H^2_{\rm loc}\hookrightarrow C^{0,1/2}$ to $L^\infty$ density to $V\in C^{1,1}$ bootstrap, center $|z|^{-1}$ gradient, circular cutoff isolation inside $E\le E_0$, and transverse surface subtraction giving \eqref{ptest}. |
| 10 | **Lemma 10** (`cusp`, Cancellation at radial threshold $n\Omega_{\rm r}, n\ge 2$) | `paper/cusp.tex:10-175` | PASS *(cond. `\cite{cross}`)* | **PASS** *(cond. `\cite{cross}`)* | `ES-7` | SymPy verified $F''(s) = \frac{2\pi\beta}{3+2\beta}D_\beta a_* s^{\beta-1}$; numerical quadrature confirmed $+D_\beta r^{2\beta}$ central density asymptotics and $a^{1/2-\beta}$ detection limit on lower harmonic $j=n-1$; ODE verified $\Omega_{\rm r}^2 = 0.10026 < 71/500$; apocenter evenness in $J$ gives $|V_n|\le C_u(E_0-E+J^2)$ and bounded $(p_u)_n$. |
| 11 | **Corollary 11** (`orbitgap`, Fitted force gap on log intervals) | `paper/orbit.tex:463-507` | PASS *(cond. `\cite{eleven,thirteen,angle}`)* | **PASS** *(cond.)* | None | Verified $\ell(f_1)=1$, \eqref{z}, spherical rotation invariance, Poisson center-moment translation bound + $L^2$ Hessian, and diagonal choice over integer $C_0$. |
| 12 | **Theorem 12** (`power`, Autonomous force train through $c\varepsilon^{-6/5}$) | `paper/power.tex` + `abel.tex`, `moments.tex` | PASS *(cond. `\cite{cross,out,eleven,thirteen,angle,levels}`)* | **PASS** *(cond.)* | `ES-7` | SymPy verified all 10 exponent balances ($\gamma\le 1/5$, $b=(1-3\gamma)/2$, $\rho=1-\gamma$, $H=\varepsilon^{-2\gamma}$, $d=Y^{2/3}$, $2(1+\gamma)/3-3\gamma \ge \gamma$, $d_*\le\varepsilon^{1+\gamma}$). Audited material Abel replacement \eqref{abelnew}, \eqref{powmean}--\eqref{powmeanphase}, \eqref{freepower}--\eqref{projectfield}, `moments.tex` ($J^2$ cutoff at $d=1/H$, $C^\alpha$ slice numerators, $\tau=\pm\Omega_{\rm r}$), \eqref{Qpower}, window sum, and endpoint square error. |
| 13 | **Lemma 13** (`rate:inverse`, Isolated inverse failures & simple pole bound) | `paper/rate.tex:12-193` | PASS *(cond. `\cite{cross,levels}`)* | **PASS** *(cond. `\cite{cross,levels}`)* | None | Verified Hardy $L^2(w)$ integrability at $\Omega_{\rm r}$, center, intermediate, and transverse cutoff crossing ($dl/da>0$ up to $a_c$); $D_j(x)$ H\"older continuity ($x_*\ne\Omega_{\rm r}$ and $x_*=\Omega_{\rm r}$ incl. $j=1$); Schur complement with $(G(\tau)V,W)_X = \tau^{-1}[u,v]_* > 0$. |
| 14 | **Corollary 14** (`obs`, Carrier & sideband resolution on $c\varepsilon^{-6/5}$) | `paper/observable.tex:6-32` | PASS *(cond. Thm 12)* | **PASS** *(cond. Thm 12)* | None | Verified explicit cosine integration and $2\varepsilon\|h\|_X/(|L||\Delta|) = O(\varepsilon^{6/5})$ for $|L|\ge c_1 c\varepsilon^{-6/5}$, $|\Delta|\ge c_2\varepsilon$. |
| 15 | **Corollary 15** (`smoothlaunch`, Smooth $C_c^\infty$ launches for finite train) | `paper/observable.tex:41-89` | PASS *(cond. Thm 12, `\cite{angle}`)* | **PASS** *(cond.)* | `ES-5` | Verified 6D radial smooth probability convolution (mass, spherical symmetry, connected positivity, $C^1$ convergence for $k>1$), double Gronwall buffer argument on finite $T_\varepsilon$, and uniform rigid-fit transfer. |
| 16 | **Theorem 16** (`bounce`, Bounce-scale envelope & $2\Gamma + O(\sqrt{\varepsilon T})$ loss) | `paper/bounce.tex:7-149` | PASS *(cond. Thm 12, `\cite{thirteen}`)* | **PASS** *(cond.)* | None | Verified \eqref{bounceupper} ($H_0=c_0'/\varepsilon$), full uniformity of `abel`/`power`/`moments` along sequences $\gamma_n\downarrow 0, \varepsilon_n^{\gamma_n}\to 0$ giving \eqref{envelope}, $R_t(y)$ bounds (`|R_t|<=t`, `|d_y R_t|<=t^2/2`, `(d_t+iy)R_t=i`), material $\mathcal D^{\rm f}_t$, Gronwall + relative coercivity, and exact $2\Gamma = 2\lambda G(h)/N$ factor. Phase B verified `[13, Lemma 6]` verbatim. |
| 17 | **Proposition 17** (`bre:graph`, Return maps at Lipschitz launch) | `paper/breather.tex:24-106` | PASS | **PASS** | `ES-6` | Verified global Lipschitz level graphs (no null-$J$ exception), disintegration invariant measure, bi-Lipschitz circle conjugacy, continuous rotation number, topological-disk obstruction, and secant cost \eqref{bre:secants}. |
| 18 | **Lemma 18** (`bre:return`, Rational return test) | `paper/breather.tex:108-174` | PASS *(cond. Thm 1, `\cite{thirteen}`)* | **PASS** *(cond.)* | `LRG-4` | Verified exact moving Hamiltonian \eqref{bre:V} signs and expansion $R_t+\frac12\varepsilon^2\{H_t,G_t\}+O_{C^1}(\varepsilon\alpha)$, twist root over $P=2\pi n/\nu$, slope-$m/n$ line error $O_{n,m}(\alpha^2)$, and \eqref{bre:all}. |
| 19 | **Theorem 19** (`bre:no`, Periodic exclusion for $O_{C^2}(\varepsilon^2)$ field remainder) | `paper/breather.tex:176-318` | PASS *(cond. Thm 1, `\cite{cross,out,thirteen}`)* | **PASS** *(cond.)* | `LRG-4` (inh.) | Verified density of tests constant near circular resonant radius, outgoing-crossing chart down to $J=0$, \eqref{bre:Fourier}, parallel/perpendicular split & low/high-$j$ IBP giving \eqref{bre:bound}, DCT + $M\to\infty$, and symbolic 2D IBP identity $\frac12\int f_0\{\{\overline\psi,S\},S\} = -\int C\overline\psi$. |
| 20 | **Theorem 20** (`bre:force`, First-order force test with $W^{1,\infty}$ launch rate) | `paper/breather.tex:319-675` | PASS *(cond. Thm 1, `\cite{cross,out,thirteen}`)* | **PASS** *(cond.)* | `ES-3`, `ES-6` | Verified exterior monopole $\alpha=o(\varepsilon)$, $|\nu-\omega|\le C\varepsilon$, apocenter $x$-Lipschitz/$C^2$ bounds, exact removable pole of complementary regularized inverse kernel (SymPy), near-circle $(z,J)$ IBP with $Y_1=O(z)$ & $\partial_z\delta|_{z=0}=0$, $C^{1,\beta}$ PV shift, $W^{2,1}$ return to physical variables, and elimination identity $(c,v)_X+(b_*,r)_Y=G(h)$ (random-matrix check). Phase B verified `[13, Lemma 5]` dyadic $C^{1,\beta}$ mechanism verbatim. |
| — | **Section 9** (Consequences, time-scale table & Campaign Contract) | `paper/main.tex:129-243` | PASS | **PASS** | None | Exact quantitative agreement with Theorems 1–20; zero Rung 7 overclaiming; Contract line 3 matches `../angle_time/notes/CONTRACT.md` verbatim. |

---

## 3. Detailed Finding Log (LRG & ES; 0 F, 0 SG, 0 FS)

### Locally Repairable Gaps (`LRG = 4`, unchanged Blind $\to$ Final)
1. **`LRG-1` (`paper/twist.tex:16, 59, 110, 127` — Theorem 1):** Asserts \eqref{shape} "including the surface by the vacuum formula" and extends $-\partial_E\Omega|_J \ge c > 0$ to a small enlargement by continuity without noting explicitly that $p = k + 3/2 > 5/2 \implies \rho = Y_+^p \in C^{2,p-2}$ across $z = R^2$ ($\rho''(R^2^-) = 0$), so $h_0 \in C^{1,p-2}$ has no jump in $h_0'$ at $z = R^2$ and $V \in C^{4,p-2}$ gives $C^1$ continuity of $\mathcal T_E$ across $E=E_0$. *Repair: 1 sentence.*
2. **`LRG-2` (`paper/steady.tex:42-48` — Proposition 6):** Passing $\delta\downarrow 0$ in \eqref{work} with a single Gaussian cutoff $e^{-\delta^2 y^2}$ makes the rescaled width $\eta = P\delta/s$ depend on $P$ (whereas `match.tex:274-277` used a common rescaled width), and leaves the convergent summed boundary term $O(\delta\sum_P P^3 B_P^{5/2}) \to 0$ implicit. *Repair: 2 sentences noting that symmetrization in $(v_1,\dots,v_L)$ already holds at fixed $(p,j)$ before summing over $p$, giving an $\eta$-independent bound per $(p,j)$.*
3. **`LRG-3` (`paper/steady.tex:82-89` — Theorem 7):** Calls $c$ "The real datum $c$" and performs the construction over real orbital coefficients without stating why $c, b_*$ are real; the 1-line velocity-reversal symmetry justification appears only later in `paper/breather.tex:656`. *Repair: 1 sentence citing/moving the velocity-reversal argument.*
4. **`LRG-4` (`paper/breather.tex:153-174, 259-263` — Lemma 18 $\to$ Theorem 19):** Lemma 18's proof refers to "the larger annulus" from Subsection 1 (fixed $J>0$), while Theorem 19 applies \eqref{bre:all} uniformly down to $J=0$ in the outgoing-crossing chart. Mathematically valid down to $J=0$ (verified via outgoing-crossing chart and spherical symmetry $(x,v)\mapsto(-x,-v)$). *Repair: 2 sentences noting uniformity down to $J=0$ in Lemma 18.*

### Editorial / Stylistic Notes (`ES = 7`, unchanged Blind $\to$ Final)
1. **`ES-1` (`paper/twist.tex:220`):** "The first two bounds" refers to the $Y$ column across all four table rows (clearer as "The $Y$ bounds").
2. **`ES-2` (`paper/match.tex:256-258`):** Prose on $P$-power cancellation omits mentioning $P^{-L}$ from $\prod_{i=1}^L m_i$ (though \eqref{major} is exact).
3. **`ES-3` (`paper/match.tex:15`; `paper/breather.tex:454, 513, 608`):** Uses $\Omega_b < 0$ at fixed $a$ and $\frac{d}{da}\Omega(a,a)<0$ without local back-citations to `\cite[Sections 3 and 6]{cross}` (explicitly cited in `cusp.tex:129`, `orbit.tex:120`).
4. **`ES-4` (`paper/orbit.tex:189`):** "Shrink the collar so no uncovered poles occur" compresses why the exterior branch of $\Omega=\Omega_{\rm r}$ in $\{E>E_0, J^2>0\}$ remains inside $\{\chi=1\}$.
5. **`ES-5` (`paper/observable.tex:86`):** "using the cutoff regularity discussed below" is an informal forward pointer to `paper/breather.tex:99-105` / `paper/main.tex:233` ($f_0\in C^1$).
6. **`ES-6` (`paper/breather.tex:33, 453, 473`):** Minor phrasing polish (smaller vs. larger annulus in disk condition; "fixed fraction of a period" means $s\in[0,1]$; Cartesian $C^1$ regularity of $\mathcal T(x,v)$).
7. **`ES-7` (Global):** Local symbol reuse ($Y, b, \gamma, c, D, F, K$) across sections; always locally re-declared and unambiguous.

---

## 4. Blind-vs-Unblinded Diff

- **Zero count changes (`0 F, 0 SG, 4 LRG, 0 FS, 7 ES` both blind and final).**
- **Provisional external cross-check (Phase B read-only):**
  - Spot-checking `../frontier_c_fgr_and_crossing_v2/paper/main.tex` (Release 45, `\cite{cross}`) confirmed verbatim agreement with `paper/twist.tex` for the rational polynomials $N, D_0$, $R<\sqrt{29}$, error bounds $|y-Y|\le 5\epsilon t = 15t/10^5$ and $|q-Q|\le 2\epsilon/3 = 2/10^5 = 1/50000$, $\Omega_b < 0$, and $\max_{E=E_0}\Omega^2 < 71/500$.
  - Spot-checking `../frontier_c_resonant_layer_trapping_vs_fgr/paper/wave.tex` (Shot 13A, `\cite{thirteen}`) confirmed verbatim agreement for Lemma 5 (`velslice`: $W \in C^1$ via dyadic Lipschitz gradient + geometric supremum decay $O(h^{2\alpha/5})$, cited in 14A Theorem 20) and Lemma 6 (`wavebounds`: Abel & finite-time waves $b_{\rm a}, b_{\rm f}$ and $\frac12\langle wb, Lb\rangle = \varepsilon^4 t(2\lambda G(h)+o(1))$, cited in 14A `abel.tex` and `bounce.tex`).
- **Diagnostic coverage comparison:**
  - The package's `diagnostics/exact.py` checks 4,243 rational identities + 4,243 rejected controls (including $C_n$ through $n=10$, Horner table verification, scalar outgoing adjoint test, cusp curvature, Abel gain, exponent balances, and $R_t$ power series), and `diagnostics/numerical.py` checks 105 numerical tests + 105 controls (including $(-1,2)$ Gaussian mixed variation, Lane–Emden $\mathcal T_E = -2\mathcal B_l$ reciprocity, cusp beta limit, and material endpoint/retarded pole differentiation).
  - Our blind Phase A Python scripts independently added: (i) full SymPy derivations of every algebraic/ODE identity in `twist.tex`, `coefficients.tex`, `cusp.tex`, and `breather.tex`; (ii) direct nonlinear RK4 characteristic PDE evolution of \eqref{cyl} verifying $M_{2n,n}$ magnitude, sign $(-1)^{n+1}$, phase $2\pi i$, and $C_n$ for $n=1,2,3$ plus Proposition 6 work identity; (iii) Nystr\"om operator Fredholm determinant check for Proposition 5; (iv) explicit $C_c^\infty((3,5))$ stationary passing ansatz verification for Theorem 7; and (v) random-matrix verification of Theorem 8's compact averaging cancellation \eqref{weights} and Theorem 20's elimination identity.
- **Metadata & Rung 7 audit:** `STATUS.md`, `HANDOFF.md`, `milestone.json` (`unfiled: true`, `base_revision: 0`, `review.status: "pending"`), and `verify/AUDIT.md` accurately mirror the manuscript's scope, explicitly state **Rung 7 OPEN**, and carry zero overclaiming.

---

## 5. Isolated Replay & Build Verification (Phase B)

Executed in an isolated copy `<audit_dir>/replay/frontier_c_gap_mode_multiharmonic_closure/` with all 26 read-only sibling inputs mirrored at exact relative paths (`../angle_time/...`, `../frontier_c_...`, `../pure_star_nonlinear_fgr_damping/...`), single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`), `TMPDIR` inside `<audit_dir>/tmp`:

- **Command:** `sh verify/reproduce.sh --with-inputs` (exit code `0`, duration 12 s; full output in `logs/isolated_replay.log`).
- **Closed Hashes:** `28 package entries, 27 receipt hashes, 26 inputs verified` (pre- and post-build inventory checks both PASS; Contract line 3 verified verbatim in `STATUS.md` and `HANDOFF.md`).
- **Diagnostics & Controls:**
  - `PASS 14A exact: 4243 comparisons and 4243 rejected controls` (byte-identical to `diagnostics/exact.log`).
  - `PASS 14A numerical: 105 comparisons and 105 rejected controls` (byte-identical to `diagnostics/numerical.log`).
- **TeX Builds & PDF Byte Identity:**
  - `pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026)`, 3 passes per build, **0 final TeX warnings**, **44 pages rendered** (all non-blank grayscale verified), **102 unique labels**, no `??`.
  - Two fresh serial builds inside `reproduce.sh` matched `paper/main.pdf` and `verify/build.log` byte-for-byte.
  - Additional standalone 3-pass `pdflatex -no-shell-escape` build in `replay/pdf_cmp_check/` confirmed `standalone_3pass_tex_warnings=0` and `cmp -l` exit code `0` (byte-identical) directly against the untouched original target `paper/main.pdf`:
    - `rebuilt_pdf_sha256 = cfaeda7fcc121484d122e20e61f2281909498c1887735534272b456384326529`
    - `orig_pdf_sha256    = cfaeda7fcc121484d122e20e61f2281909498c1887735534272b456384326529`

---

## 6. UTC Timeline

| UTC Timestamp | Event |
|---|---|
| `2026-12-20T15:15:51Z` | **START pin:** Pinned SHA-256 and `stat` (size, mtime_ns, mode, kind) of all 29 files in target into `hashes/START_SHA256.txt` and `hashes/START_STAT.txt` (`tex_only` output mode to preserve strict Phase A blindness). |
| `2026-12-20T15:16Z–15:31Z` | **Phase A (Blind):** Read all 15 `paper/*.tex` files (3,597 lines) directly; spawned 4 parallel read-only hostile audit subagents (Orbital Geometry, Multiharmonic Closure, Autonomous Orbit, Breather Exclusions); wrote & ran 4 independent single-threaded blind Python symbolic/numerical verification scripts (`blind/check_*.py`) — all PASS. |
| `2026-12-20T15:32:04Z` | Subagent B (Multiharmonic Closure: `match.tex`, `coefficients.tex`, `steady.tex`) completed blind audit (0 F, 0 SG). |
| `2026-12-20T15:35:06Z` | Subagent A (Orbital Geometry: `twist.tex`) completed blind audit (0 F, 0 SG). |
| `2026-12-20T15:36:21Z` | Subagent C (Autonomous Orbit: `orbit.tex`–`bounce.tex` & Sec. 9) completed blind audit (0 F, 0 SG). |
| `2026-12-20T15:41:46Z` | Subagent D (Breather Exclusions: `breather.tex`) completed blind audit (0 F, 0 SG). |
| `2026-12-20T15:43:21Z` | **BLIND FREEZE:** Wrote `blind/BLIND_VERDICTS.md` and pinned SHA-256 of blind verdict + all blind scripts/logs into `hashes/BLIND_FREEZE_SHA256.txt` (`BLIND_VERDICTS.md` SHA-256 `857a1a5b81833dabab2dd7afa3afa83efcd6ca9342f4829ec4a2fe735511d167`). |
| `2026-12-20T15:43:30Z` | **Phase B (Unblinded):** Opened `STATUS.md`, `HANDOFF.md`, `milestone.json`, `PACKAGE.sha256`, `verify/AUDIT.md`, `verify/INPUTS.sha256`, `verify/reproduce.sh`, `verify/replay.py`, `verify/build.log`, `diagnostics/*`, and spot-checked read-only sibling drafts (`cross`, `thirteen`). |
| `2026-12-20T15:44:09Z` | Started isolated replay (`scripts/run_isolated_replay.py`): copied 29 target files + 26 verified sibling inputs into `replay/`, ran `sh verify/reproduce.sh --with-inputs` + standalone 3-pass `pdflatex` + `cmp`. |
| `2026-12-20T15:44:21Z` | Isolated replay + PDF `cmp` completed: **100% PASS** (exit 0, 0 TeX warnings, byte-identical PDF). |
| `2026-12-20T15:44:51Z` | **END pin & invariance proof:** Pinned `hashes/END_SHA256.txt` & `hashes/END_STAT.txt`; verified `cmp START_SHA256 END_SHA256 == 0`, `cmp START_STAT END_STAT == 0`, and all 9 entries in `hashes/BLIND_FREEZE_SHA256.txt` `OK`. |

---

## 7. Hash & Stat Invariance Proof

Target directory: `/Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_gap_mode_multiharmonic_closure`

| Artifact | START (`2026-12-20T15:15:51Z`) | END (`2026-12-20T15:44:51Z`) | `cmp` Status |
|---|---|---|---|
| Target file count | `29` | `29` | **IDENTICAL** |
| `*_SHA256.txt` SHA-256 | `b9ecdf00663dbf787160809539b475ef27a531d752fb6258d77a8865da357f63` | `b9ecdf00663dbf787160809539b475ef27a531d752fb6258d77a8865da357f63` | **`cmp` exit 0** |
| `*_STAT.txt` SHA-256 | `041755b8292a982342dd069a034bcfdde042efdc976a8f34e8e5a354e83ba8eb` | `041755b8292a982342dd069a034bcfdde042efdc976a8f34e8e5a354e83ba8eb` | **`cmp` exit 0** |
| `BLIND_FREEZE_SHA256.txt` (9 files) | Frozen `2026-12-20T15:43:21Z` | Verified `2026-12-20T15:44:51Z` (`9/9 OK`) | **UNMODIFIED** |

Every single file in the target package maintained identical SHA-256 digest, byte size, nanosecond mtime, and permission mode from START to END. Full logs and manifests are preserved under `hashes/`, `blind/`, `logs/`, `scripts/`, and `replay/` inside this audit directory.
