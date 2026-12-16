# Independent hostile audit: `continuous_work` and `signed_cycles`

16 December 2026 · Claude Opus 5.5 (Claude Code) · independent of the authoring session

| Input (read-only) | Pinned SHA-256 | Start | End |
|---|---|---|---|
| `recurrence/continuous_work/continuous-work-review.zip` | `4730edb74c208b0890f89c501ea6877120074faefa99f854690143eb437c43f4` | match | match |
| `recurrence/signed_cycles/signed-cycles-review.zip` | `e69bf07ca23c5a34dfd3537211d5fe1da7094c1415eb5398a98aaf7ccd8135a4` | match | match |

The two papers audited are:
- `continuous_work`: *How much work can one transported stellar population do?*, 20 pp. I abbreviate it **CW**.
- `signed_cycles`: *Can one star keep producing the same central pulse?*, 19 pp. I abbreviate it **SC**.

`extract_cw/inputs/pulses.tex` is byte-identical to `extract_sc/paper/main.tex` (SHA-256 `71c810ee…6a0a`), and `pulses.pdf` is identical to SC `main.pdf` (`7c83fa90…5c81`). CW therefore depends on exactly the SC manuscript audited here.

**Verdict vocabulary** (strict): `holds` | `holds conditional on named input` | `repairable gap` | `major gap` | `false` | `unchecked`.
A separate *depth* column says how each verdict was reached:

| Depth | Meaning |
|---|---|
| R | I re-derived the step myself. |
| N | An independent numerical falsification test with a working negative control. |
| S | Checked at sketch level: structure, scalings and the key inequalities, without every constant. |
| E | Only the exponents or bookkeeping were checked. |

**Summary.** I found no `false` statement, no `major gap` and no `repairable gap` in the results I examined.
- Every numbered claim I tested numerically survived.
- Every negative control failed as required: 190 claims, 58 controls, 0 problems.
- Both packaged reproductions pass.

All conditionality lies in hypotheses that the papers themselves name. The binding limitation is the one the authors identify: uniformity as ℓ → 0.

---

## 1. Integrity, isolation, order and compute hygiene

* **Hashes and manifests.** Both zips match their pins at start and end (`logs/sha_start.log`, `logs/sha_end.log`). Both `PACKAGE.sha256` and both `verify/SHA256SUMS` verify on the clean, read-only extractions `extract_cw/` and `extract_sc/`, run from the package root because the manifests use root-relative paths (`logs/manifests.log`). They verify again at the end, and no file in the extracts is writable.
* **Isolation.**
  - No symlinks: zero in the zip listings (`logs/zipinfo.log`) and zero in the audit directory at the end.
  - The top-level `git status --porcelain` is identical at start and end (`logs/git_status_start.log` = `logs/git_status_end.log`).
  - Nothing outside this audit directory was written: no edits to originals, sibling `recurrence/` directories (including `radial_trace/`), registries or git.
* **Blind order.**
  - I read both TeX manuscripts in full first: CW `paper/main.tex`, then SC `paper/main.tex`.
  - Before writing and running all nine of my own tests (t01–t09), I only scanned `verify/reproduce.sh` and the `import` lines of `verify/*.py` for isolation (`logs/isolation_scan.log`: numpy, scipy and stdlib only, with no network, subprocess or file writes).
  - Only after that did I read `STATUS.md`, `HANDOFF.md`, `DEPENDENCIES.md`, `notes/CONTRACT.md` and `verify/AUDIT.md`.
  - I did not open any prior audit report or any other `recurrence/` directory. SC `DEPENDENCIES.md` names two earlier audit reports, and I did not read them.
* **Compute hygiene.**
  - Every Python run was strictly sequential: `tests/run_one.sh` refuses to start if another audit test is running.
  - Each ran under `nice -n 10`, with all five thread variables set to 1, `PYTHONDONTWRITEBYTECODE=1`, and `/Users/maxf/miniforge3/bin/python3 -B -I`.
  - I used no network, no subagents and no delegation.
  - One early run of my own t02 exceeded 600 s: a ladder loop with about e^156 steps, my bug. I stopped it by its own PID, with nothing else running, then fixed it.
* **Reproduction.** I ran `sh verify/reproduce.sh` only on writable disposable copies `repro_cw/` and `repro_sc/`, under `nice -n 10`, with `TMPDIR`, `TEXMFVAR` and `TEXMFCACHE` pre-set inside `tmp/`.
  - The shipped script hard-codes its scratch as `$base/../work/<name>` and re-exports `TMPDIR` there. That resolved to `AUDIT/work/…`, inside the audit directory, and I moved it afterwards to `tmp/work_from_reproduce/`.
  - The TeX cache directories stayed empty.
  - The package's Python runs use `-B -W error` without `-I`, as shipped, because they import local modules.
