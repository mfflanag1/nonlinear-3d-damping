# REVIEW: Frontier C Shot 8 v3 (`frontier_c_complete_cubic_echo_v3`)

**Strict blind hostile targeted re-audit of *Dressed cubic response and critical equilibrium arcs: three tests for spherical gravitational relaxation*.** The paper has 78 pp., 41 numbered results and 132 labeled equations. v3 is a surgical polish of Shot 8 v2 that addresses LRG-1, ES-1 and ES-2 of `REVIEW_FRONTIER_C_SHOT8_V2.md`.

* **Auditor.** Claude Opus 5.5 (`claude-opus-5-5`) in Claude Code. One auditor, no subagents, no network, no external model.
* **Target.** `recurrence/frontier_c_complete_cubic_echo_v3/` (16 files), kept read-only throughout.
* **Outputs.** Only in `recurrence/independent_audit_frontier_c_shot8_v3_20261219/`.
* **UTC window.**
  * START pin 2026-12-19T17:56:40Z
  * blind freeze 18:04:15Z
  * replay 18:05:14Z–18:05:28Z
  * END pin 18:06:48Z
  * report written after END (§7)
* **Constraints honored.**
  * Zero git commands. No registry, handoff, memory or shared-state updates. The CLAUDE.md research-handoff instruction was overridden as directed.
  * Zero `/tmp` writes. `TMPDIR` pointed at `tmp/` inside the audit dir, which is empty at the end. The session scratchpad under `/private/tmp` was never used.
  * The target and every sibling stayed read-only. START equals END (§8). PACKAGE 15/15 and INPUTS 56/56 re-verify on the originals at END.
  * All Python ran single-threaded with `OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, always with `-B`, and `-I` for every script. Blind scripts used the default `python3` (3.10.14). Phase B used `python3.15` (3.15.0), the build.log interpreter.
  * Everything ran in the foreground and serially, with logs redirected into the audit dir.
* **Blind discipline.**
  * Phase A opened only three files: v3 `paper/main.tex`, v2 `paper/main.tex` (for the diff and byte comparison) and the v2 review.
  * Before the freeze no v3 STATUS, HANDOFF, milestone, PACKAGE, INPUTS or verify/* file was opened. The START pin hashed and stat'ed all 16 target files without displaying them.
  * The 12 blind files were SHA-256 frozen into `hashes/BLIND_FREEZE_SHA256.txt` before unblinding. That file's hash is `489fa3d2f2e640107e089fd8e3e94b914ce3c12a1163d7084314a4e893edd04f`.
  * At END the freeze re-verifies 12/12, and no blind file is newer than it.
* **Scope disclosure (targeted re-audit).**
  * Phase A viewed these v3 `main.tex` ranges in full, about 1250 lines:
    * L60–179: abstract, §1 and Thm 1
    * L1120–1254: Lem 10 with its proof, and the (near) preamble
    * L1380–2106: all of Prop 12's proof, Cor 13, Thm 14 and the stellar twist (5.37)
    * L2270–2404: Thm 17 and Cor 18, for the ES-1 scope
    * L3978–4107: Thm 35
  * Targeted greps cover the rest.
  * Every other line is **byte-identical to v2**, as proved in §3. Its verdict is inherited from the v2 audit (41/41 PASS, 132/132), not re-derived here.
* **Disclosure.**
  * At the start of Phase B, one read-only `cat STATUS.md` left the shell's working directory inside the target for one command. I returned it to the audit dir at once, and nothing was written. This is logged in `logs/timeline.txt`, and START = END confirms it.

---

## 0. Verdict

| Severity count | F | SG | LRG | FS | ES |
|---|---|---|---|---|---|
| v2 review (baseline) | 0 | 0 | 1 | 0 | 2 |
| **v3 blind** (frozen 2026-12-19T18:04:15Z) | **0** | **0** | **0** | **0** | **0** |
| **v3 final** (after Phase B) | **0** | **0** | **0** | **0** | **0** |

* **LRG-1: CLOSED.**
  * The new paragraph in Prop 12 (v3 L1910–1920) lists the products explicitly: ℓ^{2+2+2}, ℓ^{2+2+7/2} and ℓ^{4+7/2} ≤ ℓ^{15/2} ≤ ℓ^8 before the band sum, and ℓ^{10} ≤ ℓ^{12} after.
  * The arithmetic is exact and the bookkeeping is accurate. It is complete up to dominated sub-products and self-contained.
  * My independent trace of every term in the small-band proof gives a pre-summation maximum of ℓ^{15/2}, attained by a listed product. The true total is ≤ ℓ^{17/2}.
  * 139/259, b > 4915/259 and the crossing weight log^{−4776/259} are preserved verbatim.
  * The blind log-budget script passes 52/52 exact rational checks, including negative controls.
* **ES-1: CLOSED.** The launch C^1 dependence is now stated in Lemma 10, Theorem 14 and the passage clause of Theorem 1, consistent with the unchanged Lemma 10 proof (L1157–1160). The scope is exact (§2.2).
* **ES-2: CLOSED.** Theorem 35 cites the uniform outer-turn twist (5.37) at both places it is used: simple interior roots (L4039) and the cutoff lower bound (L4050). Both follow from (5.37) by monotonicity and the mean value theorem.
* **No regression.**
  * 7 diff hunks (the 6 clarification sites plus the version line), 0 structural tokens.
  * 6158 lines are byte-identical to v2.
  * 36/41 result units and 38/41 statements are byte-identical.
  * 41/41 result numbers and 132/132 equation numbers are preserved, in order. My blind map equals the compiled v3 `main.aux` 132/132 and 41/41.
* **41/41 results PASS** (36 inherited by byte identity, 5 re-verified at the changed text). **No labeled equation is false (132/132).**
* **Package.**
  * `sh verify/reproduce.sh --with-inputs` passes in an isolated mirror on the exact build.log toolchain: Python 3.15.0, pdfTeX 1.40.29 / TeX Live 2026, pdfinfo 26.02.0. Exit 0 in 14 s.
  * Hashes: PACKAGE 15/15 and INPUTS 56/56.
  * Diagnostics: 215 exact and 100 adversarial pairs. The logs regenerate byte-identically and `cmp` equal the shipped ones.
  * The final TeX pass has 0 warnings and the PDF has 78 pages. An explicit separate build is **`cmp`-identical** to the shipped `paper/main.pdf` (`1a8a23d4…5917`).
  * Nothing stray is left behind.
* **Rung 7.** It stays open in the abstract (L77), STATUS, HANDOFF, AUDIT and milestone. **There is zero overclaiming.**

## 1. Severity legend (unchanged from the v2 review)

* **F (fatal):** the stated result is false or its proof cannot be repaired.
* **SG (substantive gap):** the proof is missing a non-routine argument.
* **LRG (locally repairable gap):** a routine but missing step.
* **FS (false sub-statement or formula slip):** a false formula or sub-claim with no effect on the main conclusion.
* **ES (editorial slip):** presentation only.

## 2. The three closed items

### 2.1 LRG-1: log-power product bookkeeping in Proposition 12

**v3 text (L1910–1920).**

> (maximal), the capped derivatives and (secondlow) each cost at most ℓ², the mask area ℓ⁴. The two uses of (high) are on separate terms, each costing at most ℓ^{2+1+1/2} = ℓ^{7/2} including one dyadic sum and chart motion. In (sqcancel) the costs for a differentiated weight with two low factors, the same weight with one low factor and (high), and the mask area with (high) are respectively ℓ^{2+2+2}, ℓ^{2+2+7/2} and ℓ^{4+7/2}, all at most ℓ^{15/2} ≤ ℓ^8 before the band sum and ℓ^{10} ≤ ℓ^{12} after allowing two more powers for summation.

**The component costs, checked against the proof body.**

| Component | Equation | Cost | Source in proof |
|---|---|---|---|
| Suffix maximal | (5.23) | ℓ² | Dyadic suffix decomposition over about ℓ levels × the ℓ of (5.12) movingtime (L1643–1659) |
| Capped derivatives | (5.24) | ℓ² | Inherited from (5.23). The sup on retained cells carries no area (L1673–1696) |
| Mask area | — | ℓ⁴ | The square of (5.23), by Chebyshev and the cell H¹ bound (L1676–1677). (5.26) csource uses only √area = ℓ² |
| Low test | (5.29) | ℓ² | Lem 11 summed over bands ≤ N₀ (≤ ℓ²), plus √ℓ from (near) (L1832–1839) |
| High estimate | (5.28) | ℓ^{7/2} | Base ℓ² + one dyadic sum N₀ < N ≤ L (ℓ) + chart motion (√ℓ) (L1758–1814) |

**Independent term-by-term trace** (`blind/scripts/logbudget_v3.py` §B).

| Term | Log power |
|---|---|
| First (high), B₀ = f̃Z (V_h part of (5.25)) | ℓ^{11/2} |
| V_l part by integration by parts: endpoints, B₂, 𝒟Z via (5.26), V₀∂_θZ | ℓ⁴ each |
| (5.31) endpoints ‖Z_I‖_∞‖Q₂‖², 𝒟Z_I·Q₂², V∂_IZ_I·Q₂², V₀∂_θZ_I·Q₂², Z_I·Q₂·B₂ | ℓ⁶ each |
| (5.31) Q₂V_h via the second (high), B₀ = f̃Z_IQ₂ | ℓ^{15/2} |
| Mask replacement G → χḠ (L1697–1703); first endpoint | ℓ⁴; ℓ² |

* **Maximum ℓ^{15/2}.** It is attained by a v3-listed product, and the v3 list dominates every traced term.
* **The two (high) uses really are separate additive terms.** One is the V_h part of ∫f̃ZV_I; the other is the Q₂V_h part of (5.31).
  * This matters. Charging both to one product gives 2+2+7/2+7/2 = 11, and 11+2 = 13 > 12. The package guard has exactly this negative control.
* **Logs inside b in (5.27).** They enter only as b/N₀, where every R-power is negative: −1/240, −173/360, −21/80 and −19/45 at ε = 1/120, D = 1. They are absorbed by the power margin.
* **Summation.**
  * The J-sum (Cauchy–Schwarz, √(3S/L)) and the block sum are lossless.
  * Only the band sum (about ℓ dyadic bands D < R^{3ε}) costs one power. v3 allows two, so the true small-band total is ≤ ℓ^{17/2}.
  * The large bands D ≥ R^{3ε} are explicit in L1603–1607 and cost ≤ ℓ².
* **Arithmetic and monotonicity.** All exact: 7/2, 6, 15/2, 15/2, max 15/2 ≤ 8, and 8+2 = 10 ≤ 12. Because ℓ = log(2+R) ≥ log 3 > 1, ℓ^a increases in a.

**Downstream** (Cor 13, Thm 14 and Thm 1 are byte-identical to v2; (5.14) still states log^{12}).

* Exact checks:
  * q = 7/6 − ε = 139/120
  * γ = q/(q+1) = 139/259
  * p = 1+1/(2q+1) = 259/199
  * b > 26/p − 1 = 4915/259; at the threshold the Hölder exponent is exactly −1
  * R = L^{120/259}ℓ^{1440/259}
  * 24 − 1440/259 = 12 + q·1440/259 = 4776/259
* For any true budget k ≤ 12 the stated constants remain valid. For example, k = 10 needs only b > 4119/259 and log^{3980/259}. They are conservative, not tight.
* Negative controls:
  * k = 13 would change them to 5313/259 and 5174/259.
  * ε = 0 returns the old power 7/13.
  * A hypothetical ℓ^{21/2} product would exceed ℓ^{12}.

**Verdict.**

* The paragraph is complete for its purpose: every product of three or more log-bearing factors sits in (5.31), and the rest are sub-products.
* It is accurate (exact and conservative) and self-contained (it cites only labels in the same proof).
* It supplies exactly the product structure that LRG-1 found missing. **CLOSED.**

### 2.2 ES-1: launch C^1 dependence

* **What v3 adds.** The sentence "The constants may depend on the trajectory, including its launch C^1 norm" now appears:
  * in Lemma 10 (L1146–1147)
  * in Theorem 14 (L1996–1997)
  * in Theorem 1 as "Passage constants may depend …" (L141–142)
* **Consistency.** It matches the unchanged proof sentence in Lemma 10 (L1159–1160): "The modulus constant here may depend on the initial C^1 bound." The proof uses the constant extension to t < 0.
* **Scope.**
  * Lemma 10 is used only at L1241 (the Lem 11 preamble), L1483 and L1630 (Prop 12). These feed Cor 13 → Thm 14 → the passage clause of Thm 1.
  * Thm 17's Cδ² ("constants uniform down to both axes") and Cor 18's Cδ^{11/6} do not use Lemma 10, and the (1.3) route to selection is qualitative.
  * Theorem 1's qualifier "Passage constants" is therefore exactly scoped.
* The guard checks the sentence in all three statements. **CLOSED.**

### 2.3 ES-2: the (5.37) cross-reference in Theorem 35

* **What v3 adds.**
  * L4038–4039: "The uniform outer-turn twist (twist) makes such roots simple."
  * L4050–4051: "On these slices (twist) gives |mΩ_*−ξ| ≳ c_e(a)−c+s₀(a)."
* **Hand check.**
  * (5.37) gives ∂_cT_* ≥ π min(−q′)/(6(max q)^{3/2}) > 0 at fixed a, uniformly through the vacuum boundary (L2090, with −q′ > 0 beyond the surface at L2068–2069). Hence ∂_c(mΩ_*) ≤ −mc₀′ < 0.
  * An interior root is therefore simple, and |mΩ_*−ξ| ≥ mc₀′|c−c_*| by the mean value theorem.
  * On a cutoff slice, mΩ_*−ξ ≥ 0 decreases to s₀ at c_e, so it is ≥ s₀ + mc₀′(c_e−c).
* (twist) is (5.37) in my blind map, in the v2 compiled table and in the v3 compiled aux. **CLOSED.**

## 3. Regression check: v2 → v3 `main.tex`

| # | v2 lines | v3 lines | Location | Change |
|---|---|---|---|---|
| 1 | 58 | 58 | Header | "SHOT 8 V2 … 18 DECEMBER" → "SHOT 8 V3 … 19 DECEMBER" |
| 2 | 141 | 141–142 | Thm 1 statement | + passage-constant launch C^1 sentence (v2 text kept verbatim) |
| 3 | 1145 | 1146–1147 | Lem 10 statement | + launch C^1 sentence (v2 sentence kept verbatim) |
| 4 | 1908–1917 | 1910–1920 | Prop 12 proof | Log paragraph rewritten with explicit products (10 → 11 lines) |
| 5 | 1993 | 1996–1997 | Thm 14 statement | + launch C^1 sentence (v2 sentence kept verbatim) |
| 6 | 4034–4035 | 4038–4040 | Thm 35 proof | + "(twist) makes such roots simple" ("of such a root" moved into it) |
| 7 | after 4044 | 4050–4051 | Thm 35 proof | + "On these slices (twist) gives …" |

* **Byte level** (`blind/scripts/structure_check.py`, difflib on raw byte lines).
  * 6158 aligned lines are byte-identical. 16 v2 lines become 23 v3 lines (6173 → 6180).
  * **0 structural tokens** in any hunk: no `\label`, `\begin`, `\end`, `\section`, `\\`, `\nonumber`, `\tag` or counter command.
  * New `\eqref`s point only to existing labels: maximal, secondlow, high, sqcancel, good and twist.
* **Numbering.**
  * An independent parser gives identical ordered maps for v2 and v3: 41 results and 132 labeled equations.
  * All 188 labels are identical and in order. There are no duplicates and no undefined refs.
  * The map equals the v2 review's compiled table 132/132 and 41/41. After unblinding it equals the compiled v3 `main.aux` 132/132 and 41/41.
* **Per result** (`blind/scripts/result_units.py`; unit = result through the next result).
  * **36/41 units byte-identical.**
  * The 5 touched units are #1, #10, #12, #14 and #35. Every line outside a hunk is byte-identical: 123/125, 111/113, 518/529, 110/112 and 252/257.
  * **38/41 statements byte-identical.** The other 3 (Thm 1, Lem 10, Thm 14) only gained the ES-1 sentence.
* **Package cross-check.** The guard's edit list `(58,1,1) (141,1,2) (1145,1,2) (1908,10,11) (1993,1,2) (4034,2,3) (4045,0,2)` equals my blind diff exactly.

## 4. Observations (not counted)

1. **Dominated products are not written out.** The LRG-1 paragraph enumerates the (5.31) products only. The first (high) use (ℓ^{11/2}) and the V_l integration-by-parts terms (ℓ⁴) are sub-products of listed factors and are dominated.
2. **The "mask area with (high)" bucket over-counts.** I find no term where the ℓ⁴ area multiplies a (high) estimate. The area enters only the χḠ replacement, and (5.26) uses its square root. The over-count is harmless.
3. **The summation allowance is conservative.** "Two more powers for summation" needs only one. The stated ℓ^{12}, 4915/259 and 4776/259 are conservative but kept, which is correct and consistent with "numbering and exponents unchanged".
4. **Intermediate constants are not annotated.** Prop 12's C_φ, Cor 13 and the Lem 11 preamble (L1238–1248) inherit the launch-C^1 dependence under the global convention at L123–124 ("we prove statements for one fixed launch"). The v2 repair named only Lem 10 and Thms 1 and 14.
5. **Package documentation (Phase B).** The `verify/AUDIT.md` §Downstream paragraph "Each use of (5.28) costs at most two powers of ℓ beyond the weight" is byte-identical to v2. It keeps the v2 convention, with the dyadic sum and chart motion charged separately. The v3 manuscript and AUDIT §Clarifications use the inclusive ℓ^{7/2}. Both give ≤ ℓ^8, so this is not a contradiction.
6. **Cosmetic.** v3 source line 1996 is 89 characters. This affects the source only, not the PDF.

## 5. Phase B: unblinded package audit

1. **Read after the freeze, as data:** STATUS.md, HANDOFF.md, milestone.json, PACKAGE.sha256, and verify/{AUDIT.md, build.log, build.sh, reproduce.sh, guard.py, INPUTS.sha256}.
   * The STATUS v2→v3 table describes the same products (ℓ⁶, ℓ^{2+2+7/2}, ℓ^{4+7/2}), the same three ES-1 statements and both (5.37) uses as my blind findings.
   * It also describes "six clarification sites and the version line", which matches my 7 hunks.
2. **Hashes on the originals** (`unblinded/verify_hashes.py`, my own script).
   * PACKAGE 15/15. The inventory is exactly the manifest plus PACKAGE.sha256.
   * INPUTS 56/56, all inside `recurrence/` and outside the target. By directory:

     | Directory | Files |
     |---|---|
     | Shot 8 v1 | 16 |
     | Shot 8 v2 | 16 |
     | Shot 7 v1 | 11 |
     | Shot 7 v2 | 4 |
     | Poisson v2 | 2 |
     | physical_echo | 2 |
     | v2 review + log check | 2 |
     | Shot 7 review | 1 |
     | CONTRACT | 1 |
     | alltime | 1 |

   * Milestone: `unfiled: true`, review `pending`, 14 evidence entries equal to PACKAGE minus milestone.
   * Repeated at END: identical.
3. **Replay.**
   * The mirror is `replay/recurrence/frontier_c_complete_cubic_echo_v3/` plus the 56 inputs at their relative paths, 72 files in all.
   * Before running, the mirror target was `diff -r`-identical to the original and re-verified 15/15 and 56/56.
   * Command: `PYTHON=python3.15 sh verify/reproduce.sh --with-inputs`, run once, serially, in the foreground. Exit 0 in 14 s. The log is `unblinded/replay_run.log`.
   * Guard results:
     * package: OK
     * inputs: "Matched v2 diagnostics and all source outside seven edit sites", Shot 7 v2 blocks byte-for-byte, 56 inputs
     * both logs `cmp`-equal the shipped ones (215 and 100)
     * build: 78 pages, clean final pass, v1 maps matched, log products, launch norms and twist references checked, byte-identical PDF
     * inputs again, then package again
   * The `.replay.*` directory was removed by the guard.
4. **Explicit build with `cmp`.**
   * `sh verify/build.sh "$PWD/.work"` in the mirror, followed by `guard.py build`: both exit 0.
   * `cmp unblinded/explicit_build_main.pdf <ORIGINAL>/paper/main.pdf` succeeds: **byte-identical**, SHA `1a8a23d446932acde4867384c05eea1c41599ac7a8b4f3307dc0557319bf5917`, `Pages: 78`.
   * There are 0 warning, overfull, underfull, missing-character, undefined-reference or error lines in `main.log`.
   * `.work` was deleted afterwards.
5. **Diagnostics regenerated independently** (`python3.15 -I -B -W error`).
   * `identities.py`: 216 lines, 215 `PASS` and all unique. `falsify.py`: 101 lines, 100 `PASS` and all unique. 0 FAIL.
   * Both `cmp`-equal the **original** shipped logs.
   * The v3 diagnostics and logs are byte-identical to v2's (the same SHA-256 values as the v2 review), so the v2 cross-interpreter results carry over.
6. **guard.py.**
   * The edit-site list equals my blind diff.
   * The (twist) = 5.37 check, the launch-norm sentence in all three statements and both Theorem 35 twist sentences are present.
   * Six log-product strings are required.
   * The rational log budget is checked, peak 15/2 ≤ 8 and 8+2 ≤ 12, together with the **double-(high) negative control** 2+2+7 > 8.
   * The 41/132 maps are pinned to the v1 baseline hash.
   * There is no `\cite/\input/\include`, and the PDF must match byte for byte.
7. **Rung 7** (`unblinded/rung7_overclaim_scan.log`).
   * "Rung 7 remains open" appears in `main.tex:77` ("including unweighted selection and open-set convergence"), STATUS:5, HANDOFF:9, AUDIT:45 and milestone:7.
   * The scans for overclaim phrasing ("closes/resolves Rung 7", "damping is proved", "unconditional …") return nothing, and "unconditional" occurs nowhere.
   * "Independent review of v3 is pending" is consistent across all documents. **There is zero overclaiming.**

## 6. Blind-vs-unblinded diff

| Item | Blind (frozen) | Unblinded | Change |
|---|---|---|---|
| Counts F/SG/LRG/FS/ES | 0/0/0/0/0 | 0/0/0/0/0 | none |
| LRG-1 | CLOSED. Products ℓ⁶, ℓ^{15/2}, ℓ^{15/2}; max ℓ^{15/2}; ≤ ℓ^{10} ≤ ℓ^{12}; true total ≤ ℓ^{17/2} | STATUS and AUDIT give the same three products, ℓ^{15/2} ≤ ℓ^8 and 10 ≤ 12. Guard: double-(high) control | Concordant. My trace confirms why "separate terms" is necessary |
| ES-1 | CLOSED. Three statements; scope exact | STATUS: "All three statements now allow dependence …". Guard checks the exact sentence in all three | none |
| ES-2 | CLOSED. L4039 and L4050 cite (5.37) | STATUS and guard: both twist sentences and (twist) = 5.37 | none |
| Edit sites | 7 hunks (6 sites + version line) | Guard list identical; STATUS says "six … and the version line" | none |
| Numbering | Source map = v2 compiled table 132/132, 41/41 | v3 compiled `main.aux` 132/132, 41/41 | none |
| 139/259, 4915/259, 4776/259 | Re-derived exactly (52/52) | STATUS, HANDOFF and AUDIT; build verified | none |
| Package-level | n/a | AUDIT §Downstream keeps the v2 "two powers beyond the weight" convention (observation 5) | New uncounted observation |

The unblinded documents contradicted no blind verdict, and they revealed no manuscript error that the blind phase missed.

## 7. UTC timeline

```
2026-12-19T17:56:35Z  audit dir created (empty check)
2026-12-19T17:56:40Z  START pin: SHA-256, size/epoch-mtime and file and dir lists of the 16 target files (hashes/START_*)
2026-12-19T17:56:46Z  Phase A: v2->v3 diff (blind/diff_v2_v3_main_tex.diff)
2026-12-19T17:57:03Z  Phase A: notes initialized
2026-12-19T18:04:15Z  BLIND FREEZE: 12 files in blind/ -> hashes/BLIND_FREEZE_SHA256.txt (before any unblinding)
2026-12-19T18:04:19Z  Phase B begin (unblinding)
2026-12-19T18:04:25Z  Disclosure: cwd briefly inside the target after a read-only cat; nothing written
2026-12-19T18:05:03Z  Phase B: PACKAGE 15/15, INPUTS 56/56 on the originals
2026-12-19T18:05:08Z  Phase B: replay mirror built (72 files)
2026-12-19T18:05:14Z  Phase B: replay start (PYTHON=python3.15 sh verify/reproduce.sh --with-inputs)
2026-12-19T18:05:28Z  Phase B: replay end, exit 0 (14 s)
2026-12-19T18:05:43Z  Phase B: explicit build.sh + guard build; PDF cmp-identical to the original; .work removed
2026-12-19T18:06:06Z  Phase B: diagnostics regenerated and cmp-equal (215/100); blind map vs compiled aux 132/132 + 41/41
2026-12-19T18:06:15Z  Phase B: Rung 7 overclaim scan (zero overclaiming)
2026-12-19T18:06:48Z  END pin: file list, SHA-256, STAT and dir list all IDENTICAL to START; originals 15/15 + 56/56; freeze 12/12
2026-12-19T18:06:59Z  END_MODES.txt recorded; tmp/ empty; mirror clean and re-verified 15/15 + 56/56
after END             report written; hashes/FINAL_AUDIT_OUTPUTS_SHA256.txt pinned immediately after
```

Blind artifacts, with mtimes in UTC (all before the freeze) and their frozen SHA-256:

| Blind artifact | mtime (UTC) | SHA-256 (frozen) |
|---|---|---|
| `blind/diff_v2_v3_main_tex.diff` | 17:56:46Z | `0d5defc61463e370…` ✓ |
| `blind/scripts/structure_check.py` | 17:57:52Z | `4a5e45f6d8d8318c…` ✓ |
| `blind/scripts/structure_check.log` | 17:57:55Z | `39a81d05dd15b14f…` ✓ |
| `blind/V3_NUMBER_MAP.txt` | 17:57:55Z | `4638296194214cb4…` ✓ |
| `blind/scripts/map_vs_v2review.py` | 17:58:05Z | `537545c7a84fcd6b…` ✓ |
| `blind/scripts/map_vs_v2review.log` | 17:58:05Z | `3eeb26578c8f0779…` ✓ |
| `blind/scripts/logbudget_v3.py` | 18:02:30Z | `669ea514b5586940…` ✓ |
| `blind/scripts/logbudget_v3.log` | 18:02:33Z | `c502480c1f30fadf…` ✓ |
| `blind/scripts/result_units.py` | 18:03:06Z | `5d3efecbb386bb18…` ✓ |
| `blind/scripts/result_units.log` | 18:03:06Z | `9f5f72b38f965404…` ✓ |
| `blind/BLIND_NOTES.md` | 18:03:57Z | `70c91639c514b5b0…` ✓ |
| `blind/BLIND_VERDICTS.md` | 18:04:10Z | `d749529392144f23…` ✓ |

## 8. START/END hash table for the target

The table lists sizes and epoch mtimes as pinned. The human-readable mtimes in `hashes/*_STAT.txt` carry an explicit local offset (−0600). The true UTC mtimes are 2026-12-19T17:32:16Z to 17:34:39Z.

| File (under `recurrence/`) | Size (B) | Epoch mtime | START SHA-256 | END SHA-256 | Identical |
|---|---|---|---|---|---|
| `frontier_c_complete_cubic_echo_v3/HANDOFF.md` | 12663 | 1797701665 | `e9d18ee545b0188218181771a536398a7266fb1deabad86107fa9bf8542c0c9b` | `e9d18ee545b0188218181771a536398a7266fb1deabad86107fa9bf8542c0c9b` | yes |
| `frontier_c_complete_cubic_echo_v3/PACKAGE.sha256` | 1242 | 1797701679 | `2091f296e62b90087e160558e9625d9ce870d3987d54ddca3b8c908334671747` | `2091f296e62b90087e160558e9625d9ce870d3987d54ddca3b8c908334671747` | yes |
| `frontier_c_complete_cubic_echo_v3/STATUS.md` | 11229 | 1797701665 | `457ae53bfc5f17f5df9f9ba65b1d83ce6c6416fb04dcd97f8de0a72323d251a5` | `457ae53bfc5f17f5df9f9ba65b1d83ce6c6416fb04dcd97f8de0a72323d251a5` | yes |
| `frontier_c_complete_cubic_echo_v3/milestone.json` | 5828 | 1797701679 | `af6e47d94a369cdc5a1be764b0805621f5299d74df9aa98a46573ad084e3e131` | `af6e47d94a369cdc5a1be764b0805621f5299d74df9aa98a46573ad084e3e131` | yes |
| `frontier_c_complete_cubic_echo_v3/paper/main.pdf` | 832949 | 1797701602 | `1a8a23d446932acde4867384c05eea1c41599ac7a8b4f3307dc0557319bf5917` | `1a8a23d446932acde4867384c05eea1c41599ac7a8b4f3307dc0557319bf5917` | yes |
| `frontier_c_complete_cubic_echo_v3/paper/main.tex` | 305049 | 1797701599 | `8884e3eb2e0315b1c2eff0395dfac476c2580094c80229ebe24233b243190b48` | `8884e3eb2e0315b1c2eff0395dfac476c2580094c80229ebe24233b243190b48` | yes |
| `frontier_c_complete_cubic_echo_v3/verify/AUDIT.md` | 18769 | 1797701665 | `8add849404ed6b8d4f7fef8f03566812ff5dc095073781e60e2f7bdcf5b22438` | `8add849404ed6b8d4f7fef8f03566812ff5dc095073781e60e2f7bdcf5b22438` | yes |
| `frontier_c_complete_cubic_echo_v3/verify/INPUTS.sha256` | 6635 | 1797701599 | `8ffa26f07bdf789716981bfe461968396055d729009c2b0c221c1a8ce4866854` | `8ffa26f07bdf789716981bfe461968396055d729009c2b0c221c1a8ce4866854` | yes |
| `frontier_c_complete_cubic_echo_v3/verify/build.log` | 509 | 1797701626 | `160f0ae7f06e76fd9adfb594aeadec802c459dad2bf98f6f3f1e763e0178fee3` | `160f0ae7f06e76fd9adfb594aeadec802c459dad2bf98f6f3f1e763e0178fee3` | yes |
| `frontier_c_complete_cubic_echo_v3/verify/build.sh` | 1247 | 1797701563 | `97c3433d470f25bb264940d7e6e181310e63ff42ab09142a974d88165faf94da` | `97c3433d470f25bb264940d7e6e181310e63ff42ab09142a974d88165faf94da` | yes |
| `frontier_c_complete_cubic_echo_v3/verify/falsify.log` | 8274 | 1797701536 | `651038c180f1399a7e5d4582d0a3a384c1afb48bcc4c014e0593f3b7cb067516` | `651038c180f1399a7e5d4582d0a3a384c1afb48bcc4c014e0593f3b7cb067516` | yes |
| `frontier_c_complete_cubic_echo_v3/verify/falsify.py` | 35296 | 1797701536 | `844e0bd501357aef8c5a0dab48622f33a83ac45f3c37229b2ae562af5964a0b4` | `844e0bd501357aef8c5a0dab48622f33a83ac45f3c37229b2ae562af5964a0b4` | yes |
| `frontier_c_complete_cubic_echo_v3/verify/guard.py` | 10814 | 1797701626 | `a1e473f5304c83132fba663ad9dd7c39a4ade79a3ca905453070d5670c582b1a` | `a1e473f5304c83132fba663ad9dd7c39a4ade79a3ca905453070d5670c582b1a` | yes |
| `frontier_c_complete_cubic_echo_v3/verify/identities.log` | 13207 | 1797701536 | `8bfba51ed735fa682416db9a25f82d88a01fe6622f6f9a84f1f4f748926c6c1f` | `8bfba51ed735fa682416db9a25f82d88a01fe6622f6f9a84f1f4f748926c6c1f` | yes |
| `frontier_c_complete_cubic_echo_v3/verify/identities.py` | 28507 | 1797701536 | `cb389cfe626f59ef2391dddd6764b58313cb569e1e65003e22c5f3add5e89cd9` | `cb389cfe626f59ef2391dddd6764b58313cb569e1e65003e22c5f3add5e89cd9` | yes |
| `frontier_c_complete_cubic_echo_v3/verify/reproduce.sh` | 1744 | 1797701536 | `f67a96f24f7ffbdb9c08b724ab11b5240ded74ef20d4e877a59165ffb243723e` | `f67a96f24f7ffbdb9c08b724ab11b5240ded74ef20d4e877a59165ffb243723e` | yes |

* **SHA-256: 16/16 identical, i.e. 100% IDENTICAL.**
* `hashes/END_CHECK.txt` reports START == END for each pin: file list, SHA256, STAT (size, epoch mtime, readable mtime, path) and dir list.
* At END, on the originals: PACKAGE 15/15 and INPUTS 56/56.
* The Phase A blind inputs (v2 `main.tex` and the v2 review) are unchanged.
* `hashes/END_MODES.txt` records permissions at END for reference. Modes were not part of the START pin, and nothing in this audit ran chmod or wrote to the target.

## 9. Audit artifacts

* **`blind/`:** the 12 frozen files (§7).
* **`unblinded/`:**
  * `verify_hashes.py`
  * `hashes_on_originals.log`, `hashes_on_mirror_before.log`, `hashes_on_mirror_after.log`
  * `replay_run.log`
  * `explicit_build.log`, `explicit_build_main.{pdf,aux,log}`, `explicit_build_pdfinfo.txt`
  * `regen_{identities,falsify}_py3.15.log`
  * `blind_map_vs_aux.{py,log}`
  * `rung7_overclaim_scan.log`
* **`hashes/`:**
  * `START_{filelist,SHA256,STAT,dirlist}.txt`, `START_blind_inputs_SHA256.txt`
  * `BLIND_FREEZE_SHA256.txt`
  * `END_{filelist,SHA256,STAT,dirlist,MODES}.txt`, `END_CHECK.txt`
  * `FINAL_AUDIT_OUTPUTS_SHA256.txt`, written after this report
* **`logs/timeline.txt`**
* **`replay/`:** 72 files (the target copy plus 56 inputs at mirrored relative paths). No `.replay.*`, `.work`, `__pycache__` or `.pyc` is left. The mirror re-verifies 15/15 and 56/56 after the replay.
* **`tmp/`:** empty.
