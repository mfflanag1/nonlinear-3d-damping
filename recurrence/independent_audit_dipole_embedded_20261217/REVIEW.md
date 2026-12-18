# Independent blind cross-model referee audit: complete l=1 dipole embedded-eigenvalue exclusion (k=3/2, k=2)

**Object:** `recurrence/dipole_embedded_exclusion/`, specifically Theorem 1.1 of `paper/main.tex` (computer-assisted dipole exclusion) and the verifier in `verify/`.
**Date:** 17 December 2026 (UTC timestamps below).
**Referee:** Claude Opus 5.5 (`claude-opus-5-5`), acting as an independent cross-model hostile referee. I did not write any part of the package.
**Isolation:** I wrote only inside `recurrence/independent_audit_dipole_embedded_20261217/`, which holds this report and `scratch/`. I ran no git, GitHub, network or research-handoff registry commands and touched no registry. All replays, mutants and compiler variants ran on the copy in `scratch/snapshot/` or on copies in `scratch/mutants/`. The original package was never written. Its hashes are pinned at both ends of the audit (§1 and §9).

---

## 0. Bottom line

| Class | Count | Items |
|---|---:|---|
| Fatal (F) | 0 | none |
| Substantial gap (SG) | 0 | none |
| Locally repairable gap (LRG) | 1 | **LRG-1**: `far.cpp:80` uses `Geom::ratio` as an upper bound where it is not a rigorous enclosure. The repair is demonstrated and the reported bounds are unchanged. |
| Formula/sign slip (FS) | 0 | none in `main.tex` or in the ledger formulae |
| Exposition/scope (ES) | 11 | ES-1 … ES-11 in §5 |

**Verdict.** The mathematics of `main.tex` survives a blind re-derivation with no Fatal or Substantial gap. The finite ledger (947 + 921 = 1,868 closed cells covering (0, 24]) and the two half-line tails reproduce exactly:
- byte for byte, in a fresh replay;
- at both Arb precisions;
- under a second compiler;
- in a third, independently written exact-rational assembly.

One rigor gap was found in the C++ interval layer. In the far-zone (absorb) alternative, `far.cpp:80` uses a geometric factor evaluated at the lower-apocentre corner as if it were a supremum over the box. The flaw is invisible to every check in the package. With either of two sound repairs (§5, LRG-1), 22 of 260 frequency-integral zones per star move by at most +1.2e-3 or +4.6e-3, and every reported maximum and margin is unchanged.

Theorem 1.1 is supported as a computer-assisted result once LRG-1 is repaired in the package. The support is conditional on the trust base in §7, chiefly a single, un-duplicated C++ binary64 orbit-enclosure layer that I reviewed line by line but that no second implementation checks.

---

## 1. Integrity pin at the start (STEP 1)

Recorded 2026-12-17T22:33:15Z (`scratch/pin_start.log`, `scratch/pin_start_check.log`):

| File | Required SHA-256 | Observed |
|---|---|---|
| `PACKAGE.sha256` | `fe7338b3c19e13818795b5e5a4a17279add8f038d827a72dfa5582e8b500ba15` | identical |
| `paper/main.tex` | `13be9a4526f53c4bd28e7b28d777f4c8df01a7c8ebec806feaeb6600c4b3f94e` | identical |
| `paper/main.pdf` | `0b590683cf36ae5b9a1a2688d8ce25614662e91597fabc5cff53b504d1fe047a` | identical |

`shasum -a 256 -c PACKAGE.sha256` gave 128 OK and 0 failures. The only file present but not listed was `PACKAGE.sha256` itself, which the manifest excludes by design (`verify/AUDIT.md`). No other file was unlisted and no listed file was missing. The package was then copied with `cp -Rp` to `scratch/snapshot/`, and the copy re-verified (128 OK, same manifest hash).

---

## 2. Blind phase (STEP 2)

`scratch/blind_timeline.log` records the timeline:
- **22:33:30Z, start.** Only `paper/main.tex` was read. `bounds.tex`, STATUS, HANDOFF and `verify/` stayed unopened.
- **22:54:17Z, frozen.** The SHA-256 of all 25 blind artefacts was recorded. The directory was then made read-only (`chmod -R a-w`).
- **22:54:17Z, unblinded.**

At the end of the audit all 25 hashes re-verify unchanged (`scratch/post/blind_frozen.sha256`). All blind numerics are auditor-written float code: a Lane–Emden DOP853 solver, orbit quadrature, a static operator, a worst-cell scheme ideal, and sympy exact checks. None of it imports package code.

