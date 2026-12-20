# REVIEW — Frontier C 16A: gravitational Bedrossian echo-cascade theorem at k=2

**Target (read-only throughout):** `recurrence/frontier_c_echo_cancellation_vs_cascade/` (18 files)
**Auditor:** Claude Opus 5.5 (`claude-opus-5-5`). This is a cross-model audit of a Codex-produced package.
**Mode:** strict blind, then unblinded; hostile throughout.
**Window:** 2026-12-20T02:03:53Z → 2026-12-20T03:22Z (UTC). Local date at the user's site: 19 Dec 2026.
**Outputs:** only inside `independent_audit_frontier_c_16a_echo_cascade_20261219/` (this file, `blind/`, `unblinded/`, `replay/`, `hashes/`, `tmp/`).

---

## 1. Bottom line

Within the paper's declared conditional premises, every audited claim holds as stated:
- Thm 1: damping to T = cδ⁻¹log²(1/δ).
- Prop 2: two signed representations.
- Thm 5 / Cor 8: second pulse at 2L+M, which survives the full linear subtraction, both causal inverses and the reversed order.
- Thm 9: d-stage cascade with gain κ^j at t_j=(dL+jM)/(d−j).
- Cor 10: exclusion of β≥1 on the C¹ ball and β≥s on H^s.

The hostile attack found no false statement and no gap of any size. The premises are: cutoff paper, 15A, launch static gap, spectral exclusion (R). They are provisional, and the package says so.

Reproduction is exact:
- the author replay passes with `--with-inputs`;
- an independent build is byte-identical to the archived PDF;
- the final TeX log has 0 warnings;
- every PACKAGE (17) and INPUTS (38) hash matches;
- 8/8 hostile checker mutations are rejected.

There is **no Rung 7 overclaim**.

| Count | F | SG | LRG | FS | ES |
|---|---|---|---|---|---|
| Blind (frozen 03:14:25Z) | 0 | 0 | 0 | 0 | 3 |
| **Final (after unblinding)** | **0** | **0** | **0** | **0** | **4** |

Definitions, fixed before unblinding:
- **F**: fatal; a statement is false or unrepairable.
- **SG**: significant gap; repair needs a new argument.
- **LRG**: local repairable gap; a short standard repair, with the statement unchanged.
- **FS**: formula slip; a typo, constant, sign or exponent that does not change the conclusion.
- **ES**: editorial suggestion.

Scope notes (S-1…S-5) record declared external dependence and are not counted.

---

## 2. Result-by-result verdicts (final)

VERIFIED-COND means every step that can be checked inside the target was re-derived and agrees. The cited external provisional inputs were not re-proved, and the paper declares them.

