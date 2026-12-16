# Independent hostile audit: `casimirs`, `stability`, `periodic_revision`, `current_rigidity`, `feedback`

Auditor workspace: `recurrence/independent_audit_trilogy_and_forward_20261214/` (called `W` below). Date: 2026-12-14.

## 0. Bottom line

- **I did not break any theorem.** No statement I audited is `false`, and I found no `major gap`.
- **Trilogy (`periodic_revision` + `casimirs` + `stability`).** The bridge lemma closes the previously open step with no regression. `casimirs` Theorems 1 and 4 and `stability` Theorem 1 hold, conditional on two external papers. One of those (Lemou–Méhats–Raphaël) I confirmed from source; the other (Sánchez–Soler) I could **not** access, so its use is unverified by me. I audited `periodic_revision` in depth only on the changed lines; the rest got one full read with spot checks. So: ready for human refereeing, not "fully verified".
- **`current_rigidity`.** Theorem 10, Lemma 11 and Corollaries 12–13 hold as stated, and the exponent 11 is correct. They are **conditional theorems about a solution that stays in a common phase box for all time**. For the shear datum only the time-zero hypotheses are verified; permanent confinement is not proved (the paper says so itself, l.1547–1549). The result is therefore not an unconditional statement about the shear.
- **`feedback`.** The logic and all scale arithmetic of Theorem 15 (and Theorem 4, Proposition 13, Corollary 14) check out, and every loophole the brief asked me to hunt is closed. I did **not** re-derive the fine estimates of Lemmas 7–9 line by line, so the verdict is "holds at the level checked", conditional on those lemmas, LMR and Pfaffelmoser's global existence. No estimate is imported from `crossing`–`precession`.
- **Integrity and reproduction.** All five pinned digests and every manifest entry match at start and at close. All five `reproduce.sh` ran on physical copies with exit 0. Another process created and modified `recurrence/winding/` during the audit; that was not this audit, which wrote only inside `W`.

Verdict vocabulary: `holds` | `holds conditional on named unrefereed input` | `repairable gap` | `major gap` | `false` | `unchecked`.

## 1. Procedure actually followed

1. `W/integrity_start.log`: 5 pinned digests and all 130 internal entries OK.
2. Blind read, in full, in this order: `casimirs/paper/main.tex`, `stability/paper/main.tex`, diff of `periodic/paper/main.tex` vs `periodic_revision/paper/main.tex` (saved as `W/periodic_vs_revision.diff`) and then `periodic_revision/paper/main.tex`, `current_rigidity/paper/main.tex`, `feedback/paper/main.tex`.
3. Only then: the two `DEPENDENCIES.md` and the five `reproduce.sh`.
4. Own tests designed and run (`W/tests/`). After that, the copied `verify/*.py` were grepped for outside paths (none found); I never read their contents.
5. Never opened: any `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md`, prior `REVIEW.md`, or the earlier audit directories.

## 2. `periodic_revision`: bridge lemma closure

File `periodic_revision/paper/main.tex`. The diff against the frozen `periodic/paper/main.tex` touches only l.16 (new theorem environment), l.48 (subtitle) and l.485–589 (the lemma, replacing old l.484–518).

| Item | Lines | Verdict | Notes |
|---|---|---|---|
| Closes old `periodic` l.503–513 (smooth dependence of the inner outputs on C, μ, τ through the regular centre) | 514–551 | `holds` | Twice-integrated equation re-derived: kernel (z−z²), constant 1/6, contraction and Neumann series on C[0,l]; ∂_s W formula correct. The rewrite of the g₀ argument (l.519–522) is correct and gives a bounded velocity range since S₋−r² ≥ S₋−1/4 > 0. |
| Exact zero-bridge solution W = C + D V(μDr), M(r_m) = 1/μ | 553–557 | `holds` | Re-derived from the unit conversion; confirmed by direct ODE integration (T4). |
| Jacobian [[1, D²r_m V′(μ₀Dr_m)], [0, −μ₀⁻²]], upper-right = 1/(μ₀²r_m) | 565–573 | `holds` | Re-derived; finite differences agree to 1e-6 (T4). Outer outputs do not depend on (C, μ). |
| Positivity, exclusion of re-entry, smooth join | 576–586 | `holds` | Uses τ ≥ 0, G(0) > 0, W increasing, and that only f_in is present near r_m on both sides. |
| Regressions elsewhere | whole file | none found | All other lines are byte-identical to the frozen paper. §6 (l.934–947) already chooses τ after D and δ, consistent with "no uniform lower bound on τ₀". |