### 2(a) Linearization, centering, obstruction, mixed test
All of the following were re-derived and confirmed (`scratch/blind/BLIND_NOTES.md` §(a)):
- the (resp) normalization, with c = p/(2√2 B(k,3/2)) checked numerically through K0[r] = J(R), to 4.5e-5 and 1.5e-4;
- the identities f(t) = ν²f(r), K0t = t, Q_ωB_ω = −ω²r, and hence ψ(R) = 0 (centering);
- the algebra of the centered-compression obstruction near ω_c = √A(R), with window w1 < ω_c < w0/2 in both stars;
- the (tests) and (test) identities with shift 0.1, and the monotonicity of the rational factor;
- (iso), the Green representative (C_f/u², f(r)/√N_r), (wave), and the V-identity with its angular-momentum cancellation;
- (disp) with the arcsine bound, (smooth) and (C);
- the omitted-harmonic constants √(0.4·K0[e]) ≤ 0.217 / 0.153.

### 2(b) Static finite rank, kinetic, change of variable, tail
Confirmed:
- the HS and Collatz–Wielandt argument for the Gram matrix with (1−η) and the omitted region 16h0⁴/150;
- (split), (kin) with the cut at √12, and (co) with its log series;
- the counts 4w0, 5w0, 8w0, 17w0 and 27w0 against their thresholds;
- (cut) with z = 192;
- the periodic-integration lemma;
- the dipole refinement. This needs dΩ ≥ 16, which is unstated (ES-1).

### 2(c) Blind numerical checks (float, falsification only)
- **Profile constants.** All quoted inequalities hold. The tight ones: w1 = 0.0384616 > 0.03846 (margin 1.6e-6); 2nd eigenvalue of K0 on t⊥ 0.37520 / 0.39166 ≤ 0.4 (k=2 margin 0.0083); sup g*/g0 = 2.611 / 3.135 ≤ 3.2.
- **ε0, best rank-16.** The ideal is 0.025499 / 0.028181; the package's ε0 (the "certified achieved bound", CAP) is 0.02557 / 0.02827. CAP ≥ ideal.
- **Worst cells.** The pointwise scheme ideal is ≈ 0.710 (k=3/2, [252,254]/2048) and ≈ 0.721 (k=2, [242,244]/2048), against CAP 0.94230 / 0.96265.
  - After unblinding I re-ran k=2 with the trace step the code actually uses (384/4096): 0.7196–0.7205 with 58–59 rows (`scratch/post/worstcell384_k20.log`).
  - CAP ≥ ideal everywhere. The analytic slack is ≈ 0.24.
- **Tail at 24.** From the rounded table entries: 0.86910 / 0.96301, against CAP 0.86896 / 0.96289. The tail decreases monotonically on [24, 1e5].
- **Cell prediction.** The blind prediction of the ledger layout agrees with the actual one: 260 far, 368 kinetic, 163/78 low, 144/204 centre, 12/11 mixed.

**Blind verdict (frozen before unblinding):** no F or SG in `main.tex`; trust shifts to the implementation.

**Correction to my own blind tooling, found after unblinding.** My blind divided-difference quadrature, a 7×7 Duffy triangle rule, under-resolves H on long near-radial k=2 orbits. It underestimates the radial period by up to 0.45% near the surface:
- T(0, 9.53125) comes out 48.565, against 48.777 at order ≥ 14;
- the package's Arb radial-period routine gives 48.78 ± 0.009 (`scratch/post/ratio_probe/arb_vs_float_T.log`).

k=3/2 is unaffected at the tested points. None of the blind conclusions depends on this: their margins are ≥ 2%, and sup g*/g0 ≤ 3.2, the closest at about 2%, is enforced rigorously at runtime (`infinite.cpp:18`). The frozen blind files are left unchanged, as the protocol requires.

---

## 3. Unblinded line-by-line source audit (STEP 3)

