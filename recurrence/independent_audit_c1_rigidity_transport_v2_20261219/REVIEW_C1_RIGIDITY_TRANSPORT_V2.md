# REVIEW: `c1_periodic_rigidity_transport_v2`

This is a strict, blind, hostile re-audit of the v2 repair, targeted at v1 LRG B-1.

| | |
|---|---|
| **Target** | `recurrence/c1_periodic_rigidity_transport_v2/`. "Transported levels and higher resonances of spherical shells", draft v2, 36 pp., PDF SHA-256 `43757c24…8ae6` |
| **Predecessor** | `independent_audit_c1_rigidity_transport_20261218/REVIEW_C1_RIGIDITY_TRANSPORT.md` (v1: 0 F, 0 SG, 1 LRG, 0 FS, 4 ES) |
| **Auditor** | Claude Opus 5.5, cross-model. Run serially and single-threaded (`OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1`, `python3 -B`). |
| **Date** | 2026-12-19 UTC, 17:00:00Z → 17:52Z (timeline in §9) |
| **Audit directory** | `recurrence/independent_audit_c1_rigidity_transport_v2_20261219/`. All outputs are here and nowhere else. |

---

## 0. Verdict

**v1 finding B-1 [LRG] is RESOLVED.** Appendix A and §8.4 are now written at referee density. Every inequality and identity in the rewrite was re-derived by hand. Each was also checked numerically by blind scripts written from `main.tex` alone, with negative controls; no error was found.

**All four v1 ES items, B-2 through B-5, are RESOLVED.** The v1 diagnostic notes are also addressed:
- **N-1** by documentation, with the cleanup verified.
- **N-2** in part: the diagnostics are strengthened, and the remaining weak ones are disclosed as non-certifying.

**Regressions: none.**
- Outside the edited regions, all v1-verified text is byte-identical.
- All 71 labels keep their numbers: 8 results, and 52 numbered equations, every one of them labeled.
- The new text is consistent with every downstream use in §§9–11.

**Replay: passes.**
- `sh verify/reproduce.sh --with-inputs`, run in an isolated copy, exits 0 in 3 s.
- The 33/33 controls are rejected with their designated messages.
- There are 0 final TeX warnings or bad boxes.
- The rebuilt PDF is byte-identical to the package PDF.
- No `.replay.*` or `.work` residue is left.

**Overclaiming: none.** STATUS, HANDOFF, milestone.json and AUDIT.md all state that Rung 7 is OPEN and that the v2 review is pending. They also say the v1 verdict is not transferred to v2. Every numeric or locational claim in them checks out (§7.1).

### Counts

| Code | v1 open items | **v2: open v1 items** | **v2: new findings** |
|---|---|---|---|
| F (fatal) | 0 | **0** | **0** |
| SG (substantive gap) | 0 | **0** | **0** |
| LRG (local repairable gap) | 1 (B-1) | **0**: B-1 resolved | **0** |
| FS (formula slip) | 0 | **0** | **0** |
| ES (editorial/scope slip) | 4 (B-2…B-5) | **0**: all resolved | **0** |

Four observations are not coded: N-A, N-C, N-D and N-E (§5). Note N-B from the blind phase is **withdrawn** (§8).

**Recommendation.** Accept v2 as a correct, research-grade partial result. The universal bare-C¹ periodic dichotomy stays **open**, which is exactly what the paper and the package documents say.

---

## 1. Protocol actually followed

1. **START pin, 17:00:00Z.** I recorded SHA-256, size, mtime and mode for all 21 target files, plus the file list, directory list and symlinks (0), in `hashes/START_*`. This was done before reading any content.

2. **Phase A (blind), 17:00:15Z–17:39:02Z.** Only three files were opened:
   - v2 `paper/main.tex`, all 1215 lines; every changed passage was read in full;
   - v1 `paper/main.tex`, for the diff and as the negative control in b08;
   - the v1 review.

   STATUS, HANDOFF, milestone.json, PACKAGE.sha256, `verify/*` and `main.pdf` were not opened. Their bytes were hashed and stat-ed only.

   The blind work comprised a line-by-line diff (`blind/diff_v1_v2_main_tex.*`), my own 3-pass builds of v1 and v2, nine blind scripts b00–b08 (117 checks, of which 39 are negative controls), and `blind/BLIND_VERDICTS.md`.

3. **Freeze, 17:39:02Z.** First an interim target check: the target was identical to START. Then the 39 files in `blind/` were hashed into `hashes/BLIND_FREEZE_SHA256.txt` (manifest SHA-256 `838f2e7e…16c2`), and `chmod -R a-w blind` was applied. I checked at END that `blind/` still matches the manifest.

4. **Phase B (unblinded), from 17:39:07Z.** I read STATUS.md, HANDOFF.md, milestone.json, verify/AUDIT.md, all 13 `verify/*` files, PACKAGE.sha256 and INPUTS.sha256. Then:
   - isolated replays R1 and R2 (§7.2);
   - tamper controls on the harness, H1–H9 (§7.3);
   - my own runner for the diagnostics, u01 (§7.4);
   - an equation census, u03 (§7.4);
   - independent hash checks against the original files, u04 (§7.4).

