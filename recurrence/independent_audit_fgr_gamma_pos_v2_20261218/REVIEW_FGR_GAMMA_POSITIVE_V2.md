# REVIEW — `recurrence/frontier_c_fgr_gamma_positive_v2/`

**"A surface obstruction for a second-harmonic trial — Radial radiation in a pure Lane–Emden star"** (15 pp., 5 results, native FLINT/Arb verifier at 128 and 192 bits)

Strict blind hostile cross-model audit (mathematics + native C FLINT/Arb code), Claude Opus 5.5, 2026-12-19 UTC.
All outputs are in this directory. The target and all sibling directories were kept read-only. START and END hashes and stats are byte-identical (§9).

---

## 0. Verdict

**The package's stated claims are correct and its scope is honest.** Nothing is false and there is no substantive gap. One repairable gap, one text-level formula slip and three editorial/scope slips were found. None changes a stated result.

- **The negative result is certified.** The trial V (16 Chebyshev coefficients plus the exact virial adjustment γΨ) fails the localized sufficient test |𝒫_I(TV+b_*)| > ‖Res(V)‖_X/60 on both k-ranges.
- **Mean trace.** On 𝗌 (1<k≤1+1e-14) the retained common-r₁ mean trace is in (−2.3, 2.3)·1e-7. On 𝖻 (1<k≤1+1e-4) it is in (−15.1, 15.1)·1e-6.
- **Physical residual.** The full-space residual exceeds .00904, using only the outermost 1e-3 of radius.
- **Outer-shell solve.** It leaves a complementary change below 9.52e-7 and a residual above .00550.
- **Replay.** The full replay (`sh verify/reproduce.sh --higher --with-inputs`) passed in an isolated mirror at both 128 and 192 bits. All 4 controls were rejected at both precisions. The rebuilt 15-page PDF is byte-identical (`cmp`).
- **Scope.** Strict positivity of Γ(h) and Rung 7 are explicitly left **open**. The paper also states that the small mean does *not* establish a cancellation of Γ (main.tex l. 1188–1191). No overclaiming was found.

### Counts (final, after unblinding)

| F | SG | LRG | FS | ES | OBS (not defects) |
|---|---|---|---|---|---|
| **0** | **0** | **1** | **1** | **3** | 5 |

- **LRG-1.** Lemma 4: the x-derivative constant chain behind the ½-Hölder modulus 1e24√|x| is compressed. The auditor reconstructed it with ≥100× slack.
- **FS-1.** The text derives γ > .0203 from the displayed rounded ranges, which imply only γ > .020295. The code encloses γ directly, and independent Arb gives γ ∈ [.020456, .021222]. The claim is true and only the displayed derivation slips.
- **ES-1.** The one-sided test constant 4.375e-7 is never defined in v2. Phase B traced it to v1: .07·(5e-5)/8.
- **ES-2.** Notation overload: x, m, j, A, L, U, D, B, T, Q, y each carry several meanings.
- **ES-3 (new in Phase B).** The displayed rounded window b_*/r₁ ∈ (−.493, −.475) does **not** by itself give |𝒫_I(TV+b_*)| < 2.3e-7 on 𝗌. The proof (and the code) uses the unrounded ball (−.492307, −.475300) together with an undisplayed enclosure (V_b)₁/r₁ ∈ [.483597, .483669]. The claim holds with about 5 % margin, but a reader cannot reproduce it from the displayed numbers.

Severity legend: F fatal · SG substantial gap · LRG local/repairable gap · FS formula slip · ES editorial/scope slip · OBS auditor observation. It is the same legend used in the blind phase (copied from the unrelated audit `independent_audit_c1_integrability_20261218/REVIEW_C1_INTEGRABILITY.md` l. 46–53).

---

## 1. Protocol compliance and disclosed deviations

