# Strict blind hostile cross-model audit: nonradial domain-coverage verifier

**Target:** `recurrence/independent_arb_verifier_l_ge_1_coverage/` (27 files, read-only throughout)
**Auditor:** Claude Opus 5.5 (cross-model; the target was produced by Codex) · **Date:** 2026-12-19 · **Audit dir:** `recurrence/independent_audit_arb_l_ge_1_coverage_20261219/`

## Verdict

**PASS. No Fatal, Substantial-Gap or Formula/Sign finding.** Closed coverage of the occupied orbit domain {0 ≤ a ≤ C, a ≤ b ≤ R, W[X,B] ≤ 0} was confirmed by the auditor's own methods for all 10 nonradial configurations × 2 stars × 2 export precisions (40/40). The confirmation includes the h = 0 boundary, the (0,R) radial corner and the (C,C) J_max corner. Every required positive-frequency set for ℓ = 1, ℓ = 2 and ℓ ≥ 3 is covered with zero slab gaps, zero missing endpoints and exact joins to the theorem tails. All 11 planted defects are real holes and are genuinely caught. All 9 of the auditor's own mutations were rejected. The Release 35 count erratum (+260,000) is confirmed exactly. The isolated serial replay passed every stage, including a byte-identical 4-page PDF. The target was byte- and stat-identical from START to END.

| Severity | Blind (Phase A, frozen 20:56:12Z) | Final (after replay) |
|---|---:|---:|
| **F** Fatal | 0 | 0 |
| **SG** Substantial Gap | 0 | 0 |
| **LRG** Locally Repairable Gap | 2 | 2 |
| **FS** Formula/Sign Slip | 0 | 0 |
| **ES** Exposition/Scope | 6 | 6 |

The replay produced no new finding and changed no blind finding. The blind record `PHASE_A_FINDINGS.md` is hash-frozen in `hashes/BLIND_FREEZE_SHA256.txt` (file SHA-256 `6628d644…3f4664`, 70 entries, re-verified 0 non-OK after replay).

## 1. Config-by-config coverage verdict

Sides are in units of 1/4096; NT and PN are the turn and polar panel counts. Stops are counted per precision as (h < 0, R). "Per-strip pin" names the archived per-strip population that fixes each row. Configurations D, E, I and J are archived directly. The other six are fixed by the auditor's layout identities on the certificate: A = J; B = F = A[2r]; C = G = H = D = E = I = ⌈A[2r]/2⌉. These hold because the source stop depends only on the lower corner (§3.1). This is an addition to the package's own aggregate-only evidence for those six, not a replacement for it.

| ID | CAP calculation | Sides | NT, PN | k=3/2 strips / boxes | k=2 strips / boxes | Stops k=3/2; k=2 | Package archive evidence | Per-strip pin | 160 bit | 224 bit |
|---|---|---|---|---|---|---|---|---|---|---|
| A | Dipole first static, kinetic | 32×32 | 512, 32 | 468 / 221,827 | 625 / 401,878 | 453,15; 613,12 | totals (D `low`, `kinetic`) + R35 header | = J rows | PASS | PASS |
| B | Dipole signed moment | 64×32 | 512, 32 | 234 / 111,135 | 313 / 201,242 | 226,8; 307,6 | total repeated at all 12 / 11 mixed bands + R35 | = A[2r] | PASS | PASS |
| C | Dipole second static, far | 64×64 | 512, 32 | 234 / 55,634 | 313 / 100,695 | 226,8; 307,6 | totals (D `centre`, `far`) + R35 | = D rows | PASS | PASS |
| D | Dipole tail | 64×64 | 128, 32 | 234 / 55,634 | 313 / 100,695 | 226,8; 307,6 | **per strip** (D `inf`) + R35 | direct | PASS | PASS |
| E | Quadrupole tail, cone | 64×64 | 128, 32 | 234 / 55,634 | 313 / 100,695 | 226,8; 307,6 | **per strip** (Q `inf`) + R35 | direct | PASS | PASS |
| F | Quadrupole ordinary | 64×32 | 256, 32 | 234 / 111,135 | 313 / 201,242 | 226,8; 307,6 | totals + 468 / 625 diagonal panels (Q `low`, `kin`) + R35 | = A[2r] | PASS | PASS |
| G | Quadrupole far | 64×64 | 256, 32 | 234 / 55,634 | 313 / 100,695 | 226,8; 307,6 | totals (Q `far`) + R35 | = D rows | PASS | PASS |
| H | Quadrupole slow | 64×64 | 256, 128 | 234 / 55,634 | 313 / 100,695 | 226,8; 307,6 | totals (Q `slow`) + R35 | = D rows | PASS | PASS |
| I | Large-degree constants | 64×64 | 128, 64 | 234 / 55,634 | 313 / 100,695 | 226,8; 307,6 | **per strip** (Q `degree`) + R35 | direct | PASS | PASS |
| J | All degrees from three | 32×32 | 256, 256 | 468 / 221,827 | 625 / 401,878 | 453,15; 613,12 | **per strip** (H `radial`) + R35 | direct | PASS | PASS |
| Σ | | | | 2,808 / 999,728 | 3,754 / 1,810,410 | 2,714,94; 3,682,72 | | | | |

