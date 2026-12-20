# REVIEW — Frontier C · Shot 9 (`recurrence/frontier_c_sub_half_passage/`)

**Type:** strict, blind, hostile, cross-model audit of the full package.
**Auditor:** Claude Opus 5.5 (`claude-opus-5-5`). The package was produced by Codex, per `milestone.json`.
**Date:** 2026-12-19, UTC 18:22:38Z → 19:12:25Z (END pin), report written afterwards.
**Object:** `paper/main.tex`, 35 pp., 19 numbered results, 64 labelled equations, plus its 15-file
replay package and 21 read-only sibling inputs.
**Output location:** only `recurrence/independent_audit_frontier_c_shot9_20261219/`.

---

## 0. Bottom line

* **All 19 results survive.** Verdicts are OK for 19/19, both blind and unblinded. I found no false
  result, no serious gap and no local repairable gap. Every exponent in the four pillars was
  re-derived by hand. I then checked them with exact rational arithmetic, mpmath finite-part
  quadrature on real Plummer and Lane–Emden polytrope orbits, randomized supporting-line tests,
  grazing-orbit quadratures, and a true-dynamics Plummer kick train. Each check had a working
  negative control.
* **The replay reproduces exactly.** I ran `sh verify/reproduce.sh --with-inputs` serially in an
  isolated mirror with the recorded toolchain (Python 3.15.0, pdfTeX 1.40.29 / TeX Live 2026,
  pdfinfo 26.02.0). Every check passed:
  * 15/15 PACKAGE hashes and 21/21 INPUTS hashes;
  * the 8 shared proof passages;
  * 230 exact + 70 adversarial pairs, with logs byte-identical to the shipped logs under both
    Python 3.15.0 and 3.10.14;
  * a final TeX pass with 0 warnings;
  * 35 pages, 19 results, 64 equations;
  * a PDF byte-identical to the shipped one by `cmp` (SHA-256 6baab088…4939).
* **Rung 7 is not overclaimed.** Every mention in the paper, STATUS, HANDOFF and AUDIT says Rung 7
  "remains open/OPEN".
* **The target was untouched.** The END pin is 100 % identical to START: 16/16 SHA-256, plus size,
  mtime and mode of every file and directory. All 21 sibling inputs still match.

## 1. Finding counts (final)

| F | SG | LRG | FS | ES |
|---|----|-----|----|----|
| **0** | **0** | **0** | **0** | **6** |

Severity scale: **F** fatal · **SG** serious gap · **LRG** local repairable gap · **FS**
false/overclaiming statement · **ES** editorial/stylistic. Equation numbers below are the
authoritative ones from the rebuilt `main.aux` (`unblinded/label_numbers.txt`).

* **ES-1** l.1521 (proof of Prop 12): the R^{-6} floor term carries an extra √ℓ. The derivation
  gives r·R^{-6}, so the paper overestimates harmlessly.
* **ES-2** l.1559–1562 (eq. (6.8) `mixedtrace`): the ℓ in "√R ℓ" is folded into "up to Cℓ²" without
  comment. Harmless. (The blind file mis-cites this as (6.7); see §6.)
* **ES-3** Thm 18, (10.1) `forbid`: the quantifier on R in "(1 ≤ R ≤ T)" is implicit. The proof
  contradicts the bound at one R(K), so the statement refutes a bound asserted for all
  R ∈ [1,T]. Writing "for all 1 ≤ R ≤ T" would make this explicit.
* **ES-4** The writing is extremely terse throughout: Lemma 13, Lemma 4, the chart-motion bounds
  (4.8)/(4.9), and the Lemma 8 ζ-sampling step. Every step I expanded closed.
* **ES-5** (informational) Thm 18 is asymptotic in K. In a concrete Plummer realisation with one
  fixed pulse shape, the ν-sweep of width 2π/√K must stay inside the elliptic, nonresonant
  parameter rectangle. That needed K ≈ 1.6×10⁶. At K = 6400 and 409600 the sweep leaves the
  window and the disk escapes. The proof states the requirement explicitly (l.2398–2412,
  2447–2448), so this is not a defect.
* **ES-6** (cosmetic) Five labelled equations are never `\ref`'d: `square` (1.2), `A` (2.11),
  `mixedtrace` (6.8), `dyad` (7.1), `summation` (7.2).