| Requirement | Status |
|---|---|
| Zero git commands | **Complied.** No git command was run at any point. |
| No registry or handoff update (CLAUDE.md research-handoff overridden by the user) | **Complied.** Nothing was written outside this audit directory. |
| Target and siblings strictly read-only | **Complied.** START = END for all 20 target files (SHA-256 + size + mtime, `cmp`). The 24 sibling inputs re-verified `OK` against INPUTS.sha256 at END. |
| Blind phase: only `paper/main.tex` opened | **Complied.** STATUS/HANDOFF/milestone/verify/* were opened only after the freeze at 04:41:43Z. The only other file read was the severity-legend table of an unrelated audit (disclosed in `blind/BLIND_VERDICTS.md`). |
| Blind freeze before unblinding | **Complied.** `hashes/BLIND_FREEZE_SHA256.txt` (sha256 `a9545eaa…5973`) was written at 04:41:43Z and `blind/` was made read-only. At END, `blind/` still hashes identically. |
| Single-threaded scripts | **Complied.** `env.sh` sets OMP/OPENBLAS/MKL/VECLIB/NUMEXPR/FLINT_NUM_THREADS=1 and `PYTHONDONTWRITEBYTECODE=1`, and every script ran with `python3 -B`. The verifier itself sets `flint_set_num_threads(1)` and checks it. |
| Zero /tmp files | **One harness-side deviation, disclosed.** The first blind run of `b1_lane_emden.py` used the harness's background-task feature. The Claude Code harness (not an audit command) captured that run's stdout to `/private/tmp/claude-501/…/tasks/bn0j8hyp4.output`. After that, no audit command wrote to /tmp: TMPDIR/TMP/TEMP/XDG_CACHE_HOME/MPLCONFIGDIR/TEXMFVAR point into `./tmp/`, the replay's own temp directories live inside `./replay/`, and later long runs were detached with logs written into `unblinded/out/`. |
| Isolated replay | **Complied.** `replay/recurrence/` mirrors the relative layout: `frontier_c_fgr_gamma_positive_v2/` (full copy) plus the 24 inputs under `angle_time/`, `frontier_c_fgr_and_crossing/`, `frontier_c_fgr_gamma_positive/`, `frontier_c_fgr_sign_certificate/` and `frontier_c_harmonic_core_witness/`. `replay.py` writes `.replay.XXXXXXXX` **inside its package root**, so running it in place would write into the target. The copy prevented that, and the run removed its temp directory itself. |

---

## 2. Requested checks (a)–(e)

| Item | Blind (Phase A) | Unblinded (Phase B) | Verdict |
|---|---|---|---|
| **(a)** Exact weak pullback rC′ = 2πr∫w DS₀ ∂_{p_r}S₀ dv; centred first variation ∂_{p_r}S₀ (eq. deriv, A(z) = (z−ξ)²/(z(1−ξ)²)); **both opposite harmonics** B₁/(1−d) + B₋₁/(1+d); virial correction (PV−c, Ψ)_X = 0 | Symbolic: b3 S4/S5/S10/S14. Dynamics: b4 D1 matches finite differences to 7.5e-11 on 4 orbits, and the uncentred control is off by 7.6e-2. γ formula derived by hand. | phase.c l. 74–98 reproduces C_b, A and B_i. Independent 2-D quadrature (u2) reproduces PULL = 31.6424816 ∈ (31.642, 31.643). **`--opposite` control:** conjugating the opposite harmonic sends the squared phase error from 2.3436e-6 to **97.15** (×4·10⁷), so the pairing is load-bearing and verified. response.c `geometry()` computes γ = (−½ − ∫r⁴(q−λ²)v)/(PΨ,Ψ) as an Arb ball. | **Sound** |
| **(b)** Transverse ½-Hölder strip bound in x = 1 − λ/Ω (Jacobian m = n/d_b, moving endpoints); symmetric core ≤ 3.2e-7 | Lemma 4 constants all checked in Arb (b2). Moving-endpoint sine vector has fitted exponent ≈ 0.93 ≥ ½ (b4 D2). Hölder constant reconstructed as 8.09e21 / 8.25e21 < 1e24. Core: 2·(2·4e24·1e-32/(1/2)) = 3.2e-7 **exactly**. | response.c `strip()` re-derives `must = 8·4e24·√1e-64` and the m₁/m₂/Hölder chain in Arb, then charges it. Cap line: "two PV remainders charged 3.2e-7 in total". The `--no-strip` control removes the charge and is rejected. | **Sound, with LRG-1** (compressed derivation of the 1e24 modulus) |
| **(c)** Common r₁: 𝒫_I(TV+b_*) ∈ (−2.3, 2.3)e-7 on 𝗌 and (−1.51, 1.51)e-5 on 𝖻 | r₁ ∈ (−.250426, −.249574)ℓ. b_*/r₁ ∈ (−.492307, −.475300) on 𝗌 and > −1.06334 on 𝖻. Correlated-bound logic sound. Trace column deferred (needs lift.dat). | Independent python-flint Arb (u1, from lift.dat and the paper's displayed boxes): (V_b)₁/r₁ ∈ [.4835977, .4836682] on 𝗌 and [.4829240, .4844043] on 𝖻. **Mean ∈ [−2.1225, 2.1865]e-7 ⊂ (−2.3, 2.3)e-7** and **[−1.1499, 1.4737]e-5 ⊂ (−1.51, 1.51)e-5**. Without the common r₁ (an uncorrelated hull), 𝗌 would give only ±6.3e-6. The code computes `mean = r1·(Vp + ratio)` exactly this way. | **Sound, with ES-3** |
| **(d)** .00904 < ‖SV − c + Fb_*‖_X from the outermost 1e-3; exact outermost 5e-4 shell solve: change < 9.52e-7, remaining > .00550 | Arb cell sums over 1000 cells of 1e-6: ‖Res‖ > **.00904354**, ‖E_oRes‖ ∈ (.0071699, .0093191), ‖KE_o‖ ≤ 1.01795e-4, ‖v_o‖ < .0093210, leak **9.5166e-7**, remaining **> .0055117**. The FS-1-weakened γ still gives .0090429 and .0055112. | response.c `shell()` / `full()` replicate this. The cap.log lines pass at 128 and 192 bits. Phase B also confirmed that rV′ ∈ [−.37242, −.34736] directly from the γ and v balls, so FS-1 has no downstream effect. | **Sound** (OBS-5: certified but thin margins) |
| **(e)** Prop. 5 smooth comparison clearly separated from the physical residual | Text: "Its error norms are distinct from ‖Res(V)‖"; "cannot be inserted as an error bound on the principal value after inversion". | phase.c is a separate binary with separate cap lines. AUDIT.md: "Neither quantity is an enclosure of the physical field residual." STATUS: "cannot be used as a bound on the physical residual." Independent recomputation (u2) of all 11 Prop. 5 integrals lands inside every claimed window. | **Sound — clearly separated** |

---

## 3. Result-by-result table

| # | Result / claim (main.tex) | Independent evidence | Package cap / code | Verdict |
|---|---|---|---|---|
| 1 | **Thm 1** 𝒫_I b_*: 𝗌 (5.88, 12.4)e-6; 𝖻 (.86, 27)e-6 | b2 Arb (5.91375, 12.3743)e-6 and (.8715, 26.857)e-6; u1 (5.8937, 12.3569)e-6 and (.8680, 26.857)e-6 | `Thin: b in (5.88e-6,1.24e-5)`, `Wide: b in (8.6e-7,2.7e-5)` | Sound |
| 2 | **Thm 1** 𝒫_I TV: 𝗌 (−12.2, −5.99)e-6; 𝖻 (−12.3, −5.9)e-6 | u1 [−12.1401, −5.9961]e-6 and [−12.1595, −5.9779]e-6 | `TV in (-1.22e-5,-5.99e-6)` / `(-1.23e-5,-5.9e-6)` | Sound |
| 3 | **Thm 1** 𝒫_I(TV+b_*): 𝗌 (−.23, .23)e-6; 𝖻 (−15.1, 15.1)e-6 | u1 [−2.1225, 2.1865]e-7 and [−11.499, 14.737]e-6 | `abs(mean) < 2.3e-7` / `< 1.51e-5` | Sound (ES-3) |
| 4 | **Thm 1** (bracket) .00904 < ‖Res(V)‖_X < 5,000,000 | b2 .00904354 / 4,925,493 | `Full X: .00904 < norm(SV-c+Fb) < 5000000` | Sound (upper bound loose, as the paper says) |
| 5 | **Thm 1** .00716 < ‖E_oRes‖ < .00932 | b2 (.0071699, .0093191) | `shell norm in (.00716,.00932)` | Sound |
| 6 | **Thm 1** (repair) ‖v_o‖ < .00933, ‖(1−E_o)Sv_o‖ < 9.52e-7, ‖Res(V+v_o)‖ > .00550 | b2 .0093210 / 9.5166e-7 / .0055117 | `Outer shell solve: …` | Sound |
| 7 | Sufficiency: Γ=0 ⇒ ‖W₀−V‖ ≤ 10‖Res‖, ‖𝒫_IT‖ ≤ 1/600 ⇒ test with loss 1/60 | b2 ‖φ₁‖ ≤ 1.5915e-3; by hand | `full()`: `loss = 1/(600·kinetic)`, checks 60·loss = 1 to 1e-28 | Sound (ES-1 for the one-sided variant) |
| 8 | **Lemma 2** (virial) TΨ = 0, (PZ,Ψ)_X = ∫r³(q−λ²)Z′, (c,Ψ)_X = −½ | b3 S4, S5 (full (D−iλ)C_f identity) and hand chain | — (analytic) | Sound |
| 9 | (trial)/(forceb) γ ∈ (.0203, .0217), ‖V‖ < 2.24, \|V′\| < 1.03r, ‖V‖_∞ < 15 | u1 γ ∈ [.0204559, .0212221]; ‖V‖ ≤ 2.2102; b2 1.02138r, 14.7957 | `Virial: … coefficient (.0203,.0217), norm < 2.24` | Claim sound; **FS-1** in the displayed derivation |
| 10 | Integral ranges (−2.36, −2.29), (87, 88.2), (4, 4.1), (85, 89) | u1 [−2.3470, −2.3030], [87.030, 88.140], [4.0470, 4.0485], [85.980, 87.093] | `Virial: raw (-2.36,-2.29), slope (87,88.2)` | Sound |
| 11 | (edge) −.18 < sv < −.148, −10 < s(q+ρ−λ²) < −9.45 on [5.353, 5.36] | u1 [−.16833, −.15178], [−9.6171, −9.5619]; b1 (−9.616, −9.563) | geometry(), last 70 cells | Sound |
| 12 | (rfirst) −.251ℓ < r₁ < −.249ℓ | b2 (−.250426, −.249574)ℓ | hard-coded box `(-.251,-.249)` | Sound |
| 13 | (endpoint) and b_*/r₁ ∈ (−.493, −.475) on 𝗌, > −1.07 on 𝖻 | b3 S6; b2/u1 (−.492307, −.475300), −1.063341. Arc boxes at k=1 (u2): H_t′ = .050377, H_t″ = −.032420, Φ‴ = −.88155 | `annulus()` (32 boxes, 𝗌) and `arc()` | Sound (OBS-3: 𝖻 boxes imported) |
| 14 | **Lemma 3** (first-variation estimates, flowcap table, \|∂_{p_r}S₀\| < 15000, \|𝒯_E p_r\| < 330) | b2: all 12 table entries plus 1863.63, 14481.6; b4 D1 | `Mode transfer …`, `Half period …`; cellwise `42.021√L < 330rU` | Sound |
| 15 | **Lemma 4** (subtracted integrals, ½-Hölder in x) | b2/b4 (see (b)) | `Strip: … Holder exponent 1/2, integrated L = 4e24 per term` | Sound, **LRG-1** |
| 16 | Symmetric core ≤ 3.2e-7 | exact rational 3.2e-7 | `two PV remainders charged 3.2e-7` | Sound |
| 17 | §7 last two shells (\|𝒯_E\| < 120, \|∂_{p_r}S₀\| < 8600/2000, \|L_G\| < 32·5605, C_e, M_e) | b2 117.81, 8352.7/1922.0, 165550 < 179360, .044087, .0054405 | `Surface: abs(r C') < .0441, abs(r M') < .00545` | Sound |
| 18 | **Prop. 5** (two continuum defects; smooth companion on 𝗌) | u2 (double precision, different method; two radial resolutions agree to ≤1e-11 rel.): TRAN 2.3436275e-6, FIELD 2.0240860, FORCE 44.045540, PULL 31.642482, NO_PULL −5.2444892, TOTAL −.50000982, VIRIAL −2.3277036, TESTN 86.377837, VN 4.0477264, PAIR −1.8277286, JENER 1.0000071. **All 11 inside the claimed windows.** | phase.c (62 panels, both precisions) | Sound; separated from Res(V) |
| 19 | §9 quadrature (Gauss/Bernstein tails, Taylor 2^{7−114}, disk test, Markov i⁴) | b2/b3 (tails 1.14e-19, 5.05e-17); coefficient sums Σ\|c\|/.14468 = 98.616 < 105, Σ\|e\| = 1.4621e7 < 1.5e7, Σ\|v\| = .87936 < 1; sampled Bernstein targets max\|G_t\| = .699 < .9, rρ\|G_t\|/.138 ≤ 1.130 < 1.2, plus .04/√r ≤ 1.166 < 1.3 | `Analytic budgets: velocity 1e-17, radial 1e-13, ellipse and input caps passed.` | Sound (OBS-1) |
| 20 | Scope: Γ(h) sign undetermined; **Rung 7 open**; no launch, recurrence or amplitude law | abstract l. 47–48; l. 1184–1200; STATUS; cap.log last line; replay last line | `Localized sufficient test fails on both intervals. Physical Gamma unresolved.` | **No overclaiming** |

---

## 4. Code audit (verify/, line by line)

Files read in full: `reproduce.sh`, `build.sh`, `replay.py`, `balls.h`, `profile.h`, `trial.h`, `arc.h`, `response.c`, `phase.c`, plus `AUDIT.md`, `cap.log`, `INPUTS.sha256`, `PACKAGE.sha256`.

**C1 — Ball arithmetic.**
- All proof arithmetic is Arb (`arb_*`). There is no `double`, `float` or `<math.h>` in any `.c` or `.h` (grep).
- Thresholds are built exactly with `frac(a,b)`, or with `dec("…")`, which is `arb_set_str` with `CHECK(==0)`.
- Every acceptance test is a strict ball comparison (`arb_lt`/`arb_gt`/`arb_is_negative`/`within`), so it is conservative for any ball radius.
- Division checks for zero, and `root` checks that its argument is nonnegative. Failing `CHECK`s exit with status 2 and print `Rejected file:line cond`.
- Compilation uses `-O3 -ftrapv -fno-fast-math -Wall -Wextra -Werror`.

**C2 — `nm -u` (built independently at 128 and 192 bits from the replay copy; `unblinded/out/controls_nm.txt`).**
- The undefined symbols are only `arb_*`, `arf_set`, `_arb_vec_*`, `_fmpz_clear_mpz` and `flint_*`, plus libc stdio, `exit`, `strcmp` and stack-protector symbols.
- **No libm import:** an explicit scan for exp/log/sin/cos/tan/pow/sqrt/fma/floor/ceil/round/cbrt/hypot/atan/acos/asin found none.
- The transcendental functions are all certified Arb routines: `arb_exp`, `arb_log`, `arb_sin`, `arb_sqrt`, `arb_const_pi`, `arb_pow_ui`, `arb_hypgeom_legendre_p_ui_root`.
- `otool -L` shows only libflint.24.0 (FLINT 3.6.0) and libSystem.

**C3 — Serial execution.**
- `start()` calls `flint_set_num_threads(1)` and `CHECK(flint_get_num_threads()==1)`.
- `reproduce.sh` pins the thread env variables.
- The controls and programs run one process at a time.

**C4 — Uniformity in k and choice of slabs.**
- **`geometry()` (𝖻-uniform).**
  - It uses |y−Y₀| ≤ .00015t, |q−Q₀| ≤ .00002, |ρ − y₊^{5/2}| ≤ .000015 and β ± .000115 on all 53,600 cells [i, i+1]·1e-4.
  - The cited v1 lemma proves the first two with e₀ = 3e-5, and e₀ already contains the exponent variation .15δ for δ ≤ 1e-4. The bounds are therefore **uniform on 𝖻**; this is not stated in v2 (OBS-4).
  - The ρ tolerance equals .15(k−1) at k−1 = 1e-4, against sup x^{5/2}|ln x| = 2/(5e) = .1472 (2 % margin).
  - The cells cover [0, 5.36] ⊃ [0, R]. Weights become `hull(0, w)` for r ≥ 5.354, which correctly handles R ∈ (5.354, 5.36) and the zero gradient beyond R.
- **`annulus()`/`arc(0)`** use η = 1e-14 (𝗌 only).
- **`arc(1)`** uses the imported 𝖻 boxes from main.tex l. 278–280 widened by the projection errors (.004, .027, .001), e.g. (.046, .0548) = (.05 − .004, .0508 + .004). The arithmetic matches the paper.
- **`phase.c`** uses y ± sη/40, q ± η/10 with η = 1e-14, consistent with Prop. 5 being a 𝗌 statement. It runs 62 adaptive panels with `CHECK(count==62)` and checks 0 < y(r_e) < 1e-10.
- **Band evaluation.** `fieldV` is evaluated on the **whole band as a single box**, and χ₈ is enclosed by its monotone endpoint values. The enclosure is pointwise, hence valid for the 𝒫_I average.

**C5 — Chebyshev and Taylor kernels.**
- `stable1` uses error (⌊i⁴/2⌋+1)d² ≥ i⁴d²/2 ≥ sup|T_i″|d²/2 (Markov gives sup|T_i″| = i²(i²−1)/3). χ₈ ∈ [−1, 1] for s ≤ 29.
- The `jet()` recursions for T_i(χ_a(s)) and their first two s-derivatives match the Leibniz rule (checked by hand). For example d²/ds² gives `d2 = −2·dx/(a·den)`.
- Taylor propagation `advance()`/`value()` (degree 114, plus 2^{7−114}) and the `safe()` disk test match §9.

**C6 — Phase B independent recomputation.** Two auditor scripts, written from the paper's formulas without calling or copying the C code:
- **u1** (python-flint Arb, 128 bits). It reproduces the γ ball, the four integral ranges, (edge), and all six Theorem 1 table entries: 20/20.
  - Two earlier runs of u1 had auditor-side enclosure artefacts, now fixed: a naive (i²+1)·d Chebyshev widening, and `sqrt` of a ball straddling 0 giving NaN at the surface cells. The final version uses a derivative-aware mean-value enclosure.
- **u2** (double precision, method independent of the code). It uses 300×24 tensor Gauss in (X_v, z) instead of moment/Cholesky contraction, SciPy DOP853 for the k=1 Lane–Emden profile instead of Arb Taylor, and graded radial panels.
  - It reproduces all 11 Prop. 5 integrals and the 𝗌 arc boxes.
  - It quantifies the `--opposite` control.

**C7 — Negative controls (rejected with status 2 at 128 and 192 bits).**

| Control | What it mutates | Rejected at | Assessment |
|---|---|---|---|
| `phase --opposite` | conjugates B in the transport source, which exchanges the opposite phase harmonics (phase.c l. 79) | phase.c:166, `lower(TRAN) < 2.345e-6` | **Genuine mathematical failure mode, strong.** Auditor-measured TRAN 2.3436e-6 → 97.15. |
| `response --flip-bare` | reverses the bare ratio b_*/r₁ (response.c l. 168) | response.c:170, `b > 4.375e-7` | **Genuine sign failure mode** for the bare endpoint forcing. |
| `response --weak-coercivity` | coercivity .10 → .05, so loss 1/60 → 1/30 | response.c:359, `1e-5·loss < 2.375e-7` | **Budget tripwire.** It shows that the threshold arithmetic depends on the coercivity constant (1e-5/30 = 3.33e-7 > 2.375e-7). It does not test the coercivity theorem itself. |
| `response --no-strip` | zeroes the symmetric-core charge | response.c:318, `accounted > 3.199999999e-7` | **Budget tripwire**, close to tautological: it checks that the charge is present, not that 3.2e-7 is correct; that correctness rests on the analytic Lemma 4 and the `strip()` arithmetic. |

Unknown flags are also rejected (`phase --bogus` → phase.c:134; `response --bogus` → response.c:378). The paper says this candidly (l. 1178–1182): "Rejection of a changed budget gives no information on the optimal coercivity or on the actual size of the omitted integral." Verdict: **2 of the 4 controls test mathematical failure modes and 2 are honestly labelled budget tripwires** (OBS-2).

**C8 — The replay harness.**
- `replay.py` checks the exact inventory and the PACKAGE receipt, the 24 read-only inputs, and that the contract text appears verbatim in the paper.
- It compiles both programs with fixed flags and requires each control to return 2 with the exact `Rejected` reason.
- It byte-compares stdout to `cap.log` at both precisions and cross-compares the two precisions. For each comparison it also runs a one-byte mutation check.
- It runs 5 TeX-warning controls and checks the PDF for 15 pages, 5 results and 22 equations, plus byte identity.
- It writes only inside `<package>/.replay.XXXXXXXX` and removes that directory afterwards.

**Suspected issue withdrawn.** Before unblinding the auditor suspected that HANDOFF/AUDIT cite the wrong section numbers ("Section 8/9"). The paper's sections are 1 What the trial decides … 8 smooth phase (l. 904) and 9 quadrature (l. 998), so the citations are **correct**.

---

## 5. Replay results (isolated mirror, `unblinded/out/replay_run.log`)

`sh verify/reproduce.sh --higher --with-inputs` started at 2026-12-19T04:45:10Z and ended at 04:48:49Z: **exit 0, 219 s**.

| Check | Result |
|---|---|
| Inventory/receipt (19 files) | `Inventory and receipt agree (19 files).` (printed at start and end) |
| 24 read-only inputs and contract text | `Read-only context agrees (24 files). Contract text matches.` |
| 128-bit: 4 controls / cap.log | 4/4 `Rejected`; `128-bit outward thresholds byte match, one-byte mutation rejected.` |
| 192-bit: 4 controls / cap.log | 4/4 `Rejected`; `192-bit outward thresholds byte match, one-byte mutation rejected.` |
| Cross-precision | `Cross-precision bounds byte match, one-byte mutation rejected.` |
| TeX | `Final TeX log clean.`; `Five TeX warning controls rejected. 15 pages, five results, 22 equations.` |
| PDF | `PDF byte match, one-byte mutation rejected.`; SHA-256 `49239ee0…a03c` |
| Final line | `Offline replay complete. The trial fails. Physical Gamma and Rung 7 remain open.` |

The auditor also ran these checks independently of `replay.py`:

| Check | Result |
|---|---|
| `shasum -a 256 -c PACKAGE.sha256` (on the original target, read-only) | **19/19 OK** (`unblinded/out/package_sha256_check.txt`) |
| `shasum -a 256 -c verify/INPUTS.sha256` (original siblings) | **24/24 OK** at 04:50Z and again at END |
| Own builds at 128/192 bits: stdout vs `TGT/verify/cap.log` | **`cmp`-identical at both**; 128 vs 192 `cmp`-identical (`unblinded/out/cap_128.txt`, `cap_192.txt`) |
| Own PDF rebuild (`verify/build.sh` in the replay copy, SOURCE_DATE_EPOCH = 1797595200) | 15 pages, letter, 422,092 bytes, `Final TeX log clean.`, **`cmp` byte-identical to `TGT/paper/main.pdf`**. The only match for "warning" in the log is the `infwarerr` package banner, not a warning. |
| Toolchain | Apple clang 17.0.0, FLINT 3.6.0 (/opt/homebrew), pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026), pdfinfo 26.02.0, Python 3.10.14, python-flint 0.9.0, mpmath 1.3.0, sympy 1.14.0, numpy 2.2.6, scipy 1.15.3 |

