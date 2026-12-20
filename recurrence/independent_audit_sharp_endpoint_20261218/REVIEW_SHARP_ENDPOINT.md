# Independent hostile-referee audit: `alltime_rigidity_sharp_endpoint`

**Target.** *Transport, shear and half-line rigidity in spherical Vlasov–Poisson flow* (22 pp.), producer Codex GPT-6.3-Astra, package `recurrence/alltime_rigidity_sharp_endpoint/`.
**Auditor.** Claude Opus 5.5 (`claude-opus-5-5`), cross-model, blind protocol. **Date.** 18 December 2026.
**Scope.** Every stated result of the paper: Thm 1, Lemmas 2–6, Cors 7–8, Prop 9, Thms 10–11, Prop 12, Lemma 13, Cor 14, Prop 15, and the closing check. Seams to RE (`radial_embedded_exclusion`) and AS (`alltime_shell_rigidity`). Local replay.

## 1. Verdict

| Class | Count | Items |
|---|---|---|
| **F** Fatal | **0** | none |
| **SG** Substantial gap | **0** | none |
| **LRG** Locally repairable gap | **1** | LRG-1 (Lemma 2, circle regularity of the period) |
| **FS** Formula/sign slip | **0** | none. Every displayed formula I re-derived is correct, including signs, constants, the resultant and the Abel coefficient. |
| **ES** Exposition/scope | **5** | ES-1 … ES-5 |

**Bottom line.**
- **No fatal error and no substantial gap.** The shell theorem (Thm 1, β > β_c = (√3−1)/2) holds once one sentence in Lemma 2's proof is repaired. The repair is given below.
- **The endpoint step is sound.** The two-sign resolvent recovers the endpoint data (Lemma 6, (5.4)) with no hidden logarithmic or circular-orbit leak. The exponent algebra giving β_c is exact.
- **The connected-star results are sound** as stated (Thms 10–11, Prop 12, Lemma 13, Cor 14, Prop 15). Their conventions and quoted bounds match RE and AS exactly (Stage 2 seam check, §4).
- **Residual risk is in scope, not in the target's logic.**
  - Prop 12 and Thm 11(i) for k−1 > β import AS §§3, 6 and Prop 7, an earlier unreviewed draft. The target quotes those bounds correctly and discloses the dependence.
  - At k = 3/2 and 2, the moving-cutoff conclusion needs Λ = ∅. Thm 10 shows this is exactly RE Thm 1.1, which is computer-assisted. The target correctly treats it as a premise, not a result.
- **Reproducibility is confirmed.**
  - Replay passed: manifest 15/15, all 4 diagnostic logs identical, clean TeX.
  - The PDF is byte-identical both under `reproduce.sh` and under an independent rebuild.
  - The target's hashes were unchanged from start to end of the audit.

## 2. Protocol record (timeline: `scratch/blind_timeline_se.log`)

