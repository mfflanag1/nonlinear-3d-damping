# Independent blind referee audit of `recurrence/high_degree_cutoff_sharpening/` (angular degrees ℓ ≥ 3, k = 3/2 and 2)

**Object:** `recurrence/high_degree_cutoff_sharpening/`, the paper "Angular degrees three and higher" (draft dated 17 Dec 2026) and its `verify/` package.
**Date:** 18 December 2026, 11:11–13:41 UTC.
**Auditor:** Claude Opus 5.5 (`claude-opus-5-5`), acting as an independent cross-model hostile referee. I did not write any part of the package.

**Isolation:**
- I wrote only this file, `REVIEW_DIPOLE_V2.md` (Part 2) and `scratch/`.
- Every package directory was treated as read-only. All replays, variants and mutants ran on the copy `scratch/snapshot_high/`.
- I ran no git, GitHub, network or research-handoff registry commands, and updated no registry.
- The blind protocol (STEP 1B) is documented with SHA-256 freezes in `scratch/blind_timeline.log`.

---

## 0. Verdict

**Theorem 1.1 is supported as a computer-assisted result.** For k = 3/2 and 2, every ℓ ≥ 3 and every real ω > 0, I found no gap in the analytic argument and no wrong-direction enclosure in the interval implementation.

- Every certified number I could recompute independently, I reproduced exactly.
- Every number I could only estimate independently lies on the correct side of its certified bound.

The support is conditional on the trust base in §7. The main item there is the C++ binary64 orbit-enclosure layer. I reviewed it line by line, checked it per box against an independent float model, and checked it against 30-digit orbits in 16 boxes and at 32 box/angle pairs. It is not duplicated by a second rigorous implementation.

| Class | Count | Items |
|---|---|---|
| Fatal (F) | 0 | none |
| Substantial gap (SG) | 0 | none |
| Locally repairable gap (LRG) | 0 | none |
| Formula/sign slip (FS) | 0 | none in the paper, the code or the ledger formulae |
| Exposition/scope (ES) | 7 | ES-1 … ES-7 in §5 |

**Headline checks:**
- **Integrity pin.** All three hashes match at start and end, with 82/82 manifest entries OK and zero unlisted files (§1).
- **Blind phase.** No error was found.
  - The blind float maxima lie 20–60% below the certified maxima. Cell by cell, every certified value is at least 1.07 times the blind value (§4.5).
  - The worst ideal degree-3 bands coincide with the paper's least-multiplier bands, [109,110]/256 and [112,113]/256 (§2).
- **Full replay on the snapshot.** `PASS full` in 12 min 39 s. The ledgers are byte-identical to the archive at both precisions, and the rebuilt PDF is bit-identical to the pinned `cd5839f4…` (§4.1).
- **Third, independent exact-rational assembly.** I wrote it from the paper's statements, in exact Fractions. It imports no package code and is structured differently from `assemble.py` and `check_sums.py`. Note that I had already read both of those during the source audit.
  - It passes on all 374,392 + 517,704 radial intervals (both endpoints), every degree 3..10 and the uniform ℓ ≥ 11 block.
  - It reproduces every table value and both closest margins: 5.746727e-5 at ℓ=3, band [190,191]/256, cell [369,370]/128 for k=3/2, and 5.304244e-5 at band [177,178]/256, cell [292,293]/128 for k=2 (§4.4).
- **Compiler variants.**
  - GCC 16 -O3 gives byte-identical ledgers for both stars.
  - clang -O3 with `-ffp-contract=fast` (1254 FMAs in the binary) gives an identical ledger for k=3/2. For k=2, 3 of 1,831,500 exported integers differ by ±1 unit of 2^-32, and that ledger still passes. Details in §4.2.
  - clang -O0 gives byte-identical ledgers for both stars.

---

## 1. Integrity pin (STEP 1A)

| Object | Pinned SHA-256 | Start (11:11:10Z) | End (§8) |
|---|---|---|---|
| `PACKAGE.sha256` | `5e7ea5d8c79b0e2671f5f370ef23547edaa3bd7270c440e1e7f3d5cc6b3fbc6e` | match | match |
| `paper/main.tex` | `1ac05dd73430479cf7a11347f296a404b581854b5cb06fca034c7051aa7d1256` | match | match |
| `paper/main.pdf` | `cd5839f4f5da25645209f39928d59b9bd8b165578bc52e42f85c7dd3e195a5cd` | match | match |
| `shasum -a 256 -c PACKAGE.sha256` | 82 entries | 82/82 OK | 82/82 OK |
| Files on disk not in the manifest (excluding `PACKAGE.sha256`) | — | 0 | 0 |

The snapshot `scratch/snapshot_high/` (`cp -Rp`) verified 82/82 OK before use. Listings are in `scratch/pin_found.txt` and `scratch/pin_listed.txt`.

---

## 2. Blind phase (STEP 1B)