| File | What I checked | Result |
|---|---|---|
| `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md` | Claims against ledgers, paper table and logs | All six table maxima, the 947/921 counts and the numerators reproduce (§4.3). The handoff's circular-anchor note is accurate (§4.5). |
| `geometry.h` | `hi`/`lo` widening; `I` arithmetic; `root`; `lookup` (Taylor with H enclosure); `Ends` divided-difference recurrences; `Point`; `Geom` box enclosures (h, L, U, q2, J, T, κ, dbT, dbK, rel, wmax, m0, area, V, W) | Sound under round-to-nearest. The `ratio` field is sound only when divided by b² (see LRG-1). |
| `orbital.h` | `polar`, the bracket from a proposal (`atan2`) verified on the sine table; `angles`; `prepare`; `Wave` (rate C1, shift, V-identity meet, shells hull, t⊥ bound with ‖t‖² < 0.576 / 0.488); `paircost`; `Cell` (psi, hot, edge, h^{-1/2} mean, Sec. 7 alternative) | Consistent with the paper. Libm appears only in proposals that are re-verified. |
| `basis.h`, `static.py`, `traces.cpp` | ε0 HS with 16h0⁴/150; trace rows only for strict whole-cell brackets with h > 0; circle row only for strictly bracketed A in (1/128, C); shell alignment `need(i%(RGRID/dr)==0)`; Gram with orthogonality-loss check, Collatz–Wielandt and (1−η) | Sound. The alignment guard is essential (ES-6). |
| `positive.cpp` | Terminal case; pole case per box; displacement cap; pair cost; b = 0 absorb branch (ratio = 1); β factors | Sound. |
| `moment.cpp` | Mixed test; λ0 split, exact for any proposed coefficient; circular anchors; negative side with √A_R; projection with first-shell term; endpoint coordinate | Sound. Both b-panels meeting b = a (DA = 2·DB) are anchors, and `need(!circle‖n>0)` enforces the n = 0 exclusion at runtime. |
| `middle.cpp` | (kin) per box, min(B1 + b1₊E, (D+b1)₊E); cut at 3.5; no-pole versus pole maximum per strip (valid because box bounds are uniform in a); b = 0 branch | Sound. |
| `far.cpp` | (co) zones, ε = 0.067/l², log series, first-part alternatives, terminal (surf) | **LRG-1 at line 80.** The rest is sound. |
| `infinite.cpp` | p_K/p_T < 0.45, g*/g0 < 3.2, κ < 1 and B·max(G1, G2) < 1/2 enforced by `need`; σ = 115/128, σ' = 141/128, 4σ = 3.59375; p̲ window ×1.125; variation of actual step heights | Sound. |
| `tables.py` | Arb → binary64 export, widened by 2^-50 relative and 2^-95 absolute; every containment re-checked in Arb | Sound. |
| `profile_arb.py` | Lane–Emden Taylor tube (a priori enclosure, then Lagrange remainder on the hull); R and C brackets | Sound. |
| `dipole_arb.py` | Sturm count with a step potential ≤ the true one; the exact cosh/cos propagation in Arb gives an exact count for the comparison operator; Riccati initial value; exterior condition | Rigorous. The k = 2 margin of 0.0083 is not an issue, because the comparison count is exact. |
| `period_arb.py`, `twist_arb.py`, `arb_pass.py` | Monotone rectangles (integrand monotone by convexity of y in s); concavity cover; w0 ∈ [0.21267 ± 5e-6], w1 = 0.0384615998 ± 4e-13 > 0.03846; K0[e], ‖t‖², A_R, √A(C) checks | Sound. |
| `total.py`, `check_sums.py` | Ledger formulae against `AUDIT.md`; choice and argmin; strict numerators; continuity | Consistent. `check_sums` is weaker than `total.py` on trace counts (ES-8). |
| `controls.py`, `dipole_control.py`, `reject.py`, `markers.py` | Exact toys; the 16 corruptions; marker enclosures | Correct (§4.6). Scope remark in ES-9. |

**Runtime safety under `-DNDEBUG`.** No proof decision uses `assert`:
- C++ uses `need`/`fail`, which call `abort()` unconditionally.
- Python uses `check`/`require`, which raise `ArithmeticError` and survive `-O`. A grep finds no `assert` in any `.py` file.
- `#error` blocks fast-math under both clang and gcc (§4.4).
- `static_assert` requires IEC 559 doubles.
- Every program checks `fegetround()==FE_TONEAREST` and tests `FE_INVALID|FE_OVERFLOW|FE_DIVBYZERO` per worker and at exit.

**Outward rounding.** For any round-to-nearest result x̃ of a single operation, `hi(x̃) = x̃ + |x̃|2^-51 + 2^-280` raises x̃ by at least one ulp net of its own rounding. It therefore dominates the exact value, and symmetrically for `lo`. The absolute term covers the subnormal range. Libm `atan2`, `sin` and `cos` appear only in proposals (the polar bracket guess and the Gram rotations), and both are re-verified: by the trig-table bracket and by the interval orthogonality loss (< 1e-5).

---

## 4. Computational attack (STEP 3)

### 4.1 Proof-mode replay on the snapshot
`cd scratch/snapshot && WORKERS=12 bash verify/reproduce.sh proof` ran from 2026-12-17T22:54:45Z with exit 0, 11:04 wall time and 6039 s CPU (`scratch/replay_proof.log`). The run directory is `scratch/snapshot/work/replay.yPIKgKrA/`. Toolchain: Apple clang 17.0.0, Python 3.10.14, python-flint 0.9.0, NumPy 2.2.6, SciPy 1.15.3. This matches the recorded host.
- `continuity … PASS` for both stars at 160 and 224 bits.
- **All 80 archived files** in `verify/logs/160` and `verify/logs/224` are byte-identical to the replay, including every component table, `cells*.tsv`, `tail*.txt`, `arb.log`, the basis logs, `controls.log` and `markers.log`.
- `integers.log` and `rejections.log` are byte-identical to the archive.

**Full-mode replay** (`WORKERS=12 bash verify/reproduce.sh full`): run 2026-12-17T23:32:29Z to 2026-12-18T00:02:05Z, exit 0, 29:36 wall under concurrent audit load (`scratch/replay_full.log`, run directory `snapshot/work/replay.ypkDXkCZ/`). Results:
- `PASS full`.
- Both diagnostic scan logs (`scan150.log`, `scan200.log`) are byte-identical to the archive.
- All 80 per-precision logs, `integers.log` and `rejections.log` are byte-identical again.
- `figure.py` regenerated `bounds.tex` identical to `paper/bounds.tex` (the `cmp` in `build_paper.sh`).
- pdflatex (TeX Live 2026) reached a "Clean final pass" with no warnings or overfull boxes.
- **The rebuilt PDF has SHA-256 `0b590683cf36ae5b9a1a2688d8ce25614662e91597fabc5cff53b504d1fe047a`, identical to the bundled `paper/main.pdf`.** The manuscript is therefore a reproducible build of `main.tex` (title "Dipole modes in two compact stars", 18 pages).

