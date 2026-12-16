# Independent audit · Forward XVI ("tumbling") and Forward XVII ("passage")

Referee: Claude (Fable 5.2), acting as a hostile independent referee, 2026-12-13.
Baseline: tag `forward-xvii-audit-20261213`, commit `8a08350edbb137d532c1f3ef08351d71f1d4c939`.
Audit directory: `independent_audit_forward_xvi_xvii_20261213/` (did not exist before; no suffix needed).
Line numbers refer to `copy/tumbling/paper/main.tex` (XVI, 1962 lines) and `copy/passage/paper/main.tex` (XVII, 1905 lines), which are byte-identical to the pinned originals.

## 1. Bottom line

**I did not find a false assertion in either manuscript, and I did not find a counterexample to any named result.** Every named theorem, lemma, proposition and corollary survived a first-principles re-derivation of its proof chain. The critical formulas were derived independently before any diagnostic was run, and the independent numerics agree with them while every planted wrong variant is rejected.

What a hostile referee can still hold against the papers is exposition, not truth:

- **Strongest missing proof (XVI, lines 1148–1259).** The uniform stellar-flow derivative bounds (24)–(25) near radial, circular and central orbits, and the Hölder bookkeeping of the bootstrap (26)–(28) for 1 < k < 2, are asserted in a few lines. I could supply an argument for (24) (section 4, F1) and I verified the structure of the bootstrap, but I did not confirm every constant and exponent of (26)–(28) line by line. Everything nonlinear in XVI and the label maps of XVII rest on these.
- **Most likely to be over-read.** Four quantitative non-uniformities that the statements permit but a reader could miss (F3–F6): the Lemma 10 constant depends on how close the weight's support comes to radial orbits; the cubic law (2) is asymptotic only at extremely small frequencies; all thresholds collapse as k → 7/2; and XVII Theorems 4 and 7 are relative/phase statements, not absolute force-gap statements.

Two of my own first test designs were wrong and are reported as such in section 6. Neither indicates a problem in the manuscripts.

Verdict vocabulary: **holds** (I re-derived every step, or filled the omitted ones); **repairable gap** (conclusion re-derived or strongly supported, but the written proof omits an estimate a referee would demand); **major gap**; **false**; **unchecked**. This is a referee-level reading, not a formalisation.

## 2. Integrity

| Check | Result |
|---|---|
| Tag resolves to `8a08350…` at start and at close | yes |
| `check_pair` on originals at start (`original-start.log`) | 4 pins + 42 manifest entries, all OK |
| `check_pair` on copies at start (`copy-start.log`) | all OK |
| Shipped `verify/reproduce.sh` on `copy/tumbling` (`tumbling-rebuild.log`) | `PASS 7 exact logs, one clean build and matching PDF text.` |
| Shipped `verify/reproduce.sh` on `copy/passage` (`passage-rebuild.log`) | `PASS 7 exact logs, one clean build and matching PDF text.` |
| `check_pair` at close, `cmp` start vs end, originals | identical |
| `check_pair` at close, `cmp` start vs end, copies | identical |
| `git status` at close | only untracked `independent_audit_forward_xvi_xvii_20261213/` and the pre-existing `recurrence/` |

Nothing outside the audit directory was written. `recurrence/` was not opened. No commit, push, registry update, delegation, Colab or model routing. At most two processes ran at once, each single-threaded under `nice -n 10` with `/Users/maxf/miniforge3/bin/python3 -B` (Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3).

Order of reading: both `main.tex` files in full first; then the authors' `verify/AUDIT.md`, `STATUS.md`, `HANDOFF.md` and `reproduce.sh`. I deliberately never opened the authors' `verify/*.py` or `star.py`, so that my solver stayed independent. Consequence: I certify that the shipped checks reproduce byte-exactly, not what they test.

## 3. Dependency graph