| Result | Label (aux no., page) | Final verdict | Key evidence |
|---|---|---|---|
| Thm 1 (direct estimate) | `long` (1, p.2) | VERIFIED-COND | **Bootstrap exponents** (re-derived exactly; b1: 0 FAIL): max loss 17/20000 < b₀ = 20/20000, i.e. margin 3/20000, as HANDOFF also states. Path powers ≥ 1.0615 > 1+1/20. Weight removal needs M√c < a₀/2. Force exponent 1.682667 > 1+17/25 (ES-1). **All-label box:** sup‖q‖_∞ ≤ Cδ^{1+1/20}. **Cubic static coordinate:** sup‖P−U_*−B₀‖_H ≤ Cδ³ follows by reinsertion into 15A Prop 3 (Pexp), ‖P−U_*−B₀‖ ≤ Cε‖P−U_*‖, once ‖P−U_*‖ ≲ δ² (verified in Phase B against the pinned 15A source). |
| Prop 2 (two signed representations) | `signwork` (2, p.3) | VERIFIED | **By hand:** (signedform) and (casimir), every sign, including the vacuum (∂_EΨ = h on both sides, η ≥ 0). **Numerically, on an independent nonlinear model flow with a real vacuum boundary (b3 r4):** (signedform) matches to 4.8e−6/1.1e−6 (d=1/2, RES=2), (casimir) to 1.3e−9, and the pulse test is d-independent to 1e−9. **Controls:** half-square sign flip (121%), J′∂_wh drop (17%) and boundary-term drop (1.7%) all break it. |
| Prop 3 (weighted response) | `weight` (3, p.3) | VERIFIED-COND | (rect) and (harm) checked. Separation \|ms−nt\| ≥ A/4: 0 violations in 3342 brute-force tuples (author: 9696). 3κ−1/8 = −13/128 < −κ/2. Dyadic sums ≤ C/M². |
| Lemma 4 (frequency continuity) | `holder` (4, p.4) | VERIFIED-COND | The split at h^{−3/16} gives h^{1/8} on both sides. |
| Thm 5 (second pulse) | `echothm` (5, p.9) | VERIFIED-COND | **Scaling and phase:** εbL = τε², ε²/b = κ/τ. The (eweak) phase x[(m−2n)L−(n+k)M+mz₁−ny] re-derived. Riemann–Lebesgue keeps only (2,1) and (−2,−1), independent of M. **Survival:** with the Fredholm and disjoint-±x nonvanishing, the result survives both causal inverses. The reversed order J_{g₂}V₁ is O(M⁻ⁿ) with M fixed before τ,κ. **Toy:** d(R_f−V)/εbL = 0.107 → 0.086 → 0.075 (converging, nonzero). |
| Lemma 6 (free centre / trace) | `ecenter` (6, p.10) | VERIFIED-COND | T_m formula, (etrace) π/2, W ∈ L¹_tH, and linear independence of T₂(x₀,ℓ) by ordered pericentres (re-checked in Phase B). |
| Lemma 7 (second-order remainder) | `enonlinear` (7, p.12) | VERIFIED-COND | Exact transport identity re-derived term by term. The bootstrap closes with K large and then κ small. Toy remainder ∝ κ², sharper than the claimed O(κ). |
| Cor 8 (no uniform β>1) | `pulseobstruction` (8, p.16) | VERIFIED | Ratio cτκL^{β−1}. The diagonal τ_j = 1/j, τ_jκ_jL_j^{1/j} ≥ j makes every β > 1 fail on one sequence, with common limit direction S(M)u. The (R)-only first pulse is linear (S-5). |
| Thm 9 (finite amplified cascade) | `cascade` (9, p.17) | VERIFIED-COND | **Times:** t_j from the phases and from the recursion. **Exponents:** all L-powers negative (lag −17/256, −19/256, −15/256; phase −2/256, −3/256, −5/256; HANDOFF and echo.py agree). **Inverse and constants:** the (einverse) loss e^{C₀(d+1)κ} is fixed as L→∞, and the finite Neumann sum (eexpansion) gives κ-independent c_d, C_d. **Termination:** A_L^dV_d → 0. **Toy:** A_j/(bκ^j) has κ-spread 1.0000, with slopes 0, 1, 2 (d=3, 4). The A_f′G term needs the H-route (ES-2). |
| Cor 10 (endpoint) | `endpoint` (10, p.21) | VERIFIED | **C¹, β=1:** η = 1/256, h = 1−η give C¹ size εL^η → 0 and ratio κ^{d−1} → ∞. **H¹:** "this also treats H¹" (C¹ controls H¹ on the patch). **s>1:** σ < min(1,s−1), h = s−σ, η < σ/s give size κL^{σ−1} → 0. All within T = (d+1)L, before the stops. |

**Labeled equations.** All 32 checked labels are OK: (data), (split), (lag), (signedform), (casimir), (wgt), (harm), (shear), (symbol), (rect), (scale), (corr), (unweighted), (elaunch), (efirst), (esecond), (ecenterest), (etrace), (elinear), (eshear), (esmall), (esecondorder), (edyn), (eboot), (ez), (eweak), (elimit), (elaunchlarge), (efinite), (einverse), (erecurse), (eexpansion). (wgt), (harm), (efirst), (esecond) and (ecenterest) are OK-COND on external lemmas. The per-equation table is in `blind/BLIND_VERDICTS.md`.

## 3. Extreme-focus items

- **(a) Thm 1: gain, box, cubic accuracy.**
  - Gain: the weighted bracket C[M⁻²+δ√T+δT^{1−κ/2}log] tends to CM⁻²+o(1) at T = cδ⁻¹log²; weight loss is δ^{−M√c}.
  - Box: sup‖q‖_∞ ≤ Cδ^{1+1/20} holds for all labels.
  - Cubic accuracy: δ³ by reinsertion (above).
  - **No defect; ES-1 (thin force margin, absorbed into C).**
