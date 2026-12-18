# Independent blind cross-model hostile referee audit

**Target:** `recurrence/quadrupole_embedded_exclusion/` ("Quadrupole modes and high angular degrees", research draft dated 17 December 2026).
**Claims audited:**
- (a) No positive real ℓ=2 eigenfrequency for any ω>0, for the isotropic Lane–Emden stars with k=3/2 and k=2.
- (b) A certified effective degree cutoff: no embedded eigenvalue for any ω>0 in every degree ℓ ≥ ℓ₀ = 2¹⁹ = 524,288.
- (c) As stated in Theorem 1.1, no eigenfrequency with ω ≥ 54ℓ for every ℓ ≥ 3.

**Auditor:** Claude Opus 5.5 (claude-opus-5-5). This is an independent model and session: no access to earlier review transcripts, and none of the package's own reviews were consulted before the blind freeze.
**Dates:** 17–18 December 2026 (UTC timestamps in `scratch/blind_timeline.log`).
**Isolation:** I wrote only inside this directory. Every replay, variant and mutant ran on `scratch/snapshot/`, a hash-verified copy. I ran no git, network or registry commands, and the target package was not modified (§9).

---

## 0. Verdict

**I find no fatal error (F), no substantive gap (SG) and no local rigor gap (LRG) in any of the three claims.** Findings:
- one fixable slip (FS): a portability defect, the clang-only build;
- several editorial or exposition items (ES).

None of these affects a certified number.

On the evidence below I consider all three claims proved, modulo the explicit trust base in §8:
- Claim (a): the ℓ=2 exclusion for all ω>0, for both stars.
- Claim (b): the cutoff ℓ₀ = 2¹⁹ for all ω>0, for both stars.
- Claim (c): the ω ≥ 54ℓ bound for ℓ ≥ 3.

The trust base consists of Arb/python-flint, IEEE binary64 hardware and compiler behaviour under `-ffp-model=strict`, and the analytic lemmas of the paper (all re-derived independently here).

The degrees 3 ≤ ℓ < 2¹⁹ with 0 < ω < 54ℓ remain open. The paper says so explicitly (abstract, §1), so this is not an overclaim.

Largest certified quantities (each must be < 1):

| Range | Cells | k=3/2 | k=2 |
|---|---:|---:|---:|
| (0,3/16] | 1536 | 0.907977 at [1352,1353]/8192 | 0.922345 at [1297,1298]/8192 |
| [3/16,9/8] | 480 | 0.862535 | 0.937749 |
| [9/8,2] | 224 | 0.885032 | 0.911769 |
| [2,64] | 356 | 0.900963 | **0.941201** at [2,2+1/64] |
| [64,∞) | (cut) at 64 | 0.955497 (my exact-log value 0.955281) | 0.974312 (mine 0.974093) |
| ℓ ≥ 2¹⁹, upper-frequency test | | 0.287447 (mine 0.282768 with exact log ℓ) | 0.340978 (0.335355) |
| ℓ ≥ 2¹⁹, lower-frequency test | | 0.753167 (0.741153) | 0.871113 (0.857162) |

All of these were reproduced three ways: Arb at 160 and 224 bits, the package's integer replay, and my own exact-rational assembly (`scratch/assembly3.py`).

---

## 1. Integrity pin (start)

`2026-12-18T01:08:40Z` (`scratch/blind_timeline.log`):

| File | Required SHA-256 | Observed |
|---|---|---|
| `PACKAGE.sha256` | 7c577d41528ff715401d698d6437757ae0722688442089558db11a9ac78d4a79 | match |
| `paper/main.tex` | f20b68637ac354ab5c7abca81361df94ebbc5b3b206a67b6f325609e68f7a102 | match |
| `paper/main.pdf` | 3e2b0eda984466398f095f384551b103017c0c6bb6cef54309ef838ddbf97d4a | match |

`shasum -a 256 -c PACKAGE.sha256` gives 126/126 OK. The only file on disk not listed is `PACKAGE.sha256` itself, so there are zero unlisted payload files. I copied the package to `scratch/snapshot/` and re-verified the copy (126/126 OK).

---

## 2. Blind phase

### 2.1 Protocol
- I read only `paper/main.tex` and the `\input` files: orbits, response, regular, compare, slow, finite, infinite, degree, appendix, profile (bounds.tex is figure data).
- I did not open `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md` or any `verify/` file until the freeze.
- The blind scripts and outputs (`scratch/blind/b1`–`b9b`, `le.py`, `batch.py`, `orbarr.py`) and the notes (`scratch/blind/BLIND_NOTES.md`) were hashed into the timeline at the **BLIND FREEZE `2026-12-18T02:08:46Z`**. Unblinding followed at `02:08:50Z`.
- Four high-resolution runs of frozen scripts were launched before unblinding.
- All 15 frozen artifacts were re-hashed after unblinding and are unchanged (§2.4).

The independent tool chain was SciPy DOP853 Lane–Emden with splines in s, Hermite–Genocchi simplex quadrature for divided differences, mpmath and SymPy. None of it shares code with the package.

### 2.2 What was re-derived (blind notes N1–N7)

