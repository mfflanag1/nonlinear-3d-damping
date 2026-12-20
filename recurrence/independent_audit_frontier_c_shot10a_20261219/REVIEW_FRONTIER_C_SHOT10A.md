# Strict blind, hostile, cross-model review: Frontier C · Shot 10A

**Target:** `recurrence/frontier_c_selfconsistent_poisson_and_wall3/`. This is "Binding, coherent forcing and harmonic intervals in spherical stellar dynamics": 25 pp., 17 numbered results, 62 labeled equations. Producer: Codex (milestone.json).
**Reviewer:** Claude Opus 5.5 (`claude-opus-5-5`), an independent model. I had no access to the author's reasoning.
**Date:** 2026-12-19. The audit ran from 19:18:23Z to about 20:10Z.
**Audit directory:** `recurrence/independent_audit_frontier_c_shot10a_20261219/`. Every output lives here.

## 0. Bottom line

| | |
|---|---|
| **Verdicts** | **17/17 results HOLD.** Theorem 16 and Corollary 17 hold *conditionally* on the transfer hypothesis (8.5), which the paper states as an input. No verdict changed between the blind and unblinded phases. |
| **F / SG / LRG / FS / ES** | **0 / 0 / 4 / 2 / 4** |
| **Labeled equations** | 62/62 accounted for. 61 were re-derived by hand and/or checked by script; (8.5) is a stated hypothesis. |
| **Blind scripts** | 8 scripts, **294 checks pass, 0 fail; 44/44 negative controls rejected**. Runs were single-threaded with `python3 -B`. |
| **Package replay** (`sh verify/reproduce.sh --with-inputs`, isolated `replay/`, serial) | exit 0. **PACKAGE 14/14 OK, INPUTS 5/5 OK, 375 exact + 63 numerical comparisons, each with its false control rejected (375 + 63)**. Final TeX pass shows **0 warnings**. **Two fresh 25-page builds are byte-identical to `paper/main.pdf` (cmp)**. **0 stray `.replay.*`/`.work`**. |
| **Independent cross-checks** | hashlib re-hash (not shasum) of all manifests: OK. My own epoch-pinned rebuild is **cmp-identical** (SHA-256 `95ab1d74…6177`). Harness mutation tests: **14/14 behave as required**. |
| **Rung 7** | **No overclaim.** "Rung 7 remains open/OPEN" appears in the paper (l.152), STATUS, HANDOFF, AUDIT and milestone. The abstract ends "None of these results settles the full convergence problem". |
| **Target integrity** | **END = START for all 15 files**: SHA-256, size, mtime, tree stat (including directory mtimes) and file list. |

**Assessment.** I found no error that affects any statement. The four LRGs are places where a referee would ask for one more paragraph. The two FSs are wording slips. The ES items are optional, and one of them concerns the verification harness rather than the mathematics. The paper is exceptionally careful about scope. Every limitation I flagged blind (vanishing binding margin in Theorem 3, the finite-window lower bound in Theorem 9, the conditional Section 8) is stated in the paper itself and repeated in STATUS and HANDOFF.

## 1. Protocol and compliance