```
XVI
 orbit geometry (9)-(11) ──► channels (12) ──► Lemma 7 (13) ──► Lemma 8 (14)-(16) ──► Schur (18) ──► Thm 1, law (2)
 Lemma 7 + boundary values (19),(20) + Lemma 10 (21) ──► Thm 9 ──► Thm 1, fixed-eps clause
 flow bounds (24),(25) + compactness, (23) + Lemma 11 + bootstrap (26)-(28) ──► Thm 2
 Thm 2 machinery + (29),(30) ──► Thm 3 ──► Thm 4 ((31),(32); asymptotics (5),(6))
 Thm 2, Thm 3 ──► Cor 5 (C^1 perturbation of the equilibrium)
 Thm 9 + Thm 4 ──► Thm 6
 Thm 4 + (33),(34) ──► Thm 12;  "exponents accumulate at zero" needs Thm 9

XVII
 XVI Thm 3/4 (in/out orbits), cut (6) ──► Lemma 2 ((7),(8)) ──► Thm 1 ((9)-(18)) ──► (4),(5);  Prop 3
 XVI Thm 9 + (19) ──► (22) ──► Thm 4 (with (23), (24)-(26) and the Thm 1 construction)
 Thm 5: self-contained (needs pi < Delta < 2 pi, T(E,0) increasing, analyticity inside the star,
        Lane-Emden uniqueness); its dynamical corollary and (33) need hypothesis (30)
 Lemma 6 ──► Thm 7: self-contained

External: global classical existence for compact C^1 data [Pf] underlies every "global classical solution".
```

## 4. Verdicts

Severity scale: none / low (cosmetic) / medium (a referee would require the missing argument) / high (result at risk).

### Forward XVI

| Result | Location | Verdict | Severity | Minimal repair or counterexample | Downstream |
|---|---|---|---|---|---|
| Theorem 1, fixed-branch law (2) | l.99–120; proof l.307–766, (18) l.717 | **holds** | none | — | Thm 4 rates; XVII |
| Theorem 1, infinitely many modes at fixed ε | l.116–119 | **holds** (it is Theorem 9) | none | — | Thm 6, Thm 12, XVII Thm 4 |
| Lemma 7 (positive slope), (13) | l.456–522 | **holds**; the value ξ = 1/32 was not checked, any ξ > 0 suffices | none | — | (16), (19), Thm 9 |
| Lemma 8 (expansion), (16) | l.575–617 | **holds** | none | — | Thm 1 |
| Boundary values (19), (20) | l.786–853 | **holds**; I re-derived the cutoff bookkeeping (d^{-9/4}, d^{-6}, d^{-9}) | low (terse) | State it as a lemma | Thm 9; XVII (22) |
| Lemma 10 (invisible modes), (21) | l.859–953 | **holds**; no counterexample found (T5) | low | Say that C_w and the range of x depend on the inner edge of supp w (F3) | Thm 9 |
| Theorem 9 (infinite spectrum) | l.774–784; proof l.956–1026 | **holds** | none | — | Thm 6, Thm 12, XVII Thm 4 |
| Flow bounds (24), (25) | l.1148–1205 | **repairable gap** (exposition) | medium | F1: factor the flow through the rotation vector (H/T)L | all nonlinear results; XVII label maps |
| Bootstrap (26)–(28) | l.1206–1259 | **repairable gap** (exposition): structure verified, exponents not confirmed line by line | medium | F2: an explicit composition lemma in C^{1,θ}, θ < k−1 | Thm 2, 3, 4, 6, 12 |
| Lemma 11 (invisible seed) | l.1074–1137 | **holds** | none | — | Thm 2 |
| Theorem 2 (arbitrary delay) | l.140–166; proof l.1262–1311 | **holds**, conditional on (24)–(28) | medium (inherited) | F1, F2 | Thm 3 |
| Theorem 3 (ancient orbit) | l.203–216; proof l.1313–1371 | **holds**, conditional on (24)–(28) | medium (inherited) | F1, F2 | Thm 4; XVII Thm 1 |
| Theorem 4 (prescribed quadrupole), (5), (6) | l.219–241; proof l.1373–1572 | **holds**, conditional on (24)–(28); the constant 1/√2 and "no fastest-mode assumption" both check | medium (inherited) | F1, F2 | Thm 6, Thm 12; XVII |
| Corollary 5 (no symmetry axis) | l.243–254; proof l.1574–1592 | **holds** | none | — | none |
| Theorem 6 (no exponential rate) | l.257–276; proof l.1594–1749 | **holds**, conditional on (24)–(28) | medium (inherited) | F1, F2 | XVII Thm 4 |
| Theorem 12 (converse) | l.1757–1913 | **holds**, conditional on (24)–(28) | medium (inherited) | F1, F2 | recurrence classification |

### Forward XVII

