# Independent Hostile Cross-Model Audit — Frontier C · `15B`

**Target Packet:** `recurrence/frontier_c_gap_mode_damping_scale_closure/`
(*A stellar gap mode on the bounce scale: Inverting material levels in the resonant strips*, Frontier C · `15B`, 19 December 2026, Codex draft)
**Audit Directory:** `recurrence/independent_audit_frontier_c_15b_damping_scale_gemini_20261220/`
**Auditor:** Independent 3rd-family cross-model hostile audit (Gemini 3 / Neon XHigh, assisted by two strictly blind read-only subagents partitioning Sections 1–6 and Sections 7–9)
**Audit Protocol:** Strict two-phase blind-then-unblinded hostile audit with cryptographic hash/stat pinning, fresh single-threaded blind symbolic & PDE/ODE verification, and fully isolated offline replay (`sh verify/reproduce.sh --with-inputs`)

---

## 1. Executive Verdict & Severity Counts

**FINAL AUDIT VERDICT: PASS (SOUND CONDITIONAL ON DECLARED PROVISIONAL INPUTS; ZERO FATAL ERRORS; ZERO SERIOUS GAPS; ZERO RUNG 7 OVERCLAIMING; BYTE-IDENTICAL ISOLATED REPLAY).**

All **15 numbered results** (4 Theorems, 6 Lemmas, 1 Proposition, 4 Corollaries) and **41 numbered equations** across `paper/main.tex` (1,424 lines), `paper/slices.tex` (268 lines), `paper/power.tex` (637 lines), and `paper/material.tex` (186 lines) survived line-by-line adversarial verification. Every sign, factor of $2$ and $\pi$, inner-product/conjugation convention, exact rational path integral ($1/96$, $1/48$, $1/720$, $1/6720$, $67/17920$, $247/14336$, $1/64512$, $1/645120$, $41/645120$), two-channel double-cancellation angle ($\cos(4\phi) = -8/201$), exponent balance, logarithmic power ($\log^{-17}$), and Rung 7 scope disclaimer was independently verified from scratch.

| Severity Category | Definition | Phase A (Blind) | Phase B (Final) | Delta (Blind → Final) |
|---|---|---:|---:|---|
| **F** (Fatal) | False theorem or unrepairable proof breakdown | **0** | **0** | `0` |
| **SG** (Serious Gap) | Missing load-bearing step requiring nontrivial new proof | **0** | **0** | `0` |
| **LRG** (Local/Repairable Gap) | Compressed/implicit step holding mathematically, fixable locally in 1–3 sentences | **4** | **3** | `-1` (LRG-4 resolved upstream in 14A; LRG-1 narrowed) |
| **FS** (Framing/Scope) | Provisional dependency disclosure, asymptotic quantifier precision, or phrasing | **3** | **3** | `0` (FS-1 confirmed upstream; zero Rung 7 overclaiming) |
| **ES** (Editorial/Style) | Unused auxiliary lemma, notational compression, conservative bound, clarity polish | **8** | **9** | `+1` (LRG-4 downgraded to ES-9) |

**Suitability as upstream input to `16B v2` and `17B v2`:** Confirmed sound **subject to** the explicitly declared provisional upstream dependencies (Releases 45/50, 11B, 13A, 14A, and `angle_time` Theorem 7) and the explicitly stated conditional hypotheses (outgoing compatibility \eqref{sign} throughout; no discrete edge or small integrated occupation in Theorem 13; no radial threshold point frequency $n\Sigma$ in Theorem 15). Note that Corollary 4 (`\ref{slice:dual}`, Adjoint trace tests, plus its trailing "Modulus for adjoint tests" paragraph in `paper/slices.tex` L217–268) is unused within `15B` itself, yet was audited line-by-line and confirmed mathematically valid (relevant if cited downstream).

---

## 2. Full Result-by-Result Verification Table (All 15 Numbered Results + Key Unnumbered Blocks)

