# Independent blind cross-model hostile referee audit
## `recurrence/radial_embedded_exclusion/` — complete l=0 radial embedded-eigenvalue exclusion, k=3/2 and k=2

Auditor: Claude Opus 5.5 (Claude Code), 2026-12-17. This is an independent model run. It did not read
STATUS/HANDOFF/AUDIT or any `verify/` code before the blind phase was frozen (Sec. 2).
Every write went to `independent_audit_radial_embedded_20261217/` (this file plus `scratch/`). No git,
GitHub, network or registry command was run, and the research-handoff registry was deliberately **not** updated.
The package and all other directories were treated as read-only. Their hashes match at start and end (Sec. 12).

---

## 0. Executive verdict

| | |
|---|---|
| **Fatal (F)** | **none found** |
| **Substantial gap (SG)** | **none found** |
| **Locally repairable gap (LRG)** | 1 (LRG-1: Prop. 3.2 proof is a compressed sketch; the result does not depend on it) |
| **Formula/sign slip (FS)** | none found in any displayed formula I re-derived (all of Secs. 1–4, eqs. (5)–(10), (mom), (sq), (rank), (cos), the control quotient) |
| **Exposition/scope (ES)** | 9 (ES-1 … ES-9 below) |

**Theorem 1.1 (no nonzero radial mode at real ω ≠ 0, α=1, k ∈ {3/2, 2}) is accepted as a computer-assisted
result.** I found no mathematical or computational defect. The acceptance rests, irreducibly, on the
correctness of the hand-written binary64/binary32 directed-rounding layer in `verify/cover.cpp`. I
reviewed that layer line by line, replayed it byte-for-byte, and attacked it with compiler variants and
13 source mutants, but it has no second independent implementation (Sec. 11).

The certified margins (CAP worst cells 0.96520 / 0.97118) are thin as *CAP* margins. The underlying
analytic inequality, however, has about **12 % genuine slack**. I evaluated the paper's own pointwise
bounding scheme blind, by quadrature with no cell enclosures. It uses the exact surface multiplier in
place of (8), so it slightly *under*estimates the scheme. Its maximum is about 0.887 (k=3/2, at the edge)
and 0.879 (k=2, at the same cell j=330 the CAP flags). The roughly 0.09 gap at the worst cells is
enclosure overestimate, and its sign is right everywhere I sampled: CAP ≥ ideal at all 32 sampled
frequencies plus the 6 grid-converged near-edge points. The tightest is +0.0087 at k=2, j=65 (Sec. 8).

The Sec. 7 nonlinear consequence is **valid conditional on Track B Thm 1.1**. Track B is a separate,
unrefereed local draft. The radial/rotation-commutation step that links the two is correct.

Two quantitative facts the paper does not state are load-bearing (ES-2, ES-3):

* the static majorant K₀ ≤ 0.605 is needed on most of the embedded range. The direct sum alone exceeds 1
  on 400/5012 (k=3/2) and 469/5055 (k=2) cells;
* for k=3/2 the limiting radial trace (0.605 → 0.50525) is **indispensable**. Without it cell j=109
  reaches 1.0583. It only needs cos² > 0.2045, while 0.35 is certified and the float minimum is 0.4203.

---

## 1. Integrity pin (STEP 1)

Start (2026-12-17T18:40:07Z), `scratch/start_hashes.log`:

| file | pinned | observed | |
|---|---|---|---|
| `PACKAGE.sha256` | `e4ebf917c9fdd02d6e427e89c26dd756de5cde2ba765ab3e0144ecb3c43bd937` | same | OK |
| `paper/main.tex` | `e729397a4ebc50642ae3e4e8eb7745f3858f0276d177026435d7026b8c25c380` | same | OK |
| `paper/main.pdf` | `2c0af6ae372616190a5b0c044f08c1bdf626c4b4a1fa3486c034625fa931b06c` | same | OK |
| `shasum -a 256 -c PACKAGE.sha256` | 38 entries | 38 OK, 0 FAILED | OK |

No unlisted files were present (39 files = 38 + `PACKAGE.sha256`). The package was copied with `cp -Rp` into
`scratch/snapshot/`. All replays, mutations and tamper tests ran on copies. End-of-audit verification
is in Sec. 12.

---

## 2. Blind phase protocol (STEP 2)

`scratch/blind_timeline.log`:

| UTC | event |
|---|---|
| 18:40:11 | blind start; only `paper/main.tex` read (plus the cited Track B `main.tex` Thm 1.1 / Cor 4.3 / §7 for item (e)) |
| 18:47:23 | analytic derivations (a)–(e) done; independent float numerics started (`scratch/blind/*.py`) |
| 19:00:23 | blind scripts and notes **frozen with SHA-256** (hashes in the timeline log) |
| 19:00:48 | UNBLIND: STATUS.md, HANDOFF.md, verify/AUDIT.md, verify/* opened |

Three frozen-code runs finished after unblinding without any code change: `t5_parseval`, `t6_high` (k=2),
and the ideal edge refinement. `scratch/blind/BLIND_NOTES.md` is the frozen blind record.

### 2(a) Trace-constrained compression, eq. (5) — **verified**

* Linearization re-derived: (−iω+D)g = −w Dψ, with w = c_*k h^{k−1}. Harmonic solution
  g_n = −w nΩF_n/(nΩ−ω). Pairing ±n gives the multiplier 2/(1−(ω/nΩ)²), and Poisson gives ‖f‖² = αK_ω[f]
  with the right sign. The n=0 component vanishes since −iωg₀ = 0.
* M = 8π²c_*k = p/(2√2 B(k,3/2)) re-derived. The phase measure 4π²T dh dλ, dh dλ = aJ da db with
  J = 2b(B−X)LU, and −∂_b h = bU were all re-derived from the turning equations.
* F_n by parts: (1/π)∫ψcos nθ dθ = −(1/nπ)∫f v_{b,n} dr. Checked.
* Necessity of the traces: for g ∈ L²(dz/w), the factor (nΩ−ω)⁻² is transversally non-integrable at an
  interior resonance (T_B > 0 supplies the transverse coordinate, h^{k−1} > 0 in the interior), and
  F_n is continuous there. Hence F_n = 0.
* **Logic.** The exclusion uses only the scalar identity ‖f‖² = K_ω[f] for the mode itself. That
  identity converges absolutely by Cauchy–Schwarz against the phase norm and Parseval (10). Dropping all
  negative-multiplier terms and bounding the positive ones by c‖f‖² with c < 1 forces f = 0, and the
  level-set argument then gives g = 0. Negative eigenvalues, non-injectivity of the trace map, and even
  Z_ω = {0} are all irrelevant. **Prop. 3.2 (compactness) is therefore not load-bearing** (ES-1, LRG-1).

### 2(b) Lemma 3.1, fixed-pericentre ordering and linear pole cancellation — **verified**

* θ_b ≥ θ_z: P(s) = (s−X)(W[X,B]−W[X,s]) increases in B, and T increases in B. The CDF identity
  ∫(θ_b−θ_z)dr/r² = π(⟨1/r⟩_b − ⟨1/r⟩_z) holds (F(a)=0, 1/r→0 at ∞).
* At fixed φ the unnormalised weight D₂^{−1/2} increases with the last node, because D₂ decreases in
  every node. With T_z = T_b/d this gives ⟨1/r⟩_z ≥ d⟨(r²+(Z−B)t)^{−1/2}⟩_b. The tangent inequality then
  applies, together with d(Z−B) ≤ (1−d)T_b/ℓ, which follows from T_z − T_b = T_b(1−d)/d ≥ ℓ(Z−B).
* |sin v − sin w|² ≤ 2(1−cos(v−w)) ≤ 3|v−w|/2. The minimum of 3s/4 − 1 + cos s on [0, 8/3] is at
  π − arcsin(3/4) = 2.2935 with value 0.0587 > 0; at s = 8/3 the value is 0.111, and for s ≥ 8/3 the bound
  is trivial. All constants combine to G_b(ℓ) exactly as stated.
* Pole cancellation: n(1−d)G/(n²(1−d²)) = G/(n(1+d)). The paired bound is legitimate because only an
  upper bound per orbit is used, min{·} ≤ each entry.
* Corners and edges:
  * **turning points**: v_{b,n} vanishes below a and is bounded at r=0 in the a→0 limit;
  * **circular (diagonal) boxes**: e_b → 0 and the Jacobian factor (B−X) → 0;
  * **centre**: G ~ 1/B is compensated by J ~ bB, and the CAP uses J/B ≤ 2bLU in the first box;
  * **internal band endpoints**: at nw₀ the surface case applies with h^{k−2}, integrable for k > 1;
    at 2n/√3 the harmonic n is entirely negative beyond the centre.

  All are consistent.
* Numerical stress test (float, `ideal.py`): the inequality a‖v_b−v_z‖² ≤ n(1−d)G_b(ℓ) was checked on
  **25,720 (k=3/2) + 26,117 (k=2) + 5,198 (edge runs) anchored (orbit, harmonic, frequency) pairs, with
  0 violations**.

### 2(c) Surface-slice bound, eq. (8) — **verified**

d ≤ T_b/T_{b*}, so d²/(1−d²) ≤ T_b²/((T_*−T_b)(T_*+T_b)) ≤ T_b/(2(T_*−T_b)). Also
T_* − T_b ≥ m₀∫U dB′ = 2m₀h, since −dh/dB = U/2. In the CAP, m₀ is the minimum of the lower T_B/U bounds
over the current and all later cells in the row. That is valid because the integral runs from B to b_*².

### 2(d) Prop. 3.2, (9), (10), static rank-one subtraction, limiting trace — **verified**

* **(9), ω ≥ 10**:
  * x ≥ 10/(2/√3) = 8.66 and n₀ + x > 2x, so the first retained term is ≤ ΩG_b/(2ω);
  * the anchor needs T_z/T_b ≤ 1 + 1/x ≤ 1 + Ω/10 < 9/8, which matches the CAP's 9/8 stop rule;
  * surface case: e_b(1+T_b/(4m₀h))/x²;
  * remainder: 1/(q²−x²) is convex, so Σ_{n>n₀} ≤ ∫_{x+1/2}^∞ = log(1+4x)/(2x).

  The right side decreases in ω because u/(1+u) < log(1+u). Evaluated with the CAP constants:
  **0.7546 (k=3/2), 0.8081 (k=2)**. This matches `check_sums`: 0.754588 / 0.808115.
* **(10)**: re-derived with 4π∫w v_i² dv = ρ and ρ ≤ 1, giving tail ≤ 1/((193w₀)²−100) = 6.31·10⁻⁴ / 1.938·10⁻³,
  both < 1/500. A float check of the Parseval normalization (`blind/parseval.log`) gives
  r=0.7: 0.788694 vs ρ = 0.788691, and r=2: 0.198005 vs 0.198003. (A third radius crashed on a bracket bug in
  my own script at r > C; that is irrelevant to the package.)
* **Static majorant (sq)**:
  * K₀ (orbital means removed) ≤ ∫w|ψ−P(h)|², since the orbital mean is the L²(w) projection onto
    invariants and P(h) is invariant;
  * the β-expansion uses K[V,ψ] = ∫r²S₀ψ, from S₀ = −r⁻²(r³ρ)′ (re-derived) and the exact pole
    cancellation F_n(V_ω) = ((nΩ)²−ω²)F_n(r²)/2;
  * (mom) re-derived from Beta integrals, including the ξ-term ξp(p−1)/(k−1)·y^{p−2+i}(k−1)_i/(p−1)_i;
  * u = rψ: ∫|u′|² = ‖f‖² + Rψ(R)², which equals the energy on the ψ(R)=0 representatives;
  * the Schur/index criterion i₋(𝓛 + 𝓕D₀⁻¹𝓕*) = i₋(𝓛) − i₋(𝓢) was re-derived by eliminating both blocks
    of [[𝓛,𝓕],[𝓕*,−D₀]].
* **Rank-one subtraction**: ∫u f_* = ∫ψ(rq)′ = −∫f q, with zero boundary terms (ψ(R)=0 and u(0)=0). It
  subtracts 0.285|⟨f,q̂⟩|², and |⟨f,q̂⟩|² ≤ 1 gives (rank) ≤ 0.605.
* **Limiting trace (0.605 → 0.50525)**: for ω ∈ (w₀, 0.8], Ω(0,b) = ω has a unique b ∈ (½, R). Continuity of Ω
  on the closed domain and T_B > 0 give interior resonances (a, z(a)) → (0, b). Next,
  |v_{a,z,1}| ≤ θ/r ≤ C uniformly, by the arcsin bound, so dominated convergence gives
  v_{a,z(a),1} → v_{0,b,1} in L²(0,R). Hence ⟨f, v_{0,b,1}⟩ = 0 on Z_ω. For unit f ⊥ v̂ one has
  |⟨f,q̂⟩|² ≤ 1 − |⟨q̂,v̂⟩|², and 0.32 + 0.285·0.65 = 0.50525. Correct.
* **Prop. 3.2**: not load-bearing (see 2(a)). The proof is a compressed case analysis. I checked the
  negative-side cases (z² < B/2 ⇒ d − 1 ≳ B, because T_b − T_z ≥ ℓB/2) and found no error, but the
  sketch would not satisfy a referee as a proof of trace-class membership (LRG-1).

### 2(e) Sec. 7 with Track B Thm 1.1 / Cor 4.3 — **valid, conditional**

* Track B's generator L q = −D(q + 𝒥𝒦q) on 𝒳 = L²(w dz) gives, through g = wq and ψ = 𝒥𝒦q, exactly
  eq. (sys) with α=1 and g ∈ L²(dz/w). Every nonzero-frequency eigenvector lies in 𝒴 (Track B §3).
* S(t) commutes with simultaneous rotations, and rotations are unitary in the 𝒜-norm. Hence the P_ω
  commute with rotations, and **P_ω r is radial whenever r is**. A radial nonzero P_ω r would be a radial
  mode, which Theorem 1.1 excludes. A field-free mode would contribute ‖𝒦P_ωr‖ = 0 anyway. So every term of
  Track B (variance) vanishes for radial launches. Radiality survives the weak limits defining the laws,
  because the radial subspace is closed and therefore weakly closed.
* Quantifiers match Track B Thm 1.1: nonnegative compact C¹ launches, mass M, zero momentum and first
  moment, fixed box, uniform convergence, 𝔇(f₀) = O(δ²), centre a(t) = 0 by inversion symmetry, and k in
  the range (1, 7/2).
* Cross-consistency: Track B Thm 1.2 finds **radial gap modes only for k ∈ (1, 1+10⁻¹⁰] ∪ [1.01, 1.01+10⁻¹⁰]**.
  This paper's k=1.01 control likewise finds a gap crossing (edge lower > 1.015), and nothing at 3/2 or 2.
  There is no contradiction between the two drafts.
* Cor 4.3 (windows) is **not** invoked in the paper. Its "absence of nonzero eigenfrequencies on 𝒴" would
  be needed only in the radial sector for radial launches, and that follows by the same commutation
  argument. It is unstated (ES-8).

---

## 3. Independent blind numerics (float64, non-rigorous corroboration)

| quantity | paper / CAP | auditor (blind) |
|---|---|---|
| R | — | 6.8968486 / 9.5358053 |
| C, rows ⌈128C⌉ | 468 / 625 | 3.649587 → 468; 4.878460 → 625 |
| w₀ | (0.2126, 0.2128) / (0.1286, 0.1289) | **0.2126720 / 0.1287255** |
| min Ω location | (0, R) | (0, R) on grids; T↑ in b 0/975 violations; T↓ in λ at fixed h 0/120 |
| correction sup_h h(1/(1−(w₀/Ω)²) − 1) | ≤ 0.12 | 0.1030 / 0.0682 |
| static+subtraction majorant top eigenvalue | τ = 0.32 | 0.31534 / 0.31153 (FEM, 1500 and 3000 elements agree to 10⁻⁶) |
| unsubtracted static majorant | ≤ 0.605 | 0.59952 / 0.59328 |
| edge majorant | τ = 0.95 / 0.80 | 0.91942 / 0.67698 |
| k=1.01 static | τ = 0.96 | 0.88220 |
| ‖q‖² | < 0.757 / < 0.570 | 0.755851 / 0.569214 |
| limiting-trace cos² on [w₀, 0.8] | > 0.35 (CAP > 0.359) | min **0.4203** (at the surface) |
| control lower quotients | > 1.015 / > 1.017 | 1.01563 / 1.01710 |
| 𝒢, ℋ, 𝒰 (ideal, no enclosure) | 7.218, 1.692, 1.438 / 7.540, 1.421, 1.452 | 6.84–6.87, 1.616, 1.410 / 7.11–7.16, 1.358, 1.4225 |

Every CAP constant sits on the conservative side of my independent float value.

---

## 4. Unblinded code audit (STEP 3) — `verify/cover.cpp` and every `verify/*.py`

No defects found. Points specifically attacked:

* **Interval primitives.** Each rounded result z is padded by |z|·2⁻⁵¹ + 2⁻²⁸⁰ before the endpoint is
  rounded. That covers ≥ 2 ulps relative plus underflow. Every op is padded individually, so there is no
  unpadded composite with cancellation. FMA contraction can only make the raw result more accurate, so the
  padding remains valid (confirmed empirically in Sec. 7).
* **Guards.** There is **no `assert` anywhere**:
  * C++ uses `need()` → `fail()` → abort;
  * Python uses `check()` → `raise ArithmeticError`;
  * so `-DNDEBUG` and `python -O` cannot disable a check, and both were confirmed empirically;
  * `#error no fast math` fires on `__FAST_MATH__`;
  * `fegetround()==FE_TONEAREST` is required at start, and FE_INVALID/OVERFLOW/DIVBYZERO are tested after
    each orbit and after accumulation.
* **Table lookup.** Taylor form W(s₀) + lW′(s₀) + l²H/2 with the curvature range on the mesh interval
  (Lagrange remainder). Endpoint ranges use H and −H′ decreasing (H convex, verified analytically in the
  vacuum extension too).
* **Third differences** `Ends::eval`: −W[X,s,B,B] = (D₂−U)/(B−s) and −W[X,s,s,B] = (W[X,s,s]−D₂)/(B−s), with
  −dD₂/dB = −W[X,s,B,B] − tW[X,s,s,B]. Re-derived; the corner choices are monotone-correct.
* **Pericentre Jacobian factor.** J has the factor a removed (paper eq. (3)), and a is restored exactly
  once: in the weight ∫a dr/r² (first factor at upper a, second at lower a — both monotonicity directions
  checked), in e_b = 1−a/b, and in aM/aN. Mutants that remove or double it are detected (Sec. 7).
* **Anchor-cell maximization before row sums.** For a fixed a-row and u-bin, the code sums over b-cells
  l ≤ j for each candidate anchor cell j (anchor cells whose Ω-range meets the bin, plus the surface
  alternative). It takes the **maximum over anchors** (`unite`) **before** summing over rows. This is valid
  because at fixed (a,u) there is at most one anchor z(a,u). b-cells beyond it carry only negative
  multipliers. The anchor cell itself uses the difference bound only for l < j (`l<j` at cover.cpp:407),
  which is conservative.
* **Squared-difference accumulation.** Sine endpoints come from the enclosed table, rounded away and with
  included extrema. They are scaled by a common upper √weight per row, which is valid because
  max(h_b−l_z, h_z−l_b) ≥ 0 for the two scaled intervals. Conversion to binary32 is padded by 2⁻²¹ on
  modulus < 1.002. Eight-lane float32 sums of ≤ 4096 entries give a downward factor
  ≥ (1−2⁻²⁴)⁵²⁰ > 1 − 3.2·10⁻⁵, covered by ×1.0001 + 10⁻³⁰. The scalar tail is in padded binary64.
* **Cell coverage.**
  * k=3/2: j₀ = ⌊0.2126·512⌋ = 108, and 5012 cells up to j = 5119 (ω = 10).
  * k=2: j₀ = 65, and 5055 cells, for **10,067 in all**.
  * Bins are closed, [j,j+1]/512 ⊂ bin ⌊j/n⌋ for every n, because (j+1)/n ≤ ⌊j/n⌋+1.
  * Bins ≥ 592 are empty because 592/512 = 1.15625 ≥ 2/√3. There are no frequency gaps.
  * The first cells [108,109]/512 ∋ w₀ and [65,66]/512 ∋ w₀ are used only for ω > w₀. [0, w₀] is covered
    by the gap/edge index test, whose monotone-in-ω form argument I re-derived.
  * The reduced static 0.50525 is used iff (j+1)/512 ≤ 0.8, i.e. j ≤ 408, and only for k=3/2.
* **Worst cells**, from my independent exact-Fraction summation (`scratch/mine/my_sum.py`, `my_sum.log`):

  | k | cell | ω range | total | direct sum | excess sum | route |
  |---|---|---|---|---|---|---|
  | 3/2 | [436, 437]/512 | 0.8516–0.8535 | 0.965198 | 1.11695 | 0.35957 | excess + 0.605 |
  | 2 | [330, 331]/512 | 0.6445–0.6465 | 0.971177 | 1.26515 | 0.36424 | excess + 0.605 |

  Both totals include the Parseval tail. Exact numerators: 4145494023 and 4171172567 over 2³², matching the
  paper's table.
* **`total.py`, `check_sums.py`.** Exact lcm(1..192)² denominator; 1/500 common tail; e⁶ > 314 used for the
  log bound; 160-bit rows must equal 224-bit rows. `total.py` self-tests are each correctly REJECTED:
  deleted group, doubled response, unbounded high tail.
* **`radial_arb.py`** (fields, columns, Schur matrix M = C − C_l V/V_l, Sturm count, inertia, ‖q‖²),
  **`projection.py`**, **`period_arb.py`**, **`profile_arb.py`**, **`tables.py`**, **`arb_pass.py`**,
  **`controls.py`**: consistent with the paper's Sec. 5. Recorded index counts:
  * k=1.01 static: 1;
  * k=3/2 static: 2, edge: 2;
  * k=2 static: 3, edge: 2.

  This matches the paper's table. Outer exponents e_* are 2.565 / 2.716 (> 2.56 / 2.71).

---

## 5. Replay in `scratch/snapshot/` (STEP 3)

`PYTHON=python3 WORKERS=9 ./verify/reproduce.sh` was run in the snapshot (log `scratch/replay_full.log`;
start 2026-12-17T19:08:49Z). Official flags: `clang++ -std=c++17 -O3 -ffp-model=strict -ffp-contract=off`.

The run ended at 2026-12-17T19:31:41Z with **exit 0**. Wall time was 22 min 51 s (2904 s user, 9 workers).
It printed `PASS both precisions, identical dyadic response rows, controls and FP diagnostics`.

| replayed artifact | comparison with stored `verify/logs/` |
|---|---|
| `160/150.txt`, `160/200.txt` (integer response tables) | **byte-identical** |
| `224/150.txt`, `224/200.txt` | **byte-identical** |
| `160/arb.log`, `224/arb.log` (Arb profile/period/index/projection certificates) | **byte-identical** |
| `160/cover.log`, `224/cover.log` (rows 468/625, boxes 221827/401878, 𝒢 ℋ 𝒰) | **byte-identical** |
| `160/total.log`, `224/total.log` | **byte-identical** |
| `controls.log` | **byte-identical** |
| `scan-{150,200}-{10,14}.log` (diagnostic scans 0.80033 / 0.80016 / 0.64431 / 0.64419) | **byte-identical** |
| `check_sums.py` on the replay directory | PASS, 966567 / 971239 millionths, high tail < 0.90 (`scratch/mine/check_sums_on_replay.log`) |
| auditor's exact-Fraction third summation (`scratch/mine/my_sum.py`) | worst 0.965198 (j=436) / 0.971177 (j=330); numerators 4145494023 / 4171172567, as in the paper |

The intermediate `.bin` exports differ between 160 and 224 bits, as they should: they are rounded Arb
balls at different precisions. The integer rows derived from them are identical, which is the paper's
precision-stability check.

Arb certificates re-produced in the replay:
* `PASS Arb 101/150/200`: profile, shape (S sign change), G₁ comparisons, period, correction 0.12/h,
  e_* lower sums, index counts, ‖q‖², and projection cos² > 0.359;
* `REJECT no-gap-mode 101 coupling 1 strict crossing`: the k=1.01 genuine gap mode;
* `REJECT no-gap-mode 150 coupling 1.35 strict crossing`: the k=3/2, α=1.35 genuine gap mode.

---

## 6. Negative controls (STEP 3)

Results from the stored and replayed `controls.log` and `arb.log`:

| control | expected | observed |
|---|---|---|
| exact embedded toy mode at ω=5/4, α=192/37 | ACCEPT (compressed root 1, full equation holds, phase norm² 1/4) | **ACCEPT** |
| delete all embedded frequencies | REJECT | REJECT |
| pole perturbation (non-removable) | REJECT | REJECT (nonzero trace) |
| full equation omitted (c=7/4) | REJECT | REJECT (compressed root leaks into second field) |
| wrong attractive strength | REJECT | REJECT |
| sign reversed | REJECT | REJECT |
| virial trace/quotient 14/65 | ACCEPT as trace, not as mode | ACCEPT trace; REJECT shift, discard, promote-to-mode |
| **k=1.01 gap mode** (α=1) | static upper 0.96 < 1 < edge lower ⇒ genuine gap mode | Arb: static index 1 at τ=0.96; edge Rayleigh **1.0156 > 1.015** ✓ (auditor float: 1.01563) |
| **k=3/2, α=1.35** | 1.35·0.605 = 0.81675 < 1 < edge lower ⇒ genuine gap mode | edge Rayleigh **1.0171 > 1.017** ✓ (auditor float: 1.01710) |
| `total.py` tamper self-tests | REJECT | REJECT ×3 per k |

The physical controls (k=1.01, and k=3/2 at α=1.35) show that the edge/index machinery detects a genuine
mode when one exists. Together with the embedded toy model, this rules out "blanket rejection" in those
components. **No control passes a genuine *embedded* physical mode through `cover.cpp`** (ES-4). My
mutation tests (Sec. 7) partly substitute for that.

---

## 7. Mutation, tamper and compiler-flag tests (STEP 3)

All runs used the replay's own `.bin` tables (`scratch/mutations/bins.sha256`), the official command line
`cover key 160 key.bin 32 32 32 512 8 W out`, and the stored 160-bit rows as reference. For every output,
`compare.py` computes the CAP direct and excess sums at 20 (k=3/2) and 12 (k=2) frequencies. It compares
them against the blind *ideal* values. A grossly unsound mutant should fall **below** the ideal somewhere.
A subtly unsound one need not (see the reading after 7.2).

The blind ideal constants used for the header check (𝒢 with ℓ up to 1+Ω/10, ℋ, 𝒰) are 6.835/1.616/1.410
(k=3/2) and 7.108/1.358/1.423 (k=2).

### 7.1 Compiler / build variants (same source)

| variant | k | rows vs stored | worst cell | CAP vs ideal | 𝒢ℋ𝒰 |
|---|---|---|---|---|---|
| official (`-O3 -ffp-model=strict -ffp-contract=off`), auditor build | 3/2 | **identical** | 0.965198 (j=436) | 0 below, min +0.0288 | 7.218/1.691/1.437 |
| `-O2` strict | 3/2 | **identical** | 0.965198 | 0 below | same |
| `-DNDEBUG` | 3/2 | **identical** (no `assert` exists) | 0.965198 | 0 below | same |
| `-ffp-contract=fast` (FMA) | 3/2 | 2145 ints changed, **±2 units of 2⁻³² max** (rel 2.35·10⁻⁸; 855 lower, 1290 higher) | 0.965198 | 0 below | same |
| default fp model, `-ffp-contract=on` | 3/2 | same 2145 ints, ±2 units | 0.965198 | 0 below | same |
| `-funsafe-math-optimizations` | 3/2 | **aborts**: `FAILED floating exception in orbit` (fails closed) | — | — | — |
| `-ffast-math`, `-ffp-model=fast` | — | **compile error** `#error no fast math` | — | — | — |
| `python3 -O` vs plain for `total.py` | both | byte-identical output (3 REJECT self-tests + PASS per k) | | | |

| variant | k | rows vs stored | worst cell | CAP vs ideal |
|---|---|---|---|---|
| `-O2` strict | 2 | **identical** | 0.971177 (j=330) | 0 below, min +0.0204 |
| `-DNDEBUG` | 2 | **identical** | 0.971177 | 0 below |
| default fp model, `-ffp-contract=on` | 2 | 2552 ints changed, **±3 units of 2⁻³² max** (rel 2.23·10⁻⁸; 1003 lower, 1549 higher) | 0.971177 | 0 below |
| `-ffp-contract=fast` | 2 | same 2552 ints, ±3 units (byte-identical to the default-model output) | 0.971177 | 0 below |
| `-funsafe-math-optimizations` | 2 | **aborts** (`FAILED floating exception in orbit`) | — | — |
| `-O0` strict | 3/2 | **identical** (706 s) | 0.965198 (j=436) | 0 below, min +0.0288 |

### 7.2 Source mutants (official flags)

"Below ideal" counts sampled frequencies where a CAP sum (direct or excess) falls under the blind ideal. "Header" flags a high-frequency constant below the blind ideal constant.

| mutant | what it does | soundness | k | result | detected by |
|---|---|---|---|---|---|
| `no_lemma` | Lemma 3.1 alternative replaced by +∞ | sound, useless | 3/2 | **aborts** (`FAILED anchor`, term guard) | guard (fails closed): the pole is not integrable without Lemma 3.1 |
| `no_trace` | drops the zero-trace difference bound a‖v_b−v_z‖² (Lemma 3.1 kept) | sound, looser | 3/2 | 7686 ints ↑ (≤ ×4.4); **worst 1.6588 (j=327): certification fails** | cover output > 1, so the cover is not blanket-certifying and the trace-difference bound is load-bearing |
| `anchor_sum` | sums anchor cells instead of max | sound, looser | 3/2 | 18389 ints ↑; **worst 2.1814: certification fails** | cover output > 1 (max-before-row-sum is essential and legitimate) |
| `weight_no_a` | drops a from the radial weight | sound, looser | 3/2 | **aborts** (`FAILED wave range`) | guard (fails closed) |
| `scale_mismatch` | anchor-row sine intervals halved on every 64th b-cell | unsound | 3/2 | 7114 ints ↑, 586 ↓; **worst 1.0659: certification fails** | cover output > 1 |
| `jac_a_twice` | pericentre factor a applied twice | unsound | 3/2 | 21784 ints ↓; worst 0.9915 (j=110) | **19/20 points below ideal (min −0.236); 𝒢ℋ𝒰 = 5.99/0.92/0.81 below ideal** |
| `no_surface` | drops the surface-slice alternative | unsound | 3/2 | 4552 ints ↓; worst 0.6519 | **20/20 below ideal (min −1.88)** |
| `no_surface` | same | unsound | 2 | 2646 ints ↓; worst 0.8608 | **12/12 below ideal (min −1.26)** |
| `lemma_const` | 3π/2 → π in G_b | unsound w.r.t. the stated scheme | 3/2 | 18320 ints ↓ (≤ 33 %); worst 0.9585 (j=109) | **𝒢 = 4.81 < ideal 6.84** (cell sums stay above the ideal: the CAP–ideal gap absorbs the change) |
| `surf_8m0` | (8) with 8m₀ instead of 4m₀ | unsound | 3/2 | 714 ints ↓ (≤ 25 %); worst 0.9528 | **2 points below ideal (min −0.010); ℋ = 1.263 < ideal 1.616** |
| `anchor_last` | "last anchor wins" instead of max | unsound | 3/2 | 10195 ints ↓ (≤ 15 %); worst 0.964465 | **not detected** by ideal comparison (min +0.0273); only by byte comparison |
| `dmin_excess` | d_min instead of d_max in the excess Lemma numerator | unsound | 3/2 | 9160 ints ↓ (≤ 0.6 %); worst 0.964885 | **not detected** by ideal comparison; byte comparison only |
| `dmin_excess` | same | unsound | 2 | 9999 ints ↓; worst 0.970838 | **not detected** by ideal comparison; byte comparison only |
| `pad0` | removes all binary64 outward padding | unsound in principle | 3/2 | 19874 ints ↓, **≤ 1.4·10⁻⁵ relative** | not detectable numerically (rounding-level) |
| `no_lane_enlarge` | removes ×1.0001 + 10⁻³⁰ after float32 lanes | unsound in principle | 3/2 | 7686 ints ↓, **≤ 8.5·10⁻⁵ relative** | not detectable numerically (rounding-level) |

k=2 (same mutants, official flags):

| mutant | soundness | result | detected by |
|---|---|---|---|
| `no_trace` | sound, looser | 8384 ints ↑ (≤ ×4.2); **worst 1.7918 (j=312): certification fails** | cover output > 1 |
| `scale_mismatch` | unsound | 7307 ↑, 1099 ↓; **worst 1.0929: certification fails** | cover output > 1 |
| `jac_a_twice` | unsound | 21422 ↓; worst 0.9282 (j=264) | **12/12 below ideal (min −0.254); 𝒢ℋ𝒰 = 5.93/0.69/0.79 below ideal** |
| `lemma_const` | unsound w.r.t. scheme | 19998 ↓ (≤ 33 %); worst 0.9581 | **𝒢 = 5.03 < ideal 7.11** |
| `surf_8m0` | unsound | 328 ↓ (≤ 14 %); worst 0.9697 (j=360) | **ℋ = 1.130 < ideal 1.358** (cell sums stay above ideal, min +0.006) |
| `anchor_last` | unsound | 12799 ↓ (≤ 16 %); worst 0.969459 | **not detected** by ideal comparison (min +0.0188) |
| `dmin_excess`, `no_surface` | unsound | see table above | as above |

**Reading.**
1. Every *gross* error the auditor could construct is caught:
   * by an abort guard (fail-closed): `no_lemma`, `weight_no_a`, unsafe-math;
   * by certification failing: `no_trace`, `anchor_sum`, `scale_mismatch`;
   * or by falling below the independent ideal or the ideal high-frequency constants: `jac_a_twice`,
     `no_surface`, `lemma_const`, `surf_8m0`.
2. Removing *all* rounding safety (`pad0`, `no_lane_enlarge`) moves results by < 10⁻⁴ relative, so the 3 %
   margin cannot be a rounding artefact.
3. **Limitation, stated honestly:** subtle unsound changes whose effect is smaller than the CAP–ideal gap
   (`anchor_last`, `dmin_excess`) are invisible to any comparison with a non-rigorous ideal. Against them
   the only defences are line-by-line review, which found the original anchor `unite` and the d_max
   choice correct, and byte comparison with the replayed rows.

### 7.3 Tamper tests on stored tables (`scratch/tamper/`)

| test | result |
|---|---|
| T1: lower group-1 bin 436 by 20 % in `logs/160/150.txt` only | `shasum -c`: **FAILED** (1 entry). `check_sums.py`: **`ValueError: different runs`** (160 ≠ 224). `total.py` alone still PASSes, with worst cell moving to j=437 at 0.96451. |
| T2: `total.py` with vs without `python -O` | byte-identical |
| T3: the same edit applied consistently to **both** 160 and 224 tables | `shasum -c`: **FAILED** (2 entries). **`check_sums.py`, `total.py` and the auditor's `my_sum.py` all PASS** (0.965883 / 0.964514). |

T3 shows the stored integer tables are not self-certifying. Only the manifest and a **replay** (Sec. 5,
byte-identical) protect them. That is inherent, and the replay was done.

---

## 8. Why the ~3 % margin is mathematically genuine

Three tiers, each an upper bound for the next lower one:

1. **true** top of the trace-compressed form (non-rigorous float scans in the package, `scan.py`):
   sampled maxima 0.8003 (k=3/2) and 0.6443 (k=2), both at the edge;
2. **ideal value of the paper's own pointwise bounding scheme**. I computed it blind with quadrature, using:
   * every alternative of (min). For n > 8 it was evaluated with both the exact n and the CAP's group
     endpoint; these agree to 5 digits at every point;
   * the anchor rule and Lemma 3.1;
   * in the surface case the exact multiplier 1/(1−d²), which is ≤ the paper's bound (8), so tier 2 slightly
     underestimates the scheme;
   * all 192 harmonics, the Parseval tail and the same K₀.
   Its maximum is about **0.887** (k=3/2, as ω → w₀⁺) and about **0.879** (k=2, cell j=330 — the same cell the
   CAP flags as worst);
3. **CAP** (rigorous enclosure of tier 2 by cells): **0.96520 / 0.97118**.

So the mathematical inequality being certified has ≈ 12 % headroom. The 3 % CAP margin is what is left
after ≈ 0.03 (near the edge) to 0.10 (at the worst cells) of honest enclosure overestimate. The CAP
excess sum is 1.14–1.39× the ideal and the CAP direct sum 1.06–1.16×. The overestimate has the correct sign
at every sampled point.

| k | ω | CAP direct | ideal direct | CAP excess (w/o K₀) | ideal excess (w/o K₀) | min over the two routes of CAP − ideal |
|---|---|---|---|---|---|---|
| 3/2 | 0.21268 (j=108) | 2.0969 | 1.9783 | 0.4154 | 0.3812 | +0.034 |
| 3/2 | 0.25 (j=128) | 1.5817 | 1.4772 | 0.2009 | 0.1721 | **+0.0288 (min)** |
| 3/2 | 0.8516 (j=436) | 1.1169 | 0.9681 | 0.3596 | 0.2591 | +0.100 |
| 2 | 0.129 (j=66) | 1.9221 | 1.7872 | 0.1611 | 0.1393 | +0.022 |
| 2 | 0.20 (j=102) | 1.6707 | 1.5657 | 0.1643 | 0.1439 | **+0.0204 (min)** |
| 2 | 0.6446 (j=330) | 1.2651 | 1.1142 | 0.3642 | 0.2716 | +0.093 |

(32/32 sampled points: 0 points where CAP < ideal; `scratch/mutations/compare.py`.)

**Convergence of the ideal at the tightest points.** These are post-unblind runs of the *frozen*
`ideal.py` (hashes in `scratch/blind/conv_code_hashes.log`); only the grid parameters changed. Values are the
excess sum without K₀ and without the Parseval tail, i.e. the same quantity as the CAP column.

| k | ω | 40×56 | 48×66 | 56×72 | 64×88 | 96×132 | 64×88, NPAN 600, Nq 2400 | CAP cell excess | CAP − ideal |
|---|---|---|---|---|---|---|---|---|---|
| 2 | w₀⁺ = 0.1287265 | — | 0.14343 | — | 0.14345 | 0.14343 | 0.14345 | j=65: 0.15217 | **+0.0087** |
| 2 | 0.12875 | — | 0.14321 | — | 0.14303 | 0.14305 | 0.14303 | j=65: 0.15217 | +0.0091 |
| 2 | 0.1289 | — | 0.14147 | — | 0.14075 | 0.14081 | 0.14075 | j=65: 0.15217 | +0.0114 |
| 2 | 0.20 | 0.1439 | — | — | 0.14378 | — | — | j=102: 0.16430 | +0.0205 |
| 3/2 | 0.25 | — | — | 0.17212 | 0.17214 | — | — | j=128: 0.20091 | +0.0288 |
| 3/2 | 0.2515 | — | — | — | 0.17310 | — | — | j=128: 0.20091 | +0.0278 |

Doubling the angular and radial quadrature changes nothing in the fifth digit. The a/b grid (48→64→96)
moves the w₀⁺ value by ≤ 2·10⁻⁵ and the other values by ≤ 7·10⁻⁴. The ideal is converged to well below the margins, so the positive
margins are real.

The **tightest CAP-vs-ideal point is k=2, cell j=65, as ω → w₀⁺** (+0.0087, i.e. the CAP is 6 % above the
ideal excess sum). That cell's excess is 0.1393 of 0.1522 from harmonic n=1, where no trace is available at
u = w₀. **This is not where the theorem is at risk:** the total for that cell is 0.759. It is where a
systematic enclosure error in the n=1 surface/anchor treatment near the corner (0, R) would surface first,
and none does.

Why rounding cannot eat the margin:

* every padded binary64 operation loses at most ~2⁻⁵⁰ relative;
* the float32 lanes lose ≤ 3.2·10⁻⁵ relative and are overcompensated by ×1.0001;
* the final integers are ceilings in 2⁻³²;
* empirically, changing the floating-point evaluation order (FMA contraction, default fp model) moves
  individual integers by at most ±3·2⁻³² (relative ≤ 2.4·10⁻⁸) and leaves both worst cells unchanged.
  Strict builds at -O0, -O2 and -O3 are byte-identical.

Removing *every* rounding safety term (`pad0` plus `no_lane_enlarge`, Sec. 7.2) lowers the integers by
≤ 8.5·10⁻⁵ relative, i.e. ≤ 10⁻⁴ absolute on any cell total. The margins 0.035 / 0.029 exceed that by a
factor of more than 250, so rounding cannot account for them. The only way to lose them would be a
*systematic* enclosure error, i.e. a wrong monotonicity direction or a wrong formula. Every gross error of
that kind the auditor constructed is caught (Sec. 7.2). The two subtle unsound mutants that escape the ideal
comparison (`anchor_last`, `dmin_excess`) move the worst cells by only 0.0003–0.0017. Errors of that type
are an order of magnitude too small to matter against a 0.029 margin.

---

## 9. Classified issue list

**LRG-1 (Prop. 3.2, "Compression").** The proof is a dense sketch. The case analysis on the negative side
and the trace-norm summability are asserted at the level of "≲". *The main theorem does not use it*: the
exclusion needs only the scalar identity (K) for the mode plus pointwise upper bounds. *Repair*: either
demote Prop. 3.2 to a remark, or add one sentence in Sec. 3 / the completion proof stating that compactness
is not used, then expand the case analysis.

**ES-1.** State explicitly in the proof of Theorem 1.1 that only the scalar identity ‖f‖² = K_ω[f] for the
putative mode is used. Negative spectrum, non-injectivity of the trace map and compactness are irrelevant.
The paper says "Only the top of the compressed spectrum is needed", which is true but understated: not even
a spectrum is needed.

**ES-2 (load-bearing limiting trace, k=3/2).** Sec. 4.4 is presented as an "improvement". Stored-table
sensitivity (`scratch/mine/sens.log`) shows it is **indispensable**. With 0.605 on all cells the k=3/2
worst cell is **1.0583 at j=109**. The break-even static on j ≤ 408 is 0.54673, i.e. it needs
cos² > 0.2045 (certified 0.35; float minimum 0.4203). Margin is ample, but the dependence should be stated.

**ES-3 (load-bearing static majorant).** The direct (trace-type) sum alone exceeds 1 on
**400/5012 cells (k=3/2, all ω < 0.992)** and **469/5055 cells (k=2, all ω < 1.043)**. On that range the
result rests entirely on K₀ ≤ 0.605 (or 0.50525). That bound in turn rests on the Arb index test at τ = 0.32,
whose true value is 0.3153 / 0.3115 (1.5 % / 2.7 % below τ), plus the 0.285 rank-one subtraction. The
uniform break-even K₀ is 0.54673 (k=3/2, without the limiting trace) and 0.63382 (k=2). The paper should say
this, since the index certificate is then the crux of the embedded-range claim on (w₀, ~1).

**ES-4 (no physical embedded control through the cover).** The genuine-mode controls exercise the toy
algebra (`controls.py`) and the gap/index machinery, not `cover.cpp`. A cover run on a configuration with
a known embedded mode, or with the trace deliberately removed, would show the cover is not blanket-certifying.
The auditor's mutants are a partial substitute (Sec. 7.2). `no_trace`, `anchor_sum` and `scale_mismatch`
drive the cover to worst cells 1.66 / 2.18 / 1.07 (k=3/2), so the cover is demonstrably able to *fail* to
certify.

**ES-5 (build guard scope).** `#error no fast math` catches `-ffast-math` / `-ffp-model=fast`. It does not
catch `-ffp-contract=fast`, the default fp model, or `-funsafe-math-optimizations`. Under contraction the
results remain sound (±3 units of 2⁻³²; worst cells unchanged). Under `-funsafe-math-optimizations` the run
aborts on the floating-exception guard, so it fails closed (Sec. 7.1).
Byte-reproducibility depends on `reproduce.sh`'s flags. Adding `#pragma STDC FP_CONTRACT OFF` / `#pragma
clang fp contract(off)` and a `__FINITE_MATH_ONLY__`/`__ASSOCIATIVE_MATH__` check would harden this.

**ES-6 (secondary check vs printed entry).** `check_sums.py`'s independent bound is 0.966567 for k=3/2,
which **exceeds the printed table entry 0.966**. It corroborates "< 1", not the printed digit, which rests on
`total.py`'s 0.965198. Likewise the high-tail checks in `total.py` / `check_sums.py` only require < 0.99 / < 0.90.
The printed 0.755 / 0.809 are the Arb outputs (re-derived here as 0.754588 / 0.808115).

**ES-7 (thin control margins).** The certified control lower quotients are 1.0156 vs the stated "> 1.015" and
1.0171 vs "> 1.017". They are correct but printed with essentially no rounding room. They have no bearing on
Theorem 1.1.

**ES-8 (Sec. 7 conditionality / Cor 4.3).** The nonlinear consequence is conditional on Track B Thm 1.1, an
unrefereed local draft (cited as "Local project reference"). The abstract's "removes the nonzero radial
blocks in the stated nonlinear variance reduction" should carry that qualifier. The windows statement
(Track B Cor 4.3) for radial launches follows by the same commutation argument but is not stated.

**ES-9 (minor wording).**
* "Multiply by the lower value of D₂^{−3/2}/2 and integrate" (Sec. 5.2) leaves the factor 2 of eq. (4)
  implicit. The code is exactly right: `Tp = π·Σ_g low³·der/(2NT)` (cover.cpp:177) is the lower Riemann
  sum of T_B = ∫₀^{π/2} D₂^{−3/2}(−∂_B D₂)dφ, using the panel-left value of the φ-increasing
  D₂^{−1/2}.
* "The first cells intersect only the requested part ω > w₀" would read better as "are used only for
  ω > w₀; [0,w₀] is covered by the edge test".
* "Use step 1/128" vs the CLI value 32 (units of 1/4096) could be cross-referenced.

**Formula/sign slips:** none found. The control-quotient symbol ⟨h^i⟩ = y^i(k)_i/(p+1)_i looks like a slip,
since it is neither the f_*- nor the w-average. It is in fact exactly the coefficient that makes the velocity
moment of Q(h)(−D²r²/2) equal −r⁻²(r³ρ⟨Q⟩)′ (verified), so it is correct as a defined symbol.

---

## 10. Result-by-result verdict table

| # | result | verdict | basis |
|---|---|---|---|
| 1 | Eq. (sys), units, radial reduction | **Verified** | blind re-derivation |
| 2 | Geometry (geom), (jac), (time); H positive, decreasing, convex incl. vacuum extension | **Verified** | blind re-derivation |
| 3 | Signed response (K), M, F_n by parts, trace necessity, Z_ω | **Verified** | blind re-derivation |
| 4 | Exact null trace V_ω, S₀, virial constraint; analytic ω=0 check (3/4) | **Verified** | blind re-derivation |
| 5 | Lemma 3.1 (move) | **Verified** | proof re-derived; 57,035 numerical pairs, 0 violations |
| 6 | (min) slice bound and pole cancellation | **Verified** | blind |
| 7 | Eq. (8) surface bound | **Verified** | blind |
| 8 | Prop. 3.2 compression | **Not load-bearing; sketch** | LRG-1, ES-1 |
| 9 | Eq. (9) ω ≥ 10 tail and monotonicity | **Verified** | blind; 0.7546 / 0.8081 |
| 10 | Eq. (10) harmonic > 192 tail | **Verified** | blind + float normalization check |
| 11 | Sec. 4.1 edge at (0,R) | **Corroborated** (Arb shape certificate replayed, PASS; float grids agree) | |
| 12 | (correction) 0.12/h | **Corroborated** | float sup 0.1030 / 0.0682; Arb PASS replayed |
| 13 | (sq), (mom), finite-rank Schur/index | **Verified** algebra; **corroborated** numerics | FEM vs τ; Arb index counts replayed |
| 14 | (rank) K₀ ≤ 0.605 | **Verified** | |
| 15 | (cos) limiting trace, 0.50525 | **Verified**; load-bearing (ES-2) | float min cos² 0.4203 |
| 16 | Sec. 5 cover (`cover.cpp`, `tables.py`) | **Accepted** | line-by-line review; byte-identical replay; mutation-sensitive; CAP ≥ ideal |
| 17 | `total.py`, `check_sums.py` | **Verified** | replay + third exact summation |
| 18 | **Theorem 1.1** | **Accepted (computer-assisted)** | items 1–17; no F/SG |
| 19 | Sec. 6 controls | **Verified** (ES-4, ES-7 caveats) | replay |
| 20 | Sec. 6 float scans | **Diagnostic only**, consistent (0.8003 / 0.6443) | not used in proof |
| 21 | Sec. 7 nonlinear consequence | **Valid, conditional on Track B Thm 1.1** | ES-8 |

---

## 11. Sharpest remaining gap

**The binary64/binary32 directed-rounding layer of `verify/cover.cpp` is the only proof component without a
second, independent implementation.** Everything else is either:

* re-derived analytically,
* Arb-certified, with the 160 vs 224-bit agreement replayed, or
* independently re-summed in exact rationals.

The cover's correctness rests on:

* line-by-line review (Sec. 4);
* a byte-identical replay;
* stability under compiler variants;
* sensitivity of 13 constructed mutants;
* CAP ≥ ideal at all 32 sampled frequencies.

This is strong evidence but not a second proof. As Sec. 7 shows, the CAP ≥ ideal comparison catches only
*gross* enclosure errors: unsound mutants that lower outputs by less than the CAP–ideal gap (anchor_last,
dmin_excess, pad0, no_lane_enlarge) are invisible to it. Such mutants are detected only by byte comparison
with the replayed rows, which proves the code was changed but not that the original is right. The tightest
place a systematic enclosure error would surface is the n=1 excess sum at k=2, cell j=65 as ω → w₀⁺, where
the converged CAP − ideal is only +0.0087 absolute (6 %). Next come the near-edge cells k=2 ω=0.20 (+0.0205)
and k=3/2 ω=0.25 (+0.0288). The totals of those cells (0.71–0.77) are far from 1.

The fix: an independent re-implementation of the same cover at the same grid (1/128 × 1/128, 512 angular
panels, 1/128 in q′), e.g. in Arb or MPFI, with the integer outputs compared.
A coarser grid would not suffice, because the CAP overestimate (~0.09) already consumes most of the 12 %
analytic slack.

On the mathematical side, the most delicate load-bearing ingredient is the static index certificate at
τ = 0.32, which is 1.5 % above the true majorant top for k=3/2. It is Arb-certified and independently
corroborated by FEM, but every embedded-range cell with ω < ~1 depends on it (ES-3).

---

## 12. End-of-audit hash verification

Run on the **original** package `recurrence/radial_embedded_exclusion/` (not the snapshot), with the log in
`scratch/end_hashes.log`.

| file | pinned | start (2026-12-17T18:40:07Z) | **end (2026-12-17T20:16:08Z)** |
|---|---|---|---|
| `PACKAGE.sha256` | `e4ebf917c9fdd02d6e427e89c26dd756de5cde2ba765ab3e0144ecb3c43bd937` | match | **`e4ebf917c9fdd02d6e427e89c26dd756de5cde2ba765ab3e0144ecb3c43bd937`** ✓ |
| `paper/main.tex` | `e729397a4ebc50642ae3e4e8eb7745f3858f0276d177026435d7026b8c25c380` | match | **`e729397a4ebc50642ae3e4e8eb7745f3858f0276d177026435d7026b8c25c380`** ✓ |
| `paper/main.pdf` | `2c0af6ae372616190a5b0c044f08c1bdf626c4b4a1fa3486c034625fa931b06c` | match | **`2c0af6ae372616190a5b0c044f08c1bdf626c4b4a1fa3486c034625fa931b06c`** ✓ |
| `shasum -a 256 -c PACKAGE.sha256` | 38 entries | 38 OK | **38 OK, 0 FAILED** ✓ |
| unlisted files | — | none | **none** (39 files = 38 + manifest) ✓ |
| newest file mtime in package | — | — | 2026-12-17T12:53:12 local (`PACKAGE.sha256`), i.e. before the audit start (13:40 local) ✓ |

`recurrence/track_b_alltime/` (read for item (e)) also has no file newer than the audit start.

*Disclosure.* During the audit window, files in the sibling directories
`recurrence/{dipole_embedded_exclusion, nonradial_embedded_exclusion, fable_phase3}/` received new
modification times. Every write command in this audit targeted
`independent_audit_radial_embedded_20261217/`, and none touched those trees. The changes come from other
concurrent work and do not concern the audited package.

---

## Appendix: scratch inventory

| path | content |
|---|---|
| `scratch/start_hashes.log`, `scratch/end_hashes.log` | start/end SHA-256 and `shasum -c` |
| `scratch/blind_timeline.log` | blind/unblind timestamps and frozen hashes |
| `scratch/blind/` | frozen blind scripts (`prof.py`, `orb.py`, `ideal.py`, `t1`–`t7`), `BLIND_NOTES.md`, logs; post-unblind convergence runs of the frozen code (`conv.sh`, `conv_k2_*.log`, `ideal_k*_fine.log`, `conv_code_hashes.log`) |
| `scratch/snapshot/` | full copy of the package; replay under `snapshot/work/replay.*` |
| `scratch/replay_full.log` | full `reproduce.sh` replay log |
| `scratch/mine/` | `my_sum.py` (exact-Fraction third summation), `sens.py`, `sens2.py`, logs |
| `scratch/mutations/` | `make_mutants.py`, 13 mutant sources, `build.sh`, `run_all.sh`, `compare.py`, `diffstat.py`, `summarize.py`, `results.log`, outputs |
| `scratch/tamper/` | tampered copy of the package and tamper/`-O` logs |