* **Reproduction results.**
  - `logs/reproduce_cw.log`: `PASS continuous work pins, 8 byte-exact logs, 2 warning-free PDF text matches` (20 + 19 pages, 14 s).
  - `logs/reproduce_sc.log`: `PASS signed cycles pins, 8 byte-exact logs, 3 warning-free PDF text matches` (19 + 24 + 20 pages, 13 s).
* **Environment.** Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3, SymPy 1.14.0 (`logs/python_env.log`).

## 2. Independent tests (`tests/`, logs in `logs/`)

Each test prints `[CLAIM] PASS/FAIL`. Each negative control re-runs the same test with a hypothesis, sign, constant or exponent broken, and must fail; it prints `[NEGCTRL] PASS(control fails as required)`. The process exits nonzero if anything is wrong. `tests/auditlib.py` provides the harness. `tests/polytrope.py` is my own Lane–Emden solver: k = 2, n = 3.5, R* = 9.5358, M = 1.8906, e₀ = −0.19826. It shares no code with the package's `star.py`.

| Test | Scope | Claims / controls | Key numbers |
|---|---|---|---|
| t01 `cw_exponents` | Exact (SymPy/Fraction) bookkeeping for Lem 4, 5, 6, Prop 7, Thms 1, 8, 13, 15, 16, Prop 11, Lem 14, Cor 2/Thm 17 Hölder | 63 / 16 | See note t01 |
| t02 `sc_exponents` | SC (23), Lem 3, 4, Prop 5, Lem 6, (20), Thm 7 (26)–(39), quantitative variant, App. A coefficients, Thm 11 (43)–(44), Cor 12 | 51 / 6 | See note t02 |
| t03 `cw_geometry_numeric` | Monte-Carlo phase density; capacity (15); slab (12); repeated-hit incidence (20) | 4 / 5 | See note t03 |
| t04 `cw_thm12_global` | Thm 12 / Lem 14 on the actual polytrope | 20 / 4 | See note t04 |
| t05 `cw_thm17_signed_work` | **Exact signed-work identity on a self-consistent spherical flow**; Bregman bound; Hölder thresholds | 10 / 6 | See note t05 |
| t06 `cw_prop11_stationary` | **Prop 11 rebuilt from scratch** (generic D(u) = u + 0.7u², b₁ = ½, γ = ¾) | 10 / 6 | See note t06 |
| t07 `cw_period_double_root` | Thms 15–16 period regularity and frequency monotonicity in turning-point coordinates | 9 / 4 | See note t07 |
| t08 `sc_thm7_discrete` | (38) invariant form; (37) rational count; App. A inequality | 12 / 4 | See note t08 |
| t09 `sc_impulse_lemma8_eq42` | SC Lemma 8 and (42) in physical space | 11 / 7 | See note t09 |
| **Total** | | **190 / 58, 0 problems** | |

**Notes to the table.**

- **t01.**
  - Lem 4: α = 2/5, β = 12/25, (3α−1)/2 = 1/10 > 0, α/(1−α) = 2/3. The R^{1/40} absorption needs ε < 0.0244.
  - Prop 7 (26) powers at L = m^{−4/15} are 1/15, 1/15, 1/6 and 7/15.
  - Lem 14: the discarded exponent is 0.24475 > 1/1000, positive iff ε < 0.098. The L² factor leaves 1/1000 − 2ε > 0.
  - Thm 16: P = N^{3/4} gives mean square N^{−3/4}.
  - Controls: α = 1/2 and 1/3; ε = 0.03; q = 14 and q = 29 at the boundary; P = N^{1/2}; γ = 2/5 and γ = 1; and others.
- **t02.**
  - s₀ = d(a/H)^{1/3} gives N s₀² H^{1+δ} = a^{2/3}H^{1/3+δ}. Lemma 3 short-parent exponent: β − 7(1−β)/8 = 1/40.
  - Lem 4 main terms with Q = b₀^{−2/7}: b₀^{1/7}, b₀^{1/7}, b₀^{5/14}. κ < η/(C₂+6) gives δ = κ/4.
  - Bracket (39) = 0.05287 > 0.05 at m = 16, η = ν = 1/32. Variant: 0.008587 > 0.008.
  - Controls: m = 8 gives −1.096; ν = 7/2 gives −1.067; Q = b₀^{−2/5}; κ = η/(C₂+5).