| # | Statement & Label | Source & Compiled Page | Blind Verdict | Final Verdict | Independent Verification Summary & Key Subtle Mechanisms |
|---:|---|---|---|---|---|
| 1 | **Theorem 1** (`\ref{main}`, Physical work & resonant trace) | `main.tex` L217–246, p. 3 (proved Sec. 3–6) | **VALID** (LRG-1, LRG-2, FS-1, FS-3) | **VALID** (LRG-1 narrowed, LRG-2, FS-1, FS-3) | Exponents `A_* = eps^{15/8}`, `L = eps^{-2/5}`, flux `eps^{11/4}`, (6.2) `83/40` & `43/20`, trace error `3/40`, kernel removal `91/40`, work error `27/8` all verified exact. `p=1` carrier secular shift hides in `R` and projects out via `N_1^\perp`; `p=0` has `N_0=0` by Antonov coercivity. |
| 2 | **Lemma 2** (`\ref{slice}`, Uniform slice estimates) | `slices.tex` L9–184, p. 4 | **VALID** (LRG-3, LRG-4, ES-2) | **VALID** (LRG-3, ES-2, ES-9) | Turn derivatives `a_y, b_y` verified on Lane–Emden `k=1+10^{-4}` to `~1e-10`; `D(a,b')-D(a,b)` H\"older modulus, essential `a_c` cancellation `(b-a) <= b_s(a)-a ~ x_s'(a)`, and 3/5–2/5 radial gradient ball-averaging interpolation verified exact. |
| 3 | **Lemma 3** (`\ref{slice:edge}`, Displaced edge) | `slices.tex` L186–215, p. 6 | **VALID** (FS-3) | **VALID** (FS-3) | Minkowski `\int D_\eps^2 dx \lesssim \eps^3`; pointwise `|E-E_0|^{k-2} D_\eps^2` verified on both sides `E < E_0` and `E > E_0` (using `k-2 > -1` for `k \in (1, 1+10^{-4}]`) and also for `\sup_{v\in[0,b]}`. |
| 4 | **Corollary 4** (`\ref{slice:dual}`, Adjoint trace tests) + Modulus para. | `slices.tex` L217–268, p. 6 | **VALID (UNUSED)** (LRG-4, ES-1) | **VALID (UNUSED)** (ES-1, ES-9) | `L^2` spatial density for `T_p^*\eta`, `r^{-1/2}` radial gradient, `b^{-1/4}` orbit-average projection gradient, and zero-slack `h b^{-3/4}\cdot b^{-1/4} = h/b \le h/L` modulus verified exact. Never cited anywhere in `15B` TeX. |
| 5 | **Lemma 5** (`\ref{estgraph}`, Uniform graphs) | `main.tex` L294–347, p. 7 | **VALID** (LRG-3) | **VALID** (LRG-3) | Inverse graph PDE (3.2) verified analytically and numerically; energy identity divides by `y+y_0` canceling `\nu_r` uniformly across `\nu_r = 0`; `1/(1+|y|)`, `c_r s^2`, and `1/(1+y^2)` bounds verified. |
| 6 | **Lemma 6** (`\ref{eval}`, Evaluation and transport) | `main.tex` L416–469, p. 9 | **VALID** (LRG-3) | **VALID** (LRG-3) | Exact `-\nu_r v_r` cancellation in `d_r`, tangent-line `C^{1,1}` extension of `\Omega(h',J)` below circular minimum, product separation (3.5), covariance `D v_r = J_0\Omega(v_r)_\psi`, and global Lipschitz residual (3.8) verified. |
| — | *Section 4* (Poisson error (4.1)–(4.3)) | `main.tex` L471–595, p. 10 | **VALID** | **VALID** | Pullback current divergence `\eps^3 L_\eps`, causal limit `R_\tau(u) \to (u-i0)^{-1}` with `\alpha = 15/16`, zero angular mean of `\int n_r dy`, and exact sign `-\pi^{-1} T_p^* M_p` verified. |
| 7 | **Lemma 7** (`\ref{coerc}`, Coercivity) + Sec. 5 Gronwall (5.4) | `main.tex` L620–738, p. 11 | **VALID** | **VALID** | Convex duality with `k>1` (`O_\phi(a_*^{k-1})\to 0`), equimeasurability zero-mean weak limit, and relative-energy derivative (`{V_R,V_R}=0`, `{J,V_R}=0`, no `\mathfrak e'(0)` needed) verified exact; `A_*=\eps^{15/8}` sits strictly in `(\eps^{31/16}L_\eps, \eps^{3/2})`. |
| 8 | **Corollary 8** (`\ref{strip}`, Resolved strip distribution) | `main.tex` L900–930, p. 14 | **VALID** | **VALID** | Measure rescaling `\eps^{-3/2}\cdot\eps^{15/8} = \eps^{3/8}`, phase-shift cancellation `J_0(\vartheta+x_r t)-P\omega t = J_0\vartheta`, and exterior union volume `\sum_P O(P)\delta(1+P)^{-3} = O(\delta)` verified. |
| 9 | **Corollary 9** (`\ref{bend}`, First departure from linear radiation) | `main.tex` L932–982, p. 15 | **VALID** (FS-2, ES-4) | **VALID** (FS-2, ES-4) | Exact `1/96` integral, `M_2^{(4)} = +i\pi s^4\nu^2|r_*|^2 r_*/48`, unitary `\mathcal S = 1+2iQ`, `\mathcal S\overline{r_*} = r_*`, and `-\lambda D_5 s^5/(120N)` verified symbolically and via direct PDE solver. |
| 10 | **Proposition 10** (`\ref{ninth}`, Ninth-order test) + 2-channel ex. | `main.tex` L1009–1099, p. 15–16 | **VALID** (ES-3) | **VALID** (ES-3) | Re-derived general `l`-step path formula from PDE (1.4); verified `a_1` (`-i/48`), `a_2` (`+i/720` via `(-1,1,1,1)` integral `-1/1440`), `A_-=1/6720`, `A_+=67/17920`, `B'=247/14336`, all 10 `l=5` paths (`C'=41/645120`), `-4\lambda D_9 s^9/(9N)`, and `\cos(4\phi)=-8/201` via both exact rational algebra and direct Fourier-`\xi` PDE integration. |
| 11 | **Theorem 11** (`\ref{phase}`, Carrier shift) | `main.tex` L1141–1281, p. 17 | **VALID** (FS-1) | **VALID** (FS-1) | Cubic `V_t^b` expansion (`4\pi/3`, `+1`, `+1/3`), `1/2`-H\"older orbit mean, averaged moments (7.3), and direct algebraic proof of `2\operatorname{Re}a(s) = -\mathcal H(s)/N` (`\operatorname{Im}m_2(s;d) = -\|q_2\|^2 + \pi^{-1}\operatorname{Im}(M_2,q_2)`, `\operatorname{Im}D_3 = \operatorname{Im}m_0(d_-) = 0` by time-reversal symmetry) verified exact. |
| 12 | **Corollary 12** (`\ref{smooth}`, Smooth realizations) | `main.tex` L1283–1316, p. 19 | **VALID** (FS-1) | **VALID** (FS-1) | 6D radial convolution preserves mass, zero first moments, `SO(3)` symmetry, connected positivity; `\eps`-dependent Gronwall on finite horizons valid with no infinite-time shadowing claimed. |
| 13 | **Theorem 13** (`\ref{power}`, A test beyond the first power) | `power.tex` L39–391, p. 19–25 | **VALID** (FS-1, FS-3, ES-5, ES-6, ES-7) | **VALID** (FS-1, FS-3, ES-5, ES-6, ES-7) | No-edge-at-`\omega`, Abel comparison `H_0^{-1}=\eps^{1-\gamma}`, radial adjoint weights (8.4), rate (8.5) (`\gamma \le 3/11`), modified threshold cutoff (`\sqrt{1+\log H}` gradient), cancellation `\beta_\tau\tau - \beta_\sigma\sigma = 0`, and effective horizon `c\eps^{-9/7}\log^{-4}(2/\eps)` (`\eps^{15/14}\log^{-6}`, `\eps^{15/7}\log^{-12}`) verified exact. |
| 14 | **Lemma 14** (`\ref{pw:material}`, Split at small angular momentum) | `material.tex` L10–186, p. 22 | **VALID** | **VALID** | High-freq current divergence, small-`l` integral `\delta^{1/2}\log^2(2/\delta)` via `l\asymp ab`, clamped material weak identity (no `x(q,J)` differentiation), free/time and new-bracket bounds (valid with `\mu`-dependent dual tests `W_\mu` without illegal `\sup`/`L^2_\mu` swap), and `\eps^{2/7}\log^{-17}` balance verified exact. |
| 15 | **Theorem 15** (`\ref{pw:nonedge}`, Away from radial thresholds) | `power.tex` L395–637, p. 26–29 | **VALID** (FS-1, FS-3, ES-6, ES-8) | **VALID** (FS-1, FS-3, ES-6, ES-8) | `O(h_+^2)` transverse surface bound (8.6), `|\xi|<\eps^{0.1}` bound `\eps^{0.05}d_*^2` in (8.7), `H=\eps^{-1/2}` continuum control (8.8), exterior overshoot `h_+\lesssim\eps^{0.03}` (1D Hessian interp `\sup|rW'|`, `r<r_0=\eps^{0.08}` visit integral, quadratic bootstrap `T_0 d_* = c\eps^{-0.0025}`), `O(d^{-3})` Lipschitz approximants of `\{p_j, V_k\}` (including central-pole excision forcing `|\xi|\gtrsim d^{1/2}`), skew-adjoint `M_0`, and all 9 final summation exponents strictly `> 1.21` (`1.219`, `1.216`, etc.) verified exact. |
| — | *Section 9* (Fold ODE, comparison table, Rung 7) | `main.tex` L1319–1424, p. 29–30 | **VALID** (FS-1) | **VALID** (FS-1) | Fold ODE `a'' = -\nu U_{\psi\psi} a` and first zero `\pi/(2\sqrt{\nu U_{\psi\psi}})` verified numerically; all 4 table rows exact; verbatim Campaign Contract line 3 verified; **Rung 7 explicitly left OPEN** with zero overclaiming. |

