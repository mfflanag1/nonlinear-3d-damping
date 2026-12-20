# Independent hostile-referee audit: `alltime_rigidity_signed_double_denom`

**Target.** *Signed double poles and all-time rigidity of exterior Vlasov–Poisson shells* (28 pp., analytic research draft dated 18 December 2026). Producer: Codex GPT-6.3-Astra. Package: `recurrence/alltime_rigidity_signed_double_denom/`.

**Auditor.** Claude Opus 5.5 (`claude-opus-5-5`), cross-model, strict blind protocol, max effort.

**Date.** 18 December 2026.

**Scope.**
- Every stated result: Theorem 1 (β > β₂ and the logarithmic endpoint), Lemmas 2–10, Corollary 11 and Proposition 12.
- All 75 numbered displays.
- The §8.3 balance, the §8.4 margin table and the four limiting-power ratios.
- Local replay of `verify/reproduce.sh` on a snapshot, an independent PDF rebuild, and start/freeze/end hash pins.

## 1. Verdict

| Class | Count | Items |
|---|---|---|
| **F** Fatal | **0** | none |
| **SG** Substantial gap | **0** | none |
| **LRG** Locally repairable gap | **1** | LRG-1: Lemma 2, regularity of the period through circular orbits. The v1 sentence is inherited verbatim. |
| **FS** Formula/sign slip | **0** | none. All 75 displays, the margin table and the limiting ratios were re-derived or machine-checked. |
| **ES** Exposition/scope | **4** | ES-1 notation overloads; ES-2 proof density and provenance; ES-3 non-effective smallness; ES-4 redundant max in (7.2) |

Final tally: **0 F / 0 SG / 1 LRG / 0 FS / 4 ES.** The frozen blind tally was 0/0/0/0/5. The only change after unblinding is a reclassification of blind ES-1 to LRG-1; §3 gives the reasons. No mathematical verdict changed.

**Bottom line**
- **No fatal error and no substantial gap.** With LRG-1 repaired, Theorem 1 holds as stated:
  - for β₂ < β ≤ 1;
  - at β = β₂ under the log condition (1.2);
  - on [0,∞), (−∞,0] and ℝ.
  The repair is one sentence, and two valid repairs are given below.
- **Item (a): the paper repeats the wording.** Lemma 2 (main.tex l.132) contains, verbatim, the sentence pair that the v1 sharp-endpoint review classified as LRG-1: "The inverse with parameter z is uniformly C^{1,β}. The symmetric period is therefore a C^{1,β} even function of signed R and z." It does **not** contain the v2 repair (φ ∈ C^{2,β}). Three mitigating facts:
  - The paper claims C^{1,β}, never C^{2,β}, so no false regularity is asserted.
  - The conclusion is true and sharp. s05 measures slope 1.18436 = 1+β₂ at a C^{3,β} point. A C^{2,β} period would be false.
  - The step can be closed from the paper's own §2 chart bound. u01 checks the one missing fact.
- **The signed double pole is handled correctly.**
  - The time kernel (5.6) is exact for both signs (s06, 2.5e−12).
  - The Plancherel width residual (5.15) costs √(TR) with exact power cancellation (η + ξ/2 = β).
  - The repeated transfers of Lemma 8 close at depth four (4θ_* − 2η = 0.0204741 > 0). Depth three would fail (3θ_* − 2η = −0.0090).
  - The diameter gain (3.6) holds for s < 5/2, and its threshold is real (s07). The method needs s₄ = 2.3547.
- **The endpoint separation (§7) is sound.** It has no hidden log and no circular-orbit leak: the diameter power in the shift estimate is d^{γ/p−1/2} = d⁰ exactly.
- **The exponent algebra is exact.**
  - β₂ = 0.184357512604282 is the unique root.
  - The three limiting inequalities are simultaneously tight at β₂.
  - The old-residual system reproduces 0.193877625180. This is exactly the root of [OC]'s equation (5+β)(1/2−2β−β²) = 2β.
- **Corollary 11 and Proposition 12 are correct as stated.** Proposition 12 is a constraint-isolation example. As the paper itself says, it does not solve transport.
- **Replay confirmed.**
  - 13/13 diagnostics pass.
  - 30/30 negative controls are rejected, each with its designated error.
  - Manifest 21/21 matches before and after.
  - Three-pass pdfLaTeX produces a 28-page PDF with 0 warning or box lines, byte-identical to the package. An independent rebuild is also byte-identical.
  - All target hashes are unchanged from start to end.

