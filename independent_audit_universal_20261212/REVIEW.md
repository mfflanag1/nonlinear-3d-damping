# Independent adversarial audit: Supplement VIII "Period rigidity and rapid return" (freeze_universal_20261212)

Auditor: Claude Code (Opus 5.5), 2026-12-12. Single auditor, no external models.
Packet: `freeze_universal_20261212/` with ROOT.sha256 digest `81006a8c…4a03f5` (verified at start and close, Section 9).
Citations "VIII:L" refer to `snapshot/tail/paper/main.tex` line L, and likewise "VII" = `snapshot/surface`, "VI" = `snapshot/crossing`, "V" = `snapshot/range` and "Main" = `snapshot/paper`.
Working files: `scratch/01_first_pass_dependency_map_and_objections.md`. I wrote it from the TeX alone, before opening any author STATUS/HANDOFF/AUDIT/verify file. `tests/` holds my independent checks and `logs/` the integrity and reproduction logs.

## 1. Executive verdict

**I found no fatal error.** I reconstructed independently every load-bearing algebraic and analytic step in Supplement VIII Sections 3–7. That covers period tests, the turn map, the Abel symbol, the expansion rules and bootstrap, the three-level comparison with both exceptional cases, and the flat-remainder lemma. I also reconstructed the crossing residue of VI Lemma 6, the envelope of V Lemma 9, the realization in V §7, the projection and ratio argument in VII Proposition 8, and the direction of Main Theorem 1 that the assembly uses. Each one holds. Three independent numerical tests with controls (T1, T5, T7) confirm the specific formulas they probe. A fourth (T4) confirms both period tests at σ=8, but its controls lose discriminating power at larger σ. A fifth (T6) is inconclusive for a reason that bears on the quantitative program (§6, §8 Q5).

There are four **repairable gaps**:
- O1: V is applied beyond its stated central interval.
- O2: the bounded half-disk extension at the surface is compressed.
- O3: transversality of the m=±4 arcs is asserted, not shown.
- O4: uniformity in the stellar index for Corollary 8 is only sketched.

O2 is the most serious, because it starts the bootstrap. None of the four is a demonstrated failure, and each has a clear repair path.

Verdicts by claim:

| Claim | Verdict |
|---|---|
| Minimum counterexample (one generic index, one large even degree, one visible profile) | **Survives**, modulo repairable gaps O1–O3. It is a manuscript-level proof, not a formally verified one. |
| Generic-index theorem (every 1<k<7/2 outside a countable set, all sufficiently large even ℓ) | **Survives as written.** The exclusion (17) is genuine and non-vacuous (T3 found 240 real roots in the small range scanned), so "countable" cannot be strengthened to "none" by this method. No explicit index or degree cutoff is certified. |
| Nonlinear realization (via Main Theorem 1, profile → solution direction) | **Survives conditionally.** The structure is checked. Main Lemma 5 (unit-interval bilinear decay) and the cited global existence theory were not re-verified line by line. |
| Common-weight Corollary 8 | **Plausible, not established at the same standard** (O4). It is not needed for the counterexample. |

## 2. Claim-by-claim table