---

## 3. Blind-vs-Unblinded Diff (Phase A Frozen vs. Phase B Final)

Phase A verdicts were cryptographically frozen at `2026-12-20T17:31:32Z` (`blind/BLIND_VERDICTS.md`, SHA-256 `d4d6d59f251f38a3effa9dfd3b7a424a2728938acab697bfdb8244f2e5c54a46`) prior to listing or reading any non-TeX file. Unblinding produced the following exact diff:

1. **LRG-4 (`slices.tex` L170–177) — RESOLVED UPSTREAM (LRG → ES-9):**
   - *Blind (Phase A):* Flagged that Lemma 2's dyadic-annulus gradient bound for $W_p$ (and Corollary 4) invokes 14A's $C^\beta$ slice-operator estimate for $F_j$ on symmetric annuli around $x_* = p\omega/j$ arbitrarily close to $\min\Omega, \max\Omega$, requiring 14A's estimate to include zero extension across the occupied clock endpoints.
   - *Unblinded (Phase B):* Inspecting the isolated mirror of `14A/paper/match.tex` (L88–90, Lemma `uniform`) confirmed that 14A **already proves** the uniform $C^\beta$ slice-operator estimate *with zero extension* across both the cutoff ($w$ vanishing) and circular ($b - a$ factor) endpoints ($\beta = \min(k-1, 1/32)$). Thus no mathematical gap exists; adding "(with zero extension)" in `slices.tex` L171 is purely editorial (**ES-9**).
