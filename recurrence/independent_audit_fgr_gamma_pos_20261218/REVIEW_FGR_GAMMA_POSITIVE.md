# REVIEW — `recurrence/frontier_c_fgr_gamma_positive/`

**Strict blind, hostile cross-model audit (mathematics and native C FLINT/Arb code).**
The target is "The bare second harmonic has a sign on a resonant subarc" (13 pp.). It gives 128-bit and 192-bit native Arb
enclosures of the pure-star first radial gap mode, and a strictly nonzero bare second-harmonic forcing b_* on a
resonant subarc. The package producer is Codex (`milestone.json`). The auditor is Claude Opus 5.5.
The audit ran 2026-12-19T03:33:18Z to 04:4xZ UTC.

The target and every sibling directory were only read. The END pin is byte-identical to START (§9).
No git command was run. No registry, handoff or memory file was touched. Every output is inside this directory.

---

## 0. Verdict

| Severity (house legend) | Count | Items |
|---|---:|---|
| **F**: fatal | **0** | none |
| **SG**: substantial gap | **0** | none |
| **LRG**: locally repairable gap | **0** | none |
| **FS**: formula/sign slip | **1** | FS-1. A false constant ("10^21") at main.tex l.789–790. It does not propagate. |
| **ES**: exposition/scope | **3** | ES-1 notation overload; ES-2 compressed regularity paragraph (Lemma 4); ES-3 lost math delimiters in `verify/AUDIT.md` |

**The audit supports every certified claim of the package as stated.** This covers Theorem 1 (both rows), Lemma 3,
Lemma 4, Theorem 2 (the larger-interval sign/ratio/projection and the smaller-interval circular limit), Proposition 5,
Corollary 6 and Proposition 7.

Each claim was checked by hand. Each was also reproduced by independent blind numerics, before any code was opened.
The native verifier was then audited line by line against main.tex. It replays bit-for-bit at 128 and 192 bits, and its PDF is byte-identical.

The package does not overclaim. It states that the physical sign of Γ(h) is OPEN. Proposition 5's "Γ(h)>0" is explicitly conditional. STATUS says "no nonlinear decay or Rung 7 decision follows". Rung 7 is OPEN.

Scope caveat (not a finding): §8 (Prop 5, Cor 6) rests on operator facts imported from [prev, Thm 1]. These are coercivity
Re(SV,V) ≥ .1‖V‖², boundedness of M and F, and T Hilbert–Schmidt. They were outside the audit scope and were not
re-audited. The paper and AUDIT.md say so.

---

## 1. Protocol actually followed

1. **START pin** (03:33:29Z): SHA-256, size, mtime, mode and inode of all 21 files, plus directory mtimes, in `hashes/START_*.txt`.
2. **Phase A (blind)**, 03:33:44Z to 04:15:06Z. Only `paper/main.tex` was opened, read in four chunks (1–250, 251–500,
   501–750, 751–1022). STATUS, HANDOFF, milestone, PACKAGE.sha256, the PDF, all of `verify/` and all sibling directories stayed unopened. This includes
   `frontier_c_fgr_gamma_positive_v2/`.
   - Hand derivations are in `blind/READING_NOTES.md`.
   - 11 independent single-threaded scripts ran (`python3 -B`, OMP/OPENBLAS/VECLIB/MKL/NUMEXPR threads = 1, TMPDIR inside the audit directory).
   - Verdicts are in `blind/BLIND_VERDICTS.md`.
   - **Freeze**: 27 files hashed into `hashes/BLIND_FREEZE_SHA256.txt` (concatenated digest `b6a77b06…631b`), then made read-only (`chmod a-w`).
   - It was re-verified unchanged at 04:38Z.
3. **Phase B (unblinded)** from 04:15:13Z.
   - Line-by-line audit of all verifier code.
   - Independent hash verification.
   - An isolated `replay/` copy, with relative paths preserved, ran `sh verify/reproduce.sh --higher --with-inputs` at 128 and 192 bits.
   - An independent TeX rebuild was compared with `cmp`.
   - An independent float re-evaluation of `trial.dat`.
   - Own mutation controls.
   - `nm -u`.
   - An overclaim sweep.
4. **END pin** (04:38:04Z): identical to START, see §9.

---

## 2. Result-by-result table

"Blind" = Phase A hand + numerics (main.tex only). "Code" = Phase B mapping to `verify/` and the replay.