- **t03.**
  - Phase density 39.589 ± 0.325 vs 4π² = 39.478. Controls with 4π and 2π² fail.
  - Capacity worst ratio 1.1547 = √(4/3), extremal. Dropping the capacity factor gives 1.46e3.
  - Slab: ∫_{r≤a}|w| ≤ 4.0a for c ≤ 25. Unbounded c gives 54.
  - Incidence: ratio 3.60 ≤ 4, the constant I derived. The no-twist flow gives 1.99e3.
- **t04.**
  - U(R*) = e₀ = −M/R*. rM* is strictly increasing. B″ > 0, and B‴ < 0 including at the centre (−0.35) and in the exterior. Virial 2K + W = 0 to 1e-5. W_g = −‖F‖²_X/2.
  - Confined orbits with ℓ ≤ MR* have E ≤ e₀ + ℓ/(2R*²) ≤ e₀/2. Control: ℓ = 1.05MR* keeps an interior minimum.
  - Kepler escape: 0 turns, E_K nondecreasing. Control: a mass excess of 1.3M turns.
  - (35) holds on 200 equal-mass profiles.
  - sup|b|⁵ ≤ 1.36‖b‖²_X for Lip-1 b with b(0) = 0. Spike control: 432.
  - One-sided cubic estimate.
  - Period T(E) strictly increasing, with Kepler tail x/h^{3/2} → 2^{3/2}/M.
  - ρ ≤ (5/3)(2π)^{2/5}‖f‖_∞^{2/5}e^{3/5}.
- **t05.**
  - 300 self-gravitating shells (mid-shell mass convention), RK4: Σmᵢ∫wᵢb dt = 0.0021734 vs ½Δ‖b‖²_X = 0.0021807 (0.33%).
  - Residual 1.8e-5 at dt = 0.02 and ≤ 7e-6 at dt ≤ 0.01. The floor comes from force kinks at shell crossings.
  - Controls: the sign ∂_t b = −4πj_r fails; a prescribed non-self-generated field gives 0.00476 vs 0.00175.
  - Bregman integrand ≥ c(g−G)² for k = 1.5, 2 and 3.4 (c = 0.29, 0.20, 0.11). Controls: k = ½ gives c → 6e-3; the sign flip (e₀ − E) fails.
- **t06.**
  - Zero spatial density: max residual / sup ℓ-term = 7.7e-8. Direct 3-D velocity quadrature of A + ℓB: 1.9e-9.
  - Beta identity I_{3/2}I_{1/2} = (π/2)I₂.
  - A′ < 0, with log-slope −0.281 vs γ−1 = −0.25 on u ∈ [1e-7, 1e-3], a finite-u drift.
  - Frozen error ∝ τ^{0.71}: err/τ^γ saturates at ≈ 23, while err/τ grows 50×.
  - Controls: coefficient 8/3; ℓ-average 2/3; dropping the ℓB term; γ = 0.4 (J′ blows up); γ = 1.1 (the A′ constant diverges); the Lipschitz frozen test.
- **t07.**
  - T(a,b) = ∫₀^π B[a,s,b]^{−1/2}dθ matches direct 2∫dr/|w| to 6.6e-12. The circular limit is π√2/√B″.
  - Jacobian ½B[a,a,b]B[a,b,b](a−b) holds exactly.
  - T_E and T_ℓ converge at O(b−a) as b → a (a = 30: T_E → 509.024). Control: |∂b/∂E| grows 8e5×.
  - ∂_(1,1)x ∈ [−0.379, −3.9e-4] < 0 on 0 ≤ a ≤ b ≤ R*², and < 0 into the Kepler exterior. Control: a harmonic core gives exactly 0.
- **t08.**
  - (38) is exactly invariant (SymPy), positive definite iff εκλ < 4, with drift 5e-14 after 2e5 steps. Control: shearing with the old p breaks invariance.
  - (37): count·d² = 0.00146 vs (6/π²)-area 0.0015; separation/d² ≥ 158.7 ≥ 2π/(4ρ²); Σn ≍ d^{−3}. Control: the unreduced list has gap 0.
  - App. A: 400 random positive families give max |R|/bound = 0.37; an adversarial hill-climb gives 0.33; the equal family at m = 1000 is nearly tight, 0.009965 vs 0.010035. Controls: c₁ = 9 and (4, 6, 4, 1) fail.
- **t09.**
  - The line integral of ∇(|D|Ψ) has a closed form via ₁F₁(5/2; 2; ·), checked against τ-quadrature with Dawson's function to 6e-12.
  - Lemma 8: the identity holds to 1.1e-6 for |V| ∈ {0.3, 0.8, 1.1} < u₋ = 1.2, with c₀ = 4π²∫h₀r dr. Control: |V| = 1.6 inside the annulus is off by 8.4%.
  - (42): the derivative equals 4π²v^{−1}∫h₁u⁴ > 0 to 4e-8 relative for v = 1.1, 1.3, 1.6.
  - Controls: the isotropic Lemma 8 constant c₀v² is *negative* (−1.7e-2), the wrong sign; reversing h₁ makes it negative.