Two suspicions from the blind read were **resolved by the text itself**. First, Ω_P is the *radial*
frequency (2.8), so 𝒜 ⊂ 𝒞 holds, including at boundary labels through the C¹ statement of Lemma 7.
Second, the N-independence of ‖∇_λ q_i‖ follows from unit-time ζ-sampling plus the continuous
p = −1 L*L estimate.

## 2. 19/19 verdict table

| # | Label | Result | Blind | Final | Principal evidence |
|---|---|---|---|---|---|
| 1 | `main` | **Thm 1** Two passage bounds | OK | **OK** | §7 re-derived; B2 rows (1,1,4) → γ=½, b₀=4, d₀=7/2, p=4/3 and (3/2,3,0) → γ=3/5, b₀=27/5, d₀=24/5, p=5/4; b₀−d₀ ≡ γ; equality counterexamples; 4 mutated-row controls |
| 2 | `road` | **Thm 2** A continuum criterion | OK | **OK** | secant (8.4); r³Z′ = 2Ar⁴−2C (B3); maximum principle via concavity of x^{3/4} (8.5); fixed-point contradiction through (2.4) ¾-bound |
| 3 | `transfer` | Lemma 3 Square estimates | OK | **OK** | hand (weighted Young, kernel (1+\|·\|)^{-5/2}) |
| 4 | `regular` | Lemma 4 Uniform calculus on regular sets | OK | **OK** | hand (turn transversality, \|Y(r)\| ≤ r^{-1/2}‖Y‖) |
| 5 | `compare` | Prop 5 Comparison at fixed actions | OK | **OK** | sign chain (3.1)–(3.4) re-derived; 1/8 − Cδ^{1/7} ≥ 1/16 |
| 6 | `tracegain` | Lemma 6 Differentiated observation | OK | **OK** | L*L kernel ν^{2p+2}(1+X\|r−r′\|/ν)^{-2}, Schur min(ν^{p+2}, ν^{p+3/2}X^{-1/2}), sampling, slow part |
| 7 | `modulus` | Lemma 7 Regularity in the labels | OK | **OK** | period T = ∫Q^{-1/2}du/√(u(1−u)); h log(2/h) modulus (4.11); B3 φ-form |
| 8 | `free` | Lemma 8 Free sums | OK | **OK** | (4.12)/(4.13); N-independence; Hilbert/Schur cross terms ℓ²e²/D |
| 9 | `mid` | **Prop 9** Midpoint estimate | OK | **OK** | pillar (a), §3 |
| 10 | `sign` | **Lemma 10** Sign in the two turn variables | OK | **OK** | pillar (b); B3 + B4 |
| 11 | `anchor` | Lemma 11 Frequency increments in a good chart | OK | **OK** | Abel (6.5); interpolation (R^{-3/2})^{2/3} = R^{-1}; (6.4) |
| 12 | `harmwork` | **Prop 12** Transport away from harmonic orbits | OK | **OK** | pillar (b) |
| 13 | `compactgrad` | Lemma 13 Fixed-law derivative, uniform force norm | OK | **OK** (ES-4) | (8.3) by polarization; dominated convergence, parity at r = 0 |
| 14 | `movingedges` | **Cor 14** Moving edges | OK | **OK** | pillar (c); B5 |
| 15 | `core` | Prop 15 Twist can disappear on an open set | OK | **OK** | G(P)+r²H₀(P) = G(U_c); 𝒜² = π∫; constant C₁ |
| 16 | `opensweep` | **Prop 16** Open union of null critical sets | OK | **OK** | pillar (d); B3 construction |
| 17 | `swaps` | **Prop 17** Weak height distributions invisible to a fixed field | OK | **OK** | pillar (d) |
| 18 | `pulses` | **Thm 18** Lower bound for prescribed-force transport | OK | **OK** (ES-3, ES-5) | pillar (d); B2 + B6 |
| 19 | `poly` | Lemma 19 Uniform period and polynomial flow bounds | OK | **OK** | monodromy unimodular, Schur triangularisation ⇒ (1+\|s\|)^5 (A.3) |

## 3. The four pillars

### (a) Prop 9 and Thm 1 row 1: q = 1, γ = ½, b > 4, crossing log 7/2
* **Path family and splitting.** The same family of paths is tracked on all subintervals. Paths that
  leave the buffer cost O(Re²) in volume (Cauchy–Schwarz in time), and that is ≤ Ce once
  Re ≤ ℓ^{-4}. Each node is split at its time midpoint. The binary-tree identity
  Q_{L∪H} = Q_L + 𝒰(a_L,a_H)Q_H holds, padding goes on the right only, and both evaluation maps
  preserve volume (they are free translations).