| Stage | UTC | Record |
|---|---|---|
| 0. Start pin | 15:20:54 | `PACKAGE.sha256` 8710973b…f80b, `paper/main.tex` c701956a…7b04, `paper/main.pdf` ecdfc7b2…384b |
| 1. Blind read | →16:28:12 | Only `paper/main.tex` (753 lines) was read. STATUS, HANDOFF, verify/* and milestone stayed unopened. |
| 2. Blind scripts | 16:28→17:04 | `scratch/scripts/s01–s09` (SymPy 1.14.0, SciPy 1.15.3, NumPy 2.2.6, mpmath 1.3.0). All single-threaded, run with `python3 -I`. All PASS. |
| 3. **Blind freeze** | 17:04:08 | `scratch/BLIND_NOTES.md` ab1ae4a1…848a, 9 scripts and 9 outputs hashed. Freeze manifest-of-hashes **e9f24983dc8ef3ea2dfca16a5e4c7274a12758f747b2f26398b4edd368f9f150**; per-file list in `scratch/blind_freeze.sha256`. |
| 4. Seam check | →17:10:30 | RE main.tex e729397a…c380, AS main.tex 038a4be8…1e65. Results in `scratch/SEAM_CHECK.md` b031dd78…768e. Done before any target verify/* file was opened. |
| 5. Unblind | 17:10:30 | Opened STATUS.md, HANDOFF.md, milestone.json and verify/{AUDIT.md, reproduce.sh, *.py, *.log}. Read reproduce.sh and all four `.py` before running: pure computation, stdout only. |
| 6. Replay | 17:11→17:15 | Snapshot `scratch/snapshot/alltime_rigidity_sharp_endpoint` was verified identical to the original (16 files). `PYTHON=python3 bash verify/reproduce.sh` gave: exit 0; manifest **15/15 OK**; probes/kepler/window/edge **match stored logs**; three-pass pdfLaTeX (TeX Live 2026) clean, 0 warnings; 22 pp.; **rebuilt PDF byte-identical**. Output in `scratch/outputs/replay_reproduce.txt` b1455d17…c258. Independent rebuild in `scratch/rebuild/`: SHA-256 ecdfc7b2…384b, byte-identical. |
| 7. End pin | 17:15:51 | PACKAGE.sha256, main.tex and main.pdf are **identical to the start hashes**. The manifest check on the original package gave 15/15 OK. |

**Hygiene.**
- I wrote only inside `independent_audit_sharp_endpoint_20261218/`, with one exception: two transient hash-list files went to `/tmp` during the snapshot comparison and were deleted at once. This is logged.
- No GitHub, network, registry or external-model command was run.
- **One violation of the no-git rule.** After the deliverable was written, a final verification command mistakenly included a read-only `git status --porcelain` on the repository. Its output was discarded and the pipe errored.
  - No other git command was run in the audit.
  - No commit, ref or working-tree file was changed. `git status` can, however, refresh the index stat cache in `.git/index`.
  - The incident is logged at 17:19:19Z.
- Every job was serial and single-threaded.
- Other `independent_audit_*` directories were not opened.

## 3. Findings

### LRG-1: Lemma 2, regularity of the period through circular orbits (main.tex l.116, PDF p.2–3)
**Text.** "Near the circle the turns are the inverse images of ±R under y ↦ (y−z)√P[z,z,y]. *The inverse with parameter z is uniformly C^{1,β}. The symmetric period is therefore a C^{1,β} even function of signed R and z.*"

**Defect.** The inference does not follow.
- With φ(y) = (y−z)√P[z,z,y], the reduced orbit is u²/2 + φ(q)² = R². Its period is Per(R) = √2 ∫₀^π (φ⁻¹)′(R cos t) dt.
- This formula involves the *derivative* of the inverse. A C^{1,β} inverse therefore gives only a C^β period. Counter-model: if the even part of (φ⁻¹)′ is |y|^β, then Per(R) − Per(0) ∝ R^β.

**Why the conclusion is nevertheless true.** P ∈ C^{3,β} makes φ ∈ C^{2,β}, uniformly in z:
- φ(y)² = P(y) − P(z) − P′(z)(y−z).
- For M(x) = ∫₀¹(1−s)F(z+sx)ds with F = P″ ∈ C^{1,β}, integration by parts in s gives x·M′(x) = −∫₀¹(1−2s)F(z+sx)ds. This is again C^{1,β}, so (xM)′ ∈ C^{1,β}.
- The same holds for x√M.
- Hence φ⁻¹ ∈ C^{2,β} and Per ∈ C^{1,β}.

Numerical confirmation (s03-A). A cusp κ|y−y₀|^{1+β} in P″ was placed at the circle, β = 0.4. The measured log-slopes of Per(R)−Per(0) were 1.414, 1.410, 1.407, 1.405, i.e. 1+β. A merely C^{1,β} inverse would give only about β. A smooth control gave 2.000.

**Repair (one sentence).** Replace the italicized sentences by: "Since (y−z)²P[z,z,y] = P(y)−P(z)−P′(z)(y−z) and x∂_x of a simplex average of P″ is again such an average, φ is C^{2,β} uniformly in z, hence so is its inverse; the symmetric period is therefore a C^{1,β} even function of signed R and z."

**Impact.** Local. This step feeds the "projected profile bounded by Cε in C^{1,β}" assertion of Lemma 2. That bound in turn supplies c ∈ C^β in (2.3), the uniform K_z bound of Lemma 3 and the F-projection error in Cor 8. Every downstream statement survives verbatim after the repair. The package's own AUDIT.md asserts this regularity "by the signed square-root parametrization and evenness of the period" without noticing that the stated reason is insufficient.

### ES-1: §7.2, bound u_c < 2 (l.485)
"u_c < 2 … since ∫₀¹t²(2−t²)³dt > 1/2." The integral equals **319/315**, so the same argument gives u_c < 315/319 < 1. The true value is u_c = 0.432025. The weaker bound is sufficient, because the later inequality 1 + 31u − 12u² > 0 holds for 0 < u < 2.615. **No error**, only a loose constant.

### ES-2: §7, display (7.3) omits the weight that the proof needs (l.443–447 vs l.497)
- As displayed, C∫∫x^{k−1}/(x+s(a))² dx da would diverge at k = 3/2 if a resonance hits the corner where the vacuum edge meets the circle. There λ(a) = −W(2a) has order-2 contact, so s ∼ (c_e−a)².
- The paper repairs this two paragraphs later (l.497: "retain the discarded factor w ≲ b_e − a ≲ c_e − a … Thus (7.3) with this refinement is finite"). My blind check agrees: with |Y_m|²w ≲ d³ the inner integral is O(d_e²).
- Recommendation: put w (or |Y_m|²w) in the display.

### ES-3: Dependence on an unreviewed draft (Prop 12, Thm 11(i) for k−1>β; Section 8.2)
- The multiplication-at-the-edge argument is new and checked here. Transversality in b uses evenness in √a. The upper-turn L^{p₀}_b bound is (8.7). The gap is 0 < σ−λ < θ/12.
- The underlying master estimate (8.6), the chart and factor bounds and Prop 7 are imported from AS, itself an unreviewed draft.
- The seam check (§4) finds **exact agreement** of every quoted number, exponent and reference. The target discloses the dependence (STATUS "Boundary of the evidence", HANDOFF, AUDIT).
- This is scope, not a defect. A journal version should either include AS or cite it once it has been refereed.

### ES-4: STATUS.md claims more than any stated result in the paper (k>2 converse of Thm 10)
- STATUS.md: "The reverse direction also works at k>2."
- Thm 10 states equivalence only at k = 3/2 and 2.
- The Remark after it says "For k>2 the integral in (7.3) is bounded without a period comparison. We do not claim the converse bridge for every other index."
- The implicit k>2 converse is correct, since ∫₀^C x^{k−1}/(x+s)² dx ≤ ∫x^{k−3} < ∞ for k>2 with the other steps index-independent. Still, it should either be stated in Thm 10 or the Remark, or be softened in STATUS.

### ES-5: Proof density
Several steps are at sketch level. Each was checked in substance here (§5), but a journal referee would ask for expansion:
- Schauder continuity in Lemma 2;
- the restoration of time ordering in Prop 9 (Christ–Kiselev-type bisection);
- the chain rule for the weak Hessian in (8.1);
- the transport of the essential Hessian oscillation in §8.1 ("null sets are preserved locally");
- the compactness, norm continuity and decay of 𝒦(z) in Lemma 13 (one paragraph).

## 4. Stage 2 seam check (full table in `scratch/SEAM_CHECK.md`)

**Thm 10 against RE §1/(sys), §2 (geom, jac, time), §4.1 and AS (6.1).**
- Operator: D = v·∇x − ∇U₀·∇v equals RE's v·∇x + ∇y·∇v.
- Weight: F₀ = −φ′ = RE's w̃.
- Equations: (iω+D)g = −F₀DY versus RE's (−iω+D)g = −w̃Dψ. These are complex conjugates, as the target states.
- Spaces: L²(𝒪₀, F₀⁻¹) and Ḣ¹ in both.
- Variables: s = 2q, λ = 2ℓ.
- Units: length (κy(0)^{k+1/2})^{−1/2} = RE's (κY^{p−1})^{−1/2}.
- "[RE, Thm 1.1]" is RE's first theorem, numbered within section. It asserts nonexistence at k = 3/2, 2, including w₀ and band endpoints.
- The comparison identity and the edge variables (W, H, c, B_c, V, G, Z, S, T(λ)) are identical.
- AS (6.1): ζ(x/r)·∇v f₀ = −F₀DY with Y_r = ζ and r²ζ = enclosed mass. Identical.

**Section 8.2 against AS (numbers read from the AS PDF).**

| Target | AS | Status |
|---|---|---|
| master estimate (8.6) | (3.7); D^{3/2} ≲ 1+δ^{−3/8} by (6.3) | match |
| harmonic tails | (3.6) | match |
| constant-in-B remark | Remark after (3.7) | match |
| comparable bound | (6.8) | match |
| radial remainder | (6.9) | match |
| upper part | (6.10) | match |
| band error | (6.11) | match |
| velocity and average bounds | (6.12)–(6.14) | match |
| ξ, η, M_* definitions | §6.3 | match |
| two §6.4 substitutions | §6.4: ξ^{λ−1/4−1/6}(h/Q_*)^{1−λ} and ξ^{λ−σ+1/24}(h/Q_*)^{1/2−λ}, with √η → η^θ | match; both re-derived by hand |
| "first-difference calculation" | §3.1 | match |
| Prop 7 | AS Prop 7 (6.5)–(6.6) | match |
| (8.2) | AS (6.7) with D₀ = P[0,a,b] | match |
| U(t,s) | AS R(t,s) | renamed only |

Exponent compatibility:
- ν = min(k−1, 1/4), 1/2 < σ < α₁ < 1/2+ν/4 and 1/p₀ < ν/4 give 1/2+ν−1/p₀ > α₁.
- θ = θ(α₁, ν, p₀) > 0 is fixed before σ and λ are chosen, so σ−λ < θ/12 and λ > 5/12 are achievable.
- The comparable edge patches cost δ^{1−σ}(1+δ^{−3/8}), which is summable since σ < 9/16 < 5/8.

Provenance hashes in the package's AUDIT.md match the live files for AS, RE, `fable_phase3` (e466a83a…db2a) and `general_k_analytic_stability` (48b974f2…f4c). AUDIT's "Proposition 11" for the harmonic core is correct: it is fable_phase3's own numbering, with a shared counter and `core` as the 11th item.

## 5. Result-by-result verdict table

Equation numbers are those of the compiled PDF (from `main.aux`). "Hand" means re-derived by hand in the blind phase. sNN are the blind scripts.

| # | Result (PDF p.) | Verdict | Independent evidence | Issue |
|---|---|---|---|---|
| 1 | **Thm 1** shell rigidity, β_c < β ≤ 1, half-lines and line (p.1) | **Sound** after LRG-1 | full chain below; s01 | LRG-1 (inherited) |
| 2 | §2 chart (2.1), twist (2.2) | Correct | s02: det ∂(2E,ℓ)/∂(a,b) = −2w; u²/2 identity residual ~1e−166; phase measure ratio 1; a_u, b_u formulas exact; P‴ formula exact; Ω_a, Ω_b < 0 through the circle | — |
| 3 | **Lemma 2** fixed point, C^{1,β} projection, O(Δ) comparison (p.2) | **Correct conclusion; proof gap** | hand + s03-A (slope 1+β) + s03-B: \|ΔAvg\|/Δ ∈ [11.85, 13.89] and max_m \|\|S_m\|−\|S′_m\|\|/Δ ∈ [2.03, 7.06] for distance-to-circle 1e−1…1e−5 and Δ ∈ {1e−3, 1e−4} | **LRG-1** |
| 4 | (2.3) reduced transport equation, sign, c odd, zero mean (p.3) | Correct | hand: δu̇ = −2qδU_q = −B/r ⇒ (∂_t+Ω∂_ψ)g = (B/r)(F_u+g_u) | — |
| 5 | (3.1) a priori window bound (p.3) | Correct | hand (g₀ ≤ M_N; nonzero mass O(AL); Lemma 2 comparison; absorption) | — |
| 6 | (3.2) V_m Hölder bound \|m\|^{−1+4α} (p.4) | Correct | hand (half-angle √(h/d), w = O(d), interpolation, geometric mean); s02 e_m | — |
| 7 | (3.3) projected-mass derivative transfer (p.4) | Correct | hand (self-adjointness, majorant ((q−a)(b−q))^{−1/2}, √h modulus) | — |
| 8 | **Lemma 3** (3.4) resolvent bound, K_z = O(ε), Hölder in Im z (p.4) | Correct | hand (three ranges, twist, Privalov with numerator vanishing at w = 0) | uses Lemma 2's C^{1,β} (LRG-1) |
| 9 | (4.1) exponent window ⇒ β_c (p.5) | **Exact** | s01: feasible iff 2β²+2β−1 > 0; infeasible at 0.3660, feasible at 0.3661; β_c = 1/(2(1+β_c)) | — |
| 10 | **Lemma 4** (4.2)–(4.3) unit-band bounds, h^{−1} + √T h^β (p.5) | Correct | hand (pole sum O(L), tail T^{1−D_*β}, Plancherel); s09: band integral/√T → √(8π)/8 = 0.62666 | — |
| 11 | **Lemma 5** (4.4)–(4.8) bootstrap D_B ≲ AL^C, M_N ≲ AT^{−c_*} (p.5–6) | Correct | hand; s01 strict powers | — |
| 12 | **Lemma 6** (5.1)–(5.3) shear at displacement π/(\|m\|T) (p.6) | Correct | hand (align from (4.4) at ω = −mΩ; interpolation (AL)^{β/(1+β)}; variation by translation in Ω) | — |
| 13 | (5.4) two-sign jump and Cauchy projection (p.7) | **Correct; no log or circle leak** | s06: jump = 2r/(r²+X²) kernel (0.8330537875); projection 0.38847399+0.15595975i reproduces H(2r+iω) = 0.38847399+0.15595973i (≈2·10⁻⁸) and not the wrong-sign value −0.388+0.156i; single-sign kernel mass grows like log(1/r) (0.89→2.90) while the jump kernel stays bounded (0.78–0.92) | — |
| 14 | **Cor 7** limsup ‖S‖_{C^{1,β}} ≳ A₀^{−(β−γ)/(1+γ)} (p.7) | Correct | hand (‖S‖_∞ conserved; C^{1,γ} interpolation; Thm 1 on a tail; backward uniqueness); s01 | — |
| 15 | **Cor 8** endpoint β = β_c with log^{−100} modulus (p.7) | Correct | s01 budget: TA ∼ A^{0.268}ℓ^{20}, A/h = ℓ^{−30}, √T h^β needs ℓ^{−79}, final AL^{−15} = o(A); F-projection error h^βL time-constant | — |
| 16 | **Prop 9** Dini-C¹ first driven response (6.1)–(6.2) (p.8–10) | Correct | hand (D_* ≤ CD_*/C_* + μ(C_*/T); parity: a_u, b_u, Ω_u odd, ψ_u even; diagonal secular term vanishes); s07: fold/circle pushforward density ≤ 0.905; log² kernel bounded; Σm^{−3/2}log(2+Tm)/log(2+T) ≤ 4.1; Dini μ·log → 0 | ES-5 (time-order restoration terse) |
| 17 | **Thm 10**, occupied → physical, all 1<k<7/2 (p.10–11) | Correct | hand: \|e_m\| ≲ min(1/\|m\|, √(q/d)); \|Mg\| ≲ q^{5/4}; Hölder quotient; seam §4 | — |
| 18 | **Thm 10**, physical → occupied at k = 3/2 (p.11–13) | Correct; analytic | s04 exact: (Z/H^{5/3})′ identity; B polynomial; centre series B = 148s²/35; B(0,v) = 12−18(v−2)²; B_u > 0; B(3,v) = 9v(7v+4); **Res_v(B,Ḃ) = −6480(u−3)²(u+1)(81u⁵−378u⁴−2619u³−2406u²−832u−96)** (exact); quintic < 0 on (0, 378/81); endpoint signs +6.38 / −150.4; G endpoint formulas; I = 8log2−16/3, J = 67/6−16log2; R_* reduction. s05: R = 6.8968486194, u_c = 0.432, x = 0.921 ≥ R_*−1; G(R²) = 1.752 > G(c) = 1.647; single B sign change; −T′ ∈ [0.359, 0.447] | ES-1, ES-2 |
| 19 | **Thm 10**, physical → occupied at k = 2 (p.13) | Correct; analytic | hand: termwise Abel coefficient binom(10,5)/4⁵ = 63/256; s05 trend 0.2507 → 0.2486 (→ 0.2461); analytic interior and circle end; endpoint orders 1 and 2 | — |
| 20 | Remark: k>2 converse (p.13) | Correct but not stated as a result | hand | ES-4 |
| 21 | **§8.1** pinning, incl. equality k−1 = β < 1 and k = 2, β = 1 (p.14) | Correct | hand: transverse-segment seminorm ≥ c; C^{1,1} flow on short times; Hessian jump 2c₀∇E₀⊗∇E₀ vs off-Σ oscillation ≤ 2ε; radial C¹ density with ρ_r(0) = 0 ⇒ C² force; tangency ⇒ ∇U = ∇U₀ in the star | ES-5 |
| 22 | (8.1) ‖ρ_f−ρ₀‖_{C^{1,1}} = o(1) for f = φ(E₀+χ) (p.14) | Correct | hand (velocity convexity; energy-shell volume ≤ Ch; (E_c−W)^{k−2} integrable) | ES-5 |
| 23 | **Prop 12** (8.5)–(8.7) moving-cutoff column bound (p.15–17) | Correct relative to AS | hand: transversality (evenness in √a); power increment Cv(\|w_c\|+v)^{ν−1} ⇒ l₀^{−1/2}v^{1/2+ν}; Young for (8.7) (kernel ∈ L^r, r < 2); interpolation η^θ v^{s₁}; gaps; seam §4 | ES-3 |
| 24 | **Thm 11** half-line and line stationarity (p.14, 18) | Correct (conditional on Λ = ∅ where stated) | hand: Hardy space and Paley–Wiener causality (∂_x v_x = −t v_x); finite-interval restriction; advanced inverse; static-field endgame via twist of the actual field | ES-3 |
| 25 | **Lemma 13** (9.1) Laplace inverse ⇔ Λ = ∅ (p.18) | Correct | hand: pairing ±m ⇒ 2m²Ω²/(z²+m²Ω²); strict Im sign; D₀ ≤ (3/4)ℰ(Y) via ∫(ḣ²−P″h²) = ∫u²\|d(h/u)/dt\|², P″ ≥ (16π/3)ρ₀, ∫F₀u²dv = r²ρ₀; boundary limit ⇒ mode in L^p, 1<p<min(2, 1/(1−ν₀)); converse b₀ = q^λζ/r | ES-5 |
| 26 | **Cor 14** connected filamentation, A^{−θ/2} (p.19) | Correct | s01 (weights θ/(2+θ), 2/(2+θ)); hand | — |
| 27 | **Prop 15** centre-cusp twist reversal; harmonic-core periodic nonstationary solutions with static force (p.20) | Correct | s08: P_S‴ = ε(1+β)(5+β)/(4+β)·r^{β−1} exact; constant core density; moment 16√2π/3 and order-5/2 right fractional-integral inversion (numeric 0.99985 vs 1.0); pattern exactly transported, zero velocity integral (1e−14), nonstationary; package probes.log agrees (β = 0.6: sign reversal at r ≤ 1e−6) | — |
| 28 | Closing check on the limiting exponent (p.22) | Correct | s01: exponent (1/2−a_*β)/(1+β); s09 Fresnel constant | — |