## 3. `continuous_work`: verdicts

Standing hypotheses throughout, as the paper states them:
- a fixed isotropic Lane–Emden star G = c*(e₀−E)₊^k with 1 < k < 7/2;
- a global nonnegative classical solution with spherical force and equal mass;
- a compact launch box and bounded height;
- the critical force budget (1), ‖F−F*‖_{L²(I_N; r²dr)} ≤ C₀/N on every dyadic I_N.

| Result | Verdict | Depth | Comments |
|---|---|---|---|
| Lemma 3 (two transport estimates) | holds | R, E | ∫\|b\|dr ≲ ‖b‖_X^{4/5}, with the window split. Used without a radius bound in Thm 15. |
| Lemma 4 (endpoint motion) | holds | E, N, S | See comment A. |
| Lemma 5 (sampled phase mass) | holds | E, N | See comment B. |
| Lemma 6 (two shell bounds) | holds | E, R | All three costs equal L^{−1/4}. Valid globally given only the speed and height bounds of Thm 12. |
| Prop 7 ((26) order change) | holds | E | All four monomials have positive L-powers. At the transition the m-powers are 1/15, 1/15, 1/6, 7/15, matching the author's `powers.log`. |
| Thm 1 / Cor 2 | holds | E | Summation exponents; finite-observation T^{−(1−ε)/15}. The Hölder threshold q > 14 is sharp: at q = 14 the series diverges (t05). |
| Thm 8 (optimized single observation) | holds | E, S | The cutoff ℓ ≥ R⁴ gives a Lipschitz bound ≤ R^{−1/2} and transfer d R^{−3/4} ≤ R^ε. The infimum is inside each slice. |
| Prop 9 (one radial trace) | unchecked | — | Read only. Not used by Thms 12–17. |
| Thm 10 (one radial equality) | holds conditional on named input | R, S | Inputs: (28) and the §7 Hölder regularity of the selected law at the radial slice. The variance identity (31)–(32) was re-derived. Thm 15 selects the law only a.e., so the regularity is genuinely extra, as the paper says. |
| Prop 11 (exact stationary example) | holds | R, N | Rebuilt independently with a different D(u) (t06). It meets the optimized test and fails the fixed-profile test (48). Comment C gives the detail. |
| **Thm 12** (all ℓ > 0) | **holds** | R, N | See comment D. |
| Lemma 14 (fast sources) | holds | E, S | See comment E. |
| **Thm 13** (global work) | **holds** (inequality (37)); confinement conclusion is an implication | E, S | (37) bounds Σ_N Ŵ_N by CA^{−c} + CΣ_j a*_j(∞)^{1/15}. Box and uniform convergence follow only *if* that series is finite. The passage to ℓ = 0 uses density of ℓ > 0 labels plus uniform convergence. Finiteness of the series is **not** established anywhere: that is the open ℓ → 0 step. Lemmas 4, 5 and 14 enter here. |
| **Thm 15** (one stationary average) | **holds** | R | See comment F. |
| **Thm 16** (sparse exceptional times) | **holds** | R, N | See comment G. |
| **Thm 17** identity (47) and P₀ ≥ 0 | **holds** | R, N | See comment H. |
| Thm 17 sufficiency of (48), q > 29 | holds as an implication | E, S | Hölder with exponents 30 and 30/29 (m_∞ ≤ C√P₀). The q = 29 boundary fails (t05). It inherits the Lemma 4/5/14 depth of Thm 13. It is a sufficient test only: Prop 11 shows it can fail for stationary data. |

**A. Lemma 4.**
- The three scales R, v and s = R/v are kept separate. S_J/s = v^{−2}R√p g_J holds.
- The absorption exponents α = 2/5 and β = 12/25 are both < ½, with (3α−1)/2 > 0.
- The R^{1/40} margin requires ε < 0.0244. ε is the paper's free small parameter, so this is a constraint, not a defect.
- The untruncated small-ℓ integral ∫(s²z)^{−1/2}dz = 2/s, and the capacity ratio is ≤ √(4/3), attained (t03).
- The oscillatory shell operator at a moving turn (16)–(17) is the SC §2 argument with the scales changed. I checked it at sketch level only: the Schur kernel, phase slope j\|Δℓ\|/(Rh^{3/2}) and Plancherel Σ1/\|j\| are given in §4.