* **(5.2) distance.** dist_r = |ΔI| + |Δθ|/r, and ∫ dist_r ≤ CAe_L.
* **(5.3).** The minimum over u of u·r√D + D^{-1/2}(Ae_L/u)^{1/2} sits at u³ ∝ Ae_L/(r²D²), where
  both terms equal D^{-1/6}(rAe_L)^{1/3}. With the paper's u the sum is exactly
  2·D^{-1/6}(rAe_L)^{1/3}; the true minimum constant is 3·2^{1/3}/2 (B2, exact). Hölder over the
  disjoint nodes gives (R/r)^{1/3}, which cancels r^{1/3} exactly. The band sum Σ_D D^{-1/6} < ∞.
* **(5.4) root inequality.** A ≤ C(ℓ + Re + ℓ²(ReA)^{1/3}) gives A ≲ ℓ³√(Re), which is ≤ ℓ precisely
  at Re ≤ ℓ^{-4}: the threshold is exactly break-even. The control v = 3 fails (B2).
* **Bookkeeping.** The LP min 3u+v = 7 at (u,v) = (1,4) gives d₀ = 7/2. Closed forms:
  γ = q/(q+1), d₀ = 2u − (u−v)/(q+1), α = u + v/(2q+1), p = 1 + 1/(2q+1), b₀ = 2(α+1)/p − 1.
  Row 1 gives p = 4/3, α = 7/3, b₀ = 4.
* **The prior.** γ(139/120) = 139/259 is reproduced.

### (b) Prop 12 and Thm 1 row 2: q = 3/2, γ = 3/5, b > 27/5, crossing log 24/5
* **Harmonic sweeps.** P = Ar²+B+C/r² ⇔ B(s) = 2sP(√s) is quadratic, which gives T = π/√(2A) and
  every finite-part derivative zero (B3). The relation 2B″ = 4πρ + m/r³ is verified symbolically,
  including for Plummer.
* **Finite-part identity (6.2), by hand.** I re-derived F_a, F_c, the affine F_ac, F_aF_c = κD with
  κ < 0, and the half-integer-only cut expansion (so 𝔏 = FP).
* **(6.2), numerically** (B3, mpmath dps 34, Gauss–Legendre in φ). T_a, T_c and T_ac from the
  finite parts agree with central finite differences of T(a,c) to about 10 digits. Cases:
  * Plummer at (a,c) = (0.3,1.2), (0.05,2.0), (1.0,1.6);
  * Lane–Emden k = 2, 1.25, 3.25, with analytic B′, B″, B‴.

  Negative control: dropping ¾κ𝔏(Q^{-5/2}) breaks agreement in every case.
* **Supporting line for x^{5/3}** (B4). x^{5/3} ≥ tangent on 2×10⁵ pairs. 𝔏(p^{5/2}) < 0 for
  nonconstant affine p. Under the two critical-point constraints, 𝔏(W^{5/3}) ≥ 0 held in all 744
  random admissible W, with minimum 0.077.

  Negative controls: without constraints, 1667/3000 draws violate; with one constraint, 292/931
  violate; the non-convex g gives both signs. Hence T_ac = ¾κ𝔏(Q^{-5/2}) < 0 unless the sweep is
  harmonic.
* **Area and sampling.** Area O(σ) follows from monotonicity of T_a in c with |T_ac| ≥ c₁. The
  sparse/window sampling (6.6) was re-derived in both regimes: Dσ ≤ 1 by node counting, Dσ > 1 by
  averaging length c₃/(Xℓ) ≤ b.
* **Proof terms.** The anchor gives an R^{-1/2} gradient error, the cutoff the area can afford. The
  velocity-cost powers are rD, r√R, r^{3/2}√D, √r R^{1/4}√D. Per band the cost is ℓ²; summed over
  bands it is ℓ³. The LP gives (q,a) = (3/2, ½). Row 2 gives p = 5/4, α = 3, b₀ = 27/5, d₀ = 24/5.

### (c) Thm 2 and Cor 14
* **Force distance versus enclosed mass.** I re-derived D_out ≤ d(1+‖g₁₂‖) and the lower bound by
  contradiction: shrinking components, the affine-in-r⁴ interpolation (8.5) with concavity of
  x^{3/4}, and the ¾-Antonov fixed point.