### 4.2 Agreement between 160 and 224 bits
`cells{150,200}.tsv` and `tail{150,200}.txt` agree byte for byte across precisions. The trust-relevant observation is that **every C++ component file is bitwise identical across the two precisions apart from the header's precision field**. This holds although the two binary tables differ in 30 (k=3/2) and 17 (k=2) of 229,389 interval pairs. The 2^-50 export widening absorbs the difference. The precision comparison therefore validates the Arb profile layer. It provides no independent evidence about the C++ enclosure layer, which is the same code fed effectively the same intervals (§7).

### 4.3 Third independent exact-rational summation
I wrote `scratch/third_sum.py` from the `AUDIT.md` ledger specification and `main.tex` alone. It does not import or copy `total.py` or `check_sums.py`. It uses `fractions.Fraction` throughout and proves log 4608 < 8.436 with a positive Taylor sum for exp. It re-checks:
- the headers and box counts;
- omitted harmonics ((nd·w0)² > ω²(1+1/β_min)) and kinetic pairs ((nk·w0)² > 12);
- the overlap rows before each switch;
- strict numerators floor(v·2^36)+1;
- the choice index (exact argmin, first);
- continuity of 0 → 49152/2048 with no gap or overlap;
- the finite margin < 0.99 and the tail < 0.98 (with z = 192, ω = 24).

Run on the archived `logs/160`, `logs/224` and both replay folders (`scratch/third_sum.log`):
- **0 mismatches** in left, right, test, choice and numerator over 947 + 921 cells, in each of the four folders;
- both tail numerators match: 59714079227 and 66169196038;
- the per-test maxima agree with the paper table after rounding up.

| Test | k=3/2 max (cell) | k=2 max (cell) |
|---|---|---|
| mixed | 0.867167 [246,250] | 0.850635 [177,180] |
| low | 0.942297 [252,254] | 0.962642 [242,244] |
| centre | 0.796039 [792,796] | 0.911567 [1148,1152] |
| kinetic | 0.900934 [1152,1160] | 0.914619 [1152,1160] |
| far | 0.884377 [4096,4128] | 0.916666 [4096,4128] |
| tail at 24 | 0.868954 | 0.962889 |

The interfaces ω_s, b0, 9/16, 2 and 24 are closed in both stars (250/180, 576/336, 1152, 4096, 49152 in units of 1/2048). The low static sweep starts two bins before ω_s and the overlap rows also pass.

### 4.4 Compiler variants
Each variant was run on the replay's 160-bit tables and bases with the package's parameters (`scratch/mutants/run_variant.sh`). Every component file was compared with the replay.

| Variant | Outcome |
|---|---|
| Homebrew GCC 16.1.0, `-O3 -std=c++17 -fno-fast-math -ffp-contract=off -Wall -Wextra -Werror -DNDEBUG -pthread`, all 6 programs | **All 16 component files bitwise identical** to clang 17 -O3 |
| clang 17, `-O0` (otherwise the package flags), `moment`, `far` and `infinite` | **All 6 regenerated component files bitwise identical** to -O3 (2,023 s wall) |
| clang 17, `-O3 -ffp-contract=fast` without `-ffp-model=strict` | `moment`, `positive`, `middle` and `far` **abort** with `FAILED floating exception` for both stars, so the FE guards fail safe. `traces` and `infinite` complete with bitwise-identical output. |
| clang 17 or GCC 16 with `-ffast-math` | Compilation stops at `#error no fast math` |
| clang with the package's flags plus `-ffast-math` | The driver rejects it (`-Werror,-Woverriding-option`) |

### 4.5 Source and parameter mutants
Each was built in its own scratch copy and assessed with the auditor assembly (`scratch/mutants/assess.py`). Ledger-level mutants (`scratch/mutants/switch_mutants.py`) were checked by all three assemblies.