**B. Lemma 5.**
- p^{3/2}G₀ = mλ, and λ_layer = 1 at L = m^{−2/15}. Identity (23) is exact, as is (19).
- The repeated-hit incidence (20) was confirmed numerically with explicit constant 4 (t03).
- The λ factor at fixed scaled radius and radial velocity is consistent.

**C. Prop 11.**
- The ½-order operators satisfy I_{3/2}A + (4/3)D·I_{5/2}B = 0 via I₂P″ = P.
- The perturbation is C¹ and small; the trace is γ-Hölder and not Lipschitz.
- Frozen comparisons cost o(2^{j/8}).

**D. Thm 12.**
- **(35) = (tight).** M − M_f(t,a) ≤ ‖b‖_X/√(1/R* − 1/a), using equal mass, which makes b ≥ 0 outside R*. ∫₁^∞‖b‖_X dt ≤ ΣC₀/√N < ∞.
- **Kepler escape.** Ė_K = w(M−M_f)/r² ≥ 0 while outgoing. A turn would need ℓ > 2Mr together with ẇ > 0, so an outgoing E_K > 0 state together with an open neighbourhood escapes. That contradicts integrability for *any* neighbourhood mass m₀ > 0; no lower bound is needed.
- **Speed bound.** It comes from ρ ≤ C‖f‖^{2/5}e^{3/5}, then M_f ≤ CK^{3/5}r^{6/5}, then |W_g| ≤ C√K, then K is bounded. The per-label bound follows from ∫sup|F|dr and the two monotone legs.
- **No hidden spatial ceiling.** Radius bounds are derived (r ≤ C(1+t)^{2/3}), never assumed.
- **Energy limit.** U*(R*) = e₀ and rM* is increasing, so ℓ ≤ MR*. Hence E∞ ≤ e₀ + ℓ/(2R*²) ≤ e₀/2, since otherwise a positive time fraction is spent beyond some a > R*, contradicting (35).
- **Oscillation sum.** Σosc ≤ C(tℓ)^{−1/8} follows from the shell sum.
- **Hamiltonian and decay.** H = H* by the virial argument. Force decay t^{−2/3} follows from the one-sided cubic estimate.
- Everything was checked on the actual polytrope (t04).

**E. Lemma 14.**
- The hot exponent is 3 − 5/1000 − 2/8 − (5/2)(1+ε) = 0.245 − 2.5ε > 0. The counted terms d³/(PR³) and h₀^{−1}d^{3/2}/R both clear 1/1000.
- sup|b| ≲ d^{8/15} from |b|⁵ ≲ ‖b‖² (t04).
- The L² factor costs 2ε.
- E_K ≤ 0 is taken from Thm 12, and exit under (duty) costs ≤ Cd.

**F. Thm 15.**
- (ensemble): ∫_t^∞∫g\|b\| ≤ C∫_t^∞‖b‖_X ≤ Ct^{−1/2}. This gives a.e.-label finite absolute work on every slice, including ℓ = 0, and O(t^{−1/2}) for the (E,ℓ) law.
- The law is the push-forward of g(0) under (E∞, ℓ), supported on E ≤ e₀/2 inside r ≤ R*.
- Π/Q averaging holds, with D*Q = Φ₀ − ΠΦ₀ by rotation invariance.
- The field converges at O(t^{−2/3}) by Thm 12.

**G. Thm 16.**
- The period is smooth and symmetric in (a,b) = (r₋², r₊²), so T_E and T_ℓ stay bounded at the double root while individual root derivatives blow up (t07).
- The frequency density is bounded: the Jacobian is ½B[a,a,b]B[a,b,b](a−b), and ∂_(1,1)x ≤ −c from B‴ < 0 (t07).
- Plancherel with moving turns gives Σ\|j\|^{−3/2}. The block budget N/P + P³D² with P = N^{3/4} gives mean square N^{−3/4}.
- **Note:** the audit prompt's phrase "O(N^{−3/4}) RMS" is a misstatement. The paper (44) and STATUS correctly say *mean square*. The RMS is N^{−3/8}.
- The transported source costs P^{3/2}D_J in time-L², before squaring.

**H. Thm 17.**
- Exact transport gives D_ℓ(t) − D_ℓ(0) = ∫g(0)∫wb.
- 4π²∫dℓ ∫g w b dr dw = ∫ b j_r 4πr² dr = ½ d‖b‖²_X/dt, using dYdV = 4π²dr dw dℓ (t03) and ∂_t b = +4πj_r.
- Letting t → ∞ gives −½‖b(0)‖². This was verified on a self-consistent shell flow, and the opposite sign and frozen-field controls fail (t05).
- P₀ ≥ 0 because the integrand is a Bregman divergence of Q(s) ∝ s^{1+1/k}. This needs k ≥ 1, which holds since k > 1 (t05, with a k = ½ control).

