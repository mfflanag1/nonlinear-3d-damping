# Independent blind hostile cross-model audit: `frontier_c_fgr_sign_certificate`

**Target.** `recurrence/frontier_c_fgr_sign_certificate/`: the second-harmonic sign test for the pure Lane–Emden star.
- 25 files: 24 listed in `PACKAGE.sha256`, plus that inventory file.
- Author named in the brief: GPT-6.3-Astra max.

**Auditor.** Claude Opus 5.5 (`claude-opus-5-5`), running in the Claude Code CLI. This is a different model family from the author.

**Audit directory.** `recurrence/independent_audit_fgr_cert_20261218/`. Every output of this audit is inside it.

**Dates.** 2026-12-19 UTC (2026-12-18 US local).

**Protocol.**
1. **Phase A, blind.** Read `paper/main.tex` only, in 7 chunks of about 200 lines. Write independent scripts, then freeze and hash them.
2. **Phase B, unblind.** Line-audit all package code, run an isolated snapshot replay at 128 and 192 bits, and verify all hashes.

---

## 0. Verdict

**PASS: certificate confirmed within its stated scope.** No finding of class F, SG, LRG or FS.
- **4 ES:** documentation and wording only.
- **14 OBS:** auditor remarks.
- **1 auditor-side hygiene deviation, HYG-1:** outside the package, fully disclosed in §8. It does not affect the target.

What the package claims, and what this audit confirms:

* **Theorem 1 (1.2).** .064 < ω² < .08775. Every occupied orbit has Ω² ≥ .0987 + .695u + .5u², for 1 < k ≤ 1 + 10⁻⁴.
* **Theorem 1 (1.3).** (PV,V) ≥ .12‖V‖² on ker T for every λ ∈ [.505, .5925], which includes 2ω. Hence Z = ker P ∩ ker T = 0, and the outgoing response is unique.
* **Theorem 1 (1.4).** S = P + FT satisfies Re(SV,V) ≥ .10‖V‖² on the full space. The single trace test T S⁻¹(c − F b_*) + b_* is equivalent to Γ = 0.
* **Theorem 6 (8.2)–(8.3).** D_N ≤ 60h < 1 for h ≤ 1/64 (351 interior hats at h = 1/64), with explicit A_N and B_N and the conditional threshold (8.3).
* **Scope is honest.** s_N, the inequality s_N(1 − D_N) > A_N B_N, Γ > 0, B, C, eigenvector enclosures and any nonlinear statement all remain open. The paper, STATUS, HANDOFF, milestone.json, assembly.log and the final replay line all say so.

The main blind concern was whether τ, E and H₊ are uniform in λ inside each slab. **It is resolved in the package's favour.**
- **Code:** every λ-dependent enclosure is taken over the closed slab [λ₋, λ₊].
- **Probe:** shrinking the pole bracket to λ₊ alone breaks the inertia test, so the uniformity is load-bearing.
- **Paper text:** it never says this explicitly, which is ES-1.

An independent float model, written blind from main.tex alone, reproduces the package's rigorous inertia thresholds to about 10⁻⁴ (§6).

---

## 1. Finding-code rubric

| Code | Name | Definition |
|---|---|---|
| **F** | Fatal | A stated result is false, or its proof fails in a way that cannot be repaired without changing the claim. |
| **SG** | Substantial Gap | A step is missing or invalid, and repairing it needs a genuinely new argument or a materially stronger hypothesis. |
| **LRG** | Local/Repairable Gap | A step is missing or invalid, and standard tools repair it without changing any statement. |
| **FS** | Formula Slip | A wrong constant, sign, exponent or index in a formula that does not change any stated result. |
| **ES** | Editorial/Scope Slip | A defect in notation, wording, metadata, citation or scope description that affects no mathematical content. |
| OBS | Observation | An auditor remark. Not a defect; no action required. |

**Tally:** F 0 · SG 0 · LRG 0 · FS 0 · ES 4 · OBS 14.

---

## 2. Findings