| Mutant | Effect | Detected by the package? |
|---|---|---|
| **Rounding broken:** `hi(a)=a`, `lo(a)=a` (all programs) | All 16 component files change; 946/947 and 919/921 cells decrease, by ≤ ~1e-6 | **No**, accepted silently |
| **Circular anchors, predecessor rule** (`circle` only for panel z = 0) | 11/12 and 10/11 mixed rows decrease, by at most 1.6e-5 and 1.7e-5 | **No**. The second panel is load-bearing but numerically tiny, which confirms the HANDOFF note. |
| **Circular anchors removed** (`circle=false`) | 11/12 and 10/11 mixed rows decrease, by at most 2.5e-4 (k=3/2) and 5.1e-4 (k=2) | **No**, accepted by `total.py`, `check_sums` and the auditor assembly |
| **Trace subtraction dropped** in the Gram bound (unconstrained centered static operator) | Static numerators rise by 0.24–0.81, to a maximum of 0.977 / 1.018 | **Yes**: `total.py` "overlap", `check_sums` "static", auditor "overlap/selected row". The traces carry the proof and their loss is caught. |
| **Non-strict trace brackets** (rows accepted when the cell merely overlaps the end frequencies) | Trace counts rise by up to 10 rows; 136 / 152 cells change, in both directions. Worst cell 0.9339 (k=3/2, lower) and 0.9641 (k=2, higher). | **No**, accepted silently by all three assemblies |
| **Trace pericentre step 380** (not a multiple of the shell width 32) | `traces` aborts with `FAILED radial mesh` | **Yes**, runtime guard |
| **Switch moved:** signed band ends at 248/178 | `total.py` rejects on the header; `check_sums` on "mixed bands"; auditor on "signed header" | **Yes** |
| **Switch hole:** last signed row dropped | All three reject | **Yes** |
| **Kinetic starts at 145/256** | All three reject | **Yes** |
| **Far zone 100 removed** (coarea chain hole) | All three reject | **Yes** |
| **Centre trace count set to 1** | `total.py` and auditor reject; **`check_sums` accepts** | Partly (ES-8) |
| **LRG-1 repairs** (`ratio_up`, `ratio_one` in `far.cpp`) | 22/260 zones per star change by +9.2e-4 / +1.2e-3 (`ratio_up`) or +3.9e-3 / +4.6e-3 (`ratio_one`); worst far cell unchanged; every margin passes | not applicable (repair) |

The pattern is important for §7. The package's end-to-end checks detect structural ledger defects: gaps, overlaps, headers, margins and mesh alignment. Wrong-direction enclosures and dropped rigor safeguards that move numbers only slightly are invisible to them: rounding, anchor enumeration and LRG-1.

### 4.6 Controls
- **The 16 corrupted-certificate controls** (`reject.py`): 4 per star and per precision, for a signed gap, a kinetic overrun, a far coarea index and an infinite strip. Each is rejected for its expected reason. The replay's `rejections.log` is byte-identical to the archive. These exercise only `check_sums.verify` (ES-9).
- **Translation zero mode.** "ACCEPT translation at zero" and "ACCEPT synthetic translation …" pass. The wrong-sign and 9999/10000-strength variants are rejected.
- **Two exact synthetic embedded dipole modes**, reproduced independently in my blind sympy run (`scratch/blind/arith_checks.*`):
  1. **`controls.py` toy.** ω = 5/4, coupling 192/37 (my inner products are 37/192 and 0, residual 0), phase norm² 1/4. All five negative controls are rejected, among them "delete all embedded frequencies", "trace leak" and "wrong coupling".
  2. **`dipole_control.py` continuum.** det G = 30131/80640 with positive minors, G − ∫fᵀf PSD with kernel t, full triplet at ω = 5/4 with norm² 97/560. The compressed root ω² = 7/6 is rejected by moment residual −7/3. All three perturbed full equations are rejected.
- **Markers** (`markers.log`). ω_c = 0.0784350 / 0.0466938, √A(C) = 0.1955618 / 0.1256381, translation-pairing zeros 0.30707255 / 0.29151291. All are strictly inside their ledger cells. They agree with my blind float values to every displayed digit.

---

## 5. Findings

### LRG-1. `far.cpp:80` treats the corner-evaluated `Geom::ratio` as a box supremum (C++ interval layer)
**Where.**
- `geometry.h:201–208` computes `part = u·b²/(a² + (b²−a²)u)` at the **lower** apocentre b and lower pericentre a, and `ratio = avg_x f·part`, where f ≥ a/r is a valid upper bound.
- `ratio/b²` is therefore a rigorous upper bound of ∫w(a/r)sin²x/r² dx, because sin²x/r² decreases in both X and B. That is how `moment.cpp:92`, `middle.cpp:73`, `positive.cpp:75` and `far.cpp:82` use it. The undivided uses at `positive.cpp:92` and `middle.cpp:90` are confined by `need(...a.b==0...)` to the b = 0 box, where `ratio` ≡ 1 is a valid bound.
- `far.cpp:80` instead uses `ratio` **undivided** in the (absorb) alternative for every box with b > 0: `a0 = dens·(v.ratio + 2·combined·√E)/(2·lb)`.
- Following `main.tex:437`, the required quantity there is a box upper bound for (B−X)·2Q² ≤ ∫w(a/r)·B sin²x/r² dx. The integrand B sin²x/r² *increases* in B, so the lower-corner value is not an upper bound.