**Protocol.**
- From 11:11:10Z to 12:27:50Z I read only `paper/main.tex` and its `\input` files.
- At 12:27:50Z I froze `scratch/blind/blind_notes.md` (SHA-256 `5eab46ef…4b90969`), together with all blind scripts, outputs and `.npz`/`.npy` data. Thirty hashes are logged in `scratch/blind_timeline.log`.
- Only then did I open STATUS.md, HANDOFF.md, `verify/AUDIT.md` and `verify/*` (12:27:57Z).

### 2a. Re-derivations by hand (blind_notes §A)
- **Response identity.**
  - (n,j)/(−n,−j) pairing gives 2ν²/(ν²−ω²).
  - Frame average gives γ_j = |Y_ℓj(π/2,0)|²·4π/(2ℓ+1).
  - c = p/(2√2 B(k,3/2)) = 8π²k c_*.
- **γ_j identities.** Σγ_j = 1 and Σj²γ_j = Λ/2, checked by hand for ℓ = 1, 2 and in code to 1e-16 for ℓ < 40 (b8).
- **Lemma 3.1.** The identity V′ − 2ηV²/J = J{(2η+4ηK+(log J)′)(D−K) + 2ηK(1+K) − K′} holds exactly. Jump directions and the pole limit V|f|² → 0 are as stated.
- **O ray.**
  - η ≥ Bp_b for j ≤ 0 and for n ≥ −m_j with δ = m_j/j.
  - (log M)′ = L₀ − qBU/h, verified term by term from M ∝ T h^q B(B−X)PU.
  - 4ηK ≥ C_O + qBU/h and K′ ≤ (Z/h)BU/h ≤ 2ηK² hold, using Z ≥ Ub_O/2.
  - Surface terminal bound: D_ω ≤ Z/h.
- **N ray.**
  - v = XP/(BU), (log L)′ = −gP/D₀*, and (log M)′ ≥ −2 + 4X/(B−X) via 2P ≤ H(X).
  - (log J)′ + 4ηK ≥ L_N(g).
  - Terminal bound: D_ω ≤ N/(2abg) ≤ K.
- **Parseval.** α is even and β is odd under reflection, which cancels the cross term. Costs are common to ±j, which justifies doubling γ_j for j ≠ 0.
- **Uniform ℓ ≥ 11.** The only j dependence is j², so 𝓑(Λ)/Λ is maximal at Λ = 132.
- **Radial square.** e r²|ψ′|² + Q|ψ|² = e|rψ′ − zψ/e|² + {Q − z²/e − (rz)′}|ψ|² + (rz|ψ|²)′. With z piecewise linear, e(Q − (rz)′) − z² is concave on each cell, so the endpoint tests suffice. The exterior Dirichlet energy is (ℓ+1)R*|ψ(R*)|², which gives z(R*) > −τ(ℓ+1).
- **Counts.**
  - 3532/4 = 883 groups and ⌈4883/4⌉ = 1221 groups.
  - Bands: 193 + 7·33 = 424.
  - Intervals: 883·424 = 374,392 and 1221·424 = 517,704, matching the paper.

### 2b. Blind float falsification
All scripts are in `scratch/blind/`. Lane–Emden is solved with DOP853 at rtol 1e-13. Orbit quantities use a spectral full-period trapezoid on a uniform ζ grid. Formulas were validated against finite differences (b2).

| Check | k = 3/2 | k = 2 |
|---|---|---|
| R; A(R) > 1/512 | 6.896849; 6.15e-3 | 9.535805; 2.18e-3 |
| C < 5; C²√A(C) < 3 | 3.6496; 2.6048 | 4.8785; **2.9901** (0.3% margin) |
| sA, −H′/H, H″/(−H′), −sH′/H | 0.561, 0.450, 0.603, 1.842 | 0.503, 0.525, 0.730, 1.739 |
| H > 0, H′ < 0, H″ > 0, H‴ ≤ 0 | yes | yes |
| Strips/boxes | 468 / 221,827 (exact) | 625 / 401,844 (paper 401,878; see §4.3) |
| Ω range; Ω(0,0) > 1/8 | [0.2127, 1.15470]; 0.212672 | [0.12882, 1.15470]; **0.128726** (3% margin) |
| κ range | (0.5, 0.836] | (0.5, 0.920] |
| Δ_L/π range; max \|T_L\|/(πL) | [0.130, 0.319]; 0.286 | [0.152, 0.298]; 0.237 |
| min p_b over δ ∈ {0, m_j/j, 3/10, 19/64}; min(L₀ + 2Bp_b) | 0.0278; 2.99 | 0.0153; 3.06 |
| Tail N frequencies | ℓ=3: max 1/√3 < 3/4; ℓ≥4: max √3 < 2 | same |

**Ideal coefficients vs certified.** "Ideal" means the paper's construction evaluated with point values. A certified bound below its ideal would expose a bug; none is.