* **(8.6) leak.** The enclosed-mass representation with the circular step subtracted per j is exact
  given equal j-marginals. B5 shows the subtraction is essential: outer-strip slope 1.5001 with it,
  versus 0.997–0.999 (order H) without.
* **d_F ≤ C(h₀³ + h₁^{3/2}) (8.7), relative inner trim h₁a/b.** In exact harmonic-well time fractions
  (B5):
  * outer strip: V/H^{3/2} is bounded;
  * relative inner strip: sup_r V/H^{3/2} ∈ [0.498, 0.513] uniformly in r;
  * absolute inner strip: V ~ H^{3/2}/√r (r-slope −0.491) and V ~ r for r ≪ H, so the sup is order
    H, the weaker exponent the paper states;
  * short sweeps: sup_r V/h³ is bounded.
* **Residence fraction.** In Plummer the grazing fraction scales as δ^{0.500}, with constant 0.80 in
  C√(|r²−r_t²|/(b²−a²)).
* **Turn motion (8.8).** In Plummer, with a C¹ witness: |Δb|/d_F ≤ 0.58 and |Δa|/(d_F a/b) ≤ 0.69,
  including a/b ≈ 0.01.
* **Graze (8.9).** The dichotomy and absorption were re-derived. The chart-displacement strip is
  relative (O(d_F^{3/2})), kept separate from the h₁ strip.

### (d) Props 16, 17 and Thm 18
* **Prop 16.** The construction B_{a,c} = B₀ + χD(q₀−Q) preserves the chord and F_a, F_c. The
  Chebyshev-T₂ orthogonality makes (a,c) critical. It is realised by an isotropic correction
  h = 2𝒜R″/(Cπ) with equal mass.
  * B3 (ε = 0.3, 1.0): the point is critical (FD ~1e-13), and T_ac = −0.00318 / −0.0355 < 0 with
    FP = FD.
  * Negative control: an off-centre bump is not critical.
  * Each member's critical set is null, since T_ac < 0 makes it locally a graph. The union contains
    an open set.
* **Prop 17.** ℒk = −xk″ − (3/2)k′ = 0 for x₊^{-1/2}. ∫g dW = 0, and ℒW = 0 gives ∫Wg = 0, so the
  joint (height, l) marginal and the energy are fixed. The pure third W-jet gives g ≠ 0. The paper
  frames this as a compatibility example only, which is honest.
* **Thm 18 by hand.** The model (10.3) p′ = p + G − 2π, θ′ = θ + p′ preserves area, and is elliptic
  iff −4 < G′ < 0. The approximate invariant B with defect O(|z|^M) uses the circle-mean-zero area
  argument and finite-order nonresonance. The drift budget n·C_M(ρ^M + ρ/K + K^{-2}) = o(ρ²) holds
  iff M > 2 + 1/(2ε). Exponents (B2): b(q) = min(¼, (1−q)/(2q+1)), continuous at q = ½ and 0 at
  q = 1; no choice R = K^ρ beats the paper's R.
* **Thm 18, model map** (B6). G′ = −2.5; n = ⌊√K⌋ for K = 400…25600. Disks stay trapped and the
  gain ΔΩ/(2πn/K) lies in [0.9998, 1.0004]. Controls: G′ < −4 escapes; a random ensemble shows no
  coherent gain.
* **Thm 18, true Plummer radial dynamics** (B6; j = 0.4; DOP853 through each pulse, exact
  action-angle gaps).
  * The (10.3) error scales as K^{-0.997}.
  * At K = 1,638,400 (n = 1280; sweep G′ ∈ [−2.79, −2.18], rotation numbers [0.264, 0.315], no
    resonance of order ≤ 4): max|p_h| = 0.028 and gain exactly 1.0000.
  * Off-island starts give mean gain 0.009.
  * Regime controls outside the proof's hypothesis escape, as predicted: K = 6400 (the elliptic point
    disappears along the sweep) and K = 409600 (the sweep crosses 1/3 and 1/4).

## 4. Phase B replay (isolated, serial)

The mirror is `replay/recurrence/…`: the 16 target files plus the 21 INPUTS siblings, copied with
`cp -p` at their relative paths. The originals were only read, with `shasum -c`, `cmp` and
`pdftotext` reading them.