| # | Result | Blind verdict and evidence | Code and replay evidence | Final |
|---|---|---|---|---|
| 1 | §2 comparison profile (2.1), variation (2.2), R<√29, e0=3e-5 | ✔. Exact sympy root isolation: D0>0, Ẏ0<0, tY0<1/8, Y0(1)<−1/500, both H0-test sides root-free on [0,1]. The true star obeys (2.1) with max ratio .091. | `multiplier.py` (byte-identical to [prev]) certifies the same polynomials by Bernstein subdivision. `balls.h` `Y(t)=Y0±1.5e-4t` (=5e0t). | **VALID** |
| 2 | Barta bound (2.3) Ω² ≥ L0(u), Ω² ≤ 4/3, period < 21 | ✔. Own exact-rational Bernstein proof of the degree-(16,3) test on [0,½]×[0,1] (117 boxes) and [½,1]×[0,¼] (35 boxes). Real orbits: min(Ω²−L0)=+.0014, inf Ω²=.10027, max period 19.84. | `multiplier.py` "orbit 16 3 rectangles 14" on the same two rectangles. The +.01 target control is rejected. | **VALID** |
| 3 | **Lemma 3** (rank ≤ 1 below .097, uniformly for 1<k≤1+1e-4) | ✔. Own 40-digit rebuild of the 704-cell bordered matrix from the text gives **exactly 4 negative pivots**: nodes 175 and 418 plus 2 border pivots. The moment block (−47.8, −.833, −.0246) is negative definite. z=.098 gives 5. | `index.c` is the identical construction (§4.2): Dirichlet at R*=11/2 via U_H=r(H−H(R*)), weight (15/4)(1.0003)√(Y_i−u)·L0/(L0−z), interpolation allowance .9+κ<1 with 9 ≤ π². Output "bordered negative index = 4" at both precisions; `--wrong-gap` is rejected. | **VALID** |
| 4 | §4 change of measure (4.6)/(4.7), e_k−e_Y identity, tilt bounds 1+3δ, L²≤3δ | ✔ rederived | Rational chain in `assembly.py extended()/thin()` | **VALID** |
| 5 | (4.8) larger interval: residual < 56e-6, .49<‖g_t‖<.53, .1438<‖H_t‖<.1456 | ✔. Interval re-check margins: 0.36 %, 0.22 %. | C certifies N∈(.278,.2781), H∈(.02093,.02094), √D<6.77e-6 and 8 table caps (§6). `assembly.py` closes the chain. Independent float values lie inside every interval (§6). | **VALID** |
| 6 | (4.9) smaller interval: residual < 151e-9, pairing < 8e-14, ‖g_t‖²>.27786, ‖H_t‖∈(.144680,.144682) | ✔ | C: N∈(.277867,.277869), H∈(.02093244,.02093246), D<2.24e-14, \|C\|<6.5e-14, mass<11. Independent: N=.2778677, H=.02093245, D=2.2218e-14, C=−5.20e-14. | **VALID** |
| 7 | **Theorem 1**, larger row: \|β−β_t\|<.000115, ‖h−h_t‖<.041, one direction | ✔. Own Rayleigh–Ritz (different basis, map and quadrature) gives β=.0871128773239=β_t−1.5e-13. Next Ritz value .10098. | `assembly.py`: 56e-6/.49<115e-6; chord criterion. | **VALID** |
| 8 | **Theorem 1**, smaller row: \|β−β_t\|<1e-11, ‖h−h_t‖<1.1e-4 | ✔. Temple 8.30e-12 + shift. | Independent: trial Rayleigh shift C/N=−1.87e-13, Temple width 8.1e-12. The trial's angle to my blind eigenvector is **4.5e-7**. | **VALID** |
| 9 | **Lemma 4** (two pointwise derivatives: .004/.027 and 11e-6/85e-6) | ✔. Hand totals .026253<.027 and 8.21e-5<85e-6. | `assembly.py projection()` encodes the same inequality with rounded-up constants (L=3.7/4.4, √(107·112)→110): .026824<.027, 8.377e-5<85e-6. | **VALID** (ES-2) |
| 10 | §6 checked local data: r_c brackets, band bounds, Φ_J''' ∈ (−.90,−.86) | ✔. r_c(k=1)=2.07591252680. Band y≤.537, y−sq/2≥.239, q+ρ∈[.3476,.3492], Φ_J'''(r_c)=−.881550. | `circle.h`: bracket tests at lo/hi with β and δ balls; 32 boxes on [2.0739,2.0781]; slope, o, y, u, hp, hpp and third hulls. | **VALID** |
| 11 | **Theorem 2** (larger interval): b_*/r_1<−.07 and b_*>.07ℓ/8 on 0<ℓ≤1e-4 | ✔. Displacement equation with multipliers β[4−(2j−1)²] over **all j∈ℤ**. b_*/r_1=−0.48389 (Galerkin M1). The independent action–angle bracket M2 keeps **both** ±n coefficients and agrees to 1.5e-8. A **collapsed one-sided** generator gives −0.829, so the "both coefficients" rule matters and the paper follows it. | C certifies `source<0` on all 32 boxes, with Lemma 4 errors added. `assembly.py arc()` closes −.00194<−.0016173 using ‖H‖<.152. The reversed-curvature control is rejected in C (`--flip-third`) and in Python. | **VALID** |
| 12 | Theorem 2: projection on I > 3e-12; trace-measure mean > 4.375e-7; ν(I) ≥ 5e-10 | ✔. ν(I)=4.16e-8, projection 1.92e-9, min b_* on I 6.05e-6 (all conservative by ~10²). | `assembly.py`: (.07d/8)²·d·1e-5 > 9e-23; dual margin 7.083e-8 > 7e-8. | **VALID** |
| 13 | Theorem 2 (smaller interval): circular limit of b_*/r_1 ∈ (−.49,−.48) | ✔. Float −0.4838920247. Arb ball with the paper's radii around my centres: [−.485315, −.482483]. | C thin ratio check passes at 128 and 192 bits. The trial itself gives −0.4838920272. | **VALID** |
| 14 | (8.1) response identity and lower bound | ✔. 200 random finite models, identity to 4.7e-15. | Scalar fixture in `assembly.py control()` | **VALID** (imports [prev]) |
| 15 | **Prop 5** (sufficient test; gradient > 3e-4; .48<W'(r_c)<.49) | ✔. ‖𝒫_I T‖ ≤ 1/(200π) ≤ 1/600; 7.083e-8 > 7e-8; 3.888e-4 > 3e-4. Equivalent form Re𝒫_I TV + 4.375e-7 > ‖SV−c+Fb_*‖_X/60. | `assembly.py` dual margin | **VALID** (conditional statement, correctly worded) |
| 16 | **Cor 6** (finitely many exceptional t ∈ [0,1]) | ✔. Fredholm plus analyticity, φ(0)>0. Example with Γ(1)=0 exceptional. | not computational | **VALID** (uses [prev] coercivity; t=1 may be exceptional, as stated) |
| 17 | **Prop 7** (zero-trace, uniform→0, PV projection changes) | ✔. Counterexample reproduced: ∫χ0χ1(eⁿx)/x − n = −2.302585 constant; n\|M_n−π\| → 4.804 (O(1/n)); ‖G_n‖∞ = π/n → 0; zero trace; Re(Tv,z0) = Re(v,Sv) ≥ .1‖v‖². | not computational | **VALID** |
| 18 | §7 analytic tails (Taylor disks, Gauss bounds) | ✔ except one constant (FS-1) | Code parameters match §7 exactly (§4.3). | **VALID** (FS-1) |
| 19 | Scope and overclaim | Γ sign open (l.57–58, 946–962, 1001–1010) | STATUS l.3 and l.26 ("no … Rung 7 decision follows"), milestone "unfiled", review "pending", AUDIT "Open" rows, replay "Dressed sign open." | **No overclaim; Rung 7 OPEN** |

---

## 3. Findings

**FS-1 (main.tex l.789–790, §7 "Gauss bounds") is a false intermediate constant with no downstream effect.**
The text says: "To bound the two auxiliary derivatives in the table and the local density test by 10^{21}, use 29(12·21+8·29·500)G_b."
In fact 29·116252·G_b = 3.60·10^{21}, using the actual G_b = 16·17^{11}·1.1^7 = 1.0686·10^{15}. With the stated cap G_b<2·10^{15} it is 6.74·10^{21}. Either way it exceeds 10^{21}.

The next sentence still holds: "10^{44} bounds every weighted integrand". The true worst x-integrand is (3.60e21)²·|5x⁴| ≤ 7.13e43 < 1e44 for |x|<1.024.
Even with the looser G_b cap (2.5e44), the 276-point Gauss tail is ≈7e-29, which is ≪ 10^{-24}. Every certified number is unaffected.

`assembly.py` does not encode this step. Its "velocity products" line checks only (10^{20})²·30<10^{44}, the defect squares. That gap is why the slip went unnoticed.
The local-density part of the sentence is fine: the flux integrand is ≈1.8e17.
Repair: write 4·10^{21}, or state the bound on the square directly.

**ES-1.** H is overloaded. It is the field (H, H_t, h) and also the scalar integral H = ∫_*ρ_Y m² (l.348, 430). "h_s" (l.237) is a mesh width.

**ES-2.** The regularity paragraph of Lemma 4 (l.512–524) is very compressed. It covers continuity of H, C² for r>0, the smooth period near circular orbits, and the finite-time generator formula. The facts are standard (a non-degenerate analytic minimum of Φ_J, plus dominated convergence), so this is not a gap.

**ES-3 (documentation).** `verify/AUDIT.md` lost its inline-math delimiters. Examples: "divided by (10^{16})", "(10^{-22})", "(10^{-24})", "near (k=1)", "by (-1/100)". STATUS.md uses `\( \)` correctly. This is cosmetic only.

**Observations (not defects).**
- O-1: ν is the Plemelj measure of jΩ/(jΩ−λ) at j=1, so T*T is the imaginary part of M, consistent with Prop 7's π.
- O-2: Several certified margins are tight but rigorous. See §6.
- O-3: `assembly.py` sometimes encodes a stronger sufficient inequality than the displayed one. Examples: 3(.09/.085)² instead of the paper's exponent 3/2; (.6/4)·42·.09 instead of (.6/4)(.085)^{-3/2}(2b)(.12/6); 22/7 and 3.14 for π. Each implies the displayed claim.
- O-4: The Γ-sign question, the PV quadrature and the full dressed solve are honestly declared open.

---

## 4. Code audit (Phase B, line by line)

### 4.1 Arithmetic hygiene (`balls.h`, all C)
- **Arb only.** Every quantity is an `arb_t` at `BITS` (128/192), from exact integers (`arb_set_si`, `frac(n,d)`).
- `divide` CHECKs `!arb_contains_zero`. `root` CHECKs `arb_is_nonnegative`.
- Decisions use only `arb_lt/arb_gt/arb_is_positive/negative`, which are true only for the whole ball. No midpoint comparison certifies anything.
- `upper/lower` use `arb_get_{u,l}bound_arf`, rounded outward.
- Analytic tails are added with `arb_add_error` (adds an upper bound of |err|) and `arb_add_error_2exp_si`.
- Gauss nodes and weights are rigorous balls from `arb_hypgeom_legendre_p_ui_root`.
- `stable()` (circle.h) expands around the exact midpoint with rigorous Markov-type remainders j⁴, j⁶, j⁶. It CHECKs |x|<1 so those bounds apply.
- **Arena.** `slot()` CHECKs `used<CAP`. I traced every `mark/used` scope in `moments`, `integrate`, `circle`, `local`, `edge` and `block`. Persistent slots (gg/bb/aa/hh, y[0]/v[0], hp/hpp/third, accumulators) are allocated before their marks. Values are copied (`arb_set`) before scopes are released. No dangling-slot use was found.
- **Threads.** `flint_set_num_threads(1)` is CHECKed. Compilation uses `-O3 -ftrapv -fno-fast-math -Wall -Wextra -Werror`.
- **Input parsing.** Exactly 3+1536 integers, header `16 12 8`, trailing data rejected (`fscanf(" %c")==EOF`), and Σ|c| < 14.27 checked in Arb.
- Dead helpers (`rounded`, `show`, `lower`, `positive_part`) are unused. They are harmless (`-Wno-unused-function`).
- **`nm -u`** on my own builds (same flags, 128 and 192): **no libm symbol**. No sqrt/pow/exp/log/trig symbols. The imports are libc I/O (`fopen, fscanf, printf, puts, fprintf, setbuf, strcmp, exit`), the stack protector, and FLINT/Arb entry points. The only linked libraries are `libflint.24` and `libSystem`.
- The C sources have no `double`/`float`, no `math.h`, and no `*_get_d`.
- Trusted base: FLINT 3.6.0 rigorous-ball contracts, clang 17.

### 4.2 `index.c` ↔ Lemma 3
- Cells i=0..703 at h=1/128, with t_i=(ih)²/29, Y_i = upper(Y0(t_i)+1.5e-4·t_i). Zero potential for t>1, or when Y_i ≤ 0.
- The left endpoint is the cell supremum because the true y decreases.
- Moments m_i = (15/4)(1.0003)∫√(Y−u)u^i·L0/(L0−z) du use the arctanh formula and the recurrences q_{i+1}=v_i−dq_i and v_{i+1}=y v_i(2i+2)/(2i+5), with d,e = .695 ∓ √(.695²−2(.0987−z)). All of these were checked by hand.
- P1 mass (h/6)[[2,1],[1,2]], border ∫φ r m_j, block −∫r² m_{j+k}, stiffness τ/h with τ=.9, Dirichlet at both ends.
- Symmetric elimination with nodes first, then the 3×3 block. Sylvester counts the negative pivots, and every pivot is CHECKed nonzero.
- The moment block is negative definite (Hankel of a positive measure; numerically confirmed blind). Haynsworth therefore gives 4−3=1.
- The interpolation allowance coefficient (15/4)(1.0003)(2/3)(987/17)/(9·128²) uses 9 < π², which is conservative.
- **k-uniform**: the majorant uses B(3/2,k+1) ≥ 2/3−2k/5, u^δ ≤ 1, and the Barta bound.

### 4.3 `mode.c` and `circle.h` ↔ §4, §6, §7

| Paper | Code | Match |
|---|---|---|
| G = Σc_{ijl}T_i(χ)T_j(ζ)L^l, position i+16(j+12l), /1e16 | `initialize`, `radial_poly`; chain rule χ'=c/u², χ''=−2χ'/(45u) | ✔ |
| P: 5x⁴dx·3z²dz; u=Y(1−x²), σ²=2sYx²z², J²=2sYx²(1−z²) | x: 276-point Gauss with weight 5x⁴; z exact via A_l, A_l/A_{l−1}=2l/(2l+3); uniform z via (2l+3)A_l/3 | ✔ |
| e = (ρ+q−β_t)G − 6(2(y−u)−sq)G_s − 4σ²G_ss − ρm | `moments`: c·u0 + cs·u1 + css·u2, with the z² = 1−(1−z²) carry 29·prev·f_l = −css·u2_{l−1}f_{l−1} (verified); mean subtracted at l=0 | ✔ |
| Mean ball formed before squaring; centred integrals with exact mean fixed | `avg ± 1e-24` before `mean`, `varG`, `D` | ✔ |
| Table: N, H, √D, ∫v_G and 8 root caps; thin N, H, D, \|C\|, mass | `block(1)`, `block(0)` CHECKs: the same 13 numbers in the same order | ✔ |
| Profile: 62 panels in units 1e-12; d_s=.8 at 0, d<.4r, d<.51; l>0, h<1.01, v0<2, (v0d+3d²h²)/(1−d/r)<.9l; ±s·1e-14, r·1e-14 | `integrate`, `safe`; `CHECK(count==62)` | ✔ |
| Taylor recurrences P_n, Y_{n+1}, V_{n+1} (r=0 and r>0); degree 114; +2^{7−114} | `advance`, `value` (recurrences re-derived by hand) | ✔ |
| x: n=276, τ=1.36 → < 1e-24 per inner integral; r: n=80, τ=5, Σ lengths < 6 → < 1e-22 per integral | `NX=276`, `NR=80`, `tiny(24)` per inner integral, `tiny(22)` per accumulated integral | ✔ |
| Larger interval: Y = y_1 + t0s/40, ρ_Y = Y^{5/2}, q_1 | `z = value + s/400000`, no extra radius on q or ρ | ✔ |
| Smaller interval: y ± δs/40, q ± δ/10, ρ ± 1e-14 | `add_error(eta·s/40)`, `eta/10`, `eta` | ✔ |
| End checks 0<y1(r_e)<1e-10, y1'(r_e)<−.076 | `Yend ± 29η`, `Vend ± 6η` | ✔ |
| Layer \|G\|<2, \|e_k\|<1/5 (y ≤ 7.3e-5, ρ<1e-10, \|T_j(ζ)−1\| ≤ j²(1−ζ)) | `edge()`: r∈[r_e, r_e+.0012], y∈[0,7.3e-5], q = Q0 ± 2e-5, ±16ρ for ρm | ✔ |
| H' = rρm_k; H'' = p y^{p−1}E_0[Dg] − 2H'/r; Φ_J''' = ρ' − (2ρ+6q)/r (l.587) | `local()` (third = −rqc − (2ρ+6q)/r = Φ_J''', **not** Φ'''; my blind value was the same Φ_J''') | ✔ |
| 3δ tilt on the base root mean square of the angular average | `m += 3δ√(E gn²)`, `b += 3δ√(E dn²)` | ✔ |
| Brackets [2.074,2.078] / [2.0759125255,2.0759125285]; band ±1e-4; 32 boxes | `circle()` with β = β_t ± 115e-6 / ± 1e-11 and δ = 1e-4 / 1e-14 | ✔ |
| d_c = −H'/(3β); limit (H''d_c + Φ_J'''d_c²/2)/‖H‖²; Lemma 4 errors | `circle()`; `ne, de` added once to hulls; norm ∈ (.14466,.14470) | ✔ |
| "10^{21}" auxiliary bound (l.789–790) | not encoded (see FS-1) | slip, harmless |

