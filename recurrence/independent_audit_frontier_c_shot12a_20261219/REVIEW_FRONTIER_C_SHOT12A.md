# REVIEW — Frontier C · Shot 12A · `frontier_c_pure_star_launch_to_relaxation`

**Strict blind, hostile, full cross-model audit.** Auditor: Claude Opus 5.5 (`claude-opus-5-5`), working independently of the authoring pipeline.
Audit window: 2026-12-20T01:03:59Z – about 03:15Z UTC (19 December 2026 local, CST). The post-report target recheck ran at 03:14:00Z.
Target, read-only throughout: `recurrence/frontier_c_pure_star_launch_to_relaxation/`. The paper is a 24-page analytic draft with 17 numbered results, 49 numbered equations and 12 references.
Audit directory: `recurrence/independent_audit_frontier_c_shot12a_20261219/`. Every audit output is inside it.

---

## 0. Bottom line

* **No result is refuted. All 17 numbered results are verified exactly as stated.** The 17 results divide as 9 + 1 + 5, plus 2 that are split:
  * Nine results (Lemmas 1 and 4–6, Thm 2, Prop 3, Thm 10, Thm 16, Cor 17), the lower bound of Prop 7 and parts (5.3)–(5.4) of Lemma 9 use neither the spectral premise (R) = (1.4) nor any premise beyond the provisional project imports.
  * Thm 8 is conditional on its stated gap-mode premise.
  * Five results (Thms 11–13, Prop 14, Cor 15), the upper bound of Prop 7, part (5.5) of Lemma 9 and the bound (8.10) are conditional on (1.4) at k = 3/2, 2.

  The paper itself states every one of these conditions.
* **Counts:** **F 0 · SG 0 · LRG 0 · FS 0 · ES 6.** Five ES items were found blind and one more came from the metadata in Phase B. No mathematical defect was found.
* **Replay:** `sh verify/reproduce.sh --with-inputs` exits with rc = 0 in an isolated mirror of copies. It confirms 14/14 package hashes and 17/17 input hashes. The 771 exact and 137 numerical comparisons all pass, and every control is rejected. Two fresh serial three-pass builds are byte-identical to the archived PDF. A third, independent rebuild is `cmp`-identical to the **original** `paper/main.pdf`, and the final TeX log has 0 warnings.
* **Target integrity:** the END file list, SHA-256 values and stat records are byte-identical to START. The 17 original sibling inputs still match `verify/INPUTS.sha256`.
* **Rung 7:** claimed nowhere. It is stated as OPEN in STATUS, HANDOFF, AUDIT, milestone.json and on the last page of the paper.
* **Process:** no git command was run. No registry, handoff or git state was changed. No audit command wrote to `/tmp`.

## 1. Protocol actually followed

1. **START pin** (01:04:11Z). SHA-256 and stat (size, mtime, mode, inode) of all 15 target files, written to `hashes/START_*.txt`.
2. **Phase A, strictly blind** (01:04–02:51Z).
   * Only `paper/main.tex` was opened. It has 1887 lines and no `\input` or `\include`.
   * It was read in 8 chunks of at most 250 lines, with notes appended after each chunk (`blind/BLIND_NOTES.md`).
   * Ten fresh single-threaded scripts were run (`blind/scripts/s0…s9`). They used `python3 -B` and set `OMP`, `OPENBLAS`, `VECLIB`, `MKL` and `NUMEXPR` threads to 1, with `TMPDIR` inside the audit directory. Each script carries negative controls.
   * Final serial run (02:46:37–02:48:00Z): **297 PASS/CONTROL-OK lines, 26 of them negative controls, 0 FAIL, 0 CONTROL-BROKEN.**
   * 17/17 verdicts were recorded in `blind/BLIND_VERDICTS.md`.