| Result | Location | Verdict | Severity | Minimal repair or counterexample | Downstream |
|---|---|---|---|---|---|
| Lemma 2 (canonical section), (7), (8) | l.264–393 | **holds** | none | — | Thm 1, Thm 4 |
| Theorem 1 (entrance and exit), (2)–(5) | l.137–172; proof l.395–671 | **holds**; orientations of all four integrals in (14)–(16) checked; T-uniformity checked at the level of the weighted norm, not constant by constant | low | — | Thm 4 |
| Proposition 3 (local exit) | l.679–721 | **holds**; scope is local (inside the ρ_β ball, rate strictly above β) | none | — | — |
| Identity (23), distance D_q | l.804–848 | **holds**; confirmed numerically to 4e-15 (T4) | none | — | Thm 4 |
| Theorem 4 (repeated changes) | l.739–767; proof l.774–1086 | **holds**, inheriting XVI (24)–(28) through XVI Thm 9/Thm 4 | medium (inherited) | F1, F2 | — |
| Theorem 5 (endpoint rigidity), (29) | l.1119–1146; proof l.1161–1435 | **holds**, including the removal of (28) and the case k = 2 | none | — | recurrence |
| Theorem 5, dynamical corollary and (33) | l.1131–1145, l.1437–1485 | **holds** under (30) and L¹ phase convergence at both ends | low | Say explicitly that (30) is used for both label maps and that (1+t)^5 comes from linear first and quartic second flow derivatives | recurrence |
| Lemma 6 (closed-orbit obstruction), (34), (35) | l.1497–1630 | **holds** | none | — | Thm 7 |
| Theorem 7 (pairwise exclusion), (36) | l.1632–1860 | **holds**; constants c_N are existence-only and were not estimated | low | — | recurrence, phase C¹ only |

## 5. Findings

**F1. XVI (24)–(25), l.1148–1205. Repairable gap, medium.** The linear bound on the first derivative of the stellar flow is asserted through Lipschitz turning roots. It is true, and the cleanest proof I found is not the one sketched. Write the flow as Φ_s = Rot(s (H/T) L) ∘ Ψ_s. The rotation vector (H/T)L is Lipschitz in phase space up to L = 0, because H and T are bounded Lipschitz functions of (E, j) and the vector L itself is smooth. The factor Ψ_s is periodic on each orbit with period 2T(E, j), since Rot(−2jH) Rot(2Δ) = Rot(2π). A periodic flow with a Lipschitz period and a rotation with a Lipschitz rotation vector both have Lipschitz constant O(1+s). The quartic bound on second derivatives then follows from Duhamel on the second variation: ∫₀ˢ (1+s−τ)(1+τ)² dτ = O(s⁴). This uses U_* ∈ C³, true for k > 1. This also explains the weight (1+t)^5 in XVII (30).

**F2. XVI (26)–(28) and the Lyapunov–Perron estimates, l.1206–1259 and l.1373–1572. Repairable gap, medium.** I verified the identities (H = R + N, z_h = R[z_h + N], both directions of spectral integration, the contraction formula for N[h₁] − N[h₂], the asymptotic (5) and the constant 1/√2 in (6) from ∫F·F̄ = 0). I did not confirm line by line the Hölder exponents in the composition with f̄ ∈ C^{1,k−1} when 1 < k < 2, nor the several estimates dismissed as "the same argument". I found no inconsistency. A referee should ask for one explicit composition lemma.

**F3. XVI Lemma 10, l.859–953. Holds; quantitative caveat.** Each estimate in (21) re-derives: the discarded arc θ < x/e, the angular error, the radial evaluation error (it needs only |v₂(r)| ≤ r^{−1/2}, not smoothness), ‖A‖_{L¹} ≤ C√x, the Abel split f = f₁ + f₂ and the H^{−1/2} → L²(da db) bound. Concentrating unit-energy potentials at the centre does not violate it: a profile supported below the inner radius of supp w contributes nothing to K, and a profile inside the weight's radial range is controlled through the Abel inversion on the interval J. The caveat is the range of validity. "Small x" means x < u_J/C₀, where u_J = U(r_min) − U(0) is the lowest potential level reached by supp w and C₀ ≈ 4.3–4.4 at k = 1.5 (measured, with the root searched on j < 0.9 j_c). Above that threshold there is a window of profiles the weight sees and the resonant curve does not. On my test family the best constant rises to ≈ 3.7 near that threshold and then falls (T5). So C_w grows without bound as supp w approaches the radial strip, and the ε-threshold of Theorem 9, roughly ε < 1/(5 C_w), is not uniform in w. Separately, the stability form ⟨V,KV⟩ ≤ C(x‖V‖² + ⟨V,M_xV⟩) that the proof suggests is valid as written only for k < 2 (it needs ∫dE/p < ∞). The lemma itself, with exact vanishing, is unaffected for all k.

