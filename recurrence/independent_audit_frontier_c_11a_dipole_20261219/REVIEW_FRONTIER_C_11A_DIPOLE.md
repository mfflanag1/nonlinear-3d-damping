# REVIEW — Frontier C package 11A: arbitrary-order beats and the principal dipole

**Target (read-only throughout):** `recurrence/frontier_c_arbitrary_order_beats_and_dipole/`
(20 files: 19 entries of `PACKAGE.sha256` plus the manifest itself; 3 directories).

**Auditor:** Claude Opus 5.5 (`claude-opus-5-5`). This is a cross-model, hostile, blind-first audit.

**Run:** 2026-12-20 00:03:39Z – 02:41Z UTC (19 December local).

**Audit directory:** `recurrence/independent_audit_frontier_c_11a_dipole_20261219/`. All outputs are here and nowhere else.

---

## 0. Verdict at a glance

| | |
|---|---|
| **Severity counts (final)** | **F = 0 · SG = 0 · LRG = 0 · FS = 0 · ES = 5** (4 found blind, 1 in Phase B). |
| (a) **Theorem 11** (principal dipole, zero cap) | **VERIFIED.** No dipole eigenmode exists for 0<\|ω\|≤w₁, in any magnetic order, for every 1<k<7/2 tested (k = 1.001 … 3.49). Every break attempt failed: k→1⁺, k→7/2⁻, the radial limit J→0, the circular limit, ω→0 (translation gauge), ω→w₁ (edge), band-edge identification, and an independent Galerkin eigenvalue test. Embedded modes (\|ω\|>w₁) are outside scope, as the paper says. The all-degree corollary rests on Shot 10B Theorem 12. That theorem is pinned, and its content was checked. |
| (b) **3D non-rigid beat train, m = 1…5** | **VERIFIED.** Checked: T_δ = c_b δ^{−1−5b} log(1/δ) with c_b = c₀b, the quadratic-irrational selection, the Prop 6 axial blocks, all bootstrap exponents, the absolute fitted gap ≥ cδ^{1+b}, and one common compact phase box on [0,T_δ]. The negative controls fail as they should. The 10B estimates used are EXT. |
| (c) **4D off-plane smooth plateau** | **VERIFIED.** This covers the Neumann action, the contour, the tail, the near-radial chart, and α₀>0 on actual Lane–Emden stars. The scope is stated honestly: prescribed field only, with no nonlinear Poisson matching. |
| Mechanical replay | `sh verify/reproduce.sh --with-inputs` passes in an isolated mirror. It checks 19+8 hashes, the closed inventory, the receipt, and logs that reproduce byte for byte. The PDF is **byte-identical** (`cmp`, plus a second independent build). **0 final TeX warnings.** It checks 16 results, 47 labeled equations, and 34 pages. No stray `.replay.*`, `.build`, `.work` or `__pycache__` remained. |
| Live diagnostics | Mutation testing: 7 of 7 targeted mutants of `exact.py` and `numeric.py` fail, and both unmutated copies reproduce the package logs byte for byte. |
| Integrity | START = END for all 20 files: SHA-256, size, mtime and mode, plus all 3 directory stats. It was pinned twice, at 02:25:34Z and 02:35:03Z. The 8 inputs matched at 3 separate times. |
| **Rung 7** | **Declared OPEN** in the paper (main.tex L189), STATUS, HANDOFF and the receipt, and checked in the PDF text by replay. **No overclaim found.** |

---

## 1. Protocol actually followed

1. **START pin** (00:03:55Z): the SHA-256 and `stat` (size, ns-mtime, mtime, mode) of every target file and directory went into `hashes/START_*.txt`. A /tmp baseline went into `hashes/TMP_BASELINE_*`.
2. **Phase A, strictly blind** (00:04Z – 02:19:22Z).
   - Only `paper/main.tex` and its `\input` closure (beats, lift, plateau, dipole, and cosine, which dipole L451 inputs) were opened. Every line was read, in chunks of about 250 lines or fewer, with a note appended to `blind/BLIND_NOTES.md` after each chunk. There were 11 chunks.
   - Fresh single-threaded scripts were run: D1–D6c, listed in §12. Verdicts went into `blind/BLIND_VERDICTS.md`.
   - **Freeze:** the 33 files under `blind/` were hashed into `hashes/BLIND_FREEZE_SHA256.txt`, whose own sha256 is `60dd7efd…8813`. They were re-verified 33/33 OK at 02:33Z.
3. **Phase B, unblinded** (02:20Z on).
   - Read STATUS, HANDOFF, milestone.json, AUDIT.md, every `verify/*` file, PACKAGE.sha256 and INPUTS.sha256.
   - Built an isolated mirror at `replay/recurrence/…` (the target plus the 8 inputs, at mirrored relative paths) and ran the replay with `--with-inputs`.
   - Ran an independent rebuild and `cmp`, a TeX-log scan, mutation controls, and three unblinded probes (PB1–PB3).
4. **END pin:** `hashes/END_*.txt` at 02:25:34Z and `hashes/END2_*.txt` at 02:35:03Z, the latter after the last access to the target. Both were compared by `cmp` against START.

---

## 2. Severity taxonomy (fixed blind, before the package glossary was seen)

| code | meaning |
|---|---|
| **F** | Fatal: a numbered result is false, or its proof cannot be repaired without changing the statement. |
| **SG** | Serious gap: a proof step is missing or wrong and needs a substantial new argument. The statement may still be true. |
| **LRG** | Local repairable gap: a missing or incorrect local step that a short argument within the paper's framework repairs. |
| **FS** | Fixable slip: a wrong constant, formula, sign or reference that does not change the conclusion once corrected. |
| **ES** | Editorial slip: notation, wording or presentation only. No mathematical content is affected. |
| EXT | Not a defect. The item rests on an external input, here Shot 10B or the all-index draft (`geom`). |
| SCOPE | Not a defect. A limitation the package states itself. |