## 2. Protocol record (timeline: `scratch/blind_timeline_sdd.log`)

| Stage | UTC | Record |
|---|---|---|
| 0. Start pin | 17:40:17 | `PACKAGE.sha256` 51bc5c52…035e; `paper/main.tex` b2424be4…7cc0; `paper/main.pdf` cd3ea8ee…0ab6 |
| 0b. Snapshot | 17:40:25 | `cp -Rp` to `scratch/snapshot_signed_double_denom/` without reading the contents. 22 files. Tree-manifest digest aa02a69f…0bd7, identical to the live tree. |
| 1. Blind read | →18:18:46 | Only `paper/main.tex` (1162 lines). STATUS, HANDOFF, milestone.json, verify/\* and other directories stayed unopened. |
| 2. Blind scripts | 18:18→19:06 | `blind/scripts/s01–s09`, all single-threaded. Python 3.10.14, SymPy 1.14.0, SciPy 1.15.3, NumPy 2.2.6, mpmath 1.3.0. All PASS. |
| 3. **Blind freeze** | 19:19:06 | `blind/notes_blind_sdd.md` d97e67ac…6c12, 9 scripts and 9 outputs. Freeze manifest `blind/BLIND_FREEZE.sha256`, digest **eef05cc4692c827991e28e0e74da9cef063f33ab229e0e321a4586f397d9932d**. Freeze-time live pins equal the start pins. Provisional counts 0/0/0/0/5. |
| 4. Unblind | 19:19:11 | Read snapshot STATUS.md, HANDOFF.md, milestone.json and verify/{AUDIT.md, reproduce.sh, \*.py}. Checked reproduce.sh and all 14 `.py` before running: no git or network calls, only thread environment variables, and writes only to a self-deleting `.replay.*` directory inside the snapshot. pdflatex runs with `-no-shell-escape`. |
| 5. Replay | 19:19:35 | `sh scratch/snapshot_signed_double_denom/verify/reproduce.sh` exited 0 in 6.8 s. Log `scratch/replay_reproduce.log` ee08da81…5da8 (§6). |
| 5b. Rebuild | 19:20 | `scratch/rebuild/`, three passes, SOURCE_DATE_EPOCH 1735689600: "Output written on main.pdf (28 pages, 497345 bytes)", 0 warning or box lines, byte-identical (cd3ea8ee…0ab6). No TeX font generation; no files written to user TeX trees. |
| 6. End pin | 19:20:33 | All three pins identical to the start pins. Full 22-file live tree identical start→end (aa02a69f…). Snapshot unchanged by the replay. My own hashing of PACKAGE.sha256 gives 21/21 OK and an exact inventory. |
| 7. Post-unblind | 19:21→ | Read-only: the v1/v2 sharp-endpoint REVIEWs (category legend, LRG-1 text and closure), a grep of three sibling main.tex files, and the [OC] hash. Supplementary `unblinded/scripts/u01_chart_route.py` (§3). |

**Hygiene**
- **Writes.** I wrote only inside `independent_audit_signed_double_denom_20261218/`, with one exception. At 19:20 one verification command also wrote a transient list of target file names to `/tmp/claude_live_files.txt`. It was deleted immediately. This is logged as HYGIENE_DEVIATION.
- **Forbidden commands.** **Zero git commands** were run (not even `git status`). No GitHub, network, registry or external-model command was run.
- **Execution.** Every job was serial and single-threaded (OMP/OPENBLAS/VECLIB/MKL_NUM_THREADS=1).
- **Other directories.** None were opened during the blind phase. After unblinding I only read or grepped them, as listed in stage 7.
- **Research-handoff registry.** Per your instruction ("NO … registry"), I did not update it, even though the global CLAUDE.md would otherwise ask for a milestone entry.

## 3. Findings

### LRG-1: Lemma 2, period regularity through circular orbits (main.tex l.132, PDF p. 3)

**Text.**
> Near the circle the turns are the inverse images of ±R under y↦(y−z)√P[z,z,y]. *The inverse with parameter z is uniformly C^{1,β}. The symmetric period is therefore a C^{1,β} even function of signed R and z.*