| Case | ideal max 𝓐 | certified 𝓐 | ideal max 𝓑 | certified 𝓑 |
|---|---|---|---|---|
| ℓ ≥ 11, k=3/2 | 0.4973 | 0.75955 | 79.89 | 119.174 |
| ℓ ≥ 11, k=2 | 0.4968 | 0.79342 | 78.35 | 118.600 |
| ℓ = 3, k=3/2 | 0.4978 | 0.61270 | 13.45 | 16.897 |
| ℓ = 3, k=2 | 0.4732 | 0.58779 | 12.24 | 15.468 |
| ℓ = 4, k=3/2 | 0.3897 | 0.48528 | 13.13 | 17.704 |
| ℓ = 4, k=2 | 0.3685 | 0.46305 | 11.76 | 14.741 |

- In degree 3 the ideal 𝓑 exceeds 12τ on bands near [108,113]/256 for both stars. The pointwise test therefore fails even ideally, which confirms that the radial multiplier is needed.
- With ideal coefficients, the extremal Riccati solution gives z(R*) ∈ [2.50, 2.98] for ℓ = 3 and ≥ 3.73 for ℓ = 4. The requirement is > −τ(ℓ+1).

**Blind verdict (frozen):** no F or SG in the paper. Open item for unblinding: the k=2 box count (resolved in §4.3).

---

## 3. Line-by-line source audit (STEP 1C)

I read every source in `verify/` line by line: 2099 lines of C++, Python and shell.

**Rounding and checks:**
- `need()` is a plain function that calls `exit(EXIT_FAILURE)`; it is not `assert`.
- `#error` blocks `__FAST_MATH__`.
- Python checks raise `ArithmeticError`, and there is no `assert` in any package script.
- `-DNDEBUG` and `python -O` therefore disable nothing (confirmed by `ndebug.sh`, §4.9).

| File | Items verified | Result |
|---|---|---|
| `geometry.h` (268) | **Rounding:** `hi`/`lo` widen by 2^-51\|x\|+2^-280 after RN. `I` ops; `root`; directed `add`/`mul`/`divu`. **`lookup`:** Taylor with an H-range remainder; H and −H′ decrease. **`slope`:** intersected with the W′ range. **`Ends`:** L = P, U = U; recurrences (d−U)/k, (e−d)/k, (U−e)/j, (L−d)/j; `D0`, `mb0`. **`Geom`:** h by interpolation of corner chords; L, U, d0 corners; panel g and F corners; κ = ½ + abF/(2NT); dbT; polar dbK = d_a/(4PN·κ) with cap. `ratio_up` is the box supremum. | Sound. Confluent branches: ES-4. Unused fields: ES-3. |
| `local.h` (91) | **Panels:** G_a = arate·X and G_b = 2B·rate. **Time weights:** w = G/total, so Σw ≈ 1 by T = (π/NT)Σg. **Ḡ_b:** 2B·p_T. **x_i:** primitive × T/(2g); prefix ∩ suffix with a [0,1] panel fraction (the exact total is 0). **R_i, F_i:** formulas match intervals.tex. **κ_i:** κ_a = (Σd_a/π) ∩ (a_k/2), and κ_b likewise ∩ 2Bκ·dbK. **Endpoint caps:** 1+o_i, g_rel(½+πo_b/2)+πκD_b, and the F_a cap. **N:** v·cap_b + cap_a. **Sectors:** 32 in t, max over every intersecting panel. | Sound. |
| `curve.h` (96) | **Moments:** six of H(c+t(s−c)), each monotone in both nodes (alternating signs through H‴, ES-7). Corner hull at (i,j),(i+w,j+w); near-confluent hulls for \|d\| < 0.02. **Curvature:** 2A_sN + 3AG − 2(y−h)G_s. **Halves:** separate minima on each side of the centre, averaged, then minimized over possible centre tiles. | Sound. |
| `mesh.h` (115) | **Plans:** {0,19/64}, {j, m_j} = table. **p_b:** 2(p_T − κp_K/(κ−δ_O)) with δ_O = m/j; `need(pb.l>0)`. **Prices:** O = b_O/B₋, Z = U·b_O/2. **Drift:** L₀ from lower-corner M_A, M_B (upper bounds, since M_i decrease in each node) and 2B/(B−X)₊. **δ_N:** (m+1)/j, with den = (κ−δ_N).h (upper). **b_N:** three lower rate bounds (curvature, direct, a ≤ 5/16). **Running envelopes:** O, Z are suffix max toward larger b; σ is prefix min from the circular end; N is the bin envelope over present and smaller strips, maxed over the box's bins. | All directions correct. |
| `bands.cpp` (174) | **Excess:** 0 below band, sentinel if ν can lie in band, else right²/(ν²−right²) at ν.l. **Sequences:** first index of each increasing ordinary sequence (±j). **N class:** n = m+1..j−1; tail requires every N ν ≤ left. **Thresholds:** lower bounds (Z/h with h upper; b_N raw ≤ envelope; g₋; 1/(a₊b₊g₊)). **Charges:** C_O O/4 + Z/h on surface boxes, the h₋ variant otherwise; L_N(g₊) lower. **Coefficients:** c_O(B−X) = b_O g₊/(2(C_O+σ)) and c_N(B−X) = b_N b₊/(2aL_N). **Cells:** I_X, I_B maxima at clamped X₊/B₋; arcsine 1/a rule on the first strip; q = 1/2 surface rule. **Accumulation:** sector cap lookup; Λ = 132 via j² = 66; nonnegative accumulation guard (1+2^-27, 2^-200); `export_up` ceil. | Sound. |
| `assemble.py` (99), `check_sums.py` (125) | **Weights:** (1+[j>0])γ_j; mass and moment identities. **Endpoint test:** (τΛ − b − t − kd)e > t² on both endpoints; exterior. **Uniform:** 𝓐 < τ, 𝓑 < 132τ. **Other:** integer denominators 1000·4^ℓ·2^32; precision identity. | Correct. Their scope is limited to the final algebra (ES-2). |
| `profile_arb.py` (257), `tables.py` (66) | **Taylor tube:** an a-priori tube (h·hull·(wt/hull)^p < 1) and the Lagrange remainder from the hull jet; Miller power recurrence. **Surface:** tail with curvature-corrected v_low; R ball < 1e-8. **Exports:** (W, W′, H, −H′) widened by 2^-50 and checked back in Arb; sine knots. | Sound. |
| `arb_pass.py`, `period_arb.py`, `sturm.py`, `twist_arb.py` | Profile inequalities (logH, A(R), R, C²√A(C)). **Period:** monotone rectangles for the radial period at (0,0); the integrand is monotone because A(R²−r²) ≥ 2y. **Twist:** test with the `2y+W′ < 0` discard rule and the 1/16 vs 1/4096 margins. **Sturm:** index check. | Sound. |
| `spot.py`, `derivatives.py`, `probe.cpp`, `rate_probe.cpp` | Diagnostics only. They share `profile_arb`, not the C++ tables. | Correct as diagnostics. |
| `controls.py`, `archive.py`, `ndebug.sh`, `reproduce.sh`, `build_paper.sh`, `figure.py` | `set -euo pipefail` throughout; every PASS line comes after a successful exit. Archive comparison is byte-exact. The PDF rebuild includes the `figure.tex` cmp. | Correct. |