| Check | Required | Result |
|---|---|---|
| PACKAGE hashes (originals, then copies) | 15 | **15/15 OK** both |
| INPUTS hashes (originals, then copies, then END) | 21 | **21/21 OK** all three times |
| Shared proof passages vs Shot 8 v2 | 8 | **8/8** matched (guard runs twice) |
| `identities.py` exact pairs | 230 | **230** PASS, 231 unique lines; `cmp` IDENTICAL to shipped log under py3.15.0 *and* py3.10.14 |
| `falsify.py` adversarial pairs | 70 | **70** PASS (50 finite + 20 source-mutation); `cmp` IDENTICAL under both interpreters |
| Final TeX pass | 0 warnings | **0**. The only regex hit in `main.log` is the `infwarerr` package banner. No over/underfull boxes, no undefined references. |
| Pages / results / equations | 35 / 19 / 64 | **35 / 19 / 64**; guard ledger hash 9adcfe6a… matched |
| PDF byte identity | `cmp` | **IDENTICAL**: rebuilt `.work/main.pdf` vs original `paper/main.pdf`, SHA-256 6baab08819fa2478ea72c6ec1ae0c80b634479e9bc017c2c2090cc69391a4939 |
| Rung 7 overclaim | 0 | **0**. Paper l.76, STATUS l.5, HANDOFF l.5 and AUDIT l.3 all say "remains open/OPEN"; milestone `unfiled: true`, review `pending` |
| Leftover `.replay.*` / `.work` | none | **0** (guard cleanup plus my own `rm` of the `.work` I created) |

* **Run.** `PYTHON=/opt/homebrew/bin/python3.15 sh verify/reproduce.sh --with-inputs` ran from
  19:10:23Z to 19:10:26Z with rc = 0. Log: `unblinded/replay_with_inputs.log`.
* **Toolchain.** It matches `verify/build.log`: Python 3.15.0, pdfTeX 3.141592653-2.6-1.40.29
  (TeX Live 2026), pdfinfo 26.02.0.
* **Page anchors.** Every page anchor in STATUS and HANDOFF is correct: Thm 1/2 p.2, Lemma 8 p.13,
  Prop 9 p.15, (6.2) p.17, (6.6) p.18, Prop 12 p.19, (8.4) p.24, Cor 14 p.25, Prop 16 p.28,
  Prop 17 p.29, Thm 18 p.30.

## 5. Phase A method (blind)
* **Reading.** Only `paper/main.tex` was opened before the freeze. It was read in 11 chunks of 250
  lines; the last chunk was 300 lines to reach EOF, a deviation recorded in the notes. Notes were
  appended after each chunk to `blind/BLIND_NOTES.md`.
* **Re-reading.** One targeted re-read of the Thm 18 proof (l.2355–2464), plus label-context greps,
  all within main.tex.
* **Scripts.** Fresh, single-threaded (OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1), run with
  `python3 -B`, TMPDIR = `audit/tmp`. Python 3.10.14, numpy 2.2.6, scipy 1.15.3, sympy 1.14.0,
  mpmath 1.3.0.

| Script | PASS count | Content |
|---|---|---|
| b1_inventory | B1 PASS | 19 results, 64 eq. labels, 93 `\label`s, 0 undefined or duplicate, 19 proofs |
| b2_exponents | 61 | every rational exponent, exact; mutated controls |
| b3_finitepart | 62 | (6.2) FP vs FD on Plummer and 3 polytropes; twist (8.1); harmonic case; Prop 16 |
| b4_supporting_line | 8 | Lemma 10 sign, randomized, with 3 controls |
| b5_grazing | 19 | Cor 14 scalings, (8.6) subtraction control, Plummer grazing and turn motion |
| b6_kicktrain | 25 | Thm 18 model and true Plummer kick train; regime and negative controls |

* **Harness honesty.** Every intermediate FAIL was in my own test design, and each is documented in
  the script comments and BLIND_NOTES. The earlier B6 logs are kept.
  * B4: a concave-power control that was in fact a reversed-sign consistency check.
  * B5: pre-asymptotic fit windows.
  * B6: model parameters too close to the hyperbolic threshold; a fixed-point bracket error; the
    sweep-window regime; then my window test was weaker than the paper's nonresonance hypothesis.
  * b3, before compaction: tanh-sinh roundoff, mp.diff on an ODE interpolant, an `id()` key reused
    after garbage collection.

  None of these is a defect in the paper.
* **Freeze.** `hashes/BLIND_FREEZE_SHA256.txt` was written at 19:09:30Z: 19 files, aggregate
  50f4857c…b84b8a. It was re-verified intact after Phase B.