5. **END pin, 17:48:41Z.** SHA-256, stat, file list, directory list and symlinks are **100% identical to START** (§10). The 18 sibling input files were re-hashed against INPUTS.sha256 and are unchanged.

---

## 2. Diff v1 → v2 and regression check

- **Size of the change:** 42 diff hunks. 50 v1 lines removed and 298 v2 lines added (967 → 1215 lines).
- **Where the changes are.** All changes fall in the regions that B-1…B-5 require (b01, C):

  | Region | v1 lines → v2 lines |
  |---|---|
  | Header | 44 |
  | Abstract | 50 (B-3) |
  | §1 | 74 (B-5), 96 (B-4), 116 (B-2) |
  | §2.1 | 140 (B-5) |
  | §8.4 | 667–705 → 687–797 (B-1, B-2) |
  | Theorem 7 statement | 711 → 803 (B-2) |
  | §12 | 891–902 → 983–1004 (B-2) |
  | Appendix A | 903–959 → 1005–1207 (B-1, B-5) |

- **Unchanged text.** All v1-verified material outside those regions is byte-identical in v2 (b01, B01d):
  - Thm 1 / Cor 3 (v1 141–232);
  - §§3–6;
  - §7 with Lemma 6;
  - §8.1–8.3;
  - §8.5;
  - §§9–11;
  - the definition of K_{n,h}.
- **Numbering.** All 71 `\newlabel` numbers are identical (b01). The independent counter census (u03) gives 52 numbered equations per edition, distributed as {1:2, 2:4, 3:10, 4:3, 5:6, 6:2, 7:7, 8:9, 9:0, 10:6, 11:1, 12:0, A:2}. Every one is labeled, and the theorem counter is 8 in both. So the label-based `verify/numbering.py` is complete for this paper.
- **Downstream consistency.** Downstream uses of the rewritten parts are consistent:
  - §9 freezes the factors "as before", which matches the new two-scale paragraph.
  - §11 uses the fixed-a dual-norm variation min(√s, 1/|j|) and the clipped half-angle O(√(s/d)). Both are restated in App. A.
  - Thm 8 uses the band kernel C/√((x−a)(b−x)), which matches the q_D averaging.

---

## 3. Verdict on B-1 [LRG]: RESOLVED

Each v1 sketch item is now a complete argument, and each was verified.

| v1 sketch item | v2 argument (verified) | Blind checks |
|---|---|---|
| §8.4 tests and summation | Minkowski in ℓ²_k. The \|k\| ≤ C₀j count gives C√j. | C02g |
| §8.4 separated indices | \|ly−kν\| ≥ ν\|k\|/2 gives CB/(\|k\|(1+j)). (8.9) is applied by Cauchy–Schwarz. The ℓ²_k sum is CBj^{-3/2}. | C02f, C02h, N02h |
| §8.4 deleted core | (C/j)∫₀^{2h} min(λ₀h/√j, B/(js)) ≤ CB(λ₀ + log 2√j)/j², split exactly at h/√j | C02a/a2, N02a |
| §8.4 pv bounds and cutoff tail | \|Θ\| ≲ B/j² and \|ΔΘ\| ≲ B·min(j^{-2}, √s/j). The variation integral is (2 + 2 log j)/j². The tail beyond J* = ⌈𝓛⁶⌉ costs B𝓛/√J* = o(B), whereas J* = ⌈𝓛²⌉ would fail. | C02b–d, N02b, N02d |
| §8.4 moving-bracket transfer | The field (−P_J, P_ψ) is divergence-free, so there are no boundary terms. Dyadic shells, ρ = o(1), and M³ ≲ G² from the Lipschitz profile. The three costs are Bρ/j², Bρh𝓛/j and B(ρh)^{2/3}𝓛/j, all o(B). Smooth approximation is explicit. | C03a, N03a–c, C02i/N02i, C02j, C02e |
| §8.4 two-scale slope replacement | Δ_J\|dJ/dy\| = −∂_yΔ. \|S\| ≤ Cδ log D + C/D + Ch, then D → ∞ after the limit. No modulus of F′_J is used. Without \|Δ\| ≲ h the cost is δ log(1/h), the loss named in §12. | C02k/k2/k3, N02k |
| App. A measure and folds | W = ½P[a,b,b]·d·P[a,a,b] holds exactly. w = W/(y\|Ω_b\|) and W ≍ d. b_a ∈ [−C, −c] and \|A_D\| ≤ D. | C04a–d, N04a/b |
| (A.1) | θ-chart. The q_D averaging inequality with ‖q_D‖₁ = 2√(2D) and ‖q_D‖_{4/3} = (3(2D)^{1/3})^{3/4}. Young's inequality with 1 + ¼ = ¾ + ½. The rate D^{-1/4} is sharp (fitted exponent −0.2501 on a family that is *not* scale-invariant). | C04e–g, C05a–d, N04c, N05a–d |
| (A.2) and "the shift cost follows from the forward chart" | τ = h/√j, and N/(jτ) = τ because N = h². The shift y → y − 3τ at fixed a gives b ↑ ≍ τ with bounded band count. The cost ∫ sup\|g_b\|/\|Ω_b\| ≲ ετ is now explicit. | C04i, C06a, N06a, C04h/N04h |
| local square bound, division, static freezing | ∫p_j = 4h³j^{-3/2} and Σ(2 + jh)j^{-3/2} = O(1). \|my − n\| ≥ n/2. The j > h^{-1/8} branch uses \|log h\| < 8 log j. (zpF_E)_mn = imyF_E A_m(z_n) and −16π³wyF_E = B. | C06b–h, C06m, C03d/e, N03e, N06b/c |
| transfer in radial area ("smooth approximation asserted") | ∂_p transfer in dr dp with no Jacobian derivative. Diameter cutoff costs εNh²\|log h\|/j². The three band costs are D^{3/2}j^{-2}h/s, D^{1/2}j^{-1}h and D^{3/4}j^{-1}h^{1/2}, summing to CεN/j² for j ≤ h^{-1/8}. The approximation step is written out. | C03b/c, N03d, C06i–l, N06i/l |
| summing the errors | The separated sum and the tail are each ≲ (1 + log(2 + n))/(1 + n), which is square-summable. Then Cauchy–Schwarz and Σ_{n>0}‖z_n‖² = N²/2 give (2.2). | C06n–p, N06n/o |