## 6. Package diagnostics against the independent blind numbers

The package logs are not proof inputs. Where they overlap my blind scripts, they agree to every printed digit:

| Quantity | Package log | My blind number |
|---|---|---|
| R, r_c, u_c, x at p = 3 (`edge.log`) | 6.89684862, 3.64958694, 0.432024682, 0.921143591 | s05: 6.8968486194, 3.64958694, 0.432025, 0.921144 |
| Endpoint margin | 0.053475889 | 0.892236 − 0.838760 = 0.053476 |
| T(0) at p = 3 | 29.5440157 | 29.54401571 |
| T(0) at p = 7/2 | 48.8107152 | 48.8107152 |
| R at p = 7/2 | 9.53580534 | 9.53580534 |
| Jump residual (`window.log`) | ≤ 7e−16 | s06: same identity |
| Projection error / reversed-jump error | O(ρ) / O(1) | s06: same |
| Exponent margins | change sign between β = 0.365 and 0.370 | β_c = 0.3660254 |
| Central P‴ (`probes.log`) | matches | s08-1 formula |

All cross-references in STATUS/HANDOFF/AUDIT/milestone resolve correctly against the compiled PDF:
- equations (2.3), (3.3), (4.1), (4.4), (4.7), (5.4), (6.2), (8.7), (9.1) and the range (4.2)–(5.4);
- "page 10" (Prop 9 angular-mean kernel) and "page 22" (chirp).