**Other CW observations (none is a defect).**
1. The R^{1/40} absorption in Lemma 4 needs ε < 0.0244, and Lemma 14 needs ε < 0.098. The paper's ε is small and free, but these are the actual margins.
2. In Thm 16 the frequency-monotonicity constant is star-dependent and small near a = b = R*². There B‴ → −(3/4)MR*^{−5}, giving ∂x ≈ −3.9e-4 against −0.38 at the centre for n = 3.5. It is a constant, not a sign issue.
3. In Prop 11 the measured A′ log-slope over u ∈ [1e-7, 1e-3] is −0.281 against the asymptotic γ−1 = −0.25. The sign and the non-Lipschitz scaling are robust, and the drift is a sub-leading finite-u correction.

## 4. `signed_cycles`: verdicts

Hypotheses of Thms 1–2:
- an energy ceiling E ≤ e₃ on the support over the window;
- D_I ≤ a d² with d = N^{−1/2} and d^τ ≤ a ≤ H;
- the height bound at one time (Thm 1) or throughout (Thm 2).

These are inputs, as the paper says. No argument derives them.

| Result | Verdict | Depth | Comments |
|---|---|---|---|
| Geometry (5)–(6), small-ℓ Jacobian | holds | R, N | dμ = 4π²dr dw dz = W dx dθ dz with W = 4π²/(x\|Ω_E\|), from dr dw = dE dθ/x. B″ > 0 and B‴ < 0 with margins down to r = 0. B⁽⁴⁾ is bounded since n > 2. The period formula ∫₀^π B[A₋, ·, A₊]^{−1/2} was confirmed (t07). |
| (7) slab, short paths | holds | R, N | Interval Poincaré plus a monotone y′, confirmed numerically (t03). \|b\|³ ≤ Cr^{−2}‖b‖² was re-derived, giving CPd⁴ + C(P log(1/d))^{2/3}D^{2/3}. |
| Lemma 3 (endpoint displacement), (8)–(12) | holds | E, R, S | See comment I. |
| Lemma 4 (sparse samples), (13)–(17) | holds | E, S | Normalisations, per-level cost H√(Qa)(vd)^{1/4} and top cost H√a Q^{5/4} hold (t02). (17) is capped at 4H, with jumps counted once per block. The passive-to-actual step costs √(HaQ)d^{3/4} + √(HQ𝒥/d). |
| Prop 5 (repeated enclosed mass), (18) | holds | R, E | The reference-time minimiser in each unit cell keeps bounded multiplicity. The cubic estimate uses \|b_r\| ≤ CH, giving H R^{4/3}d^{1/3}. Q = b₀^{−2/7} gives b₀^{1/7}, b₀^{1/7}, b₀^{5/14}. The jump cost is ≲ 𝒥_I. |
| (19)–(20) central part | holds | E | H(R^{−1} + R^{C₂+5}b₀^η), with Nd² = 1. |
| **Lemma 6 (21), (22)** | **holds** | R | See comment J. |
| **Thm 1** incl. (3)–(4) and **(23)** | **holds** | E, R | See comment K. |
| **Thm 2** (jump threshold) | **holds** | R, E | With b₀ = a + 𝒥_I/(Hd), 𝒥_I ≤ Hdb₀ enters (14) as H√(Qb₀), Prop 5 as 𝒥_I, and (21) as Hb₀/R. All are ≤ CHb₀^δ, so work ≍ a needs 𝒥_I ≳ ad. |
| Persistence paragraph (≤ ca^{−δ} windows) | holds | S | Finite number of windows only, as stated. |
| Lemma 8 / (29) | holds | R, N | See comment L. |
| Lemma 9 (31)–(34) | unchecked (exponents hold) | E | The order-40 Taylor and moment estimates (512 moments, decay order 460, moment error O(d⁵⁰)) and the local existence iteration of §6 were read, not re-derived. Exponent checks pass (t02). |
| Lemma 10 (35)–(36) | unchecked (exponents hold) | E | The kick and angle error terms all have exponent ≥ 7/2 (35/8, 15/4, 7/2, 31/8, 29/8) (t02). The analytic remainders were not re-derived. |
| Thm 7 (37)–(39), App. A | holds | R, N, E | See comment M. |
| **Thm 7** overall | **holds**, subject to the unchecked Lemma 9/10 remainders | — | This is a *joined* periodic solution, outside the Vlasov class, as stated. Part 2 (no uninterrupted classical source) follows from Thm 1 (4): \|b(t,dr₀)\| ≥ cεd at period centres contradicts CHa^δ with H = C₀ε, a ≍ ε and ε = 1/log N ≥ d^τ. |
| "Constants for the earlier crossing criterion" | holds conditional on named input | E | Input: (54) of *Five separated observations*. The constants were verified: m = 2²⁴, η = m^{−3}, ν = 27/8, exponents −3/40 vs −27/400, gaps 2^{−96}P, d ≤ 2^{−480}. |
| **Thm 11** (tracer crossing) | **holds** | R, N, E, S | See comment N. |
| **Cor 12** | **holds** | R | m(Z) is the minimum along *labels* (not Cartesian sites) over all joins. It is continuous, and its defect integrates to ≤ Cε/√A by volume preservation, (40) and the geometric sum 1/(1 − 2^{−1/2}). A smooth minorant is transported classically, so the residual is ≥ 0 and holds all jumps. |