**Provenance.**
- The italicized sentence pair occurs once each in `alltime_rigidity_sharp_endpoint` (v1), `alltime_rigidity_odd_cancellation` ([OC]) and this target.
- It does not occur in the repaired `alltime_rigidity_sharp_endpoint_v2`.
- The v1 review classified it as LRG-1. The v2 review records that LRG-1 was closed by proving φ ∈ C^{2,β}.
- This package descends from [OC] and did not take over that repair.

**Defect.** As written, "therefore" draws the C^{1,β} period from the C^{1,β} inverse alone. That inference is insufficient. With φ(y) = (y−z)√P[z,z,y], the period is √2∫₀^π(φ⁻¹)′(R cos t)dt, which differentiates the inverse. A merely C^{1,β} inverse yields only a C^β period. This is the v1 counter-model, confirmed by the v2 negative control.

**Why the conclusion is nevertheless true.** There are two independent one-sentence repairs.
1. **v2 route.** φ² = P(y) − P(z) − P′(z)(y−z). Since x∂_x of a simplex average of P″ is again such an average, φ ∈ C^{2,β} uniformly in z. Hence φ⁻¹ ∈ C^{2,β}, and the period is C^{1,β}.
2. **Chart route** (found in my blind analysis, using only facts this paper states).
   - The period is 2π/Ω(a,b).
   - §2 (l.114) gives C^{1,β} bounds for Ω "by the simplex average of P″ for D". By Hermite–Genocchi, D(Q(θ)) = P[a,b,Q(θ)] averages P″ over points linear in (a,b) at fixed θ. The bound therefore holds on a **two-sided** neighbourhood of the diagonal, and Ω(a,b) = Ω(b,a).
   - Composing with the C^{1,β} turns (h_z(−R), h_z(R)) gives a C^{1,β} even function of signed R.
   - The text omits exactly this step: §2 states the bound only "on the closed triangle", and the symmetry is first mentioned in §5.1 (l.444).

**Numerical evidence.**
- **s05** (blind; P″ = 1 + |x|^{1+β₂}, a C^{3,β} point at the circle):
  - T(R,0) − T(0,0) has log-slope 1.18436 = 1+β₂;
  - dT/dR divided by R^β → −2.1254, bounded, while dT/dR divided by R diverges;
  - at a smooth centre the slope is 2.
  So C^{1,β} is exactly right and C^{2,β} would be false.
- **u01** (post-unblinding):
  - Ω(a,b) − Ω(b,a) is about 1e−44;
  - at the singular diagonal point, |Ω_a − Ω_b|/d^β → 0.19747 (bounded), while divided by d it diverges;
  - Hölder quotients of ∇Ω over pairs straddling the diagonal are ≤ 0.296.
  This verifies the two-sided C^{1,β} needed by the chart route. It also confirms the paper's later claim Ω_a − Ω_b = O(d^β) in (5.1).

**Impact.** Local. The step feeds:
- the C^{1,β} projection bound of Lemma 2, hence the fixed point W_s ∈ C^{2,β};
- c ∈ C^β in (2.3);
- the label regularity used in (4.12), Lemma 9 and (7.2).

Every downstream statement survives verbatim after either repair.

**Blind versus final classification.**
- Blind, I recorded this as ES-1 ("two-sided extension stated only for the closed triangle; symmetry is in §5.1; no mathematical gap"), because I had closed it by the chart route.
- After unblinding I learned two things: the identical sentence had been ruled LRG-1 in v1, and the repository convention counts one-sentence justification repairs as LRG.
- I therefore count it as **LRG-1**, so that identical text gets the same classification. A reader could fairly call it ES.
- **Answer to (a): the paper repeats the v1 wording.** It does not repeat a false claim: the C^{1,β} class is correct and sharp.

### ES-1: notation overloads

The overloads I counted are:
- **γ:** the global weight exponent (1+β)/2, fixed in §2 l.137, versus Corollary 11's free Hölder exponent β₂ < γ < β.
- **W:** reference mass versus window length.
- **D:** D(z), the budget D, D₁, 𝒟 and D′_n.
- **K:** K_z, K_i, K = C/D′_n, K_* and the block size K.
- **Y:** Ω_u in Prop 12, the two-vector Y in Lemma 7, and 𝒴.
- **J:** T/W, J₀, 𝒥 and J_j.
- **R:** the width, the radius in Lemma 2, and R_z.
- **h:** secant step, h^j_m, bump radius, and h₀/h₁.
- **p:** p = 1+β versus p_m, p_j and p₁.
- **b:** label, bump, inverse transform b(t), and b_j/b_*.
- **r:** radius, r = T⁻¹L⁻³⁰, r_x, r_H and r′.
- **ν:** the exponent versus the Hölder ν in Lemma 3.
- **λ:** λ, λ₀, λ_s and λ′.