2. **LRG-1 (`main.tex` L797–809) — NARROWED IN PHASE B (Remains LRG-1):**
   - *Blind (Phase A):* Flagged both (a) forward ordering of $\mathcal F_t = O(\eps^3)$ in $p=0$ sliding averages before "Endpoint work" (L847–898), and (b) the omitted coercivity bridge $\mathcal D_0 = \int\eta(Z) \lesssim \mathcal F_t$ in the "Equivalently..." equimeasurability sketch.
   - *Unblinded (Phase B):* Inspecting `14A/paper/bounce.tex` (L7–15, Theorem 16) confirmed that 14A Theorem 16 already proves $\sup_{0\le t\le C/\eps} \mathcal F_t \le C'\eps^3$ (not merely $\|Z\|_2 = O(\eps^{3/2})$), resolving part (a) once cited. Part (b) (stating $\int\eta(Z) \lesssim \mathcal F_t$ or $\int\eta(Z) \lesssim \mathcal F_t + \|Z\|_2^2 = O(\eps^3)$ in the "Equivalently..." sentence) remains a minor local repairable gap.
3. **LRG-2 (`main.tex` L125 vs L826–830) and LRG-3 (`main.tex` L298–299, L371–375; `slices.tex` L34–37) — UNCHANGED:**
   - LRG-2 (global $X$ norm of the $O_{C^1}(\eps^3)$ remainder in \eqref{frame} via compact support and zero mass / Newton's shell theorem) and LRG-3 (strict geometric separation $a_c < R_*^2$ keeping double turns strictly inside the real-analytic interior $r < R_*$ so $\nu_r \in C^1_\xi$ and extended $\Omega(h',J)$ has quadratic Taylor remainder across $E = E_0$ for $1 < k \le 1 + 10^{-4}$) remain valid minor local repairable gaps in `15B`'s self-contained exposition.