## 7. Notes on the audit request and handoff
- The request cites "(3.5)/(eq:projmass)". In the compiled PDF, `eq:projmass` is **(3.3)** and Section 3 has only (3.1)–(3.4). I audited `eq:projmass`. Likewise the request's "(5.4)" is `eq:jump` and its "(8.7)" is `eq:upperLp`; both are as stated.
- Per the request's explicit no-registry rule, the CLAUDE.md "living research handoff" registry was **not** updated, and nothing was filed, sent or submitted.

## 8. Artifacts
- `scratch/BLIND_NOTES.md`, frozen at 17:04:08Z.
- `scratch/scripts/s01–s09`, `scratch/outputs/s01–s09.txt`. Hashes are in `scratch/blind_freeze.sha256` and the timeline.
- `scratch/SEAM_CHECK.md` and `scratch/seam/{AS,RE,TARGET}_main.txt` (PDF text dumps used for printed numbering).
- `scratch/snapshot/alltime_rigidity_sharp_endpoint/` (replay copy), `scratch/outputs/replay_reproduce.txt`, `scratch/outputs/snapshot_after_replay.sha256`, `scratch/rebuild/` (independent TeX build).
- `scratch/blind_timeline_se.log` (full timeline with start, freeze and end hashes).

**Script caveat.** s07(b) emits one SciPy `IntegrationWarning` (QUADPACK roundoff) at the point |q−q′| = 1e−7. That reported value is correct. In closed form Ia = Ib = 2·log((1+√(1+10⁻⁷))/√(10⁻⁷)) = 17.504, so K = 2·17.504² = 612.8, matching the printed 612.807. The warning is caused by the nearly coincident endpoint singularities and does not affect any conclusion.

s08(3) emits two `IntegrationWarning`s in its *numeric sanity check* of the order-5/2 right fractional-integral inversion.
- The inner I^{1/2} quadrature has an integrable s^{−1/2} endpoint singularity.
- The outer integrand is a third central difference with step h = 0.02, which amplifies noise by h⁻³.
- The residuals 1.5·10⁻⁴ (U = 0) and 7·10⁻⁵ (U = 0.4) are of the expected O(h²) size.
- The identity itself is exact by the semigroup law: I^{5/2}(−∂)³I^{1/2} = I^{5/2}I^{−3}I^{1/2} = Id on decaying functions. No conclusion depends on the numeric value.

The other outputs (s01–s06, s09) contain no warnings.