The paper flags only c and i. The γ clash affects Corollary 11's statement.

### ES-2: proof density and provenance

Many steps are one- or two-sentence sketches of standard arguments. I completed each by hand:
- Schauder continuity in C² (Lemma 2);
- continuity of the bootstrap quantities in t_*, including the per-orbit ℓ² band norm (l.304);
- the Privalov-type Cauchy-integral bound in Lemma 3;
- the compactness argument for the chart margin (l.120);
- the t/W subinterval averaging (Lemmas 7 and 10).

Sections 2–4 "recall and adapt" same-day unrefereed drafts [EP, DC, OC, AS, P3]. HANDOFF's claim that "The proof … is self-contained within this directory" is accurate in substance, because every imported fact is restated with a justification. A journal version should expand these sketches.

### ES-3: non-effective smallness

The theorem is qualitative, and the paper should say so explicitly:
- the depth-4 closure needs T^{4θ_*−2η} = T^{0.0205} to beat ~L^{1.1–1.4×10³};
- (1.2) carries log^{−10000};
- for β > β₂ the conversion constant sup_h h^{β−β₂}log(e/h)^{10⁴} ≈ (10⁴/(e(β−β₂)))^{10⁴} is astronomically large.

Nothing is incorrect. STATUS calls the logarithm "conservative".

### ES-4: redundant maximum in (7.2)

On the stated range d ≥ (AL)^{1/(p+γ)} > d₀ = A^{1/(p+γ)}, max(d, d₀) = d. This is cosmetic.

### Observations (not counted)
- **O-1.** Lemma 6, the F-error line: L^{10} is used where L^7 suffices. Conservative.
- **O-2.** Lemma 9, the direct-data shift: the actual cost is AL^{−29.84} against the claimed AL^{−29}. Correct, with 0.84 log-powers to spare (s03).
- **O-3.** Four continuations are **necessary** for this estimate: 3θ_* − 2η = −0.0090. This is consistent with HANDOFF and with the `--stop-three` control.
- **O-4.** The order (4.12) → (4.13) → (4.16) matters, because 3η = 0.1459 < β = 0.1844 < 4η = 0.1946. Using (4.12) for Lemma 7's zero mode would cost T^{4η−β} > 1. The paper uses (4.16), correctly.
- **O-5.** Proposition 12's upper bound needs no decay in n: |U_n| ≤ C av|Ẑ| uniformly, and √K comes only from Cauchy–Schwarz over the block.

## 4. Mission items (a)–(g)