**Evidence.**
- *Pointwise per angular cell* the corner product fails by up to **×4.0** (box [64,128]×[64,128]/4096, small sin²x; `scratch/post/ratio_probe/pointwise.py`).
- *Time-averaged* over 1,560 far boxes, sampled with my independent float orbit code (`compare.py`, `compare3.py`), no sampled orbit exceeds `ratio`. The closest approach is **0.9928** of the bound, in near-circular boxes. The bound therefore currently holds empirically, by accident of compensating slack in the a/r factor, but it is not established by the enclosure argument the code implements.
- The paper states the absorb bound explicitly only for the b_min = 0 box (`main.tex:434–437`) and then cites (absorb) for the far zone (`main.tex:459`) without saying how the factor is bounded on boxes with b > 0.

**Repair (demonstrated in `scratch/mutants/ratio_up`, `ratio_one`).** Either
- evaluate `part` at (a, bh, u upper). This is a rigorous supremum, because B sin²x/r² increases in B and u and decreases in X, and f is already a supremum. Or
- use the trivial bound 1, since (a/r)·B sin²x/r² ≤ 1 and the time average of w is 1.

With either repair, 22 of 260 zones per star change, all in ω ∈ [2.86, 23.85] with bounds ≤ 0.82. The largest increase is +1.16e-3 for the supremum repair and +4.58e-3 for the bound 1. The worst far cells stay 0.884377 / 0.916666. The full repaired ledgers pass every margin (`scratch/mutants/ratio_repair_ledger.log`).

**Class:** LRG. It is local, the repair is demonstrated, and the verdict is unchanged. The package should adopt the supremum repair. The paper's "Changing variables above frequency two" section (`main.tex` ≈ l. 459) should say how (B−X)Q² is bounded on boxes with b > 0.

### Exposition and scope (ES)
- **ES-1** (`main.tex`, tail dipole refinement). The inequality silently uses dΩ ≥ 16, which holds for ω ≥ 24 but is unstated. The bound dΩ/ω ≤ 1 + (2/√3)/16 is valid, but 24 in the denominator would also do. |j| ≤ 2 in the tail coefficient is inherited without comment.
- **ES-2.** (resp) is only sketched: the γ_j = 1/2 normalization and the (n,j) ~ (−n,−j) pairing. I re-derived both (§2a).
- **ES-3** (`main.tex:374`). "Pericentres at positive multiples of 384/4096 or 512/4096" reads as per star. In the code it is per range: 384 for the low range and 512 for the centre range, for both stars (`reproduce.sh`).
- **ES-4.** "Tables give p_K < 0.45 p_T": this is enforced at runtime (`infinite.cpp:18`), not tabulated. My float maxima are 0.331 / 0.327.
- **ES-5.** Proposition (obstruction) explains why the mixed test is needed near √A(R), but no inequality of the exclusion depends on it. Its algebra is correct; readers should not count it as a step of the exclusion proof.
- **ES-6.** The pointwise Gram shell enclosure is valid only because trace pericentres lie on shell boundaries (`traces.cpp`, `need(i%(RGRID/dr)==0,"radial mesh")`). A partial first shell could understate the diagonal; I constructed an explicit example. `main.tex:316` should state the alignment requirement. The guard fires (§4.5).
- **ES-7.** The predecessor's circular-anchor issue (HANDOFF §"Circular-anchor audit note") is real. It is now fixed, and the fix moves bounds by ≤ 1.7e-5 (§4.5).
- **ES-8.** `check_sums.py:79` accepts any trace count > 0, where `total.py:108` requires 1 < count < 256. This is cosmetic, since `traces.cpp` enforces > 1 rows. The claim that the second implementation re-derives everything should be read with this in mind.
- **ES-9.** The 16 corruptions exercise only the integer assembly, and the synthetic controls are exact algebraic toys that never pass through the C++ interval programs. There is no positive control through the production pipeline. My mutants (§4.5) partly fill that gap.
- **ES-10.** `AUDIT.md`/`STATUS.md` say the two Arb runs give identical final ledgers. That is true, but it is because the C++ layer receives effectively identical binary64 tables (§4.2), and it should not be read as an independent check of the orbit enclosures. `STATUS.md` does say that the exact check "shares the orbit enclosures", which is accurate.
- **ES-11.** The scope is the positive dipole spectrum in the stated phase space. STATUS and HANDOFF correctly note that the quadrupole window, the degree cutoff and other finite degrees remain open for the all-degree damping application.

---

## 6. Result-by-result verdict table