---

## 6. Blind vs unblinded diff

| Blind item | Blind verdict (frozen 04:41:43Z) | After unblinding | Change |
|---|---|---|---|
| A8 / FS-1 | γ > .0203 not implied by the displayed ranges (1.79/88.2 = .0202948) | `geometry()` encloses γ directly; u1 Arb γ ∈ [.020456, .021222]; rV′ ∈ [−.37242, −.34736] directly | **FS-1 retained as a text-only slip.** The claim is confirmed true. |
| A12 / ES-1 | 4.375e-7 under-specified | Provenance found: v1 Prop. (`frontier_c_fgr_gamma_positive/paper/main.tex` l. 875), .07·(5e-5)/8 = 4.375e-7; also 2.375e-7 = 4.375e-7 − 2e-7 (the "inherited sufficient pair"). v2 still never states it. | **ES-1 retained**, provenance resolved |
| B6 (deferred) | Implied requirement (V_b)₁/r₁ ∈ [.4838367, .4841633] on 𝗌, derived from the displayed window (−.493, −.475) | Actual (V_b)₁/r₁ ∈ [.4835977, .4836682], which lies **outside** the blind-implied window. With the unrounded quotient ball the requirement is [.483144, .484464], which is satisfied; mean ∈ [−2.12, 2.19]e-7. | **New ES-3.** The claim is true, but the displayed numbers are insufficient to reproduce it. |
| Deferred: integral ranges, (edge), ‖V_b‖², ‖Ψ‖² | — | all inside (u1) | confirmed |
| Deferred: boxwise \|h̃′\| < 1.2, cellwise \|𝒯_E p_r\| < 330, arc.h boxes | — | code checks pass; sampled maxima well inside (u2); arc boxes reproduced at k=1 | confirmed; **OBS-3** (𝖻 boxes imported, not recomputed) |
| Deferred: Prop. 5 numbers, coefficient sums | — | all 11 integrals and all 3 sums inside (u2) | confirmed |
| Deferred: controls, nm, runs, hashes, PDF | — | all pass (§4, §5) | confirmed; **OBS-2** (2 of 4 controls are budget tripwires) |
| (suspected) section-number mismatch in HANDOFF/AUDIT | not in the blind verdicts | sections 8/9 are correct | withdrawn |
| — | — | k-range of the .00015t / .00002 comparison is implicit in v2 l. 388; proved uniformly in v1 | **new OBS-4** |
| — | — | certified margins are thin: ‖Res‖ > .00904 by 3.5e-6 (0.04 %); leak 9.5166e-7 < 9.52e-7 (0.04 %); thin mean 2.19e-7 < 2.3e-7 (5 %); wide 1.474e-5 < 1.51e-5 (2.4 %); ρ tolerance 2 % | **new OBS-5** (not a defect: the certificate uses outward Arb balls) |
| LRG-1, ES-2, OBS-1 | as recorded | no code bears on them | unchanged |