**I. SC Lemma 3.**
- (10)–(11): small-y size √y S_K via \|sin(jΘ)\| ≤ min(1, \|j\|r); large-y size S_K/√y via the shell bound d^{−1}\|j\|^{−1/2}; Plancherel with Σ1/\|j\| ≤ log 2 on a band. I checked these at sketch level. The phase slope j\|Δℓ\|/(Rh^{3/2}) comes from (V₀)_ℓ ≈ −R^{−2}, and the Schur integral is A_h²h^{3/2}/\|j\|.
- (12) was re-derived: Hajłasz-type pointwise bound, then Hölder with exponents 2, 4 and 4.
- The interpolations α = 2/5 on ‖s₀‖₁ and β = 12/25 on ‖s₀‖₂ give convergent y-sums y^{−1/10} and y^{−1/50}.
- The level sums and the absorption A* ≲ Q(1+g_J) were re-derived.

**J. SC Lemma 6.**
- The material derivative is D h = −G′(E)wb, bounded because k > 1; |Dh| ≤ CHr.
- Smoothing gives √N D/(R₁√λ). The near-diagonal relative velocities |u| ≤ 2s₀ give NHR₁²λs₀. The integration by parts gives NHΔ²/s₀, with R₁ bounded above.
- λ = (ad³/(HR₁³))^{1/2} yields N H^{1/4}(ad³)^{3/4}R₁^{−1/4}.
- Jump boundary terms are ≤ C√λ‖[f]‖₁/R₁, so the total is 𝒥_I/(dR).

**K. SC Thm 1.**
- R = b₀^{−κ} with κ < η/(C₂+6) gives δ = κ/4.
- The height bootstrap, including vacuum labels, closes.
- (23): s₀ = d(a/H)^{1/3} gives s₀^{−3/2} ≤ N ≤ s₀^{−2} and D ≤ Hs₀³√N, hence Ns₀²H^{1+δ} = a^{2/3}H^{1/3+δ}. Random sampling checked all side conditions whenever d ≤ a/H ≤ 1 (t02).

**L. SC Lemma 8 / (29).**
- c₀ = 4π²∫h₀ r dr > 0 via the Fourier slice: the Radon transform of h₀ is constant at offsets |s| < u₋.
- The sign corresponds to the field of −ΔΦ/(4π).
- Confirmed in physical space to 1.1e-6, with a control inside the annulus (t09).

**M. SC Thm 7 (37)–(39), App. A.**
- The rational count is ≥ cd^{−2}, the separation ≥ cd², and there are ≥ cd^{−3} boxes (t08).
- (38) is invariant (t08).
- The propagated error exponent is 3/10 (t02).
- Bracket (39) = 0.0529 > 0.05, tight but true (t02).
- App. A: coefficients (10, 35, 50, 24) = e(1, 2, 3, 4). The inequality survives random and adversarial search and is first-order sharp (t08).

**N. SC Thm 11.**
- (42): the derivative is 4π²v^{−1}∫h₁u⁴ > 0, re-derived (μ²-weighted multiplier average) and confirmed numerically to 4e-8 (t09).
- Using Lemma 8's slow-probe multiplier would give the *wrong sign*, confirming the paper's warning.
- (43) clock, (44) step and log(t_f/A) ≍ Δ₀/ε were checked with a ladder simulation (t02). (40) holds: D_I ≤ Cε/N and 𝒥_I ≤ Cε/√N.
- The annulus injectivity and turn argument (§8 "longer slab") and the λ ↓ 0 continuous-dependence step were read and are consistent, but not re-derived.
- The background is a joined, non-Vlasov solution; the tracer is exactly transported.