| ID | Code | Location | Finding | Status / recommendation |
|---|---|---|---|---|
| ES-1 | ES | main.tex L448–452 (slabs, β₊); L537–541 (s_ij, e_ij); L750–785 (positive cover); L1219–1229 (pole brackets) | (1.3) is claimed for every λ ∈ [.505, .5925], so each slab's τ, E and H₊ must hold for all λ in that closed slab. The text fixes β₊ = λ₊²/4. It never says that the pole brackets z(a), the sin θ enclosures s_ij ± e_ij, and the d-ranges in Δ and (5.4)–(5.6) are taken uniformly over [λ₋, λ₊]. Section 9 says only "upper/lower frequency parameter". | **The code is uniform.** `measure()` (static.c L107) and `estimate()` (positive.c L91) pass the outward-rounded interval `lam = [λ₋, λ₊]`. `pole()` (orbits.h L150–168) uses `lam.h` for the lower bracket and `lam.l` for the upper. `bound()` uses `lam.l` and `lam.h` for d_lo and d_hi. `refined()` uses `lam.l` in D₁. `strip.c` uses all of [.505, .5925]. **Probe:** with a λ₊-only bracket, E falls from .0325 to .0030, but the inertia index at τ = .565 becomes 7 (fail). The uniformity is therefore load-bearing and correctly implemented. *Recommendation:* add one sentence stating slab-uniformity. |
| ES-2 | ES | L241–243 (u = 0 comparison < .14); L270–280 (𝒞̃ > 50e₀) | The domains of these two finite checks are implicit: the unit Bernstein box, (t, ξ) ∈ [0,1]² for 𝒞̃ and t ∈ [0,1] for the u = 0 quotient. Section 9 says only that "the second variable is ξ". | Both hold on the full boxes. multiplier.py certifies `coupled` on [0,1]² and `cutoff` on [0,1]. Blind chk_orbital_crossing certifies 𝒞̃ − 50e₀ > 0 on [0,1]² (301 boxes) and that the u = 0 comparison quotient is < .14 on [0,1] by Sturm (grid max .1268). *Recommendation:* state the boxes. |
| ES-3 | ES | throughout | Heavy symbol overloading (listed below this table). | Cosmetic; no ambiguity survived a careful reading. |
| ES-4 | ES | L66, L1107, L1245–1256; verify/AUDIT.md | The paper's Replay paragraph documents only 128-bit and `--with-inputs`. The `--higher` (192-bit) mode exists in replay.py and is documented in STATUS.md and AUDIT.md, but not in the paper. AUDIT.md names Python 3.15 as the test platform. | Doc mismatch only. This audit replayed with Python 3.10.14 and every recorded byte matched. *Recommendation:* mention `--higher` in §9. |
| OBS-1 | OBS | (2.6) L304–310; trial.c | The package's own enclosure of the signed trial integral is **−3.01187777711e-7** (128 bit) and −3.01187777744e-7 (192 bit). It meets the stated "below −3/10⁷" with 1.19e-9 to spare. | Only the sign is used (ω² < .08775), and it is robust. The blind independent Arb enclosure gives −3.2288e-7 at 32768 cells and is already negative at 8192. The non-rigorous central value is −2.08e-6. |
| OBS-2 | OBS | Table §4; Lemma 3 | Certified margins are thin. Row 5925: (PV) margin .0008, (S) margin .00039. M(0,4) ≥ 4.32031 against the 4.32 claimed (3.1e-4). M(1,1) ≤ 2.07108 against the 2.08 claimed. τ budgets exceed the rigorous inertia thresholds by only 6–9·10⁻⁴. | All margins are certified. There is little slack for future perturbations of the model. |
| OBS-3 | OBS | L410ff (regularity); L687–702 (principal value, Fredholm); §6 (boundedness of F near a_c); L405–408 (reality of C[V] and of the trace data) | These are qualitative sketches or assertions. | No numerical constant depends on them. The .12 and .10 constants do not use ‖F‖, and HANDOFF says so too. Acceptable for a research draft. |
| OBS-4 | OBS | L1194 "This curvature is positive throughout"; orbits.h `slope()` L75–79 | `slope()` uses the range [Ŵ′(x), Ŵ′(z)], which needs Ŵ″ > 0 on s ≤ 16. The package does not run this as a separate check. | It follows from the certified signs: 'decrease' gives Q₀ > 0; 'plus'/'minus' give H₀ ≥ −d₀/4 and H₀ ≥ Y₀^{5/2} − d₀/2 (L164–165); Y > 0 on the mesh is CHECKed via `root()`. Blind chk_profile_poly also certifies Ŵ″ − 55e-6 > 0 on t ≤ 16/29 exactly. |
| OBS-5 | OBS | orbits.h L13 | `_Static_assert((-1L>>1)==-1)` guards arithmetic shift for `long`. `dn()` and `up()` shift signed `__int128`, which is implementation-defined in C11 and arithmetic in clang/GCC. | Portability only. crosscheck.c exercises 4096 signed pairs, including negative operands, against Arb, and all pass. |
| OBS-6 | OBS | replay.py L117–119 | At 192 bits the replay compares only the 14 table rows. The trial and strip lines are enforced only through the programs' exit status. | Independent 192-bit run (§7): the 4 strip lines are identical, and the trial line differs only in the 11th digit and stays negative. |
| OBS-7 | OBS | replay.py L106–109 | `-lm` is linked, but `nm -u` shows **no libm symbol imported** by any of the five binaries. FLINT/Arb internals are trusted, as for any Arb-based CAP. | — |
| OBS-8 | OBS | L781–783; Lemma 3 proof L616–682 | Finite inequalities are delegated to code; for example, "The sums in positive.c give the last table column". | This is standard for a CAP proof. Section 9 specifies the computations completely, and the code matches them line by line (§5). |
| OBS-9 | OBS | Thm 6; L1086–1101 | At h = 1/64 only the first Schur inequality, D_N < 1, is useful. With the stated bounds there (A_N ≤ 24.89, B_N ≤ 4.25 + ‖Q_N c^#‖, D_N ≤ .9375), the sufficient condition s_N(1 − D_N) > A_N B_N would need s_N > 24.89·4.25/.0625 ≈ 1.7·10³. | The paper claims exactly D_N < 1 and gives (8.3) only as a conditional design estimate (h = 2⁻²⁰ → .015). Honest. |
| OBS-10 | OBS | Cor 5 (L934–955); [four], [six], [radial] | Corollary 5 is conditional on [six, Thm 9]. The imported results [four, Lemma 3], [four, Thm 6], [six, Thm 9/10] and [radial] were not re-audited here. | Their numbering was checked read-only: [six] Thm 9 is "A necessary condition for small tunings", [six] Thm 10 is "A sufficient inequality and error budget", [four] Lemma 3 is the coupled lower comparison and [four] Thm 6 is the exact spatial lift. All four input hashes match INPUTS.sha256. |
| OBS-11 | OBS | Abstract, §§8–10, STATUS, HANDOFF, milestone.json | The scope disclosure is accurate and consistent across all documents. | See §10. |
| OBS-12 | OBS | milestone.json | `lane_id` is a historical provisional identifier, with `base_revision: 0`, `unfiled: true` and review status "pending". | The package itself flags that this needs reconciliation. Per rule (3) no registry action was taken. |
| OBS-13 | OBS | L204 | "These facts extend to the small vacuum interval used below": no vacuum interval is visibly used, since the s-mesh stops at 16 < R². | Harmless. |
| OBS-14 | OBS | verify/AUDIT.md | The test platform is stated as Python 3.15. Here, Python 3.10.14 (miniforge), FLINT 3.6.0, Apple clang 17.0.0, pdfTeX 1.40.29/TL2026 and Poppler 26.02.0 reproduced every recorded byte. | Evidence of toolchain robustness. |

**ES-3: overloaded symbols.**
- *z:* a frequency in §2, but the arc z(a) from §3 on.
- *X:* the field space, but also X_a = a².
- *B:* the source field, but also B_b = b².
- *G:* the trial multiplier, but also Z₁ − X in (5.5).
- *ξ:* u/y, but also 1 − √(1−p₁).
- *H:* W″, but also H_b, H_z, H₊ and the test field H.
- *D:* the transport operator, but also D₀, D_*, D₁ and D_N.
- *F:* the Barta multiplier, but also the trial F = A − C and the correction operator.
- *A:* N′D₀ − N D₀′, but also the trial A and A_N; 𝒜 is the Antonov functional.
- *k:* the polytropic index, but also k ∈ [0,2] and (arcsin √p₁/ξ)².
- *y:* the profile, but also the test y ∈ Y and ‖f − f_h‖.

---

## 3. Result-by-result verdicts

The numbering follows the compiled PDF: six numbered results and 34 equations.

| Result | Content | Phase A (blind, main.tex only) | Phase B (code + replay) | Verdict |
|---|---|---|---|---|
| **Thm 1, (1.2)** frequency | .064 < ω² < .08775 | Barta identity (2.3) re-derived symbolically. The lower bound comes from the uniform Barta quotient. The upper bound comes from trial (2.5)–(2.6). Moment identities I_j and J_j, the k-law factors 1.0003 and A²/4000, and the constant 29^{5/2}/2 were all checked. | trial.c implements (2.6) term by term. Package bound: −3.0119e-7. Blind Arb: −3.2288e-7. | **Verified** (OBS-1) |
| **Thm 1, (1.2)** orbits | Ω² ≥ .0987 + .695u + .5u²; max over u = 0 of Ω² < .142; only m = 1 resonates; the arc | Orbital polynomial certified on [0,1/2]×[0,1] (489 boxes) and [1/2,1]×[0,1/4] (515 boxes). Profile signs certified; the u = 0 comparison quotient is < .14 on [0,1] by Sturm (grid max .1268, information only). | multiplier.py: exact Bernstein, with the same two half-strips and the overstated-bound control rejected. | **Verified** |
| (2.1) profile | ‖y − Y₀‖ ≤ 5e₀t, etc. | H₀² − Y₀⁵ bounds (degree 24) certified exactly; e₀ budget 5d₀/4 + 10⁻⁴·3/20 = e₀ exact. Float profile deviation 1.61e-5·t against 1.5e-4·t. | 'plus'/'minus' Bernstein signs. | **Verified** |
| **Thm 1, (1.3)** HS norm | ‖T‖²_HS ≤ 4π | Follows from Lemma 3. Float estimate ≈ 1.02–1.10. | strip mass upper bound 7.6318 ≤ 8. | **Verified** |
| **Thm 1, (1.3)** coercivity | (PV,V) ≥ .12‖V‖² on ker T, for every λ ∈ [.505,.5925] | Parseval split 2/(1−d²) = 2m + 2Δ re-derived; the negative part (d > 1) is dropped. All table rows re-assembled exactly: worst row .8792 → .1208. | All 14 rows replayed; uniform in λ (ES-1). | **Verified** |
| **Thm 1** Z = 0 and existence | P − iT*T is bijective | Im part forces TV = 0, then PV = 0. Fredholm index 0 (sketch). | — | **Verified** (OBS-3) |
| **Thm 1, (1.4)** full space | S = P + FT, Re(SV,V) ≥ .10‖V‖²; single trace test | j-correction (6.1)–(6.2) algebra re-derived; thin strip 8·11·4·10⁻⁵ = .00352; worst row .89961 < .9 → .10039. Trace test ⇔ Γ = 0 derived. | assembly.py checks exactly, including the scalar fixture. | **Verified** (OBS-3) |
| **Lemma 2** (4.2)/(4.3) | Baseline enclosure | P1 projection f_h = U_h′ − U_h/r and orthogonality checked. Interval-Poincaré √24·h/π; the absorption 101·24h²/π² < τ; the unit-pair bound < .0002. E_raw via Cauchy–Schwarz. | static.c is exactly (4.5): mass, load and Hankel blocks, a −I/8 trace border, and the Haynsworth/Sylvester count (6 negatives). | **Verified** |
| (4.4) weight | (15/4)·1.0003·(y_j − u)₊^{1/2} m(u) | B(3/2,k+1) ≥ 2/3 − 2k/5 (B′(1) = −.1814); 8πc_*k ≈ .42213 ≤ .423. | `terms()`: 150045/40000, d± partial fractions, v/q recurrences (mpmath-checked). | **Verified** |
| **Lemma 3** | M_B > 1/10; the strip lies in 1 < b < 4; (5.3) ≤ 8; ‖g_b − g_z‖ ≤ 11 √(1−d) | −H′ formula, D_* identity, monotonicity of D_*, left sums; the movement constant 99.9 ≤ 121. Float: min M_B .161, M(0,4) 4.3310, M(1,1) 2.0708, strip mass ≈ 3.67. | slopes.h and strip.c match. Certified M_B ≥ .10144, M(0,4) ≥ 4.32031, M(1,1) ≤ 2.07108, mass ≤ 7.6318. | **Verified** (OBS-2, OBS-4) |
| (5.4) coarse movement | ‖g_b − g_z‖² ≤ (1−d)(3π/2)(1 + 5M/b²) | Cumulative-angle identity, tangent bound, 2(1 − cos s) ≤ 3s/2 (the slack's interior minimum, at s = π − arcsin(3/4), is ≈ .117 > 0). | positive.c `move` = (5.4)/(1+d), with d lower-bounded. | **Verified** |
| (5.5)–(5.6) close turns | D₁, the bracket with .172, .193, 1 + log(10/p₁) and 10H_z² D₁ (a/b)(G/Z₁) | .172 ≥ 3 − 2√2; .193 ≥ 1/(3√3); 1 + k ≤ 10/p₁; (z − b)²/G ≤ ξ²G/Z₁; ξ²/δ ≤ D₁ from M_B ≥ 1/10. | `refined()` matches term by term: p_* upper (z_hi, b_lo, X_hi); G_lo; 3.31 + .70n; H_b and H_z upper. | **Verified** |
| (5.2) excess | ∫ Δ ‖g_b − α g_z‖² dν ≤ H₊ | Δ ≤ 3d²/((4−d²)(1−d²)) from m ≥ (1 − d²/4)⁻¹. Float true excess .0925–.1065. | positive.c bounds .2804–.3146. Corners: n upper, d range, regression k ∈ [0,2] or k = 0 or 1 − a/b. | **Verified** |
| §6 | j-correction, F, thin strip | Derived; F boundedness is a sketch. | — | **Verified** (OBS-3) |
| **Prop 4** (7.1)–(7.3) | One forced solve, direct and dual tests, compressed test 25/3 | r = r₀ + T S⁻¹(F + iT*) r; 10√(4π); the 25/3 = 1/.12 projection argument. | assembly.py scalar fixture (Γ = 0 ⇔ test = 0; reversed or omitted corrections detected). | **Verified** |
| **Cor 5** | Restriction on small tunings | Conditional on [six, Thm 9], as stated. | Cross-reference numbering checked. | **Verified as conditional** (OBS-10) |
| **Thm 6** (8.1)–(8.4) | D_N ≤ 60h < 1 (h ≤ 1/64, 351 hats); A_N; B_N ≤ 34√h + ‖Q_N c^#‖; (8.3) threshold .015 at h = 2⁻²⁰ | All constants re-derived for h = 2⁻⁶ … 2⁻³⁰: D_N/h ≈ 57.0, B_N/√h ≤ 32.52; 884 = 26·34; threshold .0147542. | assembly.py `constants()`: exact. | **Verified** (OBS-9) |
| §9 | CAP specification | Every constant noted blind. | The code matches the text exactly (§5). | **Verified** (ES-4) |
| §10 / scope | Contract audit, open items | Honest. | Consistent with STATUS, HANDOFF, milestone.json and the logs. | **Verified** (OBS-11) |

---

## 4. Exact assembly (from the replayed cap.log; budgets as in the paper's table)

| 10⁴λ₊ | τ | E budget (raw) | H₊ budget (raw) | τ + E + .0002 + H₊ | (PV,V) margin | 1.01(τ + 4E/3) + H₊ + .00352 | Re(SV,V) margin |
|---|---|---|---|---|---|---|---|
| 5175 | .334 | .027 (.026204) | .315 (.314631) | .67620 | .32380 | .69222 | .30778 |
| 5300 | .348 | .027 (.026647) | .310 (.309303) | .68520 | .31480 | .70136 | .29864 |
| 5425 | .368 | .028 (.027588) | .304 (.303055) | .70020 | .29980 | .71691 | .28309 |
| 5550 | .396 | .029 (.028505) | .298 (.297315) | .72320 | .27680 | .74053 | .25947 |
| 5675 | .434 | .030 (.029594) | .292 (.291910) | .75620 | .24380 | .77426 | .22574 |
| 5800 | .488 | .032 (.031113) | .287 (.286093) | .80720 | .19280 | .82649 | .17351 |
| 5925 | .565 | .033 (.032491) | .281 (.280443) | **.87920** | **.12080 ≥ .12** | **.89961** | **.10039 ≥ .10** |

Further exact checks, all independently true:
- 24h²/π² · (1 + E/τ) < .0002 at h = 1/128.
- 101·24h²/π² < τ.
- .505² < 4·.064 and .5925² > 4·.08775, so the slabs cover [2√.064, 2√.08775].

---

## 5. C/Arb code audit (every line of every proof file was read)

| File (lines) | Function(s) | Computes (paper ref) | Rounding / corner / float audit | Verdict |
|---|---|---|---|---|
| balls.h (1–61) | `integer…divide`, `root`, `positive_part`, `hull`, `upper`, `lower`, `add_error`, `rounded`, `poly`, `Y0`, `Y`, `Q0`, `start` | Arb helpers. Y = Y₀ ± 5e₀t and Q₀ = −2A/(29D²), per (2.1). | `divide` CHECKs that 0 ∉ y. `root` CHECKs y ≥ 0. `rounded` uses lbound+FLOOR or ubound+CEIL, with a 2⁶² check. Single-thread setting is CHECKed. No float. | ✔ |
| trial.c (1–58) | `moments`, `moment`, `main` | (2.6) upper sum over 32768 cells. I₀, I_j, J_j recurrences (L326–333). ρ hull [y_lo^{5/2} − 1.5e-5, y_hi^{5/2}]. ⟨G²⟩_k hull. Var and ⟨(1−ξ)G′²⟩ scaled by 1.0003. Vacuum cells skipped. | Moments are monotone in z, so endpoint hulls are valid. For z ≤ 1e-7 the values lie in [.999999,1] (checked). Each cell is rounded up before summing, and the sum is CHECKed negative. The control `lower-target` (.087) is rejected. | ✔ |
| orbits.h (1–168) | `dn`, `up`, `quo`, `dl`, `du`, `isqrt`, `enclosed`, `sub`, `by`, `rsqrt` | 2⁻⁴⁰ fixed-point interval arithmetic (L1173–1182). | Floor and ceil are in the correct directions for all signs. `isqrt` is verified by x² ≤ q < (x+1)². `fit()` checks range, and `-ftrapv` traps overflow. Wrong corners: none. | ✔ (OBS-5) |
| orbits.h | `init_orbits`, `star`, `slope`, `ends`, `shift`, `curvature` | Ŵ and Ŵ′ tables on the 1/2048 mesh up to 16. True H ± 1.75e-5. Taylor step with H range ± 55e-6. Second differences widened by 27.5e-6. Node correction with ∂ₛQ ≤ 1/6 in absolute value. Intersection with [U, L]. | First differences of Ŵ are only intermediates; every true quantity is a widened second difference. **Blind check B11 confirmed.** Relies on H decreasing and convex with H′ ≤ 1 in absolute value (stated L197–203 and checked blind) and on Ŵ″ > 0 (OBS-4). | ✔ |
| orbits.h | `flight`, `sinphase`, `wave`, `pole` | M over an orbit box from two corners. Cumulative fractions: lower = lo/(lo + hi_rest). Sine reflection. Phase bracketing. Pole bisection to 2⁻¹⁶. | Q decreases in X, s and B, so the corners are correct. Each pole endpoint is certified individually, so the bisection is monotone-safe. λ enters as an interval (ES-1). | ✔ |
| slopes.h (1–31) | `slope_min` | M_B lower bound (Lemma 3 proof L617–641). | μ = (1/6)·lower bound of −H′(B) uses .999·p/4 ≥ 4995/8000. D_* is taken at the upper corner and Q^{−3/2} at the lower corner. Left sums are valid because (1+t)Q^{−3/2} increases in x. | ✔ |
| strip.c (1–29) | `main` | (5.3) mass, M(0,4) > 4.32 and M(1,1) < 2.08 for λ over all of [.505,.5925]. | n/d_b ≤ .846·M(B−X)LU/.0505, with all upper endpoints; the b cancels. The control `inflate-slope` (> 1/8) is rejected. | ✔ |
| static.c (1–128) | `terms`, `base`, `traces`, `index_at`, `measure` | (4.4) moments at y_j = upper bound of Y(r_j²/29). P1 mass, load and Hankel blocks. Trace couplings s_ij(1/r_{j+1}, −1/r_j). E_raw = 8 Σ e²/(h j(j+1)). Bordered LDLᵀ. | Moments increase in y, so an upper y_j is valid. m(u) is monotone in β, so β₊ is valid. Pivots are sign-separated, and n == 6 is CHECKed. The control `omit-traces` is rejected. | ✔ |
| positive.c (1–124) | `weight_bound`, `remaining`, `refined`, `bound`, `estimate` | (5.2) cover by 1/32 squares. Weights a/r over ζ cells. Regression k ∈ [0,2], or k = 0, or 1 − a/b. (5.6) via `refined`. (5.4) via `move`. Δ factor 3d²/(4−d²). | All monotonicity directions check out (p_*, G, H_b, H_z, a/b, G/Z₁, d_lo and d_hi). Each upper bound is rounded up. A circular-d ≥ 1 row stops the a-loop. A partial last square counts as a full one. | ✔ |
| crosscheck.c (1–41) | diagnostic | 4096 signed dn/up/dl/du/isqrt pairs checked against Arb. Model curvature lies inside `curvature()`. Displaced +1/50 rejected. | Diagnostic only; no proof role. | ✔ |
| multiplier.py (1–111) | `Poly`, `bern`, `split`, `certify`, `recalled`, `test` | Exact-Fraction tensor Bernstein positivity on the 11 polynomial families listed in §9. | Rational arithmetic, de Casteljau midpoints, alternating axes. A nonpositive corner raises an error. Overstated target +.01 is rejected. | ✔ |
| assembly.py (1–102) | `rows`, `cap`, `constants`, `forcing_control` | Exact rational assembly of 7 slabs (§4). Paper-table string match. All scalar constants (π ∈ [3.14, 22/7]; log 10 < 2.31 and log 2 < .70 by partial sums). Mutations: index, endpoint, oversize. | Exact. | ✔ |
| replay.py, reproduce.sh, build.sh | — | Inventory/receipt check, byte checks with 1-byte corruption controls, single-thread env, package-local scratch, 3-pass TeX with warning regex. | Sound. 192-bit compares rows only (OBS-6). | ✔ |

**Global checks.**
- **Floats:** grep for `double`, `float`, `math.h` and libm calls across all C/H files finds none; the only two hits are comments (positive.c L49 "log", orbits.h L105 "floor").
- **libm:** `nm -u` on all five binaries shows **no libm imports**. The imports are only arb/arf/flint, libc I/O and compiler-rt `__divti3`/`__udivti3` (128-bit integer division).
- **Build:** `-Werror` with 0 warnings under Apple clang 17.0.0.
- **Threads:** `flint_set_num_threads(1)` is CHECKed in every program.

**Zero unrigorous float steps, zero wrong-corner enclosures, zero libm calls, exact formula match to main.tex.**

---

## 6. Independent check summary

**Phase A (blind; scripts frozen at 02:20:43Z; all single-threaded).**

| Script (blind/) | Engine | Scope | Result | Package value |
|---|---|---|---|---|
| chk_profile_poly.py | SymPy exact Sturm + python-flint root isolation | D₀ > 0, Y₀′ < 0, D₀ − 8tN > 0, Y₀(1) < −1/500, H₀² − Y₀⁵ two-sided (deg 24), Y₀(1/2) + 5e₀ < 1/4, Ŵ″ − 55e-6 > 0 on s ≤ 16, y > .1 on r ≤ 4, the R bracket | ALL PASS | multiplier.py signs agree |
| chk_orbital_crossing.py | flint arb 128-bit + Sturm | Orbital bound on both half-strips (489 + 515 boxes); F, F_t and F_tt > 0; u = 0 comparison quotient < .14 by Sturm (grid max .126797); 𝒞̃ − 50e₀ > 0 on [0,1]² (301 boxes); auxiliary bounds | ALL PASS | 'orbit', 'coupled', 'cutoff' and so on pass |
| chk_trial.py | flint arb 128-bit, separate implementation | (2.6) upper sum | **−3.2288e-7** (32768 cells); −2.4e-8 (8192); −3.98e-7 (131072) | −3.01188e-7 |
| chk_arith.py | arb + exact Fraction | 128 scalar claims, including all table rows and all Thm 6 constants for h = 2⁻⁶ … 2⁻³⁰ | ALL PASS | assembly passes |
| chk_identities.py | SymPy symbolic + mpmath (50 digits) | (2.3), W″, σ², the Jacobian, J², D_*, I_j/J_j, static.c recurrences, m(u), cell matrices, the Bernstein formula, the Green kernel, the angle identity, the beta law, c_* | ALL PASS (22) | — |
| chk_cap_float.py | numpy/scipy float (**not rigorous**) | Profile; M(0,4); M(1,1); max over u = 0 of Ω²; min(Ω² − L₀); min M_B; per-slab a_c, E and τ* | M(0,4) = 4.3310, M(1,1) = 2.07079, max Ω² = .1264, min(Ω² − L₀) = .0014, min M_B = .161. τ*_B (slab-range) .3336/.3476/.3675/.3952/.4337/.4875/.5641; τ*_A (λ₊ only) up to .5757. | M(0,4) ≥ 4.32031, M(1,1) ≤ 2.07108, M_B ≥ .10144; τ = .334…​.565 |
| chk_excess_float.py | float (**not rigorous**) | True pole excess; ‖T‖²_HS; strip mass; movement ratio | Excess .0925–.1065; HS 1.02–1.10; mass ≈ 3.67; ratio ≤ 1.14 | H₊ ≤ .2804–.3146; HS ≤ 4π; mass ≤ 7.632; bound 11 |

**Phase B hostile probes** (scratch copy of static.c in `scratch/mut/`; the package itself was never modified).

| Probe | Result | Blind prediction |
|---|---|---|
| Minimal passing τ, slab 5175 | fails .33337, passes **.33338** (table .334) | τ*_B = .3336 |
| Minimal passing τ, slab 5550 | fails .39507, passes **.39508** (table .396) | τ*_B = .3952 |
| Minimal passing τ, slab 5925 | fails .56406, passes **.56407** (table .565) | τ*_B = .5641 |
| λ₊-only pole bracket, slab 5925 | E = .003005; index **7 at τ = .565 (fails)**; passes from **.57577**. Same τ with the slab-range bracket: index 6, E = .032491 (= cap.log). Record: `replay/probe_lambda_plus_only_tau565.txt` | τ*_A = .5757 > .565 |

The blind float model, built from the paper text alone, agrees with the rigorous bordered-matrix thresholds to within 3·10⁻⁵ – 2.2·10⁻⁴. This is direct independent evidence that static.c implements exactly the paper's (4.5), and that slab-uniform midpoints are essential (ES-1).

---

## 7. Replay record

**Snapshot.**
- `replay/snapshot/frontier_c_fgr_sign_certificate/` is a `cp -R` of the package. Its 25 hashes were identical to the pinned start hashes before and after both runs.
- The 4 contextual inputs were copied to the matching relative paths, and their hashes were verified against the original siblings.

**Run 1** (02:35:01–02:35:18Z, exit 0): `sh verify/reproduce.sh --with-inputs --higher`.
- Run under `nice -n 10` with single-thread environment variables.
- Took 16.9 s wall and 15.05 s user CPU; max RSS 63 MB.

**Run 2** (02:37:54–02:38:10Z, exit 0): `sh verify/reproduce.sh --higher`, the exact requested flags.
- Output is identical to run 1 except for the absent `--with-inputs` line.
- `cc` resolved to the same CLT clang binary (`/var/db/xcode_select_link` → CommandLineTools) through a symlink in `scratch/bin`, with SDKROOT set. This bypasses the xcrun shim (see HYG-1).

| Replay check | Result |
|---|---|
| Inventory and receipt (24 files plus PACKAGE.sha256), before and after | agree |
| `--with-inputs`: 4 contextual hashes + operative contract text | agree |
| multiplier.log, assembly.log | byte match; one-byte mutation rejected |
| 128-bit CAP tables vs cap.log | **byte match** (trial, 4 strip lines, 7 inertia rows, 7 excess rows) |
| 192-bit | **all 14 interval rows identical** |
| crosscheck.log at 128 and 192 bits | byte match |
| Negative controls at both precisions | `lower-target`, `inflate-slope` and `omit-traces` rejected (exit 2 with the expected CHECK) |
| PDF rebuild (3 passes, SOURCE_DATE_EPOCH) | **byte-identical**; SHA-256 90370f28…bc29dda5; 16 pages, 6 results, 34 equations |
| TeX logs (independently re-run via build.sh in the snapshot, then removed) | 0 warnings, overfull, underfull, missing-character, undefined or `!` lines in main.log and passes 2–3. The one case-insensitive "warning" substring is the `infwarerr` package banner. 20/20 fonts embedded. |

**Independent direct-clang 192-bit run** (`replay/cap_192bit_direct.log`):
- All 14 rows and the 4 strip lines are identical to cap.log.
- Trial: `[-3.01187777744e-7 +/- 5.89e-20]`, against `[-3.01187777711e-7 +/- 2.23e-20]` at 128 bits.

**The 14 interval rows** (identical at 128 and 192 bits):

| Slab | inertia index | 1000τ | 10⁶E | 10⁶H₊ | of which movement |
|---|---|---|---|---|---|
| 5050–5175 | 6 | 334 | 26204 | 314631 | 95989 |
| 5175–5300 | 6 | 348 | 26647 | 309303 | 95344 |
| 5300–5425 | 6 | 368 | 27588 | 303055 | 92611 |
| 5425–5550 | 6 | 396 | 28505 | 297315 | 91995 |
| 5550–5675 | 6 | 434 | 29594 | 291910 | 92170 |
| 5675–5800 | 6 | 488 | 31113 | 286093 | 88936 |
| 5800–5925 | 6 | 565 | 32491 | 280443 | 86875 |

**Scalars:**
- M_B ≥ 0.101442122918.
- Strip mass ≤ 7.63180679088.
- M(0,4) ≥ 4.32031076607.
- M(1,1) ≤ 2.07108329364.

**Hash checks:** every entry of PACKAGE.sha256 equals the pinned start hash, and milestone.json evidence digests equal the inventory, as checked by `package()`.

---

## 8. Isolation and hygiene

| Rule | Compliance |
|---|---|
| (1) Nothing outside the audit dir; target read-only; no /tmp files | Target: 25/25 SHA-256 and full stat (mtime, size, mode) identical at start and end. Target, paper/ and verify/ directory mtimes (01:18:15Z, 01:15:33Z, 01:17:19Z) predate the session (01:46:03Z), so nothing was created or deleted. TMPDIR pointed at `scratch/tmp` for every command. The package's own scripts also point HOME, TMPDIR, XDG_CACHE_HOME, TEXMF* and CLANG_MODULE_CACHE_PATH at package-local directories (reproduce.sh L9, build.sh L7–9, replay.py L139), which in the snapshot lie inside the audit dir. The scratchpad and /tmp were not used. **Exceptions are disclosed below (HYG-1, HYG-2).** |
| (2) No git | No git command was run. |
| (3) No registry or shared file | No registry, handoff or memory file touched. The CLAUDE.md research-handoff instruction was overridden by this rule. |
| (4) Start/end hashes | Table below. `diff hashes/start_hashes.sha256 hashes/end_hashes.sha256` is empty. |
| (5) Single-thread, low CPU | All runs used OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1 and `nice -n 10`. FLINT threads = 1 is CHECKed by the package. The longest job was the blind float excess model (32.6 s); the package replay took 15.05 s user CPU. |
| (6) main.tex in chunks of about 200 lines, with notes after each | 7 chunks (L1–200, 200–399, 399–598, 598–797, 797–996, 996–1155, 1155–1300) → blind/notes_01…07. |

**HYG-1 (auditor-side deviation, outside the package).**
- **What changed:** the macOS per-user xcrun lookup cache `/var/folders/5w/…/T/xcrun_db` (the OS per-user temp dir, not /tmp and not the project tree). Its mtime moved from 2026-12-18 11:58:31 local to **02:34:42Z**, and its size went from 2642 B to 2798 B.
- **Cause:** my independent `nm` build in `scratch/build/` invoked `/usr/bin/cc`, the xcrun shim. That shim writes its cache to the per-user DARWIN_USER_TEMP_DIR regardless of TMPDIR. I had wrongly assumed it honoured TMPDIR.
- **The package replay did not touch it:** run 1's stat (02:36:17Z) still shows 02:34:42Z.
- **Containment:** every later compile, including replay run 2, used the identical clang binary directly. The cache stat was unchanged at every later check.
- **Not undone:** the file holds only tool-path lookups. Removing or rewriting it would be a further external write.
- **Other changes:** a read-only scan (`hashes/external_write_scan_after_replay1.txt`) found no other change attributable to this audit. The other recent entries belong to OS daemons and apps.

**HYG-2 (harness-side, disclosed).** The Claude Code harness stores the stdout of background tasks in its own session directory under `/private/tmp/claude-501/…`. Replay run 1 was started as a background task. All of its output went into `replay/`; only the line `exit=0` reached the harness's task log.

**Pre-blind disclosure.** Before Phase A began, I read the rubric legend (lines 44–54) of the unrelated sibling audit `independent_audit_c1_integrability_20261218/REVIEW_C1_INTEGRABILITY.md`.

**Start/end SHA-256 of the target** (full 64-hex values are in `hashes/start_hashes.sha256` and `hashes/end_hashes.sha256`; start 01:46:08Z, end 02:45:09Z, re-verified at 02:48:45Z and finally at 02:52:31Z, see §9):

| File | Start | End | |
|---|---|---|---|
| `HANDOFF.md` | `24a297bd394ae846…1b85f14e` | `24a297bd394ae846…1b85f14e` | identical |
| `PACKAGE.sha256` | `5420dd37a22da7a4…1c23ca0a` | `5420dd37a22da7a4…1c23ca0a` | identical |
| `STATUS.md` | `e9e051d5356c9dbd…7bc2362b` | `e9e051d5356c9dbd…7bc2362b` | identical |
| `milestone.json` | `bbfe931f1bed4f1c…4f0d87bc` | `bbfe931f1bed4f1c…4f0d87bc` | identical |
| `paper/main.pdf` | `90370f28f90ff8ab…bc29dda5` | `90370f28f90ff8ab…bc29dda5` | identical |
| `paper/main.tex` | `782d2cc774308a91…478cd0ea` | `782d2cc774308a91…478cd0ea` | identical |
| `verify/AUDIT.md` | `99b2132b9b683892…7a685929` | `99b2132b9b683892…7a685929` | identical |
| `verify/INPUTS.sha256` | `a6d4e9101738c474…034b7681` | `a6d4e9101738c474…034b7681` | identical |
| `verify/assembly.log` | `fb9cc89c3ff5399f…7702912c` | `fb9cc89c3ff5399f…7702912c` | identical |
| `verify/assembly.py` | `a8593adce836f993…0cc0446d` | `a8593adce836f993…0cc0446d` | identical |
| `verify/balls.h` | `2fd64fc6212c82e3…5a957acc` | `2fd64fc6212c82e3…5a957acc` | identical |
| `verify/build.sh` | `6e4eb8f06a4763c9…db1d3f59` | `6e4eb8f06a4763c9…db1d3f59` | identical |
| `verify/cap.log` | `17a91d77c18d83b8…5c00899a` | `17a91d77c18d83b8…5c00899a` | identical |
| `verify/crosscheck.c` | `f7aab3b6e6863b9a…c9d41517` | `f7aab3b6e6863b9a…c9d41517` | identical |
| `verify/crosscheck.log` | `800aa3256b151a7a…5eefe6c2` | `800aa3256b151a7a…5eefe6c2` | identical |
| `verify/multiplier.log` | `f6261378950717aa…cbc89646` | `f6261378950717aa…cbc89646` | identical |
| `verify/multiplier.py` | `85e7fdc8599d1894…d0585200` | `85e7fdc8599d1894…d0585200` | identical |
| `verify/orbits.h` | `d9ca840311f56064…2234a219` | `d9ca840311f56064…2234a219` | identical |
| `verify/positive.c` | `1bb32608e4e8e608…11532959` | `1bb32608e4e8e608…11532959` | identical |
| `verify/replay.py` | `6f0ba2e4c630f86d…433e14a0` | `6f0ba2e4c630f86d…433e14a0` | identical |
| `verify/reproduce.sh` | `e61c4070bee73e4b…564a7e15` | `e61c4070bee73e4b…564a7e15` | identical |
| `verify/slopes.h` | `9c236e6d175a902e…b3203dce` | `9c236e6d175a902e…b3203dce` | identical |
| `verify/static.c` | `07852001be0474c9…8bfbc5c3` | `07852001be0474c9…8bfbc5c3` | identical |
| `verify/strip.c` | `7d8fdf520e3984df…67c406da` | `7d8fdf520e3984df…67c406da` | identical |
| `verify/trial.c` | `a1342d0a81a198db…c347e397` | `a1342d0a81a198db…c347e397` | identical |

**Blind-freeze integrity.**
- All 23 files listed in `blind/FROZEN_BLIND.sha256` (every file in `blind/` except the manifest itself) verify against it.
- None has been modified since the freeze.
- sha256(FROZEN_BLIND.sha256) = `872b2e9a594b99937a703d4aa3412f43fad33f4d74ccf21e4ebd35633c27e7c4`, as recorded at freeze time.

---

## 9. UTC timeline

| UTC | Event |
|---|---|
| 2026-12-19T01:46:03Z | Session start; audit dir confirmed absent |
| 2026-12-19T01:46:08Z | Audit dir created; SHA-256 and stat of all 25 target files pinned |
| 01:46:08–01:46:29Z | Pre-blind read of the rubric legend only (sibling audit, L44–54) |
| **2026-12-19T01:46:29Z** | **PHASE A (BLIND) begins**: paper/main.tex only, in 7 chunks |
| **2026-12-19T02:20:43Z** | **PHASE A FROZEN**: 23 blind files hashed (FROZEN_BLIND.sha256) and set read-only |
| **2026-12-19T02:20:48Z** | **PHASE B (UNBLIND) begins**: STATUS, HANDOFF, milestone.json, verify/* |
| 2026-12-19T02:34:30Z | Read-only snapshot created and verified; INPUTS.sha256 verified on the original siblings |
| 2026-12-19T02:34:42Z | (HYG-1) xcrun_db updated by the scratch `nm` build through /usr/bin/cc |
| 2026-12-19T02:34:52Z | Independent compile: 0 warnings, no libm imports |
| 2026-12-19T02:35:01Z – 02:35:18Z | Replay run 1: `--with-inputs --higher`, exit 0 |
| 2026-12-19T02:36:17Z – 02:36:58Z | Hygiene checks (xcrun_db stat; read-only external-write scan) |
| 2026-12-19T02:37:32Z – 02:37:38Z | Direct-clang 192-bit runs (no xcrun) |
| 2026-12-19T02:37:54Z – 02:38:10Z | Replay run 2: `--higher`, exit 0 |
| 2026-12-19T02:38:36Z – 02:38:56Z | Hostile τ and λ₊-only probes |
| 2026-12-19T02:39:51Z | Independent TeX build-log inspection (build.sh, `.dev` removed afterwards) |
| 2026-12-19T02:43:03Z | Cross-reference checks; report drafting |
| 2026-12-19T02:45:09Z | End hashes and stat of the target: identical to start |
| 2026-12-19T02:48:45Z | Post-write re-verification: target SHA-256 identical (25/25), stat identical; blind freeze 23/23 OK; xcrun_db unchanged since 02:34:42Z |
| 2026-12-19T02:51:09Z | Fact-check of the report against the saved logs; λ₊-only probe at τ = .565 re-run (existing scratch binary, no compile) to save its record |
| 2026-12-19T02:52:31Z | **Final re-verification:** target SHA-256 identical (25/25), stat identical, 0 target entries newer than the start pin; snapshot pristine; blind freeze 23/23 OK (0 modified after freeze); xcrun_db unchanged since 02:34:42Z. Audit closed. |

The full timeline is in `TIMELINE_UTC.md`.

---

## 10. Scope alignment

**Proved, with the computer assistance re-verified here:**
- the frequency interval and orbital bound (1.2);
- uniform coercivity .12 on ker T for every λ ∈ [.505, .5925], and hence Z = 0 and the unique outgoing response;
- the corrected operator bound .10 on the full space, and the single-trace equivalence;
- D_N ≤ 60h < 1 with explicit A_N, B_N and the conditional threshold (8.3).

**Not proved, and correctly disclosed as such by the package:**
- any lower bound on s_N;
- s_N(1 − D_N) > A_N B_N;
- Γ > 0 (strict positivity of the prescribed forcing coefficient);
- exact cancellation, and universal exclusion of small phase-C¹ cancellation tunings (Corollary 5 is conditional on [six, Thm 9]);
- enclosures of B, C, c^#, a first eigenvector or the augmented Gram matrix;
- a nonlinear amplitude equation, convergence, all-time confinement, and the fixed-launch decision.

No document of the package claims more than this. The receipt is unfiled and its review status is "pending".

---

## 11. Audit artifacts

- `blind/`: notes_01…07, BLIND_FINDINGS.md, 7 scripts with logs, FROZEN_BLIND.sha256 (all read-only).
- `hashes/`: start and end SHA-256 and stat, the blind-freeze copy, the xcrun_db stat before and after, the external-write scan.
- `replay/`:
  - replay_with_inputs_higher.log/.stderr and replay_higher.log/.stderr;
  - cap_192bit_direct.log;
  - probe_tau_thresholds.txt, probe_lambda_plus_only_tau565.txt;
  - nm_imports.txt;
  - texbuild_dev.out, texbuild_main.log;
  - inputs_check_original.txt, snapshot_hashes.sha256;
  - snapshot/: a pristine copy of the package.
- `scratch/`: binaries, the probe source `scratch/mut/static_probe.c` (a modified copy, **not** part of the package), the clang symlink and an empty tmp.
- `TIMELINE_UTC.md`, and this report.