3. **BLIND FREEZE** (02:51:12Z). The 27 files under `blind/` were hashed into `hashes/BLIND_FREEZE_SHA256.txt`; the manifest's own digest is stored in `.sha256`. After Phase B, `blind/` still matches the freeze (27/27 OK, `hashes/BLIND_RECHECK.txt`) and was never edited.
4. **Phase B, unblinded** (from 02:51:22Z).
   * Read STATUS.md first, then HANDOFF.md, milestone.json, verify/AUDIT.md, the rest of verify/*, PACKAGE.sha256 and INPUTS.sha256.
   * Built an isolated replay mirror of copies and ran the author replay serially.
   * Ran an independent rebuild and mutation tests, and checked the imports and metadata.
5. **END pin** (03:00:54Z), in the same format as START, followed by a byte-level comparison.

## 2. Finding classes and counts

The classes follow the project convention, as used in earlier `recurrence/independent_audit_*` reports. The blind-phase provisional taxonomy coincides with it.

| Code | Name | Definition | Blind | **Final** |
|---|---|---|---|---|
| **F** | Fatal | A stated result is false, or its proof fails in a way that cannot be repaired without changing the claim. | 0 | **0** |
| **SG** | Substantial Gap | A step is missing or invalid, and repairing it needs a genuinely new argument or a materially stronger hypothesis. | 0 | **0** |
| **LRG** | Local/Repairable Gap | A step is missing or invalid, and standard tools repair it without changing any statement. | 0 | **0** |
| **FS** | Formula Slip | A wrong constant, sign, exponent or index in a formula that does not change any stated result. | 0 | **0** |
| **ES** | Editorial/Scope Slip | A defect in notation, wording, metadata, citation or scope description that affects no mathematical content. | 5 | **6** |
| OBS | Observation | Not a defect. | 5 | 9 |

## 3. 17/17 result-by-result verdicts

Verdict codes:
* **V**: the statement and every checkable step are confirmed.
* **V-C(R)**: verified, conditional on (R) = (1.4) at k = 3/2, 2, which is imported from the computer-assisted [radial, Thm 1.1].
* **V-C(gap)**: verified, conditional on the stated gap-mode premise, which is supplied by [four, Thm 1] for 1 < k ≤ 1 + 10⁻⁴.
* **+I**: uses provisional project imports. Their interface was checked; they were not re-derived.

Page numbers come from the regenerated `build.log`. **No verdict changed after unblinding.**

| # | Result (label, page) | Blind verdict | **Final verdict** | Uses (1.4)? | Decisive blind checks (script) | Phase B confirmation |
|---|---|---|---|---|---|---|
| 1 | Lemma 1 `lem:price` p.2: d² = δ² + 𝒟(f(0)), δ ≤ d ≲ √δ, d ≍ δ on the cutoff class | V | **V** | no | D-identity; Bregman bound B ≤ C y^{1/k−1}(x−y)²; h^{3−k} integrability; √δ attainable. A wrong-power control grows like x^{1/4} (1.93 → 100 → 10⁴ up to x = 10¹⁶) (S1: 34 lines, 2 controls) | STATUS l.37 states the same orders |
| 2 | Theorem 2 `th:core` p.2: shrinking harmonic core, cB² ≤ Q_n(T) ≤ CB²T | V +I | **V +I** | no | Scales W = εη^{11/2}, B = √ε η⁴, T = c₀/(εη³), q = min(1, 4(k−1)); W√T = √c₀ B. The Abel correction reproduces G(u) − G(P_h) to 2.6·10⁻¹⁹. A **nonzero ℓ-mean adds about 2π log 2 per halving of η**, while the zero-mean C₂ of (2.4) stays bounded (−0.23 … −0.29) (S2–S5) | [ten, Lem 1] and [angle, Lem 11] exist with matching content. HANDOFF's W²T = c₀εη⁸ ~ δ¹⁰ and B²T ~ δ⁵ at q = 1 re-derived |
| 3 | Proposition 3 `prop:budget` p.4 | V | **V** | no | Necessity of ε ≲ Δη, η ≲ Δ and η^{4(k−1)} ≲ Δ; budget Δ^{1+9/q}; time exponent 13/q (S2) | The 255 exponent pairs in `exact.py` agree |
| 4 | Lemma 4 `lem:energy` p.5 | V +I | **V +I** | no | Defect identity; 7/12 interpolation W(J/B²)^{1/4}; strictness chain 3/4 → ‖U_{g₁}‖² ≤ 3/2 → ½·3/2 = 3/4 < 1; energy identity; confinement (S2, S5) | ES-5 refined (§4). [ten, Lem 11] is "Monotone rearrangement with a plateau", which matches its use at l.458 |
| 5 | Lemma 5 `lem:low` (3.5) p.7 | V +I | **V +I** | no | Shell sums O(1/L), O(1/L²); paired multiplier 2α²/(α² − ξ²); 7/8 → 15/16 (S5) | [angle, Lem 11] is "Approximation in the energy variable" |
| 6 | Lemma 6 `lem:res` (3.6) p.8 | V | **V** | no | ‖Y‖²/η ≈ 5.91–5.92 stays bounded. **Control:** a degenerate resonance blows up (17 → 41 → 157), so (3.2) is necessary (S5) | — |
| 7 | Proposition 7 `prop:benchmark` p.9 | lower bound V; upper bound V-C(R) | **same** | upper bound only | Time-reversal oddness; \|K̂₀\| < 1 off 0, with an order-2 zero; T d^{8/3} at T = C₀δ^{−2/3} equals C₀δ² (S6) | The STATUS row cites only the premise-free lower bound |
| 8 | Theorem 8 `th:gap` (4.1)–(4.2) p.10 | V-C(gap) | **V-C(gap)** | no (its own premise) | (4.2) is exact. It is a reindexing m → −m and also holds **without** evenness (difference 1.4·10⁻¹⁴). **Controls:** the wrong-phase mode (1.54) and the static test R₀Z (0.77) are rejected; the band control gives a minimum of 6·10⁻¹⁶ inside the band; \|𝒜a\|/δ = 0.975 and 0.9 (S6) | [four, Thm 1] gives a simple lowest positive gap frequency for 1 ≤ k ≤ 1 + 1/10000, which covers the paper's 1 < k ≤ 1 + 10⁻⁴. STATUS l.7 is accurate |
| 9 | Lemma 9 `lem:input` (5.3)–(5.5) p.11 | (5.3), (5.4): V +I; (5.5): V-C(R) +I | **same** | (5.5) only | Uniform-speed argument re-derived; exterior mass d^{2k/(k+1)} = o(d); the Casimir-primitive integrand equals the integrand of (1.3) to 2·10⁻¹³ (S2, S7). Refinement based on l.928–929: the signed bound gives (5.4), and only the empty exceptional set needed for (5.5) uses (1.4) | No metadata contradicts the refinement (HANDOFF l.30). [angle, Thm 10] is "Mean and fluctuation estimates" |
| 10 | Theorem 10 `th:realize` (5.6)–(5.8) p.12 | V (k = 3/2, 2) | **V** | no | Fixed-point map; ‖(1 − M₀)⁻¹‖ ≤ 4. A 60-digit Hölder–Taylor remainder satisfies ≤ \|t\|^{3/2}, with sup 1.000000 at k = 3/2 and 0.316228 at k = 2. **Control:** at k = 1.2 it grows 11.2 → 2.2·10⁴ (S7) | STATUS: "stationary comparison … independent of (1.4)" |
| 11 | Theorem 11 `th:early` (6.1)–(6.2) p.13 | V-C(R) +I | **V-C(R) +I** | yes | a_d ≤ d^{1/8}. The edge integral is uniform in d, with ratios 0.33–0.42 at k = 3/2 and 0.66–1.03 at k = 2. **Control:** at k = 3 it diverges (98.9 → 1.9·10⁹) (S7) | [levels, Thm 1] is "Scattering and prediction" |
| 12 | Theorem 12 `th:pure` (6.3)–(6.9) p.14 | V-C(R) +I | **V-C(R) +I** | yes | **Exact h_app cancellation** (sympy, arbitrary functions). **Control:** the uncorrected phase leaves exactly uχwD_s′∂_σB. Hardy constant 4 is sharp (near-extremal 3.5657; the constant-2 **control** is rejected). (6.7) identity holds. Causal inverse: Im ≥ 1.05·10⁻⁵ for Re z > 0 (**control** Re z < 0). Bootstrap maxima 1.16 and 0.97 (S8) | [seven, Secs 8–9] exist (12 sections) |
| 13 | Theorem 13 `th:cluster` (7.1)–(7.3) p.17 | V-C(R) | **V-C(R)** | yes (stated) | (7.1) ratio ≤ 6.23, against 5.2·10³ for an O(δ) **control**; (7.2) by Chebyshev; (7.3) mesh inclusion; **3α + b < 2/3 exact**, with **controls** at equality, above, and the 2α < 2/3-only case (S8) | "unconditional" appears nowhere in the package (O-2 resolved) |
| 14 | Proposition 14 `prop:pulses` p.18 | V-C(R) +I | **V-C(R) +I** | yes | Longest good component ≥ (1/d − NL)/(N + 1), minimum ratio 1.0051 over 3000 random placements (S8) | [levels, Thm 2] is "The energy of separated observations" |
| 15 | Corollary 15 `cor:sharp` p.18 | V-C(R) | **V-C(R)** | yes | Cutoff class Δ²(1 + C₀); margin window c_aΔ^{−1/2}; unrestricted class CΔ(1 + TΔ^{1/3}). **Control:** Δ² fails for the unrestricted class because d ~ √δ is attainable (S8) | STATUS table rows 3–4 match |
| 16 | Theorem 16 `th:criterion` (8.1)–(8.8) p.20 | V +I | **V +I** | no | d_eI·Ω − 1 is about 10⁻¹¹; the fixed-energy potential derivative −ΠY/Ω matches to 10⁻⁹. **The work formula (8.2) holds along an actual orbit in a moving potential to 1.46·10⁻⁹** (**control:** dropping −ΠY leaves a mismatch of 2.6). The polynomial argument (8.8) forces Y′ = H″ = H′ = 0, and zero-area **controls** force nothing. Kepler action is exact (S4, S9) | STATUS cites "(8.4)" for Thm 16, which resolves O-3 |
| 17 | Corollary 17 `cor:force` (8.9) p.22 | V +I | **V +I** | no | Logic of the force-only test 𝒱: P_P b_Q = P, and strict comparison then gives P = Q; the converse goes through (8.6). It selects the **force**, not the law (S9) | STATUS cites "(8.9)" for Cor 17 and says "(8.10) proves neither tail" |

**Conditionality.**
* No premise beyond the imports: L1, T2, P3, L4, L5, L6, the lower bound of P7, L9-(5.3)/(5.4), T10, T16 and C17.
* Conditional on (1.4): the upper bound of P7, L9-(5.5), T11, T12, T13, P14, C15 and the bound (8.10).
* Conditional on the gap mode: T8.

This split agrees with paper l.172 ("The core obstruction, gap implication, stationary construction and final selection criterion do not use it"), with STATUS l.35 and with HANDOFF l.33.

## 4. Findings (all ES; none affects a stated result)

| ID | Found | Location | Finding | Suggested repair |
|---|---|---|---|---|
| ES-1 | blind | §8, l.1474–1475 vs. l.1793–1797, (8.10) | §8 opens with "The following criterion uses neither (R) nor a time weight". That is true of Thm 16 and Cor 17, but the bound (8.10) applies (7.1), which needs (1.4). The paper's only marker is "at the stable indices" (l.1794), and the paper never defines that phrase. **Phase B:** HANDOFF l.47 and milestone l.14 use "the two stable indices" for k = 3/2, 2. STATUS l.49, HANDOFF l.18 and AUDIT l.19 scope (8.10) correctly ("proves neither tail", "no decay with starting time"). No metadata file claims that (8.10) is free of (1.4). | Replace "at the stable indices" with "under (1.4) at k = 3/2, 2". |
| ES-2 | blind | Bibliography, l.1856–1887 | The bibitem scope lists do not match the citations. [7] seven omits Secs 8–9 (cited at l.1213) and Sec 9 (l.919). [L] levels lists a Thm 13 that is never cited. [10A] ten and [11A] eleven list no result numbers, although Sec 6, Lem 1, Prop 2, Thm 3, Lem 4 and Lem 11 of ten, and Thms 8 and 14 of eleven, are cited. **Phase B:** all 20 cited numbers exist in the read-only sources and all 10 titles match, so the problem is confined to the lists. | Make each bibitem list exactly the cited items. |
| ES-3 | blind | Passim | Heavy symbol overloading, only partly flagged in the text: χ (bump / Schwartz cutoff / Ω_E/Ω), h (tag / static law / signed tag), D (generator / functional / A − D_s / shell parameter), R (Abel R(s) / remainder / premise), B (B_P / √ε η⁴ / 𝓑(σ, z)), W (energy scale / work W_u), S (time / free transport). | Rename or add a notation table. |
| ES-4 | blind | (5.2), l.845–857 | ζ is described as one "through a fixed neighborhood of the occupied energies". What "occupied" means (the stellar energies, using ∫h = O(d²) from the exterior price) is settled only in the proof of Thm 10. | Define "occupied" at (5.2). |
| ES-5 | blind, refined in Phase B | Lemma 4, l.437–482 | Lemma 4 cites only the pure-star 3/4 gap (3.4) of [ten, Lem 1]. **Phase B:** the argument as written takes the compactness limit at the pure star ("∫\|g₁\|²/p_* ≤ 2"), and that suffices whenever η → 0 along the contradiction sequence. For a sequence with η bounded away from 0 the limit well is P_η̄, and the cited lemma's second clause is needed: "7/8 works for all large i" for wells P_i → U_* (verified in the Shot 10A source, l.169–181). The import therefore covers the case, but the paper leaves the dependence implicit. | Add "(by the second claim of [ten, Lem 1] if η ↛ 0)". |
| ES-6 | **Phase B** (metadata) | HANDOFF.md l.24–31 | The table headed "Exact interface used here" lists Shot 10A as "Lemma 1, Proposition 2 and Lemma 4". The paper also uses [ten, Lem 11] as a proof input to Lemma 4 (l.458) and [ten, Sec 6] as the starting construction (l.237). The table likewise omits [angle, Sec 2] (l.847) and [seven, Sec 3] (l.1653) and [seven, Secs 8–9] (l.1213). Shot 4 v2 and Shot 11A are linked elsewhere in HANDOFF (l.47, l.18). [eleven, Thm 8] at l.175 is motivation only. | Complete the interface table. |

**Observations (not counted).**
* **O-1.** At l.810–813 the appeal to evenness for (4.2) is true but superfluous, since (4.2) is a reindexing that holds without evenness (S6 b′).
* **O-2.** The audit brief calls Thm 13 and Prop 14 "unconditional". The paper states both under (R) (l.1374, l.1428), and Phase B found the word in 0 package files. This is a wording issue of the brief, not a package overclaim.
* **O-3.** The brief's "(8.9)" for Thm 16 conflates two equations. The test of Thm 16 is (8.3)/(8.4) and (8.9) is Cor 17's 𝒱. The package uses the numbering correctly (STATUS l.49).
* **O-4.** Rung 7 is not claimed (§7).
* **O-5.** Twelve labels are never referenced. This is harmless.
* **O-6.** Strength of the author diagnostics (§6.3):
  * 302 of the 771 exact comparisons hold by construction or by arithmetic.
  * `check.py --package` checks the format of the INPUTS rows and that each link is in that set, but not that the inputs exist; their bytes are checked only by `--with-inputs`.
  * The paper (l.168–169) and AUDIT.md both state that the checks supply no proof input, so this is not a finding.
* **O-7.** Byte identity depends on `SOURCE_DATE_EPOCH = 1797638400`, `FORCE_SOURCE_DATE = 1` and TeX Live 2026; the PDF CreationDate is 2026-12-19 00:00:00 UTC. AUDIT.md states this dependence.
* **O-8.** (1.4) matches [radial, Thm 1.1] exactly in the radial sector. [radial]'s (sys) has weight w̃ = c_*k h^{k−1} = p_* and D = v·∇ₓ + ∇y·∇ᵥ = D_{U_*} with y = e₀ − U_*. Its space L²({h > 0}, dx dv/w̃) is Shot 12A's L²({E_* < e_c}, p_*⁻¹dz). Restricting (1.4) to the generator domain only weakens what is imported.
* **O-9.** Other sessions were writing elsewhere in `recurrence/` during the audit window, with no overlap with the target or its inputs (§8).

## 5. Focus items (a)–(g) of the brief

* **(a) Lemma 1.**
  * The identity d² = δ² + 𝒟(f(0)) with the exterior energy price (1.3) is exact.
  * The Bregman bound on the Casimir defect and the h^{3−k} chart integrability were checked independently.
  * Both orders, δ ≤ d and d ≲ √δ, are sharp, and the upper order is attained even with connected positivity and a negative margin.
  * **V.**
* **(b) Thm 2 and Prop 3.**
  * The whole exponent system was re-derived exactly: W, B, T, q, the horizon 1 + 4/q, the budget 1 + 9/q and the total 5/q at the horizon.
  * The Abel-corrected core C₁ and the **zero-ℓ-mean condition (2.4) on C₂ are essential, not decorative**: without (2.4) a logarithmic increment of 2π log 2 appears per halving of η.
  * Prop 3's necessity and attainment were checked.
  * **V +I / V.**
* **(c) Prop 7 and Thm 8.**
  * Prop 7's lower bound at fixed T₀ is premise-free. Its upper bound uses (1.4).
  * In Thm 8 the gap-mode duality (4.2) is exact.
  * Q_n(T) ≍ δ²T on T₀ ≤ T ≤ c/δ, so Q_n(c/δ) ≳ δ. This rules out any uniform infinite-time bound of order Cδ² for stars that have the gap mode.
  * **V (lower) / V-C(R) (upper); V-C(gap).**
* **(d) Thms 10–11.**
  * The Schauder fixed point P_s and the bound ‖(1 − M₀)⁻¹‖ ≤ 4 were checked.
  * The Hölder–Taylor remainder is uniform at k = 3/2, 2, confirmed at 60 digits. It fails at k = 1.2, which explains the index restriction.
  * Thm 11's edge integral is uniform at k = 3/2, 2 and diverges at k = 3.
  * **V; V-C(R) +I.**
* **(e) Thm 12 and Cor 15.**
  * The corrected clock h_app = 𝓑(−u(1 + χD_s), z) with χ = Ω_E/Ω cancels the secular static force **exactly**.
  * The Hardy step (6.7) has the sharp constant 4, and the causal inverse (6.8) has a positive imaginary part.
  * Cor 15 gives sup_{δ<Δ} Q_n(T) ≍ Δ² on the cutoff class through C₀Δ^{−2/3} and on the margin class through c_aΔ^{−1/2}. On the unrestricted class it gives only CΔ(1 + TΔ^{1/3}). A Δ² bound is impossible there, because d ~ √δ is attainable (control).
  * **V-C(R) +I; V-C(R).**
* **(f) Thm 13 and Prop 14.**
  * Both are under (1.4), as the paper states.
  * The all-origin bound (7.1), Chebyshev (7.2), the mesh and union bound (7.3) and the exact condition 3α + b < 2/3 were checked.
  * Isolated late pulses are compatible with all of these estimates (Prop 14).
  * **V-C(R); V-C(R) +I.**
* **(g) Thm 16, Cor 17, (8.9) and (8.10).**
  * The action/work identity (8.2) holds along a real orbit in a moving potential.
  * The polynomial argument (8.8) is sound on occupied legs of positive measure.
  * Thm 16's test is (8.3)/(8.4). Cor 17's 𝒱 in (8.9) selects the force only.
  * (8.10) is the RMS work bound C_K d²(1 + S d^{2/3}). It uses (7.1), and hence (1.4) (ES-1), and it gives the lag bound C_K d √(l(1 + l d^{2/3})) (S9 ratio ≤ 0.07). It gives no Cauchy tail, which is exactly what STATUS, HANDOFF and AUDIT say.
  * **V +I; V +I.**

## 6. Phase B: replay, rebuild and diagnostics

### 6.1 Requirement checklist

| Requirement | Result | Evidence |
|---|---|---|
| Isolated replay mirror | 15 package files and 17 inputs **copied** (`cp -p`) to `replay/recurrence/<same relative paths>`; each copy `cmp`-verified; no shared inodes | `unblinded/make_replay.{sh,log}` |
| `sh verify/reproduce.sh --with-inputs`, serial | **rc = 0**, 02:53:38Z–02:53:42Z (4 s). Log kept outside the package, because check.py requires a closed inventory | `unblinded/reproduce_with_inputs.{log,meta}` |
| 14 PACKAGE hashes | 14/14 OK on the replay copies; 14/14 OK on the **originals** at END | log; `hashes/END_PACKAGE_CHECK.txt` |
| 17 INPUTS hashes | 17/17 OK on the replay copies; 17/17 OK on the **originals** at END | log; `hashes/END_INPUTS_CHECK.txt` |
| 771 exact comparisons and their controls | "PASS 771 exact comparisons and 771 rejected controls". The regenerated log `cmp`-matches the archive inside reproduce.sh, and again as the mutation baseline | log; `hashes/hash_outputs.log` |
| 137 numerical comparisons and their controls | "PASS 137 numerical comparisons and 137 rejected controls". Each requires \|value − ref\| ≤ tol and \|value − wrong\| ≥ 20·tol | log; `verify/numerical.py` l.9–12 |
| 0 final TeX warnings | check.py PASS. An independent exact-pattern scan of the final `main.log` found 0 LaTeX, Package, Class or pdfTeX warnings, 0 over- or underfull boxes, 0 missing characters and 0 undefined/rerun messages. (A naive case-insensitive grep finds 6 package-banner lines from infwarerr and rerunfilecheck; they are not warnings.) For contrast, the first pass has 184 warning lines, chiefly undefined citations and references, as expected before an aux file exists; none remain from pass 2 on | `unblinded/independent_rebuild.log`, `unblinded/rebuild/` |
| Byte-identical 24-page PDF via `cmp` | reproduce.sh: two copies × 3 passes match the archive, and copy one matches copy two. Independent rebuild: `cmp` matches the **original** target `paper/main.pdf` (SHA-256 7699a025…). pdfinfo reports 24 pages and pdftotext gives 24 form feeds | log; `unblinded/independent_rebuild.log` |
| 17 results, 49 equations, 12 references, pages | "PASS 24 pages, 17 results, 49 numbered equations and 12 references". The page list is identical to the archived build.log | log |
| No stray `.replay.*`, `.work*` or `__pycache__` | none in the replay tree, none in the original target | §8 |
| Zero Rung 7 overclaiming | confirmed (§7) | — |

### 6.2 Mutation tests (on copies only; each mutant must be rejected by the package's own harness)

| Mutant | Rejected by | Message |
|---|---|---|
| exact: desired and control swapped in "horizon" | exact.py | `ArithmeticError: ('horizon', 101, 76, 101)` |
| exact: wrong Abel double integral | exact.py | `('Abel double integral', 1, 1/2, 1)` |
| numerical: sign of the rotating-tag term flipped | numerical.py | `('rotating tag', 0.05773, 0.05277, 0.05277, 1e-12)` |
| numerical: secular phase left uncorrected | numerical.py | `('corrected phase', −0.02456, 0.12992, 0.12992, 2e-08)` |
| build: a warning injected into the final log | check.py build mode | echoes the injected warning |
| build: wrong page for `th:pure` in the aux file | check.py build mode | `result sequence` |
| package: stray file added | check.py --package | `untracked, stale or missing package file` |
| package: STATUS.md changed by one byte | check.py --package | `changed local file STATUS.md` |
| input: CONTRACT.md copy changed by one byte | shasum -c on an INPUTS row | `1 computed checksum did NOT match` |

**9/9 mutants rejected.** All 4 baselines (exact, numerical, build, package) pass unmutated (`unblinded/mutation_tests.log`).

### 6.3 Strength of the author diagnostics (O-6)

The harness works as described and catches targeted corruption. Part of the exact suite, however, cannot fail for reasons of mathematics.
* **302 of the 771 exact comparisons are identities that hold by construction or by arithmetic**, whatever the manuscript says. They fall in 11 groups:
  * "zero angular mass" 32, "occupied polynomial" 25, "moving action" 25, "phase correction" 25;
  * "signed primitive" 120, "common well" 24, "static mass" 24, "inverse loss" 24;
  * "trace price", "sharp time" and "current time", 1 each.
* The other 469 are elementary but content-bearing: the exponent bookkeeping (255), the Abel Beta identities, the exact Hardy ratios, the oscillator chord, the oriented Bregman identity and the paired gap. They agree with the blind S2/S5 results.

This does not count as a finding, because the paper (l.168–169) and AUDIT.md both state that the finite checks supply no proof input.

## 7. Rung 7 and overclaiming scan

* "Rung 7 OPEN" appears in STATUS.md l.3 and l.51, HANDOFF.md l.3 and verify/AUDIT.md l.3.
* milestone.json l.7 reads "At k=3/2,2 the infinite-time quadratic estimate and Rung 7 remain OPEN", and l.16 reads "Rung 7 OPEN".
* The paper's last page (l.1846–1853) reads "Rung 7 remains open … Neither follows here. This analytic draft is pending independent mathematical review."
* `check.py` enforces these markers.
* "unconditional" appears **0** times in the package.
* The only "closes" claim (HANDOFF l.38) refers to the bootstrap inside Thm 12.
* milestone.json is `unfiled: true` with review status `pending`.

**No Rung 7 overclaim was found anywhere.**

## 8. Imports checked in Phase B (read-only sources, through the replay copies)

* **Numbering.** A simulation of amsthm numbering found all **20/20** cited result numbers in the sources. It covers shared counters, `[section]` numbering and appendices; the script is `unblinded/import_numbering.py` and its log is `unblinded/import_numbering.log`. The cited sections exist: seven has 12 sections, ten has 10 and angle has 11.
* **Titles.** All 10/10 bibitem titles equal the sources' `pdftitle`.
* **Scope of the key imports:**
  * [ten, Lem 1] "Radial gap": the 3/4 gap for every radial D in the pure star, for 1 < k < 7/2 (Shot 10A l.105), plus the varying-well 7/8 clause.
  * [four, Thm 1]: a simple lowest positive gap frequency for 1 ≤ k ≤ 1 + 1/10000.
  * [radial, Thm 1.1] (computer-assisted): there is no nonzero radial mode at real ω ≠ 0 at k = 3/2, 2, including the lower edge and internal band endpoints. This is exactly (1.4) (O-8). The paper adds that [seven, Sec 9, Prop 31, Thm 32] place the real-kernel mode in the generator domain; Prop 31 is "Which mode exclusion suffices" and Thm 32 is "Regularity of the boundary kernel", which matches.
* **Concurrent activity.** 937 paths in 25 other `recurrence/` directories changed during the audit window; they belong to other sessions (`unblinded/concurrent_changes_elsewhere.txt`). **None** is in the target or in any of its 9 input directories. The END check of the 17 original inputs passes.

## 9. Blind-vs-unblinded diff

| Item | Blind (frozen 02:51:12Z) | Unblinded (Phase B) | Change |
|---|---|---|---|
| 17 verdicts | 17/17 positive (V / V-C(R) / V-C(gap), ±I) | identical | **none** |
| Conditionality | the three-way split of §3 | paper l.172, STATUS l.35 and HANDOFF l.33 state the same split. The blind refinement that only (5.5) of Lemma 9 needs (1.4) is supported by l.928–929 and contradicted by no metadata | agreement |
| Counts | F0 SG0 LRG0 FS0 ES5 | F0 SG0 LRG0 FS0 **ES6** | +ES-6 (metadata, not visible blind) |
| ES-1 "stable indices" | undefined in the paper | project jargon for k = 3/2, 2 (HANDOFF, milestone); (8.10) is scoped correctly in the metadata | confirmed, still ES |
| ES-2 bibitem lists | mismatched | 20/20 numbers exist, 10/10 titles match | confirmed, list-only |
| ES-5 Lemma 4 | implicit varying-well dependence | the second clause of [ten, Lem 1] exists; the pure-star limit suffices when η → 0 | refined, still ES |
| O-2 "unconditional" | brief wording | 0 hits in the package | resolved: the brief's wording |
| O-3 (8.9) vs (8.4) | brief conflation | STATUS links "[Theorem 16, (8.4)]" and "[Corollary 17, (8.9)]" | resolved: the package is consistent |
| O-4 Rung 7 | not claimed in the paper | OPEN in every metadata file | confirmed |
| Imports | interface checked from the paper only | numbering, titles and scope checked in the sources; (1.4) equals [radial, Thm 1.1] | confirmed |
| Replay and build | not run blind | rc = 0, all PASS, PDF byte-identical, 9/9 mutants rejected | new evidence, no conflict |

## 10. START/END hash table (target files; START = 01:04:11Z, END = 03:00:54Z)

| File | Size (B) | mtime (UTC) | mode | inode | SHA-256 (START) | END = START | FINAL = START |
|---|---|---|---|---|---|---|---|
| `HANDOFF.md` | 9695 | 2026-12-19T20:38:05Z | `-rw-r--r--` | 218218835 | `fa66162f7a66a3ee286f285a0237da48fe5f4cffffabb4e157124ae3a925f521` | identical | identical |
| `PACKAGE.sha256` | 1154 | 2026-12-19T20:39:29Z | `-rw-r--r--` | 218219131 | `a522c8f2d1323833118d63df2e1e1538279b2ff5078b517d33feb99659973d09` | identical | identical |
| `STATUS.md` | 7224 | 2026-12-19T20:37:10Z | `-rw-r--r--` | 218218689 | `ff8ddc9c69f25e8fc37a9aee90d9042ed276ed7a105d3c1241eef9a721f2c68d` | identical | identical |
| `milestone.json` | 7796 | 2026-12-19T20:39:29Z | `-rw-r--r--` | 218219130 | `0b4b855e5390b20325994a41e6310aaf8b6e205df4ed5e68027262f0eefbb0e0` | identical | identical |
| `paper/main.pdf` | 470157 | 2026-12-19T20:36:22Z | `-rw-r--r--` | 218218110 | `7699a025067bcfc037fa66d47af18c40e29813e5dba52d2d5a2ae13ea4cd1827` | identical | identical |
| `paper/main.tex` | 92674 | 2026-12-19T20:36:20Z | `-rw-r--r--` | 218217240 | `84a08bcadcf9e6e62956331107fd8a5bc4913d2f0b32db09a107d91c2ebb5b0d` | identical | identical |
| `verify/AUDIT.md` | 7956 | 2026-12-19T20:39:09Z | `-rw-r--r--` | 218219040 | `ff8a05384227e45dcfab6a871518ebd3f9c58755113202cb908699427d8fdaa9` | identical | identical |
| `verify/INPUTS.sha256` | 1879 | 2026-12-19T20:32:13Z | `-rw-r--r--` | 218218020 | `d9a7f861c090efc9d80a125596cbdf21178a50349a3732f706d367c2a2e2970d` | identical | identical |
| `verify/build.log` | 850 | 2026-12-19T20:36:23Z | `-rw-r--r--` | 218218115 | `c653c47e38ee744320983776156b473b8eb9d43d8ede01051870ab15d685c85a` | identical | identical |
| `verify/check.py` | 6068 | 2026-12-19T20:36:20Z | `-rw-r--r--` | 218218111 | `054a484328a395fdd69b77134c4eb8258fd11a68853becddc1958cb91fa32674` | identical | identical |
| `verify/exact.log` | 1184 | 2026-12-19T20:36:23Z | `-rw-r--r--` | 218218018 | `1a84db5eff40f05842ea9671019c0db1a1c8bcbd0cc8a40e2eb2914445e55dbe` | identical | identical |
| `verify/exact.py` | 5315 | 2026-12-19T20:36:20Z | `-rw-r--r--` | 218217684 | `f21e168d207fcfa9a25cdb94591b2730a97e93f1ce736a119d1cc544d1c9ddb1` | identical | identical |
| `verify/numerical.log` | 486 | 2026-12-19T20:32:13Z | `-rw-r--r--` | 218218019 | `e9fd432ce49d8484070cc98888ee22d713ae17b67baa6b1967cb1494df038059` | identical | identical |
| `verify/numerical.py` | 5801 | 2026-12-19T20:32:13Z | `-rw-r--r--` | 218218017 | `ff0f0f1455a68111dde528a98dc24b45b20af304f141f277c1c0db80594d5bce` | identical | identical |
| `verify/reproduce.sh` | 1811 | 2026-12-19T20:33:04Z | `-rwxr-xr-x` | 218218113 | `694815d106b71a36f583a8b31272b9e635ed8366bd3052f4e4e88b6eb3967e24` | identical | identical |

START pinned 2026-12-20T01:04:11Z; END pinned 2026-12-20T03:00:54Z; post-report FINAL recheck 2026-12-20T03:14:00Z.
File lists (18 entries: 15 files and 3 directories): START = END = FINAL **byte-identical**. Every digest and every stat field (size, mtime to the nanosecond, mode, inode): **100% identical**.
Raw files: `hashes/{START,END,FINAL}_{SHA256,STAT,FILELIST}.txt`; byte comparisons in `hashes/END_COMPARE.log` and the final-recheck log.

## 11. UTC timeline

| UTC | Event |
|---|---|
| 2026-12-20T01:03:59Z | Session start; audit dir confirmed absent; target file names listed (15 files) |
| 2026-12-20T01:04:11Z | START SHA-256 + stat pinned (hashes/START_SHA256.txt, START_STAT.txt, START_FILELIST.txt) |
| 2026-12-20T01:04–01:27Z | Phase A blind reading of paper/main.tex in 8 chunks (1–250 … 1751–1887); notes appended per chunk |
| 2026-12-20T01:27Z | Blind scripts started (S0 structure census, S1 Lemma 1, S2 exponents) |
| ~01:35–02:33Z | S1–S9 written and run; harness defects fixed (S1 control, S4 quadrature, S6 control, S7 precision, S9 stencil/energies); v1 failure logs kept |
| 2026-12-20T02:33:43Z | S6 (v2 control) and S7 (60-digit (b)) rerun: PASS |
| 2026-12-20T02:46:37Z–02:48:00Z | Serial rerun of all blind scripts S0–S9 (logs/RUN_ALL.log): 297 PASS/CONTROL-OK, 26 controls, 0 FAIL |
| 2026-12-20T02:51:12Z | **BLIND FREEZE**: 27 files under blind/ hashed into hashes/BLIND_FREEZE_SHA256.txt (manifest sha256 77897022…686408f; *erratum, corrected in Phase B: this row first read "7789702…0d38", a transcription slip; the manifest and its .sha256 are both stamped 02:51:12Z, before this row was written at 02:51:20Z*) |
| 2026-12-20T02:51:22Z | **Phase B (unblinded) begins**: STATUS.md opened first |
| 02:51–02:53Z | HANDOFF.md, milestone.json, verify/AUDIT.md, check.py, exact.py/.log, numerical.py/.log, build.log, PACKAGE.sha256, INPUTS.sha256, reproduce.sh read; tool versions recorded |
| 2026-12-20T02:53:11Z | make_replay.sh v1 aborted safely: START_FILELIST's directory entries reached `cp` ("is a directory"); 0 files copied; empty mirror dirs removed; log kept as unblinded/make_replay.v1_FAIL.log |
| 2026-12-20T02:53:28Z | make_replay.sh v2: 15 package files + 17 pinned inputs copied with `cp -p` under replay/recurrence/, each `cmp`-verified against its original; no shared inodes |
| 2026-12-20T02:53:38Z–02:53:42Z | `sh verify/reproduce.sh --with-inputs` in the replay mirror, serial, log outside the package (unblinded/reproduce_with_inputs.log): **rc=0**, 4 s |
| ~02:54Z | Leftover scan: no .replay.*, .work* or __pycache__ in the replay tree or the original target; replay copies byte-identical before/after; audit tmp/ empty |
| 2026-12-20T02:54:47Z | Independent three-pass rebuild (unblinded/rebuild/): PDF `cmp`-identical to the ORIGINAL paper/main.pdf; regenerated build record identical to verify/build.log; final log 0 warnings by a precise scan |
| 2026-12-20T02:55:34Z | Mutation tests on copies: 9/9 mutants rejected by the package's own harnesses, 4 baselines pass |
| ~02:56–03:00Z | Metadata overclaim scan ("unconditional": 0 hits; Rung 7 OPEN in all four metadata files and the paper); import numbering 20/20 found; [ten, Lem 1] scope; [four, Thm 1]; (1.4) vs [radial, Thm 1.1] |
| 2026-12-20T03:00:54Z | **END pinned**: FILELIST, SHA256, STAT all byte-identical to START; ORIGINAL inputs 17/17 OK; PACKAGE 14/14 OK |
| ~03:01–03:04Z | Concurrent-change scan of recurrence/ (other sessions: 25 other directories, none overlapping target or inputs); bibliography titles 10/10; HANDOFF interface table (ES-6) |
| 2026-12-20T03:04:50Z | Outputs hashed (hashes/UNBLINDED_SHA256.txt 80 files, REPLAY_SHA256.txt 32 files); blind/ re-verified against the freeze, 27/27 OK |
| ~03:05–03:13Z | REVIEW_FRONTIER_C_SHOT12A.md drafted; abbreviation errata AE-1/AE-2 found and recorded; ES/conditionality counts re-checked |
| 2026-12-20T03:14:00Z | Post-report FINAL recheck of the target: FILELIST, SHA256, STAT identical to START; original inputs 17/17 OK; no stray files; audit tmp/ empty |
| ~03:15Z | Generated sections (hash table, timeline, evidence digests) filled by hashes/fill_review.py; review digest written to hashes/REVIEW_SHA256.txt |

(Copied by script from `TIMELINE_UTC.md`; local time is CST = UTC−6.)

## 12. Audit-side errata and harness defects (none is a paper defect)

* **AE-1 (frozen files, left unedited).** `blind/BLIND_NOTES.md` l.4 and `blind/BLIND_VERDICTS.md` l.4 abbreviate the main.tex SHA-256 as "84a08bca…9d08b0d". The correct digest is `84a08bcadcf9e6e62956331107fd8a5bc4913d2f0b32db09a107d91c2ebb5b0d`, as given in START, END and build.log. The underlying claim, that the file read blind is the START file, stands on the START/END pins.
* **AE-2.** The freeze row of `TIMELINE_UTC.md` first abbreviated the manifest digest as "7789702…0d38". It was corrected in place, with an erratum note, to `77897022…686408f`. The manifest and its `.sha256` are both stamped 02:51:12Z, which predates the timeline row.
* **AE-3.** `make_replay.sh` v1 (02:53:11Z) passed the directory entries of `START_FILELIST.txt` to `cp`, which aborted with "is a directory". No file was copied, and the empty mirror directories were removed. v2 copies regular files only. The v1 log is kept.
* **Phase A harness defects**, fixed before the freeze, with v1 logs kept in `blind/logs/`:
  * S1: the control was too weak; it was extended to x = 10¹⁶.
  * S4: tanh-sinh quadrature raised a ZeroDivisionError; switched to Gauss–Legendre.
  * S6: the v1 control wrongly claimed that evenness is necessary; it was replaced by two genuinely wrong variants, which gave O-1.
  * S7(b): the double-precision cancellation floor gave a spurious failure; redone at 60 digits.
  * S8: pre-run logic fixes.
  * S9: energies below the well minimum, and a 3-point stencil with O(h²) truncation error; replaced by 5-point stencils.

## 13. Process attestations

* **Git:** no git command was run by this audit. The repository status shown to the session was supplied by the harness.
* **Registry and handoff:** nothing was created or updated. The CLAUDE.md research-handoff step was not performed, per the explicit override.
* **Read-only target and siblings:**
  * They were only ever read, with the Read tool, `cp -p`, `shasum`, `cmp`, `stat` and `find`.
  * Once the mirror was built (02:53:28Z), every inspection of the target or its inputs used the replay copies, with three exceptions: the END pin, the `cmp` against the original PDF, and one copy of CONTRACT.md for a mutation test.
  * One earlier sibling audit report was read to take the definitions of the finding classes.
  * The END file list, SHA-256 values and stat records (size, mtime, mode, inode) are byte-identical to START (03:00:54Z), and so is the post-report recheck (03:14:00Z). Access times are not pinned, since any read may update them.
* **Temporary files:**
  * Every script and replay run pointed `TMPDIR` and `TMPPREFIX` inside the audit directory: either `tmp/`, which is empty at the end, or the run's own directory, which was later deleted.
  * No shell here-docs were used; scripts were written with the Write tool.
  * reproduce.sh kept its own `.replay.*` run directory and the HOME/TEXMF caches inside the replay package and deleted them. The independent rebuild's environment directory was deleted after use.
  * One read-only inspection used zsh process substitution, which runs over /dev/fd pipes on macOS.
  * `/private/tmp` contains no `zsh*` file. The entries there that are newer than the START pin are harness-managed (`/private/tmp/claude-501/…`, including other sessions) or belong to unrelated processes (`zeb_def_ipc_*`). No audit command wrote them.
* **Foreground and serial:** every run was in the foreground, with output redirected to logs inside the audit directory.

## 14. File index (audit directory)

* `REVIEW_FRONTIER_C_SHOT12A.md`: this report. Its digest is in `hashes/REVIEW_SHA256.txt`.
* `TIMELINE_UTC.md`
* `blind/`: **frozen**, 27 files. Contains `BLIND_NOTES.md`, `BLIND_VERDICTS.md`, `scripts/s0…s9`, `run_all.sh` and `logs/` (including `RUN_ALL.log` and three v1 failure logs).
* `hashes/`:
  * `START_*` and `END_*` (FILELIST, SHA256, STAT, PINNED_AT_UTC), plus `END_COMPARE.log`, `END_INPUTS_CHECK.txt` and `END_PACKAGE_CHECK.txt`;
  * `BLIND_FREEZE_SHA256.txt` with its `.sha256`, and `BLIND_RECHECK.txt`;
  * `UNBLINDED_SHA256.txt` (80 files) and `REPLAY_SHA256.txt` (32 files);
  * `pin_end.sh`, `hash_outputs.sh` and its log, `fill_review.py` and the final checks.
* `unblinded/`:
  * `make_replay.*`, `reproduce_with_inputs.{log,meta}` and `replay_pkg_{pre,post}_SHA256.txt`;
  * `independent_rebuild.{sh,log}` and `rebuild/`;
  * `mutation_tests.{sh,log}` and `mutation/`;
  * `import_numbering.{py,log}` and `concurrent_changes_elsewhere.txt`.
* `replay/recurrence/`: 32 copied files (15 package files and 17 inputs). The replay left no residue.
* `tmp/`: empty.

### Key evidence digests

| File | SHA-256 |
|---|---|
| `hashes/START_SHA256.txt` | `50e8724d4fbac9d9250c00c4925640225858ad7ca4c7e3d1f6b8fc1377a7fbf9` |
| `hashes/START_STAT.txt` | `608117ebf8a6ab604497a6403d1fc092f40ea1bb2d3a6a154c790762db6d874c` |
| `hashes/END_SHA256.txt` | `50e8724d4fbac9d9250c00c4925640225858ad7ca4c7e3d1f6b8fc1377a7fbf9` |
| `hashes/END_STAT.txt` | `608117ebf8a6ab604497a6403d1fc092f40ea1bb2d3a6a154c790762db6d874c` |
| `hashes/FINAL_SHA256.txt` | `50e8724d4fbac9d9250c00c4925640225858ad7ca4c7e3d1f6b8fc1377a7fbf9` |
| `hashes/BLIND_FREEZE_SHA256.txt` | `778970221e46cf03e270aebb75f4b0abd9a5258a2e971b8e5cd41ccfd686408f` |
| `blind/BLIND_VERDICTS.md` | `625d0b155d690c4d28abcf431d0f9bc9f3fdefba033f68ad10ffdb6251330f0b` |
| `blind/BLIND_NOTES.md` | `2d8d191e140522298dec5e05e73180809d6df6f29d81c35f4ce52331516e7ed3` |
| `blind/logs/RUN_ALL.log` | `f6559e9df3330e7895a0c971dea1835e7699466e6be59a226242badd5fd3b682` |
| `unblinded/reproduce_with_inputs.log` | `f7289add709208219ba88c12af7e8c766012baad0e15deff17f18c806628ce00` |
| `unblinded/independent_rebuild.log` | `6bd20fa70a7450a3ea270b5ff498128c408ff5171dbbc6ae340cc86fef474871` |
| `unblinded/rebuild/main.pdf` | `7699a025067bcfc037fa66d47af18c40e29813e5dba52d2d5a2ae13ea4cd1827` |
| `unblinded/mutation_tests.log` | `3a8d60bd53e23215b6f2d3f6d7e81426c81f9205465494b4013a728b4a5722ba` |
| `unblinded/import_numbering.log` | `6fc0e4f64772b7d2072a51bdfb4b3782928f7c4a2315c9e344e8c864875d5e6e` |
| `hashes/UNBLINDED_SHA256.txt` | `eb33c3c30201a277462453ec6f10ffe3cfb876c365a95a72380dbeb64ca8768f` |
| `hashes/REPLAY_SHA256.txt` | `a27713da6c5376bd1e48e9bf48b93daae2b6e527a9d570cd886fc85c38fd48c6` |

`unblinded/rebuild/main.pdf` has the same digest as the target's `paper/main.pdf` (`7699a025067bcfc037fa66d47af18c40e29813e5dba52d2d5a2ae13ea4cd1827`): **equal**.