The two precisions together give 13,124 strips and 5,620,276 configured boxes. "PASS" in every cell above combines four auditor results:

- The package's C verifier ran PASS in the isolated replay.
- The auditor's independent recheck `scripts/indep_strips.py` passed. It uses mpmath `odefun` at 40 digits, a method different from the Arb tube integrator, and takes config sides from the Release 35 headers rather than `spec.c`. It confirms that:
  - every retained lower corner has h > 0;
  - every `h<0` stop has h < 0 and every `R` stop lies beyond R;
  - the minimum knot margin is 1.8×10⁻⁷, against the package guard 2⁻⁴⁵ = 2.8×10⁻¹⁴;
  - every strip's b-reach exceeds the **continuous** h = 0 boundary b*(a₀), with minimum margin 1.22×10⁻⁶;
  - the (0,R) and (C,C) boxes are present in all 40 groups;
  - the 160-bit and 224-bit rows are identical.
- 24,040 / 24,040 sample point-configuration pairs were covered. The samples were (0,R), (C,C), and points on the exact h = 0 curve, on the diagonal and in the interior at 400 random a per star.
- The independent profile gives C = 3.649586936354988774 and R = 6.896848619376960375 for k = 3/2, and C = 4.878460469911270297 and R = 9.535805344244850444 for k = 2. All four lie inside the report's certified intervals, with floor(128C), floor(128R) = 467, 882 and 624, 1220.

**Domain requirements:** uncovered regions **0**, uncovered endpoints **0**, J_max (C,C) corners missing **0/40**, radial (0,R) corners missing **0/40**, strip seams in a **0**.

## 2. Frequency coverage verdict

The auditor read the raw final ledgers directly and formed the closed unions with exact `fractions.Fraction` (`scripts/indep_spectra.py`), independently of `spectra.c`. The 160-bit and 224-bit ledger endpoints are identical.

| Degree | Star | Finite cover (raw ledger) | Joins checked | Gaps / overlaps | Tail (TeX) | Verdict |
|---|---|---|---|---|---|---|
| ℓ=1 | 3/2 | 947 cells on [0,24]: mixed 12, static I 163, static II 144, kinetic 368, far 260 | 250/2048, 288/1024, 9/16, 2, 24 | 0 / 0 | [24,∞) "Fix ω≥24" | PASS |
| ℓ=1 | 2 | 921 cells: 11 + 78 + 204 + 368 + 260 | 180/2048, 168/1024, 9/16, 2, 24 | 0 / 0 | [24,∞) | PASS |
| ℓ=2 | both | 2,596 cells on [0,64]: slow 1,536, trace 480, kinetic 224, far 356 | 3/16, 9/8, 2, 64 | 0 / 0 | [64,∞) "Periodic integral" | PASS |
| ℓ=3 | both | 192 bands [0,3/4] | 3/4 | 0 / 0 | [3/4,∞) | PASS |
| ℓ=4..10 | both | 32 bands [0,2] each | 2 | 0 / 0 | [2,∞) | PASS |
| ℓ≥11 | both | uniform (0,∞) | — | — | — | PASS |
| ℓ≥3 cone / ℓ≥2¹⁹ | both | (0,6/5]·ℓ ∪ (6/5,54]·ℓ ∪ [54,∞)·ℓ | 6/5, 54 | 0 | — | PASS (redundant for coverage, see ES-3) |