- **(b) Prop 2: signed pairing, vacuum, pulse test.** All three hold, analytically and on an independent numerical model. The author's exact rational check (1783/1200, 3 kernels, 5 deletions) agrees. **No defect.** S-2: the identification with 15A (7.1) is external.
- **(c) Thm 5 / Cor 8.**
  - Matching bounds c·εbL ≤ d_{I₂} and ‖R_f‖_{X(I₂)} ≤ CεbL hold at 2L+M after subtracting V. They are robust to arbitrary static W₀ (mean-zero test).
  - (2,1)/(−2,−1) survives both inverses: R invertible, R̂−1 compact, Fredholm argument, disjoint ±x support.
  - It survives the reversed order: O(M⁻ⁿ), with M fixed first. The toy shows this order of quantifiers is essential (0.233, 0.082, 4.9e−3, 2.3e−7 for M = 2, 5, 10, 20).
  - Toy dressed/bare ratios are 1.658 (attractive) and 0.662 (repulsive): no cancellation.
  - β > 1 is excluded along a sequence with a common normalized limit.
  - **No defect.**
- **(d) Thm 9 / Cor 10.**
  - Setting: M = L^η, ε = κ/L, b = εL^{−h}, h ≥ 1−1/256 (any ζ < 1/64 would do).
  - The residual is of order bκ^j on each window. This holds after removing V (for j ≥ 1, bV_d is o(b) there) and arbitrary static fields.
  - Constants are κ-independent.
  - β=1 is excluded on C¹ and β=s on H^s, s ≥ 1.
  - Every bound is on [0,(d+1)L], before the support and height stops.
  - Concern checked and resolved: the high-packet self-interaction at h ≈ 1−1/256 lies inside the bootstrap lag costs ≤ κL^{−15/256}b.
  - **No defect; ES-2.**

## 4. Findings

| ID | Class | Where | Finding and suggested fix |
|---|---|---|---|
| ES-1 | ES | closure.tex L211–216 (Thm 1 force) | **Margin:** 1/375 (1.682667 vs 1.68). Against the (1+T)^{17/25} loss with T = cδ⁻¹n², n = log(1/δ), this needs sup_n n^{34/25}e^{−n/375} ≈ 1235 (at n ≈ 510). That is finite, so C absorbs it, but the implied constant is ~10³. With constant 1 the inequality holds only for n ≳ 4263. **Fix:** state the margin and that it is absorbed into C. signed.py checks the same strict inequality without the log factor. |
| ES-2 | ES | echo.tex ~L918–940 (Thm 9 phase closure) | **Problem:** A_f′G must be bounded through ∫‖A_f‖_H ≲ √L·b, which gives κL^{−1/2}b. The sup route ∫‖A_f′‖_∞ ≲ TQ gives κL^{1/32}b, which is not o(b). The text ("use V₀ and the integrated H estimate for A_f") is correct but terse. **Fix:** one explicit line. |
| ES-3 | ES | closure.tex L205–209 (Thm 1 loss list) | **Problem:** the four-term max list omits the δ·T·X₀ contribution (loss a₀ = 2/20000). It is dominated, so 17/20000 is unchanged. **Fix:** list it, or add "others lose ≤ a₀". |
| ES-4 *(unblinded)* | ES | verify/AUDIT.md ¶2; diagnostics/signed.py L108–110 | **Problem:** of the "22 rejected instances of 12 distinct changes", three distinct changes do not mutate any computation. They are hand-written false inequalities: `a+b0<b0`, `3/16−1/8<−1/32`, `n²≤10n`. Two more ("extend to long delay", "allow equal harmonics") are single hand-picked instances. The real mutations (5 term deletions × 3 kernels, vacuum continuation, lost harmonic gain) are meaningful. **Fix:** describe the weak ones as exponent sanity checks, not mutations. No mathematical consequence. |