| # | Claim (location) | My check | Status |
|---|---|---|---|
| 1 | Reduction to a visible free profile (VIII:91–173) | Re-derived. The divergent-weight hypothesis, zero invariant projection and compact support match Main Thm 1's hypotheses. | OK |
| 2 | Two period tests 1 and P′+σ²s/2 annihilate all m=0 chords (VIII:177–186) | Re-derived via s̈=2P′−4e and two integrations by parts. T4 numerical (to 1e-14). | OK |
| 3 | Period rigidity Thm 2 on I_σ=[1/σ,S−C/σ] (VIII:188–197) | Proof chain below (4–9). | OK modulo O1, O2 |
| 4 | Path cover and residual inverse on I_σ (VIII:217–269) | Mechanism re-checked. V's hypotheses are restated for I_σ only implicitly. | **Gap O1** |
| 5 | Three levels to b=S, negative inner turns, half-disk Volterra (VIII:271–341) | Logic checked. Boundedness up to S is sketched (VIII:304–341). | **Gap O2** |
| 6 | Turn map Lemma 3, X inverse (VIII:369–402) | sympy: A=−λ, B=(1+α)λ²−μ | OK (T3) |
| 7 | Abel symbol 𝔟(t)=√πΓ(−t−½)/Γ(−t) (VIII:404–424) | Direct quadrature to 1e-32…1e-49 at α=4+√2/3 and 4.2. Wrong-normalization controls fail. | OK (T1/T1b) |
| 8 | Lemma 4 time expansion, t10, t20 (VIII:426–472) | Re-derived | OK |
| 9 | Lemma 5 expansion rules + bootstrap (VIII:474–668) | Line by line: two-scale integration, no-logarithm argument, z-lower-limit, offsets, g(X)−g=O(z^{L+1}), phase O(√z), division by 𝔟 at non-integers only, double Abel −π⁻¹∂AA=id | OK (exposition O5) |
| 10 | Prop 6 three-level comparison (VIII:670–810) | Both cases re-derived in sympy: B_r, B_{r+1}, (first), (exclude), r=1 inequality, pole witnesses, quadratic gap j(j+1)/2 | OK (T3) |
| 11 | Lemma 7 flat remainder (VIII:812–890) | Grönwall with \|∂_tK\|≤C/t re-derived. T5 numerical, with a control. | OK (T5) |
| 12 | Full inverse for \|σ\|≥M via m=±4 crossing (VIII:892–950) | VI Lemma 6 residue re-derived. Second test has derivative σ²/2−2≠0 at 0. T7 numerical. | OK modulo O3 |
| 13 | VI Prop 3 fixed complex tube (VI:174–) | Argument read. Plausible, applied with A=1/σ. | OK (not re-proved in full) |
| 14 | VI Lemma 6 crossing residue (VI:497–578) | Residue coefficient C(h+d,h−d−1)(2iJ/u)^{2d+1} re-derived. Independent real-time numerics match. | OK (T7) |
| 15 | VII Thms 1–2 compact band (VII:121–160, 413–766) | Prop 8 projection and ratio argument checked. Lemmas 3–5 read. | OK (plausible; read once) |
| 16 | V §§2–4 Fredholm parametrix, residual formula, analyticity (V:224–925) | Read. Structure verified. | OK at structural level |
| 17 | V Lemma 9 envelope (V:1012–1100) | Line by line | OK |
| 18 | V §7 realization (V:1101–1213) | β_m>0, Pq_i=0, rotation equivariance ⇒ density ∝ 𝒴 | OK |
| 19 | VIII §8 assembly, positivity, visibility, stabilizer (VIII:952–1087) | Gaussian cost ⇒ h entire, h(0)>0. Dimension count ℓ+3<2ℓ+1. Shell sums. | OK |
| 20 | Main Thm 1, sufficiency direction (Main:89–112, 430–, 560–, 880–1150) | Wave-operator structure via A≥0, bootstraps; L_*≤C_εx^ε. Lemma 5 constants not re-derived. | Conditional |
| 21 | Consistency with Main Thm 2 (density must vanish near centre/collar, degrees 0,1) | Profile supported in an interior annulus with ℓ≥4 | No contradiction |
| 22 | Cor 8 common weight (VIII:1089–1222) | Diagonal / Hausdorff-dimension-zero logic correct. Local uniformity in the index sketched (VIII:1108–1180). | **Gap O4** |

## 3. Dependency graph

```
VIII Thm 1 (fixed even ℓ, generic k)
├─ VIII §8 assembly ── V Lemma 9 (envelope) ── V §7 (charts, Haar, Pq=0)
├─ VII Thms 1–2 (|σ|≤2M, ℓ≥ℓ0(M)) ── V Thm 3; VII Lemmas 3–5 (half disk, branches, Volterra); VII Lemma 6, 7, Prop 8
├─ VIII §7 (|σ|≥M) ── VIII Thm 2 (period rigidity)
│    ├─ §2 path cover on I_σ [O1] ── V §§2–4, VI Prop 3 (σ-independent tube)
│    ├─ §2.1 three levels → b=S, half disk [O2] ── VII Lemmas 3, 5
│    ├─ Lemma 3, Lemma 4, Lemma 5 (rules/bootstrap)
│    ├─ Prop 6 (generic α: excludes rationals and roots of (17))
│    └─ Lemma 7 (flat ⇒ zero)
│    └─ VI Lemma 6 (h=2 crossing ⇒ zero of order 2 at s=0) [O3: transversality of m=±4 arcs]
└─ Main Thm 1 (profile → global solution, C¹ force return) ── Main Prop 4 (A≥0), Main Lemma 5 (unverified constants)
Cor 8 ── all of the above, uniformly on compact sets of k avoiding exclusions [O4]
```