The full per-step record is in `blind/BLIND_VERDICTS.md` §A.2, which is frozen.

---

## 4. Verdicts on the v1 ES items and notes

- **B-2 [ES] (claims that depend on [Int]): RESOLVED.** b08 found five sentences in v2 that depend on [Int], and each carries a qualifier:
  - l.116: "conditional on the spectral and trace conclusions of that paper, including its Proposition 8".
  - End of §8: "is conditional. Assume … (H1)–(H2) … and assume the nonzero second-harmonic trace of [Int, Prop. 8]".
  - Theorem 7: "assuming the external inputs … including [Int, Proposition 8]".
  - §12: "[Int, Prop. 12] is also external to our proofs".

  The [Int, §3.1] identities are now **derived in-paper**. The derivation was verified for a time-dependent field (b07, C07a–f with N07a–e). It uses X_S transport via J M^{-T} = M J, the identity d/dσ(∇S·η) = 2LS_p/r³, the S_L identity, and the Fourier read-off at lω = kν. The same check run on v1 fails, as it should.
- **B-3 [ES] (abstract): RESOLVED.** The abstract now reads: "We exclude families with a power-law width bound on the active radial critical boundary at one time section, without a derivative modulus or a lower force cutoff." This matches Corollary 3.
- **B-4 [ES] (plateaux): RESOLVED.** Right after Theorem 1: "The periodic points may be in a plateau or in vacuum. The signed weight in (1.2) concerns nearby labels."
- **B-5 [ES] (provenance of (2.2)): RESOLVED.** §1 and §2.1 now point to Appendix A. App. A opens with a single provenance statement, crediting [Gap, §§2–3] and [Int, App. A] together.
- **N-1 (scratch inside the package): addressed.**
  - AUDIT.md states: "For a read-only audit use a private copy."
  - Cleanup was verified on success (R1, R2) and on nine failure paths (H1–H9), with 0 residue in every case.
- **N-2 (tautological diagnostics): partially addressed.**
  - Strengthened: `critical.py` now uses finite differences of the return map; `levels.py` adds a nonquadratic concave chord test; `first.py` uses a discrete Kepler mode with a residual check; `transfer.py` and `bands.py` are new.
  - Still weak: see N-D. AUDIT.md discloses this ("do not test the validity of the full infinite-dimensional arguments").

---

## 5. New findings in v2

None are coded: **F 0 / SG 0 / LRG 0 / FS 0 / ES 0**. These observations are optional and not coded:

- **N-A (notation; blind).** Several symbols are reused with a local redefinition:
  - In App. A: w = W/(y|Ω_b|), τ = h/√j, c = n/m and D (band diameter).
  - In §8.4: Δ = F′ − F, ρ (local-square sup) and D ≥ 2.

  None is ambiguous in context. HANDOFF itself flags the B overload ("This B is a scalar, distinct from the symbol in Appendix A").