**Scope notes (uncounted; all declared by the package):**
- **S-1.** External provisional premises: cutoff Lem 1–3, 5–8, Thm 4, §2.2; 15A Prop 3, Lem 5–9, §6; launch static gap and Thm 12; (R). STATUS §Premises and main.tex say so, and AUDIT.md says these "require mathematical review".
- **S-2.** Prop 2 ↔ 15A (7.1): the identification is external.
- **S-3.** Rung 7 / C-POS-HIGH open (§6).
- **S-4.** Toy limits: the 1D attractive torus toy cannot test the 3D ℓ-direction Abel/Fredholm nonvanishing, the (d+1)/d frequency separation, or the stellar Ω_E structure. The b3 model tests only Prop 2's algebra.
- **S-5.** The first-pulse part of Cor 8 is the classical linear reversibility obstruction; the paper marks it "(R) suffices".

## 5. Blind numerics (single-threaded, `python3 -B`, TMPDIR = AUD/tmp)

| Script | Final | Earlier flags and cause |
|---|---|---|
| b1 exact bookkeeping (Fraction/sympy) | r2: 0 FAIL | r1: 14, all auditor artifacts (sympy Abs, non-asymptotic L, δ below threshold) |
| b2a toy validation | r2: 0 FAIL | r1: 3 tolerance (peak shift exactly 16/L, dt error 1.4e−3). Bare echo amplitude matches closed form to 2.6% |
| b2b Thm 5 analogue | 4 flags, all triaged; b2b2: 0 FAIL | ‖V‖/εbL ≈ 5e−7 is a numerical floor; remainder slope 1.98 is sharper than O(κ); NC2 and NC3 are Gaussian tails and low self-interaction (refined: 1.3e−8, 9.9e−8) |
| b2c Thm 9 analogue | 1 flag, triaged; b2c3: 0 FAIL | Termination window D₁ = 8 is narrower than the last pulse's rms width 4.9–6.0; no new pulse after t₂+35 |
| b3 Prop 2 identity | r4: 0 FAIL (RES 1, 2) | r1: auditor K(u) quadrature bug; r2/r3: auditor test pulse outside the truncated disk |
| b4 force-margin constant | informational | Gives ES-1 |

## 6. Phase B (unblinded) results

**Package documents read:** STATUS.md, HANDOFF.md, milestone.json, verify/AUDIT.md, verify/{INPUTS.sha256, build.log, check.py, reproduce.sh}, diagnostics/{signed,echo}.{py,log}, PACKAGE.sha256.

**Replay.**
- **Tree:** `replay/landau-damping/…/frontier_c_echo_cancellation_vs_cascade/` mirrors the relative paths. It holds the 18 package files and the 38 pinned inputs. Every original and every copy was hashed against PACKAGE.sha256 and INPUTS.sha256 (`unblinded/logs/u1_build_replay.log`).
- **Command:** `sh verify/reproduce.sh --with-inputs` → exit 0 in 4.9 s (`unblinded/logs/u2_replay.log`).

  ```
  PASS package files 17 receipt evidence 16
  PASS read-only input hashes 38 and verbatim contract
  PASS 22 mutations rejected, 12 distinct changes
  PASS exact echo identities, 8 rejected changes
  PASS fresh build first, PDF byte comparison
  PASS fresh build second, PDF byte comparison
  PASS zero final TeX warnings, missing characters and bad boxes
  PASS PDF pages 22 text and grayscale raster
  PASS labels 45 cited items 4
  Numbered statements 10 equations 31
  SHA256 04422c44…6df88 paper/main.pdf
  PASS serial offline replay
  ```
- **Cleanup:** no `.replay.*`, `.work`, `__pycache__` or `.pyc` left anywhere (find: 0).

**Independent build (outside the author script).** Three pdfLaTeX passes (TeX Live 2026, pdfTeX 1.40.29) with SOURCE_DATE_EPOCH = 1797638400. HOME and the TeX caches pointed inside AUD.
- `cmp` with the **target** `paper/main.pdf`: **IDENTICAL**; SHA 04422c44….
- Final log: 0 hits for the author regex. A broad grep matched only the package names `infwarerr` and `rerunfilecheck`.

**Hostile checker controls (`unblinded/logs/u3_checker_mutations.log`, 0 FAIL).** Each case ran in a fresh copy that was then removed.
- Positive controls:
  - M0: untouched copy passes in local mode.
  - M9: pin drift is invisible to local mode, by design.