| Item attacked | Result |
|---|---|
| Normalization c = p/(2√2 B(k,3/2)), phase measure, γ₀=1/4, γ_{±2}=3/8, pairing factor 2ν²/(ν²−ω²) | Exact; no factor-of-two error (N1). |
| Static and kinetic Parseval, exterior term (ℓ+1)R\|ψ(R)\|², Green kernel, (hardy) | Correct (N1). |
| Orbit formulae: h, λ, h_B=−U/2, λ_B=XU, Jacobian (jac) | Correct (N2, SymPy in b3). |
| (reg) and (polar) for κ | Three independent κ evaluations agree to 1e−10 (b4). |
| (mon), (mult), (surf), (absorb), (disp), (smooth), (C) | Correct (N3). |
| Polar derivative G₂ and \|u_B\| ≤ 1/(4B) | Correct (N3). |
| Quadrupole functionals (wave), (twice), (third), (first) | Correct. For the exact E_f, the bound sup E_f ≤ direct/(third)/(first) holds on every tested orbit and harmonic (N4, b4). |
| Δ_L curvature lemma (appendix), T_L<0, Δ_L ≥ π/32 (π/16 for 4b ≤ 5a) | Moment formulas match finite differences to 6–8 digits. −F_c''/2 ∈ [0.0283,0.336] (k=3/2) and [0.0081,0.519] (k=2), inside (1/4096,1). Strong region ≥ 1/16. Bracket 5H'²−3HH'' has one sign change, at r=4.854 / 5.639, inside the claimed brackets (b9, b9b). Grid: Δ_L/π ∈ [0.130,0.319] / [0.152,0.298] (b2). |
| Slow (−1,2) fixed-energy path: dlog b/du = XP/(BU), −dlog L/du = gP/D₀*, −dlog ν/du ≥ gΔ_L L P/(π d D₀*) | Re-derived exactly (uses T_L<0). |
| Decreasing-pericentre constants Q²=10/9, M=4.1/√5 for a ≤ 5/16 | Correct (κ < 3/4 needed: certified 0.5555 / 0.5636). |
| Static 9/20 (Sturm), rank-16 kernel + HS + Gram (gram) | Logic correct. Floating static constant 0.441702 / 0.437137 (b1). |
| Kinetic switch at 9/8 (β=9/8, τ=0 below; τ=1/4 above), cut ν ≥ 3ω / ν² ≥ ω²+4, group counts 29/24 | Correct. |
| [2,64] change of variable s* = ν²/ω² − 1, (far), ε-zone L₁ε + L₂ε^q/q | Correct. |
| Tail [64,∞): (coarea), σ, σ', terminal, near-resonance claim (d>13, coefficient < 0.6), periodic integration lemma, (cut), corollary scaling 5ℓ/6 with z = 4096/(54ℓ) | Correct. The paper's absorption constant (1+1.2√C_j) is looser than the (1/2+1.2√C_j) I derive, so it is valid (ES-1). |
| Section 7: static 5/ℓ², (loc) with J = 1.30+0.41x, α = min(1,4/v*²), counts 1+ℓD′, 614ℓ, (xd) ≥ j/64, (36/25)… second moment ½√((ℓ+1)/(2ℓ)) < 0.354, A_*, innermost interval constants (20ℓw, 1000ℓη, 4096 r₀/g, 6e7, 4e8, 6.2e10) | All ≈60 constant inequalities verified exactly or with mpmath (b3). |
| Profile side conditions | k=2 tight items: C²√A(C) = 2.99011 < 3; Ω_min = 0.128724 > 1/8; A(R) = 0.002180 > 1/512; corner limit sup g*/g₀ → √(2R/M) = 3.17613 < 3.2; p_T → 0.007997 > 1/132 (b1, b2b). |

### 2.3 Blind pointwise ideal versus certified (CAP)
These "oracle" values use exact sup E_f and pointwise orbit data with no enclosure widening. They measure headroom only; they are not proofs.

| Cell | Blind ideal | Certified | Remarks |
|---|---:|---:|---|
| k=3/2, ω=1352.5/8192 (cell [1352,1353]/8192) | 0.5608 (high-res 60×300×401; low-res 0.5617) | 0.90798 | Static 0.50625 is common. Excess: ideal ordinary 0.0300 vs certified 0.0464; ideal slow 0.0245 vs certified 0.3553 (about 14× conservatism in the slow-path bounds; still < 1). |
| k=2, ω=0.16 (near worst slow cell [1297,1298]/8192) | 0.5568 | 0.92235 | Same structure; certified slow 0.3581. |
| k=2, ω=2 (cell [2,2+1/64]) | 0.6547 (high-res 96×500×601; low-res 0.657) | 0.94121 | 1/8 + 0.8162 certified vs 1/8 + 0.5297 ideal. |
| Tail at 64 | 0.8526 / 0.8667 | 0.95550 / 0.97432 | Table constants exceed the ideal by 5–16%. |
| A₂ (degree) | 11.388 / 13.098 | 11.80 / 13.58 | |
| Degree tests at 2¹⁹ (x = 13.3) | 0.28746 / 0.75318 and 0.34098 / 0.87118 | 0.28745 / 0.75317 and 0.34098 / 0.87112 | Hand recomputation from table constants. Monotone on [2¹⁹, 2⁸⁰]; fails at 2¹⁸ (1.417 / 1.629), so 2¹⁹ is the first admissible power of 2. |

### 2.4 Post-freeze completion of blind runs
Four high-resolution runs of frozen scripts were launched before unblinding and finished afterwards. Their outputs and the re-verified script hashes are appended in the timeline at `2026-12-18T03:07:44Z`. All 15 frozen artifacts are unchanged.

| Run | Ideal | Decomposition | Certified |
|---|---:|---|---:|
| b8 k=3/2, ω = 1352.5/8192 (60×300×401) | 0.56075 | 0.50625 + ordinary 0.02997 + slow 0.02453 | 0.90798 |
| b8 k=2, ω = 0.16 (60×300×401) | 0.55683 | 0.50625 + 0.04300 + 0.00757 | 0.92235 (worst cell of range) |
| b7 k=2, ω = 2 (96×500×601) | 0.65474 | 1/8 + 0.52974 (ε-zone 0.05148) | 0.94121 |
| b7 k=2, ω = 2 + 1/64 (96×500×601) | 0.65083 | 1/8 + 0.52583 | (same cell) |

At each of the three binding locations, the certified bound exceeds the ideal value by 0.29–0.37 in absolute terms. Every certified bound stays below 1, with a margin of at least 0.026 (tail k=2: 0.97432).