**Uniformity in k** holds across both slabs, 1<k≤1+10^{-4} and 1<k≤1+10^{-14}:
- **Index:** a uniform majorant.
- **Larger interval:** the integrand is built on the single majorant profile Y ≥ y_k. Analyticity of Y on every disk is covered by "Re(r+z)² ≥ 0 off the first panel; center correction < 2e-6 on it". The change of measure is in `assembly.py`.
- **Smaller interval:** explicit δ balls on y, q and ρ, plus the 3δ tilt terms in `assembly.py thin()`.
- **Local data:** δ balls in `locfreq` and `local`, and p = 5/2 ± δ.
- **Layer:** y ≤ 7.3e-5 covers both slabs.

### 4.4 Python stages
- **`assembly.py`:** every rational inequality of §§4–8 was re-derived (§2 rows 4–16). Fractions are exact. The constants are conservative re-encodings (O-3). FS-1 is not encoded.
- **`multiplier.py`:** byte-identical to [prev]'s copy (hash 85e7fdc8…). Exact Bernstein subdivision; restricted outer rectangle justified by Y0(½)+5e0 < ¼; +.01 control.
- **`replay.py`, `reproduce.sh`, `build.sh`:**
  - Inventory equality, receipt binding, input hashes and the contract-text check.
  - Byte checks, each with a one-byte mutation control.
  - Negative controls are required to exit with code 2 and the expected reason.
  - Cross-precision byte equality.
  - Three TeX passes with warning regexes and five synthetic controls; 13 pages, 7 result labels, 20 equation labels; text anchors; PDF compared byte for byte.
  - All scratch is package-local (`.replay.XXXXXXXX`, HOME, TMPDIR, TEXMF*). SOURCE_DATE_EPOCH is fixed.
  - Environment assumptions (documented): `/opt/homebrew` FLINT, `cc`, TeX Live.