- **N-C (AUDIT.md proof map; Phase B).** The row "913–1005" spans §11 (913–982) and §12 (983–1004), but its text describes only §11 and Theorem 8. The §12 derivation is described correctly in the bullets above the map. Cosmetic.
- **N-D (strength of some diagnostics; Phase B).** Three checks are essentially algebraic:
  - `bands.py` part 1 checks the D^{-1/4} exponent on an exactly scale-invariant model, so it amounts to dimensional analysis;
  - in `transfer.py` part 2, the endpoint identity uses closed-form primitives;
  - `critical.py` part 1 is exact matrix algebra.

  These are disclosed as non-certifying. My blind checks cover the substance independently: C05d/N05d fit the exponent on a family that is not scale-invariant; b02k and b03a cover the two-scale and transfer content.
- **N-E (no build log; Phase B).** The protocol refers to a `verify/build.log`, but v2 ships none and none is listed in PACKAGE.sha256. The toolchain is declared in AUDIT.md instead (Python 3.10.14; pdfTeX 3.141592653-2.6-1.40.29, TeX Live 2026). Both were matched exactly here, with `python` and `python3` both resolving to 3.10.14. This is not a defect.

---

## 6. Blind check suite (Phase A, frozen)

The final serial run was `blind/run_all.sh`, from 17:36:44Z to 17:37:31Z, with every script exiting 0 (`blind/logs/SUMMARY.txt`).

| Script | Subject | Positive | Negatives rejected |
|---|---|---|---|
| b00 | v1/v2 3-pass builds: 31/36 pp., 0 warnings, 0 boxes, 0 undefined | (build) | – |
| b01 | label/number identity, change regions, verbatim blocks | 10 | 2 |
| b02 | §8.4 scalar bounds: core, pv, tail, separated, Lipschitz interpolation, two scales | 16 | 6 |
| b03 | divergence-free and ∂_p transfers, Kepler Jacobian, (cross) | 5 | 5 |
| b04 | App. A chart and measure: W identity, w, folds, θ-chart, inverse estimates, \|WF_E\| | 11 | 4 |
| b05 | (A.1): averaging, kernel norms, L² and L⁴ fold bounds, Hölder and clipped angle | 6 | 5 |
| b06 | (A.2) shift, local square, division, freezing, band costs, h^{-1/8} split, final sum | 16 | 7 |
| b07 | §12 identities (time-dependent field) | 6 | 4 |
| b08 | text resolution of B-1…B-5 on v2, with v1 as control; overclaim scan | 8 | 6 |
| **Total** | **117 checks** | **78** | **39** |

**Test-design corrections.** All were defects in my own test code. None changed, weakened or excused a claim of the paper. Each is commented in the scripts.
1. N02a moved to the log-growth regime.
2. C02h floor corrected. 2b: cancellation removed.
3. C03a: C^∞ cutoff.
4. N03c: threshold set relative to noise.
5. C04b: 50-digit finite differences.
6. N04b: evaluated at y ≠ 1.
7. C04c: limit P″(a)²/8.
8. C04h/N04h: 50 digits and smaller d.
9. C04j: 50 digits.
10. C05b: mp precision.
11. N05d: slope fit.
12. C05b: tolerance set at quadrature accuracy.
13. C06b: exact breakpoint. 13b: tolerance 1e-12.
14. N06b: N = h, as intended.
15. C06m: mp arithmetic.
16. C07a: residual relative to the condition number.
17. C07c/d: my ∂²_r field omitted a cos term.

---

## 7. Phase B: unblinded verification

### 7.1 Package documents against the paper

| Claim (document) | Verified |
|---|---|
| "Rung 7 remains OPEN"; review pending; "No new independent verdict is claimed"; the v1 report "applies to the first edition only" (STATUS, HANDOFF, milestone, AUDIT) | ✓ All four documents say so. milestone.json has `unfiled: true`, `review.status: pending`, `base_revision: 0` (U04d). |
| "All eight results and 52 equations retain their numbers" (STATUS, AUDIT) | ✓ b01 (71/71) and u03 (52 numbered equations, all labeled; theorem counter 8) |
| Appendix A is on pp. 32–36; §8.4 on pp. 20–23 with (8.8)–(8.9) | ✓ from the toc of my build: §8.4 p.20, §8.5 p.23, App. A p.32, 36 pp. in total |
| B-2 locations "§§1.2, 8.5, 9 and 12"; B-4 "Theorem 1 and §12"; B-5 "§§1, 2.1 and Appendix A" | ✓ §1.2 is "Single-transition exclusion" (l.98–120), containing l.116. The rest is as in §4. |
| "[Gap] and [Int] denote references 3 and 4" | ✓ The bibitem order is Lip, Dini, Gap, Int. |
| "What is established" table (STATUS) | ✓ Only three rows changed from v1 (Cor. 3, Thm 2(i), Thm 7), and each change mirrors the B-2/B-3 edits in the paper. |
| HANDOFF: h = √B in §8.4; band powers 3/2, 1/2, 3/4 "all positive"; power 2/3 of G; sign −∂_y(F′−F); costs Cδ log D and C/D; §12 identities derived from the variational equation | ✓ Each matches the text (l.770–786, l.1178–1187). |
| AUDIT.md bullets: tail O(B𝓛/√J*); ρ = o(1); sup_L‖g‖ ≲ G^{2/3}; "a bound on the derivative alone would leave … δ\|log B\|"; split at h^{-1/8} | ✓ Each matches the text and my checks (C02d, C02i, N02k, C06m). |
| Replay claims: inventory plus 18 input hashes "before and after"; 7 evidence digests; 10 diagnostics; 33 controls; 36-page byte comparison; numbering; rejection of warnings and boxes; "all 17 files from the original release" | ✓ R1 and u01/u04. The v1 directory holds exactly 17 files: its 16-line manifest plus the manifest itself. |
| "Python … isolated mode without bytecode and with warnings as errors; shell escape disabled; no network" | ✓ The scripts use `-I -B -W error` and `-no-shell-escape`. All imports are standard library (math, fractions, hashlib, json, pathlib, re, sys). |