---

## 3. Findings

| id | where | finding | severity | repair |
|---|---|---|---|---|
| ES-1 | main.tex L102 (Thm 1) | The constant `c` in `≥ cδ^{1+b}` is not among the constants quantified at L77 (b₀, c₀, λ₁, λ₂, κ). | ES | Add `c>0` to the list at L77. |
| ES-2 | passim | Notation is overloaded. κ is the frequency-shift coefficient in Thm 1 and Prop 2, but κ = Δ/2π at dipole L81. h is the launch cutoff (lift), the binding energy (dipole) and the scaling parameter (plateau). | ES | Rename locally. |
| ES-3 | dipole.tex L12 (Thm 11) | "w₁ = min(Ω_r − Ω_φ)": the minimum is attained only at the h = 0 last circle, which lies outside the open support of f*. *Phase B corroboration:* 10B Thm 12, as pinned, writes "min … **on the closed occupied label domain**". 11A drops that qualifier. | ES | Add "on the closed occupied label domain", or write inf. |
| ES-4 | lift.tex L5–6 | Fixes "M₁=100, N=140, r=(1,1) in Proposition beat:formal" and later invokes Thm 5. The rectangles must be the ones chosen in the proof of Thm 5 (quadratic-irrational ratio). That choice is compatible, but it is not named. HANDOFF L7 says it implicitly ("rectangle masses are chosen close enough … quadratic irrational"). | ES | Cite the Thm 5 choice at L5. |
| **ES-5** (Phase B) | verify/exact.py L105; verify/numeric.py L78–91 and AUDIT.md L12 | Two package diagnostics are vacuous as written. Neither enters a proof. Details follow the table. | ES (verify presentation only) | (i) Replace the tautology with a computation. (ii) Vary εl, or vary ε at fixed l, and fit the exponent. |

**ES-5, details.**

- **(i) The frame-weight check is a tautology.** The assertion `assert 2*F(1,2) == 1 and F(1,2) != 1` is arithmetically true by construction. Yet the log prints "paired frame weight=1" as if something had been checked. The substantive question, unit weight versus the "extra half" that AUDIT.md says was corrected, *is* answered independently. In the auditor's blind D4, the translation mode is an exact eigenvector, λ₁(K₀,E) = 1 to 2.4e-7, which is only consistent with unit weight.
- **(ii) The "paired model" sweep cannot detect scaling.** It runs l ∈ {100, 500, 2500} at *fixed* εl = 0.18, so the three printed rows are algebraically identical. PB3 measured a relative spread of 7.7e-15. The "diagnostic of scaling" therefore cannot see any scaling law. It certifies one number:

  (c²/4 − J₂(2c)/2)/c⁴ = 0.08299656 ≈ 1/12 − c²/96, using the closed form coefficient(c) = −J₂(2c)/2, which matches to 4e-17.

  Control: with ε held fixed instead, the same ratio moves 0.0830 → 0.0753 → 0.0122.

**Not counted (checked and dismissed in Phase B):**

- **N1. Apparent conflict between 1.375 and 1.3808.** In exact.py, the `.66` bound is `.5 + 1.375·1.46/(4·3.1415)`. numeric.py's "angular chord" average is 1.380819 > 1.375. These are different quantities:
  - 1.375 is the sine-tangent constant, sin(2πz) ≤ 1.375(1−z) (cosine.tex L130–136).
  - 1.3808 is the chord majorant of E((1−Cz′)₊ g*(z′)), which must be ≤ C = 7/5 (cosine.tex L94–104).

  Blind D3's chord contributions [1.10643, .223538, .0508553] sum to 1.380823, which matches numeric.py's 1.380819 to quadrature accuracy. There is no conflict.
- **N2. Corner reduction in the curvature table** (dipole.tex L370–375). Both the paper and exact.py evaluate only the four (b,t) endpoint pairs. PB3 certifies with exact rationals every hypothesis the reduction needs, on both enclosure regions:

  | hypothesis | + region | − region |
  |---|---|---|
  | K(ξ) > 0 | min .04 | min .3125 |
  | q > 0 | min 1.45 | min 1.27 |
  | d = t_l − 3 + m_l > 0 | min 1.95 | min .86025 |
  | linear d-coefficient 18+m+18ξ−24b−12(3−m)/5 | min 5.8128 | min 3.8108 |

  The bounds are also correctly ordered. With b inflated by 2.5×, the coefficient goes negative, so the check is not vacuous. The reduction is valid.
- **N3. The "Started 15 December 2026, 04:09 UTC…" line** in main.tex L177 and STATUS L18 is not a dating error. It is the verbatim line 3 of the campaign contract, which replay.py requires in both files.
- **N4. The shift bound differs between blind and package.**
  - Blind: 0.0353082, from the paper's rounded moment bounds with 1/π.
  - exact.py: 0.035788, from exact moments 203/3200, 43/512, 37/6400, 133/15360, with 7/22 < 1/π.

  Both exceed .035, and the difference is rounding. The ".036 rejected" control holds.
- **N5. λ < .5 is not re-checked by any package script.** It appears at dipole L303. The scripts are diagnostics only. Blind D3 certifies λ ≤ .49181.
- **N6. STATUS says "Neither numerical quadrature nor computer-assisted bounds enter."** This is accurate in that every displayed bound is an exact rational or binomial identity. In practice, though, reproducing the eight Bernstein minima needs exact computer algebra. Blind D3 and exact.py did so independently, with identical values. This is a wording note on STATUS, not the paper, and readers may weigh it differently.