**F4. XVI Theorem 1, law (2). Holds; quantitative caveat.** Independent derivation: with ζ₀ = εmκ/b₀ the correction is δ = −ζ₀³ log(−ζ₀²) μ₀/b₀, and Im log(−ζ²) = −π sgn(Re ζ) on the upper side of the real axis, so Im ζ = π|ζ₀|³μ₀/b₀ > 0 for either sign of ζ₀. The sign of the pole is therefore not load-bearing. What carries the result is B₀ ≥ 2/5 and Im F(x+i0) = −πx²M_x for x > 0 (the sign is opposite for x < 0, and (20) is correctly restricted to x > 0). The caveat: M_x converges to M₀ slowly. On my family ‖M_x − M₀‖/‖M₀‖ is 0.51 at x = 0.01 and 0.20 at x = 0.0012, with exponent between 0.3 and 0.5 (T6). The cubic law is asymptotic only for |ζ| well below 10⁻³ in Lane–Emden units. Numerics should use the pencil, never (2), at moderate ε.

**F5. Uniformity in k. Not an error.** Measured max Δ/π over occupied orbits: 1.512 (k = 1.05), 1.663 (1.5), 1.831 (2), 1.932 (2.4), 1.9993 (3.25). The bound Δ < 2π holds with a strict gap for each k, but the gap closes as k → 7/2, where the channel (−2, 2) becomes nearly resonant in the envelope. τ₀ and every "sufficiently small" threshold therefore degenerate as k → 7/2.

**F6. XVII Theorems 4 and 7, scope. Not an error.** Theorem 4 controls normalised fields: the rotation-orbit diameter tends to √2 times A_n while A_n ↓ 0, so the absolute force gap tends to zero. The relative error in (24) is proportional to the inserted coefficient, which is essential because the inserted rate lies below the first one; the pair of modes is chosen before the amplitude, as the text says, and no translation modulus uniform over modes is used. Reflections add nothing, because an improper rotation acts on a quadrupole force exactly as the corresponding proper one (T4). Theorem 7 separates in phase C¹ only: all members f_s have identical force fields, so (36) contains no field separation and cannot be strengthened to one.

**F7. XVII Theorem 5, the hostile checklist.** Each item of priority question 1 was checked.
- Auxiliary versus physical flow: S conjugates the Hamiltonian flows of f_− and f_+ as auxiliary Hamiltonians; the physical transport enters only through S. Correct.
- Dense tori with merely smooth weights: a resonance holding on an open set forces (n₁∂_I + n₂∂_j)²g = 0 or n₁g_I + n₂g_j = 0 there, hence everywhere by analyticity of g, contradicting the edge behaviour or the non-constant ratio Δ/2π. Correct.
- Variable weight directions: (E, j, L·n̂(E,j)) are still in involution and the Lagrangian tori are the fixed-axis tori, so the cycle integrals are (I, j, J_n). Correct.
- Exactness and C¹: Ω_− is star-shaped about the origin since U_* increases; Stokes for C¹ maps by approximation. Correct.
- Integer matrix: differences and sums of rows of a unimodular matrix are primitive, so the face argument gives j' = j, |J'| = |J_n|, I' = cI + dj + eJ_n. c = 1 from g_I < 0. d = 0 because the ratio g_j/g_I = Δ/2π lies in (1/2, 1) on both sides, so two such ratios cannot differ by a nonzero integer (confirmed numerically for five k). Correct.
- Scale and index: the vanishing order at the edge gives k; −g_I/g_c → 2kν_c/D_* is a known multiple of D_*^{−1/4}, which fixes D_*, then a₀, then the Lane–Emden solution. Correct.
- Shear, including k = 2: two J_n-derivatives give ∂_I²a_+ = 0 and then g_III = 0, so g is quadratic in I, forcing k = 2 and E affine in I, contradicting strict monotonicity of T(E, 0) (confirmed numerically: 5.57 → 48.5 at k = 2). The small-stream assumption (28) is genuinely removable.
- Poles, radial and circular degeneracies, non-dense tori: handled by Hausdorff limits from dense tori whose target actions stay in the compact support of w_+. Correct.
- Scattering maps: Ψ_± exist, are C¹ and symplectic on nested collars under (30); f(t₀) = f_+ ∘ Ψ_+ by L¹ convergence and mass accounting, which also gives surjectivity onto Ω_+.
- If (30) fails, nothing in (33) is proved; only the map statement survives, for any C¹ symplectic S one can exhibit by other means.