### 7.2 Isolated replay

The target and its inputs were copied with `cp -Rp` into `replay/`, keeping relative paths:
- `replay/c1_periodic_rigidity_transport_v2/` (21 files, identical to START);
- `replay/c1_periodic_rigidity_transport/` (17 files);
- `replay/independent_audit_c1_rigidity_transport_20261218/REVIEW_C1_RIGIDITY_TRANSPORT.md`.

All 18 INPUTS hashes matched in the copy. In both runs below, `HOME` and `TMPDIR` pointed into the audit directory, and the script then redirects them into its private scratch.

| Run | Command | Result |
|---|---|---|
| **R1** | `sh verify/reproduce.sh --with-inputs` (17:43:24Z–17:43:27Z) | **exit 0.** "PASS exact SHA-256 inventory of 20 files"; "7 evidence digests"; "17 read-only v1 hashes … and 1 audit hash", both before and after; 10/10 diagnostics PASS; **33/33 "PASS rejected"**; "PASS v1 numbering of 8 results and 52 equations"; "**PASS byte-identical PDF with zero final warnings or boxes.**" Log: `unblinded/logs/R1_reproduce_with_inputs.log` |
| **R2** | standalone copy with no siblings, `sh verify/reproduce.sh` (17:44:01Z–17:44:05Z, 3.43 s) | **exit 0.** Same results without the input lines, which supports HANDOFF's claim that the script "also runs from a standalone copy". |
| Residue | `find replay* -name '.replay.*' -o -name .work …` | **0.** `tmp/` and `unblinded/home` are empty. The replay copy is unchanged by R1 (re-hash identical). |
| **Independent `cmp`** | my *blind* build (from main.tex only, SOURCE_DATE_EPOCH = 1797552000, different paths and caches) against the package `main.pdf` | **Byte-identical** (SHA-256 `43757c2407b99ca6…`). This is expected, because `\pdftrailerid{}` and `\pdfinfoomitdate=1` make the bytes independent of the epoch. My blind v1 build is also byte-identical to the v1 PDF (`65210d85…`). |

### 7.3 Negative controls on the replay harness (u02, tampered copies, all rejected)

| Control | Tamper | Gate that fired |
|---|---|---|
| H1 | `--with-inputs` with the siblings absent | `FileNotFoundError` (exit 1) |
| H2 | 1 bit flipped in v1 `verify/fold.py` | `ValueError: input mismatch: ../c1_periodic_rigidity_transport/verify/fold.py` |
| H3 | 1 bit flipped in the v1 review | `ValueError: input mismatch: ../independent_audit_…/REVIEW_C1_RIGIDITY_TRANSPORT.md` |
| H4 | 1 bit flipped in `paper/main.tex` | `ValueError: inventory or digest mismatch` |
| H5 | one extra file in `verify/` | `ValueError: inventory or digest mismatch` |
| H6 | 1 bit flipped in `main.pdf`, with **both manifests resynchronised** | the byte comparison: `cmp` reports "differ" (exit 1) |
| H7 | undefined `\ref` injected, manifests resynchronised | `Typesetting checks failed` |
| H8 | extra numbered equation at the start of §8, manifests resynchronised | `ValueError: result or equation number drift` |
| H9 | `--bogus` | usage message (exit 2) |

All nine left 0 `.replay.*` residue. Test-design fix U1: my first resync wrote a temporary manifest *inside* the package copy, so the inventory gate fired early for H6–H8. After moving it outside, each control reached its intended gate. The tampered copies were deleted afterwards; their outputs are kept in `unblinded/harness/*.out`.

### 7.4 Independent runner, equation census and hashes