---

## 4. Theorem 11 — the break attempts (a)

| attack | method | result |
|---|---|---|
| Exact identities of Lemmas 12–16 | D1 (sympy, 58 checks) | All hold. |
| Every pointwise claim on actual Lane–Emden profiles, 17 indices k ∈ [1.001, 3.49] | D2 (38 claim families); D2b (40-digit deep orbits); D2c (outer-orbit e² scaling); D2d (exact central series) | 0 violations. Thinnest margins: bar(u) − m = +2e-12 at k=1.001 (tangent as k→1⁺); div1(circ) +3.4e-6; κ−½ +8.5e-5. |
| Every printed constant, table and polynomial certificate | D3 (arb at 200 bits, plus exact rationals; 132 checks) | All hold. Thinnest margins: listed in the "D3 thinnest margins" note after the table. |
| **k → 1⁺** (k = 1.001, 1.05) | D2, D2d, D3, D4 | Holds. min ℛ(3/4) − 31/20 = +.2317; min ℛ(1) − 3/2 = +.019. |
| **k → 7/2⁻** (k = 3.45, 3.49) | D2, D2c, D3 symbolic in p; D4 up to k = 3.45 | Holds. Outer-orbit slacks of about 1e-10 at k = 3.49 are resolved at e ≥ .01, with min slack/e² = +1.59e-6. The gap w₁ → 0 as k → 7/2, but the theorem holds at every k < 7/2. |
| **Radial limit J→0** (e→1) and **circular limit** (e→0) | D2 e-grid .01 … .999; D2b and D2c near-circular scaling | Holds. The near-circular slack is ∝ e², with a positive coefficient. |
| **Band coverage** n Ω_r ± Ω_φ versus the open gap | D2 resonance sampling, n ≤ 6 | The lowest edge equals the w₁ formula at every k. The continuum covers [w₁, ~7.3] without holes. Phase B: pinned 10B Thm 12 states the positive degree-one part is [w₁, ∞). |
| **Translation zero mode / centre-of-mass gauge** (ω→0) | D1, D4 | ψ = M/r² = μr is the exact static mode (ker 𝒜 = span b₁). D4 gives λ₁(K₀,E) = 1 to 2.4e-7. The restriction to the zero orbit-average subspace is exact. The plane argument is logically correct: K_ω ≥ E on span{ψ,b}, and K_ω < E on the W₁-orthogonal hyperplane. |
| **Independent eigenvalue test** (none of the paper's inequalities used) | D4 Galerkin: energy form including the exterior 2Rψ(R)²; exact translation mode plus 19 log-mapped Chebyshev modes; K_ω from orbit Fourier coefficients | λ₂(K_ω,E) ≤ 0.4275 < 1 for ω ∈ [0, w₁] at k ∈ {1.001, 1.05, 1.3, 1.5, 2, 2.5, 3, 3.45}, and λ₁(ω) > 1 and increasing. **No eigenmode.** The sharp constants are about 6× better than the analytic ones. The analytic constants are valid but conservative. |
| Embedded modes (\|ω\| > w₁) | — | **SCOPE.** Every such ω resonates with occupied orbits. The paper (dipole L19–20) and HANDOFF ("No gap argument here excludes an embedded resonance") say so explicitly. |
| "No nonradial degree admits an eigenfrequency in an open positive gap" | Phase B: read pinned 10B | **EXT, resolved.** 10B Thm 12 ("All-index band overlap") says that for l ≥ 2 the continuum covers every positive frequency, so "a nonradial discrete mode in an open positive gap could only be a dipole". The corollary follows logically from Thm 11. |

**D3 thinnest margins** (from the certificate row above):

| quantity | value | bound |
|---|---|---|
| B₁(2+3B₂) | 3.85519 | 3.85 |
| λ | ≤ .49181 | .5 |
| β = 23/40 test | 3.8000 | 3.8095 |
| dχ/dθ | .407204 | 1/2.46 = .406504 |
| angular bound | .65975 | .66 |
| C* | 1.549 | B* = 1.55 |

For the last row, the true supremum of the displayed U-function is 1.52431, and 1.524 × 1.016 = 1.5484 < 1.549.

**Verdict (a): VERIFIED. ES-3 applies; SCOPE: embedded modes; EXT: 10B Thm 12, now confirmed in the pinned input.**

---

## 5. Result-by-result verdict table (16 numbered results, all 47 labeled equations)

| # | label | labeled equations | blind verdict | Phase B cross-check | **final** |
|---|---|---|---|---|---|
| Thm 1 | main | (vp), (field) | VERIFIED; EXT; ES-1, ES-2, ES-4 | STATUS checklist rows 6–7 ("finite horizon", "finite train") match the statement. exact.py's fifth-clock and larger-dipole conversions for m = 6, 13, 41 match D5 D12–D15. | **VERIFIED** (ES-1, 2, 4; EXT) |
| Prop 2 | beat:formal | (beat:choice), (beat:shift), (beat:defect), (beat:straight), (beat:shear) | VERIFIED; EXT (10B Lemma 4) | exact.py projection 4/7, with the 1/2 control, matches D5. 10B Lemma 4 is "Spectral separation", the pinned match. | **VERIFIED** |
| Thm 3 | beat:stability | (beat:assumptions), (beat:rough), (beat:zero), (beat:lin), (beat:full), (beat:tan), (beat:split), (beat:c), (beat:taylor), (beat:weighted), (beat:sylvester) | VERIFIED (structure and exponents; analytic estimates consistent) | No package script. (M₁−12)/4 ≥ 22 and N−11 ≥ M₁+2 were checked blind only. | **VERIFIED** (structure, exponents) |
| Prop 4 | beat:fourth | (beat:barrier), (beat:largel), (beat:packet) | VERIFIED | exact.py fourth longitude coefficient 1/4 matches D5. numeric.py's paired model has a degenerate sweep (ES-5 ii). Its single value matches the closed form. AUDIT.md: the proof uses the actual compressed kernel. | **VERIFIED** (ES-5 concerns the diagnostic) |
| Thm 5 | beat:five | (beat:dio), (beat:fiveest), (beat:gen), (beat:regular), (beat:regoff), (beat:reduced), (beat:dyadic), (beat:roughhom) | VERIFIED; negative controls fail correctly | The HANDOFF rectangle masses are chosen for a quadratic-irrational ratio, matching blind. | **VERIFIED** |
| Prop 6 | beat:shearres | (beat:axial) | VERIFIED | No package script. HANDOFF lists the Prop 6 resonances as an open question, consistent with the honest scope. | **VERIFIED** |
| (proof of Thm 1) | lift | (init), (block), (budget), (bootfield), (carrier), (fulltrack) | VERIFIED bookkeeping; EXT | exact.py (100−22)/4 > 17 and 140−17 > 102 match D5 (19.5; 123 ≥ 102). HANDOFF's ε^{102} after an ε^{−17} loss matches blind. Each 10B citation (Lemmas 2, 3, 7, 8, 10, §8) resolves to the right pinned result (§9). | **VERIFIED** (EXT) |
| Lemma 7 | tests | (weakQ) | VERIFIED | No package script. Blind D6b. | **VERIFIED** |
| Thm 8 | off | (neumann), (tail) | VERIFIED | numeric.py contour vs. real cuts agree to < 2e-7. Tail → −4/25 = −n·An/4, error ratio about 4, matching D6 (3.974 → 3.9996). | **VERIFIED** |
| Lemma 9 | fastact | (action), (contour) | VERIFIED | numeric.py checks both sides of the separatrix and the planar action. exact.py checks Neumann conservation, with the single-term control. Both match D6. | **VERIFIED** |
| Cor 10 | prescribed | — | VERIFIED (prescribed-field scope) | STATUS: "Self-consistent return and nonlinear Poisson matching remain open." | **VERIFIED** (SCOPE) |
| **Thm 11** | **dip:main** | — | **VERIFIED**; ES-3; SCOPE; EXT | numeric.py's LE edges agree 4/4 with the blind integrator (PB1; max rel. dev. 5.8e-5 in H at p=4.5, from printing). The 10B Thm 12 content is confirmed. ES-3 is corroborated. | **VERIFIED** |
| Lemma 12 | dip:shift | (dip:avg), (dip:circ) | VERIFIED | HANDOFF's "second shift 23/40 … p ≤ 14/5" matches D3 (3.8000 < 3.8095). | **VERIFIED** |
| Lemma 13 | dip:div | (dip:nu), (dip:tangent) | VERIFIED (thin margins) | exact.py's curvature table has the same 8 Bernstein minima as D3 B′ (.842809, 20.373454, .801003, 16.433334, 1.235825, 5.717308, .962369, 1.010365). The lower-barrier residual coefficients (−2338, …, −1138) match D3. The branch moments and the .035 shift (N4) and the corner reduction (N2) were certified. | **VERIFIED** |
| Lemma 14 | dip:cos (cosine.tex) | — | VERIFIED (thin margins) | exact.py's radius minorant 3237/320000 ≥ .01 supports .6675. (4/21)·43.3 < 8.25 matches D3 (8.24762). .65975 < .66 matches D3. numeric.py's chord 1.380819 matches D3 (1.380823) and is < 7/5 (N1). | **VERIFIED** |
| Lemma 15 | dip:static | — | VERIFIED | No package script. Blind D1, D2, D3 (section D), D4. | **VERIFIED** |
| Lemma 16 | dip:dyn | — | VERIFIED | exact.py's endpoint table passes at 1.524 and fails at 1.52, matching D3 (max 1.52306 at X=2.56). 1.524·1.016 < 1.549 < 31/20 matches D3 (1.548384). numeric.py's sampled divisor max 1.43285 < 1.549. The unit frame weight is corroborated by D4 (ES-5 i). | **VERIFIED** |
| — | (dip:bar), (dip:signs) | 2 | VERIFIED numerically; EXT | Phase B: the Pohozaev primitive giving t/p + 2m/(p+1) > 1 and ṫ > 0 is in the proof of pinned 10B Lemma 2. The barrier B₀ = 3−3t+59t²/(137−99t+38t²) with H_c < 7/9 is in the proof of 10B Thm 12. Both are exactly as cited at dipole L45–46. | **VERIFIED** (EXT, resolved) |

Equation count: 2+5+11+3+8+1+6+1+2+2+2+2+2 = **47**. This equals replay.py's mechanically checked count. The theorem-label order replay.py checks matches the blind numbering exactly.

---

## 6. (b) Beats and (c) plateau, in brief (detail in `blind/BLIND_VERDICTS.md`)

### (b) Beats

- **Prop 2.**
  - B₂ = −2u₁u₂J⁻¹z(1−z²)cos(2θ₂−2θ₁).
  - ν_{i,2} = −κλ_{3−i}, with κ = (4/7)∫u₁²u₂²J⁻²dμ.
  - The bracket, the 4/7 projection and the resonant coefficients −(8/7)λ₂u₁u₂²/J² and −(8/7)λ₁u₁²u₂/J² hold to 2e-14 (D5).
- **Thm 5, Diophantine selection.** α = 1+√2/40000 lies in [1.000028572, 1.000047621]. Its exact continued fraction has preperiod 2, period length 8992 and maximum partial quotient 56568. The minimum product of convergents is 2.17e-2 ≫ 3.1e-10.
- **Negative controls:**
  - a rational ratio gives exact resonance;
  - a Liouville ratio gives inf 0;
  - N = 4 gives 3.68 L₀, below the needed 3.8 L₀;
  - N = 140 gives 3.991 L₀.
- **Final exponents:** 16ε^{−22}, ε^{−17}, (M₁−22)/4 = 19.5, N−17 ≥ M₁+2.
- **Horizon:** T_δ = S/δ = c₀ b δ^{−1−5b} log(1/δ). Energy drift is o(1) through T_δ, which gives **one common compact box {E ≤ e_b} on [0,T_δ]**.
- **Fitted force gap:** 𝓕 = δε\|cos((ν₁−ν₂)τ)\| + O(δε³) ≥ cδ^{1+b}, rotation-invariant, with translations controlled through the first moments.

### (c) Plateau

- 𝓡 = N/D (Cauchy–Binet) is conserved to 3e-12.
- 𝒥² = R² + q·Aq + n·An/2 + O(R⁻²), with error ratios tending to 4.000.
- Tail: P/w₀ = −(α/4) n·An + O(R⁻²).
- Adiabatic mean of ∂_a𝒥: mean/rms = 2.8e-4, against 0.44 for the control ∂_aH.
- Two rotating quadrupoles make tr A² vary (3.13–5.12); a single quadrupole, as control, keeps it constant.
- Near-radial chart on actual LE stars: α₀ > 0 for k ∈ [1.001, 3.49] and h ∈ [.002, .95]. α₀ → 0 only through T → ∞, as h → 0 with k → 7/2.
- Cor 10 is for a *prescribed* field, as stated.

---

## 7. Phase B mechanical verification

**Hashes on the originals** (02:21:10Z): 19/19 `PACKAGE.sha256` entries OK, and 8/8 `INPUTS.sha256` entries OK (`logs/hashcheck_originals.log`). The inputs were re-verified 8/8 at 02:26:55Z and at 02:35:03Z.

**Receipt** (PB3, on the originals): `milestone.json` evidence matches 18/18. It shows unfiled = true, base_revision = 0 and review.status = pending. The lane id was also checked by replay.

**Mirror.** `replay/recurrence/` holds the 20 target files plus the 8 inputs, copied with `cp -p` at mirrored relative paths. The copies verify 27/27 against the manifests.

**Replay** (02:21:30Z → 02:21:33Z). The command was `sh verify/reproduce.sh --with-inputs`, run serially in the foreground with exit 0. Its verbatim output (`logs/replay_with_inputs.log`):

```
Checked 19 package hashes and closed inventory.
Checked 8 read-only inputs and the full contract line.
Checked pending receipt and all evidence hashes.
Reproduced exact diagnostics and controls.
Reproduced numeric diagnostics and controls.
Pages:           34
Page size:       612 x 792 pts (letter)
Clean final TeX log.
Byte-identical PDF. Rendered 34 pages. Checked 16 results, 47 labeled equations.
Mechanical checks passed. Independent mathematical review pending.
```

**Post-replay checks.** The mirror tree and all 28 file hashes are identical to their pre-run state. There are 0 `.replay.*`, `.build`, `.work`, `__pycache__` or `.pyc` files, and 0 new /private/tmp entries.

**Independent rebuild** (02:23Z). `verify/build.sh` was run into a separate scratch copy, `texcheck/.build`. The resulting `main.pdf` is **byte-identical** to `paper/main.pdf` by `cmp` (sha256 `a9a9a92b…0b7e`).
- A broader scan of the final `main.log` (case-insensitive: warning, underfull, overfull, missing character, undefined, rerun, multiply defined, `^!`) finds only package-name lines. **0 warnings.**
- Passes 2 and 3 have 0 warnings. Pass 1 has the expected first-pass warnings.
- The toolchain is pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026), Poppler 26.02.0 and Python 3.10.14.
- The logs are kept in `logs/texcheck/`, and the scratch copy was then removed.