Blind counts were F0 / SG0 / LRG1 / FS1 / ES2 / OBS1. Final counts are **F0 / SG0 / LRG1 / FS1 / ES3 / OBS5**: +ES-3, +OBS-2…OBS-5.

---

## 7. Findings in full

- **LRG-1 (Lemma 4, main.tex §6).** The x-derivative bound feeding ‖Z_i(a,x) − Z_i(a,0)‖ ≤ 1e24√|x| is compressed to a few sentences, with factor roles not explained. The chain is: initial-state derivative < 1e5, propagator 40, ∇³U < 100, product 9.5e15, |∂_x∇_vS₀| < 1e19, |∂_xB| < 1e20, |∂_xG₁| ≤ 2e20. The auditor reconstructed 8.09e21 / 8.25e21 < 1e24. Repair: write out the chain. No statement changes.
- **FS-1 (eq. forceb).** The text implies γ > .0203 follows from ∫r⁴(q−λ²)v ∈ (−2.36, −2.29) and (PΨ,Ψ) ∈ (87, 88.2). Those give only γ > 1.79/88.2 = .0202948. The program encloses γ from unrounded balls (`within(c,".0203",".0217")`). Repair: tighten the displayed ranges (u1: [−2.3470, −2.3030] and [87.030, 88.140] suffice), or state that γ is enclosed directly.
- **ES-1 (l. 296–297).** "The one-sided test with Re 𝒫_I TV + 4.375·10⁻⁷" does not define or cite 4.375e-7. It is v1's lower bound .07·(5e-5)/8 for Re 𝒫_I b_*. Repair: one sentence with a citation.
- **ES-2.** Notation overload; see blind H2.
- **ES-3 (§4, l. 481–490).** With the displayed rounded window b_*/r₁ ∈ (−.493, −.475) and |r₁| < 2.51e-5, the bound |mean| < 2.3e-7 would need (V_b)₁/r₁ ∈ (.48384, .48416). The actual (V_b)₁/r₁ ∈ [.483597, .483669] gives only |mean| ≤ 2.51e-5 × .00940 ≈ 2.36e-7 from displayed data. The stated bound therefore needs the unrounded ball (−.492307, −.475300), which yields [−2.12, 2.19]e-7. The (V_b)₁/r₁ enclosure is not displayed at all. Repair: display (V_b)₁/r₁ ∈ (.48359, .48367) and the unrounded b_*/r₁ ball.
- **OBS-1.** The disk-test constant 3 needs |r+tz| ≤ |r+z| + (1−t)|z|; the naive route gives 3 + δ.
- **OBS-2.** The controls `--weak-coercivity` and `--no-strip` are budget tripwires rather than mathematical failure modes. The paper discloses this.
- **OBS-3.** The 𝖻 arc boxes (H_t′ ∈ (.05, .0508), H_t″ ∈ (−.0334, −.0315), Φ‴ ∈ (−.90, −.86)) and β ± .000115 are imported premises from v1 and are hard-coded in `arc(1)`/`geometry()`. AUDIT.md states the imported proofs "are not reverified by hashing".
- **OBS-4.** v2 l. 388 does not say that |y−Y₀| ≤ .00015t and |q−Q₀| ≤ .00002 hold for every k in 𝖻. v1 (`(comp)` with e₀ = 3e-5 including .15δ) proves them uniformly, so `geometry()` is 𝖻-uniform.
- **OBS-5.** Several certified margins are below 0.1 % (listed in §6). They are valid because they are outward Arb comparisons against rational thresholds, but any future change of inputs will need re-certification.