The radial joins for ℓ = 3..10 were checked in full. There are 883 and 1,221 groups of four cells of width 1/512, giving 892,096 radial intervals and 1,784,192 endpoint inequalities per precision. All pass under both the FLINT `fmpz` test (`high.c:34-53`) and H's own Python test. The two tests are algebraically identical by line-by-line reading (`high.c:34-53, 108-117` vs `H/verify/check_sums.py:69-92`). The degree partition 1 | 2 | 3..10 | ≥ 11 covers every ℓ ≥ 1. Degree ℓ = 0 is radial and outside this package's scope.

## 3. Phase A: independent verification

### 3.1 Native C verifier, line by line
- **Domain from the hypotheses.** `spec.c:29-43` lexically pins p = k+3/2, the profile equation, the first zero, E < 0, h = −E, λ = L², W(s) = −2s y(√s), H = W'' = (A+ρ)/2, the turning rectangle 0 < a < b < R, W'(C²) = 0 and h = −W[X,B]/2, in all three manuscripts.
- **Stop predicate.** In the pinned `geometry.h`, `h=-interp(bot.m,top.m)*.5` with `interp(a,b)={a.l,b.h}` gives h.h = hi(−bot.m.l/2). The stop therefore depends only on `Ends bot(i,j)`. Since `slope` gives `bot.m.l = max(lo(secant), W'ᵢ.lo)` and W'ᵢ < 0, the box is rejected exactly when `W_j.lo − W_i.hi > 0`. This is `keep()` at `orbits.c:48-54`, with a ±2⁻⁴⁵ guard. The lines involved are D `geometry.h:80-85, 161, 167-172`; the Q/H copies differ only outside these lines (diff recorded). Release 35's `geom_dump.cpp:16-18, 71-77` ran the **unmodified** package `geometry.h` with this loop for all 10 configs, and its totals equal the reconstruction.
- **Union test.** `row_union` (`orbits.c:89-108`) forces the a-span exactly: z.a = x and z.A = min(X, z.B). It requires a gapless chain of b intervals starting at the diagonal; the auditor checked that the gap test does not depend on box order. The suffix is certified empty at a knot by the **independent Arb** `occupied()`, and the last retained corner must be Arb-occupied. Monotonicity of W[X,B] in both nodes then excludes the whole suffix, including the h = 0 boundary.
- **Frequency union.** `spectrum()` (`main.c:59-71`) tracks endpoint inclusion, so a single lost point is rejected. Only an open origin at 0 is permitted, which matches ω > 0.
- **Arithmetic and threading.** The auditor's fresh build has 78 undefined symbols, byte-identical to `results/imports.txt`. No libm symbol appears; the regex covered sin, cos, tan, exp, log, pow, sqrt, floor, ceil, fabs, round, fmod, atan, hypot, fma and others, with f/l variants. The binary links only libflint and libSystem, and the sources include no `math.h`. `flint_set_num_threads(1)` and `check(flint_get_num_threads()==1)` sit at `main.c:87-88`.
- **Profile mathematics.** The auditor re-derived:
  - the contraction constants: displacement ≤ (5/4)^3.5/24 < (5/4)⁴/24 and Lipschitz ≤ 4(5/4)³/24 < 1;
  - the Cauchy tail (5/4)Σ_{j≥33}(2j+1)16^{−j} ≈ 2^{−125.6} < 2^{−123};
  - the Miller recurrence for y^p, the Taylor jet for z'' = −r y^p, the tube bound v₀ − h(r+h)y₀^p ≤ v ≤ v₀ (y decreasing and positive), and the degree-24/23 Lagrange remainders from the degree-25 tube coefficient;
  - the two affine brackets for R.

### 3.2 Planted defects (11/11 genuine, none tautological)
Every plant ends in `gap()`, the only `exit(1)` path (`main.c:52-55`), before any count check. `scripts/plant_witness.py` exhibits, for each orbit plant, a point inside the removed region that the independent profile places inside the occupied domain and that no remaining box covers.