| Result (main.tex) | Blind derivation | Implementation | Verdict |
|---|---|---|---|
| Thm 1.1: no nonzero l = 1 solution for any real ω > 0, k = 3/2 and k = 2 | Logic chain confirmed | Ledger reproduced 4× plus a third assembly; LRG-1 repaired with no effect | **Confirmed**, conditional on the §7 trust base and on adopting the LRG-1 repair |
| Centering ψ(R) = 0 from testing on B_ω | Confirmed | Translation controls pass | **Confirmed** |
| Prop. obstruction at √A(R) | Algebra confirmed | Markers inside the ledger | **Confirmed** (motivational, ES-5) |
| Mixed Poisson test (test), Green representative, remainder on (0, ω_s] | Confirmed | `moment.cpp` sound; both anchor panels; λ0 split exact | **Confirmed**. Max 0.86717 / 0.85064. |
| Static finite rank with subtracted resonant traces and Gram on [ω_s, b0] and [b0, 9/16] | Confirmed; ε0 and worst-cell CAP ≥ ideal | `traces.cpp` and `positive.cpp` sound; strict brackets; shell alignment | **Confirmed**. Max 0.94230 / 0.96265 and 0.79604 / 0.91157. |
| n = 0 interior circular trace (circle) | Confirmed; row only in (√A(C), 1/√3) | Strict A-bracket in (1/128, C); 87/39 low and 144/204 centre circle rows | **Confirmed** |
| K0 ≤ 0.4 on t⊥ (static index) | Float 0.3752 / 0.3917 | `dipole_arb.py` exact step-potential Sturm count | **Confirmed** (rigorous) |
| (kin) and excess on [9/16, 2] | Confirmed; cut √12; 17/27 pairs | `middle.cpp` sound | **Confirmed**. Max 0.90094 / 0.91462. |
| (co) change of variable on [2, 24] | Confirmed | `far.cpp` sound except LRG-1 | **Confirmed after the LRG-1 repair**. Max 0.88438 / 0.91667, unchanged. |
| Tail (cut) on [24, ∞) | Confirmed; z = 192; monotone | `infinite.cpp` sound; three assemblies agree | **Confirmed**. 0.86896 / 0.96289. |
| Switch interfaces ω_s, b0, 9/16, 2, 24 | Predicted blind | Continuity re-proved in exact arithmetic; ledger mutants rejected | **Confirmed** |
| Profile, w0, w1, √A(C), ‖t‖², K0[e], A_R | Float values agree | Arb Taylor tube; w1 margin 1.6e-6 ≫ enclosure 4e-13 | **Confirmed** |
| Diagnostics and scans (§ Diagnostics) | n/a | Full-mode scans byte-identical to the archive; PDF rebuild bit-identical | Reproduced. Non-proof, as the paper says. |

---

## 7. Trust base: the un-duplicated C++ rounding and enclosure layer

1. **Assembly layer: triply implemented.**
   - `total.py` uses Arb.
   - `check_sums.py` uses integers.
   - My `third_sum.py` uses exact rationals and was written blind to the other two.

   All three agree on every one of the 1,868 cells and both tails at both precisions. Structural ledger defects are reliably caught (§4.5).
2. **Arb profile layer: duplicated across precisions.**
   - python-flint 0.9.0 with Taylor-tube ODE enclosures.
   - Binary64 export with re-verified containment.
   - The 160- and 224-bit runs agree. My float profile agrees with every constant.

   The residual trust is in Arb and python-flint themselves.