## 6. Blind vs unblinded diff

| Item | Blind (frozen 19:09:30Z) | After unblinding | Change |
|---|---|---|---|
| Verdicts | 19/19 OK | 19/19 OK | **none** |
| F/SG/LRG/FS/ES | 0/0/0/0/6 | 0/0/0/0/6 | **none** |
| LP ledger | B2: regular LP q=n=w=1; log LP min 3u+v = 7 at (1,4); mixed LP (3/2,½) | AUDIT.md ledger identical | agree |
| Time-summation table | crossing scale exponents −3/2 and 6/5; octave powers 7/3 and 3; b₀ 4 and 27/5; d₀ 7/2 and 24/5 | AUDIT.md table identical | agree |
| HANDOFF's requested review targets: (5.2)–(5.4), §6 finite parts and sparse sampling, (8.6)–(8.9), §10 finite-order invariant | all covered blind, plus scripts B2–B6 | — | covered |
| Thm 18 regime | B6: one pulse shape needs the ν-sweep inside the elliptic/nonresonant rectangle (K ≈ 10⁶ in Plummer) | AUDIT.md: "frequency cell advances by 2π/K … M > 2+1/(2ε) … o(ρ²)" | agree. My B6 is stronger than the author's `falsify` "elliptic pulse map", a toy standard map with no ν-drift and no VP dynamics, which the author labels "not a VP integration". |
| Finite-part identity test | B3 on real Plummer and Lane–Emden orbits | author's `falsify` uses a synthetic B family around (1,3) | complementary; both agree |
| Package wording | — | STATUS, HANDOFF and AUDIT claims all match the paper; page anchors correct; scope disclaimers present | no FS |

**Errata in the frozen blind artefacts (auditor errors; frozen files left unedited).** Some blind
citations are off by one from the true numbers in `main.aux`. The label or content I checked was
correct in every case, so no verdict changes.

| Blind citation | Correct |
|---|---|
| "(2.9) a_P = 1/Ω_P" | (2.8) |
| "(2.10) dz" | (2.9) |
| "(2.11) ∂_P E" | (2.10) |
| "(4.3)" for `sampling` | (4.4) |
| "(4.10)" for `mod` | (4.11) |
| "(4.11)–(4.12)" for `units`/`movingtime` | (4.12)–(4.13) |
| "(6.7)" for `mixedtrace` (incl. ES-2) | (6.8) |
| "(8.7)" turn motion (incl. the B5 log label) | (8.8) |
| "(8.8)" graze | (8.9) |
| BLIND_NOTES "(3.4)" as the polarization source | (3.3) `shape` |

## 7. 64 labelled equations, final map
Every label is verified: definitions for consistent use, displayed identities and inequalities
re-derived by hand, and script support where named.

| Eq. | Label | Basis | Eq. | Label | Basis |
|---|---|---|---|---|---|
| 1.1 | vp | def. | 4.10 | move | hand |
| 1.2 | square | def. | 4.11 | mod | hand |
| 1.3 | sets | hand; B3 | 4.12 | units | hand |
| 1.4 | weighted | hand; B2 | 4.13 | movingtime | hand |
| 1.5 | support | hand | 5.1 | half | hand; B2 |
| 1.6 | cheap | hand; B2 | 5.2 | transportdistance | hand |
| 2.1 | stable | hand | 5.3 | sewn | hand; B2 |
| 2.2 | center | hand | 5.4 | closeA | hand; B2 |
| 2.3 | old | hand | 6.1 | curvsign | hand; B3, B4 |
| 2.4 | anton | hand | 6.2 | finitepart | hand; B3 |
| 2.5 | conc | hand; B2 | 6.3 | envelope | hand |
| 2.6 | py | def. | 6.4 | gradcost | hand |
| 2.7 | transfercost | hand | 6.5 | abel | hand |
| 2.8 | action | hand; B3 | 6.6 | bin | hand |
| 2.9 | volume | hand; B5 | 6.7 | mixedwork | hand; B2 |
| 2.10 | variation | hand | 6.8 | mixedtrace | hand (ES-2) |
| 2.11 | A | def. | 7.1 | dyad | hand; B2 |
| 3.1 | comp | hand | 7.2 | summation | hand; B2 |
| 3.2 | kernel | hand | 8.1 | twist | hand; B3 |
| 3.3 | shape | hand | 8.2 | uniformshape | hand (sketch) |
| 3.4 | law | hand | 8.3 | gradientshape | hand |
| 4.1 | drift | hand | 8.4 | secant | hand |
| 4.2 | current | hand | 8.5 | interp | hand; B3 |
| 4.3 | dual | hand | 8.6 | leak | hand; B5 |
| 4.4 | sampling | hand | 8.7 | edgecost | hand; B5 |
| 4.5 | vavg | hand | 8.8 | turnmotion | hand; B5 |
| 4.6 | bandpde | hand | 8.9 | graze | hand; B5 |
| 4.7 | band | hand | 9.1 | nulldensity | hand |
| 4.8 | chartdot | hand | 10.1 | forbid | hand; B2 (ES-3) |
| 4.9 | vel | hand | 10.2 | pulsemap | hand; B6 |
| — | — | — | 10.3 | accelerator | hand; B6 |
| A.1 | ec | hand | A.2 | tangent | hand |
| A.3 | monod | hand | | | |