### 4.5 Independent verification of `trial.dat` (no use of the search, no reuse of C formulas)
`unblinded/scripts/ub_trial.py` is independent of the C code:
- a fresh mpmath Taylor profile (dps 34, own step rule);
- 141 radial panels × 24 Gauss points, graded to r_e;
- **Gauss rules in both x (80) and z (24)**;
- numpy Chebyshev evaluation with its own chain rule.

Exact checks: Σ|c| = 14.267741 < 14.27. Σ|c|i² gives |G_s| ≤ 27.865 < 28. |G| ≤ 14.775 < 16.

| Quantity | Independent float | Certified (C, both precisions) | Margin to cap |
|---|---:|---|---:|
| thin N | 0.2778676572 | (.277867, .277869) | centred |
| thin H | 0.02093245049 | (.02093244, .02093246) | centred |
| thin D | 2.2218e-14 | < 2.24e-14 | 0.8 % |
| thin C | −5.198e-14 | \|C\| < 6.5e-14 | 20 % |
| broad N | 0.2780038106 | (.278, .2781) | 1.4e-5 relative at the lower end |
| broad √D | 6.76379e-6 | < 6.77e-6 | **0.09 %** |
| broad ∫v_G | 0.0187875 | < .0188 | **0.07 %** |
| √∫E_P(G+6sG_s)² | 1.760003 | ≤ 1.761 | **0.06 %** |
| √∫E_P[s(12G_s+8sG_ss)]² | 2.925786 | ≤ 2.927 | **0.04 %** |
| √∫* v_G, ρ²v_G, s²Y³v₀ | .137068, .018907, .159278 | .138, .019, .160 | .7 %, .5 %, .5 % |
| √∫∘ m², ρ²v_G, s²Y³v₀ | 11.8022, .037982, 1.005971 | 12, .039, 1.010 | 1.6 %, 2.6 %, .4 % |
| H_t'(r_c), H_t''(r_c) | .0503768, −.0324196 | hull (.05,.0508), (−.0334,−.0315) | inside |
| trial circular ratio | −0.4838920272 | (−.49, −.48) | inside |