| # | Mutation | Real hole: auditor witness | Caught as |
|---|---|---|---|
| 1 | interior box deleted (strip 20, box 12) | (0.1602, 0.2539), h = 0.985 | orbit-gap |
| 2 | axis box deleted (strip 0, box 100) | (0.0039, 0.7852), h = 0.906 | orbit-gap |
| 3 | J_max box deleted | (3.64922, 3.64938), h = 2.9×10⁻⁵, next to (C,C) | J-max |
| 4 | b edge shrunk by 10⁻¹² | point in the open slit, h = 0.985 | orbit-gap |
| 5 | first Q far slab omitted | exact gap [2, 258/128] | frequency-gap |
| 6 | kinetic cell shifted by −10⁻¹⁵, length preserved | exact gap (145/256 − 10⁻¹⁵, 145/256) | frequency-gap |
| 7 | radial-maximum box deleted | (0, 6.8945), h = 9.8×10⁻⁵, next to (0,R) | radial-corner |
| 8 | only ω = 24 lost | the single point 24 | missing-point |
| 9 | duplicate box replaces box 12, count preserved | same as #1; a count check cannot catch it | orbit-gap |
| 10 | ℓ = 3 tail dropped | (3/4, ∞) for ℓ = 3 | missing-tail |
| 11 | cone start moved by 10⁻¹⁵ | (54, 54+10⁻¹⁵) | frequency-gap |

### 3.3 The auditor's own mutations
These ran on a throwaway copy, placed away from the package's `alter()` hooks and at k = 2 and/or 224 bits in other configurations. A baseline control came first: the unmodified copy reproduced `coverage.log` and `strips.tsv` byte-for-byte.

| ID | Mutation | Real hole | Exit | Rejection |
|---|---|---|---|---|
| M1 | config H, k=2/224: early stop, last occupied box lost (strip 200) | yes | 1 | orbit-suffix |
| M2a | config C, k=2/224: strip [100,102]/128 skipped | yes | 1 | strip-gap |
| M2b | config B, k=2/224: terminal strip containing C skipped | yes | **2** | `check` "last strip" (LRG-2) |
| M4 | Q trace cell 1636 loses 10⁻¹⁵, k=2/224 | yes | 1 | frequency-gap |
| M5 | H ℓ=7 band [10/16, 11/16] dropped, k=2/224 | yes | 1 | frequency-gap |
| M6 | 224/200 table knot collapsed (W.hi := W.lo) | input corruption | 2 | Arb enclosure check |
| M8 | D theorem tail 24 → 25 in TeX copy | join broken | 2 | "D joins" |
| M9 | raw Q ledger row 1636 deleted (k=2/224) | yes, a real ledger hole | 2 | "Q ledger" |
| P1 | probe: terminal box shortened 1 tick **beyond** b*(a), not a hole | no | 1 | orbit-suffix; the detector is conservative |

### 3.4 Release 35 scan-total discrepancy: confirmed
`scripts/r35_tally.py` parsed all 20 `scan/*.scan.txt` headers. They agree line-for-line with the 20 `scan_run.log` lines.

| | k = 3/2 | k = 2 | Total |
|---|---:|---:|---:|
| Sum of scan headers | **999,728** | **1,810,410** | **2,810,138** |
| Printed in `VERIFICATION_REPORT.md:241` / `:337` | 1,259,728 | 1,810,410 | 3,070,138 |
| Excess | **+260,000** | 0 | **+260,000** |

The printed total is consistent with the erroneous per-star figure, so this is a single slip in the k = 3/2 count. The AUDIT.md attempted-call alternative was reproduced: 999,728 + 2,714 = 1,002,442, 1,810,410 + 3,682 = 1,814,092, total 2,816,534. As AUDIT.md says, it cannot explain the printed figure. `geom_dump.cpp:76-77` counts only retained boxes. AUDIT.md item 5 was also confirmed: R35's blind estimate (`out/p2/tiling_k15.txt:10`, `tiling_k2.txt:10`) of 165 + 10 equals the actual 163 + 12, and 80 + 9 equals 78 + 11, the difference being the two suppressed overlapping static cells.