**F8. XVII Theorem 1.** The projections are jointly reachable by the quotient-isometry argument; the eight moment constraints are generated by translations, boosts and the two transverse spins; B_E in (7) carries the negative field-energy term and the four generators have signs (+,0), (0,+), (0,−), (−,∗), all odd under the reversing involution, so the scaling ansatz gives a Lipschitz section. In (14)–(16) the exterior integrals need β₁ > β and the middle one β₀ < β; orientations are right. Reversibility gives (4) and the first relation of (5) exactly because Q ∈ SO(3).

**F9. Hypotheses that are, or are not, load-bearing.**
- supp w compact in the regular set: load-bearing three times (no resonance of the streaming term on the slow strip, Lemma 10, compact target supports in Theorem 5). Do not relax.
- ∫w j² dγ = 0: on my reading not used by the linear proof of Theorem 1; it is used for the exact invariants of the nonlinear statements.
- 1 < k: needed for f_* ∈ C¹ and U_* ∈ C³. k < 7/2: finite radius. See F5 near the upper end.
- Theorem 5: C¹ regularity of S and star-shapedness are used; total spin need not vanish.

## 6. Independent computations

All scripts are in `tests/`, logs beside this file. `lane.py` is my own Lane–Emden and orbit library; `nbody.py` integrates Cartesian test particles with no action variables. Every claim tested has a control that must fail.

| Test | Claim tested | Result | Failing control |
|---|---|---|---|
| T1 `t1_orbits.py` | T, Δ formulas (10); π < Δ < 2π; H > 0; I_E = T/2π, I_j = −Δ/2π (XVII (31)); T(E,0) increasing; ∂_j(jg) > 0; slow coefficient → minus diameter mean (Lemma 7). k = 1.05, 1.5, 2, 2.4, 3.25 | PASS, 46 checks. Quadrature vs direct ODE ≤ 2.4e-10; action derivatives to 5e-8 | wrong sign of I_j off by ≈ 1.1; plus sign of the limit rejected; Kepler field gives Δ = 2π exactly |
| T3 `t3_response.py` | Channel weights 1/4, 3/8, 3/8; R = wM_z + J(w_E A + w_j N); dγ; slow frequency; pole −εmK/ζ; pairing. Brute force in Cartesian phase space, 3 × 93 000 orbits, ζ = iγ, γ = 0.08, 0.04, 0.02 | PASS. Deviation from the independently derived channel formula: +0.03 %, +0.05 %, −0.004 % (standard error 0.2–0.4 %). Re Z = 0 within error | pole alone off by 39–62 %; weights exchanged off by 15–21 %; J-term dropped off by up to 45 %; slow frequency doubled off by 10–22 %; sign of m rejected |
| T4 `t4_rotation.py` | XVII (23), D_q, diameter √2, reflections | PASS. Max error 3.6e-15 over 40 random cases and 20 phase pairs | formula without the reflected term off by 3.6; sum instead of maximum off by 5.0 |
| T5 `t5_lemma10.py` | XVI Lemma 10, adversarial search over 108 wave packets from r = 0.03 outwards, 11 rates from 0.04 to 3.75e-5 | PASS, no violation. Best constant 3.69 at x = 3e-4 (the patch threshold), then 2.51, 1.18, 0.42. Stable to 4 % under the last frequency refinement | observing only energies above the patch: constant grows ×708 while x falls ×1067 |
| T6 `t6_density_limit.py` | Norm limit M_x → M₀ (Lemma 7, boundary values) on the same family | PASS. Relative distance 0.77 → 0.034 over x = 0.04 → 7.5e-5; fitted exponent 0.50 (local 0.28–0.72) | Jacobian 1/g instead of 1/g²: distance stays at 7.5 |