The trial's angle to my blind Rayleigh–Ritz eigenvector is **sin = 4.5e-7**. The trial is the mode.
The sub-0.1 % caps are rigorous Arb certificates, since the quadrature allowances are ~1e-22. They leave little slack for future edits.

---

## 5. Replay (isolated `replay/` copy)

- `replay/recurrence/frontier_c_fgr_gamma_positive/` plus the 11 sibling inputs, at their relative paths (`replay/recurrence/...`). That is 32 files, all re-hashed OK in the copy.
- **Run 1** (04:26:14–04:28:47Z) used Python 3.15.0 from `/opt/homebrew/bin`, as AUDIT.md documents.
  - Every Arb and rational stage passed at 128 and 192 bits.
  - The PDF stage aborted with `pdflatex: command not found`. **That was my error:** the PATH I set omitted `/Library/TeX/texbin`. Log: `unblinded/out/replay_run1_texpath_missing.log`.
- **Run 2** (04:29:40–04:32:35Z, 175 s): **EXIT 0**. Log: `unblinded/out/replay_run.log`.
  - Inventory and receipt agree (20) before and after. Read-only context agrees (11). The contract text matches.
  - `multiplier` and `assembly` outputs byte-match, and their mutations are rejected.
  - **128-bit**: `--wrong-gap` rejected (`count==MOM+1`). `--flip-third` rejected (`arb_is_negative(source)`). Mutated trial (c₀₀₀ − 1/100) rejected at `arb_gt(hp…`. The output matches `cap.log` byte for byte.
  - **192-bit**: the same three rejections, and a byte match to `cap.log`.
  - **Cross-precision**: byte match.
  - TeX: final log clean, the five synthetic warning controls are rejected, 13 pages, seven results, 20 equations. PDF SHA256 `093165a8…bd479` matches the package.