## 4. Decisive calculations (independently reproduced)

1. **Second period test.** With s̈=2P′(s)−4e, ∫₀^{T/2}(s̈/2+σ²s/2)cos(στ)dτ=0 by two integrations by parts, using ṡ=0 at both turns and sin(σT/2)=0. The test 1 gives 2sin(σT/2)/σ=0. These are exactly the tests of the form (∂_τ²+σ²)Φ(s) with Φ∈{const, s}.
2. **Turn inverse (VIII eq. X).** A=−λ, B=(1+α)λ²−μ (sympy, `tests/t1_t3_symbolic.py`).
3. **Abel symbol.** 𝔟(t)=√πΓ(−t−½)/Γ(−t), with 𝔟(t+1)/𝔟(t)=(t+1)/(t+3/2). Direct quadrature of the u^{t+1/2} coefficient agrees to 1e-32 or better (`tests/t1b_abel_quadrature.log`). Variants without √π or with Γ(−t+½) give 0.958 and −3.06 against 1, so they are clearly excluded.
4. **Prop 6 first case.** The sympy elimination reproduces (first) and (exclude) exactly (difference 0). r=1 is excluded for every α by a strict inequality. For r≥2 the pole witnesses (odd r: α=1/(2(r+1)); even r: α=1/(r+1)) give a pole on the left only, r=2…8.
   A real-root scan of (exclude) for r=2…6, j=0…3 finds **240 genuine roots in (7/2,6)**, for example r=3, j=0: 3.6974, 3.8917, 4.1082. So the extra countable exclusion is real, and it is not an artefact of a weak inequality.
5. **Prop 6 second case.** The quadratic in c₁/D_* has leading-coefficient gap j(j+1)/2 before the positive beta ratios. At j=0 it degenerates exactly to the two explicit tests, a strong internal consistency check.
6. **Lemma 7.** In the arcsine variable, sin(phase)=O(√(1−x/t)) cancels the (1−x/t)^{−1/2} blow-up of ∂_tτ, giving |∂_tK|≤C/t. Then θ/(x+θ(t−x))≤1/t gives |w(y)|≤(C/y)∫₀^y|w|, and flatness to order m>C forces w=0.
7. **VI Lemma 6, residue.** The coefficient of ζ^{h−d−1} in (ζ+2iJ/u)^{h+d} is C(h+d,h−d−1)(2iJ/u)^{2d+1}. For h=2, v=1 gives a jump linear in J with magnitude 8π/u², v=s gives a cubic with magnitude 16π/u⁴, and v=s² gives no jump.

## 5. Objections

Severity scale: fatal / gap (repairable) / incorrect formula / exposition. **No fatal objection and no incorrect formula was found.**

**O1. V applied beyond its stated domain. Gap, repairable, moderate.** VIII:217–269, especially VIII:256–264.
- *Claim:* "It follows from the cited parametrix and adjoint continuation argument that the observation on these charts has a right inverse modulo finitely many smooth rows, and every bounded period test is real analytic on I_σ."
- *Why it does not yet follow:* V §§2–4 (V:224–925) are proved on a central interval where all pairs are occupied and the chords are short. I_σ reaches S−C/σ. The ingredients are local: separated analytic chords, the contraction in V Lemma 5, the weights, and the analytic coefficients of the endpoint equation in V Lemma 6. So the extension is credible. But the hypotheses are not restated or re-verified near the outer edge, in particular the analyticity of P on the closed outer chords, the strip regularity, and the non-degeneracy of the residual minor.
- *Dependents:* Thm 2, hence §7, Thm 1 and Cor 8.
- *Smallest repair:* a lemma stating V Thm 3 for a general compact interval J⊂(0,S) of occupied transverse pairs, listing the hypotheses used, with a sentence verifying each one on I_σ at fixed σ. No new mathematics is expected.