---

## 4. Computational attacks

### 4.1 Byte-exact full replay
**Command:** `PYTHON=python3 CXX=clang++ WORKERS=12 bash verify/reproduce.sh full` on `scratch/snapshot_high/`, launched at 12:28:14Z. The log is `scratch/high_logs/replay_full.log`.

**Result:** `PASS full` in 12:39 wall. It included:
- the interval prerequisites at 160 and 224 bits, for both stars;
- spot (18 and 22 boxes) and derivatives (32 angles);
- `PASS comparison with archived exports`;
- the integer verifier on 374,392 and 517,704 intervals at both precisions, with identical inputs;
- controls (2 exact eigenvalues, 6 false variants, 12 rejections per star, restored ledgers 883/1221);
- two clean PDF rebuilds, each with SHA-256 `cd5839f4…a5cd`, equal to the pinned `paper/main.pdf`.

### 4.2 Compiler variants (`scratch/variants/`)
Each `bands` build ran on the replay's 160-bit tables.

| Build | k=3/2 ledger | k=2 ledger |
|---|---|---|
| GCC 16 `-O3 -ffp-contract=off` | byte-identical | byte-identical |
| clang `-O3 -ffp-contract=fast` (1254 fmadd/fmsub emitted; production has 0) | byte-identical | 3 of 1,831,500 integers differ by ±1 unit of 2^-32 (max relative 4e-11). The variant ledger passes the third assembly with the production witnesses, with least margin unchanged at 5.304244e-5. |
| clang `-O0 -ffp-model=strict -ffp-contract=off` | byte-identical (1417 s) | byte-identical (1367 s) |

### 4.3 Per-box instrumentation (`scratch/instrument/`)
**Method.** `dump.cpp` includes the **unmodified** production headers, runs the production `build()` and dumps every box's certified quantities. These are κ, Ω, h, and, for three plans, b_O, Z, O, σ, b_N, N, plus the 32×5 sector caps. `compare_boxes.py` then checks the blind float values at each box's representative orbit against them (221,780 and 401,771 boxes).

**Containment.** There are **0 violations** for κ, Ω and h (two-sided), and for b_O ≥ 1/p_b, Z ≥ Ub_O/2, σ ≤ L₀+2Bp_b, b_N ≥ abg/η and N ≥ b_N. The same holds for the sector caps G ≥ g*, rb ≥ |R_b|, rn ≥ |α_N|, fb ≥ |F_b| and fn ≥ |β_N|, at every angular node.