Numerical remark: at D = 40 a bridge amplitude τ = 2e-3 already adds mass of order 2, so τ₀ is very small in practice. That agrees with the lemma's explicit disclaimer and is not an objection.

## 3. `casimirs` and `stability`

### `casimirs/paper/main.tex`

| Result | Lines | Verdict | Conditional on |
|---|---|---|---|
| Theorem 1(1), rigid case | 111–115, proof 164–196 | `holds conditional on named unrefereed input` | Sánchez–Soler: polytrope is the unique (up to translation) minimiser of the energy at fixed mass and L^{1+1/k} norm. **Not accessible to me.** |
| Lemma 2 (inverse for the value distribution) | 223–331 | `holds conditional on named unrefereed input` | LMR radial strictness (confirmed from source, see §6). |
| Lemma 3 (controls) and Brouwer matching | 340–374, 561–623 | `holds` | — |
| Theorem 1(2), periodic examples | 116–128, §5 | `holds conditional on named unrefereed input` | The companion `periodic_revision` §§2–7 (its Theorem 1), plus LMR. |
| Excess formula (excess) | 155–159, 625–635 | `holds` | Sign and coefficient |e*|/λ* re-derived and tested. |
| Theorem 4, universal upper bound | 727–733, proof 759–865 | `holds conditional on named unrefereed input` | Sánchez–Soler minimality **and** compactness of minimising sequences up to translation. |
| Theorem 4, positivity/vanishing of B_P and closed forms | 734–757 | `holds` | — |
| Theorem 4, attainment | 867–1059 | `holds conditional on named unrefereed input` | `periodic_revision` construction. |

What I re-derived by hand: the layer-cake reduction; the scaling law (mass ÷ αβ², power × β^{−3(p−1)}, energy × β^{−2}); the kernel computation h = −p(Z−ΠZ) and its test identity; the weights 1, U*(0)+t, Φᵢ′(G*) and the identity "energy weight = e* − A*^{−1/k} G*^{1/k}"; the unit conversion (units); identity (dual); the capped bathtub step; the normalisation ∫y(1−y)^k = ‖H₀‖²/2 = 1/((k+1)(k+2)); the tail and limit argument; B_∅ and the p = 2 minimiser; the primitive trick behind (costdiff); the three normalised rows and the row-independence condition k(p−1) ∉ {0,1}.

Hunted and not found: a sign error in the variational constraint (the sign of (excess) is consistent with "the power cannot be smaller", l.193–196); a missed nonnegativity or connectedness check when matching several Casimirs (values above a occur only on the unchanged part of the primary, l.549–559, and σ_V(t₀) > t_a holds with margin).

Minor remarks, none affecting validity:
- l.171–183: the uniqueness argument leans on the exact form of the Sánchez–Soler theorems (equality vs inequality constraint on the norm). Either form suffices for the use made here, but a referee with the paper in hand should confirm the theorem numbers.
- l.301: only the radial case of LMR is needed here.

### `stability/paper/main.tex`

| Result | Lines | Verdict | Conditional on |
|---|---|---|---|
| 0 < κ < 1 | 108–116 | `holds conditional on named unrefereed input` | LMR Prop. 3.6 for **non-radial** h with kernel exactly span{∂ᵢU*} (confirmed from source). |
| Lemma 1 (expansion of L) | 161–201 | `holds` | Re-derived; confirmed numerically to 1.5e-4. |
| Theorem 1, joint inequality (joint) | 118–129, proof 202–262 | `holds conditional on named unrefereed input` | `casimirs` §7.1 (hence Sánchez–Soler) and LMR. |
| Sharpness of the mass coefficient | 130–131 | `holds conditional on named unrefereed input` | `casimirs` Theorem 4 attainment. |
| Sharpness of the force coefficient, finite-time data | 131–138, 264–400 | `holds conditional on named unrefereed input` | Global classical existence. |