| Item | Verdict | Evidence |
|---|---|---|
| (a) Lemma 2 period regularity, exact wording | **Repeats the v1 wording (LRG-1). The claim is true and sharp; no false C^{2,β} claim.** | §3 LRG-1; s05; u01 |
| (b) Order of frequency norms, (5.15), (5.5)–(5.7) | **Holds** | Per-orbit ℓ² is taken before the sup over orbits ((4.5); Lemma 6 sums over O(L) fixed sample orbits; (5.18) and (6.16) are single-orbit). (5.6) holds for both signs to 2.5e−12 (s06). (5.5) holds exactly. (5.7) majorant ratio ≤ π. (5.14) ratio ≤ 2.3. (5.15) has exact power cancellation and L^{−54.5} spare (s03). The bound also holds for \|I\| < 1/ρ_n. |
| (c) Lemma 8, up to four transfers; (3.6); (5.18); mean | **Holds** | Every differentiated product in (5.16) and (6.12) was re-derived: the 2im/D₀′ factor, multiplicities, and Ω_u staying inside the new U. J₀ is never differentiated. The case list is complete (keep, coefficient, exponential, cutoff, sine, new large pole, old pole/far, undifferentiated, tails, depth 4). All stop-case T-powers are negative (s03). (3.6) holds for s < 5/2 (s07: sharp at 5/2). (5.18) uses bounded Schur sums and C-S. (6.1)/(6.2) close with margins 1/8−2η and (2−s_*)/3−2η. |
| (d) Balance (1.1) and log budget | **Holds** | Hand elimination and LP (s09): feasible iff β ≥ β₂, all three inequalities tight with h,v,w = η,ν,ξ. The old residual gives 0.193877625 = [OC]'s root. 13/13 identities and 38/38 strict inequalities hold on the rational interval (s02). Log budget 77/77 (s03). |
| (e) §7 endpoint separation | **Holds; no log or circle leak** | d₀ = T^{−2/3}L^{20} and p₁ = d₀L^{−40/3} exactly. Small d gives AL^{−21.1}. (7.3) gives AL^{−20p}. The shift factor is d^{γ/p−1/2} = d⁰. Lemma 10's two window cases use 1/J ≲ √d, 18η < 1 and 4η < 2λ₀. Jump kernel 2s/(s²+X²); Cauchy projection with the left contour pole-free. |
| (f) Corollary 11 exponents | **Holds** | θ = (1+γ)/(1+β), the A₀-exponent cancels exactly, the interpolation ratio is ≤ 1.32 uniformly (s09). Backward uniqueness and sup-norm conservation verified. γ notation clash noted in ES-1. |
| (g) Proposition 12 | **Holds** (orbit norms only; not a Vlasov solution, as stated) | Zero unmatched index pairs for m = 0,1,2 and K = 128–1024. S equals the constant-term prediction up to a relative deviation ≤ 2e−9 (≤ 1e−15 for K ≥ 512). Coherent Im sign at ±r′. \|S\|r′/√K → const. Uniform (8.1) sups. i_u/Y constant to 1e−15 (s08). B = 𝓜g, Z = Bg/√(2q), the h₀/h₁ moment fix and (8.3) re-derived. |

## 5. Result-by-result verdict table