| Quantity | Least relative slack | Median cap/value |
|---|---|---|
| κ, Ω, h | 1.4e-6 … 1.4e-5 | — |
| b_O, Z, σ | 0.85% … 1.7% | — |
| b_N | 0.26% … 0.31% | — |
| G | — | 1.007 |
| R_b | — | 1.06 |
| α_N | — | 1.15 |
| F_b | — | 1.22 |
| β_N | — | 1.22–1.25 |

**Box count (blind open item, resolved).** The k=2 mesh has exactly 34 more boxes than my blind count. Each of the 34 is the last box of a surface strip (strips 8–144, b ≈ 8.9–9.53). Its true lower-left energy is negative (−5.3e-5 … −2.2e-6), but its certified upper bound h.h ≥ 0 because the enclosure there is about 1e-4 wide. Including such boxes is conservative. No strip stops earlier than the true h ≥ 0 region.

**Certified ranges.** Over the meshes:
- b_O ∈ [4.55, 39.0] (k=3/2) and [3.90, 76.1] (k=2);
- b_N > 2.3;
- σ ≥ 2 (attained on the a = 0 strip, where B₋ = 0 caps the running minimum; conservative);
- κ.l ≥ 0.5;
- Ω.l ≥ 0.21203 / 0.12835 (> 1/8).

### 4.4 Third, independent exact-rational assembly (`scratch/assembly/third_assembly.py`)
**Method.** The script uses Fractions and imports no package code. Its formulas come from the paper's statements (the forms.tex radial test, `mom`, intervals.tex). I had already read `assemble.py` and `check_sums.py`, so the script is independent in code but not blind to them. It recomputes:
- γ_j from binomials;
- per band and cell, e = τ − Σw_j𝓐_j and Q = τΛ − Σw_j𝓑_j;
- the concave endpoint tests with (rz)′ = z_k + k(z_{i+1} − z_i) at r = kh;
- the exterior condition;
- the uniform block.

| | k = 3/2 | k = 2 |
|---|---|---|
| Endpoint inequalities | 748,784 (2 × 374,392), all > 0 | 1,035,408 (2 × 517,704), all > 0 |
| Least φ = e(Q − (rz)′) − z² | **5.746727e-5** at ℓ=3, band 190, cell 369, left endpoint | **5.304244e-5** at ℓ=3, band 177, cell 292, left endpoint |
| Uniform 𝓐 / 𝓑(132) | 0.759545 < 0.999; 119.1734 < 131.868 | 0.793414 < 0.999; 118.5994 < 131.868 |
| Least degree-3 multiplier | −2.458626 (> −2.459) | −0.865577 (> −0.866) |

**Other agreement.**
- All 36 entries of the paper's result table (main.tex:84–98) are upward roundings of the certified summaries, with gaps of 2e-8 … 1e-3 (`assembly/paper_table_check.out`).
- The 160- and 224-bit ledgers are identical apart from the header, and so are the witnesses and summaries.

### 4.5 Per-cell certified vs ideal (`scratch/assembly/cell_vs_ideal.py`)
At every radial cell of the 53 ℓ=3 bands, the 33 ℓ=4 bands and the uniform block, the certified combined coefficient is at least the blind ideal at the cell centre. The least ratios are below; no cell has a ratio below 1.

| Case | Least ratio, 𝓐 | Least ratio, 𝓑 |
|---|---|---|
| ℓ=3 (k=3/2 / k=2) | 1.16 / 1.18 | 1.07 / 1.08 |
| ℓ=4 (k=3/2 / k=2) | 1.20 / 1.20 | 1.13 / 1.12 |
| uniform (k=3/2 / k=2) | 1.28 / 1.25 | 1.43 / 1.30 |

### 4.6 30-digit orbit and angle containment (`scratch/hp30/hp30.py`)
**Method.** The script is independent of the package and of my blind code.
- Lane–Emden is solved by the mpmath Taylor ODE solver at 40 digits (tol 1e-36) from a four-term series at r = 1e-4.
- Integrals in r use the substitution r = a + (b−a)sin²u with Gauss–Legendre quadrature.
- p_T, p_K, R_b, F_b, α_N and β_N come from central differences at 1e-9. On the N ray, b(a) at fixed h is solved by Newton.

**Coverage.** Each star has 8 probe boxes, chosen across the centre, diagonal, interior and the near-surface region (b up to 5.9). The test point is the interior point (a₋ + 3/8·Δ, b₋ + 5/8·Δ).

**Results:**
- **48 probe containments per star** (h, T, κ, Ω, p_T, p_K inside the certified Arb-checked probe intervals): all OK. The least relative slack is 1.37e-5 (κ at box (64,128)).
- **64 sector-cap containments per star** (|R_b| ≤ rb, |F_b| ≤ fb, |α_N| ≤ rn, |β_N| ≤ fn at 16 box/angle pairs): all OK. Cap/value ratios range from 1.10 to 5.4.