| Requirement | Done | Evidence |
|---|---|---|
| Pin START SHA-256 and stat before any reading | 19:18:28Z | `hashes/START_SHA256.txt`, `START_STAT.txt`, `START_TREE_STAT.txt`, `START_FILELIST.txt` |
| Phase A opens **only** `paper/main.tex` | yes. STATUS, HANDOFF, milestone, PACKAGE and verify/* stayed unopened until 20:03:18Z. `paper/main.pdf` was only `cmp`'d. | `blind/BLIND_NOTES.md` header; TIMELINE |
| Incremental reading in chunks of about 250 lines, with notes after each chunk | 8 chunks (l.1–1916) | `blind/BLIND_NOTES.md` |
| Fresh blind scripts: single-threaded, `-B`, with adversarial negative controls | b01–b08 plus `chk.py` | `blind/scripts`, `blind/logs` |
| 17/17 blind verdicts, then FREEZE and hash `blind/` *before* unblinding | 20:03:11Z: 44 files. Manifest SHA-256 `6ee6cc75…98e9`. `blind/` set to `chmod a-w`. Re-verified at the end: 44/44 OK, and no file under `blind/` is newer than the freeze. | `blind/BLIND_VERDICTS.md`, `hashes/BLIND_FREEZE_SHA256.txt` (+`.sha256`) |
| Isolated replay that mirrors relative paths | `replay/recurrence/{frontier_c_selfconsistent_poisson_and_wall3, angle_time/notes, frontier_c_sub_half_passage, frontier_c_complete_cubic_echo_v3}` | TIMELINE 20:04:06Z |
| No git; no `/tmp`; no here-docs; target and siblings read-only | Zero git commands. `TMPDIR` pointed at `AUD/tmp` for every command. Scripts were written with the Write tool or `python3 -c`, never here-docs. No write outside AUD (see §8 for the limits of this claim). | END = START; INPUTS re-verified |
| No registry, handoff or memory updates | none (the CLAUDE.md research-handoff instruction was overridden by the user, as instructed) | — |

## 2. Finding categories and counts

I fixed these definitions before unblinding (`blind/BLIND_VERDICTS.md`):
- **F**: the result is false, or the proof cannot be repaired along the given lines.
- **SG**: a substantive gap that needs a new idea and could change a statement.
- **LRG**: a standard step written at sketch density, believed correct.
- **FS**: a fixable slip with no effect on any result.
- **ES**: an editorial or scope suggestion.

| Cat. | # | ID | Location | Finding |
|---|---|---|---|---|
| **F** | **0** | — | — | — |
| **SG** | **0** | — | — | — |
| **LRG** | **4** | LRG-1 | Lemma 1, second claim (the 7/8 bound for perturbed wells) | Compactness plus variance ≤ distance to invariants plus Rellich, given in a few lines. It is standard and it is what Lemma 11's limsup ≤ 7/8 and (7.7)'s 15/16 rely on, so a referee will want the compact negative-energy region and the convergence p→p_* in measure written out. |
| | | LRG-2 | Lemma 4, first claim (window-average mass and slice bounds) | Correct but compressed: area preservation at fixed j, r³ scaling. |
| | | LRG-3 | Lemma 10 Hölder control at the boundary and turn set; (6.8) qreg | The u^{-1/4} majorant against the arcsine density is correct (I re-derived it). The regularity of q in (6.8) is asserted at plausibility level. |
| | | LRG-4 | Lemma 14, continuity of the response | A 1/2-Hölder density on annuli via an L¹ translation modulus, in sketch form. AUDIT.md's (9.1)–(9.6) row covers part of it (strong L¹ convergence of the coefficient). |
| **FS** | **2** | FS-1 | l.693 | "γ = q/(1+q) = 1/2" is printed next to the condition q<1. For q<1, q/(1+q) < 1/2 strictly, so the value 1/2 is the endpoint only. Presentational. |
| | | FS-2 | l.1451–1452 | "for T large" should read "on T ≤ c₀ε^{-2/5}, by decreasing c₀". The mechanism given in the text is right; the window is bounded above, not taken to infinity. AUDIT.md's (7.7)–(7.9) row says the same thing correctly. |
| **ES** | **4** | ES-1 | whole paper | 13 labels are never referenced: eq:abelcorr, actions, bulk, center, comparestar, def, ec, escape, grazing, prefix, trainwork, vp, lem:flow. |
| | | ES-2 | abstract | The phrase "with transfers restricted to harmonic sweeps" is accurate but understated. Consider "conditional on a stated transfer hypothesis (8.5)". Theorem 16 already says "Under the hypotheses of Section 8", and l.142, 1474–1483 and 1537 are explicit. |
| | | ES-3 | Lemma 4, (3.3) | (1+\|s\|)^5 is valid but not optimal. At fixed action the Schur/block structure gives linear growth. A one-line remark would stop readers suspecting a loss. |
| | | ES-4 *(unblinded, harness)* | `verify/check.py` package gate | The Rung 7 gate checks the substrings `"Rung 7"` and `"OPEN"` separately. Mutant m11 ("**Rung 7 is CLOSED by this packet. OPEN questions are cosmetic.**", with the receipt re-hashed) is **accepted** (exit 0). Suggest matching the phrase `Rung 7 remains OPEN` and rejecting `closed|resolved|settled` near "Rung 7". This has no effect on the current packet, whose wording is correct. |

Observations that are not counted as findings:
- **O-1.** The author's "false controls" in `exact.py` and `numerical.py` are value-discrimination controls: a wrong formula must give a different value. They are not mutation tests of the checker. My mutation tests (§5) show that the harness does catch real perturbations.
- **O-2.** `exact.py` "escape margin signs" uses a conservative 7/5 gain and a static excess surrogate. The dynamics are covered by my B03 simulation (gain 1.478–1.489 → 3/2).
- **O-3.** `numerical.py` "Kepler work" is the fundamental theorem of calculus along a path, and is disclosed as "not a VP simulation". All numerical items are honestly labeled as finite diagnostics. Neither the paper (l.1898) nor AUDIT.md uses them as proof inputs.

## 3. 17/17 verdict table (blind verdict, then unblinded verdict)

| # | Result | Eqs | Key independent evidence | Blind | Unblinded | Notes |
|---|---|---|---|---|---|---|
| 1 | Lemma 1 Radial gap | 2.1–2.3 | 2B''=4πρ+m/r³ and ∫p w²dv=ρ re-derived. B02: λ_max = 0.599 / 0.594 / 0.588 / 0.575 < 3/4 on Lane–Emden k=1.2/1.5/2/3. Uncentered and hollow-density controls rejected. | HOLDS | **HOLDS** | LRG-1 |
| 2 | Prop 2 Global smallness | 2.4–2.5 | Exponents a^{6/5}, a^{4/3}, a^{5/3}, δ^{2/3}; contradiction 2 ≤ √3 (B01). Agrees with AUDIT.md. | HOLDS | **HOLDS** | — |
| 3 | Thm 3 Escape from initially negative energies | 2.6–2.7 | B03 N-shell dynamics: excess/(εh/a²) ≈ 0.99 ≤ 9/8; E_U(0) ≈ −0.25 εh/a² < 0; shell gap ≥ 0.11h; gain 1.478–1.489 → 3/2 > 5/4; escape certified. Controls (no shell, shell behind, deficit 3, half window) rejected. | HOLDS | **HOLDS** | Margin → 0, as stated |
| 4 | Lemma 4 Comparisons and transport | 3.1–3.4 | (3.1)/(3.2) on Plummer (B04); δ^{1/7} three-way balance (B01). | HOLDS | **HOLDS** | LRG-2, ES-3 |
| 5 | Lemma 5 Prefix | 3.5–3.7 | Mode factor to 8e-16; ±m pairing; k^{*l} ≤ c l⁹2^{1−l}w₈ (max ratio 1.95); multiplier ratio (B05). | HOLDS | **HOLDS** | — |
| 6 | Thm 6 Exclusion of isolated compact profiles | 4.1–4.5 | (4.1)–(4.5) re-derived; ‖χ'*W‖>0; growing band-pass window control (B05); K^{-1/2-ε} (B01). | HOLDS | **HOLDS** | — |
| 7 | Thm 7 Work before first loss of binding | 5.1–5.4 | Hölder weight: b=2.5 finite, b=2 log-log divergent control (B05). | HOLDS | **HOLDS** | b>2 is sharp for this Hölder route |
| 8 | Lemma 8 Signed trace | 5.5–5.6 | B06 exact log-space dyadic sums saturate at min(3/4, 4/(6−μ)) for μ = 0, .3, .5, .8, 1; log at μ=2/3; worst-case mass step: signed slope 1.511 vs unsigned 1.000; K_h even/odd control. Agrees with exact.py "trace" groups. | HOLDS | **HOLDS** | The 3/2 is numerically essentially sharp |
| 9 | Thm 9 Flat energy law and forced oscillation | 6.1–6.2 (proof 6.3–7.9) | ε²·ε^{-2/5} = ε^{8/5}; all three horizon constraints ε^{2/3}T^{5/3}, ε^{1/4}T^{5/8} and εT^{5/2} give ε^{-2/5}; bootstrap 5/8 < 1 (B01). Identical to AUDIT.md's (7.7)–(7.9) row. | HOLDS | **HOLDS** | FS-2 |
| 10 | Lemma 10 Response of crossing orbits | 7.1–7.2 | Jacobian (c−a)B[a,a,c]B[a,c,c] to 1e-6; πω³ density; Abel inversion with \|g\|≤Ca (B04); (1−K̂₀(ω_h))^n>0 (B05). | HOLDS | **HOLDS** | LRG-3 |
| 11 | Lemma 11 Monotone rearrangement with a plateau | 7.3–7.4 | Area inequality over 500 random laws, with the equality case and a non-monotone control; duality; D_b = ΣD(z) ≥ 0 on permutations; plateau-only rearrangement gives D_b = 0 (B07). | HOLDS | **HOLDS** | — |
| 12 | Lemma 12 Projected rearrangement | 7.5–7.9 | Exact identity to 1e-9; worst-case rough 1/4-Hölder Z̄: pairing/D_b^{5/8} flat (log-slope 0.015), while the 1/8-Hölder and exponent-0.675 controls grow; (7.6) at near-circular Plummer orbits (40-digit mpmath) bounded, with the 1/2-exponent control blowing up; L^{8/3} finite vs L^{12} divergent in R⁶ (B07). | HOLDS | **HOLDS** | 5/8 is attained, not beaten, in the toy |
| 13 | Lemma 13 Contact estimate | 8.1–8.9 | (8.9) closed form to 1e-7; realizable straddles xy/d ≤ 2.0; area/(d^{3/2}log(2/d)) bounded and area/d → 0. Controls: affine point O(1), cubic inflection ~d. (8.7) on Plummer; kernel ≤ 2.44√(min/(x+y)); fixed-action turn motion ≤ 0.04d vs fixed-energy ~d/(b−a) (B08). | HOLDS | **HOLDS** (cond. on 8.5) | — |
| 14 | Lemma 14 Fixed-law response | 9.1–9.3 | D_P G₀ = Z − Π_P Z; k₀ odd; I_E = 1/Ω; ∂E = Π_P Z (B04). | HOLDS | **HOLDS** | LRG-4 |
| 15 | Lemma 15 No nonzero continuous direction | 9.4 | Concavity of s^{3/4} over 3000 random intervals, including a=0; the s^{5/4} control fails as it should (B08). | HOLDS | **HOLDS** | — |
| 16 | Thm 16 First exits at generic fields | 9.5–9.6 | Baire argument; (9.6) splitting; last term/d ≤ Cd^{1/2}log(2/d) → 0 (B01, B08). | HOLDS (cond.) | **HOLDS (cond. on 8.5)** | ES-2 |
| 17 | Cor 17 Field arc with arbitrary fibers | — | Logic re-derived: countably many isolated points, Lebesgue points, absolute continuity ⇒ constant arc. | HOLDS (cond.) | **HOLDS (cond. on 8.5)** | — |

**Five major result groups (the user's extreme-focus list):**
- (a) (4.1)–(4.5) and Thm 6: HOLD.
- (b) Prop 2 and Thm 3: HOLD.
- (c) Thm 7 and Lemma 8: HOLD.
- (d) Thm 9 and Lemmas 10–12: HOLD. ε^{8/5}, the 5/8 power and L^{8/3} were each verified by hand, symbolically and by stress tests with negative controls.
- (e) Lemma 13, Thm 16 and Cor 17: HOLD, conditional on (8.5). d^{3/2}log(2/d) was verified in closed form and on realizable straddles with κ=0 and cubic negative controls.

The full 62-equation status table is in `blind/BLIND_VERDICTS.md` (frozen). Summary: 61 re-derived and/or script-checked; 8.5 is a hypothesis; 6.8 is accepted at plausibility level (LRG-3).

## 4. Package replay (Phase B)

Toolchain:
- macOS 26.6.2;
- pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026), the version AUDIT.md records;
- pdftotext (Poppler) 26.02.0;
- Python 3.10.14 (≥ 3.9 as required);
- `/usr/bin/shasum` and `/usr/bin/cmp`.

Run: `sh verify/reproduce.sh --with-inputs` inside `replay/recurrence/frontier_c_selfconsistent_poisson_and_wall3`. Serial, foreground, `TMPDIR` set (the script re-points it to its own `.replay.*` job dir), thread variables set to 1. Time 20:04:15Z → 20:04:20Z, 4.87 s real. Log: `unblinded/replay_reproduce.log`.

| Check | Required | Observed |
|---|---|---|
| PACKAGE.sha256 | 14 OK | **14/14 OK** (and 14/14 again by independent hashlib on both the original and the replay, U01) |
| INPUTS.sha256 (`--with-inputs`) | 5 OK | **5/5 OK** (and 5/5 by hashlib against the original read-only siblings, re-verified at END) |
| Receipt gate | unfiled, pending, evidence bound | "Local evidence and unfiled pending receipt OK." Independently: 13/13 evidence hashes match, `unfiled=true`, `review=pending` |
| Exact comparisons | 375 + false controls | **375 rational comparisons and 375 false controls**; `cmp` against the stored exact.log OK; log groups sum to 375 (29 groups) |
| Numerical comparisons | 63 + false controls | **63 numerical comparisons and 63 false controls**; `cmp` against the stored numerical.log OK; 10 groups sum to 63 |
| Final TeX warnings | 0 | **0** (check.py gate, and my own independent regex on my own rebuild) |
| Page count | 25 | **25** (TeX log, pdftotext, pdfinfo) |
| PDF reproducibility | byte-identical | **Two fresh builds `cmp`-identical to `paper/main.pdf`, and to each other**. My own separate rebuild is also identical: SHA-256 `95ab1d74adcc5421c55118aeed0f326c43015f8b83bad040e5708a107cc86177` |
| Stray `.replay.*` / `.work` / `__pycache__` | none | **none**, in the replay root and in all 11 mutant roots, after both passing and failing runs |
| Rung 7 overclaim | zero | **zero** (U01 scan of STATUS, HANDOFF, AUDIT, main.tex and milestone; the only regex hit is the *negated* "None of these results settles the full convergence problem") |

## 5. Adversarial harness tests (unblinded/u02_mutants.py, u03_rebuild_and_gaps.py)

Every mutant was run on a fresh copy under `unblinded/mutants/`; none touched the target.

| Mutant | Mutation | Required | Result |
|---|---|---|---|
| m00 | none (control) | pass | **pass** |
| m01 | STATUS.md "Rung 7 remains OPEN" → "CLOSED" | fail | **fail** (shasum) |
| m02 | sibling CONTRACT.md tampered | fail | **fail** (INPUTS) |
| m03 | sibling input deleted | fail; and pass without the flag | **fail**; **pass** in standalone mode |
| m04 | exact.py chord-gap expectation off by 0.1% | fail | **fail** (ArithmeticError) |
| m05 | numerical.py control replaced by near-truth | fail | **fail** (ValueError) |
| m06 | main.tex ε^{-2/5} → ε^{-1/2}; then the same with PACKAGE and receipt **re-hashed** | fail ×2 | **fail ×2**: shasum first, then the build report/PDF hash `cmp` |
| m08 | overfull box injected; the build gate called directly | fail ×2 | **fail ×2** (Overfull/Underfull detected) |
| m09 | receipt `unfiled:false` | fail | **fail** |
| m10 | "Rung 7 … OPEN" removed from AUDIT.md (with and without receipt re-hash) | fail ×2 | **fail ×2** |
| m11 | contradictory wording "Rung 7 is CLOSED … OPEN questions…" (receipt re-hashed) | *probe* | **accepted** → **ES-4** |

Result: **14/14 required behaviours, plus one weakness demonstrated (ES-4).**

## 6. Blind vs unblinded diff

| Item | Blind (frozen 20:03:11Z) | After unblinding | Change |
|---|---|---|---|
| Verdicts | 17/17 HOLDS; 16–17 conditional on (8.5) | 17/17 HOLDS; 16–17 conditional on (8.5) | **none** |
| F / SG / LRG / FS / ES | 0 / 0 / 4 / 2 / 3 | 0 / 0 / 4 / 2 / **4** | +ES-4 (harness wording gate). It is only visible after unblinding, because verify/* was off-limits. |
| PDF reproducibility | Blind build ≠ shipped (first diff at byte 447417), attributed tentatively to missing SOURCE_DATE_EPOCH | **Resolved.** `reproduce.sh` sets `SOURCE_DATE_EPOCH=1797638400` (2026-12-19T00:00:00Z), `FORCE_SOURCE_DATE=1`, and `\pdftrailerid{}` in main.tex. The epoch-pinned rebuild is cmp-identical. The object-level comparison of the blind PDF vs the shipped one shows 68/68 objects identical after masking only `(D:20261219133914-06'00')` vs `(D:20261219000000Z)` and the dependent /Length and XRef offsets. | Blind concern withdrawn |
| Numeric constants | 7h/8, .81h, 9/8, 5/4, 3/2; δ^{1/7}; 7/8, 15/16; b^{2/3}, s^{1/2}h^{3/2}; πω³, ω⁴(b−a)/2, a_E=O(a); u^{-1/4}; (8/3, 4, 8/3) ⇒ D_b^{5/8}; three ε^{-2/5} constraints; d^{3/2}log(2/d) | AUDIT.md's focused-check table states **exactly** the same constants, row by row | **full agreement**; no discrepancy found |
| Equation numbers | Authoritative map from my blind .aux | STATUS, HANDOFF and AUDIT cite (4.1)–(4.5), (4.2), (5.6), (6.7), (7.9), (8.5), (8.8), (8.9), (9.1)–(9.6) | All references resolve correctly. All STATUS/HANDOFF `#page=` anchors (3, 4, 7, 8, 9, 10, 11, 14, 16, 17, 20, 23) match the compiled page map. |
| Scope claims | Theorem 3 margin → 0; Theorem 9 finite window, ε^{8/5} → 0, no divergence; Section 8 conditional | STATUS "Limit" column and milestone `scope_limits` say the same | consistent; **no overclaim** |
| FS-1, FS-2, LRG-1…4, ES-1…3 | flagged | not mentioned in STATUS, HANDOFF or AUDIT. AUDIT's (7.7)–(7.9) row has the correct form of FS-2. | remain open as listed |
| Coverage the author has that I lacked blind | — | velocity-vs-turn integral, startup commutation, symmetric resonance, independent Abel datum | overlaps B04/B05; no new concern |
| Coverage I have that the author lacks | B02 gap eigenvalues on real polytropes; B03 dynamic escape; B06 exponent saturation and sharpness; B07 5/8 attainment with negative controls; B08 κ=0 and cubic contact controls; harness mutation tests | — | adds independent support |

## 7. UTC timeline (full: `TIMELINE_UTC.md`)

| UTC (2026-12-19) | Event |
|---|---|
| 19:18:23Z | Audit start (target listed; no contents opened) |
| 19:18:28Z | START SHA-256, stat, tree stat and file list pinned |
| 19:19Z–19:39:01Z | Phase A: main.tex read in 8 chunks of about 250 lines, with notes after each |
| 19:39–19:40Z | Blind compile of a copy (3× pdflatex) → equation and result map |
| 19:41–20:01Z | B01–B08 blind scripts; failed script-bug runs preserved (§8) |
| ~20:02Z | `blind/BLIND_VERDICTS.md` written |
| **20:03:11Z** | **BLIND FREEZE**: 44 files hashed; `blind/` made read-only |
| 20:03:18Z | Phase B: STATUS, HANDOFF, milestone, PACKAGE, verify/* read |
| 20:04:06Z | `replay/` built (15 target files + 5 inputs, mirrored paths) |
| 20:04:15Z → 20:04:20Z | `sh verify/reproduce.sh --with-inputs` → exit 0 |
| 20:05Z | U01 independent hashlib, receipt, log sums and Rung 7 scan → ALL PASS |
| 20:05:38Z–20:06:34Z | U02 mutation tests (run1 not isolated for m10; final 14/14) |
| 20:07–20:08Z | U03 independent rebuild (cmp identical), blind-PDF attribution, ES-4 probe |
| 20:08:45Z | END SHA-256, stat, tree stat and file list pinned: **all identical to START** |
| ~20:10Z | This report written |

## 8. Start/end hash table (target, 15 files)

| File | START SHA-256 | END SHA-256 | Size (B) | mtime (local CST) | Match |
|---|---|---|---|---|---|
| HANDOFF.md | a35130af093b7ebde2df90dc60c1d2c85dbd0fa8843e0a87e5cc743aea7386b6 | a35130af093b7ebde2df90dc60c1d2c85dbd0fa8843e0a87e5cc743aea7386b6 | 7054 | 2026-12-19T13:10:56 | IDENTICAL |
| PACKAGE.sha256 | 91e64faff125e6700c8e815a791b7ebab612187ed5181167cf6f9bf0d740a08f | 91e64faff125e6700c8e815a791b7ebab612187ed5181167cf6f9bf0d740a08f | 1154 | 2026-12-19T13:12:50 | IDENTICAL |
| STATUS.md | cbef0f22a61333e3158303d4d8802c2d185e3c83c990b3953a1d835732addaf3 | cbef0f22a61333e3158303d4d8802c2d185e3c83c990b3953a1d835732addaf3 | 4974 | 2026-12-19T13:10:17 | IDENTICAL |
| milestone.json | f65ce13d603d42e4f2ee85c26cc76e58223c81f44054a087c5cc0e195c9b6508 | f65ce13d603d42e4f2ee85c26cc76e58223c81f44054a087c5cc0e195c9b6508 | 5800 | 2026-12-19T13:12:50 | IDENTICAL |
| paper/main.pdf | 95ab1d74adcc5421c55118aeed0f326c43015f8b83bad040e5708a107cc86177 | 95ab1d74adcc5421c55118aeed0f326c43015f8b83bad040e5708a107cc86177 | 453290 | 2026-12-19T13:09:05 | IDENTICAL |
| paper/main.tex | d86052192430bd3d33794bb5388ecb5e0301db7f59a875640577ee9db7508aae | d86052192430bd3d33794bb5388ecb5e0301db7f59a875640577ee9db7508aae | 91856 | 2026-12-19T13:09:02 | IDENTICAL |
| verify/AUDIT.md | 9dfc268263482a73221f22f323ec6f9c7fdfa96be607d6602614ad90b02bee88 | 9dfc268263482a73221f22f323ec6f9c7fdfa96be607d6602614ad90b02bee88 | 8329 | 2026-12-19T13:11:43 | IDENTICAL |
| verify/INPUTS.sha256 | d7b2de0affa51d3ed34264adcad47008ab7405613654814a926232577e040c41 | d7b2de0affa51d3ed34264adcad47008ab7405613654814a926232577e040c41 | 538 | 2026-12-19T12:41:04 | IDENTICAL |
| verify/build.log | da71c889f7f7084a845a05663bcb7d00368344e39d580afb2cb659b1f31083e4 | da71c889f7f7084a845a05663bcb7d00368344e39d580afb2cb659b1f31083e4 | 297 | 2026-12-19T13:09:04 | IDENTICAL |
| verify/check.py | 73b26552deb9bd2c47ffc4220d0e3065488edcedc79fa0f9fd656d55891cbd64 | 73b26552deb9bd2c47ffc4220d0e3065488edcedc79fa0f9fd656d55891cbd64 | 5065 | 2026-12-19T13:09:02 | IDENTICAL |
| verify/exact.log | 5fca0a3d6c46df374e2edcf195bd9a89f746594ade6cd50e8b95dc73b93c1167 | 5fca0a3d6c46df374e2edcf195bd9a89f746594ade6cd50e8b95dc73b93c1167 | 760 | 2026-12-19T13:09:04 | IDENTICAL |
| verify/exact.py | 9c1515377e308aa844663774c2b5a0935a005d3eb72bb6c9ad066fba00eca1df | 9c1515377e308aa844663774c2b5a0935a005d3eb72bb6c9ad066fba00eca1df | 5551 | 2026-12-19T13:06:29 | IDENTICAL |
| verify/numerical.log | 0dee07f9697f53420a10c58d30c5f79f3dbdd9a315be64a6358751bcdbd363e3 | 0dee07f9697f53420a10c58d30c5f79f3dbdd9a315be64a6358751bcdbd363e3 | 743 | 2026-12-19T13:09:05 | IDENTICAL |
| verify/numerical.py | a0fddfbfe38bd197b345dc9c99803171c822b0a5009cd57bf6efc6f4b31622da | a0fddfbfe38bd197b345dc9c99803171c822b0a5009cd57bf6efc6f4b31622da | 6975 | 2026-12-19T13:07:26 | IDENTICAL |
| verify/reproduce.sh | d723fdfb62e9c5d35976bb5ca7e359588eaa70237de26b894a2a28e238c04471 | d723fdfb62e9c5d35976bb5ca7e359588eaa70237de26b894a2a28e238c04471 | 2107 | 2026-12-19T13:12:50 | IDENTICAL |

`cmp` of START vs END: `*_SHA256.txt`, `*_STAT.txt`, `*_TREE_STAT.txt` (which includes the directory entries `.`, `paper` and `verify`, with their mtimes) and `*_FILELIST.txt` are **all byte-identical**. **The target is 100% unchanged.**
The 5 sibling inputs re-verified OK at END. All their mtimes (2026-12-17T16:23 to 2026-12-19T12:41 CST) precede the audit start (13:18 CST = 19:18Z).

## 9. Disclosures (honest limits of this audit)

1. **Script-bug reruns.** Each of the following failed at least once before its final passing run:
   - Blind: b01 ×1, b02 ×2, b03 ×3, b04 ×1, b05 ×2, b06 ×2, b07 ×4, b08 ×1.
   - Unblinded: u02 ×1, u03 ×2.

   Every failure was a defect in *my* script: tolerances, a placeholder control, dyadic aliasing, under-powered controls, a regex too broad, zlib slicing, a non-isolated mutant. None was a defect in the paper or the package. All failing logs are kept as `*.runN_<cause>.log`, and are itemized in `blind/BLIND_VERDICTS.md` and §7.
2. **What the scripts prove.** Numerical checks are evidence, not proofs. B02–B08 test the paper's inequalities on concrete polytropes, Plummer and harmonic potentials and toy rearrangements. The analytic verdicts rest on my hand re-derivations (`blind/BLIND_NOTES.md`). The LRG items mark exactly where those re-derivations were at sketch level.
3. **Timestamp corrections.**
   - The chunk headers in BLIND_NOTES were first written with guessed times and later clock-corrected to 19:19Z–19:39Z.
   - The header of BLIND_VERDICTS.md says "~20:05Z", but its mtime is 20:03:04Z, before the 20:03:11Z freeze. The frozen file was left unedited, and TIMELINE records the true time.
4. **`/tmp`.** Every command I ran set `TMPDIR` inside the audit dir, used no here-docs and wrote only inside AUD. I cannot certify the internals of the agent's Bash tool wrapper (the harness itself may stage files in a system temp location), or of pdfTeX/kpathsea beyond the variables set. `AUD/tmp` was used and is empty at the end.
5. **Concurrent activity.** During the audit other processes created or modified *other* sibling directories in `recurrence/` (e.g. `frontier_c_pure_star_launch_to_relaxation` at 14:03:42 CST, `frontier_c_fgr_gamma_positive_v6`, `alltime_rigidity_sub_beta3_v3`). This audit never wrote to them. The parent `recurrence/` directory mtime changed because of them, not because of this audit. The target and the 5 pinned inputs are verified unchanged.
6. **Housekeeping inside AUD.**
   - `blind/` was made read-only after the freeze.
   - The first `unblinded/mutants/` tree was deleted and regenerated for the final U02 run; its summary log is kept.
   - One empty helper dir, `tmp/u03texvar`, was removed.
   - `blind/build/` (the blind compile) stays in the frozen set.
7. **No git commands, no registry or handoff edits, no memory writes, nothing published or sent.**

## 10. Artifact index (all inside the audit dir)

- `hashes/`: START_* and END_* (SHA-256, stat, tree stat, file list), END_INPUTS_*, BLIND_FREEZE_SHA256.txt (+ .sha256).
- `blind/`, frozen and read-only:
  - BLIND_NOTES.md;
  - BLIND_VERDICTS.md;
  - scripts/b01–b08 and chk.py;
  - logs/ (final runs and preserved failed runs);
  - build/ (blind compile).
- `replay/recurrence/…`: isolated replay tree.
- `unblinded/`: replay_reproduce.log; u01 independent re-verification; u02 mutation tests (with mutants/); u03 rebuild and gaps (with rebuild/).
- `TIMELINE_UTC.md`, and this file `REVIEW_FRONTIER_C_SHOT10A.md`.