**O2. Bounded holomorphic extension at the surface. Gap, repairable. Most serious open point.** VIII:291–341.
- *Claim:* v extends to a bounded holomorphic function on an inner half disk at S, giving |(x∂_x)^i f|≤C_i.
- *Why it is incomplete:* the text bounds the kernel K(b,s) and its first derivatives on a product of half disks. It asserts that the forcing is bounded after splitting at fixed cuts, and that straight-segment Volterra iteration from a real base gives a bounded solution. Three points are asserted rather than proved:
  - (a) the forcing's Abel derivative stays bounded up to S uniformly on the half disk, not only on real approach;
  - (b) the complex Volterra solution coincides with the real-analytic continuation of the test, which needs a uniqueness statement for the second-kind equation on the complex segment;
  - (c) the half disk on which the implicit turn a_p(b) is holomorphic, via VII Lemma 4, has positive radius for each of the three levels simultaneously.
- This bound is the L=0 conormal input to the Lemma 5 bootstrap. Without it the expansion of an unknown test does not start. The author's self-audit (AUDIT.md §2, last bullet) identifies the same risk. I found no counterexample: the mechanisms are the same as in VII Lemma 5 (VII:316–412), which is written in more detail.
- *Smallest repair:* write the half-disk version of VII Lemma 5 as a numbered lemma. Include the split-forcing bound with explicit dependence on the cut, the Volterra uniqueness on complex segments, and the radius of the common half disk for the three levels.

**O3. Transversality on the m=±4 arcs. Gap, minor.** VIII:908–915.
- *Claim:* "on a fixed short arc away from J=0, the period derivatives dominate." This is true, because the correction 4JH₁/σ is O(1/σ) in C¹. But that is not written, and a uniform-in-σ choice of arc length is implicit.
- *Repair:* one estimate, ∂(4JH₁)=O(1) on the arc, against σ∂T which is of order σ.

**O4. Corollary 8: uniformity in the index. Gap, moderate. Affects only Cor 8.** VIII:1108–1180 ("Geometric threshold", "Costs on compact sets").
- The proof needs every frozen object to vary continuously in k, with uniform bounds on compact sets of k avoiding the countable exclusions. Those objects are the path covers, residual rows and minors, the VI tube width, the three-level geometry, and the VII degree cutoff ℓ₀(M).
- This is asserted with brief reasons. The VII cutoff is obtained by a compactness argument at fixed k, and its uniformity in k is the weakest link.
- *Repair:* a parameter-dependent version of each compactness step. If uniformity of ℓ₀ fails, the corollary would need a k-dependent degree, which changes its statement.

**O5. Exposition.** VIII:498–668.
- The "regular part" is defined before restriction, and the least-offset argument treats it as a formal double series. The text should state explicitly that the coefficient functions J_j(D) are C^∞ in D, with remainders uniform for D near D_*.
- VIII:365 asserts this ("local and uniform"), but it deserves a sentence inside Lemma 5.

**O6 (checked, not an objection).** The degree quantifier is consistent. The degree is fixed after the tail threshold M (VIII §7 holds for every even ℓ≥4 at |σ|≥M), and VII is then applied on [−2M,2M] with ℓ≥ℓ₀(M).

## 6. Attempted refutations and independent tests

All tests are in `tests/`, with logs next to each script. They use my own Lane–Emden solver (`tests/lestar.py`, which reproduces ξ₁(N=3)=6.896849), not the author's code. All sampled tests were run at N=3.3 except T1/T1b (exact formulas).

| Test | What could fail | Result |
|---|---|---|
| T1/T1b Abel symbol | Wrong normalization of 𝔟 | **PASS** (1e-32…1e-49). Controls clearly differ. |
| T3 symbolic Prop 6 | Algebra of (first), (exclude), the quadratic gap. Also whether (exclude) is vacuous. | **PASS.** (exclude) has many real roots, so the countable exclusion is needed and correct. |
| T7 opposite-sign crossing (VI Lemma 6, h=2), by **real-time** physical orbit integrals on both signed branches (the author uses a complex contour) | Constant term in the jump; wrong order; jump present for v=s² | **PASS.** v=1: c₀=−4e-15, c₁=−96.16577 vs predicted ±96.16577. v=s: c₀,c₁,c₂≈0 (≤7e-10), c₃=735.9210 vs 735.9210. v=s² (negative control): all coefficients ≤5e-6, i.e. no jump. |
| T5 Lemma 7 kernel bound on collapsing chords at S | t·\|∂_tK\| unbounded as t→0 or x/t→1 | **PASS.** sup t\|∂_tK\| is constant to 2% over t=0.3…0.003. It saturates as 1−x/t→1e-6, while the control t\|∂_tτ\| grows as 9.89(1−x/t)^{−1/2}. The constant scales roughly as σ²/Q^{3/2}. |
| T4 explicit period tests per chord | Either test fails on a real star | **PASS at σ=8.** Relative residual ~1e-14, against 1e-6…1e-11 for the wrong-sign and generic-s controls and ~1e-2 off resonance. At σ≥16 the controls stop discriminating (all ≲1e-9). The σ=40 surface chord is under-resolved (128 nodes), so that row is void. |
| T6 annihilator dimension on I_σ | A third robust annihilator would contradict Thm 2 | **INCONCLUSIVE.** See below. |