### 4.7 Ledger mutants (`scratch/mutants/ledger_mutants.out`, k=3/2, 160 bits)

| Mutant | `check_sums` | Third assembly | Archive compare |
|---|---|---|---|
| ML0 unmodified | accept | accept | identical |
| ML1 +1 unit at the closest cell | accept | accept | **mismatch** |
| ML2 +1e-3 to combined 𝓑 at the closest cell | reject (radial polynomial) | reject (φ = −5.0e-4) | mismatch |
| ML3 𝓐 at that cell → 0.999 | reject (derivative budget) | reject (e ≤ 0) | mismatch |
| ML4 uniform 𝓐 max → ⌈0.999·2^32⌉ | reject (infinite degrees) | reject | mismatch |
| ML5 uniform 𝓑 max → ⌈0.999·132·2^32⌉ | reject | reject | mismatch |
| ML6 uniform 𝓑 max → just below 0.999·132·2^32 | reject (summary) | accept (still valid) | mismatch |
| ML7 slope z₃₆₉ −= 0.01 | reject (radial polynomial) | reject | mismatch |
| ML8 exterior slope = −τ(ℓ+1) exactly | reject (outer condition) | reject | mismatch |
| ML9 swap band rows 10↔11 in (3,1), labels kept | **accept** | **accept** | **mismatch** |

### 4.8 Source mutants (`scratch/mutants/run_source_mutants.sh`, `source_mutant_diffs_*.out`)
Each mutant weakens exactly one safeguard of the price construction. All rows are k=3/2.

| Mutant | Effect on the ledger | Consumers with production witnesses |
|---|---|---|
| MS1 drop O/Z suffix maxima (`mesh.h:98`) | 109,269 entries change (108,794 down), max rel 1.4% | accept |
| MS2 drop σ prefix minimum (`mesh.h:100`) | 1,202,678 entries down, max rel 36% | accept |
| MS3 drop N bin envelope (`mesh.h:107`) | 174,313 entries down, max rel 5.3% | accept |
| MS4 activation threshold ×4 (`bands.cpp:78`) | 1,155,877 entries down, max rel 100% | accept |
| MS5 sector G cap uses lower bound (`local.h:86`) | 1,280,009 entries down, max rel 1.4% | accept |
| MS6 uniform second moment 66 → 33 (`bands.cpp:104`) | 883 entries down (uniform 𝓑 row only; max 𝓑 119.17 → 91.38) | accept |
| MS7 first-strip arcsine factor dropped (`bands.cpp:116`) | 183,286 entries down, max rel 68% | accept |
| MS8 `need()` compiled to a no-op | ledger byte-identical (no guard fires on production data; guards are not load-bearing numerically) | — |

What this shows:
- The final-algebra consumers (`check_sums.py`, `assemble.py`, and my third assembly) cannot see wrong-direction or dropped safeguards in the price construction.
- Only the byte-exact archive comparison detects them, and the archive was produced by the same code.
- The soundness of these rules therefore rests on source review (§3, where every direction was verified) and on the instrumentation of §4.3. This is the same structural pattern as the v1 dipole audit's §7, and it is recorded as ES-2.

### 4.9 `-DNDEBUG` safety
`bash verify/ndebug.sh` on the replay gives 6/6 PASS:
- swapped-precision tables are rejected by `probe` (4 cases);
- `bands` rejects the wrong star and zero workers.

All production builds use `-DNDEBUG`, and every check is a `need()` that stays active under it.

---

## 5. Findings

There are no F, SG, LRG or FS findings. The seven notes below are all ES.

- **ES-1 (forms.tex:61, Λ-scaling sentence).**
  - **The paper says:** "Before upward rounding, the upper bound for 𝓑 on each fine cell is a sum of a nonnegative constant and a nonnegative multiple of Λ."
  - **The code never forms that split.** It accumulates the Λ = 132 total directly (`bands.cpp:104`, j² → 66), groups four cells by maximum, and rounds upward.
  - **The conclusion still holds.** If U ≥ B₀ + 66B₁ with B₀, B₁ ≥ 0, then B₀ + (Λ/2)B₁ ≤ (Λ/132)U for every Λ ≥ 132, and this survives the four-cell maximum.
  - **Suggestion:** reword to say that the exported Λ = 132 bound scales.
- **ES-2 (scope of the "independent" verifiers).**
  - `check_sums.py` and `assemble.py` (and my third assembly) re-verify only the final quadratic-form algebra on the exported integers.
  - They accept within-margin coefficient edits (ML1), a permutation of band rows (ML9; band edges are implicit in row order, `bands.cpp:95–101`), and every safeguard-weakening source mutant (MS1–MS7).
  - Only the archive byte comparison sees these, and the archive comes from the same code.
  - The paper's "Verification" paragraph is accurate ("The proof depends on the analytic inequalities and their interval implementation"). AUDIT.md readers should not take "independent integer verifier" to mean an independent check of the orbit enclosures.
