# Review of Frontier C Shot 7 v2: strict blind hostile targeted re-audit

- **Target:** `recurrence/frontier_c_delayed_echo_closure_v2/`, 53 pp. It repairs Shot 7 v1 following `../independent_audit_frontier_c_shot7_20261218/REVIEW_FRONTIER_C_SHOT7.md`.
- **Auditor:** an independent re-audit, 2026-12-19 UTC. Every output is inside `independent_audit_frontier_c_shot7_v2_20261218/`.
- **Isolation:** the target, v1, the prior audit and every sibling directory stayed read-only; §8 shows START = END.
- **Not touched:** no git command was run, and no registry, handoff or shared state was updated.

## 1. Bottom line

| Code | New in v2 | v1 (prior audit) | Comment |
|---|---|---|---|
| **F** (fatal) | **0** | 0 | |
| **SG** (significant gap) | **0** | 2 (A2, A3) | both closed |
| **LRG** (local repairable gap) | **0** | 1 (A1) | closed |
| **FS** (framing/scope) | **0** | 1 (FS-1) | closed on both the paper side and the package side |
| **ES** (editorial slip) | **0** | 0 flagged, 1 unflagged | v1's missing √L in Prop 12, which the prior audit did not flag, is corrected in v2 |

| Item | Verdict |
|---|---|
| **A1**, Lemma 9, (5.4) | **REPAIRED (V).** The width is linear, ν/X. The Schur bound is O(ν^{p+3/2}/√X). The slow part v ≤ 2/X is handled by length. The bound is summable at p = 0. |
| **A2**, Lemma 9, (5.2)–(5.3), d_N = N^{-1/2} | **REPAIRED (V).** I checked every boundary and transition term, the cutoff derivative (∫\|h_*′\| ≤ 2), and the regimes X < 1, 1 ≤ X ≤ N and X > N. There is no hidden O(1) and no missing log. |
| **A3**, Lemma 11, (5.13), ‖∇_λ q_i‖₂ ≤ C D^{1/2} e_i | **REPAIRED (V), with no extra log D.** There is no overlap loss, because the ζ-intervals of radius Ω₀/4 are disjoint. There is no endpoint boundary term, because sin(mθ) vanishes at both turns. The bound holds at simple turns, because Σν^{1/2} converges down to zero speed. These are analytic results, backed by blind numerics (c01, c04, c04b, c04c). In Phase B, extensions of the authors' Kepler diagnostic are consistent with them but **not decisive**: my pre-registered rules returned INCONCLUSIVE, because of slow pre-asymptotic growth confined to the fastest corner of the finite rectangle (§5.5). |
| **FS-1** | **RESOLVED.** On the paper side, v1 stated the 7/13 passage claim while it depended on the A2/A3 gaps. The repaired proofs now support it, and the abstract adds "Rung 7 remains open. Neither unweighted selection nor open-set convergence is proved." On the package side, the false `Q(5,2)` check at `identities.py:355` is gone. It is replaced by 36 genuine exact checks, and mutation testing confirms they reject the cubic width and 5/2. |
| **Prop 12**, √L restored after (5.21) | **CORRECT.** The fifth cost is CK√ℓL^{3/2}Δ_Je_J. Its Cauchy–Schwarz sum is exactly the existing L²z̄ term of (5.21) `four`. **7/13, b > 47/13 and the crossing log −40/13 are exact and unchanged.** |
| **Numbering** | **PRESERVED.** There are 34 results numbered 1…34 and 93 equation labels. The result and equation maps are identical to v1, and all 34 statements are byte-identical. |
| **The 24 v1-verified results** | **UNTOUCHED AND UNREGRESSED.** 31 of the 34 blocks are byte-identical, including Thm 20, 23, 32 and 33. Appendix A is byte-identical. |
| **Package replay** | **PASS** (§5.4) |
| **Rung 7** | **Remains open in every document. No overclaim.** |