**Liveness of the diagnostics** (PB2, `logs/PB2_mutation_controls.log`). Mutants were made from the mirrored copies only:

| mutant | result |
|---|---|
| baselines | `exact.py` and `numeric.py` stdout byte-identical to `exact.log` and `numeric.log` |
| M1: projection 4/7 → 1/2 | fails ✔ |
| M2: curvature margin .84 → .843 (true minimum .842809) | fails ✔ |
| M3: endpoint 1.524 → 1.523 (true 1.5231) | fails ✔ |
| M4: shift .035 → .0358 (true .035788) | fails ✔ |
| M5: radius .01 → .0102 (true .0101156) | fails ✔ |
| M6: tail target −4/25 → −5/25 | fails ✔ |
| M7: chord window 1.38 → 1.381 (true 1.380819) | fails ✔ |

The margins are therefore tight, and the checks are live.

**PB1** (`logs/PB1_…`). numeric.py's Lane–Emden integration (RK4) agrees with the blind DOP853 integrator at p = 2.5001, 2.8, 3.5, 4.5:

| quantity | max rel. dev. |
|---|---|
| r₀ | 1.4e-7 |
| H | 5.8e-5 (at H = .0048; this is printing) |
| w₁ | 9.9e-6 |

**Diagnostics-to-paper map.** Every item in exact.py and numeric.py is mapped to its result in §5, together with the matching blind evidence. No package diagnostic contradicts any blind result.