### 3.5 LEMMA_TO_CODE_MAP.md verification
- `scripts/map_check.py` found **173/173** anchors in range across R, D, Q, H, O and V. Of 184 backticked code identifiers, 180 lie inside their row's ranges. Two hits are artefacts of the checker splitting `profile_arb.py`. The other two are sub-range anchors verified by hand: `consume` is defined at `D/total.py:10`, and 64-92 is its mixed-band body; `verify` is defined at `D/check_sums.py:14`, and 39-63 lies inside it.
- All **9** numbered results (R thm, lem, prop; D thm, prop; Q thm, cor; H thm, lem) are anchored at their exact `\begin{…}` lines. `check.py` confirms this again in the replay.
- Manual spot checks against the read-only sources:
  - D `geometry.h:167-174` and Q/H `:169-176` (lower and clipped upper corner);
  - every V anchor: `spec.c:29-132, 133-203`; `profile.c:8-103, 111-190`; `orbits.c:68-108, 110-173`; `spectra.c:14-76, 77-139, 140-199`; `main.c:47-71, 73-111`; `high.c:9-54, 55-131`;
  - `H/check_sums.py:13-48, 51-125`; O `geom_dump.cpp:15-124`; `VERIFICATION_REPORT.md:327-337`.
  - The integer formula in the map (P, Q, t = d s_k, P(Q − t − k d Δs) > t², 1000 s_N > −999 S(ℓ+1), uniform 999 S and 999·132 S) matches both implementations.
- Nits (ES-6): `D/main.tex:134` starts at `\end{equation}`; `D/main.tex:195` starts at a blank line; `V/src/orbits.c:10-66` stops one line before `occupied`'s closing brace at line 67.

### 3.6 Disclosure of the six reconstructed configurations: honest and accurate
- STATUS.md:13: "Six configurations archive aggregate counts only. Their exact row geometry is reconstructed from the pinned loops and tables. No historical execution trace can be recovered from totals alone."
- COVERAGE_REPORT.md:29 and :74 (both present in the PDF text) and AUDIT.md:16 name D, E, I and J as per-strip and A, B, C, F, G and H as totals only.
- The six named are exactly those without per-strip archives in `spectra.c`/`high.c`. The disclosure is, if anything, conservative (ES-1).
- The missing per-run dipole 224-bit digest is disclosed at AUDIT.md:15.

### 3.7 Input pinning
All 151 upstream files that the auditor derived, from reading the code, as opened by the C verifier, `tables.py`, `check.py` and `reproduce.sh` are pinned in `INPUTS.sha256`. All 182 files in the log folders read by the four integer checks are pinned as well.

## 4. Findings

**LRG-1: self-fulfilling partition checks.** `orbits.c:122-130` `panels(n)` verifies only that n divides 65536, so none of its calls at `orbits.c:140-142` can fail. The sentence at COVERAGE_REPORT.md:72 ("turn and polar subdivisions join exactly, including the axes … 256 and 512 energy bins in I and J span [0,1]") is **true by auditor source reading**, but the C code does not establish it:
- `knots()` pins I(0) and I(1) at D `geometry.h:141` and Q/H `:143`;
- Q `degree.cpp:3,23` uses 256 closed bins;
- H `mesh.h:3,30` uses 512 floor-indexed bins clamped to [0,511].

`sources()` does not lexically guard `knots()`, `HN=512` or the `degree.cpp` bin loop; only the hashes and a TeX phrase (`spec.c:101`) bind them. *Repair:* add guards for those lines, or present the sentence as a source-reading statement. Out of coverage scope: H's binning is half-open while Q's is closed. Both partition [0,1], and a single point does not affect the integral bounds.

**LRG-2: terminal-strip hole is not routed to the gap detector.** The J_max test (`orbits.c:98`) runs only inside a strip with i + da > circle. If that strip is absent (M2b), the result is `check(edge>p->circle*STEP …)` at `orbits.c:165` with exit 2, not `gap()` with exit 1. The result is sound and fail-closed. Under the package's own control rule ("exit 1 from the actual gap detector", AUDIT.md:22), however, a plant of this class would fail the replay although it was detected. *Repair:* emit `gap("J-max", …)` there and add a matching plant.

**ES-1: disclosure is conservative.** The layout identities (§1) mean the per-strip archives of J and D/E/I pin all ten configurations under the source fact that only the lower corner matters. The package could add this argument.