Both coefficients re-derived: the optimal amplification is α = 1/κ and the numerator simplifies to κ⁻¹−1; the response sign δU = +λKh; the energy coefficient ⟨h,Kh⟩−‖Kh‖²; the endpoint ratio κ/(1−κ) saturates (joint) exactly.

Independent numbers (T3): for k = 2, κ ≈ 0.593, attained in the radial sector; l = 1 second eigenvalue 0.392, l = 2 top 0.437. The translation eigenvalue is 1.000000.

One citation objection (severity: low; no downstream impact; repair: change the reference). l.375 cites Bohun–Bouchut–Crippa Theorem 1.1 for global *classical* existence. That paper is about Lagrangian solutions; the classical result is Pfaffelmoser's (or Lions–Perthame). The `feedback` bibliography (l.2397–2402) already words this correctly.

## 4. `current_rigidity`

File `current_rigidity/paper/main.tex`. Numbering: Thm 1 (l.117), Lemmas 2–6, Thm 7 (l.988), Thm 8 (l.1179), Lemma 9 (l.1216), Thm 10 (l.1558), Lemma 11 (l.1584), Cor 12 (l.1812), Cor 13 (l.1961), Cor 14 (l.2063).

| Result | Lines | Verdict | Notes |
|---|---|---|---|
| Section 2 radial twist (H_E > 0) | 191–289 | `holds` | Milne inequalities, sign of (sB)⁗ and dT/dE > 0 confirmed numerically for k from 1.05 to 3.45 (T5). |
| Theorem 1, part 1 | 117–127, 720–773 | `holds` for the structure; Lemmas 4–5 internals `unchecked` | Lemma 3 fully re-derived; the five exponent constraints (l.474–480) and the summability 2h−2−2b < −1 verified; coordinate velocities (motion) re-derived; closing argument and the advanced formula re-derived. The dyadic bookkeeping of Lemma 4 (l.557–609) and Lemma 5 (l.684–718) got only a scaling sanity check. |
| Theorem 1, part 2 and Lemma 6 (material circles) | 128–145, 823–975 | `holds`, resting on part 1 | The area/topology argument of Lemma 6 re-derived in full. |
| Theorem 7 | 988–1167 | `holds conditional on named unrefereed input` | LMR. Identity (pair) re-derived. |
| Theorem 8, Lemma 9 | 1179–1498 | `holds conditional on named unrefereed input` | LMR. Energy–Casimir step, sorting by nestedness, Hessian (hessian), bathtub equality all re-derived. |
| Theorem 10, Lemma 11 | 1558–1811 | `holds conditional on named unrefereed input` | LMR. See below. |
| Corollary 12 (Orlicz) | 1812–1960 | `holds conditional on named unrefereed input` | LMR. The passage l.1930–1954 is terse; I found no failing inference. |
| Corollary 13 (exponent 11) | 1961–2034 | `holds` given Theorem 10 | Fully re-derived. |
| Corollary 14 | 2063–2108 | `holds`, resting on Theorem 1 | — |

**Answers to the specific attacks.**