| # | Result (printed number) | Verdict | Basis | Findings |
|---|---|---|---|---|
| 1 | **Thm 1**, β₂ < β ≤ 1, all three time domains | **Sound after LRG-1** | Full chain below; reduction to the endpoint form by h^{β−β₂}log^{10⁴} ≤ C(β) | LRG-1, ES-3 |
| 2 | **Thm 1**, endpoint β = β₂ under (1.2) | **Sound after LRG-1** | (1.2) is used only in Lemma 5's moving secant; Lemma 6 margin L^{−4972} | LRG-1 |
| 3 | (1.1) root and uniqueness | Correct | s02: F′ ≤ −27, sign change on (0.1843, 0.1844) | — |
| 4 | (2.1) chart, measure, Jacobian 2w; (2.2) twist | Correct | s04: energy identity to 1e−32, \|Jac\| = 2w, flow = chart to 15 digits, Ω_a, Ω_b < 0; measure by hand | — |
| 5 | **Lemma 2**: fixed point, C^{1,β} projection, O(εΔ) comparison | **Correct conclusion; proof step incomplete as written** | s05, u01; the comparison half and Schauder re-derived | **LRG-1**, ES-2 |
| 6 | (2.3) transport, (2.4) primitive | Correct | Δu̇ = −B/r; N = ∂_uZ at fixed q, ℓ | — |
| 7 | (3.1) mass bound, (3.2) projected mass | Correct | Hand: ½-Hölder crossing, interpolation, mixed difference | — |
| 8 | **Lemma 3** (3.3)/(3.4) | Correct | Hand: arcsine-density L¹ difference, w = O(d), Privalov bound, zero extension | ES-2 |
| 9 | **Lemma 4**, (3.5)–(3.7) | Correct | Hand (affine lower bound, TT*); s07 (norm ∝ √(log/m); dyadic D₁ gain; s < 5/2 sharp) | — |
| 10 | (4.1)–(4.4) powers, balances, scales, keylog | Correct | s02 exact; s03: (4.4) has L^{−44.5} spare | — |
| 11 | (4.5)/(4.6) bootstrap and closure by continuity | Correct | Hand; per-orbit ℓ² order verified | ES-2 |
| 12 | (4.7) snapshot | Correct | Hand: both bounds and the small-d alternative | — |
| 13 | (4.8)–(4.10) transformed equation, envelope, fold average | Correct | Hand: sign of E_I, 𝒫_y, T^{−50} folds | — |
| 14 | (4.11)–(4.16) primitive and means | Correct | Hand: d^γh^p = T^{−p} exactly, TP_*T^η = AT^{3η}L^{30p−4980}, ℓ²/ℓ¹ splits, T^ηH₀^{−1/2} = T^{−η₂} | O-4 |
| 15 | **Lemma 5** secants | Correct | Hand: labels (E+ihl_*, ℓ) constant per set, sample diameters ≍ d₊ | — |
| 16 | **Lemma 6** source | Correct | s03: L^{−4972}; F-error T-power −0.0909 | O-1 |
| 17 | (5.1) geometry, (5.2) odd coefficient | Correct | Hand (∂²D trick, \|∇²Ω\| ≲ 1/d); s04 numerics for (5.2); u01 for Ω_a − Ω_b = O(d^β) | — |
| 18 | (5.3)/(5.4) coefficient bounds | Correct | Hand (Parseval, fold) | — |
| 19 | **(5.5)–(5.7)** signed sum, exact time kernel, freezing | Correct | s06: 2.5e−12 for both signs; zero integral; majorant ≤ π·ref | — |
| 20 | **Lemma 7** (5.8)–(5.10) | Correct | Hand on every branch; s03 margins | — |
| 21 | (5.11)–(5.13) pair, inner identity, sums | Correct | Hand; s06 bounded ratios | — |
| 22 | **(5.14)/(5.15)** Plancherel width | Correct | Hand; s03: exact power, L^{−54.5} spare | — |
| 23 | (5.16)/(5.17) second transfer, reserve | Correct | Hand (signs, ω_u chain term); (5.17) has L^{−78.9} spare | — |
| 24 | **(5.18)** large new poles | Correct | Hand; T^{λ₀}√N_*/R = T^{1+λ_s}L^{1400} exactly; floor needs η+ν < δ+λ₀ | — |
| 25 | (6.1)/(6.2) mean | Correct | Hand; margins 1/8 − 2η and (2−s_*)/3 − 2η | — |
| 26 | (6.3)–(6.9) resolvent identity, transfer, (6.9) | Correct | Hand; 8η > 1/3, 2λ₀ + 1/3 < 1 | — |
| 27 | **Lemma 8** (6.10)–(6.16) | Correct | Hand on every product and branch; s03 all stop cases | ES-3, O-3 |
| 28 | (6.17)/(6.18) field bounds and closure | Correct | Hand: δ < (2−γ)/3, δ < 1/3, λ_s > 0, λ₀ > η | — |
| 29 | (7.1)/(7.2) alignment, derivative bound | Correct | Hand (interpolation length ≤ d/2) | ES-4 |
| 30 | **Lemma 9** (7.3)–(7.5) | Correct | Hand + s03 (AL^{−21.1}, AL^{−20p}, AL^{−29.84}) | O-2 |
| 31 | **Lemma 10** shear | Correct | Hand on both window cases + s03 | — |
| 32 | Conclusion (7.6), Cauchy projection, witness contradiction | Correct | Hand (kernel sign, contour, tails) | — |
| 33 | **Corollary 11** | Correct | s09 + hand | ES-1 (γ) |
| 34 | **Proposition 12**, upper bound | Correct | Hand (Schur + C-S over the block) | O-5 |
| 35 | **Proposition 12**, lower bound (8.1)–(8.4) | Correct | s08 + hand | — |
| 36 | §8.3 balance | Correct | s09 LP and elimination; equals [OC] at the old residual | — |
| 37 | §8.4 margins and limiting ratios | Correct | s02 (38/38), s03 (77/77) | — |

## 6. Replay and package diagnostics against the blind numbers

`reproduce.sh` (exit 0, 6.8 s) ran the integrity check twice (21/21 files) and then the following 13 diagnostics.