- Mutations, each rejected with exit 1 and the right message:
  - M1: stray file → `closed membership`.
  - M2: one byte in short.tex → `hash mismatch`.
  - M3: pinned predecessor drift → `predecessor drift`.
  - M4: PDF bit flip with hashes rewritten → `cmp` differ.
  - M5: contract line 3 removed → `contract line 3`.
  - M6: receipt status set to "passed" → `receipt state`.
  - M7: archived diagnostic log altered → `cmp` differ.
  - M8: injected `LaTeX Warning` → `TeX diagnostic Warning`.

**Diagnostics review.**
- **echo.py:** its exponent list equals the blind values exactly: μ*/2−α = −2/256, ζ+α−μ* = −3/256, ζ−μ*+μ*/2 = −5/256, ζ+α−2μ* = −15/256, ζ+2α−1/8 = −15/256. It checks t_j for orders 2–9 and time centres to order 34, which is broader than the blind d = 2–8.
- **signed.py:** a time-ordered scalar analogue of (signedform); complements the blind phase-space test. ES-4 covers its mutation-count wording.

**Cross-references.** All match:
- STATUS page anchors: Thm 1 p.2, Prop 2 p.3, Thm 5 p.9, Thm 9 p.17, Cor 10 p.21.
- HANDOFF (2.3) = casimir; (5.15) = efinite; (5.16) = einverse; (5.17) = erecurse; (5.18) = eexpansion.
- milestone "Section 5.5" = finite chains; "Section 4" = longer prefix.

**Rung 7 / overclaim check: none found.**
- STATUS L3: "Independent review pending · **Rung 7 and C-POS-HIGH OPEN**".
- STATUS clause 6: "A common compact box is proved for the stated finite windows. All future times remain open".
- STATUS clause 7: "No two infinite sequences … and no open class with a proved equilibrium limit".
- STATUS L17: "no proof of spontaneous seeding … unboundedly many stages … or an absolute late-time force gap".
- milestone: `unfiled: true`, `review.status: pending`, blockers "The all-future box and Rung 7 are unproved", "No submission approval".
- HANDOFF: "Neither this hypothesis nor the entire-future box is proved here".
- Every STATUS/milestone summary sentence matches the corresponding theorem text, including "U_f−P and U_f−U_* in F", "cubic error", "β=s for each fixed s≥1", and the "κ-independent constants, κ-dependent threshold".

## 7. Blind vs unblinded diff

| Topic | Blind (frozen) | Unblinded (package docs / replay) | Outcome |
|---|---|---|---|
| Thm 1 power margin | 17/20000 < b₀ = 20/20000 | HANDOFF and signed.py: "3/20000" | Agree |
| Force slack | 1.682667 > 1.68, log factor implicit (ES-1) | signed.py checks the same strict inequality, without the log factor | ES-1 stands, not addressed by the author |
| Cubic static coordinate | Paraphrased imprecisely via the q/B bounds | Theorem states sup‖P−U_*−B₀‖ ≤ Cδ³; verified via 15A (Pexp) reinsertion | **Auditor correction**; claim confirmed |
| Cascade exponents | lag −17, −19, −15 /256; phase −1/128, −3/256, −5/256 | HANDOFF and echo.py: worst lag −15/256; phase −2/256, −3/256, −5/256 (α = 1/32, ζ = 1/256, μ* = 3/64) | Agree exactly |
| t_j, time centres, termination | Derived for d = 2–8; termination analytic plus toy b2c3 | echo.py: 72 two-circle averages (orders 2–9), 594 centres to order 34, terminal mean | Agree; author coverage broader in d |
| Prop 2 | Analytic plus phase-space model with vacuum (1e−6 to 1e−9) | signed.py exact rational 1783/1200, 3 kernels, vacuum both orientations | Agree; complementary methods |
| Separation \|ms−nt\| ≥ A/4 | 3342 tuples, 0 violations | 9696 pairs | Agree |
| Cor 10 at s = 1 | Checked C¹ and s > 1 | Re-read: "this also treats H¹" | Covered |
| Rung 7 | Paper self-limits (S-3) | STATUS, HANDOFF and milestone all say OPEN / unproved / pending | No overclaim |
| Numerical simulation | Toy simulations b2a–b2c are new evidence, consistent | AUDIT.md: "No numerical simulation … is claimed" | New and consistent; S-4 limits |
| Diagnostic strength | — | 3 of 12 "mutations" are literal inequalities | **New ES-4** |
| Author-flagged review targets | §5.5 termination and Abel injectivity checked | HANDOFF/milestone: "Review Section 5.5 and the terminal vanishing in (5.18)"; AUDIT: "injectivity of the slice argument" | Both verified (internally) |
| Counts | F0 SG0 LRG0 FS0 ES3 | — | Final F0 SG0 LRG0 FS0 ES4 |