Derivation behind T3, done before the run. From ∂_t f + Df = −{f̄, Φ} and Fourier series in angles, ⟨V, S*h⟩ = (2π)³ ∫ dI Σ_n (n·∂_I f̄) |V_n|²/(n·Ω − ζ). For f̄ = w(E,j)L₃ and n = (h, ν, m): n·∂_I f̄ = mw + L₃(w_E ω_{hν} + ν w_j). Averaging over inclination with ∫|d²_{mν}|² dcos ι = 2/5 and ∫cos ι |d²_{mν}|² dcos ι = mν/15 gives the weights 1/4, 3/8, 3/8 and the factor mν/6. Pairing (h, ν) with (−h, −ν) gives 2ζ/(ω² − ζ²). This matches the manuscript's −εmK/ζ + εζ S*R(1−P)(A² − ζ²)^{−1}S.

**Runs that failed for reasons of my own, reported in full.**
- `t3_pole_v1_misdesigned.log`: my first version compared the brute force with the pole term alone at γ = 0.04–0.08, which is not small against the slow frequencies jg ∈ [0.015, 0.077] of the patch. It reported a ratio 1.69. The design was wrong; the manuscript's formula at finite γ, which includes the slow channel, then matched to 0.05 %. The v1 discrepancy is itself the "pole alone" control of the final test.
- `t5_lemma10_v1…`, `…v2…`, `…v3…`: the first range of x stopped above the patch threshold, where the constant was still rising (0.21 → 1.75), which looked like a violation. Extending x below the threshold showed the peak and the decline. v3 used a refinement criterion (level 4 vs level 2) that the data did not support; the final criterion compares the last two levels, and the level-2 figure (ratio 1.64 at the smallest x) is still printed.
- T1 crashed twice on harness bugs (a root tolerance below SciPy's minimum; a control class missing a method; a test bump centred outside the orbit at k = 3.25). Fixed in the harness; no result changed.

**Inconclusive or limited.**
- T5 and T6 are finite-dimensional cutoff computations. They are evidence for those calculations only. A finite family bounds the true suprema from below.
- T6's local exponent above 0.5 at the two smallest rates is probably under-resolution of the family at the centre (smallest packet r = 0.03), not a real rate.
- T3 is on the imaginary axis. I did not brute-force the boundary value Im F(x+i0) on the real axis; (20) was checked by hand and through T6's forms.
- No nonlinear statement (XVI Thm 2–4, 6, 12; XVII Thm 1, 4, 5, 7) was tested numerically. Those verdicts rest on reading alone.
- The planned windowed-FFT spectral density test was replaced by T3 and T6 and was not run.

## 7. Strongest surviving statements

**A single outgoing branch.** For 1 < k < 7/2, any nonzero smooth real w compactly supported in the regular actions, and 0 < ε < ε₀(w, k), the equilibrium f̄_ε = f_* + εwJ has a growing degree-two mode with Re ζ = aε + 2a³bε³ log(1/ε) + O(ε³), Im ζ = πa³bε³ + o(ε³), a, b > 0. This needs only Lemma 7 and the Schur reduction, not Theorem 9. For each growing mode with β = Im ζ and each small δ there is a confined global classical solution with f⁻(t) = f̄_ε + δ Re(e^{−iζt}h_ζ) + O(δ^{1+κ}e^{(1+κ)βt}) for t ≤ 0, with the mass, energy, centre, momenta and value distribution of f̄_ε, whether or not faster modes exist. Its time reversal converges to f̄_{−ε} with force distance (1/√2 + o(1))δe^{−βt}. The nonlinear half is conditional on F1 and F2.

**The infinite spectrum.** For two separated bumps and each fixed 0 < ε < ε₁(w, k), each order m = ±2 has infinitely many distinct growing frequencies in the first quadrant accumulating at zero, with Im ζ = O((Re ζ)²) and normalised radial coefficients tending weakly to zero. No rate law is uniform along the sequence. ε₁ is of order 1/(5C_w) and degenerates as supp w approaches radial orbits. A weaker statement that avoids Theorem 9 altogether: for every N there is ε_N > 0 with at least N growing modes for 0 < ε < ε_N.

**Local matching.** For any incoming orbit converging to f̄ and any outgoing ancient orbit, both exponential in C¹ past the cut (6) and supported in K, and every large T, there is a global classical solution within Ce^{−cT} in C¹ of the first on [−T, 0] and of the second on [0, T], whose midpoint datum is f̄ composed with a compactly supported Hamiltonian diffeomorphism, with exactly the invariants of f̄. For a reversed pair f_T(−t) = R f_T(t), so the fields at ±T coincide modulo rotation while staying a fixed distance from F_*. Exit (Proposition 3) is a statement inside the ρ_β ball only.

**Global rigidity.** If a C¹ symplectic diffeomorphism S: Ω_− → Ω_+ satisfies f_+ ∘ S = f_−, for f_± = G_±(E_±) + W_±·L with compactly supported regular vector weights, not both zero, then the two Lane–Emden stars coincide and E, j and |w| are preserved, as is the projection of L on the weight direction on active patches. No smallness of the weights is needed. For a uniformly confined classical orbit converging in phase L¹ to f_± at the two ends and satisfying (30), every occupied trajectory has zero net change of stellar energy and of j², which is (33). Separately, and with no decay or confinement hypothesis, (36) forbids any trajectory, or any pair related by a global C¹ symplectic map, from being C¹-close in phase to two different members of the family f_s.

## 8. What Codex can safely use for recurrence

Safe as stated:
- The orbit facts of T1 (π < Δ < 2π, T(E,0) increasing, action derivatives) and the channel formula of section 6, which `tests/t3_response.py` validates at finite damping rate. `tests/lane.py` can be reused as an independent kernel.
- Im F(x+i0) = −πx²M_x for small x > 0, B₀ ≥ 2/5, and the fixed-branch law (2) at fixed branch and ε → 0.
- Theorem 5 as a statement about symplectic maps, with no smallness assumption, and (33) under (30).
- Theorem 7 as a phase-C¹ obstruction valid for every trajectory.
- XVII Theorem 1 and (5) for a given in/out pair.

Usable with the stated condition:
- Everything nonlinear in XVI (Thm 2, 3, 4, 6, 12) and XVII Thm 4: conditional on the exposition gaps F1 and F2, which I believe are fillable.
- Infinitely many modes at one fixed ε: true, but ε₁ depends on w through C_w.

Do not infer:
- A cubic law, or any rate law, uniform along the infinite sequence.
- Thresholds uniform in w, or in k near 7/2 or near 1.
- Quantitative use of (2) at |ζ| ≳ 10⁻³.
- An absolute force gap from Theorem 4, or any force-norm separation from Theorem 7.
- Rigidity (33) for an orbit without the weighted decay (30) at both ends, or without phase L¹ convergence.
- That a return to the same equilibrium or to a rotation of it is excluded. It is not.
- Anything for k outside (1, 7/2), for a point mass, or for weights reaching radial or circular orbits.

## 9. Not checked

- External inputs. None of the cited papers was consulted. Pfaffelmoser's global existence for compact C¹ data is used at its standard statement, recalled and not re-read. Guo–Lin, Wang–Guo–Lin–Zhang, Lemou–Méhats–Raphaël, Allen–Palmer–Papaloizou, Papaloizou–Palmer–Allen, Rozier et al., Iacobelli and Shilnikov are unverified; no step I verified depends on a specific statement from them.
- The authors' `verify/*.py` and `star.py` were not read. I ran them only through `reproduce.sh`.
- `main.pdf` was compared with `main.tex` only by the shipped script (pdftotext); I did not read the PDFs.
- No threshold or constant (ε₀, ε₁, τ₀, ρ_β, c_N, C_w beyond T5's family) was computed.
- Line-by-line constants in XVI (26)–(28), the C^{1,θ} composition for 1 < k < 2, and the "same argument" estimates of the Lyapunov–Perron constructions in both papers.
- The exponent ξ = 1/32 in Lemma 7 and the exact powers in the remainder kernels of Lemma 10.
- T-uniformity of every constant in XVII (9)–(18); the N-dependence of c_N in Theorem 7.
- Novelty: not judged, as instructed.
- `recurrence/`: not opened.

## 10. Files

`FILES.sha256` in this directory lists every file here with its SHA-256. Scripts: `tests/lane.py`, `tests/nbody.py`, `tests/t1_orbits.py`, `tests/t3_response.py`, `tests/t4_rotation.py`, `tests/t5_lemma10.py`, `tests/t6_density_limit.py`, and the retired `tests/t3_pole_v1_misdesigned.py`. Environment: `env.sh`.