**T6 diagnosis.** The double-precision observation matrix has dozens of singular values at 1e-16 relative, at every σ∈{8,12,16} and every basis size K∈{40,60,80}. So the "numerical null space" is not two-dimensional, and the single-level positive control cannot be separated from the multi-level case.

The cause is structural, not a counterexample. In the arcsine variable a period-chord row is the integral over a full period of a smooth periodic integrand oscillating p times. For any test v analytic in a strip, the row is therefore O(e^{−cσ}). I measured about e^{−1.4σ} for v=s at N=3.3 (T4: 1.2e-6 at σ=8, 7e-11 at σ=16).

Theorem 2 concerns *exact* annihilation, and its proof goes by analytic continuation and Abel inversion at the surface, so this phenomenon does not contradict it. A version of T6 in extended precision (mpmath, about 50 digits, small K) would be needed to test the dimension count directly. I did not run it.

A first version of T6 normalized rows and mislabelled the residual. It is kept as `tests/t6_run_v1_normalized_rows_BUG.out` and superseded by `tests/t6_run.out`.

**Structural attacks that did not succeed:**
- (i) A conservation law or virial obstruction in degree ℓ≥4. The only m=0 obstruction is the second period test, and the m=±4 crossing removes it.
- (ii) Contradiction with Main Theorem 2. None: the profile lives in an interior annulus, in degree ℓ≥4.
- (iii) Quasianalyticity. h decays like e^{−cΩ} with ∫Ω/t²=∞, so σ²w must be quasianalytic. It vanishes exactly to order 2 at 0 and nowhere else, which is consistent.
- (iv) Hidden logarithms at integer coincidences. These are excluded by irrational α. Rational α is excluded in the statement.
- (v) Division by 𝔟 at an integer. It never occurs.

## 7. Reproduction evidence

The reproduction ran in a disposable copy `reproduction/`, created by cp -R of the snapshot (168 files, no symlinks, owner write added on the copy only). I ran `sh surface/verify/reproduce.sh` and `sh tail/verify/reproduce.sh` there, with the TeX caches in W (logs: `logs/reproduce_surface.out`, `logs/reproduce_tail.out`). Environment: Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3, SymPy 1.14.0, mpmath 1.3.0.
- **All nine logs are byte-identical** to the shipped ones: branches, projection, moment, fractional, abel, coefficients, geometry, hidden, collapse.
- Both builds are clean after three passes: 0 warnings and no Overfull/Underfull boxes.
- Page counts: VII 10 = shipped 10, VIII 15 = shipped 15.
- `pdftotext -layout` of each rebuilt PDF is identical to the shipped PDF's text (`cmp` passed).
- I read the author files only after my first-pass objections were written. The self-audit's VIII §2 last bullet corresponds to my O2. Its claims about Prop 6 and Lemma 7 match my reconstruction. It does not mention O1, O3 or O4 as gaps.

## 8. Not verified

- Main Lemma 5 (unit-interval bilinear decay (1+b)^{−θ}) and its constants. Global existence for the nonlinear problem is cited, not re-proved.
- VI Prop 3 (σ-independent complex tube): read, not re-proved in full.
- VII Lemmas 3–5 and §6 (finite degree, simple rank loss): read once and judged plausible, not re-derived line by line.
- V Lemmas 4–7 (path sums, Fredholm reduction, endpoint analyticity): checked at the level of structure and hypotheses.
- The dimension count of Thm 2 numerically (T6 inconclusive in double precision).
- Earlier supplements (threshold, chords, apsis, junction) beyond what VIII cites directly.

## 9. Integrity