## 5. Comparison with the package's own documents (read after my tests)

- **STATUS and HANDOFF.** The CW claims match my reading exactly. HANDOFF item 6 ("4π²dr dw dℓ and ∂_t b = 4πj_r; changing this sign … changes the conclusion") is confirmed by my t05 sign control.
- **CW AUDIT.** The author's `field_work` diagnostic (0.01960164 vs 0.01960141) is consistent with my independent 300-shell RK4 result (0.33% at finite step).
- **SC AUDIT.** It says "reusing the slower-probe multiplier can reverse the sign", which agrees with t09, where the isotropic constant is negative.
- **Corrections.** The authors' "corrections while testing" do not affect any verdict above.
- **Nothing found in the documents contradicts the manuscripts.** Both STATUS files are appropriately modest: Rung 7 open, force budget an input, no confinement theorem.

## 6. Bottom line

### (1) `continuous_work`: do Thms 12, 13, 15–17 hold unconditionally under the critical force assumption?

The standing hypotheses are the fixed Lane–Emden star, a global classical solution, equal mass, a compact launch box, bounded height and spherical force.

- **Thm 12: holds.** This covers the uniform speed bound, Σosc ≤ C(tℓ)^{−1/8}, E∞ ≤ e₀ + ℓ/(2R*²) ≤ e₀/2, ℓ ≤ MR*, H = H*, and t^{−2/3} force decay. No hidden spatial ceiling enters. The neighbourhood argument needs only positive mass.
- **Thm 15: holds.** This covers a.e.-label finite work on every slice including ℓ = 0, O(t^{−1/2}) convergence of the (E,ℓ) law, and the selected law H_ℓ(E), which is unique and bounded only a.e.
- **Thm 16: holds.** The mean-square rate is N^{−3/4} (RMS N^{−3/8}); sparse exceptional times are allowed. Period regularity at the double root and frequency density were verified.
- **Thm 17: the identity (47) and P₀ ≥ 0 hold** with the stated measure and sign. The sufficiency of (48) for q > 29 is only an implication: a sufficient test that can fail for stationary data (Prop 11).
- **Thm 13: the inequality (37) holds; its conclusions are conditional.** One compact box and uniform convergence including diameters hold only *if* the a*_j series is finite. Nothing in the paper establishes that finiteness, which is precisely the open ℓ ≲ 1/t step. Thm 13 also rests on Lemmas 4, 5 and 14, whose oscillatory operator inputs I checked at sketch level.

**Can Codex safely build `radial_trace/` on these results?** **Yes, on Thms 12, 15, 16 and the Thm 17 identity and nonnegativity, as stated.** None of them depends on the Lemma 4/5 bisection machinery, and every load-bearing step I re-derived or tested survived. Six conditions apply:
1. Carry the critical force budget as an explicit *hypothesis*. It is not derived, and it forces H = H* for the fixed star.
2. Do **not** treat Thm 13's confinement conclusion, or (48), as established. Both are conditional on the unresolved small-ℓ uniformity.
3. Do **not** assume regularity of H_ℓ beyond boundedness and a.e. selection. The Hölder regularity in §7 and Thm 10 is an extra named input, and Prop 11 shows stationary data with a non-Lipschitz radial trace.
4. Use Thm 16 only in its time-averaged, mean-square form.
5. Remember that the phase statements concern the rotation average g.
6. Any new argument relying on the oscillatory endpoint operators of Lemma 4 should re-verify (16)–(17), the moving-turn shell bound, at full detail. I checked them at sketch level only.

### (2) `signed_cycles`: which results hold unconditionally?

- **Thm 1 holds, including (23).** "Unconditionally" means within its own explicit hypotheses: the force budget, the ceiling and the one-time height bound are inputs.
- **Thm 2 holds**, including the jump threshold b₀ = a + 𝒥_I/(Hd).
- **Lemma 6, (21) and (22) hold.**
- **Lemma 8 and (29) hold**, with coefficient c₀ = 4π²∫h₀r dr and a positive sign.
- **Thm 7 holds** in both parts, as a joined, non-Vlasov periodic construction, with one caveat: the analytic remainder estimates of Lemmas 9–10 and the §6 local existence iteration are **unchecked** beyond exponent bookkeeping, though no test contradicted them. App. A and (37)–(39) hold.
- **Thm 11 holds**, with (42) verified and the fast-probe multiplier essential; this is again a joined construction.
- **Cor 12 holds.**
- **The only conditional item** is the paragraph "Constants for the earlier crossing criterion", which holds conditional on (54) of *Five separated observations*.

**Neither packet proves confinement or a forward damping theorem. Both state this correctly: Rung 7 remains open.**