- **Independent rebuild** (`unblinded/texbuild/`) through the package's `build.sh`, in a `.dev` work directory of the copy whose outputs were then moved out:
  - `cmp` against the **original** `paper/main.pdf` reports **identical**, 392 589 bytes, 13 pages by pdfinfo and by form-feed count.
  - Final `main.log` has **0 genuine warnings**. The single "warning" substring is the `infwarerr` package banner.
  - Passes 2 and 3 have 0 warning lines. Pass 1 has 51 expected first-pass undefined-reference and rerun notices.
  - 0 overfull, 0 underfull, 0 missing characters, 0 `!` lines.
- **Hashes**: all **20/20 PACKAGE.sha256** and **11/11 INPUTS.sha256** were verified independently with `shasum` on the original tree. The inventory is exactly 20 files plus the manifest. The 19 milestone evidence hashes are bound to PACKAGE. `unfiled: true`, `review: pending` (`unblinded/out/hash_verification.txt`).
- **Own controls** (`unblinded/out/own_negative_controls.txt`), using my own builds:

| Mutation of a private trial copy | Result |
|---|---|
| none (positive control) | exit 0, stdout identical to `cap.log` lines 2–8 |
| global sign flip | rejected at `circle.h:133` (hp range) |
| c_{15,0,0} += 1e-7 | rejected at `mode.c:232` (√D cap), so the residual certificate is sensitive |
| one integer missing | rejected at `mode.c:25` |
| trailing token | rejected at `mode.c:29` |
| built-in `--wrong-gap` / `--flip-third`, 128 and 192 | rejected (`index.c:89`, `circle.h:140`) |

---

## 6. Tight margins (all rigorous)
- Residual cap 5.5796e-5 vs 56e-6 (0.36 %).
- ‖g_t‖ lower .49106 vs .49 (0.22 %).
- Eigenvalue radius 1.1429e-4 vs 1.15e-4 (0.6 %).
- C caps at 0.04–0.09 % (§4.5).
- Prop 5 margin 7.083e-8 vs 7e-8 (1.2 %).

The larger margins are the thin Temple bound (14 %), the arc sum (20 %) and the projection (~10²×).

---

## 7. Blind vs unblinded diff