## 8. UTC timeline (2026-12-20)

| Time (Z) | Event |
|---|---|
| 02:03:53 | START pins: SHA-256, stat and tree of all 18 target files (`hashes/START_*`) |
| 02:04–02:29 | Blind incremental reading in 9 chunks of ≤250 lines (main 1–250, short, closure, echo ×5, main 250–286); notes appended after each |
| 02:27–02:28 | b1 exact bookkeeping r1 → r2 |
| 02:39–02:56 | b2a toy validation; b2b/b2b2 Thm 5 suite; b2c/b2c2/b2c3 cascade and termination |
| 03:01–03:10 | b3 Prop 2 identity (r1 → r4, with debug scripts) |
| 03:12:10 | b4 force-margin constant |
| 03:14:19 | `blind/BLIND_VERDICTS.md` written |
| **03:14:25** | **BLIND FREEZE**: 38 files hashed (`hashes/BLIND_FREEZE_SHA256.txt`, aggregate 51aeca0f…); blind/ made read-only |
| 03:15 | Unblinding: STATUS, HANDOFF, milestone, verify/*, diagnostics/*, PACKAGE read |
| 03:15:56 | Replay tree built; 17 + 38 hashes verified |
| 03:16:05–03:16:10 | `sh verify/reproduce.sh --with-inputs` → PASS |
| 03:17:34 | Independent 3-pass build; `cmp` identical to target PDF |
| 03:18:14–03:18:29 | Checker mutations M0–M9 → 0 FAIL |
| 03:19:11 | END pins taken; START == END; siblings 38/38 unchanged |
| 03:19:49 | Blind freeze re-verified (38/38 OK, aggregate unchanged) |
| 03:21–03:22 | This report written; hash in `hashes/REPORT_SHA256.txt` |

## 9. Start/end hash table (target; START 02:03:53Z = END 03:19:11Z)

`cmp START_SHA256.txt END_SHA256.txt`, `START_STAT.txt END_STAT.txt` and `START_TREE.txt END_TREE.txt` are all identical. Sizes are in bytes; mtimes are local time (UTC−5) as recorded by `stat`.

| File | Size | mtime | SHA-256 (START = END) |
|---|---|---|---|
| HANDOFF.md | 6599 | 2026-12-19T19:23:27 | 49355c754f345ab6a7b5b77aec5799f440bb3588f0f07c4cf28ef05213ad6bb6 |
| PACKAGE.sha256 | 1413 | 2026-12-19T19:26:30 | 9a1095df8867c2385db97cefa9a57e948ca87929b8471dbbec64529863538a70 |
| STATUS.md | 6516 | 2026-12-19T19:24:57 | ae62208030e3a4e53cd8d21f37bfec1a77974ef4f303d5a2d8fe979a48dcba26 |
| diagnostics/echo.log | 274 | 2026-12-19T19:12:14 | bfe1939f92e899f621b87280704f710ea6bc6720bc0e97f6e7b6ceaf9973e9cd |
| diagnostics/echo.py | 3976 | 2026-12-19T19:21:57 | a5d73672a0c3cb9ed659114125a0f322889373a18a6544a4e5e327d611aad4ab |
| diagnostics/signed.log | 243 | 2026-12-19T19:04:05 | 9ea50f7c2edd50ce3d99204b2e275e04b1cae0735421e8d6192f6199bb52e224 |
| diagnostics/signed.py | 4266 | 2026-12-19T19:04:05 | 57a27e3ba5c9438a0e99a55d8199b98410b15cc5a72d63f53c1fc058aed7ddf7 |
| milestone.json | 9011 | 2026-12-19T19:26:30 | a9ae84ea11154ed706ba6f28e37a5b89b3a0f28aaeb75287ec21618995f3783f |
| paper/closure.tex | 9919 | 2026-12-19T18:56:46 | ca2f1bc376c0a8c8376ca758b485dfc52f191c91e476df6eb3ca9d1ce4701925 |
| paper/echo.tex | 49871 | 2026-12-19T19:16:36 | debcd9f0538e52a2205904e698d4fde7b9e5ec615f1b62d059879cbf25749919 |
| paper/main.pdf | 489012 | 2026-12-19T19:24:58 | 04422c44c35738d95711ced09e907e120c4e07cac45e494008cece6c49df6b88 |
| paper/main.tex | 13734 | 2026-12-19T19:16:36 | 40fe1d19011702808438c5be5c69726cfd64c95c569199d7de9866485c1653c8 |
| paper/short.tex | 9837 | 2026-12-19T18:53:49 | d3a327c7a9ebce24e5846639cd54babb2852649367310336dcc48b7935a9d6ba |
| verify/AUDIT.md | 4734 | 2026-12-19T19:25:28 | 4abb612357b594b7906f3d460fee85220793f86f612adceb9c2f4643ffbfc54c |
| verify/INPUTS.sha256 | 4580 | 2026-12-19T19:04:19 | 336d2e0949a58f722e3f6e921ff51b998aa862bd89ff01b15589177d2ae7dcd4 |
| verify/build.log | 311 | 2026-12-19T19:24:58 | 6e76fe3d57a611a92826be9101f3b88c7b47547a193e3f24dc71c840a7511200 |
| verify/check.py | 7317 | 2026-12-19T19:04:48 | d754f5a4d9df6242cd1352e66eecb2d7ec1b4903c21f326079cdf43f9e5b77fc |
| verify/reproduce.sh | 2088 | 2026-12-19T19:04:48 | 836b2aa3b3d6b1e3617a516def981b9d7c172e68d14e59e77914b5ef534414a7 |

Sibling inputs: all 38 pins in `verify/INPUTS.sha256` were re-hashed in place at END: 38 checked, 0 drifted (`hashes/END_SIBLING_INPUTS.txt`).

## 10. Protocol compliance

- **Git:** zero git commands were run.
- **Records:** no shared registry, handoff or receipt was touched. The CLAUDE.md research-handoff instruction was overridden as directed.
- **Read-only targets:** the target and all siblings were read only. Proof: START == END and 0 sibling drift. Every replay and every mutation ran in copies under `AUD/replay*`; the mutation copies were deleted afterwards.
- **/tmp:** no command I issued wrote to `/tmp`.
  - TMPDIR = `AUD/tmp`, and the replay's own TMPDIR/HOME stayed under the replay root.
  - The independent build's HOME and TMPDIR were under `AUD/unblinded/build_indep/home`.
  - No shell here-docs were used; scripts were written with the Write tool.
  - The tool harness's own internal temp handling is outside my control and is not claimed.
- **Phase A input:** only `paper/*.tex`, read in chunks of ≤250 lines with notes after each. STATUS, HANDOFF, milestone, verify/* and diagnostics/* stayed unopened until after the freeze. The Lemma 6, Cor 8 and Cor 10 re-reads were of paper/*.tex only, and the post-freeze ones are logged above.
- **Execution:** every Python run was single-threaded (OMP/OPENBLAS/VECLIB/MKL/NUMEXPR = 1), `python3 -B`, foreground, with output redirected to logs.
- **Provenance note:** the r2 variant of `b3_prop2_identity.py` was not saved separately. `b3_prop2_identity_r3.py` differs from it only by the resolution multiplier and one extra `pulse:` print line, and its RES=1 output reproduces every r2 number digit for digit (diff: one added line).
- **Wording correction to frozen blind/ files:** where `BLIND_NOTES.md` and `BLIND_VERDICTS.md` call the r4 test pulse "compactly supported", it is precisely a Gaussian of variance 0.025. Its tail at the boundary of the quadrature disk is ≤ e^{−35} ≈ 6e−16, and the free rotation preserves J, so the pulse stays inside the disk. The conclusion is unaffected.