**Blind verdict (frozen before unblinding):** no mathematical error found. The tightest numerical claims are at the k=2 (a→0, h→0) corner and C²√A(C) < 3 for k=2.

---

## 3. Unblinded line-by-line code audit

I read every C++ header and driver and every proof-relevant Python file:
- C++ (≈1,200 lines): `geometry.h`, `orbital.h`, `basis.h`, `slow.cpp`, `ordinary.cpp`, `far.cpp`, `infinite.cpp`, `degree.cpp`, `traces.cpp`.
- Python: `profile_arb.py`, `tables.py`, `arb_pass.py`, `sturm.py`, `period_arb.py`, `twist_arb.py`, `static.py`, `total.py`, `check_sums.py`, `reject.py`.
- Shell: `reproduce.sh`, `bulk.sh`.

`scan.py`/`diagnostic.py` are documented as non-proof. `reproduce.sh` only greps `SUMMARY` lines from the scan logs, and nothing from them enters a ledger. `controls.py` runs exact synthetic rejection controls (`logs/160/controls.log`) and feeds no ledger either.

### 3.1 Monotone and corner enclosures (the dipole LRG-1 class)
The fundamental fact used is that a divided difference is a simplex average of the matching derivative. With H>0, H'<0, H''>0 in s, this gives:
- D_s* = W[X,s,B], P, U, D₀* and m decrease in every node;
- M_i = −∂_i D_s* decrease in every node;
- g* = D_s*^{-1/2} increases in X, s and B.

