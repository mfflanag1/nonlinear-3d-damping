# REVIEW_C1_INTEGRABILITY: strict blind hostile cross-model audit

| | |
|---|---|
| Target package | `recurrence/c1_periodic_integrability_obstruction/` (treated as read-only) |
| Manuscript | *Resonant return maps for periodic shells*, `paper/main.tex`: 892 lines, 93 098 bytes, SHA-256 `9b1090cf…6deac1`, 26 pages |
| Author (per audit brief) | GPT-6.3-Astra max (`milestone.json` lists the producer as "Codex") |
| Auditor | Claude Opus 5.5 (`claude-opus-5-5`), cross-model, hostile-referee stance |
| Audit directory (sole write location) | `recurrence/independent_audit_c1_integrability_20261218/` |
| Date | 2026-12-18, all times UTC |

## 0. Verdict

**ACCEPT as a correct, explicitly conditional partial result, with minor editorial revisions only.**

| F | SG | LRG | FS | ES | OBS (not defects) |
|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 4 | 7 |

- **Every result checked blind.** I checked all 12 numbered results blind, from `paper/main.tex` alone, before opening any other package file. These are Theorems 1–3, Corollaries 4–5, Lemmas 6, 7, 9, 10 and 11, and Propositions 8 and 12. I also checked the suspension tests (3.1)–(3.2), the periodic area change (6.4), the closing argument of §9 and Appendix A. No step fails. Every sign, constant and exponent I re-derived closes.
- **The scope is honest.**
  - Every result is conditional:
    - Theorem 1 assumes an amplitude floor.
    - Theorem 2 assumes two deliberately placed transitions and the confinement (1.4); part (iii) also assumes the band-edge slope condition (1.5).
    - Corollary 5 assumes a transverse-width bound.
    - Proposition 12 uses a prescribed source, not a self-consistent one.
  - The paper, STATUS.md and HANDOFF.md all say plainly that the universal bare C¹ dichotomy remains open, and that no exact nonstationary C¹-small shell is constructed.
- **Unblinding changed no blind finding.** It added one scope slip (ES-4, from STATUS.md and milestone.json) and three observations (OBS-5 to OBS-7, from package files).
- **The package replays cleanly.**
  - 15/15 inventory hashes match, both before and after the suite.
  - 7/7 diagnostics pass.
  - 22/22 altered controls are rejected, each with its exact expected message.
  - Three pdfLaTeX passes give 0 warning-pattern hits and a byte-identical 26-page PDF.
  - My blind rebuild had already matched the packaged PDF's SHA-256 before I unblinded.
- **The target was not mutated.** Start and end SHA-256 hashes agree for all 16 target files. Type, mode, size and mtime agree for all 19 tree entries. No target file is newer than the start pin.

**What this verdict does not certify.**
- This is referee-level verification, not a formal proof check.
- For the standard theorems the paper quotes, I checked the statements and hypotheses but did not re-prove them. These are Birkhoff's invariant-curve theorem in its invariant-annulus boundary form, Jentzsch positivity, one-dimensional Sard, coarea/Fubini, Landau–Kolmogorov interpolation and Fejér summation.
- The heavily compressed proofs (the Theorem 1 extraction, Lemma 10 and Appendix A) were checked exponent by exponent and sign by sign, without writing out every constant.
- All numerics, mine and the package's, are consistency checks on identities, constants, signs and exponent bookkeeping. They are not proofs, and the paper does not use them as proofs.
- I did not audit the companion manuscript [D]. The only step taken from it without proof is a routine static C^k bound (ES-3).

## 1. Finding-code rubric

| Code | Name | Definition applied in this audit |
|---|---|---|
| **F** | Fatal | A stated result is false, or its proof fails in a way that cannot be repaired without changing the claim. |
| **SG** | Substantial Gap | A step is missing or invalid, and repairing it needs a genuinely new argument or a materially stronger hypothesis. |
| **LRG** | Local/Repairable Gap | A step is missing or invalid, and standard tools repair it without changing any statement. |
| **FS** | Formula Slip | A wrong constant, sign, exponent or index in a formula that does not change any stated result. |
| **ES** | Editorial/Scope Slip | A defect in notation, wording, metadata, citation or scope description that affects no mathematical content. |
| OBS | Observation | An auditor remark. Not a defect; no action required. |

## 2. Result-by-result verdict table

The "Brief" column refers to focus items (a)–(f) of the audit brief. Line numbers refer to `paper/main.tex`. Equation numbers follow the compiled PDF.