---

## 8. Blind-vs-unblinded diff

| item | blind (frozen 02:19:22Z) | unblinded | status |
|---|---|---|---|
| Counts | F0 SG0 LRG0 FS0 ES4 | F0 SG0 LRG0 FS0 **ES5** | +1 ES (ES-5, verify presentation only). **No blind verdict changed.** |
| Prediction 1: Thm 11 claimed for the open gap and edge only, all 1<k<7/2, embedded modes excluded | predicted | STATUS L12 says "for the entire index range … Embedded spectrum above the edge is outside this conclusion". HANDOFF: "No gap argument here excludes an embedded resonance." | **confirmed** |
| Prediction 2: Rung 7 open, no overclaim | predicted | main.tex L189, STATUS L3, HANDOFF and receipt summary all say "remains open". The checklist rows say "finite horizon" and "finite train only". replay.py checks the PDF text. | **confirmed** |
| Prediction 3: the scripts certify 3.85, 1.549 vs 1.55, .66, λ<.5 | predicted | exact.py certifies L = 3.85, 1.524·1.016 < 1.549 < 31/20, and .5 + 1.375·1.46/(4·3.1415) < .66. STATUS names 1.549 < 1.55 as the narrowest margin. **λ < .5 is not re-checked by the scripts** (N5). | **confirmed except λ** |
| Prediction 4: INPUTS pins the 10B package (source, status, handoff, campaign contract) | predicted | It does: `frontier_c_alltime_negative_witness/{paper/main.tex, STATUS.md, HANDOFF.md}` and `angle_time/notes/CONTRACT.md`. It also pins `geom` (3 files) and `nonradial_embedded_exclusion/paper/main.tex`, the latter "consulted for context" (AUDIT.md L7). | **confirmed (plus geom and a context pin)** |
| EXT items (10B Lemmas 2, 3, 4, 7, 8, 10; §§2–4, 8, 10; Thms 1, 11, 12) | uncheckable blind | Every citation resolves to the right pinned result, with matching content (§9). The 10B proofs themselves were not re-audited. | **resolved as citations** |
| Unit weight / the "extra half" (AUDIT.md) | blind D4: translation eigenvalue λ₁ = 1 to 2.4e-7 | AUDIT.md says an earlier draft kept an extra ½, and the manuscript uses unit weight | **independently corroborated** |
| ES-3 (min vs inf) | blind finding | 10B Thm 12 uses "min … on the closed occupied label domain" | **corroborated** |
| HANDOFF review hints | — | "curvature polynomial, the two tangent continuations, the codimension-one argument at the endpoint": all three were already covered blind (D3 B′, D3 B and C, the plane argument). The corner reduction was added in Phase B (N2). | **covered** |