| Item | Blind (frozen 04:15:06Z) | Unblinded | Change |
|---|---|---|---|
| Counts | F0 SG0 LRG0 FS1 ES2 | F0 SG0 LRG0 FS1 **ES3** | ES-3 added (AUDIT.md delimiters, documentation only) |
| FS-1 (l.789–790) | false constant, no effect provided the code uses ≤1e-24 | confirmed: code uses `tiny(24)`; `assembly.py` does not encode the step | sharpened, not changed |
| "Φ'''" in Theorem 2 | computed −0.881549639592 | the code's `third` is Φ_J''' = ρ'−(2ρ+6q)/r (l.587), the same quantity | none |
| Lemma 4 totals | .026253 / 8.21e-5 (exact constants) | code .026824 / 8.377e-5 (rounded-up L, 110) | both < .027 / 85e-6 |
| \|r_1\| lower bound | .1443ℓ | code .1428ℓ (22/7 for π) | both > ℓ/8 |
| Lemma 3 | 4 pivots, own rebuild | `index.c` is the identical construction, 4 at both precisions | confirmed |
| Theorem 1 | RR β = β_t − 1.5e-13 | trial Rayleigh shift −1.87e-13; angle to RR vector 4.5e-7 | confirmed |
| Deferred items (BLIND §"Phase B") | Arb hygiene, nm, k-slabs, trial, tails vs code, replay, controls, hashes, PDF, overclaim | all resolved ✔ (§§4–5, 8) | — |
| Tight margins | 0.36 %, 0.22 %, 0.6 % | plus C table caps at 0.04–0.09 % | noted (O-2) |

No blind verdict was reversed.

---

## 8. Overclaim check
- STATUS l.3: "**The physical sign of Γ(h) remains open.**"
- STATUS l.26: "no nonlinear decay or Rung 7 decision follows. Independent proof review is pending."
- milestone: "unfiled", review "pending", "self-consistent radiation sign remains open".
- AUDIT.md lists PV quadrature, the exterior field and physical radiation as open.
- `replay.py` ends with "Dressed sign open."
- main.tex: l.58 "Γ is still open"; Prop 5's Γ(h)>0 is conditional ("would give"); l.946–962 says that neither Theorem 2 nor Cor 6 proves the physical radiation sign.

Γ(h)>0 is **not** claimed. **Rung 7 is explicitly OPEN.** (`unblinded/out/overclaim_sweep.txt`)

---

## 9. Integrity, constraints and timeline

**Constraints.**
- Zero git commands were run.
- No registry, handoff or memory was updated.
- Target and siblings were read only. Copies were made with `cp -p`, which reads only.
- All outputs are under this directory, and TMPDIR was this directory's `tmp/` (now empty).
- **One disclosure.** The Claude Code harness keeps its own capture of background-command stdout under `/private/tmp/claude-501/…/tasks/`. It did so for replay run 1, which I launched in the background. That capture held only a `tail -5`, because the full log was redirected here. Every later run was in the foreground. The audit commands themselves wrote nothing to /tmp.

**UTC timeline** (times from `TIMELINE_UTC.txt` and file mtimes):

| UTC | Event |
|---|---|
| 03:33:18 | audit start, directory created |
| 03:33:29 | START SHA-256 and stat pinned (21 files) |
| 03:33:44 | Phase A begins (main.tex only) |
| 03:50:49 | reading notes complete (§§1–8 by hand) |
| 03:58:25 – 04:13:03 | blind scripts: bl_star, bl_barta, bl_index, bl_mode (conv, final), bl_bstar, bl_response, bl_arith, bl_table, bl_arb_circle |
| 04:14:59 | BLIND_VERDICTS.md written |
| 04:15:06 | **BLIND FREEZE** (27 files hashed, chmod a-w) |
| 04:15:13 | Phase B begins (STATUS/HANDOFF/milestone/verify) |
| 04:26:00 | 20+11 hashes independently verified |
| 04:26:07 | replay tree built |
| 04:26:14 – 04:28:47 | replay run 1 (numerics OK; PDF stage failed: auditor PATH) |
| 04:26:28 | own builds; `nm -u` |
| 04:29:40 – 04:32:35 | **replay run 2: EXIT 0** (128 and 192 bits, PDF byte match) |
| 04:32:58 – 04:33:26 | independent TeX rebuild; `cmp` identical |
| 04:33:32 | independent trial re-evaluation (all inside) |
| 04:34 – 04:37:02 | own mutation controls |
| 04:37:42 | overclaim sweep |
| 04:38:04 | **END pin; identical to START** |
| 04:38:26 → | report written |

**START / END hash and stat table.** START was pinned at 2026-12-19T03:33:29Z and END at 2026-12-19T04:38:04Z.
Directory mtimes are identical too: `.` 21:21:34, `paper` 21:17:09, `verify` 21:18:58 (local −0500).
The table is generated mechanically from `hashes/START_*.txt` and `hashes/END_*.txt`:

| File | Size | mtime (local −0500) | SHA-256 (START) | END |
|---|---:|---|---|---|
| `HANDOFF.md` | 4361 | 2026-12-18 21:18:26 | `1fd457bef5ff1a9dc6a62630634e5cfb8cb8246ae8da6094254289095c9c06ef` | identical |
| `PACKAGE.sha256` | 1650 | 2026-12-18 21:19:13 | `a6c0890ed38a34664865dae3067b2567992723c9c0c7aa75b21faf9db9ea84cb` | identical |
| `STATUS.md` | 3550 | 2026-12-18 21:18:26 | `6dc37abe7ccf1a9a76c1dc48983e25afb2e910a8cafac81014dd7c37b42a1e5e` | identical |
| `milestone.json` | 6768 | 2026-12-18 21:19:13 | `71d13c061def7947b00aa08e99bc544d90056cfeb2f4a786ff759259e6e93706` | identical |
| `paper/main.pdf` | 392589 | 2026-12-18 21:17:09 | `093165a8208a9932ffb0136d07c8596aa91bab5750d92f8c7a108e62c5dbd479` | identical |
| `paper/main.tex` | 44442 | 2026-12-18 21:16:31 | `9eec8fb6c22f937e7004a0fac0fd82b251be275a07eb5bca43bf0335b34aceac` | identical |
| `verify/AUDIT.md` | 5978 | 2026-12-18 21:18:58 | `2be9e6c6353ac463286b21e645391f20ee682e8fe5ab837361eb63b43ea3ed81` | identical |
| `verify/INPUTS.sha256` | 1266 | 2026-12-18 21:17:09 | `4583ebe9595e1815c4f44a76adec995ae4275f6549f9bea97cb7791593ee3ce2` | identical |
| `verify/assembly.log` | 440 | 2026-12-18 21:15:15 | `38e657c054d37f16dcbf3da12e3ef4e2df177622781b330edac163981c0bbac3` | identical |
| `verify/assembly.py` | 6737 | 2026-12-18 21:11:11 | `d03aeeccb8bf81530d0b1bd488ab3a7048d419f0e9a44e3ece59237ca61171f1` | identical |
| `verify/balls.h` | 2852 | 2026-12-18 20:58:29 | `92cefe0ab3238f0fe6021c30fb7b1f41bc392f0355695051e4559c5b7187f837` | identical |
| `verify/build.sh` | 1036 | 2026-12-18 20:59:51 | `6e4eb8f06a4763c9f2cf50e2a673c37b5f49bef7b57723f36b138709db1d3f59` | identical |
| `verify/cap.log` | 509 | 2026-12-18 21:09:31 | `fc24c6c0ea8f88655e934554c39640d805a803b7950c3bf370304db79f653c6e` | identical |
| `verify/circle.h` | 6905 | 2026-12-18 21:07:31 | `0a253a1168bd28905933bad607f58a4d4ba3638aef0aa99214355b3f0c559ae1` | identical |
| `verify/index.c` | 3702 | 2026-12-18 20:58:29 | `079d2f8954e1e64d9a81cb686d650e6c8e8e48b5df28232d8779baced6c5948c` | identical |
| `verify/mode.c` | 11030 | 2026-12-18 21:07:31 | `067560c3e549cd60fb77a33bd9131e4c049151a99f4511a0f202612fbf67dead` | identical |
| `verify/multiplier.log` | 502 | 2026-12-18 21:15:15 | `f6261378950717aa6795abbf665c95d05a4c8e1d9e6766363dc6279ccbc89646` | identical |
| `verify/multiplier.py` | 3950 | 2026-12-18 20:59:51 | `85e7fdc8599d18946945f53204f013d2e09a05aa79a1a6d36da4febed0585200` | identical |
| `verify/replay.py` | 7526 | 2026-12-18 21:17:33 | `630682f145db1d396008a6e110e6a4e21635ad716ce129d82f680e0fbcd03bbc` | identical |
| `verify/reproduce.sh` | 550 | 2026-12-18 20:59:51 | `e61c4070bee73e4bb7d63bb4ccf3e43b67329ebc38e526c862dc64af564a7e15` | identical |
| `verify/trial.dat` | 23280 | 2026-12-18 20:57:26 | `90dc8a9fb1c169b95a5c829bf052d553283c679e5cdad264a238a98425347568` | identical |

**Result: 21/21 files byte-identical with identical size, mtime, mode and inode, START → END: YES.** No symlinks exist in the target. All 11 sibling inputs re-hash OK at END.

---

## 10. Artifact index (this directory)
- `blind/`: frozen Phase A material (27 files). `READING_NOTES.md`, `BLIND_VERDICTS.md`, `scripts/` (le_common, orbit_common, mode_rr, bl_star, bl_barta, bl_index, bl_mode, bl_bstar, bl_response, bl_arith, bl_table, bl_arb_circle) and `out/`. Freeze digest: `b6a77b0668d20b5c1b2a2e15f9783630d5f6972bfb613d349738a6256a74631b` (concatenation), with per-file hashes in `hashes/BLIND_FREEZE_SHA256.txt`.
- `hashes/`: START/END SHA-256, stat and directory stat, plus pin times and the blind freeze.
- `unblinded/scripts/ub_trial.py` and `unblinded/out/`:
  - `hash_verification.txt`, `replay_tree_sha256.txt`;
  - `replay_run.log` (EXIT 0) and `replay_run1_texpath_missing.log`;
  - `tex_pdf_check.txt`, `texbuild_stdout.txt`, `nm_u.txt`;
  - `ub_trial.out`, `own_negative_controls.txt`, `overclaim_sweep.txt`.
- `unblinded/build/`: my builds index/mode at 128 and 192 bits. `unblinded/controls/`: mutated trial copies and their outputs. `unblinded/texbuild/`: rebuilt PDF and logs.
- `replay/recurrence/…`: the isolated replay copy (32 files, unchanged by the replay; the inventory check passed at its end).
- `TIMELINE_UTC.txt`.

*Report completed 2026-12-19T04:41:31Z.*