| # | Result | Lines | Brief | What was checked (blind unless stated) | Independent evidence | Verdict |
|---|---|---|---|---|---|---|
| 1 | **Theorem 1** (two regions at the same resonance) | 85–97; proof 126–209, 291–345 | (c) | The floor a_F ≥ e^{−B₀/ε} gives O(1/ε) dyadic scales and a bounded-order extraction z/N → Z; (2.5) c·a_F²/ε ≤ N; (2.8) exponents N^{4/5} and N^{2/5}. The return coefficient 2πq·i·mξ·A_m(Z_n) survives exactly when mξ = n, which gives part (a). (2.4): at fixed y the fold of ψ ↦ R at the turns is resolved by ∂_L r_± = ∓L/e ≠ 0, a submersion in (L,ψ). Part (b): octave integration by parts. Mesh and worst-angle losses are O_J(ε) because a_F = o(h). Short levels are deleted at cost O(c₂), leaving a count ≥ c/ε. The rotation window [l/2, 3l] forces denominators ≥ c/l. | chk_kepler_geometry, chk_exponents | **Sound**, given Appendix A and the stated floor. ES-4 concerns STATUS.md, not the paper. |
| 2 | **Theorem 2(i)** | 111–124; §§4–5 | (d) | The two-transition family has both populations in the mass fixed point, via a contraction on a C^{1,1} ball. The exact linear mode: a positive kernel gives a simple top eigenvalue, and \|sin jψ\| < j·sin ψ gives ‖D_j‖ < λ. The (4.7) gap is uniform. The quadratic field violates the (5.3) trace at (m,n) = (1,2), via Proposition 8. | chk_layer_trace; package coupling.py, layer.py | **Sound** |
| 3 | **Theorem 2(ii)** | 111–124; §6 | (e) | The contradiction under alternative (A) of (6.1) gives δ·log(1/N) ≥ c₀, so N ≤ e^{−c₀/δ}. Then (2.5) at fixed w gives a_F ≤ C_w√N ≤ exp(−c_w/δ). No differentiable branch is used. The non-uniformity in w is stated (L123). | chk_exponents | **Sound** |
| 4 | **Theorem 2(iii)** | 111–124; §§7–9 | (e) | Local stationarity at all amplitudes under (1.4) and (1.5). The reflected difference is ≤ C·min(δ, x + μ(2x) + μ(CB^{1/4}) + N^ν + N), and μ(CB^{1/4})·log(1/B) → 0 for a Dini modulus μ. | chk_exponents (Dini vs non-Dini controls) | **Sound** |
| 5 | **Theorem 3** (localization to loss of strict slope) | 218–247 | (a) | Holds at all amplitudes, with 𝔭 = 1 + ε·log(1/N). Cutoffs at \|m\| > K𝔭, m < 0 and n > C₀m; circular edge d_* < c₁/𝔭. Fixed-a shooting: the inner turn is fixed and the outer turn varies, each trial conserving its own L, so no fixed-L twist is needed near circular orbits. Any IVT root obeys the bracket. Because the turns move monotonically, the energy segment lies in a max-norm box that avoids 𝒞; equal S at both ends then forces equal E, so the work vanishes. Bounds: \|A_m(v_n)\| ≲ 𝔭³N^{1/5}; regular-center cost 𝔭⁹N^{2/5}; N^{4/5}𝔭³ = o(√N). | chk_exponents | **Sound** (ES-1) |
| 6 | **Corollary 4** | 249–260 | (a) | ρ = C·N^{4/5}𝔭³ = o(h). [H_h]_+ ≤ ∫_h^1 min(2Cε, μ(s)) ds/s + Cε → 0 by dominated convergence. The one-sided Dini test is needed only near 𝒞. The version integrated in a follows by Fubini and [∫f]_+ ≤ ∫[f]_+. | chk_exponents (non-Dini control stays at 1.693) | **Sound** |
| 7 | **Corollary 5** | 262–286 | (b) | The regular set is contained in {B ≠ 0}. The square-meets-𝒞 segment argument gives a reflected integral ≤ Cε(1 + ∫_{√N}^1 w_ξ(s) ds/s), hence (2.12) ≥ c/ε, with zero derivative modulus. The polynomial width (2.13) gives O(1 + \|log ε\|) ≪ c/ε. In the floor case this forces w_ξ(e^{−c₂/ε}) ≥ c₃. The bound O(𝔭⁹N^{2/5}) enters only through Theorem 3. | chk_exponents (ε·∫ falls to 3.4e-4; saturated control 3.00; Hölder graph width with a discontinuous-graph control) | **Sound** |
| 8 | **Lemma 6** (uniform spread in angle) | 292–305 | (c) | The dyadic rational mesh K ~ 1/h with y' = j/K and j odd hits the full mesh, since gcd(j,K) = 1. The costs are O(εh) via (2.4), plus O(ε/K) and O(εN). | by hand | **Sound** |
| 9 | **Lemma 7** (separating values) | 307–328 | (c) | Cut-off Hamiltonian with a fixed lift; area coordinate dJ = dE/y with twist y·y_E ≠ 0; invariant open annulus U. Birkhoff's boundary form makes the frontier a Lipschitz graph. Almost every level is regular by one-dimensional Sard on vertical lines plus Fubini/coarea, which avoids the false two-dimensional C¹ Sard. The finite-measure regular-arc argument, equal least periods, and ordered lifts give countably many rational graphs and strictly ordered rotation numbers. | by hand (standard theorems; hypotheses verified) | **Sound** |
| 10 | **§3.1 suspension tests** (3.1)–(3.2) | 346–365 | (c) | R(t,φ) is periodic. The resonant coefficient satisfies i(kν − j)[w] = 0 with index shift j − n. Fejér means are needed because only continuity of ∂_tV_z is available. (3.2) follows by differentiating the C¹ transport identity in L, with microcanonical normalization. | by hand | **Sound** |
| 11 | **Proposition 8** | 442–505 (statement 458) | (d) | The (5.1) second-order equation and the necessity of (5.2) hold, with (1 − 𝓑₂)⁻¹ applied before testing. The (5.4) constant is −(8π³/d²)κH_w with d = 3, and ∫(b'/s² − b/s³) ds = 2H_w − H_w = +H_w. In the rank-one limit the factor 1/(1 − ‖v₂‖²/‖v₁‖²) is positive. (5.6) holds: A₁ at y = 2 is negative. The F_EE term vanishes because (y∂_ψ − 2i)((R₁e)²/2) = p·e·R₁e. The field term is ≥ cκH_w → ∞ against an O(1) source, a contradiction on an open L-interval and hence in the sense of distributions. | chk_layer_trace (20/20), chk_algebra, chk_pair_constant (−16π³ to 3.4e-7); package coupling.py, layer.py | **Sound** (OBS-1) |
| 12 | **Lemma 9** (first frequency) | 508–550 (statement 526) | (e) | (y∂_ψ − i)⁻¹ is bounded on the tubes, since 1/y is not an integer for y > 1. S₁ = 0 off the tubes by (1.4). The log-squared kernel is square-integrable. z₁ − 𝓑₁⁰z₁ = O(δN) in C¹. | by hand | **Sound** |
| 13 | **§6.1 periodic area change** (6.4) | 552–582 | (e) | U is the time-1 flow of X_W. K' = E + Q + V_h∘U with Q = ∫₀¹ s·{V₁,W}∘U_s ds, which has positive weight s. DS' = {H,S'}, and {V₁,W} = O(N²) in C¹. (6.6): peak shift. (6.7): Σ_j (2 + j·h_*)·j^{−3/2} = O(1). | chk_hamiltonian_change (4.6e-14; weights 1−s, 1 and −s, and Q = 0, all rejected); chk_algebra | **Sound** |
| 14 | **Lemma 10** | 583–662 (statement 619; completed in §8) | (e) | Mass pullback: Π_h kills the terms linear in W, including the s = 0 flux, so only one derivative is used at the mass boundary. (7.2): the low tail is O(B√N·logs); the high tail is Cδ/K² = o(B) with K = ⌈1/N⌉. Core cost, J_* = B^{−1/32}, sup_L ≤ G^{2/3}; (7.5) gives √N·b_*. | chk_exponents | **Sound** (compressed; OBS-3) |
| 15 | **Lemma 11** (return test) | 663–726 | (e) | Returns are compared at the original angle. z^h is kept at the shifted radius; moving it would cost N·B^{2/5} > B^{6/5}. D W_p = −W_r avoids a third derivative of W. A path error q²B^{4/5} times the Lipschitz cost B^{2/5} gives q³B^{6/5} = o(B). Endpoint frequencies lie within B^{1/4} ≤ d_L(ξ), so the work vanishes. | chk_algebra (D W_p = −W_r exactly), chk_exponents | **Sound** (OBS-2) |
| 16 | **§9 closing the argument** | 727–773 | (e) | B ≍ N². Q₂/a² → Q₊ = ½{V_e,W₊} and (C_mass)₂/a² → M(X²F_w/2). The identities XF_w = −f₁ and D₂(X²F/2) + {Q₊,F} = e·∂_p f₁ restore (5.2)–(5.3). | chk_algebra 8/8 (Q₊ with factor 1 rejected); package normal.py | **Sound** |
| 17 | **Proposition 12** (prescribed source) | 774–823 (statement 777) | (f) | Explicit positive density, with b/τ and (A/λ − 1)/τ > 1.5; constant total mass; static star; nonstatic force. The scaled system is autonomous with dσ = dt/λ², unit Jacobian, and dt/r² = dσ/x². It carries a transported test population and a complete foliation. λ³ρ_tr(t, λx) is stationary while λ³ρ_ext is not (ratio 1.946). The paper states it is not a nonlinear solution (L823). Post-unblind: strict twist dω/dH ∈ [−3.13, −2.12]. | chk_prop12 14/14 (controls dσ = dt/λ, λ² and λ⁴ rejected); post-unblind chk_prop12_twist 5/5; package scale.py | **Sound** |
| 18 | **§11 limits** | 825–833 | — | The three stated restrictions match the hypotheses. No overclaim. | — | **Consistent** |
| 19 | **Appendix A** (signed estimate) | 834–885 | (a) | The sign change B·da = 16π³·L·F_y·dL holds at fixed y with y_E < 0, used away from the circle. (A.1) uses Young's inequality with kernel u^{−1/2}; (A.2) uses a shift of 3h/√j. The core term is εN(1 + log(2+j))/j². The three band bounds (frequency, angle, crossing) are each ≤ εN/j² for j ≤ h^{−1/8}. The per-n bound εN(1 + log(2+n))/(1+n) is square-summable, giving an O(εN) error even when ε\|log N\| is large. | chk_kepler_geometry (B da dy identity to 1.6e-9; flipped-y_E control rejected); chk_exponents | **Sound** (compressed; OBS-3) |

## 3. Findings

**ES-1. Theorem 3 does not name its norm** (L218–240, (2.10)).
- The statement measures dist(·, 𝒞) without saying which norm.
- The proof's box argument needs the max norm on the two-dimensional label chart: the turns move monotonically, so the energy segment lies in the coordinate box spanned by its end labels.
- The max norm is fixed only later, at L268, for Corollary 5. With the Euclidean norm the statement still holds after a √2 change of C.
- *Fix:* name the max norm in Theorem 3 or at the start of §2.3.

**ES-2. The PDF metadata title differs from the displayed title.**
- L11 has `pdftitle={Resonant return maps for periodic exterior shells}`, and pdfinfo reports this title.
- L46 displays "Resonant return maps for periodic shells".
- *Fix:* make the two identical.

**ES-3. The paper relies on unrefereed local manuscripts.**
- The bibliography (L886–889) lists only the local manuscripts [D], [P2] and [P3].
- Most of what is used from them is reproduced in the paper:
  - Appendix A supplies the argument of [D, §§2–3] (L836).
  - The localization from [D, Theorem 1 and Proposition 12] is reproduced from L155 on.
  - The localized-square argument of [D, §3] (L580) is the one carried out in Appendix A.
- One step is quoted without proof: ‖Y‖_{C^k} ≤ C_k(κ+η), "as in [D, Lemma 6]" (L393–396). This is a routine bootstrap: a smooth (E,L) profile composed with a C^k potential gives a C^k density, and the radial Poisson equation then gains two derivatives.
- *Fix:* add the two-line bootstrap, and label [D], [P2] and [P3] as unrefereed companion manuscripts with stable identifiers.

**ES-4. STATUS.md understates where Theorem 1's amplitude floor applies.**
- The Theorem 1 row of STATUS.md reads "For this band count, a_F ≥ e^{−B₀/ε} along a small sequence". The `scope_limits` field of `milestone.json` similarly reads "Quantitative band count requires an exponential force floor".
- In main.tex (L86) the floor is a hypothesis of the whole of Theorem 1, so part (a) also assumes it. Part (a) is the conclusion that slope zeros lie within C·N^{4/5} of the center.
- This is not a material overclaim, because Theorem 3 gives the all-amplitude analogue of part (a), with an extra factor 𝔭³. But a reader could take Theorem 1(a) to be floor-free.
- *Fix:* write "Theorem 1 (both parts) assumes a_F ≥ e^{−B₀/ε}; Theorem 3 is the all-amplitude analogue of (a)."

**Observations (not defects).**
- **OBS-1.** (4.1) (tracesign) is required "for L₀ sufficiently close to √ρ". A blind scan shows it holds for every L₀ ∈ [0.05, √ρ), so the hypothesis is stronger than needed. The same predicate fails for a wrong second orbit with semimajor axis 1.2.
- **OBS-2.** In Lemma 11, any IVT root automatically satisfies \|y₀ − ξ\| ≲ q·B^{4/5}, which is tighter than the stated bracket C·q²·B^{4/5}. The claimed cost q³B^{6/5} and the "power two" are therefore consistent.
- **OBS-3.** The Theorem 1 extraction, Lemma 10 and Appendix A are heavily compressed. Every exponent I re-derived closes, but a journal version should expand these proofs.
- **OBS-4.** `verify/powers.py` restates the chosen exponent fractions rather than deriving them, so it carries little independent evidential weight. The package itself says the diagnostics play no part in the proofs. The blind `chk_exponents.py` confirms the same fractions in the asymptotic regime.
- **OBS-5.** `verify/reproduce.sh` puts its `.replay.*` scratch directory, and TMPDIR, inside the package root, and removes them on exit. This is disclosed in AUDIT.md. It means a strictly read-only audit must replay on a copy, which is what I did.
- **OBS-6.** The target tree holds 16 regular files: the 15 inventoried in PACKAGE.sha256, plus the manifest itself, which `integrity.py` excludes by design. The "15 files" in the brief are that inventory. I pinned all 16.
- **OBS-7.** HANDOFF item 2 says the single transition 1 + cw < y < 1 + C√w first meets a new positive pair at n = m + 1, with m of order w^{−1/2}. main.tex does not state this. It follows directly from Δ = √w (checked: for C = 1 the minimal m is exactly w^{−1/2}), and HANDOFF offers it as a reentry remark, not as a result.

## 4. Independent check summary

### 4.1 Phase A (blind; frozen at 2026-12-18T22:00:12Z, before unblinding)

All scripts ran serially (one BLAS/OpenMP thread) under nice 10, without bytecode. Outputs are in `blind/outputs/`.

| Script | Tests | PASS lines | Negative controls (all rejected as required) |
|---|---|:-:|---|
| `chk_kepler_geometry.py` | Divided-difference identities; angular speed; W closed form (1.1e-16); B·da·dy = 16π³·L·F_y·dL·dy (1.6e-9); opposite turn-radius L-derivatives; (2.1) (8.6e-15); (p·v)_m = i·m·y·A_m (7.6e-15); Jacobian 1/y | 16 | 3: flipped y_E sign, constant 8π³, cosine kernel |
| `chk_pair_constant.py` | (2.2) constant −16π³: physical-space mass pairing 0.2245811 vs action-angle 0.2245810 (3.4e-7) | 3 | 2: +16π³, 8π³ |
| `chk_layer_trace.py` | J_w − ½log(1/w) constant (−0.7988); H_w·w² → 0.22–0.23; ∫b'/s² = 2H_w and ∫(b'/s² − b/s³) = H_w (1e-12); d = 3; (4.1) ψ₁ = 0.434; simplicity; ‖D₂‖/λ = 0.386; A₁(y=2; u₀) ∈ [−0.043, −0.026] < 0 | 20 | 3: 3H_w combination, wrong second orbit, flipped integration-by-parts sign |
| `chk_algebra.py` | Exact rationals at 80 digits: (y∂_ψ − 2i)((R₁e)²/2) = p·e·R₁e; D W_p = −W_r; D_{n+1}XA = X·D_nA + {A,V}; XF = −F'·{W,E}; D₂(X²F/2) + {Q₊,F} = {XF,V}; the weight-s identity | 8 | 2: Q₊ with factor 1, weight 1 − s |
| `chk_hamiltonian_change.py` | Flow conjugacy with Q of weight s: residual 4.6e-14 | 5 | 4: weights 1 − s, 1 and −s, and Q = 0 (mismatch 2.8e-2 to 7.8e-1) |
| `chk_prop12.py` | Potential; enclosed mass A/λ + br³; density 3b/4π; positivity; scaled equations; unit Jacobian; I conserved (2.3e-12); λ³ρ_tr stationary (4.8e-16); λ³ρ_ext nonconstant (ratio 1.946) | 14 | 2 lines covering 3 variants: dσ = dt/λ; λ² and λ⁴ scalings |
| `chk_exponents.py` | Theorem 3 decay of N^{4/5}𝔭³/√N and 𝔭⁹N^{2/5}; (6.7) sums; o(B) items of Lemmas 10–11 and (7.2); Appendix A band bounds; (2.8) sharp ratios 0.7954 and 0.5409; Corollary 5 width integral; Hölder graph width; Dini completion; Corollary 4 dominated convergence | 16 | 5: exponent-1 interpolation, saturated width, discontinuous graph, non-Dini μ(B^{1/4})·\|log B\| → 4, Corollary 4 non-Dini 1.693 |
| **Total** | | **82 PASS, 0 FAIL** | **21 lines covering 22 altered variants, all rejected** |

**Blind build.**
- I ran three pdfLaTeX passes on a byte-identical copy of main.tex. All three exited 0 and produced 26 pages.
- There are 0 real warnings. The only case-insensitive "warning" string in main.log is the infwarerr package banner, and the package's own case-sensitive pattern finds 0 hits.
- The built PDF's SHA-256 is `749ec521…0d7e`, equal to the start hash of the packaged main.pdf. I compared by hash only and did not open the packaged PDF in Phase A.

**Fixes to my own test harness.** All were made before the freeze, and none concerns the paper:
- An ad hoc threshold was replaced by an exact closed form.
- A strict ratio test was replaced by a two-sided convergence test for H_w ~ w⁻².
- An mpmath/lambdify double-precision leak was replaced by exact rational arithmetic.
- The width integral was moved to a logarithmic variable to avoid underflow.
- Asymptotic checks were moved into the asymptotic regime.
- One control threshold was changed from > 10 to > 9.

**Post-unblind supplement** (Phase B, labelled as such and not part of the frozen evidence).
- `unblind/supplement/chk_prop12_twist.py` scored 5/5. It closes the one focus-(f) item I had not scripted blind: the complete twist foliation of Proposition 12.
- The Kepler calibration matches to 5.4e-12.
- dω/dH lies in [−3.13, −2.12] at τ = 0.003, and in [−2.25, −1.27] at τ = 0.03.
- The harmonic-oscillator control, whose radial frequency is exactly 2, fails the twist predicate as required.

### 4.2 Phase B: package replay (on a snapshot copy)

**Setup.**
- Environment: Python 3.10.14, NumPy 2.2.6, pdfTeX 1.40.29 (TeX Live 2026), identical to the environment stated in AUDIT.md.
- I read `reproduce.sh` and `integrity.py` in full before running anything. They make no network access, no git call and no sibling read. The only write is the `.replay.*` scratch directory in the package root, which is removed on exit.
- I created a snapshot copy, `unblind/replay/pkg/`, byte-identical to the start manifest. I then ran `PYTHON=python3 nice -n 10 sh pkg/verify/reproduce.sh` with one thread. It exited 0 in 3.0 s.

**Results.**

| Check | Required | Observed |
|---|---|---|
| PACKAGE.sha256 inventory | 15/15 | 15/15 PASS before the suite and 15/15 PASS after it |
| Diagnostics | 7/7 | 7/7 PASS. return.py errors 9.70e-5, 2.43e-5, 6.41e-6 (∝ h); coupling.py gap 0.6176, coupled trace −0.01787; layer.py relative errors 5.4e-5 down to 8.1e-8; normal.py identity holds including m = 0; powers.py margins 1/5, 1/2, 3/10; width.py 0.4031 (aligned) and 0.0264 (transverse); scale.py spread 5.95e-3 > τ |
| Negative controls | 22/22 rejected, each with its exact `ValueError` text | 22/22: `--short`, `--flip`, `--unshifted`, `--eccentric`, `--uncoupled`, `--replace-trace`, `--no-edge`, `--reverse`, `--degree`, `--double`, `--no-mass`, `--move-early`, `--short-cutoff`, `--oversum`, `--short-log`, `--wide-ball`, `--slant`, `--horizontal`, `--cancel`, `--no-floor`, `--no-accel`, `--impose` |
| Typesetting | 3 passes; 0 hits for `^!`, Warning, pdfTeX warning, Overfull, Underfull, Missing character, undefined reference | 0 hits |
| Byte-identical PDF | `cmp` | Identical. A separate rebuild with logs retained (`unblind/rebuild/`) also gives 26 pages, SHA-256 `749ec521…0d7e`, 0 hits, and no `??` in the extracted text |
| Snapshot after replay | unchanged | 16/16 files unchanged; 0 `.replay.*` directories left |
| milestone.json evidence | 6/6 | 6/6 SHA-256 match; review status "pending"; no registry action |
| HANDOFF predecessor pointer | `4701d606…07cd` | Matches (hash read only) |

### 4.3 Cross-validation of package diagnostics against blind checks

| Package diagnostic | Blind counterpart | Agreement |
|---|---|---|
| `return.py`: energy change after angle shooting equals signed work | Return-work coefficient 2πq·i·mξ·A_m derived by hand in Phase A (no numerical twin) | Consistent |
| `coupling.py`: gap 0.6176, coupled trace −0.0179 < 0 | `chk_layer_trace`: gap 0.614 at a different L₀; A₁(y=2) < 0 | Consistent |
| `layer.py`: 18·main/H → 1, that is 1/(2d²) with d = 3 | (5.4) constant −8π³/d² derived by hand; ∫(b'/s² − b/s³) = H_w | Consistent |
| `normal.py`: Lie and mass identity on a rotor | `chk_algebra`: D₂(X²F/2) + {Q₊,F} = {XF,V}, exact | Consistent |
| `powers.py`: 1/5, 1/2, 3/10; K = 1/N; J_* = B^{−1/32}; 4/5 > 1/2 | `chk_exponents` (asymptotic numerics) | Consistent (OBS-4) |
| `width.py`: aligned 0.403 → 0.4, transverse 0.026 | `chk_exponents` width integral and saturated control | Consistent |
| `scale.py`: positivity, scaled equations, density mismatch | `chk_prop12` 14/14 | Consistent |

## 5. Scope alignment: main.tex, STATUS.md, HANDOFF.md, AUDIT.md, milestone.json

| Claim | main.tex | STATUS.md | HANDOFF.md | AUDIT.md / milestone.json | Aligned |
|---|---|---|---|---|---|
| Partial result; bare C¹ dichotomy open; no exact nonstationary C¹-small shell | L833 "neither … follows" | Header | "Three places to resume" | milestone summary and scope_limits | ✓ |
| Theorem 3 and Corollary 4 at all amplitudes; signed estimate proved in Appendix A | L74, L218, L836 | Row 1 | Item 1: (2.10), N^{4/5}𝔭³ < √N | Rows for L126–290 | ✓ |
| Corollary 5: width hypothesis is additional; ∫_{√N}^1 w_ξ ds/s ≳ 1/ε | L262–286 | Row 2 | Item 1 | "not established for all solutions" | ✓ |
| Theorem 1 amplitude floor | L86, applies to the whole theorem | "For this band count" | — | "Quantitative band count requires an exponential force floor" | **ES-4** |
| Theorem 2(i) and Proposition 8: two transitions, (m,n) = (1,2) | L111–124, L458 | Row 4 | Details: (5.5), 2H_w − H_w | L442–507 | ✓ |
| Theorem 2(ii)–(iii): exp(−c_w/δ); (1.5); no branch; non-uniform in w | L115–124 | Row 5 | Item 3: B = b_* + N² (L522), δ (L115), loss δ·log(1/B) (L830) | L508–773 | ✓ |
| Proposition 12: prescribed source, λ³ mismatch, not a solution | L777–823 | Row 6 | Details | L774–834 | ✓ |
| Diagnostics outside the proofs; 7 diagnostics, 22 controls | — | "Verification" | "Local package" | Diagnostics table and reproduce.sh | ✓ (replayed) |
| AUDIT.md line ranges | Section boundaries at L53, 126, 210, 291, 368, 442, 508, 583, 663, 774, 835 | — | — | All 11 ranges start on a section boundary | ✓ |
| Evidence hashes | — | — | Predecessor SHA-256 verified | milestone 6/6 | ✓ |

## 6. UTC timeline (blind → freeze → unblind → replay → end hashes)

Copied from `TIMELINE_UTC.md`. The blind phase opened only `paper/main.tex`; the PDF was compared by hash only.

- 2026-12-18T19:39:33Z  session start; confirmed audit dir did not exist
- 2026-12-18T19:39:46Z  START hashes pinned (16 regular files incl. PACKAGE.sha256; 3 dirs) -> hashes/target_START_*.txt
- 2026-12-18T19:39:52Z  Phase A (BLIND) begins: reading paper/main.tex only
- 2026-12-18T22:00:12Z  BLIND FREEZE: 23 blind files hashed (hashes/BLIND_FREEZE.sha256, meta 1c726eec21f4484e...); blind/ set read-only. No non-main.tex target file opened up to here.
- 2026-12-18T22:00:17Z  Phase B (UNBLIND) begins: opening STATUS.md, HANDOFF.md, verify/AUDIT.md, verify/*.py, verify/reproduce.sh, milestone.json, PACKAGE.sha256
- 2026-12-18T22:01:22Z  snapshot copy created at unblind/replay/pkg (byte-identical to START manifest)
- 2026-12-18T22:01:27Z  replay start: sh pkg/verify/reproduce.sh (PYTHON=miniforge python3, nice 10, 1 thread)
- 2026-12-18T22:01:30Z  replay end: exit=0
- 2026-12-18T22:02:27Z  note: one stray read-only 'cd' into target/paper during rebuild command (no write; covered by END hash check)
- 2026-12-18T22:04:28Z  END hashes pinned: content 16/16 identical, tree metadata identical (hashes/target_END_*.txt)
- 2026-12-18T22:12:54Z  POST-UNBLIND supplement unblind/supplement/chk_prop12_twist.py: 5/5 PASS (Prop 12 strict twist d omega/dH in [-3.13,-2.12] at tau=0.003; harmonic-oscillator neg. control rejected)
- 2026-12-18T22:14:52Z  FINAL re-verification: target content identical to START (16 files), tree metadata identical (19 entries), 0 target files newer than START; blind freeze 23/23 OK; scratch empty (0 files)

## 7. Start and end hashes: zero mutation of the target

Pins: START 2026-12-18T19:39:46Z (before Phase A); END 2026-12-18T22:04:28Z (after the replay); FINAL 2026-12-18T22:14:52Z (at the finish, after this report was drafted).

| # | File (relative to `recurrence/`) | Bytes | START SHA-256 | FINAL SHA-256 | END = START | FINAL = START |
|---|---|--:|---|---|:-:|:-:|
| 1 | `c1_periodic_integrability_obstruction/HANDOFF.md` | 4155 | `740c447df8c711b442db3c40563609771ccb6674f2c0169acfb1a8e330b61a05` | `740c447df8c711b442db3c40563609771ccb6674f2c0169acfb1a8e330b61a05` | ✓ | ✓ |
| 2 | `c1_periodic_integrability_obstruction/PACKAGE.sha256` | 1230 | `73d1b6580ce6ee8d59f725b6a91c5c1d8c189407976a525906d5df364e82c523` | `73d1b6580ce6ee8d59f725b6a91c5c1d8c189407976a525906d5df364e82c523` | ✓ | ✓ |
| 3 | `c1_periodic_integrability_obstruction/STATUS.md` | 4237 | `49da3c770f10183e4d46e978584eaf5052a757e806f906bcdbdb00b0b96c74a3` | `49da3c770f10183e4d46e978584eaf5052a757e806f906bcdbdb00b0b96c74a3` | ✓ | ✓ |
| 4 | `c1_periodic_integrability_obstruction/milestone.json` | 5193 | `d6c49b59a4b4f5e62773b6fa0f4e4c623eaf0b736932776ba2d6aeb9d077b1b7` | `d6c49b59a4b4f5e62773b6fa0f4e4c623eaf0b736932776ba2d6aeb9d077b1b7` | ✓ | ✓ |
| 5 | `c1_periodic_integrability_obstruction/paper/main.pdf` | 485342 | `749ec521348aa49c95cb66e79e4f81e7648b49c887b66746a668f5f341480d7e` | `749ec521348aa49c95cb66e79e4f81e7648b49c887b66746a668f5f341480d7e` | ✓ | ✓ |
| 6 | `c1_periodic_integrability_obstruction/paper/main.tex` | 93098 | `9b1090cfb7b259bf8544b918cb4c181caf2fd661bfa28f982fb77d8f556deac1` | `9b1090cfb7b259bf8544b918cb4c181caf2fd661bfa28f982fb77d8f556deac1` | ✓ | ✓ |
| 7 | `c1_periodic_integrability_obstruction/verify/AUDIT.md` | 8266 | `18f3d830f788d14edf40cec68c6a07d72061bfb4e8e71267a0847c01ea49e45e` | `18f3d830f788d14edf40cec68c6a07d72061bfb4e8e71267a0847c01ea49e45e` | ✓ | ✓ |
| 8 | `c1_periodic_integrability_obstruction/verify/coupling.py` | 1328 | `3f68f19ccab71a2e0ef65f77b40dc574486227819c93b5e85fc12faa03678966` | `3f68f19ccab71a2e0ef65f77b40dc574486227819c93b5e85fc12faa03678966` | ✓ | ✓ |
| 9 | `c1_periodic_integrability_obstruction/verify/integrity.py` | 779 | `b3e6d0998a55c5d22a17e42995cfa6ba7848a51fcd26d5d446717a3b9279b97b` | `b3e6d0998a55c5d22a17e42995cfa6ba7848a51fcd26d5d446717a3b9279b97b` | ✓ | ✓ |
| 10 | `c1_periodic_integrability_obstruction/verify/layer.py` | 897 | `3daa922c8b14502efb691159ff3beeaf6b1f077db77686b5d9ce2788b7f6ced3` | `3daa922c8b14502efb691159ff3beeaf6b1f077db77686b5d9ce2788b7f6ced3` | ✓ | ✓ |
| 11 | `c1_periodic_integrability_obstruction/verify/normal.py` | 1143 | `0420223f9ddb0e53ea081b129b61e076942f60f94dce6fbc867f9392cf476448` | `0420223f9ddb0e53ea081b129b61e076942f60f94dce6fbc867f9392cf476448` | ✓ | ✓ |
| 12 | `c1_periodic_integrability_obstruction/verify/powers.py` | 990 | `22a5cfe3e1494bbb8d69adc1273ef23d44cb4af426b10665ef32adafc3c41365` | `22a5cfe3e1494bbb8d69adc1273ef23d44cb4af426b10665ef32adafc3c41365` | ✓ | ✓ |
| 13 | `c1_periodic_integrability_obstruction/verify/reproduce.sh` | 3032 | `17ae94f9915da7f6b3f4ffe93901d6f3764ffb3d260a26a105bc05e44e703bf5` | `17ae94f9915da7f6b3f4ffe93901d6f3764ffb3d260a26a105bc05e44e703bf5` | ✓ | ✓ |
| 14 | `c1_periodic_integrability_obstruction/verify/return.py` | 1826 | `7caa045388ee736c1b8210257a07d4cd480b45581ed6c9e5a176e742e71d2a46` | `7caa045388ee736c1b8210257a07d4cd480b45581ed6c9e5a176e742e71d2a46` | ✓ | ✓ |
| 15 | `c1_periodic_integrability_obstruction/verify/scale.py` | 941 | `a53b1e3829ef5fca77b641a0f6d27042e40899e4a0b25764da12b86b9043d859` | `a53b1e3829ef5fca77b641a0f6d27042e40899e4a0b25764da12b86b9043d859` | ✓ | ✓ |
| 16 | `c1_periodic_integrability_obstruction/verify/width.py` | 1091 | `bd5879e344df0c185a480df9089701f844249985b68788b7773868c68d67e985` | `bd5879e344df0c185a480df9089701f844249985b68788b7773868c68d67e985` | ✓ | ✓ |

**Content: 16/16 END = START and 16/16 FINAL = START.**

| Manifest | START | END | FINAL |
|---|---|---|---|
| Content manifest (16 × `sha256  path`) | `be9879ea72bd223056f8e140a19d6e6f698d5ee4c02668abec4d48b1c47fa249` | `be9879ea72bd223056f8e140a19d6e6f698d5ee4c02668abec4d48b1c47fa249` | `be9879ea72bd223056f8e140a19d6e6f698d5ee4c02668abec4d48b1c47fa249` |
| Tree manifest (19 entries × type\|mode\|size\|mtime\|path, 3 directories) | `666958ab66f15cfec8fe424deb9a5d1d6abfb0d9316e969ccf4419b07179a464` | `666958ab66f15cfec8fe424deb9a5d1d6abfb0d9316e969ccf4419b07179a464` | `666958ab66f15cfec8fe424deb9a5d1d6abfb0d9316e969ccf4419b07179a464` |

**Blind freeze:** `hashes/BLIND_FREEZE.sha256` has SHA-256 `1c726eec21f4484e3c6c7bb2d092054978490947acdd240cc9132b57a6a4fc36`. It covers 23 blind artifacts frozen at 22:00:12Z, before unblinding, and set read-only. At the FINAL pin all 23 were re-verified with `shasum -c`, so no blind note, script, output or build file changed after unblinding.

**Conclusion: zero mutation.** The bytes of all 16 target files, and the type, mode, size and mtime of all 19 tree entries, are identical at START, END and FINAL. No target file is newer than the START pin.

## 8. Hygiene attestation

- **Git.** I issued no git command. The session context included a git-status snapshot that the client generated automatically; it was not a command run in this audit.
- **Writes.** Every file I wrote is under `independent_audit_c1_integrability_20261218/`.
  - TMPDIR, the caches and TEXMFVAR/TEXMFCACHE were redirected to `scratch/`, which is empty at the finish.
  - Nothing was written to /tmp.
  - No registry, memory or shared file was touched.
  - The Claude Code client keeps its own session transcript under the user's `~/.claude`, outside the audit's control.
- **The target.** The target was never the working directory of a write. One read-only `cd` into the target's `paper/` directory occurred inside a rebuild command. Nothing was written there, and the end tree metadata confirms this.
- **The replay.** The replay ran on a byte-identical snapshot inside the audit directory. Its `.replay.*` scratch directory and PDF output stayed there.
- **CPU use.** All computation was serial: OMP, OPENBLAS, MKL, VECLIB, NUMEXPR and FLINT thread counts were set to 1, under nice 10. The whole replay used about 3 s of CPU.
- **Concurrent activity.** 404 files under `recurrence/`, outside this audit directory, have modification times after the start pin. They belong to other packages and to other independent audits. This audit wrote none of them, and the target has none.