## 8. UTC timeline

| UTC | Event |
|---|---|
| 18:22:38Z | START pin: SHA-256 and stat (size, mtime, mode) of all 16 target files and 3 directories |
| 18:22Z–18:48Z | Phase A blind read of `paper/main.tex`, 11 chunks, notes after each |
| 18:48Z–18:54Z | B1 inventory, B2 exponents (61), B3 finite parts (62) |
| 18:55Z | B4 supporting line (8) |
| 18:57Z | B5 grazing (19) |
| 19:00Z–19:07Z | B6 kick train (runs 1–5; final 25 PASS) |
| 19:07:54Z | BLIND_NOTES updated with B4–B6; BLIND_VERDICTS written |
| **19:09:30Z** | **BLIND FREEZE** (19 files, aggregate 50f4857c…) |
| 19:09:35Z | Phase B: first opening of STATUS, PACKAGE.sha256, INPUTS.sha256, then HANDOFF, milestone, AUDIT, verify/* |
| ~19:10Z | read-only hash checks on originals (15/15, 21/21); replay mirror built (37 files) |
| 19:10:23Z–19:10:26Z | serial `reproduce.sh --with-inputs`, rc = 0 |
| ~19:11Z | explicit `cmp` of logs (py3.15, py3.10) and PDF; page anchors; overclaim scan; aux label map |
| 19:12:25Z | END pin, diff vs START: identical; 21 inputs re-checked |
| after 19:12Z | this report |

## 9. START / END pins (target `recurrence/frontier_c_sub_half_passage/`)

START is 2026-12-19T18:22:38Z (`hashes/START_SHA256.txt`, `START_STAT.txt`). END is
2026-12-19T19:12:25Z (`hashes/END_SHA256.txt`, `END_STAT.txt`). Every row is IDENTICAL at START
and END.

| File | Size (B) | mtime (UTC) | SHA-256 |
|---|---|---|---|
| HANDOFF.md | 6605 | 18:13:36 | e9b6eac2e0ffb82ba7520d8458670cd16889cd3142bb44fa4a107cb7b96d408d |
| milestone.json | 6002 | 18:15:30 | 206d92f9c320b6aad61f36b29793663c4b70adf9d9ed9da64f1929842a0112f5 |
| PACKAGE.sha256 | 1242 | 18:15:30 | 349f9d878c49bcccde822b72ff374b3ab24cb9718bb24bcb864746db1423f2fd |
| paper/main.pdf | 529405 | 18:12:29 | 6baab08819fa2478ea72c6ec1ae0c80b634479e9bc017c2c2090cc69391a4939 |
| paper/main.tex | 136836 | 18:12:26 | f4b8bd22844947e2782501d0f51ba2d4f9ee04464e6bc3054ad1ede54bf5f4f8 |
| STATUS.md | 4467 | 18:13:36 | c3daec51bf1fd90cde1a366c5f50220be5122fac6eb8ac0c39a1123582034fab |
| verify/AUDIT.md | 11396 | 18:14:54 | 2c4142f955a25cfff4858146e31730e3219eaabdea818b0e98a4b5eeaa5a8bb9 |
| verify/build.log | 446 | 18:15:30 | 1105eba28e4f2b3cdb0d2dde17f1885adaad1856044d8a0d0453a323ebd08798 |
| verify/build.sh | 1247 | 18:10:51 | 97c3433d470f25bb264940d7e6e181310e63ff42ab09142a974d88165faf94da |
| verify/falsify.log | 2340 | 18:10:00 | dc740d40c7c917c5e1b4a724d06945e31002432c9493a7c63da9797105882fe1 |
| verify/falsify.py | 7448 | 18:10:00 | 8f81f5dad555d19458cf6cabc3fa5905a8f3f3a5e380fa53179f2e93ebba7280 |
| verify/guard.py | 7975 | 18:11:37 | 4451fff9f8d14607279d47033330a7307f650aa1dd1381afce685f96465dca3e |
| verify/identities.log | 10856 | 18:09:03 | 810f56e9544f0e76ec9645ed379ac1a5bea9358f82b416e70365e9ceff90c3f8 |
| verify/identities.py | 7063 | 18:09:03 | ebbedb8a62a768e2c8ca72a8da709593a900a7deaffe471eeadf40d614b1d592 |
| verify/INPUTS.sha256 | 2488 | 18:11:26 | 8d8645a63e52b84bac964bbb5ceeebca1863c8ef3b9e241acfcbfa8683c76727 |
| verify/reproduce.sh | 1747 | 18:10:51 | ef39bb77cdb6fe9b5c9310e1c72f3a217c2135f39c9928e85812619fb241ea02 |

* Modes (−rw-r--r--, and −rwxr-xr-x for the two .sh files) are unchanged.
* Directory mtimes are unchanged: `.` 1797704152, `paper` 1797703886, `verify` 1797704130.
* No files were added: 16 files, 0 hidden or stray.
* All 21 sibling inputs match `verify/INPUTS.sha256` at END (`hashes/END_INPUTS_CHECK.txt`).

## 10. Protocol compliance
* **Git:** zero git commands were run.
* **Records:** no registry, handoff or milestone was updated. The user's instruction overrides the
  CLAUDE.md research-handoff rule.
* **Read-only:** the target and all siblings were only read, as the END pin and INPUTS checks
  prove. The replay ran only on copies inside the audit directory.
* **Concurrent activity (not caused by this audit):** the parent `recurrence/` directory's mtime
  moved to 19:10:53Z during the audit window. Other concurrent sessions created
  `pure_star_nonlinear_fgr_damping/` and `frontier_c_arbitrary_order_beats_and_dipole/` (19:10Z)
  and modified `frontier_c_selfconsistent_poisson_and_wall3/` (19:12Z). None of them is the target
  or one of its 21 declared inputs. This audit wrote nothing outside its own directory.
* **Temporary files:**
  * Every Python and TeX run set TMPDIR (and HOME/TEXMF* for TeX) inside the audit directory.
    `audit/tmp/` is empty at the end, with no `__pycache__` (`-B`). The session scratchpad was not
    used.
  * **Disclosure.** The shell is zsh 5.9 with `TMPPREFIX=/tmp/zsh`. zsh implements
    here-documents through a temporary file under that prefix and removes it immediately. I used
    here-documents to feed inline Python and note text at least 9 times during Phase A and before
    the END pin. So the shell created transient `/tmp/zsh*` files, deleted at once, holding only
    my own script or note text. Strictly, this departs from "ZERO /tmp files". No audit output or
    target data persisted outside the audit directory. The report and all later files were written
    with the file tool, with no shell involved.
* **Blindness:** STATUS, HANDOFF, milestone, PACKAGE/INPUTS and verify/* were first opened at
  19:09:35Z, after the 19:09:30Z freeze. The blind/ tree was re-verified unchanged after Phase B.

## 11. Artefact index (audit directory)
* `blind/`: BLIND_NOTES.md, BLIND_VERDICTS.md, scripts b1–b6, logs (including the earlier B6
  logs and two diagnostics).
* `hashes/`: START_SHA256.txt, START_STAT.txt, BLIND_FREEZE_SHA256.txt, END_SHA256.txt,
  END_STAT.txt, END_INPUTS_CHECK.txt.
* `unblinded/`:
  * replay_with_inputs.log and replay_timing.txt;
  * orig_package_check.txt and orig_inputs_check.txt;
  * identities/falsify `.py315.log` and `.py310.log`;
  * build_explicit.log, main.final_pass.log, pdfinfo.txt, rebuilt_pdf.sha256;
  * label_numbers.txt and pages/p1–p35.txt.
* `replay/recurrence/…`: the isolated mirror (37 files), clean.
* `tmp/`: empty.