- **Start** (2026-12-12T21:54:42Z, `logs/integrity_start.log`): external digest of ROOT.sha256 matched the pin. `shasum -a 256 -c ROOT.sha256`: 4/4 OK. `verify.py`: ROOT 4, SNAPSHOT 168, ORIGINALS 577, all PASS.
- **Close** (2026-12-12T22:26:26Z, `logs/integrity_end.log`): the ROOT.sha256 digest still equals the pin. `shasum -c`: 4/4 OK. `verify.py`: ROOT 4, SNAPSHOT 168, ORIGINALS 577, all PASS, exit 0.
- No original or snapshot file was modified. All work, caches and builds are inside W.

## 10. Answers to the five questions

1. **Is there at least one rigorously established visible divergent-weight example in one fixed degree?** Yes, to the standard of a careful manuscript proof that has survived an adversarial reading, conditional on gaps O1–O2 being written out (I judge both repairable, with no counterexample found) and on Main Theorem 1. It is not formally verified, and no explicit index, degree or weight is certified.
2. **Does the full generic-index claim hold as written?** Yes: every 1<k<7/2 outside a countable set (rational α together with the roots of (17)), and all sufficiently large even ℓ. The exclusion is genuinely needed. There is no explicit degree cutoff and no certified admissible index.
3. **Does the nonlinear conclusion follow?** It follows from Main Theorem 1 in the direction used (profile → solution). Verified: the hypotheses match (compact C¹ profile, zero invariant projection, occupied energies, decay rate), the coercivity usage (A≥0), the wave-operator structure, and the column-sum argument with L_*≤C_εx^ε. Not verified: the constants of Main Lemma 5 and the cited global existence. The claim that the force differs from equilibrium at arbitrarily late times rests on h(0)>0 and h entire, which I verified.
4. **Does the single-weight corollary stand?** Its logic does: diagonal choice and limsup of summable covers of Hausdorff dimension zero. Its local uniformity in the index (O4), and in particular uniformity of the VII cutoff ℓ₀, is only sketched. Treat it as a plausible claim, not as established. The counterexample does not depend on it.
5. **Is the qualitative inverse sufficient to start quantitative estimates? Which constants are uncontrolled first?** It is a sound basis for *setting up* the quantitative problem, but it supplies no constants at all. The first uncontrolled constants, in order of appearance:
   - (a) the Euler-derivative bounds C_i of the half-disk extension at S, explicitly σ-dependent with no uniformity (VIII:340–341);
   - (b) the tail threshold M and the edge offset C in I_σ;
   - (c) the norm of V's residual right inverse and the minor of the finite residual system on each frequency shell;
   - (d) the VII degree cutoff ℓ₀(M), obtained by compactness;
   - (e) the shell costs D_k, which Lemma 9 absorbs only by building the weight L from them.

   T6 and T4 add a warning. Period-chord observations of analytic tests are exponentially small in σ (about e^{−1.4σ} at N=3.3), so any stable quantitative inverse built from these charts is likely to be at least exponentially conditioned in σ. That is heuristic and measured on m=0 charts only. A prescribed borderline rate such as L(x)=1+log x will have to confront this, presumably by quantifying the m=±4 crossing and the surface Abel inversion, not the period-chart family.

**Strongest theorem surviving this audit.** For every 1<k<7/2 with α=k+5/2 irrational and outside the countable root set of (17), and every sufficiently large even degree ℓ, take the isotropic Lane–Emden polytrope with no point mass. There is a nondecreasing C¹ weight L≥1 with xL′/L→0 and ∫dx/(xL)=∞, together with a compact C¹ profile with zero invariant projection, supported on occupied energies, with a nonzero free density of the stated separated form in degree ℓ. Its free field decays like e^{−cΩ(|t|)}, and by Main Theorem 1 it yields a global classical solution with C¹ force return at that rate and a force that differs from equilibrium at arbitrarily late times. This holds modulo the repairable gaps O1–O3 and the unverified constants of Main Lemma 5. Universal necessity of the Ingham threshold therefore fails, at manuscript-proof level.

**Most serious unresolved point.** O2: the bounded holomorphic extension of an unknown period test to an inner half disk at S (VIII:291–341). It feeds the bootstrap of Lemma 5 and needs a written lemma: split-forcing bounds, Volterra uniqueness on complex segments, and a common half-disk radius for the three levels.

**Is the qualitative inverse established well enough to begin the quantitative project?** Yes, as a starting point, after O1–O2 are written out. The quantitative project starts from zero on constants, and should plan for at least exponential σ-conditioning of the period-chart inverse.