- *Does the |∇g| log(1+|∇g|) bound give uniform control over radial superlevels through r → 0 and j → 0?* Yes, in the form the proof needs. Density equicontinuity is claimed only on annuli (the 1/r² weight is acknowledged, l.1843–1851); globally only C¹ potential convergence is used. All circle arguments are made for almost every j > 0 on compact regular patches, with a circle-dependent subsequence (l.1896–1909), and (bandbound) then extends to all labels almost everywhere. Nothing is asserted at r = 0 or j = 0 that the bound cannot deliver.
- *Does optimising translations and rotations separately at each time preserve the bound, and is 11 exact?* Yes. The alignment-optimised distance is a pseudo-metric on rigid-motion classes, so the triangle inequality through a fixed Z is legitimate. The chain is ‖·‖_∞ ≤ C d₂^{2/5}, Hölder with H^{4/5}, hence c_K ≤ C H^{9/5}(·)^{1/5}, then ∫e² ≥ c(N−L₀)H^{−10} with H = 2TL₀/(N−L₀), giving 11. The good-visit count ≥ (N−L₀)/2 survived 3,758 random and adversarial visit sets (T6).
- *Does Theorem 10 need a rate, late smallness or a frequency assumption?* No. The "moreover" part (l.1564–1568) assumes none of these.
- *Does the shear satisfy every hypothesis?* **No, only the time-zero ones.** Nested, connected, equal-area superlevels, exact stellar density, non-stationarity and C¹ closeness are all true and numerically confirmed (T6). But Theorems 8/10 and Corollaries 12/13 also assume a common compact phase box for all t ≥ 0 (l.1170–1172), which is not proved for the shear. Corollary 13 additionally needs a positive measure of "visit" times to say anything. The mass/energy-matched dilation is correct, but the dilated datum no longer has the stellar superlevel areas; the paper handles this by undoing the scaling (l.1553–1556).

Lemma 11 chain re-derived: (bandbound); ρ_{|η|} ≤ CA²; Δ₀ = ‖V₀‖_{C²} ≤ CA²; return-time comparison |H_α−H_{*,α}| ≤ CΔ₀/D²; relative error CΔ₀λ/I^{3/2} = O(√A).

Upstream dependency: only LMR Prop. 3.6 (energy-only projector, which the paper correctly notes is the stronger form). The twist argument from the companion `penetration` is reproduced in §2 and I checked it there.

## 5. `feedback`

File `feedback/paper/main.tex`. Numbering: Thm 1 (l.118), Thm 2 (l.144), Cor 3 (l.163), Thm 4 (l.177), Lemmas 5–12, Prop 13 (l.1800), Cor 14 (l.2037), Thm 15 (l.2126).

| Result | Lines | Verdict | Notes |
|---|---|---|---|
| Theorem 4 (interior visits) | 177–194, 1949–2022 | `holds conditional on named unrefereed input` | Rests on Theorem 1 of the paper, whose supporting Lemmas 7–9 I checked for scale consistency only. |
| Proposition 13 (stellar response) | 1800–1947 | `holds conditional on named unrefereed input` | LMR. Limit equation, Π_orb u_c = 0 (cost CTλ → 0), coercive form and the sign 𝔰_l > 0 all re-derived. |
| Corollary 14 (local rate obstruction) | 2037–2108 | `holds`, given Theorem 4 | Two-centre argument re-derived; it genuinely needs ρ ≥ 0 and mass M. |
| Theorem 15 (direct interior tide) | 2126–2346 | `holds conditional on named unrefereed input` | Lemmas 6–9 as adapted, LMR, Pfaffelmoser. |

**Answers to the specific hunts.**

- *Two interior bumps cancelling the signal?* No. The bumps are functions of stellar energy only, hence spherically symmetric, hence their degree-4 projection is exactly zero. The matching matrix is invertible for ordered disjoint bumps, and negative coefficients do not threaten positivity because f* is bounded below on the bump supports (T7). The modified coercivity with the extra Cλ² is correctly argued.
- *Confinement in a common box through [0, ST]?* The impulse bound is I ≲ Tλ√log = bζ√log. In Theorem 15 this is o(b^{3/2}) because 1 + α/3 > 3/2; in the first family because 1 + γ ≥ 8/5. The two-observation kernel estimate behind it (‖K‖₂² ≲ log(1/λ)) I re-derived. Confinement is claimed only through ST, as the paper states.
- *Any nonnegative mass-M target and arbitrary rigid motions?* Closed. Two aligned copies of the target near the star must have centres o(1) apart (each ball of radius r₂ holds more than M/2), so the two alignments compose to a near-identity rigid motion and the rotation-factor argument (min P₄ = −3/7 > −1) applies. The interior reading comes from the transported core's density, since grazing particles never enter the test ball.
- *Upstream dependencies.* `DEPENDENCIES.md` (read after the blind read) lists only LMR and Bohun–Bouchut–Crippa/Pfaffelmoser as analytic inputs; `detuning` and `precession` are provenance. I confirm the manuscript restates the arguments it uses. **Verified by me:** Lemma 5's exponent α = k+3 (independent orbit integration, T8), (om), identity (energyid), Proposition 13, Corollary 14, all angular algebra, all clocks, the mixed-kernel coefficient 8/(105π²), every exponent relation. **Left conditional:** the weighted estimates of Lemma 7 (l.559–623), Lemma 8 (l.666–770), the flux bookkeeping of Lemma 9 (l.882–1032) and its shortened version in Theorem 15 (l.2243–2294, where I checked only the final display's arithmetic), and the layer errors in Lemma 10.