**ES-2: "pure Arb" needs qualifying.** Arb balls cover the profile, the C/R cuts, knot enclosure and `occupied()`. The frequency seams use an exact int64 lattice (10⁻¹⁵), and the H test uses `fmpz`. `keep()` deliberately replays the source decision in binary64, guarded and cross-validated by Arb on both sides of every stop. The report's own wording is accurate; a description of the package as "pure Arb ball arithmetic" would be imprecise.

**ES-3: constructed seams.** The cone union (`spectra.c:194-196`) and the H band covers (`high.c:100`) are built from loop indices and TeX constants. Their content lies in the lexical binding (`degree.tex`, `main.tex`, `bands.cpp:93-100`). Plants 10 and 11 therefore test the detector, not the data. For ℓ ≥ 3 the H theorem alone covers every ω > 0, so the cone seam is redundant.

**ES-4: plant placement.** All 11 plants fire during the first pass (k = 3/2, 160 bits), and every orbit plant uses config A. The auditor's M1-M5 extend detection to k = 2 / 224 bits in configs B, C and H, the Q trace block and H ℓ = 7. One plant per star and precision is suggested.

**ES-5: hole taxonomy.** Defects in raw ledgers, tables or TeX joins (M6, M8, M9) are rejected as input errors with exit 2, by design. "Exit 1" applies only to plants made after extraction.

**ES-6: cosmetic.** `--with-inputs` is a no-op; the default path already checks inputs (AUDIT.md:7). Map anchor nits are listed in §3.5.