The H' and H'' signs are Arb-certified per profile cell in `arb_pass.extras`: u = −H'/H > 0 and v = H''/(−H') > 0 on 4096 cells; the exterior is analytic.

I checked every `interp(lo_corner, hi_corner)` in `Geom` against these directions. All are correct:

| Code | Quantity | Direction required | Code |
|---|---|---|---|
| `h=-interp(bot.m,top.m)*.5` | h = −W[X,B]/2 (`.m` of an end pair is the slope W[X,B]) | W convex ⇒ W[X,B] ↑ in X, B ⇒ h largest at the bottom corner | ✓ |
| `L=interp(top.L,bot.L)`, `U=…` | P, U | ↓ ⇒ min at top | ✓ |
| `d0=interp(d2,d1)`, `md0`, `v1`, `v` | D₀*, −W[0,X,B,B], −W[0,X,X,B] | ↓ | ✓ |
| `G=interp(low[z].g,high[z+1].g)` | g*(X, s(x), B) | ↑ in X, B and x | ✓ |
| `A=interp(high[z+1].f,low[z].f)` | m = −W[0,X,s,B] | ↓ | ✓ |
| `interp(r.mb,l.mb)`, `ms`, `ma` | M_B, M_s, M_X | ↓ | ✓ |
| polar `D=interp(q.d,l.d)`, `sx=interp(r,s)` | s(u) = XB/(B cos²u + X sin²u) ↑ in X, B, u | ✓ |
| `zmax=tp(Ends(ah,b),u)` | u·s/B ↑ X, ↓ B | ✓ (and `ah ≥ b` guarded) |
| `lookup`: `H(b.H.l,a.H.h)`, `m(b.m.l,a.m.h)` | Taylor remainder ranges | ✓ |
| `slope`: meet with [W'(a), W'(b)] | convexity | ✓ |
| `sw` factor `ah/√(ah²+(b²−ah²)t)`; `part` (b_lo² sin²x/s at the upper angle, lower corner) | a/r ↑ a, ↓ t; ↓ X, B, ↑ t | ✓ |
| `polar(c,max(b,c),i,false)` / `polar(a,d,i+1,true)` | p = (2/π) atan((b/a) tan x) ↓ a, ↑ b, ↑ x | ✓ (cross-product certified against the sine table) |

The `Ends::eval` recurrences for D, M_B, M_s, M_X (both orderings and both confluent ends) all reproduce the correct divided-difference identities. I re-derived each one by node permutation.

The (log κ)_B cap `((κ−1/2)/κ)(1/(2B) + 2 sup(log g*)_B + (log g₀)_B)` follows from (reg) by dropping m_B ≤ 0. The coefficient 2 − θ ≤ 2 is checked.

**No wrong-direction corner, omitted corner, or unbounded mean-value step exists in Geom, Cell, Wave, Tile, far, infinite or degree.** §4.5 tests mutants of exactly this kind.

### 3.2 Units and formula mapping (selected non-obvious points)
- **Slow path units.** `arate = (M_X + (1−t)M_s)g²` equals 2∂_X log g*, so `arate·X` = ∂_{log a} log g*. `o.L/o.Dzero` = ∂_{log a} log L = P/D₀*. `ak` = ∂_{log a}(2κ−1) and `bk` = ∂_{log b}(2κ−1). Hence `derA` = p_a and `derB` = p_b, in the paper's log-a and log-b units, consistent with Q, M and the a ≤ 5/16 bounds (1 − 5X, 4.1). These were confirmed numerically in §4.7 (`ak`, `bk` contained pointwise).
- **Surface mean (k=3/2).** `2V/√((bh−b) b U_min)` is exactly the box mean of h^{-1/2} from −h_b = bU (db, not dB, measure).
- **(C)/(disp)/(absorb):** these match term by term:
  - `before` = G₁(1 + π(n+|j|)/4) + |j|πκG₂;
  - `hot` = sup(g*/g₀)/4;
  - Q uses `ratio`/(2b²) or `shift`, with the √(δ/(B−X)) reduction from the smaller orbit's `wmax`;
  - at b=0 the measure is absorbed with P, U ≤ 1/3, h^q ≤ 1, T ≤ 2π/Ω_lo.
- **Strip assembly in `ordinary.cpp`.** For each pole panel z it sums the preceding cells, maximizes over z consistent with the bin, and takes the max with the terminal sum before adding strips and harmonics. This is valid because every per-cell cost is Δa × (supremum density). The early `break` (excess ≤ 0 at an orbit ⇒ ≤ 0 at all preceding orbits) is valid since ν, D_ω and the offset are monotone along the strip.
- **`far.cpp` windows.** The `w[l].l`/`w[l].h` monotonizations make the meeting set an interval [a,b) with both pointers moving left. The rounded `cut` and the reduced τ₀ keep the kernel nonnegative. `ulog` is a valid upper series.
- **`infinite.cpp`.**
  - σ = 115/128 and σ' = 141/128.
  - The positive variation is taken per |j| before weighting.
  - The p̲ minimum stops before the first cell with Ω_hi·1.125 < Ω_lo(start).
  - C₀ ≤ 1/π² and C₂ = (√(1−a/b)/π + 2κ/√5)².
- **`degree.cpp`.**
  - Y = cTh^q P U B w_m²/((35/32) p_T) and D = ΔB sup p_T (54√2/inf Ω + 0.45).
  - A₂ is the mean of the per-energy-bin maxima across *all* strips. That is the supremum over angular momentum, as required after the L-integration.
- **Wave functionals.**
  - The (wave) diagonal panel term `w·(s+.5·part)/(r·r2)` is rigorous as the product range on the half-square times the w-mass dt²/2, exactly as the paper states.
  - The panel primitive uses s + [0,1]·part.
  - The (twice) intersection uses rem + [0,1]·extra.
  - `cosq` includes all intervening extrema; the line `if(a<=0&&b>=0)t.h=1` is redundant with the mod-4SN test.
  - Shell coverage for traces is enforced (`uncovered shell`).
- **Static basis (`basis.h`, `traces.cpp`, `static.py`).**
  - J(x) = ∫r⁶m_* is enclosed by monotone steps, with the last value valid to ∞ (R < (N+1)/128 is checked).
  - HS² includes 8d₀⁴/245.
  - The rotation, regression and power iteration are proposals only. The bound re-verifies ‖QᵀQ−I‖_∞ in intervals, encloses X_i with trace shell intervals, and uses Collatz–Wielandt on an entrywise majorant G ≥ \|Gram\|.
- **Profile (`profile_arb.py`, `tables.py`).**
  - Centre enclosures A ∈ ρ/3-range, A_s ∈ ρ_s-range/5 and A_ss ∈ ρ_ss-range/7 are correct simplex moments.
  - Table export checks strict Arb containment of every binary64 endpoint pair.
  - Ω_min is attained at (h,L) = (0,0) (T_L < 0 and p_T > 0) and certified by `radial` with 32,768 monotone rectangles.

### 3.3 Arithmetic safety
- No `assert` exists anywhere. All conditions use `need` (C++), `check` (Arb Python) or `require` (integer replay), so they survive `-DNDEBUG` and `python -O`. `__FAST_MATH__` is rejected at compile time.
- Rounding mode is checked at every entry. FE_INVALID, FE_OVERFLOW and FE_DIVBYZERO are tested after every worker task and at exit.
- Division requires a positive lower bound, and `root` requires a nonnegative upper bound.
- Padding is 2^-51\|z\| + 2^-280 per elementary operation, which exceeds the 2^-53 rounding error plus the padding computation.
- Exports round up to 2^-36.

---

## 4. Computational attacks

### 4.1 Full proof replay on the snapshot
`WORKERS=8 bash verify/reproduce.sh proof` with Apple clang 17.0.0, python-flint 0.9.0 and Python (miniforge). Log: `scratch/replay_proof.log`.
- Package hashes PASS, and `constants.py` PASS.
- New Arb profiles, twist, Sturm and tables at 160 and 224 bits. `arb.log` is identical to the archive.
- Regenerated binary inputs match `logs/inputs.sha256` (8/8 OK).
- All six C++ stages at both precisions, then `total.py`, then `check_sums.py`: **PASS**.
- `reject.py`: all 80 damaged cases rejected.
- **Every raw export (`*.txt`) and final ledger (`cells*.tsv`, `tail*.tsv`) at 160 and 224 bits is byte-identical to the archive.** "PASS proof", exit 0.

### 4.2 160-bit vs 224-bit
The raw exports agree byte for byte across precisions (apart from the precision tag), and the final ledgers are identical. In my exact assembly the 2,596 exact cell values and all tail and degree quantities are identical at both precisions.

### 4.3 Third independent exact-rational assembly (`scratch/assembly3.py`)
- Written from the C++ output statements and the paper only. It imports nothing from the package.
- Uses `fractions.Fraction`.
- Upper bounds: log 2 from Σ 1/(k2^k) with an explicit tail bound, log 4096 ≤ 12·log2_hi, log ℓ ≤ 19·log2_hi. The lower bound for √ℓ is the exact floor (724), not 700.
- It rebuilds the 2,596 cells per star and checks contiguity over (0,64] in 1/8192 ticks, the far schedule, the slow maximum < 3/16, ε₀ < S, the trace flags and the ordinary pass headers.
- It also checks (cut) at 64, the corollary scaling at ℓ = 3, 4, 10 and 1000, the geometry side conditions, κ < 3/4 for a ≤ 5/16, and both degree tests.
- Result: **PASS** for both stars and both precisions. Output: `scratch/assembly3_archive.out`.
- Certified geometry maxima:

| Quantity | Bound | k=3/2 | k=2 |
|---|---|---:|---:|
| p_K/p_T | < 0.45 | 0.38919 | 0.44051 |
| B·max(G₁,G₂) | < 1/2 | 0.43056 | 0.45346 |
| sup g*/g₀ | < 3.2 | 2.62191 | **3.18314** |
| κ | < 1 | 0.84487 | 0.92834 |
| 1/p_T | < 132 | 69.763 | **130.257** |

  For k=2, sup g*/g₀ is within 0.53% of its cap and 1/p_T within 1.3%.

### 4.4 Compiler variants (all 14 raw exports at 160 bits, on the replay's binary inputs)
Script: `scratch/variants.sh` (and `variants_src.sh` for GCC). Each variant recompiles all six drivers from the snapshot sources. It reruns degree, infinite, slow, traces, ordinary-low, ordinary-kinetic and far for both stars at 160 bits, and byte-compares each export with `logs/160`. Summaries: `scratch/variants/<name>/summary.log`. The variants omit the production warning flags `-Wall -Wextra -Werror`, which do not affect code generation.

| Variant | Flags | Result |
|---|---|---|
| production (replay) | clang++ -O3 -ffp-model=strict -ffp-contract=off -DNDEBUG | 14/14 identical (§4.1) |
| clangNoNDEBUG | same, without -DNDEBUG | **14/14 IDENTICAL** |
| clangO0 | clang++ -O0 -ffp-model=strict -ffp-contract=off -DNDEBUG | **14/14 IDENTICAL**. Six stages ran in the sequential loop; far150 and all k=200 stages ran in parallel from the same -O0 binaries (`variants/clangO0_par/`). |
| clangStrictFMAon | clang++ -O3 -ffp-model=strict **-ffp-contract=on** | **14/14 IDENTICAL** |
| gccO3 | g++-16 -O3 -ffp-contract=off -frounding-math -DNDEBUG (renamed `beta`, FS-1) | **14/14 IDENTICAL** |
| gccO3_fpfast | g++-16 -O3 **-ffp-contract=fast** -DNDEBUG (renamed `beta`) | **14/14 IDENTICAL** |
| gccO3 (unmodified source) | g++-16 … | **COMPILE FAIL**: `reference to 'beta' is ambiguous` (FS-1) |
| clangFMAon | clang++ -O3 -ffp-contract=on (no strict model) | degree and inf identical. slow, trace, low, kin and far **abort** with "FAILED floating exception" and write no file (fail-safe). |
| clangFMAfast | clang++ -O3 -ffp-contract=fast (no strict model) | degree, inf and trace identical. slow, low, kin and far **abort** as above (fail-safe). |

Two conclusions follow.
- The certified ledgers are insensitive to optimization level, to assertions, to FMA contraction and to the GCC/clang compiler, provided the build actually compiles.
- Without the strict FP model, the clang -O3 builds raise an IEEE exception flag, and the package's `fetestexcept` guard refuses to emit any output. I did not investigate which operation raises the flag. Clang's default model does not preserve exception-flag semantics, so speculative or vectorized evaluation is the likely cause. The guard is fail-closed, so no unsound ledger can come out of a mis-configured build.

### 4.5 Source mutants (`scratch/mutants.py`, outcome per stage and star)
Method (`scratch/mutants.py`, output `scratch/mutants.out`):
- One textual mutation per copy of `verify/*.h|*.cpp`, built with the production flags minus `-Werror`.
- The affected drivers are rerun on both stars at 160 bits.
- Outcome classes:
  - **CAUGHT**: a runtime `need` aborts.
  - **DETECTED**: the build runs but some export differs from the archive.
  - **SILENT**: every export is byte-identical.
- `scratch/mutant_direction.py` (→ `mutant_direction.out`) counts, for each DETECTED export, the numerators that went down versus up.
- `scratch/mutant_assembly.py` (→ `mutant_assembly.out`) overlays the mutant exports on the archive and runs my exact assembly.

| Mutant (location) | Kind | Outcome | Direction of change | Exact assembly on mutant exports |
|---|---|---|---|---|
| `G_dir_swap` g* corner order (geometry) | wrong-direction monotone | **CAUGHT** "monotone interpolation" (both stars) | — | — |
| `h_dir_swap` h corner order | wrong direction | **CAUGHT** (both) | — | — |
| `LU_dir_swap` P, U corner order | wrong direction | **CAUGHT** (both) | — | — |
| `F_dir_swap` m corner order | wrong direction | **CAUGHT** (both) | — | — |
| `dg_mb_dir` M_B corner order | wrong direction | **CAUGHT** (both) | — | — |
| `polarD_dir` polar D corner order | wrong direction | **CAUGHT** (both) | — | — |
| `kappa_cap_drop` remove (log κ)_B cap | dropped safeguard | **CAUGHT** "azimuth frequency" | — | — |
| `lookup_H_dir` H Taylor range reversed | wrong direction | **CAUGHT** "empty intersection" (inf and slow, both stars) | — | — |
| `ord_no_terminal` drop terminal cap | dropped term | **CAUGHT** "surface" (both) | — | — |
| `G_drop_topcorner` g* without top x-corner | omitted corner | DETECTED (inf, slow, far; both stars) | only down (up to 97%) | accepted (worst 0.885 / 0.938) |
| `G_drop_angle` g* without angle step | omitted corner | DETECTED (inf, slow) | only down | accepted |
| `F_low_only` m low corner only | omitted corner | DETECTED (inf, slow) | only down | accepted |
| `dg_mb_point` M_B one corner | omitted corner | DETECTED (inf, far) | only down | accepted |
| `polarD_low` polar D one corner | omitted corner | DETECTED (inf, far) | only down | accepted |
| `d0_low_only` D₀* one corner | omitted corner | DETECTED (inf, slow) | only down | accepted |
| `h_bot_only` h bottom corner only | omitted corner | DETECTED (degree both; inf150), SILENT inf200 | only down | accepted |
| `no_padding` remove 2^-51 padding | rounding | DETECTED (inf, slow, far) | down (rel. ≤ 3·10⁻⁷ in far) | accepted |
| `ord_break_always` invalid early stop | wrong logic | DETECTED (low) | only down (up to 99%) | accepted |
| `slow_surface_drop` drop surface term | dropped term | DETECTED slow150, SILENT slow200 | only down | accepted |
| `far_eps_zero` drop ε-zone value | dropped term | DETECTED (far) | only down (≤ 12%) | accepted |
| `inf_var_drop` drop positive variation | dropped term | DETECTED (inf) | only down | accepted |
| `deg_ch_point` bin by h.l only | omitted range | DETECTED (degree) | only down | accepted |
| `wave_cos_range` remove `if(a<=0&&b>=0)t.h=1` | redundant line | SILENT (far, trace) | — | — |

Interpretation:
1. **The dipole LRG-1 class is closed at runtime.** Every corner-order swap fails `need(a.l<=b.h)` inside `interp` on both stars, as do the reversed Taylor range and the dropped κ cap. So a wrong-direction monotone enclosure in Geom cannot produce output.
2. **Omitted corners and dropped terms make every exported upper bound smaller or equal and never larger.** No runtime check could see them, and the assembly (theirs or mine) still accepts every one of them with all cells < 1. These defects are excluded only by:
   - (a) the line-by-line source review (§3.1);
   - (b) independent pointwise containment (§4.7);
   - (c) regeneration from the reviewed sources to byte-identical ledgers (§4.1).

   I did all three. The three SILENT cells are explained:
   - `h_bot_only`/inf200: the h upper end is not binding at the 2^-36 export rounding.
   - `slow_surface_drop`/slow200: for k=2, capB's minimum is attained before the surface stop, or another cap binds.
   - `wave_cos_range`: the line is redundant (ES-4).

**Power of the pointwise spot check against unsafe mutants** (`scratch/spot/mutpower/`, summary in `SUMMARY.txt`). I rebuilt the §4.7 spot harness against 8 of the unsafe mutant sources and reran the containment test: 30 boxes per star, same seed, about 5,000 checks per run. The baseline is the unmutated package, which shows only the 2 known a=0 `slowbot` harness artifacts.
- **Detected:**

  | Mutant | Outside the enclosure (k=3/2 / k=2) |
  |---|---|
  | `G_drop_topcorner` | 439 / 417 points (T, Ω, sup g*/g₀) |
  | `G_drop_angle` | 55 / 73 points (T, Ω) |
  | `h_bot_only` | 163 / 160 points (h) |

- **Not detected:** `d0_low_only`, `dg_mb_point`, `F_low_only` and `polarD_low` (the derivative-type caps they feed have slack beyond the dropped corner), and `no_padding` (rounding-level).

So the independent containment test is an effective check on the primary orbit enclosures, but not on the internal derivative bounds. For those, the line-by-line review in §3.1 is the safeguard. I verified each of those four corner directions explicitly there.

### 4.6 Ledger mutants (`scratch/ledger_mutants.py`, `scratch/ledger_mutants.out`)

| Mutation | `check_sums.py` | `assembly3.py` | 160 vs 224 |
|---|---|---|---|
| far cell +0.06 (cell > 1) | reject | reject | disagree |
| slow max frequency := 3/16 | reject | reject | disagree |
| trace row deleted, low rows swapped, far schedule gap | reject | reject | disagree |
| p_K/p_T := 0.46, g*/g₀ := 3.21, κ(a ≤ 5/16) := 0.76 | reject | reject | disagree |
| tail V_N ×20 in one strip | reject | reject | disagree |
| A₂ bin +10 (safe direction) | reject (ledger mismatch) | accept (still < 1) | disagree |
| **raw numerator lowered** (low −1 unit; far −10%) | reject (only because `cells.tsv` no longer matches) | **accept** | **disagree** |

The second half of the last row is expected and important for the trust base. No assembly can detect a raw upper numerator that was lowered but stayed self-consistent. Only regeneration catches it: the 160-vs-224 and archive byte comparisons, and my replay in §4.1. The package's own guide says the same (`verify/AUDIT.md:108`: "The assembly verification shares the mesh enclosures with `total.py`. Regeneration and mathematical review are needed to validate those enclosures.").

### 4.7 Independent spot checks of the Geom/Wave enclosures (`scratch/spot/`)
- `spot.cpp` links the package's own `orbital.h` and prints its enclosures for chosen 64×64 boxes at NT=256:
  - h, T, Ω, κ, p_T, p_K, ∂_{log a}(2κ−1), ∂_{log b}(2κ−1), slowbot, sup g*/g₀, avg(a/r);
  - and, for each of (0,2), (1,0), (2,−2), (1,2), (−1,2): the E_f bound A, the **signed primitive J_f(b)** enclosure, the C₁ `rate` and the Q `shift`.
- `spotcheck.py` evaluates the same quantities pointwise with my blind float code. It uses the exact sup E_f, finite-difference derivatives in B and log a, and a 6001-point smoothstep x-grid. Points are sampled at clipped corners, centres and random admissible interiors (h ≥ 0, a ≤ b).
- Boxes: 120 in total, 60 per star, structured (centre strip, near-radial, diagonal, near-surface) plus random.
- **Result: 15,232 containment checks with no violation.** The only four flags are a harness artifact: my code clamps a to 2·10⁻⁵ at an a=0 corner, where the package correctly gives ν(−1,2)=0.
- Tightness (minimum relative distance of a sample to the nearer endpoint):
  - T, Ω and κ: 3–7·10⁻⁴ of width (corner-attained, as expected for monotone enclosures);
  - sup g*/g₀: 4·10⁻⁵ relative;
  - E_f bound: ≥ 0.7% above the exact sup;
  - J_f(b): ≥ 2%.
- Outputs: `scratch/spot/spot150.out`, `scratch/spot/spot200.out`.
- **30-digit reference (`scratch/spot/hiprec.py`, `hiprec.out`).** For 6 orbits per star (centre, mid, near-radial near-surface) I computed h, T, Ω and κ in mpmath at 30 digits. This uses my own Lane–Emden Taylor ODE and Gauss–Legendre quadrature in the smooth angle.
  - All 24 values lie inside the package's box enclosures.
  - The float reference used above agrees with the 30-digit values to ≤ 1.5·10⁻⁸ in all cases except T at the near-radial orbit (a,b) = (0.13, 7.91), k=2, where it agrees to 3.8·10⁻⁵.
  - Every agreement is ≥ 3 orders of magnitude below the enclosure margins, so the containment margins above are meaningful.

---

## 5. Findings

Classification:
- **F** — fatal: the claim fails.
- **SG** — substantive gap: an unproved step that some certified number depends on.
- **LRG** — local rigor gap: a non-rigorous step with ample numerical slack, fixable locally.
- **FS** — fixable slip: an error with no effect on a certified number.
- **ES** — editorial or presentation.

| ID | Class | Location | Finding |
|---|---|---|---|
| FS-1 | FS | `verify/ordinary.cpp:4` (`double beta,tau;`) with `using namespace std` (`geometry.h:15`) | The package does not compile with GCC 16 / libstdc++. In C++17, `<cmath>` declares `std::beta`, so every use of `beta` is ambiguous. The documented build therefore works only with clang/libc++, which does not provide `std::beta`. AUDIT.md (line 30) names Apple Clang 17.0.0 as the reference compiler but does not say that libstdc++ is unsupported. It has no soundness effect. With a word-boundary rename (`beta`→`beta_ord`, 5 lines) GCC builds, and its results are in §4.4. Suggested fix: rename the variable, or drop `using namespace std`. |
| ES-1 | ES | `paper/infinite.tex`, near-resonance paragraph | Absorption gives E_f ≤ (1/2 + 1.2√C_j)s_* when half of E_f is absorbed. The stated (1 + 1.2√C_j)s_* is valid but looser than necessary. Similarly √3 is used where m_ℓ = 5 allows √5, and /16 in (piece) where /64 holds. All are conservative. |
| ES-2 | ES | `paper/degree.tex`, negative-index count | For g > 17/20 the bound k' ≤ j follows from counting n ∈ {−j+1,…,−1}, not from L_c < 3. A one-line clarification would help, since L_c < 3 is the tightest profile check (k=2: 2.99011). |
| ES-3 | ES | `verify/infinite.cpp:76` | Accepts `NWORK ≤ 16`, but `read_table` (`geometry.h:53`) then rejects anything above 12 ("mesh settings"). Harmless inconsistency. |
| ES-4 | ES | `verify/orbital.h:13` | `if(a<=0&&b>=0)t.h=1;` is logically redundant: removing it is a silent mutant, §4.5. Harmless. |
| ES-5 | ES | `verify/AUDIT.md:63` / appendix "Precision and replay" | The production flags are listed and the appendix requires "strict round-to-nearest arithmetic without contraction". The guide could add one sentence: without `-ffp-model=strict`, the clang -O3 builds raise an IEEE flag (cause not traced) and the drivers abort (§4.4). This is fail-safe, but a replayer trying plain `-O3` would otherwise see unexplained failures. |
| ES-6 | ES | `paper/main.tex`, `geo`/`tw` | Several certified side conditions are tight for k=2 and are worth flagging as such in the text: sup g*/g₀ = 3.1831 vs 3.2; 1/p_T = 130.26 vs 132; C²√A(C) = 2.99011 vs 3; Ω_min = 0.12872 vs 1/8. They are interval-certified, so this is not a gap. |

**No F, SG or LRG findings.** In particular there is no analogue of the dipole LRG-1 (wrong-direction monotone corner enclosure) anywhere in the geometry, slow, ordinary, far, infinite or degree code paths.

---

## 6. Result-by-result table

| # | Result (paper) | Blind math | Code audit | Replay / 160=224 | Independent assembly | Spot checks / variants / mutants | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | Response identity (resp), Parseval, static 9/20 (Sturm) | ✓ (N1) | ✓ `sturm.py` | ✓ | n/a | static const 0.4417/0.4371 float | **Accepted** |
| 2 | Orbit formulas, Jacobian, (reg)/(polar), Ω ∈ (1/8, 2/√3], κ ∈ (1/2,1) | ✓ (N2, b3, b4) | ✓ | ✓ | Ω, κ, T, h in enclosures (§4.7) | ✓ | **Accepted** |
| 3 | Δ_L ≥ π/32 (π/16), T_L < 0 (appendix, `twist_arb.py`) | ✓ (b9, b9b) | ✓ | ✓ `arb.log` identical | n/a | float curvature ranges inside margins | **Accepted** |
| 4 | (geo) p_T > 1/132, p_K < 0.45p_T, BG < 1/2, g*/g₀ < 3.2 | corner limits ✓ | ✓ | ✓ | ✓ (exact; tight for k=2) | p_T, p_K, g*/g₀ contained | **Accepted** |
| 5 | (0,3/16]: slow (−1,2) + ordinary + 81/160 | ✓ (N3, slow path) | ✓ `slow.cpp`, `ordinary.cpp` | ✓ | ✓ 0.907977 / 0.922345 | ideal 0.561 / 0.557 | **Accepted** |
| 6 | [3/16,9/8]: traces + rank-16 + HS + Gram | ✓ | ✓ `traces.cpp`, `basis.h`, `static.py` | ✓ | ✓ 0.862535 / 0.937749 | J_f contained | **Accepted** |
| 7 | [9/8,2]: kinetic τ=1/4 | ✓ | ✓ | ✓ | ✓ 0.885032 / 0.911769 | | **Accepted** |
| 8 | [2,64]: (far) change of variable | ✓ | ✓ `far.cpp` | ✓ | ✓ 0.900963 / 0.941201 | ideal 0.6547 (k=2, ω=2) | **Accepted** |
| 9 | [64,∞): (cut) | ✓ (N5) | ✓ `infinite.cpp` | ✓ | ✓ 0.955281 / 0.974093 (exact logs) | ideal 0.853 / 0.867 | **Accepted** |
| 10 | Corollary ω ≥ 54ℓ, ℓ ≥ 3 | ✓ (N5) | ✓ (same constants) | ✓ | ✓ scaled terms ≤ quadrupole terms at 64 | | **Accepted** |
| 11 | Degree cutoff ℓ ≥ 2¹⁹ (Section 7) | ✓ (N6, b3, b6) | ✓ `degree.cpp`, `total.py` | ✓ | ✓ 0.282768 / 0.741153; 0.335355 / 0.857162 | A₂ ideal 11.39 / 13.10; tests monotone in ℓ | **Accepted** |
| 12 | Theorem 1.1 as stated | — | — | — | — | — | **Accepted** (open range 3 ≤ ℓ < 2¹⁹, ω < 54ℓ correctly disclosed) |

---

## 7. Relation to the authors' own checks
The package's `check_sums.py` is an integer replay of the *assembly*. My `assembly3.py` independently reproduces it with stricter log bounds and the exact √ℓ floor.

The `reject.py` cases cover ledger corruption. My source mutants (§4.5) and compiler variants (§4.4) cover what those do not: the enclosure code itself. Together with the line-by-line review (§3) and the pointwise containment checks (§4.7), they test the orbit enclosures independently.

---

## 8. Trust base

Correctness of the claims rests on the following. Each item lists what I verified.

1. **Arb / python-flint 0.9.0 (160 and 224 bits).**
   - Used for: Lane–Emden Taylor tube; R, C; table enclosures; twist curvature; Sturm static comparison; radial period; J(x) moments; final Arb totals.
   - Mitigation: two precisions agree byte for byte in every downstream ledger. My independent SciPy profile agrees with the package's Arb balls in `logs/160/arb.log`:
     - R = 6.8968486194 / 9.5358053442 (Arb: 6.896848619377 ± 5e−19 / 9.535805344245 ± 4e−19);
     - C = 3.64958694 / 4.87846047 (Arb: 3.64958693635 / 4.87846046991);
     - the static constants and Ω_min also agree.
2. **IEEE binary64 hardware and Apple clang 17 under `-ffp-model=strict -ffp-contract=off`.**
   - Correctly rounded +, −, ×, ÷, √; no contraction or reassociation.
   - Mitigation: padding 2^-51\|z\| + 2^-280; runtime rounding-mode and exception checks; −O0 and asserts-enabled builds; the GCC 16 build (§4.4).
3. **The analytic lemmas of the paper.** All were re-derived blind (§2.2). The most delicate are:
   - the response/trace identity for weak L² eigenmodes (vanishing orbit coefficient on resonances);
   - the apsidal curvature lemma behind Δ_L ≥ π/32 and T_L < 0;
   - the periodic integration lemma;
   - the Section 7 localization (loc) and counting arguments.
4. **The C++ enclosure code.**
   - Line-by-line review: §3.
   - Independent pointwise containment: §4.7, 15,232 checks.
   - Mutation sensitivity: §4.5. Direction errors abort at runtime. Omitted corners lower outputs and pass every assembly. The pointwise test catches them for g*, T, Ω and h, and the review covers them for D₀*, M_B, m and the polar D.
   - Regeneration identical to the archive: §4.1.
   - The archived raw numerators are *not* independently verified by any assembly (§4.6). They are trusted through regeneration, which I performed.
5. **Not trusted and not needed:** `scan.py`/`diagnostic.py` (exploratory only), the static-basis eigensolver and rotations (proposals re-verified in intervals), and floating-point `atan2` (proposals certified by sine-table cross products).

---

## 9. End-of-audit integrity
This check was run at `2026-12-18T04:04:18Z` on the **original** package `recurrence/quadrupole_embedded_exclusion/`, not on the snapshot. It is also logged in `scratch/blind_timeline.log`.

| File | Required SHA-256 | Observed at end |
|---|---|---|
| `PACKAGE.sha256` | 7c577d41528ff715401d698d6437757ae0722688442089558db11a9ac78d4a79 | 7c577d41528ff715401d698d6437757ae0722688442089558db11a9ac78d4a79 ✓ |
| `paper/main.tex` | f20b68637ac354ab5c7abca81361df94ebbc5b3b206a67b6f325609e68f7a102 | f20b68637ac354ab5c7abca81361df94ebbc5b3b206a67b6f325609e68f7a102 ✓ |
| `paper/main.pdf` | 3e2b0eda984466398f095f384551b103017c0c6bb6cef54309ef838ddbf97d4a | 3e2b0eda984466398f095f384551b103017c0c6bb6cef54309ef838ddbf97d4a ✓ |

- `shasum -a 256 -c PACKAGE.sha256` reports **126/126 OK** and exits 0. The manifest has 126 entries.
- The package holds 127 regular files: the 126 listed plus `PACKAGE.sha256`, so there are **zero unlisted payload files**.
- The only empty directory, `verify/work/`, predates the audit (mtime 2026-12-17T23:58:59Z; audit start 2026-12-18T01:08:40Z).
- `find -newermt 2026-12-18T01:08:00Z` over `nonlinear_3d_damping/`, excluding this audit directory, returns **no files**. Nothing outside this directory was written during the audit.

The package is unchanged from start to end of the audit. All replays, variants and mutants ran on `scratch/snapshot/`. I ran no git, GitHub, network or research-handoff registry commands, and updated no registry.

---

*Auditor: Claude Opus 5.5. Blind/unblind protocol, hashes and post-freeze results: `scratch/blind_timeline.log`. Every number in this report can be regenerated from the scripts in `scratch/`.*