Scale checks, all exact (T7): α = 1+3γ+ν in both regimes; every relation in (balance); λd = cT^{−β*} with β* = 2−2γ/α; at k = 2 the powers 34/5, 38/5, 42/5 and β* = 42/25; Theorem 15's λ = cT^{−(4/3+1/α)} = Δ_b T^{−2/α}, which is T^{−23/15} at k = 2, slower than T^{−2}.

## 6. External citations

- **Lemou–Méhats–Raphaël, arXiv:1007.4095.** Checked from the arXiv HTML source by a fetch agent. Proposition 3.6 is stated for all h ∈ Ḣ¹ (non-radial included); the projector (3.8) averages over energy level sets only; the kernel is exactly span{∂ᵢφ_Q}; (3.29) is the coercivity modulo translations; hypotheses are a continuous compactly supported Q = F(e) with F ∈ C¹ and F′ < 0 below the cutoff. Their Poisson normalisation is Δφ = ρ, so the papers' instruction "use 4πf*" is right. All three papers use it consistently with this.
- **Sánchez–Soler (2006).** Could not be accessed (publisher refused, PDF unreadable). Its use in `casimirs` §2 and §7.1 and in `stability` §3 is **unverified by me**.
- **Global classical existence.** Standard (Pfaffelmoser); see the citation remark in §3.

## 7. Independent tests

Scripts in `W/tests/`, logs in `W/tests/logs/`. All run with `nice -n 10`, single-threaded, `python3 -B` 3.10.14, numpy 2.2.6, scipy 1.15.3, sympy 1.14.0. "Controls" are negative controls that must fail.

| Test | What it checks | Passes | Controls failing as intended | Unexpected lines |
|---|---|---|---|---|
| T1 `t1_casimirs_B` | B_P by an independent convex program vs closed forms; B = 0 at p = 1+1/k, > 0 nearby; span criterion | 33 | 12 | 1: my "no positivity" control at k = 1.2 was within tolerance (the true gap there is 3e-6). Auditor misdesign. |
| T2 `t2_casimirs_inverse` | Self-consistent solver for the σ_V law: exact equimeasurability, δM, δH against the claimed weights, excess identity | 8 | 5 | 1: my own density-grid tolerance (1.6e-4 vs 5e-5). |
| T3 `t3_stability` | Spectrum of K, κ, Lemma 1 second variation, coefficient algebra | 14 | 9 | 3: discrete radial form has eigenvalues of −1e-5 where the exact form is ≥ 0. Auditor quadrature mismatch. |
| T4 `t4_bridge` | Zero-bridge solution, Jacobian, Newton branch for τ > 0, lift formula, 4π | 11 | 3 | 1: lift formula agrees to 2e-6, my tolerance was 1e-6. |
| T5 `t5_rigidity_twist` | Milne inequalities, (sB)⁗ < 0, dT/dE > 0, (vary), (edge) | 22 | 6 | 3: finite-difference fourth derivative is noise for the very large stars at k = 3 and 3.45 (closed form is negative throughout); my "mt < 3" control is actually true at k = 3.45. |
| T6 `t6_rigidity_exponent_shear` | Exponent ledger, good-visit counting, pulse example, shear areas/topology/density/current/energy, dilation | 14 | 9 | 0 |
| T7 `t7_feedback_algebra` | Exponent ledger, angular algebra, clocks, mixed kernel, bump matching, two-centre argument | 27 | 6 | 0 |
| T8 `t8_feedback_precession` | Precession deficit ∝ depth^{k+3} by direct orbit integration (k = 1.2, 2, 3) | 8 | 4 | 0 |