**Not reviewed** (also outside the package's stated scope, COVERAGE_REPORT.md:29 and :80): individual interval bounds, analytic response estimates, the justifications for inactive terms and tails, historical CAP execution traces, and the nonlinear damping problem.

## 5. Phase B: isolated replay

- **Tree.** The target and its five siblings (R, D, Q, H, Release 35) were copied with `cp -Rp` into `replay/` with relative paths preserved. Each copy's tree digest equals its source (`logs/replay_setup.log`).
- **Command.** `sh verify/reproduce.sh --with-inputs` was run in the foreground and serially.
- **Toolchain.** This matches AUDIT.md exactly: macOS 26.6.2 arm64, Apple clang 17.0.0, FLINT 3.6.0, Python 3.10.14, ReportLab 5.0.0, pypdf 6.14.2 and `xz -T1`. The run took real 7.79 s and user 7.09 s, consistent with a single thread.
- **Result.** rc = 0, with all nine PASS lines.

| Requirement | Result |
|---|---|
| `PACKAGE.sha256` | 26/26 OK, also re-run independently |
| `INPUTS.sha256` | 431/431 OK, also re-run independently |
| `check.py` (inventory, 173 ranges, 9 results, R35 headers, 6,396 sign stops) | PASS |
| fresh `nm -u` / `imports.py` | PASS, direct libm imports = 0 |
| clean run, `coverage.log` and `strips.tsv` cmp | PASS, 40 groups, 13,124 strips, 5,620,276 boxes |
| planted defects | **11/11** exit 1; `plants.log` cmp identical |
| integer checks | **4/4**: R (5,012 and 5,055 cells), D (947 and 921 plus infinite), Q (2,596 × 4), H (424 bands, ℓ ≥ 11, 374,392 and 517,704 radial intervals); `integers.log` cmp identical |
| `COVERAGE_REPORT.pdf` | **byte-identical** (cmp inside `reproduce.sh`, and again by the auditor: regenerated 13,587 bytes vs the ORIGINAL target PDF); 4 pages |
| "0 final TeX warnings" | **Not applicable.** The package has no TeX step; the PDF is made by ReportLab `verify/report.py`. Its equivalent guards (overfull cell, overfull page, 4-page text check) passed, and `python -W default` printed 0 warnings or stderr lines. Upstream manuscripts were not rebuilt. |
| leftovers | no `.replay.*`, `.work` or `__pycache__`; the replay package's tree digest after the run equals its digest at copy time (`5704a116…91fac`) |

## 6. UTC timeline (2026-12-19)

| Time | Event |
|---|---|
| 20:14:01 | audit start; audit dir created |
| 20:14:11 | START SHA-256 and stat pinned (27 files, plus directories) |
| 20:14–20:45 | Phase A reading: package sources and docs; upstream `geometry.h` ×3; R35 `geom_dump.cpp`, `scan_run.log`, `VERIFICATION_REPORT.md`; H `check_sums.py`; fresh build and `nm -u` |
| 20:46:43 / 20:47:31 | independent mpmath strip recheck: smoke run, then full run with 24,040 samples |
| 20:48:31 / 20:48:47 / 20:49:05 | exact-rational spectra; Release 35 tally; map anchor check |
| 20:50:40 – 20:52:03 | mutation tree; baseline byte-identical (20:51:09); auditor mutants M1–M9 and P1 |
| 20:52:49 / 20:53:08 / 20:54:36 | plant witnesses; PDF vs Markdown; input-pinning inventory |
| 20:56:05 | `PHASE_A_FINDINGS.md` written |
| **20:56:12** | **BLIND FREEZE** (`hashes/BLIND_FREEZE_SHA256.txt`), before any replay |
| 20:56:33 – 20:56:56 | replay tree copied and verified |
| 20:57:02 – 20:57:09 | `reproduce.sh --with-inputs`, rc = 0 |
| 20:57:25 | independent manifest re-check and PDF cmp |
| 20:57:54 | END SHA-256 and stat pinned; START = END |

## 7. START/END hash table (target)

| File (under `independent_arb_verifier_l_ge_1_coverage/`) | Bytes | mtime (local CST) | START SHA-256 | END |
|---|---:|---|---|---|
| `COVERAGE_REPORT.md` | 10988 | 2026-12-19T13:45:54 | `a6927c82d28153fe9b513d36d4a23fe3d2f09c5e885b7c26bf8919d92ac673e8` | identical |
| `COVERAGE_REPORT.pdf` | 13587 | 2026-12-19T13:45:55 | `3da0273a9b778d3f696b38afe7ae9d534249bf6d5c3a65bfcaffa215922f58f7` | identical |
| `LEMMA_TO_CODE_MAP.md` | 13644 | 2026-12-19T13:46:49 | `9380227087d4db11f75b687446718181a5932cfea9f97b14a5661f62f5fb1b4c` | identical |
| `PACKAGE.sha256` | 2157 | 2026-12-19T13:51:49 | `1773a1b467b0c07e0897dc00937fef003fe1407372b816efcc9a3e205d1ba014` | identical |
| `STATUS.md` | 1721 | 2026-12-19T13:49:06 | `e36783e04efa9451a3f1bbe838afd6a1e6afde0e8ea05c5706d2f543d911f3b8` | identical |
| `milestone.json` | 8326 | 2026-12-19T13:51:49 | `caef1cdbba58b4fbddf065ccdc27e7cbf943cc8c361770769aa0d3f161d007e9` | identical |
| `results/coverage.log` | 4655 | 2026-12-19T13:45:54 | `483a25a0d9a3f65c96af5bce6ef035f216f63eaf31eb5bd6cb1906b89b535415` | identical |
| `results/imports.txt` | 892 | 2026-12-19T13:45:54 | `0b157e16fe0d9d956d9691584c7efbb17ac6b3c93f49b3d0ea47cababa2a0449` | identical |
| `results/integers.log` | 9522 | 2026-12-19T13:40:00 | `31378c20608a2fea7cc7177afb29a0336487714a8bdd8cf6ecf2730e19ea6c2c` | identical |
| `results/plants.log` | 944 | 2026-12-19T13:45:54 | `bd0fa424c47cea6db35e61b1936c6dc5712579fd66e73ccb64c8a6f2cab9a24c` | identical |
| `results/strips.tsv` | 638458 | 2026-12-19T13:45:54 | `01642c3c3120ab823daa77732c60134dd5e1bb956688817f35b21ab5ccddc756` | identical |
| `results/tables.log` | 308 | 2026-12-19T13:39:57 | `d07ea0d1c02077e68aca0afd9abb149696b8335a866ab2250278543d8936fc42` | identical |
| `src/coverage.h` | 1805 | 2026-12-19T13:32:10 | `a08e9db63fa6b8865b3a796b906cf4dfaa617d21ca6f70b262c3dad49d2fbda0` | identical |
| `src/high.c` | 5302 | 2026-12-19T13:37:23 | `cd82abc153f012eef18e4c9206b800c1730ce9199f0bc253aa55f4924fec9c4f` | identical |
| `src/main.c` | 3581 | 2026-12-19T13:34:05 | `36a719d1b0e147c217cebd9ec7059e51576097a160e2c3580809b84ca9cf1bc8` | identical |
| `src/orbits.c` | 7416 | 2026-12-19T13:35:05 | `4f7954e07b1e3f9fd4507d8f722b5d7516a56f5f61d0fe9616423d1e29598923` | identical |
| `src/profile.c` | 7432 | 2026-12-19T13:30:30 | `d252a0f716a6e8e957aeeda350fa45b65801a1a52bcb0730a7d603c96c9986c8` | identical |
| `src/spec.c` | 10490 | 2026-12-19T13:40:52 | `e7be7c621431b61f7e295c2c6068a1b325d00be9e9d0778ac6cd7d4b5447f28a` | identical |
| `src/spectra.c` | 7970 | 2026-12-19T13:36:29 | `df5aa8eae3dc8caef73e46e6acfe99e7505ddc465be2dff725e54bd4a1ebd534` | identical |
| `verify/AUDIT.md` | 6672 | 2026-12-19T13:51:49 | `7fc4c00a8be045164929faf82eacc5e7aa3030f52d96c6242cbe4afd8e7f034c` | identical |
| `verify/INPUTS.sha256` | 53551 | 2026-12-19T13:45:54 | `f57d73ec6913289d973e2c39e6f2431e1b6f9a9fdaf84ec886fd1f0e7ec04ea5` | identical |
| `verify/check.py` | 4033 | 2026-12-19T13:51:41 | `beb6819c88110eaf2d0051d38315e8287c50fb3399e0adc3328758ff676f620f` | identical |
| `verify/imports.py` | 869 | 2026-12-19T13:39:57 | `2790b002527edfcd26c7336d90f16c58793ce1b365a8c05f16ce240c2298a545` | identical |
| `verify/report.py` | 3805 | 2026-12-19T13:45:54 | `a065bc1d41d061e882cdf07a12e3fa29037f2b97b4fc0a70355398b2cb60e168` | identical |
| `verify/reproduce.sh` | 2660 | 2026-12-19T13:49:06 | `8a9d5b4281248567dc3d4b4a93a346930755faf0f44f17d0094658f48395b87b` | identical |
| `verify/table-bytes.txt` | 1708 | 2026-12-19T13:39:57 | `5b6bbc2c0154ec19bed6a9bea1312c4420df4e16dccfb53cf55af4a3a3513761` | identical |
| `verify/tables.py` | 1490 | 2026-12-19T13:39:57 | `35ec422096eccab2410694d5b8c199d3a2dc727e6fd6ab8d0be68ac230a5160a` | identical |

**27/27 identical.** The START and END file lists, SHA-256 values, stat records (size, mtime, mode) and directory stats are byte-identical (`hashes/START_*.txt` vs `hashes/END_*.txt`). No file or directory in the target or any of the five siblings has an mtime or ctime newer than the audit-start marker (`hashes/END_newer_than_start.txt` is empty). The sibling tree digests are unchanged between the replay copy (20:56) and END (20:57:54), and the original target's `INPUTS.sha256` and `PACKAGE.sha256` verify 431/431 and 26/26 at END.

## 8. Protocol compliance
- **Git:** zero git commands were run. No registry, handoff or milestone file was updated; the CLAUDE.md handoff instruction was overridden as directed.
- **No /tmp:** `TMPDIR` pointed into the audit dir's `tmp/` for every command. The replay's own scratch directory lived in the replay copy and was removed by its trap. No shell here-docs were used; scripts were written with the Write tool; all runs were foreground with redirected logs.
- **Read-only inputs:** the target and siblings were only read; see §7.
- **Throwaway data removed:** the mutation input copies and binaries (about 345 MB) were deleted after the freeze. `mutants/src_mut` and `mutants/logs` are kept because they are frozen.
- **Retained replay:** `replay/` (661 MB) is kept for inspection and can be deleted safely.
- **Audit outputs:** `REVIEW_ARB_L_GE_1_COVERAGE.md`, `PHASE_A_FINDINGS.md`, `hashes/` (START, END, BLIND_FREEZE), `scripts/` (16), `logs/`, `build/nm_u.txt`, `mutants/{src_mut,logs}` and `replay/`.