**Tally over the 34 results: V = 34.** This splits into 3 modified proofs re-verified (#9, #11, #12), 8 conditional results upgraded from V\* (#1, #8, #13, #14, #16, #18's last clause, #21, #22), and 23 inherited unchanged. V\* = 0, SG = 0, F = 0.

For comparison, the v1 audit had V = 23 plus Cor 18 apart from its last clause, V\* = 8 and SG = 2.

"V" means verified as a proof of the stated results under the paper's own standing hypotheses. Those are the uniform simple-turn and buffered-rectangle assumptions, the common future box, and the other scope limits in STATUS.md. It does not mean Rung 7 is closed. Rung 7 remains open, as the authors state.

## 2. Protocol and discipline

| Step | What was done |
|---|---|
| START pins (03:34:03Z) | SHA-256 and lstat of every target file and directory, v1, the prior audit, and the whole `recurrence/` tree except this audit directory (`hashes/START_*`). |
| Phase A, blind (03:34Z–04:58Z) | Opened only v2 `paper/main.tex`, v1 `paper/main.tex` and `REVIEW_FRONTIER_C_SHOT7.md`. The rubric was fixed in `blind/BLIND_NOTES.md` before v2 was opened. Every changed section was read in full and every repair re-derived by hand. Fresh scripts c00–c05 were run. Verdicts are in `blind/BLIND_VERDICTS.md`. |
| Blind freeze (04:58:13Z) | 41 files hashed into `hashes/BLIND_FREEZE_SHA256.txt`, with manifest digest `404364a9bb3f5a7ab48650691d3ebfac4b221baf82531270b28982ae84c874ca`. Then `chmod -R a-w blind/`. No STATUS, HANDOFF, milestone or `verify/*` file was opened before this point. |
| Phase B, unblinded (04:58:19Z onward) | Read STATUS.md, HANDOFF.md, milestone.json, `verify/AUDIT.md`, `identities.py`, `falsify.py`, PACKAGE.sha256 and INPUTS.sha256. Ran the isolated replay. Ran follow-ups b01–b04. |
| END pins | Same tooling as START; see §8. |

Execution settings:
- **Threads:** every script ran single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`) with `python3 -B`.
- **Temporary files:** TMPDIR and MPLCONFIGDIR were set inside the audit directory.
- **Replay:** the package's `reproduce.sh` ran only inside an isolated copy, `replay/tree/…`.

## 3. Diff map, v1 → v2 (blind, c00/c00c)

Only three result blocks changed, and in each only the proof changed:
- **#9, Lemma 9** `tracegain`: v2 L785–876 (A1) and L890–947 (A2);
- **#11, Lemma 11** `vartrace`: L1279–1336 (A3);
- **#12, Prop 12** `second`: the intermediate sum after (5.21).

The abstract gained "Rung 7 remains open. Neither unweighted selection nor open-set convergence is proved."

Everything else is unchanged:
- all 34 statements are byte-identical;
- the other 31 blocks and Appendix A are byte-identical;
- the 34 results stay numbered 1…34 on the shared counter;
- there are 93 equation labels and 137 labels, and all 331 references resolve.

Key equation numbers:

| Equation | Label |
|---|---|
| 5.2 | `oneband` |
| 5.3 | `dual` |
| 5.4 | `sampling` |
| 5.12 | `movingtime` |
| 5.13 | `units` |
| 5.14 | `good` |
| 5.19 | `dbound` |
| 5.20 | `secondfreeze` |
| 5.21 | `four` |
| 5.22 | `dyad` |
| 5.23 | `crossing` |

## 4. The repairs, re-derived (Phase A, blind; condensed from `blind/BLIND_VERDICTS.md`)

### A1, (5.4): REPAIRED

**Derivation.**
- On speed pieces v ≍ ν, the energy length is O(ν²).
- |∂_E(τ(r) − τ(r′))| ≍ |r − r′|ν^{-3}, so in E/ν² the phase derivative is ≍ X|r − r′|/ν. That is a **linear width ν/X**; the cubic ν³/X of v1 is gone.
- The kernel is Cν^{2p+2}(1 + X|r − r′|/ν)^{-2}.
- Schur gives C min(ν^{p+3/2}X^{-1/2}, ν^{p+2}).
- Sampling gives ‖·‖_{L²(μ_X)} ≤ C(‖·‖₂ + X^{-1}‖∇·‖₂). The factor C(ν^{-2} + X/ν) gives CX^{-1/2}ν^{p+1/2} for ν ≳ 1/X.
- The slow part v ≤ 2/X costs CX^{-1-p} by length.
- The sum is geometric at p = 0.

**Numerics.**
- **c01 (exact local turn).** The fitted exponents are p + 3/2 at p = −1, 0, 1. The cubic-width model is rejected: its ratio grows 60–67× over a 64× range of ν. The sampled (5.4) constant converges to an Aitken limit of 1.686.
- **c03b (Plummer).** The constant saturates at 0.2275 → 0.2544, with increment ratio → 0.65.

### A2, (5.2)–(5.3), d_N = N^{-1/2}: REPAIRED, every regime checked

**Primitive.** f_N = W_N′, with ‖W_N‖₂ ≤ CN^{-1} and ‖W_N‖_∞ ≤ CN^{-1/2}.

**No boundary term.** In the two-leg form, H_m = e^{−imθ} − e^{imθ} vanishes at both turns, so integration by parts leaves no boundary term.

**Regimes.**
- **X < 1:** CX‖W_N‖_∞.
- **X > N:** (5.4) at p = 0.
- **1 ≤ X ≤ N,** with ρ = X/N, ν_* = max(ρ, 1/X) and h_* = χ(v/ρ):

  | Piece | Bound |
  |---|---|
  | (1−h_*), slow | min(ρ, 1/X) ≤ N^{-1/2} |
  | (1−h_*), fast | √(ρ/X) = N^{-1/2} |
  | ∫\|h_*′\| | ≤ 2, because v² is unimodal (r m_P is increasing), giving 4‖W_N‖_∞ |
  | slow H′ | ‖W_N‖_∞ |
  | fast H′ | √(X/ν_*)/N ≤ N^{-1/2} |

**Exponent check.** On X = N^x, the active lower cutoff switches at x = 1/2 with a continuous exponent min(x − 1, −x) = −1/2 − |x − 1/2|. There is no O(1) jump at the transition and no log.

**Numerics (c03/c03b, Plummer and polytrope n = 1).**
- Each part P1–P5 is ≤ CN^{-1/2}, uniformly over the regimes. TV(h_*) = 2.000000000000.

Negative controls, all detected:
- φ_N alone has slope +0.000;
- a mass-0.1 smoothing keeps a floor of 0.100;
- omitting the cutoff derivative leaves a residual of 2.7–2.8;
- a bimodal speed profile gives TV 5.4.

### A3, (5.13): REPAIRED, no extra log D

**Derivation.**
- Differentiate at fixed r. The η-cut leaves O(|m|√η) boundary terms, because sin(mθ) vanishes at both turns. **There is no endpoint term.**
- F_λ(ζ) = ∫ b e^{±iζτ} ĝ_i(−ζ, r) dr, with b ∈ {1, τ, ∂_Eτ, ∂_jτ}.
- Point evaluation in ζ uses disjoint intervals of radius Ω₀/4 (Ω₀ as defined at L243). **There is no overlap loss.**
- The one ζ-derivative inserts τ or s, both bounded.
- The continuous p = −1 norm in the labels at fixed ζ is CD^{-1/2}Σ_ν ν^{1/2}, which is **summable down to zero speed.**
- Plancherel gives CD^{-1}e_i². Restoring |m| ≤ D gives **CD^{1/2}e_i, with no log.**
- The translation errors are C(D²√ℓR^{-2/3} + Dℓ^{1/6}R^{-2/9}) ≲ D^{1/2} for D ≤ R^{1/3}.
- The cross terms Cℓe_ie_j/(D|i−j|) give (5.12).

**Numerics.**
- **c04 A.** The fixed-r derivative formula holds to 1e-10…4e-9, while the cos control is off by 219–9720%.
- **c04 B and c04b.** v|∂_Eτ|, v|∂_jτ|, v³|∂²_Eτ| and v³|∂_E∂_jτ| stay bounded at both turns of both potentials.
- **c04c.** The exact worst case of the ζ-sampling ratio is D-uniform and decreasing: Plummer b = 1/v goes 1.743 → 1.426 over D = 32 → 2048.
- **c01(e).** The continuous symbol has no log (log-slope −0.011), while the label-sampled control does (+2.60).
- **c04 D.** The pieces decay like ν^{0.50–0.65}, which is summable.

### Prop 12: CORRECT

**The fix.**
- The last velocity is O(√ℓΔ_J) and ‖∂_θQ^J‖ ≲ √L e_J.
- Over |J| ≤ L this gives **CK√ℓL^{3/2}Δ_Je_J** (v2). v1 wrote CKL√ℓΔ_Je_J, which drops √L and is inconsistent with v1's own display (5.21).
- Cauchy–Schwarz with Σ Δ_J² ≤ CLS z̄² gives exactly the fifth term of (5.21) `four`, so the downstream is unchanged.

**c05 (exact sympy, 48/48).**
- The scale identities are √S z̄ = R^{-7/6}, L^{5/2}√D z̄ = D^{-3/2} and L^{3/2}z̄^{2/3} = R^{-1/9}D^{-7/6}.
- The total is ℓ^{3/2}R^{7/6}D^{-1/2}(e′)².
- The telescoping threshold is q = 7/6. Cor 13 then gives γ = 7/13, p = 13/10 and b > 47/13.
- Thm 14 gives W = L^{7/13}log^{40/13}.

Negative controls, all detected:
- an extra √L gives q = 3/2;
- d_N = 1 breaks the telescoping;
- M = R^{1/4} gives q = 5/4;
- a band range up to R^{4/9} loses the margin.

## 5. Phase B (unblinded)

### 5.1 Documents

**STATUS.md, HANDOFF.md, milestone.json and `verify/AUDIT.md`** are consistent with the paper and with my blind verdicts:
- The change table maps A1/A2/A3/FS-1 to the right lines and estimates. The link `identities.py#L355` now lands on the new A1 block, and `falsify.py#L449` on the new pairs.
- The Prop 12 √L correction is disclosed by the authors: STATUS L18 and milestone ("Corrected the intermediate frequency shift in (5.21)"). It matches my blind finding exactly.
- Every document says **"Rung 7 remains open"**: STATUS L5, HANDOFF L9, milestone summary, AUDIT L32 and main.tex L87. A scan for closure or overclaim language finds nothing.
- milestone.json has `unfiled: true` and `review.status: pending`, with 14 evidence entries and "162 exact and 76 adversarial pairs". Both counts are confirmed by the replay.

**AUDIT.md's numerical claims** all check against `falsify.log`:
- the spreads for A1 are below 1.07;
- A1 sampled: 0.2561–0.3572;
- A2: 0.1302–0.1960 and 0.5839–1.6707;
- A3: 2.9911–3.8368 and 2.0066/2.3879/2.7027;
- the grids agree to within 6%, at −3.6%, −3.1% and −2.6% (b01).

AUDIT.md also states the limits of its diagnostics honestly: "No finite sequence here distinguishes all possible logarithmic losses. The no-loss conclusion uses the analytic frequency estimate."

**INPUTS.** `INPUTS.sha256` has 34 entries: 15 inherited context files, 16 v1 files, the review, and 2 Shot 5 v2 files. When I first read the file, at the start of Phase B, I counted 33 entries in a printed listing. That was my miscount: `wc -l` gives 34, and guard and shasum both give 34/34. No `verify/*` file was opened in Phase A.

### 5.2 FS-1, package side: RESOLVED

**The old check is gone.** v1 `identities.py:355` was `pair("TT star kernel mass in speed", Q(5, 2), (Q(2)+3)/2, (Q(2)+1)/2)`, a pure arithmetic tautology. It is **absent** in v2. v2 L355 now opens the A1 block.

**The 36 new exact checks.** v1 had 127 checks; v2 removes 1 and adds 36, for 162.

- **A1, 18 checks.** `turn_profile` integrates the exact rational moments of 1/v under the frozen squared cutoff u⁴(u−1)⁶(2−u)⁶ v^{2p}, with dE = v dv. The curvature is X²Var(1/v). At d ∈ {1/8, 1/27} and p ∈ {−1, 0, 1} there are three checks each:
  - width² ratio under d → d/2 equals (1/2)², rejecting (1/2)⁶, i.e. **linear width, rejects cubic**;
  - under X → 3X it equals 1/9, rejecting 1/3;
  - (height·width)² ratio equals (1/2)^{4p+6}, rejecting (1/2)^{4p+10}, i.e. **p+3/2, rejects p+5/2**.
- **A2, 15 checks.** These are the exponent bookkeeping on X = N^x at x ∈ {0, 1/4, 1/2, 3/4, 1}, including the switch at x = 1/2. I verified each target by hand.
- **A3, 3 checks.** A geometric versus a log sum, and the D → 4D scaling.

**b03 mutation test** (on copies inside the audit dir):

| Mutant | Change | Result |
|---|---|---|
| M0 | unmodified | byte-identical to `identities.log` (162) |
| M1 | cubic-width curvature | **rejected** at "A1 width d/\|xi\|, reject d^3/\|xi\|" |
| M2 | hard-coded p+5/2 target | **rejected** at "A1 Schur p+3/2, reject p+5/2" |
| M3 | X^{-1/2} width | **rejected** at "A1 inverse frequency width" |
| M4 | v1's line 355 reinstated | **passes** (163), confirming that v1's check computed nothing from the model |

The new checks are genuine: they compute the exponents from the model and fail on the wrong ones. As the authors note, they test exact homogeneity (scaling). They do not test the kernel bound itself, which rests on the energy integration by parts that I verified in Phase A.

### 5.3 `falsify.py`: the 8 new adversarial pairs, audited

| # | Pair | What it computes | Control | Audit |
|---|---|---|---|---|
| 1–3 | A1 circulant SVD, p = −1, 0, 1 | The exact DFT norm of the local-turn convolution in E − r: v² = 2(E − r), X = 8192, d = 1/4…1/64, normalized by d^{p+3/2}/√X. The 4096- and 8192-point runs agree to 0.1%. Spreads are 1.041, 1.047 and 1.062. | The old normalization, with an extra 1/d, has spread 16× | **Sound.** This is an exact operator norm in the model, and agrees with my c01. |
| 4 | A1 Kepler sampled SVD, √X σ | The sampled resonant-mode operator on a Kepler annulus at j = 0.8, X = 16…128: 0.2561 → 0.3572. | Normalization by X fails | **Sound.** The increments shrink with ratios 0.74 and 0.70 ≈ 2^{-1/2}, i.e. saturating. This matches my c03b. |
| 5 | A2 Kepler SVD, √N σ, with a low-pass control | The maximum over X ≤ 2N, which covers both X ≤ N and N < X ≤ 2N, of the sampled operator applied to the smoothing difference. | One uncancelled smoothing grows ×2.86 (≈ √N) | **Sound.** The negative control is the non-cancelling smoothing. Increment ratios 0.67 and 0.68. |
| 6 | A2 primitive cutoff derivative and TV | An exact integration-by-parts identity on a Kepler orbit (e = 0.6, m = 7, ρ = 0.25), with the primitive nonzero at both turns. The boundary terms vanish because sin(mθ) = 0 at the turns. TV = 2 to 1e-6. | Omitting the cutoff derivative breaks the identity | **Sound.** The test has v_max = 0.75 > 2ρ, so it does not exercise the case where the cutoff meets the speed maximum. That case is trivial analytically: TV = 2h(v_max) ≤ 2. |
| 7 | A3 unit-shell SVD, σ/√D | A single speed shell ν = 1/4, constant clock, p = −1, exact DFT blocks, D = 32…256: 2.99 → 3.84. | σ/D fails | **Sound as a √D check at fixed ν.** It is not a log test, and the authors do not claim it is. |
| 8 | A3 Kepler unit-gradient SVD, σ/√D | End-to-end: observation and translation, both label directions, D = 16, 32, 64, giving 2.0066, 2.3879, 2.7027. | σ/D: spread 1.485 > 1.42 | **The values are correct but weakly discriminating.** The threshold 1.42 sits between the observed spread (1.347) and the control (1.485). The values increase monotonically, so the test cannot separate saturation from c₀ + c₁ log D. The authors disclose this. The Phase B extension is in §5.5. |

Pairs 1–6 implement the protocol's negative controls (cubic width, missing cutoff derivative, non-cancelling smoothing). The A3 log-growth control is in my blind scripts: c01(e) and the label-sampled tails in c04 D.

### 5.4 Isolated replay: PASS

**Setup.**
- `replay/tree/` mirrors the relative paths. The package (16 files) and the 34 INPUTS siblings were copied with `cp -p`; 50 files in all.
- Hashes were verified before the run: 15/15 PACKAGE and 34/34 INPUTS.

**Toolchain, matching `verify/build.log`:**

| Tool | Version |
|---|---|
| Python | 3.15.0 (`/opt/homebrew/bin/python3.15`) |
| pdfTeX | 3.141592653-2.6-1.40.29 (TeX Live 2026) |
| pdfinfo / pdftotext | 26.02.0 |

**Command:** `PYTHON=/opt/homebrew/bin/python3.15 sh verify/reproduce.sh --with-inputs`, run serially from the replay package root. It ran 05:02:03Z–05:02:17Z, 13.9 s wall, exit 0.

| Check | Result |
|---|---|
| guard package, before and after | "Verified 15 artifacts, local receipt and full inventory." |
| guard inputs, before and after | "Matched 34 read-only inputs." |
| `identities.py` | **162/162** exact, log byte-identical (`cmp`) |
| `falsify.py` | **76/76** adversarial, log byte-identical (`cmp`) |
| TeX | 3 passes, **0 final warnings or box issues**, **53 pages**, 34 results, 93 labeled equations, maps equal to v1 |
| PDF | byte-identical: `361599e3ce16e1a61df652565bca339d3548c1c672056e8ab51923916b2d4822` |
| Own rebuild (`build.sh` into the replay copy's `.work`) | 53 pp; 0 matches of warning, overfull, underfull, missing character or undefined in `main.log`; **`cmp` with the ORIGINAL `paper/main.pdf`: IDENTICAL** |
| Stray files | **none.** There is no `.replay.*` or `.work` in the replay tree or the target, and the replay tree's 50 files are byte-identical before and after. |
| Rung 7 overclaim | **none** (§5.1) |

### 5.5 Phase B follow-up on A3: the authors' end-to-end diagnostic, extended

These scripts are Phase B, unblinded work. They do not enter the blind verdicts.

**Rules and replication.**
- Each script's decision rules were written into its docstring before its first run. The script hash at launch is stored in `phaseB/logs/*.script_sha256_at_launch.txt`.
- b01 and b02 are numpy re-implementations of `falsify.py`'s `unit_sigma`/`kepler_cells`. Both reproduce the logged 2.0066, 2.3879 and 2.7027 exactly (V and V0 PASS).

**b01: extend to D = 512 with the authors' one-panel quadrature.**
- σ/√D = 2.0066, 2.3879, 2.7027, 2.9312, 3.0851, 3.2273, with increments 0.381, 0.315, 0.229, 0.154, 0.142.
- Rule S gives **INCONCLUSIVE** (last increment ratio 0.924).
- The n = 3 and n = 6 grids differ by up to 5% at D = 128–256, and the sign of the difference flips at D = 128.
- Disclosure: before the first run I revised rule S. The draft would have mislabelled the expected geometric approach (ratio ≈ 2^{-1/4}) as log-like.

**b02: turn-resolved quadrature plus a smooth dyadic speed partition, the structure of the proof of (5.13).**
- **Diagnostics.** Quadrature converges (rad 1.0 vs 0.5: 3e-12). Labels converge (×1 vs ×2: 3e-5). The partition is exact (3e-16).
- **Accurate end-to-end values.** 2.0066, 2.3879, 2.7027, **2.9294, 3.0604, 3.1508**. The one-panel values of b01 were inflated by quadrature error at D ≥ 256: in the cell containing the outer turn, mθ varies by ≈ 30 rad across one panel at D = 512.
- **Increments.** 0.227, 0.131, 0.090, with ratios **0.578 and 0.690**. A log loss would make these ratios tend to 1.
- **Shells ν = 1/2 … 1/16.** All saturate in D. For the full-width shells, the decay per halving of ν is **0.726 and 0.714 ≈ 2^{-1/2}**, which is exactly the proof's ν^{1/2}.
- **Rule outcomes:**
  - A: INCONCLUSIVE, because of a monotonicity clause; the ratio rose 0.578 → 0.690.
  - B: **D-DRIFT**, carried only by the top shell ν = 1, where s₀ = 0.0091 → 0.0259 grows like √D.
  - C: INCONCLUSIVE, with α = 0.366. My pre-registered fit wrongly included the ν = 1/2 shell, which v_max ≈ 0.59 truncates.
- **Pre-registered interpretation: FLAG for analytic re-examination.**

**Re-examination of the flag, and b04.**
- The ν = 1 shell lives only in the corner E ∈ [−0.470, −0.42], r ∈ [1.25, 1.42] of the authors' rectangle, with amplitude ≤ 0.046.
- My hypothesis is a volume regime. The TT\* kernel in E does not decay until ζΔEΔr/v³ ≳ 1, with ζ = 0.75D and v ≈ 0.55. For the corner's tiny ΔE·Δr that happens only around D ~ 10²–10³. Until then σ₀ ∝ D·√volume; beyond it, the oscillatory bound applies.

**b04 (rules fixed before the run; exactly the b02 operator restricted to the support of T₀).**
- **V PASS:** it reproduces b02's s₀ at D = 128 and 256.
- **s₀** = 0.0185, 0.0259, 0.0360, 0.0491, 0.0642 at D = 128, 256, 512, 1024, 2048. The growth ratios per doubling are 1.399, 1.393, 1.363, 1.307, which decrease monotonically. The last one, 1.307, lies between my pre-registered cuts: above 1.25 for SATURATION-ONSET and below 1.35 for PERSISTENT. So **S is INCONCLUSIVE.**
- **F, the mechanism test.** Wider corner masks ψ^c with c = 0.30, 0.40, 0.45 were run over D = 32 … 512. Their per-doubling ratios are:
  - c = 0.30: 1.40, 1.29, 1.19, 1.12;
  - c = 0.40: 1.46, 1.40, 1.31, 1.21;
  - c = 0.45: 1.47, 1.43, 1.37, 1.30.

  Larger corners saturate earlier, in the order H predicts.

**Assessment.** By my own pre-registered numerical rules, the flag is **not closed numerically**: b01-S, b02-A/B/C and b04-S are all INCONCLUSIVE or FLAG, and I record that. It is closed **analytically**, and it does not involve any of the three log mechanisms in question.
1. **Where the growth is.** The only pieces that grow with D sit at the *fastest corner of the authors' finite rectangle*: v_r ≈ 0.45–0.59, r ≈ 1.25, E ≈ −0.42. That is far from any turn.
   - It is not a turn effect. The slow shells near the turns are D-uniform: s_k(256)/s_k(128) = 1.013 for ν = 1/8 and 1.033 for ν = 1/16. Full-width shells decay ≈ ν^{1/2}.
   - It is not an endpoint effect: the fixed-r formula is exact (c04 A).
   - It is not an overlap effect: see c04c.
2. **What bounds it.** This is the proof's ν ≍ 1 piece. It is a non-degenerate oscillatory integral operator with |∂_E∂_rτ| = v⁻³ ≥ v_max⁻³ ≈ 4.8 and a smooth amplitude. Its norm is ≤ CX^{-1/2} uniformly, by the classical TT\*/Schur bound that Lemma 9 uses for ν ≍ 1. So in this piece, growth with D can only be the approach to that bound from below. A log or power loss here would contradict a textbook estimate, not a step that is new in v2.
3. **Why it is still growing.** In a corner of size ΔE·Δr, the TT\* kernel in E stops decaying only once ζΔEΔr/v³ ≳ 1. Until then σ ∝ D·√(volume), and only afterwards does the oscillatory bound take over. F confirms the ordering, and the growth ratios are already falling, 1.40 → 1.31.
4. **What the full operator shows.** With accurate quadrature, the end-to-end s(D) has increments 0.227, 0.131, 0.090. They are shrinking, whereas log D would give constant increments. Heuristically, the asymptotic norm of such an operator is governed by sup|a|·|∂_E∂_rτ|^{-1/2} = sup|a|·v^{3/2}. That is largest at the fastest speeds, so this same corner sets the limit that s(D) approaches slowly.

**Conclusion for A3.** Even extended 32× in D, the authors' A3 Kepler diagnostic cannot certify "no log", as the authors themselves state. But nothing in it, or in my blind c01, c04, c04b and c04c, points to a log D loss. **A3 remains REPAIRED (V), on the analytic proof.** The numerical caveat is Observation 1 in §7, not a finding.

## 6. Blind versus unblinded

| Item | Blind verdict (frozen 04:58:13Z) | After Phase B | Change |
|---|---|---|---|
| A1 | REPAIRED (V) | REPAIRED (V). The authors' pairs 1–4 are consistent with my c01/c03b. | none |
| A2 | REPAIRED (V) | REPAIRED (V). Pairs 5–6 are sound, with one scope note on pair 6. | none |
| A3 | REPAIRED (V), no log D | REPAIRED (V), unchanged, resting on the analytic proof. Pair 8's values are exact but it discriminates weakly. My extensions b01, b02 and b04 ended INCONCLUSIVE or FLAG. The flag traces to the fastest corner of the authors' rectangle, far from the turns, where growth ratios are falling. It is closed analytically, not numerically (§5.5). | verdict unchanged; numerical caveat added (Obs. 1) |
| Prop 12 √L | CORRECT; closes a v1 slip the prior audit did not flag | CORRECT. The authors disclose the same correction (STATUS L18, milestone). | none |
| FS-1 | paper side RESOLVED; package side not assessed blind | **RESOLVED on both sides.** L355 is gone, 36 genuine checks replace it, and b03 mutation passes. | completed |
| Numbering / 24 results | PRESERVED / UNTOUCHED | Confirmed: `guard build` matches the v1 result and equation maps, and the replay PDF is byte-identical. | none |
| Counts | F = SG = LRG = FS = ES = 0 | F = SG = LRG = FS = ES = 0 | none |

## 7. Observations (not findings)

1. **AUDIT pair 8 (A3 Kepler) has little discriminating power, and so do my own extensions of it.**
   - A spread threshold of 1.42 over D ∈ [16, 64] accepts c₀ + c₁ log D.
   - The values the authors report are accurate, and they disclose the limitation.
   - b02 shows that falsify.py's one-panel quadrature is accurate for D ≤ 64 but not for D ≥ 256. Anyone extending the diagnostic should subdivide cells near the turns.
   - My pre-registered extensions (b01, b02, b04) ended INCONCLUSIVE or FLAG. The residual growth is confined to the fastest corner of the finite rectangle and is pre-asymptotic (§5.5).
   - Finite diagnostics of this kind cannot certify that no log is lost. That statement rests on the analytic proof, which I verified.
2. **Pair 6 (A2 cutoff identity)** does not exercise the case where the cutoff meets the speed maximum, because v_max = 0.75 > 2ρ. The analytic argument covers it trivially.
3. **The identities.py A1 checks test homogeneity, not the kernel bound.** The authors say so explicitly.
4. **What fixes the exponents.**
   - A2's exact N^{-1/2} is what fixes 7/13; with d_N = 1 the telescoping in Prop 12 fails.
   - A3's lack of a log is what keeps 40/13 and 47/13: an extra log D in (5.13) would pass through (5.12) into K and into (5.14).

## 8. Integrity: START/END pins

START was taken at 03:34:03–03:34:12Z and END at 05:27:13–05:27:22Z. Both used the same tool, `tools/pin_tree.py`, which records SHA-256 plus lstat (type, size, mtime_ns, mode) for every entry and the root directory's mtime_ns. Both also used the same `shasum -a 256` and `stat` commands. All files are in `hashes/`, and the comparisons are in `hashes/START_END_COMPARISON_*.txt`.

| Scope | Result |
|---|---|
| **Target** `frontier_c_delayed_echo_closure_v2/`: 16 files, `paper/`, `verify/`, root | **100% IDENTICAL.** All 18 entries match on type, SHA-256, size, mtime_ns and mode. The root directory mtime_ns is unchanged at 1797648274228563543. `START_target_shasum.txt` = `END_target_shasum.txt` and `START_target_stat.txt` = `END_target_stat.txt` byte-for-byte (`cmp`). |
| **v1** `frontier_c_delayed_echo_closure/` | **IDENTICAL**: 18 entries, root mtime_ns 1797641133026180258 |
| **Prior audit** `independent_audit_frontier_c_shot7_20261218/` | **IDENTICAL**: 99 entries, root mtime_ns 1797644814331605154 |
| **34 INPUTS sibling files** | **IDENTICAL.** SHA-256, size, mtime_ns and mode match, and every digest equals its `INPUTS.sha256` entry. All entries under the 10 sibling top-level directories are identical too: `alltime_rigidity_sharp_endpoint_v2`, `alltime_rigidity_signed_double_denom_v2`, `angle_time`, `frontier_c_delayed_echo_closure`, `frontier_c_poisson_feedback`, `frontier_c_poisson_feedback_v2`, `general_k_analytic_stability_v2`, `independent_audit_frontier_c_shot7_20261218`, `physical_echo`, `radial_embedded_exclusion`. |
| **All of `recurrence/`** except this audit dir | 40,669 → 41,261 entries. Every difference lies in **10 directories written by other concurrent sessions**. Their new or changed entries date from 04:20Z to 05:17Z, though some copied files keep older preserved mtimes. They are 6 new package directories (`alltime_rigidity_sub_beta3`, `c1_nondini_exact_shell_construction_v2`, `c1_periodic_rigidity_transport_v2`, `frontier_c_connected_oscillation_v2`, `frontier_c_fgr_gamma_positive_v3`, `frontier_c_outgoing_and_fgr_v2`) and 4 other audit directories (`independent_audit_fgr_gamma_pos_20261218`, `independent_audit_fgr_gamma_pos_v2_20261218`, `independent_audit_frontier_c_shot4_v2_20261218`, `independent_audit_frontier_c_shot8_v2_20261218`). None is the target, v1, the prior audit or an INPUTS sibling, and I wrote to none of them. The `recurrence/` root mtime changed because those directories were created. |

Mid-audit checks:
- just before the blind freeze, `shasum -c` gave 16/16 OK;
- in Phase B, on the originals, PACKAGE gave 15/15 and INPUTS 34/34;
- at 05:23Z the stat and shasum files were identical to START.

Target files, START = END:

| File | SHA-256 (START = END) | Size (B) | mtime (UTC) |
|---|---|---|---|
| `HANDOFF.md` | `20d9f22f5ba0a986db6e09b3d86eefaeee3309c1d9ed11446ad5254a1a95283c` | 9066 | 2026-12-19T02:40:07Z |
| `PACKAGE.sha256` | `a9789b33291a6f23242c2bbab0e87b66ccdea06bffd1bd6e58a7baf9c0949a3d` | 1242 | 2026-12-19T02:40:07Z |
| `STATUS.md` | `cacbac6aee00cebd5ae212ee04c3eb324d9e8825f9a521ffb9031403eb377e58` | 8417 | 2026-12-19T02:40:07Z |
| `milestone.json` | `670f607f425a198857cb665a690854039af250a44dd5cb84ff7d3c7ef18cd61f` | 5928 | 2026-12-19T02:40:07Z |
| `paper/main.pdf` | `361599e3ce16e1a61df652565bca339d3548c1c672056e8ab51923916b2d4822` | 662591 | 2026-12-19T02:37:55Z |
| `paper/main.tex` | `584e6dd06cf09aa834968feb3748130fe895e32fe397a2e230b170fd32bcbbff` | 204764 | 2026-12-19T02:31:11Z |
| `verify/AUDIT.md` | `22cbea3ec2738898cadcaf028e147494dec2a75be2aab79993107f3cdb0c2621` | 14333 | 2026-12-19T02:40:07Z |
| `verify/INPUTS.sha256` | `1a1de5140126adda9092649837372cb116b4540d94fd42839999f6b028f886c6` | 3921 | 2026-12-19T02:37:41Z |
| `verify/build.log` | `155fa7081801ca8d2f74a9dbc091f99f54e456cc9e2ce207f195908e988d5cac` | 442 | 2026-12-19T02:39:08Z |
| `verify/build.sh` | `7b1d88810efecd0bf6e273c56d146f7b0548039a298fb8f58b8ed05c02dc0ef3` | 1247 | 2026-12-19T02:29:10Z |
| `verify/falsify.log` | `e8816d78bff4092462159b30d42c34986522d6b7d9941f117239ec6767358aae` | 6470 | 2026-12-19T02:37:00Z |
| `verify/falsify.py` | `90f17f6a15fdc209f09b02436c51f131105d17b69e3b72bff3fcea999fea4c39` | 29271 | 2026-12-19T02:36:48Z |
| `verify/guard.py` | `e9d747ffed57710febc481417d518ea42a187b73b63e0196dd4bcce883234889` | 7005 | 2026-12-19T02:37:55Z |
| `verify/identities.log` | `354b39ba43b4e549d83f3514733ef880480cf51f6d80759670ddb5e36f089b5d` | 9983 | 2026-12-19T02:36:48Z |
| `verify/identities.py` | `e661ab10062d27f003e9a5a595c11e49e89f8868b1ae8f21e7675385ac58283c` | 21208 | 2026-12-19T02:32:31Z |
| `verify/reproduce.sh` | `b64da092c49b4468babf682579454a66be39327567731cb40856d571549567d9` | 1741 | 2026-12-19T02:29:10Z |

Blind freeze: 41 files are listed in `hashes/BLIND_FREEZE_SHA256.txt`, with manifest digest `404364a9bb3f5a7ab48650691d3ebfac4b221baf82531270b28982ae84c874ca`. `blind/` stays read-only, and §9 records a final re-verification.

## 9. UTC timeline

All times are 2026-12-19 UTC. The full log is `TIMELINE_UTC.md`.

| UTC | Event |
|---|---|
| 03:33:42Z | Audit directory created. Environment pinned: threads = 1, TMPDIR inside the audit dir, `PYTHONDONTWRITEBYTECODE=1`. |
| 03:34:03Z | START pins for the target, v1 and the prior audit. The `recurrence/` tree followed at 03:34:12Z. |
| 03:34:23Z | **Phase A (blind) begins.** Only v2 `main.tex`, v1 `main.tex` and `REVIEW_FRONTIER_C_SHOT7.md` opened. |
| 03:53:03Z | Diff map done and every changed section read in full. c00 PASS. Blind isolated build: 53 pp, 0 warnings, 34 results, 93 equation labels. |
| 04:03:56Z | c00, c01 and c02 PASS (c01 runs 1–3 miscalibrated, disclosed). c03 launched. |
| 04:33:39Z | c03 27/28, with the pre-registered Plummer C1 FAIL kept. c04 run 1 aborted for my own oversizing. c04b and c05 PASS. |
| 04:58:13Z | c03b SATURATING ×3. c04 37/44, explained by c04c (D-UNIFORM ×4) and c04_posthoc. c00c PASS. `BLIND_VERDICTS.md` finalized. **BLIND FREEZE**: 41 files, digest `404364a9…`, `blind/` set read-only. |
| 04:58:19Z | **Phase B (unblinded) begins**: STATUS, HANDOFF, milestone and `verify/*`. |
| 05:02:03–05:02:17Z | Isolated replay, `PYTHON=python3.15 sh verify/reproduce.sh --with-inputs`: PASS (162/162, 76/76, 53 pp, 0 warnings, byte-identical PDF, inputs 34/34 before and after). |
| 05:04:55–05:05:57Z | Own rebuild in the replay copy. `cmp` against the original `paper/main.pdf`: IDENTICAL. No stray files. Rung 7 scan clean. |
| 05:05:57Z | b01 launched (rule S revised before the first run, disclosed). |
| 05:13:10Z | b01 done: V and G PASS, S INCONCLUSIVE. b02 launched. |
| 05:20:35Z | b02 done: V0, P, Q, L and D PASS; A INCONCLUSIVE; B D-DRIFT (top shell only); C INCONCLUSIVE. Pre-registered FLAG. b04 launched. |
| 05:20:50Z | b03 mutation test: all mutants as expected. |
| 05:27:13Z | b04 done: V PASS, S INCONCLUSIVE (ratios 1.399 → 1.307, falling), F consistent with H. END pins begin. |
| 05:28:09Z | END pins done. Target, v1, prior audit and INPUTS siblings identical. Other changes only in 10 other-session directories. |
| 05:29:30Z | Blind freeze re-verified 41/41 OK. Report written. |
| 05:30:40Z | Final post-report check. A fresh target pin (`hashes/FINAL_target_manifest.txt`) is ALL IDENTICAL to START, including the root dir mtime. `shasum -c` gives 16/16 OK. There are 0 stray files in the target, and the blind freeze is 41/41 OK. The empty `work_tmp/` was removed. **Audit complete.** |

## 10. Evidence index and disclosures

### Blind scripts (frozen, `blind/scripts`, logs in `blind/logs`)

| Script | Result | Calibration disclosures |
|---|---|---|
| c00_inventory | PASS | — |
| c00c_statements | PASS: 34/34 statements byte-identical; tamper control detected | — |
| own build (`blind/build`) | 53 pp, 0 warnings, numbering 1…34 | — |
| c01_local_turn | PASS 53/53 (run 4) | Runs 1–3 miscalibrated; logs kept. |
| c02_orbits | PASS | Fixes to brentq rtol, the half-period reference and the polytrope window. |
| c03_A2_dN_gain | 27/28 | The one pre-registered Plummer C1 FAIL is kept as recorded and explained by c03b (my coarse ξ grid). Smoke-run fixes to svds v0 shape and the ARPACK zero start. |
| c03b (post hoc, rule fixed before the run) | SATURATING ×3 | — |
| c04_A3_units | 37/44 (run 2) | Run 1 aborted at 14.5 GB by my own oversizing. 7 pre-registered FAILs come from my own criteria: C2 random ×2 at D = 8 with 4 samples; D1 ×3 where 0.649–0.652 exceeds my 0.65 cap, meaning faster decay; D2 ×2 on the full-range statistic with a flat tail. All are explained by c04c and c04_posthoc. |
| c04_posthoc | CONSISTENT | — |
| c04b | PASS (run 2) | Run 1's negative-control threshold was miscalibrated. |
| c04c (post hoc, rule fixed before the run) | D-UNIFORM ×4 | A dG/dz error by a factor i was caught before the run. |
| c05_prop12_exponents | PASS 48/48 (run 2) | Run 1 had an int/sympy TypeError. |

### Phase B scripts (`phaseB/scripts`, logs in `phaseB/logs`)

| Script | Result | Disclosures |
|---|---|---|
| replay (`replay/`) | PASS (§5.4) | — |
| b01_extend_author_A3_kepler | V PASS, G PASS, S INCONCLUSIVE | Rule S was revised before the first run; disclosed in the docstring. |
| b02_A3_kepler_shells | V0/P/Q/L/D PASS; A INCONCLUSIVE; B D-DRIFT (top shell only); C INCONCLUSIVE; leading to a FLAG | C's fit range wrongly included the truncated ν = 1/2 shell. That was my design error, kept as recorded. |
| b03_identities_mutation | ALL MUTANTS AS EXPECTED | The `exit=` line was blank under zsh (no PIPESTATUS); exit 0 was confirmed by an identical deterministic rerun. |
| b04_A3_corner_shell | V PASS; S INCONCLUSIVE (ratios 1.399 → 1.307, falling); F consistent with H | — |

### Harness disclosure

- **The harness, not my scripts, writes some files under /tmp.** The Claude Code shell wrapper keeps its own cwd file (`/tmp/claude-…-cwd`), and background-task stdout stubs go under `/private/tmp/claude-501/…/tasks/`.
- **Everything my commands produced stayed in the audit dir.** No script or command of mine wrote to /tmp: TMPDIR, MPLCONFIGDIR and all logs were inside this directory, and background jobs redirected their output into `phaseB/logs` or `replay/`.
- **Read-only cd.** Early in Phase A the shell was briefly `cd`'d into the target to run read-only `cat`. Nothing was written there, as START = END in §8 shows.