---

## 8. UTC timeline (2026-12-19)

| UTC | Event |
|---|---|
| 04:16:32Z | START pins: `hashes/START_SHA256.txt`, `START_STAT.txt`, `START_UTC.txt` (20 files) |
| 04:16:37Z | PHASE A (blind) start: only `paper/main.tex` opened, read incrementally |
| 04:16–04:41 | blind scripts b1 (mpmath LE), b2 (Arb arithmetic, 117/120 with 3 analysed), b3 (sympy 55/55), b4 (dynamics) |
| 04:41:43Z | **BLIND FREEZE**: `blind/BLIND_VERDICTS.md`, `hashes/BLIND_FREEZE_SHA256.txt`, `blind/` made read-only |
| 04:41:47Z | PHASE B (unblinded) start; line-by-line reading of STATUS/HANDOFF/milestone/AUDIT and all of verify/* |
| 04:45:10Z | isolated replay started (`replay/recurrence/frontier_c_fgr_gamma_positive_v2`) |
| 04:47:52Z | u1 independent Arb: γ, integrals, (edge), Theorem 1 table, 20/20 |
| 04:48:49Z | replay finished: exit 0, 219 s, all checks passed |
| 04:50:11Z | PACKAGE 19/19 and INPUTS 24/24 `shasum -c` on the original target |
| 04:52:30Z–04:54:31Z | own 128/192-bit builds; controls 4/4 ×2; bogus flags rejected; `nm -u`; `cmp` vs cap.log |
| 04:55:11Z / 04:55:38Z | u2 Prop. 5 and arc recomputation (normal / `--opposite` analogue) |
| 04:55:49Z | own PDF rebuild; `cmp` identical |
| 04:58:02Z | END pins; START = END (`cmp`) for SHA-256 and stat; blind freeze re-verified; siblings 24/24 OK |
| 05:00:13Z | report drafting started |
| 05:02:52Z | report written; final re-check: target SHA-256 and stat still `cmp`-identical to START, siblings 24/24 OK |

---

## 9. START / END hash table (target `recurrence/frontier_c_fgr_gamma_positive_v2/`)

The mtimes are local time (UTC−5), as recorded by `stat`. `hashes/START_SHA256.txt` and `hashes/END_SHA256.txt` are byte-identical (both sha256 `8567dc77…7d8a`), and `START_STAT.txt` and `END_STAT.txt` are byte-identical. The target has no hidden files.

| File | Size | mtime | SHA-256 (START = END) | START→END |
|---|---|---|---|---|
| `HANDOFF.md` | 4548 | 2026-12-18T22:07:29 | `8537237c30915e087086b954deb97612b15950820952dc3f0d2c2bfb764f833e` | identical |
| `PACKAGE.sha256` | 1551 | 2026-12-18T22:08:21 | `b71c5ba0958201f4e710abad8905ecafe5a40fea39112e2f1a002dcb8a89c586` | identical |
| `STATUS.md` | 3231 | 2026-12-18T22:07:29 | `91534d177d74291ac6a67d1b718f713d2940839eb0f7aef44e9479d757ea476a` | identical |
| `milestone.json` | 6525 | 2026-12-18T22:08:21 | `28f8dd6f7dd3df8ce92eb98be92a370fbbeeb8ea3983a4a3fcbe6c99435c794e` | identical |
| `paper/main.pdf` | 422092 | 2026-12-18T22:06:42 | `49239ee0d9280a965d364fd4b80dc4753cd964736c3779a6a2e4ba6479a4a03c` | identical |
| `paper/main.tex` | 51155 | 2026-12-18T22:06:40 | `a50e5df474bfd40f560a649fe71c265d0b14f8e52f7ff5fc2066298e4c716051` | identical |
| `verify/AUDIT.md` | 7504 | 2026-12-18T22:08:05 | `1ec4b9d36b34bc1f0b3528ea1f181a65a7db5f46e851a4cbedcfdec735d7f3e7` | identical |
| `verify/INPUTS.sha256` | 2768 | 2026-12-18T22:06:10 | `eb2f6cea6bbf0831591b15aba9f23d2ddcb6a97c776ed829e435db1fe7f580cb` | identical |
| `verify/arc.h` | 3281 | 2026-12-18T21:44:47 | `dac6c51d2acb44dc4a97057cd8d9c36681c4f914547150a7a43b79d93e443391` | identical |
| `verify/balls.h` | 2852 | 2026-12-18T21:31:23 | `92cefe0ab3238f0fe6021c30fb7b1f41bc392f0355695051e4559c5b7187f837` | identical |
| `verify/build.sh` | 1036 | 2026-12-18T21:31:23 | `6e4eb8f06a4763c9f2cf50e2a673c37b5f49bef7b57723f36b138709db1d3f59` | identical |
| `verify/cap.log` | 1252 | 2026-12-18T22:06:40 | `c30154fdda7d46ba090817e860e220970701e652d7a5859c6dc7293388702c90` | identical |
| `verify/lift.dat` | 24154 | 2026-12-18T21:38:06 | `c67f7aec07a030296cfef4a33da7416d9712bd35e0a88d469a5802275e343589` | identical |
| `verify/phase.c` | 8830 | 2026-12-18T21:50:33 | `497f440f673f816b7f4d5b022ee4c3d7cc11f719d7ffef0efaf5b98dcf0f9882` | identical |
| `verify/profile.h` | 3191 | 2026-12-18T21:41:57 | `0c9de0063793f98740ee2e72a2462b745b319cb5aa7f9db250bde0e45c454725` | identical |
| `verify/replay.py` | 7331 | 2026-12-18T22:06:40 | `920d31f620b109eb8b5702001bb8138cda60b831867a1cdc20e3beb8ec388d54` | identical |
| `verify/reproduce.sh` | 550 | 2026-12-18T21:31:23 | `e61c4070bee73e4bb7d63bb4ccf3e43b67329ebc38e526c862dc64af564a7e15` | identical |
| `verify/response.c` | 18094 | 2026-12-18T22:06:40 | `4a1fc44241d24710b8831f574d77196072b3cd6cbb0c251291c72c26069d2fdf` | identical |
| `verify/trial.dat` | 23280 | 2026-12-18T21:31:23 | `90dc8a9fb1c169b95a5c829bf052d553283c679e5cdad264a238a98425347568` | identical |
| `verify/trial.h` | 1263 | 2026-12-18T21:50:33 | `a703a88d25df1d0244bba285bba40f30df8dd77e2cf37ed5df017ca9968ca3c1` | identical |

`cap.log` (`c30154fd…2c90`) has the same SHA-256 as the auditor's own `unblinded/out/cap_128.txt` and `cap_192.txt`. The rebuilt `unblinded/out/main_rebuilt.pdf` has the same SHA-256 as `paper/main.pdf` (`49239ee0…a03c`).

---

## 10. Audit directory map

- `env.sh`: single-thread and in-directory temp environment.
- `hashes/`: `START_*`, `END_*`, `BLIND_FREEZE_SHA256.txt`.
- `blind/` (frozen, read-only): `BLIND_VERDICTS.md`, `TIMELINE.txt`, `scripts/b1–b4`, `out/b1–b4`.
- `unblinded/`
  - `TIMELINE.txt`
  - `scripts/u1_geometry_trace_arb.py` (Arb) and `scripts/u2_prop5_arc_double.py` (independent method)
  - `out/`:
    - replay log: `replay_run.log`
    - checksum checks: `package_sha256_check.txt`, `inputs_sha256_check.txt`
    - own builds and controls: `cap_128.txt`, `cap_192.txt`, `controls_nm.txt`
    - independent recomputations: `u1_geometry_trace_arb.txt`, `u2_prop5_arc_double.txt`, `u2_prop5_arc_double_OPPOSITE.txt`
    - own PDF rebuild: `pdf_build.txt`, `main_rebuilt.pdf`, `main_rebuilt.log`
- `replay/recurrence/…`: isolated mirror (target plus the 24 inputs), left as run.
- `tmp/`: caches, the auditor's compiled binaries `tmp/bin/{phase,response}_{128,192}`, `hash_rows.md`.