4. **FS-1 (`angle_time` Theorem 7 citation) — CONFIRMED UPSTREAM (Remains FS-1):**
   - Inspecting the isolated mirror of `angle_time/paper/main.tex` (L914–936, Theorem `long`) confirmed exact alignment with `15B` (`power.tex` L89–92): $H_{\rm w} = \eps^{-4/7}$, $T_{\rm b} = \eps^{-9/7}\Lambda^{-4}$, little-oh drift on $o(T_{\rm b})$, and common compact box through $c T_{\rm b}$. Provisional upstream status remains honestly disclosed across `main.tex`, `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md`, and `milestone.json`.
5. **Metadata, Cross-References, & Rung 7 Discipline — 100% CONSISTENT:**
   - Every theorem number, equation number, and `#page=N` anchor in `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md`, and `milestone.json` was checked against the freshly compiled `main.aux` and matched 100% (noting only that `HANDOFF.md` L35 cites `(8.7)` `\eqref{pw:ode}` rather than `(8.6)` `\eqref{pw:ptest}` for the exterior residual, which is acceptable since `(8.7)` explicitly carries the $\int_{E>E_0} h_+^2 Z$ term).
   - `milestone.json` has `"unfiled": true`, `"review": {"status": "pending"}`, and exact 16-file SHA-256 evidence matching `PACKAGE.sha256` (17 files minus `milestone.json`).
   - **Zero Rung 7 overclaiming** anywhere in the packet.

---

## 4. Independent Blind Verification & Isolated Replay Summary

### 4.1 Fresh Single-Threaded Blind Scripts (Phase A)
Executed with `OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`, and `TMPDIR` inside the audit directory:
- **[blind_check_1_algebra_exponents.py](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_15b_damping_scale_gemini_20261220/scripts/blind_check_1_algebra_exponents.py)** ([log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_15b_damping_scale_gemini_20261220/logs/blind_check_1.log)): Exact `sympy.Rational` / `fractions.Fraction` re-derivation of the general $l$-step path formula from PDE (1.4), Corollary 9 (`1/96`, `1/48`, `1/120`), overtone `a_2` (`-1/1440` → `+i/720`), Proposition 10 (`A_-=1/6720`, `A_+=67/17920`, `B'=247/14336`, all 10 `l=5` permutations totaling `-41/645120`, `-4\lambda D_9/(9N)`), two-channel cancellation (`\cos(4\phi) = -8/201`), and every exponent inequality in Theorems 1, 13, 15, Lemma 14, and Section 9. **100% PASS.**
- **[blind_check_2_numerical_pde_and_star.py](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_15b_damping_scale_gemini_20261220/scripts/blind_check_2_numerical_pde_and_star.py)** ([log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_15b_damping_scale_gemini_20261220/logs/blind_check_2.log)):
  - Goes **beyond** the packet's own `verify/numerical.py` by solving the **full nonlinear cylinder PDE (1.4)** directly in Fourier-$\xi$ space via exact integer-shift Strang splitting + Richardson extrapolation (without assuming any path formula): at $s = 0.15$, confirms `M_1` ($s^4+s^8$) to relative error `1.05e-10`, `M_2` ($s^6$, `1/720`) to `9.67e-6`, generic $\phi=\pi/6$ work coefficient `-7.16919e-5` vs `-7.16921e-5`, and simultaneous $s^5 + s^9$ cancellation (`5.46e-12`) at $\cos(4\phi) = -8/201$.
  - Solves the **Lane–Emden polytrope** for $k = 1 + 10^{-4}$ ($n = 2.5001$, $R_* = 5.355519$), verifying Lemma 2's $a_y, b_y$ formulas to `~1e-10`, strict concavity $\min P''(q) = 0.007208 > 0$, and $l/(ab) \in [0.0145, 0.3276]$.
  - Confirms fold ODE `a'' = -\nu U_{\psi\psi} a` (`\partial_{\psi_0}\psi(s_{\rm fold}) = -2.22e-10`) and pre-fold invariant `Y = y - \nu u` (`< 1e-13`).
  - Audits all 63 `\label`s and 53 referenced labels across `paper/*.tex` (0 undefined refs; flagged unused `slice:dual`). **100% PASS.**