---

## 9. External dependencies (EXT) and scope (SCOPE)

`\bibitem{ten}` is Shot 10B, which is pinned as `../frontier_c_alltime_negative_witness/paper/main.tex`. It has one shared theorem counter, and its results are numbered by the auditor as follows:

| # | 10B result | short title |
|---|---|---|
| 1 | Thm 1 | main |
| 2 | Lemma 2 | Strips and charts |
| 3 | Lemma 3 | Angular regularity |
| 4 | Lemma 4 | Spectral separation |
| 5 | Prop 5 | res |
| 6 | Thm 6 | stable |
| 7 | Lemma 7 | Signed block estimate, with "a₁>0" |
| 8 | Lemma 8 | Budget, with "α₀>0" |
| 9 | Lemma 9 | strain (§8) |
| 10 | Lemma 10 | Two-time Newton bound |
| 11 | Thm 11 | Swept actions (§10) |
| 12 | **Thm 12** | **All-index band overlap** (§11) |
| 13 | Prop 13 | line |
| 14 | Thm 14 | visit |
| 15 | Cor 15 | clusters |

Every 11A citation matches its target:

| 11A location | cites | 10B target |
|---|---|---|
| lift L19 | chart bounds, [Lemma 2] | Lemma 2 |
| lift L44 | exponents a₁ and α₀, [Lemmas 7, 8] | Lemmas 7 and 8 |
| lift L77 | smoothing, [§8] | §8 |
| lift L134; main L158 | [Lemma 3] | Lemma 3 |
| lift L188 | [Lemma 10] | Lemma 10 |
| main L106 | [Theorem 1] | Thm 1 |
| main L119 | orbit notation, [§§2–4] | §§2–4 |
| main L134 | [§3] | §3 |
| plateau L4 | [Theorem 11] | Thm 11 |
| plateau L16, L126 | [§10] | §10 |
| dipole L18 | Thm 12 | Thm 12 |
| dipole L45–46 | Lemma 2 and Thm 12 | Lemma 2 (Pohozaev primitive and slope facts); Thm 12 (barrier) |

`\bibitem{geom}` (`general_k_analytic_stability_v2`: main, geometry, thresholds) is cited once, at dipole L26, for the unshifted two-branch apsidal calculation. It is pinned, but was not re-audited.

**EXT caveat.** The proofs inside 10B and `geom` are outside this audit. Where 11A uses their consequences on stellar profiles, namely (dip:bar), the slope facts and the band edge, the blind numerics verified them on actual Lane–Emden stars.

**SCOPE notes:**

- Embedded dipole spectrum above w₁ is not addressed.
- Thm 1 holds through T_δ only. Sending δ → 0 changes the orbit.
- Cor 10 is for a prescribed field. Self-consistent return and Poisson matching are open.
- Prop 6 identifies a loss of uniform inversion at phase frequencies of order δ^{−b}. It does not claim a resonant projection of the true right side.

---

## 10. Rung 7 / overclaim check

The package text was searched for "rung", "all-time", "for all times", "entire future", "negative witness", "resolv", "settle", "counterexample" and "global". The only hits are:

- the contract quote;
- "global classical existence \cite{pf}", which is Pfaffelmoser and is legitimate;
- the checklist row "Common compact support for the entire future: Proved only through the displayed finite horizon";
- "**Rung 7 remains open.**" in main.tex L189 and STATUS L3. HANDOFF says "Rung 7 stays open" and the receipt summary says "Rung 7 remains open".

main.tex L179–188 lists exactly which checks fail: (6) through T_δ only, (7) a finite train, and no basin convergence. **There is no Rung 7 overclaim.**

---

## 11. Process compliance and disclosures

- **Git:** zero git commands were run.
- **Shared state:** no registry, handoff or memory file was written. The CLAUDE.md research-handoff instruction was overridden, as the user asked.
- **Outputs:** everything is inside the audit directory. The scratch build copy `texcheck/` was removed after its logs were saved. `tmp/` holds only `REPLAY_START_MARKER`.
- **Target and siblings read-only:** confirmed by START = END (§13) and by the INPUTS rechecks.
  - *Disclosure (earlier in the session):* a stray `cd` into the target was reverted immediately, and nothing was written.
- **Shell and scripts:**
  - No shell here-docs were used. Every script was written with the Write tool.
  - Runs used `python3 -B -I` with all five thread variables set to 1 and `TMPDIR=<audit>/tmp`, in the foreground with redirected logs.
  - Three read-only `python3 -B -I -c` inspection one-liners were used (receipt keys, recovery of the START command from the transcript, numbering of the 10B results). They write nothing.
  - D3b began as an inline run at 01:35Z. It was saved verbatim as a script before the freeze, and its rerun is byte-identical.
- **/tmp:**
  - *Disclosure:* zsh process substitution `<(…)` was used inadvertently, once at about 02:24:52Z and once at about 02:26:21Z. On this macOS zsh it is served through `/dev/fd`. Checks right after each showed 0 new /private/tmp entries and 0 `zsh*` files.
  - Over the whole session, /private/tmp grew from 243 to 245 entries. The two additions are sockets named `zeb_def_ipc_74448` (created 01:03:45Z) and `zeb_def_ipc_3087` (created 02:04:17Z). They belong to processes that no longer exist. No audit command creates sockets, and neither is a `zsh*` file. They are recorded for transparency.
- **Auditor bugs, all fixed with the old logs kept:**
  - D2 run 1: round-off artefacts;
  - D2b: an m-formula bug;
  - D2c: `sys.path` under `-I`;
  - D3: two script bugs;
  - D4 v1: a plain basis that is invalid for k ≥ 2.5;
  - D5 run 1: E2 test logic;
  - D6b run 1: a bracket bug and an over-strict ratio test;
  - D6c: an import of D6b, replaced by a copy.
- **Timeline correction:** the 00:03:39Z row said "19 files". The correct count is 20, and the row now carries the correction.

---

## 12. UTC timeline (condensed; full record in `TIMELINE_UTC.md`)

| UTC (2026-12-20) | event |
|---|---|
| 00:03:39 | session start |
| 00:03:55 | **START pin** (sha256, stat, dirstat) |
| 00:04 | /tmp baseline; blind scope fixed |
| 00:10–00:58 | blind chunks 1–4 (main, dipole, cosine) |
| 01:02 | D1, 58/58 |
| 01:08–01:21 | D2 (38 families, 0 violations), D2b, D2c, D2d |
| 01:33–01:35 | D3, 132/132; D3b inline run |
| 01:37–01:46 | D4 Galerkin, max λ₂ = 0.4275 |
| 01:47–02:04 | blind chunks 5–11 (beats, lift, plateau) |
| 02:10:42 | D5, 44/44 (after an auditor test fix) |
| 02:12:54 | D6, 25/25 |
| 02:15:01 / 02:15:53 | D6b, 6/6; D6c PASS |
| 02:18 | BLIND_VERDICTS written |
| 02:19:22 | **BLIND FREEZE** (33 files) |
| 02:20 | **Phase B** start |
| 02:21:10 | hashes on the originals OK |
| 02:21:30–02:21:33 | **replay `--with-inputs` PASS** |
| 02:23 | independent rebuild, `cmp` identical, 0 TeX warnings |
| 02:24:52 | PB1 |
| 02:25:34 | **END pin**, identical |
| 02:26:21 | PB2 mutation controls |
| 02:32:24 | PB3 probes |
| 02:33 | blind freeze recheck, 33/33 |
| 02:34 | EXT resolution |
| 02:35:03 | **END2 pin**, identical |
| 02:36–02:41 | this review written; closing checks |

---

## 13. Start/end hash table (target; START 00:03:55Z → END 02:25:34Z and END2 02:35:03Z)

`identical` means that sha256, size, mtime (ns) and mode are all equal. All three file pairs were compared with `cmp`: START_SHA256 = END_SHA256 = END2_SHA256, START_STAT = END_STAT = END2_STAT, and START_DIRSTAT = END_DIRSTAT = END2_DIRSTAT.