- **ES-3 (dead Geom fields).**
  - `geometry.h:255–265` computes V, W, J, `wmax`, `m0`, `rel`, `ratio`, `ratio_up` and `m1`. No proof binary uses them; only `probe.cpp` exports them for `spot.py`.
  - J lacks the factor a of 2ab(B−X)PU, which is supplied by `area`. That is harmless because nothing uses the product.
  - **Suggestion:** a comment marking these fields as diagnostic-only would stop future readers from auditing them as proof inputs.
- **ES-4 (geometry.h:107–108).** `Ends::eval` returns confluent limits when j.h ≤ 1e-40 or k.h ≤ 1e-40.
  - **Why it is sound:** these branches are reached only for s equal to a mesh node (j is then the exact [−2^-280, 2^-280]), and the returned enclosures are at least 2^-51 wide relative to their size.
  - **Suggestion:** a one-line justification in the code.
- **ES-5 (p_K sign in the probe output).** The certified dbK interval has a negative lower end on central boxes, for example (64,128): [−3.2e-5, 3.07e-2].
  - This is harmless. Only the upper bound of p_K enters p_b, and positivity p_K > 0 is used analytically (rays.tex; orbits.tex:39), not computed.
  - A reader comparing `probe*.txt` with "Both are positive" may be puzzled, so a sentence in AUDIT.md would help.
- **ES-6 (k=2 box count).**
  - 401,878 includes 34 surface boxes that hold no bound orbits but have h.h ≥ 0 because of enclosure width (§4.3). This is conservative and correct.
  - It explains why a float re-derivation counts 401,844.
- **ES-7 (appendix.tex, alternating signs through H‴).**
  - **Why it matters:** the corner-hull enclosures of the six moments in `twist_arb.py` and `curve.h` need each moment to be monotone in both nodes, with the same direction in both. That requires H > 0, H′ < 0, H″ > 0 and H‴ < 0. The appendix justifies this in one sentence.
  - **I verified the recursion:**
    - A^{(k)}(s) = ½∫₀¹u^k ρ^{(k)}(su)√u du, so A^{(k)} has the sign of ρ^{(k)};
    - ρ_sss contains −p(p−1)(p−2)y^{p−3}A³/8 plus terms of the same sign when A_s < 0 and A_ss > 0;
    - p ≥ 3 gives boundedness at the surface.
  - I also confirmed the signs numerically (blind b1).
  - **Suggestion:** displaying the moment weights (b = ∫φH′, t₁ = ∫φ(1−φ)H′, f = ∫φ²H″, …) and the recursion would help a referee.

---

## 6. Result-by-result table

| # | Claim (location) | Status | Evidence |
|---|---|---|---|
| 1 | Thm 1.1: no nonzero solution for every ω > 0 and every ℓ ≥ 3, k ∈ {3/2, 2} | **Supported** (trust base §7) | §2–§4 |
| 2 | (resp), γ_j, Σγ_j = 1, Σj²γ_j = Λ/2 (response.tex) | Re-derived | §2a; b8 |
| 3 | Lemma 3.1 (rays.tex) | Re-derived | §2a |
| 4 | O ray: η ≥ Bp_b, (log M)′, K, J, c_O, surface terminal | Re-derived; code directions verified | §2a, §3 (`mesh.h`, `bands.cpp`) |
| 5 | N ray: rate (rateN), L_N, K, J, c_N, a → 0 terminal; bin envelope | Re-derived; code verified | §2a, §3 |
| 6 | Parseval with cross-term cancellation; doubling for j ≠ 0 | Re-derived | §2a |
| 7 | Orbit facts (tw), (logH), Ω > 1/8, κ ∈ (½,1), Δ_L ≥ π/32, \|T_L\| ≤ πL | Float-confirmed; Arb checks pass in replay | §2b, §4.1 |
| 8 | Mesh: 468/221,827 and 625/401,878 boxes; 3532/4883 cells | Confirmed; 34 extra k=2 boxes conservative | §4.3, ES-6 |
| 9 | Tail interfaces (every N ν ≤ left edge) | Confirmed (blind and `need` in `offers`) | §2b, §3 |
| 10 | Uniform ℓ ≥ 11: 𝓐 < 0.75955 / 0.79342, 𝓑(132) < 119.174 / 118.600 | **Reproduced exactly** | §4.4 |
| 11 | ℓ = 3..10 table (main.tex:84–98) | **Reproduced; all 36 entries are upward roundings** | §4.4 |
| 12 | ℓ = 3 pointwise test fails; multiplier needed; least multiplier > −2.459 / −0.866 | Reproduced (ideal and certified) | §2b, §4.4, controls |
| 13 | Endpoint tests on 374,392 + 517,704 intervals, exterior condition | **Reproduced by a third assembly** | §4.4 |
| 14 | Closest tests 5.746e-5 / 5.304e-5 (HANDOFF) | Reproduced exactly (location and value) | §4.4 |
| 15 | Rounding guard (1−u)^{−m} < 1+2^-27, 2^-200 subnormal cover (intervals.tex) | Verified analytically; FMA variant moves 3 integers by 1 unit | §3, §4.2 |
| 16 | Runtime checks active under `-DNDEBUG` and `python -O` | Confirmed | §3, §4.9 |
| 17 | Two Arb precisions agree exactly on the integer inputs | Confirmed | §4.1, §4.4 |
| 18 | PDF reproducible | Confirmed, bit-identical | §4.1 |