| Script | Package output | Comparison with blind |
|---|---|---|
| signed | One-sided kernel: zero at the wrong orientation, matches the integral otherwise | Same support and both signs as s06 |
| pulses | Scaled Im part 0.00789 → 0.00825 → 0.00843 for K = 32, 64, 128, equal for ±; moment corrections pass | s08: \|S\|r′/√K → const, equal for ±r′, coherent sign |
| chain | 297 derivative checks to depth 4; Plancherel weights | Hand check of (6.12) and (5.14) |
| diameter | norm/width stable across four orbit sizes (m = 3, 24, 96) | s07 dyadic ratios 0.64–1.14, uniform in D₁ |
| odd | Diagonal ≤ 6e−17; interval identities | (5.2) and (5.12) hand; s04 |
| transfer | Relative discrepancy ≤ 1.2e−11 | (5.16) hand |
| bands | Sampled ratio 2.86–3.12, stable in modes and ρ | (5.13)/(5.18) hand |
| budget | root 0.184357512604; η 0.0486486; λ₀ 0.1062660; ν 0.2035633; ξ 0.2714177; four-step margin **0.0204741**; diameter margin **0.1452513** | s02: 0.0486486412, 0.1062660248, 0.2035633072, 0.2714177429; 4θ_*−2η = 0.0204741040; 5/2−s₄ = 0.1452512941. **Exact agreement.** |
| fold | Transfer error ≤ 1.5e−14 | (3.2)/(6.1) hand |
| nested | √m·norm → 0.74 (m ≤ 256) | s07: σ√(m/log) ∈ [0.39, 0.49] |
| sampling | 11565 samples; secant lengths 0.17–7.78 | Lemma 5 hand |
| particles | Residual 4.29e−6 → 1.07e−6 → 2.68e−7 (second order) | — |
| projection | Residual 1.3e−10 | Cauchy projection hand |

**Negative controls: 30/30 rejected**, each with its designated `ValueError`. The list is: signed ×3; pulses ×4; chain ×3; diameter; odd ×3; transfer ×2; bands ×2; budget ×7 (including `--old-residual`, `--stop-three` and `--no-diameter`); fold; nested; sampling; particles; projection.

**PDF.** Three pdfLaTeX passes produced the PDF with zero final warning, box, missing-character or undefined-reference lines, and `cmp` reports it byte-identical. No `.replay.*` directory remained.

The STATUS note is correct: these diagnostics cannot validate the nonlinear proof. The audit verdict rests on §§3–5.

## 7. Hash pins

| File | Start (17:40:17) = Freeze (19:19:06) = End (19:20:33) |
|---|---|
| `PACKAGE.sha256` | 51bc5c523e941da332c6fe80537f86e26c858e2b2ca2974414f40f0e3316035e |
| `paper/main.tex` | b2424be4046668c6bb2dbe58b944dd4180beddba5ca74d9df79bbf6389347cc0 |
| `paper/main.pdf` | cd3ea8eedce8d22208f1643baca53f3375141e882e6562881e58b68827050ab6 |

- Full live tree (22 files): digest aa02a69f…0bd7 at start and end.
- The manifest checks 21/21 by my own hashing and by `integrity.py`.
- [OC] main.tex hash: 6ef66715…3f6b, as cited in the target's AUDIT.md.

## 8. Scope limits and residual risk
- **Predecessor drafts.** [EP, DC, OC, AS, P3] were not audited. Only their facts as restated here were checked, and I completed every in-paper sketch myself.
- **Numerics are diagnostics on model data**, not proofs:
  - P = −√(2q) + 0.02q²;
  - P″ = 1 + |x|^{1+β₂};
  - a Kepler ellipse with e = 0.5;
  - test transforms on [0, 6].
- **No dynamical obstruction exists.** Proposition 12 isolates the signed estimate only. Whether transport allows such separated pulses is open, as the paper states (§8.3).
- **Smallness is non-effective** (ES-3).
- **The sharp threshold below β₂, the plain endpoint, Dini and C¹ remain open**, as stated.

## 9. Artifacts (in this directory)
- `blind/notes_blind_sdd.md`, `blind/scripts/s01–s09`, `blind/outputs/s01–s09` and `blind/BLIND_FREEZE.sha256` (digest eef05cc4…932d). These are frozen before unblinding.
- `unblinded/scripts/u01_chart_route.py` (9bf2964b…7e3f) and `unblinded/outputs/u01_chart_route.txt` (b52f9888…c5e5). Post-unblinding.
- `scratch/blind_timeline_sdd.log` (full timeline), `scratch/replay_reproduce.log`, `scratch/rebuild/`, and the four tree manifests `scratch/*_manifest_{start,end}.sha256`.
- `scratch/snapshot_signed_double_denom/`, the replay copy, unchanged.