| file | size | mtime (UTC) | SHA-256 (START = END = END2) | status |
|---|---|---|---|---|
| `HANDOFF.md` | 3881 | 2026-12-19T19:52:59Z | `6fba7ae579c9f35c9df04f1feab55d71bf29c8d8aff057c000de96e8c35c7634` | identical |
| `milestone.json` | 7143 | 2026-12-19T20:00:51Z | `e6a3e0ba7b98ffde869328d4e2ce767d20717c212f859fc502907dac10016332` | identical |
| `PACKAGE.sha256` | 1563 | 2026-12-19T20:00:51Z | `b68405f73cd40eddde709ec968bddecb7b6bdae76ae02ac4036f0bcefbdb08ec` | identical |
| `paper/beats.tex` | 45190 | 2026-12-19T19:40:27Z | `bad69f61ec900de8bea99ac5207aef4b6b5cfd6efe6ed36ae2527eb3a7f3a3f6` | identical |
| `paper/cosine.tex` | 5563 | 2026-12-19T19:40:27Z | `32377be35c26b061e56b19232db84d2f30e887d379215c95ee482dd7e4f13a71` | identical |
| `paper/dipole.tex` | 28487 | 2026-12-19T19:44:15Z | `07138caff37302d83524fcb456b76c1d81fd2f963ebe21b95332365907accac9` | identical |
| `paper/lift.tex` | 12083 | 2026-12-19T19:28:56Z | `5f99747555a8ebb093a4d5b3a9aac3fa2384b65b74ecc918fc1194c4b33586e1` | identical |
| `paper/main.pdf` | 554759 | 2026-12-19T20:00:19Z | `a9a9a92b1faca93332f713fee36e31b339b3accf180108a035c641d9fc3d0b7e` | identical |
| `paper/main.tex` | 10409 | 2026-12-19T19:43:18Z | `bbd9f81ad59fcb027e49e100b35dfb0927bf21ced556e114e076fc92bc9437c4` | identical |
| `paper/plateau.tex` | 20358 | 2026-12-19T19:29:32Z | `ecf8e9307968d0e489a74e41c994c3e64c1e25696f8072dec633c7d63e147d96` | identical |
| `STATUS.md` | 4666 | 2026-12-19T19:52:59Z | `588e80251d7b9e9b4656e478ee975768e89340b6c169a3f1c0cf5e87f2418dda` | identical |
| `verify/AUDIT.md` | 3763 | 2026-12-19T19:52:59Z | `6f8c7a1d608130dacea46ce75f5b4359cddacc8dc01d5060eeb5f6a1730f372e` | identical |
| `verify/build.sh` | 938 | 2026-12-19T19:15:56Z | `b1055a6cb29e14ead63c90ca5d5f16683159e81b86ffea68472494da327bced2` | identical |
| `verify/exact.log` | 815 | 2026-12-19T19:50:57Z | `8aadb88124e399e58639075951b30b5d83ce2aa7ae4dd2755ddb69980bdc36fe` | identical |
| `verify/exact.py` | 5455 | 2026-12-19T19:43:45Z | `b74f46d80aeef20a7977a8109c76d7429e10d9857f5a2b6735f099ac4dd416f8` | identical |
| `verify/INPUTS.sha256` | 920 | 2026-12-19T19:43:18Z | `404d441e9f91bce640c3cae76b5a13b5f36e391ad0833627d44a9c47abf62517` | identical |
| `verify/numeric.log` | 820 | 2026-12-19T19:50:57Z | `3841cf901752647e81b644a46d8bbcd771d0e9cce8da73ee02a75a49b88d7eff` | identical |
| `verify/numeric.py` | 4161 | 2026-12-19T19:50:57Z | `38d53c22c883b84a1298a0ebe9268ed0e14b5c7d709106b858c785613b4f3dac` | identical |
| `verify/replay.py` | 6309 | 2026-12-19T20:00:19Z | `d2cd0d9181c0d2f293ce6b6619bd64e5cd5c4a3535e3ac2e8744e404caa1c948` | identical |
| `verify/reproduce.sh` | 456 | 2026-12-19T19:15:56Z | `b3430d608321043e7029fc9333826693c96ee2a6507a26274c378d96d2e7edb8` | identical |

| directory | mtime (UTC, ns epoch) | mode | status |
|---|---|---|---|
| `.` | 2026-12-19T20:00:54Z (1797710454.665117631) | drwxr-xr-x | identical |
| `paper` | 2026-12-19T20:00:19Z (1797710419.269447106) | drwxr-xr-x | identical |
| `verify` | 2026-12-19T19:52:59Z (1797709979.833716985) | drwxr-xr-x | identical |

The hash files themselves have these sha256 values. START_SHA256 = END_SHA256 = END2_SHA256 = `1dccb581…973b`; START_STAT = END_STAT = END2_STAT = `55fbdc31…d97b`; START_DIRSTAT = END_DIRSTAT = END2_DIRSTAT = `202491ad…ca1b`.

The 8 pinned inputs match `verify/INPUTS.sha256` at 02:21:10Z, at 02:26:55Z and at 02:35:03Z.

---

## 14. Artefact inventory (this directory)

- `blind/` (frozen):
  - `BLIND_NOTES.md` and `BLIND_VERDICTS.md`;
  - `scripts/le_common.py` and D1, D2, D2b, D2c, D2d, D3, D3b, D4, D5, D6, D6b, D6c;
  - `logs/` for all of them, including the superseded logs of runs that had auditor bugs.
- `phaseB/`: `PB1_crosscheck_numeric_log.py`, `PB2_mutation_controls.py`, `PB3_unblinded_probes.py`, and `mutants/` (9 generated copies).
- `logs/`:
  - `hashcheck_originals.log`, `hashcheck_replay_copy.log` and `hashcheck_inputs_end.log`;
  - `replay_with_inputs.log`;
  - `replay_tree_{before,after}.txt` and `replay_sha256_{before,after,after_PB2}.txt`;
  - `texcheck/` (the final `main.log`, passes 1–3, `info.txt` and the build stdout);
  - `PB1_…log`, `PB2_…log` and `PB3_…log`;
  - `blind_freeze_recheck.log`.
- `hashes/`: `START_*`, `END_*`, `END2_*`, `BLIND_FREEZE_SHA256.txt` and `TMP_BASELINE_*`.
- `replay/`: the isolated mirror, unchanged by the replay.
- `TIMELINE_UTC.md`, and this file.

*Independent mathematical review of the package: done here. The package's own receipt stays unfiled and pending, and nothing outside this directory was changed.*