---

## 7. Trust base

1. **The C++ binary64 interval layer** (`geometry.h`, `local.h`, `curve.h`, `mesh.h`, `bands.cpp`, about 750 lines). It is the only producer of the per-box orbit enclosures and prices. I reviewed it line by line, found no wrong-direction enclosure, and backed the review with:
   - per-box float containment at all ~620k boxes (§4.3);
   - 30-digit containment at 2×(48+64) points (§4.6);
   - compiler variants (§4.2).

   It is not duplicated by a second rigorous implementation. The package's spot checks (`spot.py`, `derivatives.py`) sample 40 boxes / 64 angles in Arb but share the profile solver.
2. **IEEE binary64.** Round-to-nearest, correctly rounded `sqrt`, gradual underflow (the hardware is Apple arm64 with clang 17), and the `hi`/`lo` widening argument.
3. **Arb / python-flint** for the Lane–Emden tube, the exported balls, and the final checks in `assemble.py`.
4. **The analytic chain in the paper,** which I re-derived (§2a) including the appendix sign lemma (ES-7).
5. **Shared inputs.** Both precisions feed the same binary64 tables to the C++ layer, so their agreement is not an independent check of the enclosures. The integer verifier shares the interval exports (as the paper states).

---

## 8. End-of-audit hash pin

Taken at 2026-12-18T13:41:11Z, after every replay, variant and mutant had finished (`scratch/end_pin.log`).

| Package | `PACKAGE.sha256` | `paper/main.tex` | `paper/main.pdf` | Manifest | Unlisted / missing | Files newer than start listing |
|---|---|---|---|---|---|---|
| `high_degree_cutoff_sharpening` | `5e7ea5d8…3fbc6e` ✔ | `1ac05dd7…7d1256` ✔ | `cd5839f4…95a5cd` ✔ | 82/82 OK | 0 / 0 | 0 |
| `dipole_embedded_exclusion_v2` | `139581c8…d1b1f3` ✔ | `9e8786c3…224e72c3` ✔ | `c9b53103…06baa76` ✔ | 143/143 OK | 0 / 0 | 0 |
| `dipole_embedded_exclusion` (v1, frozen) | `fe7338b3…500ba15` ✔ | `13be9a45…c4b3f94e` ✔ | `0b590683…d1fe047a` ✔ | 128/128 OK | 0 / 0 | 0 |

Full hashes are in `scratch/end_pin.log`, and every one equals the value given in the task. No `work/` or `__pycache__` directory was created in any original.

**Isolation incidents.** Both were disclosed and reversed:
- A stray `tee /tmp/dummy_never_used` was deleted immediately.
- During a preliminary pin, six listing files were written to the system `$TMPDIR` and then deleted.

Neither was in the repository. Compiler temporaries went to the system temp directory as usual.

---

## 9. Artefacts (`scratch/`)

- `blind_timeline.log`: start pin, blind freeze hashes, unblinding and replay entries.
- `blind/`: frozen blind notes, scripts b1–b8, outputs, `grid_k*.npz` and the ideal coefficient files.
- `snapshot_high/`: package copy. `work/replay.Kve8FJJ2/` holds the full replay: 160/, 224/, a/ and b/ (PDFs), archive.log, integers.log and controls.log. `challenge.*` holds the ndebug outputs.
- `high_logs/`: `replay_full.log`, `ndebug.log`.
- `instrument/`: `dump.cpp` (production headers unmodified), `compare_boxes.py`, `compare_boxes_k*.out` (the `dump*.bin` files are large).
- `assembly/`: `third_assembly.py`, `third_{150,200}.out`, `cell_vs_ideal.py`/`.out`, `uniform_vs_ideal.out`, `ledger_diff.py`, `paper_table_check.out`.
- `hp30/`: `hp30.py`, `hp30_{150,200}.out`.
- `variants/`: `run_variants.sh`, `variants.log`, per-build binaries and ledgers, `contract_fast_200_diff.out`.
- `mutants/`: `ledger_mutants.py`/`.out`, `run_source_mutants.sh`, `source_mutants.log`, `src_MS*/`, `source_mutant_diffs_part*.out`.
- `pin_found.txt`, `pin_listed.txt`: listings for the unlisted-file check.