- **[blind_check_3_line_index.py](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_15b_damping_scale_gemini_20261220/scripts/blind_check_3_line_index.py)** ([log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_15b_damping_scale_gemini_20261220/logs/blind_check_3.log)): Exact TeX line indexing of all 15 numbered statements and sections.

### 4.2 Isolated Offline Replay (Phase B)
Target packet (18 files) + the exact 44 read-only sibling inputs in `verify/INPUTS.sha256` were copied into `replay/` mirroring relative paths (`scripts/stage_replay.py`), and `sh verify/reproduce.sh --with-inputs` was executed inside `replay/frontier_c_gap_mode_damping_scale_closure/` ([logs/isolated_replay.log](file:///Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_frontier_c_15b_damping_scale_gemini_20261220/logs/isolated_replay.log)):
- **Closed package inventory & receipt:** `PASS package files 17 receipt evidence 16` (both pre- and post-build).
- **Read-only sibling inputs & verbatim contract:** `PASS read-only input hashes 44 and verbatim contract`.
- **Packet diagnostics & failing controls:**
  - `verify/exact.py`: `PASS exact 47 pairs, all controls rejected` (byte-identical to `verify/exact.log`).
  - `verify/numerical.py`: `PASS numerical 31 pairs, all controls rejected` (byte-identical to `verify/numerical.log`).
- **Dual 3-pass deterministic pdfLaTeX builds:**
  - `PASS zero final TeX warnings, missing characters and bad boxes`
  - `PASS PDF pages 30 text and grayscale raster`
  - `PASS labels 63 cited items 6`, `Numbered statements 15 equations 41` (4 theorems, 6 lemmas, 1 proposition, 4 corollaries)
  - `PASS fresh build first, PDF byte comparison` & `PASS fresh build second, PDF byte comparison`
  - Direct independent `cmp` of freshly rebuilt PDF against the read-only target `paper/main.pdf`: **exit 0 (byte-identical)**, SHA-256 `f2d74148b0cb973875c922b4a4cc7ed878267bfeb657311ca23a0ac98cc10852`.
  - `PASS serial offline replay`.

---

## 5. UTC Audit Timeline

| Milestone | UTC Timestamp | Evidence File |
|---|---|---|
| Audit start & START hash/stat pin | `2026-12-20T16:47:31Z` | `logs/UTC_START.txt`, `hashes/START_SHA256.txt`, `hashes/START_STAT.txt` |
| Phase A Blind Freeze (`BLIND_VERDICTS.md` + blind scripts/logs hashed) | `2026-12-20T17:31:32Z` | `logs/UTC_BLIND_FREEZE.txt`, `hashes/BLIND_FREEZE_SHA256.txt` |
| Phase B Unblind start (non-TeX metadata/verify inspection) | `2026-12-20T17:31:39Z` | `logs/UTC_UNBLIND.txt` |
| Isolated replay start (`stage_replay.py` + `sh verify/reproduce.sh --with-inputs`) | `2026-12-20T17:32:20Z` | `logs/UTC_REPLAY_START.txt`, `logs/isolated_replay.log` |
| Isolated replay completion | `2026-12-20T17:32:25Z` | `logs/UTC_REPLAY_END.txt` |
| END hash/stat pin & invariance proof | `2026-12-20T17:33:14Z` | `logs/UTC_END_HASH.txt`, `hashes/END_SHA256.txt`, `hashes/END_STAT.txt` |

---

## 6. Strict Isolation & Hash/Stat Invariance Proof

- **Zero git commands** were executed at any point.
- **Zero `/tmp` files** were written (`TMPDIR` pointed inside `.../tmp/` for all commands, `verify/reproduce.sh` used its own `.replay.XXXXXXXX` inside `replay/`, and zero shell here-docs were used).
- **Zero writes** occurred outside `recurrence/independent_audit_frontier_c_15b_damping_scale_gemini_20261220/`; no shared registry, handoff, target file, or sibling file was modified.
- **Blind-freeze integrity:** `shasum -a 256 -c hashes/BLIND_FREEZE_SHA256.txt` passed 7/7 files (`blind/BLIND_VERDICTS.md` hash `d4d6d59f251f38a3effa9dfd3b7a424a2728938acab697bfdb8244f2e5c54a46` intact).
- **Target invariance proof (`cmp` exit 0 on both SHA-256 and `stat` mode/size/mtime across all 18 files):**

```text
PASS: START_SHA256 == END_SHA256 (18/18 files identical)
PASS: START_STAT == END_STAT (18/18 files mode/size/mtime identical)
```

| Target File (18/18 Invariant) | SHA-256 (START == END) |
|---|---|
| `./HANDOFF.md` | `039af5cfd5949e5ca36f9a7df1f18ff9fc90df02cae0359e5b8e93374ec0906a` |
| `./PACKAGE.sha256` | `3d460be91f739220e9b996ff8c8e55aab4e5aaa85a88bf3ac3e043ac3ff8f1ad` |
| `./STATUS.md` | `8ee43b7b6577c7f69fdb5962965c710161568cec45dca3d792605a9cfa4bff64` |
| `./milestone.json` | `39bf8be75c7936ed5bb934080011e9c8010ded228989042b3cbac5d299454f50` |
| `./paper/main.pdf` | `f2d74148b0cb973875c922b4a4cc7ed878267bfeb657311ca23a0ac98cc10852` |
| `./paper/main.tex` | `0aec09dfed3301265de6553260b252cbb1832f0abfa9e584e90e5a777041e6e3` |
| `./paper/material.tex` | `926a7e9936699a5ab2d8a674f9bd17d50fd21c71d6a98ea5085ae8067be0d90c` |
| `./paper/power.tex` | `5b162687feae13f81c42db37fe81911504d219b3746d5bc9e2460a86416d4999` |
| `./paper/slices.tex` | `e42243d3bfa8ab897a2489d0e2e6d9829a6a08cbf725b23011904f388e75d5df` |
| `./verify/AUDIT.md` | `d92d27ba1d2529000f597be126c260646388aec9b21281555f828dda557af709` |
| `./verify/INPUTS.sha256` | `a9a5b60ded53f0e691078562ac0f75ebff215f18aa58ecf3214070ae0a4911fa` |
| `./verify/build.log` | `672600756fd2592069dcd2bb5f409f119ce2a5adfa41749cbbb76d7c290ee460` |
| `./verify/check.py` | `8bd862ed50436e6356d3a5619c79dbe633788991594491004340febf1837db53` |
| `./verify/exact.log` | `d907e28d074713a15e1b7a501649a9e85f581cd51d3ac484d7136ba112fb9324` |
| `./verify/exact.py` | `b44a2432854128df33a9efc339d38fd0f993cbd4a31bdab03dcc462d8e45dfc6` |
| `./verify/numerical.log` | `6ae11d80341dbfdc5e472168f3572ede215bc871f5639e3e7b415c08185b11e9` |
| `./verify/numerical.py` | `53471513d44c0b805cac01dcd4333f0d877f409c76e4abfa2d911e77c5b8ed74` |
| `./verify/reproduce.sh` | `4b729c58bb3b2b22a6ceb112c9ee94a3d895cf07adbbb5a08f9d17a581c6f3ae` |

---

## 7. Complete Final Itemized Issues Appendix

- **F (0):** None.
- **SG (0):** None.
- **LRG (3):**
  - **LRG-1** (`paper/main.tex` L797–809): In the $p=0$ sliding-average "Equivalently..." sketch, equimeasurability directly bounds the pairing by $C(\|Z\|_2/L' + L'\mathcal D_0)$ with $\mathcal D_0 = \int\eta(Z)$; add one clause citing 14A Theorem 16 ($\mathcal F_t = O(\eps^3)$) and the coercivity bridge $\mathcal D_0 \lesssim \mathcal F_t$ (or $\mathcal D_0 \lesssim \mathcal F_t + \|Z\|_2^2 = O(\eps^3)$).
  - **LRG-2** (`paper/main.tex` L125 vs L826–830): Equation (1.2) writes $U_{T_t f_0} = U_0 + \eps h_t - \eps^2 K C_t + O_{C^1}(\eps^3)$ on the enlarged band, whereas Section 6 uses it in global $X = \dot H^1_{\rm rad}$; note compact spatial support and zero total mass of Poisson brackets (Newton's shell theorem kills the radial remainder identically outside the spatial ball).
  - **LRG-3** (`paper/main.tex` L298–299, L371–375; `paper/slices.tex` L34–37): Record the strict geometric separation $a_c < R_*^2$ ($E_{\rm circ}(R_*) = E_0 + M/(2R_*) > E_0$) explaining why double turns $a = b$ stay strictly inside the real-analytic interior $r < R_*$ while $b - a \ge c > 0$ near $r = R_*$, ensuring $\nu_r \in C^1_\xi$ and uniform quadratic Taylor remainder of $\Omega_{\rm ext}$ across $E = E_0$ for $1 < k \le 1 + 10^{-4}$.
- **FS (3):**
  - **FS-1** (`main.tex` L90–141, `power.tex` L89–92, `main.tex` L1382–1416): Conditional dependence on provisional upstream papers (Releases 45/50, 11B, 13A, 14A, `angle_time` Theorem 7); transparently disclosed, zero Rung 7 overclaiming.
  - **FS-2** (`main.tex` L942–944 vs L971–975; `STATUS.md` L39): Corollary 9 phrasing "infinitely many higher physical resonant traces have nonzero leading coefficients in their respective expansions at $s=0$" refers strictly to the limiting matched traces $T_{2n,n}W_{2n}(s)$ approximated by physical averages to $O_{2n}(\eps^{3/40})$.
  - **FS-3** (`slices.tex` L186, `main.tex` L226, `power.tex` L40–44 & L395–400): Implicit "for sufficiently small $\eps > 0$" quantifier in formal statements of Theorem 1, Lemma 3, Theorem 13, and Theorem 15.
- **ES (9):**
  - **ES-1** (`slices.tex` L217–268): Corollary 4 (`\ref{slice:dual}`) and its "Modulus for adjoint tests" paragraph are valid but completely unreferenced inside `15B` (retain if exported for downstream shots, or mark explicitly as auxiliary).
  - **ES-2** (`slices.tex` L125–126): Slightly opaque phrasing "use the prefactor nearer the surface" in Lemma 2.
  - **ES-3** (`main.tex` L1011): Conservative error $O(s^{11})$ in Proposition 10 (actual remainder is $O(s^{13})$).
  - **ES-4** (`main.tex` L960–965): Reality of $b_*$ and $c$ (via time-reversal symmetry) left implicit in $\mathcal S\overline{r_*} = r_*$.
  - **ES-5** (`power.tex` L26–28): Mildly redundant "except that a component containing $\Sigma$ uses $a_0 = \Sigma$" (already least since $\omega < \Sigma < 2\omega$).
  - **ES-6** (`power.tex` L370, L621): Prose says "squared windows summing to one" without noting $\chi^2 = H a_H^2$ (every algebraic term uses the exact right power of $H$).
  - **ES-7** (`power.tex` L325–336): Terse transition from ordinary test bounds ($CH^{3/2}$) to invoking Lemma 14 for $O(\eps^\gamma)$.
  - **ES-8** (`power.tex` L570–585): Add one clause noting that excising $|m\Omega - \tau_j| < 2d$ at a central pole forces $|\xi| \gtrsim d^{1/2}$ (bounding $|\nabla_v p_j||\nabla_x^2 V_k| \lesssim d^{-1/2} \ll d^{-3}$).
  - **ES-9** (`slices.tex` L171; `HANDOFF.md` L35): Former LRG-4 resolved upstream in `14A/paper/match.tex` L88–90 (adding "with zero extension" in `slices.tex` L171 is purely editorial); `HANDOFF.md` L35's citation of `(8.7)` for the exterior residual could mention `(8.6)–(8.7)`.