- **u01** (my runner, not `reproduce.sh`'s `reject`): 10/10 diagnostics pass. 33/33 controls exit nonzero with the final line exactly `ValueError: <designated message>`. The counts are 10 and 33, with 33 distinct controls, and every flag is present in its script. Total **44/44**.
- **u03**: counter instrumentation of copies of v1 and v2 gives 52 numbered equations in each, all labeled, and theorem counter 8. My first summary line double-counted the closing "[A] 2" row, giving 54. This was corrected in the log; the per-section data were unaffected (U2).
- **u04**, against the original files (**11/11**):
  - PACKAGE.sha256 is exactly START minus itself (20 entries), and every digest matches;
  - the 7 evidence digests in milestone.json match START;
  - the 18 INPUTS digests match fresh hashes of the original siblings;
  - the v1 directory holds exactly its 17 manifest files;
  - the v1 main.tex (`bf173bb3…`) and PDF (`65210d85…`) match the v1 audit pins;
  - both blind PDFs are byte-identical to their package PDFs;
  - there is no residue in the target.

### 7.5 Overclaim audit

Zero overclaiming. The strongest statements in the four documents are scoped as follows:
- "partial analytic result on the fixed-period exterior box";
- "neither settles the unrestricted bare-C¹ periodic dichotomy nor constructs an exact nonstationary C¹-small shell";
- the two-transition applications "assume [Int], including Proposition 8";
- the tests "do not establish the analytic conclusions".

The manuscript keeps every scope limitation (b08, C08f). It adds "**Rung 7 remains open.**" to §12, and the overclaim regex finds no hits (C08g, with an injected-overclaim control in N08g).

---

## 8. Blind vs unblinded diff

| Item | Blind verdict (frozen 17:39:02Z) | After unblinding | Change |
|---|---|---|---|
| B-1 | RESOLVED | STATUS, AUDIT and HANDOFF describe the same repairs. `transfer.py` and `bands.py` agree with the text: identical cost powers and the identical two-scale decomposition. | none |
| B-2…B-5 | RESOLVED | The STATUS dispositions and locations were verified (§7.1). | none |
| New coded findings | 0/0/0/0/0 | 0/0/0/0/0 | none |
| Note N-A (notation) | raised | HANDOFF already flags the B overload | kept |
| Note N-B ("Ch/(Dh)" omits the O(h) boundary term at \|x\| = 1) | raised | **Withdrawn.** The paragraph assumes Dh < 1, so h < 1/D = h/(Dh), and the \|x\| = 1 term (≤ Ch) is already ≤ C·h/(Dh). The text is literally correct. HANDOFF ("two pairs of boundary terms") and `transfer.py` (explicit `2h/(1+r²)` term) prompted the re-reading. | retracted |
| Notes N-C, N-D, N-E | n/a (needed Phase B material) | added | new, uncoded |
| Prediction: blind PDF cmp-identical | predicted | **Confirmed** (U04i, R1) | confirmed |
| Prediction: documents say "B-1 repaired, dichotomy open", no more | predicted | **Confirmed** (§7.1, §7.5) | confirmed |
| Numbering | 71/71 labels | plus 52 equations, all labeled; 8 results (u03) | strengthened |
| Erratum | The header of `BLIND_VERDICTS.md` says "Written 17:38Z–17:45Z" | The end time was an estimate typed before freezing. The file was hashed and made read-only at **17:39:02Z**, so the true window is about 17:37:55Z–17:39:02Z. The frozen file was not edited. | recorded here |

Nothing found in Phase B changes a blind verdict on the mathematics.

---

## 9. UTC timeline (from `TIMELINE_UTC.md`)

| UTC | Event |
|---|---|
| 17:00:00Z | Audit directory created; TMPDIR set to `<audit>/tmp`. START pinned: SHA-256, stat, file and directory lists, 0 symlinks, 21 files. |
| 17:00:15Z | **Phase A begins.** v1 review read in full (255 lines). |
| 17:00:42Z | v1 → v2 diff computed (42 hunks, −50/+298). Reading of v2 begins. |
| 17:01:06Z | v2 lines 1–686 read; rewritten §8.4 next. |
| 17:10:24Z | §8.4, Thm 7 statement and §12 read; App. A begins. |
| 17:17:43Z | App. A (1005–1207) fully read. |
| 17:22:50Z | b00 builds and b01 numbering done. |
| 17:30:17Z | b02–b04 done (test-design fixes 1–9). |
| 17:36:44Z | b05–b08 done (fixes 10–17). Final serial `run_all.sh` until 17:37:31Z, all exit 0. |
| 17:39:02Z | **FREEZE.** Interim target check equals START. 39 blind files hashed; `blind/` made read-only. |
| 17:39:07Z | **UNBLIND, Phase B.** STATUS, HANDOFF, milestone, `verify/*`, PACKAGE and INPUTS read. |
| 17:43:16Z | `replay/` populated and verified. |
| 17:43:24Z → 17:43:27Z | **R1** `--with-inputs`: exit 0. |
| 17:44:01Z → 17:44:05Z | **R2** standalone, no flag: exit 0. |
| 17:44:55Z / 17:45:06Z | u02 harness controls; re-run after fix U1: 9/9 rejected. |
| 17:47:57Z | u01 (44/44), u03 (census) and u04 (11/11) done. |
| 17:48:40Z | Tampered copies removed (outputs kept). |
| 17:48:41Z | **END pinned: 100% identical to START.** `blind/` equals its freeze manifest; 18 sibling inputs unchanged. |
| ≈17:52Z | This report written. The post-write re-verification is in the footer. |

---

## 10. START/END hash table (target: 21 files)

START was pinned at 17:00:00Z, before any content was read. END was pinned at 17:48:41Z. The mtimes are local clock time; epoch values are in `hashes/START_STAT.txt` and `hashes/END_STAT.txt`. The file list, directory list (`.`, `./paper`, `./verify`), symlinks (none) and modes were also identical. `verify/reproduce.sh` is `-rwxr-xr-x`; every other file is `-rw-r--r--`.

| File | Size | mtime (local) | START SHA-256 | END SHA-256 | Same |
|---|---|---|---|---|---|
| `HANDOFF.md` | 6931 | 2026-12-18T22:30:25 | `1291f33e4a9c85ac96c5f104bf74e399d7d1ee74d9c307d6c091457db2376098` | `1291f33e4a9c85ac96c5f104bf74e399d7d1ee74d9c307d6c091457db2376098` | yes |
| `PACKAGE.sha256` | 1657 | 2026-12-18T22:44:46 | `0a8e92e212cd64ee93ed575d3f3c8839562f29be9370f836a11418661ccbb68f` | `0a8e92e212cd64ee93ed575d3f3c8839562f29be9370f836a11418661ccbb68f` | yes |
| `STATUS.md` | 7168 | 2026-12-18T22:30:25 | `250c9cedd615282dcc71b637266de5580c40f332958e9d25fb66cda5b6dcdf00` | `250c9cedd615282dcc71b637266de5580c40f332958e9d25fb66cda5b6dcdf00` | yes |
| `milestone.json` | 5718 | 2026-12-18T22:44:46 | `bcd1144f34c8c3b8eb957d070b7095acdb997bd2f01a996c39f14f7dc315b195` | `bcd1144f34c8c3b8eb957d070b7095acdb997bd2f01a996c39f14f7dc315b195` | yes |
| `paper/main.pdf` | 548252 | 2026-12-18T22:29:35 | `43757c2407b99ca6002d189655b0b9a883183c1046afbe5ab6e6d30ccbef8ae6` | `43757c2407b99ca6002d189655b0b9a883183c1046afbe5ab6e6d30ccbef8ae6` | yes |
| `paper/main.tex` | 132028 | 2026-12-18T22:27:26 | `8ad036df21e1e2b0a821542eff2f99ce989f9505f18f7ee57ff2f5267c0b0e8e` | `8ad036df21e1e2b0a821542eff2f99ce989f9505f18f7ee57ff2f5267c0b0e8e` | yes |
| `verify/AUDIT.md` | 13507 | 2026-12-18T22:31:27 | `eb129a34355434281f3a5e83044a478f8c35c987861fe3a405373e0e2b2f5e56` | `eb129a34355434281f3a5e83044a478f8c35c987861fe3a405373e0e2b2f5e56` | yes |
| `verify/INPUTS.sha256` | 2126 | 2026-12-18T22:22:12 | `c3c175e8f80b670d280b254bfdffbadfe8396255617c9703e77258aac73f38c3` | `c3c175e8f80b670d280b254bfdffbadfe8396255617c9703e77258aac73f38c3` | yes |
| `verify/bands.py` | 1798 | 2026-12-18T22:29:23 | `f0e7b4153bb256cf6ee3aeda2f5989d40ae7d2ffd803e45d7c28dfaf3f198a38` | `f0e7b4153bb256cf6ee3aeda2f5989d40ae7d2ffd803e45d7c28dfaf3f198a38` | yes |
| `verify/critical.py` | 1742 | 2026-12-18T22:28:43 | `1442764fe9cdaf348ab43b7d11201566e2c596987dcf8e8f448531f2c7944247` | `1442764fe9cdaf348ab43b7d11201566e2c596987dcf8e8f448531f2c7944247` | yes |
| `verify/direction.py` | 850 | 2026-12-18T22:20:32 | `ff90be68cf936903b09a745ab99064f7453a105cc61610a5063c966e14bcb229` | `ff90be68cf936903b09a745ab99064f7453a105cc61610a5063c966e14bcb229` | yes |
| `verify/first.py` | 3194 | 2026-12-18T22:29:23 | `58f31ca91abe355cc7c43cece06deb12842ddb935d71c13096073b43d8af7332` | `58f31ca91abe355cc7c43cece06deb12842ddb935d71c13096073b43d8af7332` | yes |
| `verify/fold.py` | 1467 | 2026-12-18T22:20:32 | `2df56c37ccdd28380e5e6c4ded95db1bad08286bb4abd0a7768e3c6f377afa64` | `2df56c37ccdd28380e5e6c4ded95db1bad08286bb4abd0a7768e3c6f377afa64` | yes |
| `verify/indices.py` | 1032 | 2026-12-18T22:20:32 | `9f079d25b6dc548df1dd01f1fb0737870eff0f5b7699628b71b7903f33aa55c2` | `9f079d25b6dc548df1dd01f1fb0737870eff0f5b7699628b71b7903f33aa55c2` | yes |
| `verify/integrity.py` | 3554 | 2026-12-18T22:44:46 | `801b4fbbb77e05a441c2837fe486f6d17a1d9438e3c65bb7a72d1ac213e9e2e5` | `801b4fbbb77e05a441c2837fe486f6d17a1d9438e3c65bb7a72d1ac213e9e2e5` | yes |
| `verify/levels.py` | 1480 | 2026-12-18T22:28:43 | `f769c20399a1343ed06dbba591c95383c1a4b315f6731cc1594a04b685fbe461` | `f769c20399a1343ed06dbba591c95383c1a4b315f6731cc1594a04b685fbe461` | yes |
| `verify/newton.py` | 1256 | 2026-12-18T22:20:32 | `dc062db814f4bf0d12d7560f361dfb55dd584e105be12a2172107af6fd7f1629` | `dc062db814f4bf0d12d7560f361dfb55dd584e105be12a2172107af6fd7f1629` | yes |
| `verify/numbering.py` | 1302 | 2026-12-18T22:29:23 | `f2f307ec4520b2cfc6cb1ab7ec80e8f38be32df9bb8d8d9450535c2d308e024f` | `f2f307ec4520b2cfc6cb1ab7ec80e8f38be32df9bb8d8d9450535c2d308e024f` | yes |
| `verify/reproduce.sh` | 3785 | 2026-12-18T22:29:23 | `b643406f0b7fdede1d2f4f7452411e0cf906a48c5a549fb2beb25b7b9cb95a96` | `b643406f0b7fdede1d2f4f7452411e0cf906a48c5a549fb2beb25b7b9cb95a96` | yes |
| `verify/return.py` | 1826 | 2026-12-18T22:20:32 | `7caa045388ee736c1b8210257a07d4cd480b45581ed6c9e5a176e742e71d2a46` | `7caa045388ee736c1b8210257a07d4cd480b45581ed6c9e5a176e742e71d2a46` | yes |
| `verify/transfer.py` | 2723 | 2026-12-18T22:28:07 | `47e428875c01a74a732cfd23bc195f3a609450bcbcecbe5ddb422b47fd3ac9b0` | `47e428875c01a74a732cfd23bc195f3a609450bcbcecbe5ddb422b47fd3ac9b0` | yes |

**21/21 identical.** `cmp` of each START and END file (FILELIST, SHA256, STAT, DIRLIST, SYMLINKS) reports IDENTICAL.

---

## 11. Hygiene record

- **Git:** zero git commands run.
- **No /tmp writes:** TMPDIR was `<audit>/tmp`, which is empty at END. TeX HOME, TEXMFVAR, TEXMFCONFIG and TEXMFCACHE were redirected inside the audit directory. Python ran with `-B`. The session scratchpad under `/private/tmp` was not used.
- **Read-only target and siblings:** the target is 100% identical START → END. The 18 sibling input files were re-hashed against INPUTS.sha256 at END and are unchanged. No build or replay ran in any sibling or in the target; all ran in copies.
- **Outputs:** written only inside this audit directory. No shared registry, handoff, milestone or memory file was touched, and the CLAUDE.md research-handoff instruction was overridden as directed.
- **Execution:** serial and single-threaded throughout; logs were redirected in the foreground.

## 12. Artifact index (inside the audit directory)

- `REVIEW_C1_RIGIDITY_TRANSPORT_V2.md`: this report.
- `TIMELINE_UTC.md`
- `hashes/`: START, INTERIM_PRE_UNBLIND and END pins, plus `BLIND_FREEZE_SHA256.txt`.
- `blind/` (read-only): `BLIND_VERDICTS.md`, the diff files, `scripts/b00–b08`, `run_all.sh`, `logs/` (including SUMMARY.txt), and `build/` (v1 and v2 builds).
- `unblinded/`:
  - `scripts/`: u01_controls.py, u02_harness_controls.sh, u03_eqcount.sh, u04_hashes.py;
  - `logs/`: R1, R2, u01–u04, replay hash checks, the start/end table;
  - `harness/*.out`;
  - `eqcount/`.
- `replay/` and `replay_standalone/`: verified clean copies used for R1 and R2.
- `tmp/`: empty.

---

**Post-write re-verification (2026-12-19T17:51:51Z).** Target SHA-256 and stat (21 files) are identical to START: **ok**. `blind/` is identical to `hashes/BLIND_FREEZE_SHA256.txt`: **ok**. `.replay.*`, `.work` and `__pycache__` residue in the audit directory and target: **0**. Entries in `tmp/`: **0**. Mismatches among the 18 sibling inputs: **0**. Files: `hashes/FINAL_RECHECK_SHA256.txt` and `hashes/FINAL_RECHECK_STAT.txt`.