3. **C++ binary64 orbit-enclosure layer: not duplicated.** This is the layer that turns profile tables into every component bound (geometry.h, orbital.h, basis.h and the six programs).
   - **No second implementation exists.** `check_sums` and the 160/224 comparison both consume its outputs, and the two precisions produce bitwise-identical component files (§4.2).
   - Evidence I add:
     - a line-by-line review of all of it;
     - a proof sketch that `hi`/`lo` dominate one-operation round-to-nearest error;
     - bitwise agreement between clang 17 -O3 and GCC 16 -O3, so no optimizer or UB sensitivity was seen;
     - fail-safe aborts when the strict FP model is removed;
     - bitwise agreement at -O0 (§4.4);
     - independent float spot checks of the ratio enclosure (LRG-1);
     - a falsification spot check of the `Geom` enclosures of the radial period T and of κ: 3,325 far-mesh boxes, my blind float orbits at 3×3 interior points per box (`scratch/post/ratio_probe/compareTk.py`, `recheckTk.py`, `arb_vs_float_T.log`). The result is clean:
       - **k=3/2:** 10,289 orbits, 0 outside the enclosures.
       - **k=2:** 18,541 orbits. At first, 642 fell outside, by up to 3.4e-3 relative. Every one of them was my own under-resolved 7×7 triangle rule (see §2). At order 28 the count outside is 0, confirmed for T by the Arb radial period.
   - **Residual risk class.** As LRG-1 shows, the dangerous defects in this layer are *mathematically* wrong-direction monotone enclosures, a corner evaluated where a supremum is needed. Floating-point rounding is not the danger: removing all widening moves bounds by only ~1e-6, against a smallest margin of 0.027 to the package's 0.99 threshold (0.037 to the mathematical threshold 1). Such defects are invisible to every package check and are found only by review.

     I reviewed every `interp` hull, which relies on the monotonicity proved in the paper (Hermite–Genocchi with H' < 0), every corner choice in `Geom`, and every use of `ratio`, `part` and `f`. LRG-1 is the only instance I found.
   - **Recommendation.** Add an independent Arb re-evaluation of the `Geom`/`Cell` fields on a random sample of boxes, with containment of sampled orbit values. Even better, add a second implementation of `Geom` over Arb balls for a full-row subsample. That would turn this layer from reviewed into checked.
4. **Toolchain.** Apple clang 17.0.0 (and GCC 16.1.0 for the cross-check), macOS arm64, IEEE binary64 with correctly rounded + − × ÷ √. Libm is outside the trust base.

---

## 8. What the authors should change (all local)
1. **LRG-1.** In `far.cpp:80`, replace `v.ratio` by a box-supremum factor: `part` evaluated at bh, or simply 1. Rerun and update the logs. The expected ledger change is ≤ 4.6e-3 in 22 far zones per star, with no table entry changing. State the b > 0 version of the absorb bound in the paper's section on changing variables above frequency two.
2. **ES-6.** State the shell-alignment requirement for trace pericentres in `main.tex:316`.
3. **ES-1 / ES-3.** State dΩ ≥ 16 in the tail refinement, and say that the trace step is per range rather than per star.
4. **ES-8.** Make `check_sums.py` require 1 < count < 256 like `total.py`.
5. **ES-9 / §7.** Add at least one production-pipeline positive control, for example the trace-subtraction mutant of §4.5 as an expected-failure test, and the Arb spot check of `Geom` described in §7.

---

## 9. End-of-audit integrity pin

Recorded 2026-12-18T00:05:21Z on the **original** package directory (`scratch/pin_end.log`), after every replay, variant and mutant had finished:

| File | Required SHA-256 | Observed at end |
|---|---|---|
| `PACKAGE.sha256` | `fe7338b3c19e13818795b5e5a4a17279add8f038d827a72dfa5582e8b500ba15` | identical |
| `paper/main.tex` | `13be9a4526f53c4bd28e7b28d777f4c8df01a7c8ebec806feaeb6600c4b3f94e` | identical |
| `paper/main.pdf` | `0b590683cf36ae5b9a1a2688d8ce25614662e91597fabc5cff53b504d1fe047a` | identical (also bit-identical to my full-mode TeX rebuild, §4.1) |

- `shasum -a 256 -c PACKAGE.sha256` gave rc 0, **128 OK, 0 non-OK**.
- The only file not in the manifest is `PACKAGE.sha256` itself, by design. Nothing is missing.
- The manifest listing and the actual file listing are byte-identical to those at the start (`pin_listed.txt` = `pin_end_listed.txt`, `pin_actual.txt` = `pin_end_actual.txt`).
- `find` reports **0 files in `recurrence/dipole_embedded_exclusion/` newer than the start pin**.
- The 25 frozen blind artefacts re-verify (`post/blind_frozen.sha256`).

**Disclosure.** The timestamp scan also shows that `recurrence/quadrupole_embedded_exclusion/` and `recurrence/independent_audit_codex_fable_phase3_20261217/` changed during this audit window, for example `quadrupole_embedded_exclusion/PACKAGE.sha256` at 23:58:27Z. Both were untracked directories before the audit started. No command in this audit targeted them, so these are writes by another concurrent process. They do not affect the audited package, whose hashes are unchanged. Outside the repository:
- The package replays set `TMPDIR` and `CLANG_MODULE_CACHE_PATH` into `scratch/snapshot/work/`.
- My own mutant builds and the TeX rebuild may have used the system temporary and cache locations in the usual way.
- At the very start of the session I briefly created three temporary files in the session scratchpad under `/tmp` and deleted them immediately, to keep within the write rule.

---

## Appendix A. Audit artefacts (all under `scratch/`)
- `pin_start.log`, `pin_start_check.log`, `pin_listed.txt`, `pin_actual.txt`: start pin.
- `blind/`: frozen blind phase (read-only), listed in `blind_timeline.log`. `post/blind_frozen.sha256` re-verifies it.
- `snapshot/`: package copy. `snapshot/work/replay.yPIKgKrA/` holds the proof replay, with console log `replay_proof.log`. `snapshot/work/replay.ypkDXkCZ/` holds the full replay, including `tex/` and the rebuilt PDF, with console log `replay_full.log`.
- `pin_end.log`, `pin_end_listed.txt`, `pin_end_actual.txt`: end pin.
- `third_sum.py`, `third_sum.log`: third exact-rational assembly.
- `mutants/`: `build.sh`, `run_variant.sh`, `assess.py`, `switch_mutants.py`; variant and mutant trees `V_*` and `M_*`; `ratio_up/`, `ratio_one/` (LRG-1 repairs); `variants_all.log`, `assess.log`, `switch_mutants.log`, `ratio_repair_ledger.log`, `ratio_zones.log`.
- `post/`: the post-unblinding k=2 worst-cell rerun with step 384 (`worstcell384_k20.log`) and `ratio_probe/`. The latter holds the LRG-1 evidence (`probe.cpp`, `geom_ratio_*.txt`, `pointwise.py`, `compare*.py`) and the T/κ enclosure spot check (`probe2.cpp`, `geom_Tk_*.txt`, `compareTk.log`, `recheckTk.log`, `arb_vs_float_T.log`).