Selected results: dH against the weight U*(0)+t: finite difference −3.04304 vs predicted −3.04214. Lemma 1 second variation: 12.1717 vs 12.1736 (without the projector: 7.95). Precession exponents extrapolated to zero depth: 4.945, 4.158, 5.935 against 5, 4.2, 6. Shear superlevel areas: max deviation 2.4e-4; a 20% velocity stretch is detected at 20%.

Every unexpected line traces to my own tolerance or control design, not to a claim in the papers.

Misdesigned or crashed runs of my own, kept as logs:
- `t2_casimirs_inverse.MISDESIGNED_v1`: perturbation as large as the law itself, quadrature across the law's kink.
- `t4_bridge.MISDESIGNED_v1`: bridge amplitude far too large; singular Newton step.
- `t5_rigidity_twist.MISDESIGNED_v1`: evaluated at the centre where quantities vanish to O(r⁴); grid missed small orbits; integration limit too short for k = 3.45.
- `t6_rigidity_exponent_shear.MISDESIGNED_v2`: my potential energy had a spurious 1/(4π).
- `t6…HARNESS_CRASH_v1`, `t7…HARNESS_CRASH_v1`, `t8…HARNESS_CRASH_v1`: array-shape, formatting and event-detection bugs in my harness.

Not tested numerically: the sign 𝔰_l > 0 of the stellar response in `feedback` Proposition 13 (analytic check only); any time-dependent Vlasov–Poisson simulation.

## 8. Integrity and reproduction

- Start and close: `W/integrity_start.log`, `W/integrity_end.log`. Five pinned digests match; all entries of each `verify/SHA256SUMS`, `verify/inputs.sha256` and `PACKAGE.sha256` OK.
- Copies: `casimirs`, `stability`, `periodic_revision`, `periodic` (needed by `inputs.sha256`), `current_rigidity`, `feedback` copied into `W/copy/` with `cp -RL`; zero symlinks, zero hard links; byte-identical to source; hashes verified (`W/copy_hashes.log`); `u+w` granted on `W/copy/` only.
- Each `reproduce.sh` writes only to `$base/../work/<name>`, which is `W/copy/work/<name>`, and calls the absolute interpreter path.
- Results (`W/repro/*.log`): all five **PASS, exit 0**, with byte-exact tool logs, warning-free builds and matching PDF text. Page counts 14, 5, 14, 20, 23. pdfTeX 1.40.29 (TeX Live 2026), pdftotext 26.02.0. No diffs.
- Observation: files under `recurrence/winding/` (a directory absent at my first listing) were created or modified during the audit by some other process.

## 9. Exact list of unchecked or partially checked material

- `periodic_revision` outside l.485–589: read once in full; Lemma 1's lift formula, the 4π constant and the unit conventions spot-checked; the reserve, fibre and frame-minimisation arguments (§§4–7) not re-derived.
- `casimirs` §5.4 norm estimates (l.637–668): read, not re-derived.
- `current_rigidity` Lemma 2 chart regularity (l.339–431), Lemma 4 (l.531–652), Lemma 5 (l.677–718): scaling-level only.
- `current_rigidity` Corollary 12, l.1930–1954: accepted on a terse argument.
- `feedback` Lemmas 7, 8, 9, 10 and the shortened frequency argument in Theorem 15: scale arithmetic only. Theorems 1–2, Corollary 3, Lemmas 11–12: algebra and clocks verified, convergence arguments read but not re-derived.
- Sánchez–Soler: not accessed.
- Authors' `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md`, `verify/*.py`: deliberately not read.
