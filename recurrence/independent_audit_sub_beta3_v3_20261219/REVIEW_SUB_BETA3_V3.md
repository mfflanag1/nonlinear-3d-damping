# REVIEW_SUB_BETA3_V3: targeted v3 closure and regression audit

**Target.** `recurrence/alltime_rigidity_sub_beta3_v3/`. This is Paper 4B v3: exterior shell rigidity for every β > 0, with modulus ϖ(h) = [log(e+1/h)]^{-100000} and **zero cap**. It has 29 pp., 12 numbered results and 61 labelled equations.
**Reference report.** `../independent_audit_sub_beta3_v2_20261219/REVIEW_SUB_BETA3_V2.md`. It recorded 0 F, 0 SG, 5 LRG, 0 FS, 2 ES and 10 OBS.
**Scope of this audit.** It does two things:
- it checks that LRG-1…5 and ES-1…2 are closed;
- it checks for regressions anywhere in the v2→v3 diff: statements, numbering, constants, the zero-slack corner, the threshold, the package and the replay.

It is not a fresh blind re-audit of the unchanged parts of the proof. Those carry the v2 verdicts, and v3 leaves them unchanged apart from renames (§5).
**Date.** 2026-12-19/20 UTC. The audit ran entirely offline and single-threaded. The target and every sibling directory were treated as read-only; START and END hashes are byte-identical (§12).

---

## 1. Verdict

**All five v2 local rigor gaps (LRG-1…5) and both v2 exposition slips (ES-1, ES-2) are closed in v3.** Each closure is rigorous at the level the v2 report asked for. I re-derived each one by hand and checked each with independent numerics on a different toolchain, including negative controls.

The v3 diff introduces:
- no new gap of any severity;
- no sign or constant slip;
- no weakened statement.

Theorem 1, Corollary 12 and four lemmas are byte-identical to v2. The other six result statements differ only by the ES-1 renames, plus the ES-2 clarification in Lemma 4, which states the claim more precisely. All 73 numbered labels (12 results and 61 equations) keep their order and their numbers.

The zero-slack corner κ = 3/2 at ν = 1/4, the T-power margins 1/10, 1/50 and 1/75, the depth ledger 199 ≤ 220 with margin 780, and the threshold requirement 20000 log L ≤ L/2 are all unchanged. All four are stated explicitly in the text and pass exact arithmetic.

The package replays exactly. `sh verify/reproduce.sh --with-inputs` on an isolated mirror exits 0 on the recorded toolchain, and:
- 21/21 package hashes and 85/85 input hashes verify;
- 49 author mathematical controls and 5 warning controls are rejected;
- 16/16 auditor tamper controls are rejected;
- the final TeX log has 0 warnings;
- the PDF is byte-identical under `cmp`.

The scope stays honest. General Dini gradients, bare C¹, rigidity in a connected stellar interior and Rung 7 are stated **OPEN** in the paper (L1089) and in all four documents. The receipt stays unfiled and pending.

### Final counts (legend in §2)

| | F | SG | LRG | FS | ES | OBS |
|---|---|---|---|---|---|---|
| v2 report | 0 | 0 | 5 | 0 | 2 | 10 |
| **v3 (this audit)** | **0** | **0** | **0** | **0** | **0** | 13 (non-defects) |

**Paper 4B v3 therefore meets the 0 F / 0 SG / 0 LRG / 0 FS / 0 ES lock criterion.** The OBS remarks are not defects:
- v2 OBS-1…9 and OBS-P1 carry over;
- OBS-N1 covers residual cosmetic notation;
- OBS-N2 notes that the explicit L inequality is necessary but not sufficient, which the paper already says;
- OBS-N3 is an erratum to the v2 *report*'s threshold value.

**Calibrated bottom line.** The result remains **purely qualitative**. The constants are astronomical (OBS-1), there is no effective ε₀, and the diameter corner has zero slack (OBS-6). This audit certifies the v3 closures and the absence of regressions. It does not file, submit or certify anything beyond this, and it changed no file outside its own directory.

---

## 2. Severity legend (as fixed by the v2 report)

| Code | Meaning |
|---|---|
| F | Fatal: the claimed result is false or the proof cannot be repaired locally |
| SG | Substantive gap: a missing argument that needs new mathematics |
| LRG | Local rigor gap: a correct step that is under-justified on the page and needs a displayed inequality or a few sentences |
| FS | Formula or sign slip: a wrong formula, sign, constant or exponent |
| ES | Exposition slip: notation or wording that impedes refereeing without affecting correctness |
| OBS | Observation or fragility remark; not a defect, not counted against the lock |

---

## 3. v2 → v3 closure table

Line numbers refer to v3 `paper/main.tex` (sha256 `08a5c7a5…1acf`) and pages to v3 `paper/main.pdf`. The full diff is in `diffs/main_tex.diff`.

| v2 item (v2 location) | v2 request | v3 change (location) | Auditor verification (by hand) | Independent evidence | Verdict |
|---|---|---|---|---|---|
| **LRG-1** Lem 7 backward estimate in compressed prose (v2 L673–717) | One displayed inequality quantified over (history, v_s, τ_s) | **L714–725, p. 18.** The active projection is replaced by 𝔟_{ξ_j}X_{n_j}(τ_j), "a measurable array, continuous in frequency" (L714). "Fix any continuation history 𝔥", with dπ(𝐯) = ∏dv_s/W (empty product mass 1). The suffixes are Y_j = \|X\| and Y_s = 𝓛_{ξ_s,I_s(𝐯)}Y_{s+1}. The display holds **for every 0 ≤ s ≤ j and every n_s**: sup_τ∫Y_s dπ ≤ ∫sup_τ Y_s dπ ≤ (∏_{i=s}^{j−1}CAL^{27}𝔟_{ξ_i}d^{1/4})∫(k^{j−s}X^#(𝐯))_{n_s}dπ. The matrix power is the identity at s=j; then Minkowski with L^{28} and ∫‖X(𝐯)‖_α dπ ≤ 1. | Downward induction on s. Edge s uses (ξ_s, I_s), consistent with the history product. Continuity in frequency makes the supremum measurable, which justifies Fubini (sup∫ ≤ ∫sup). Extra pole copies are bounded by \|ν_i\|/\|𝒟_i\| ≤ T and δ\|m₀\|/\|𝒟_i\| ≤ δ\|m₀\|W ≲ T√d. The per-step exponents give 27+1+170+1 = 199 (L725). No d^ε is hidden at κ=3/2. | `numerics_lrg.log`: LRG-1 (i) Fubini step, (ii) suffix bound for all s (max ratio 1.000), (iii) Minkowski and matrix norm, and the identity at s=j all PASS. ‖k‖ ≤ 2R_N and ‖W⁻¹kW‖ ≤ 3R_N hold for N ≤ 400 (max 0.770 of the bound). Negative controls: a τ′-non-uniform kernel breaks the bound (ratio 17.2), and X(τ₀) in place of X^# fails (0.000 vs 3.078). Tamper **T07** (display altered, package re-sealed) is rejected by the author ledger's source anchor. | **CLOSED** |
| **LRG-2** Lem 4 numerator-modulus increment in one paragraph (v2 L259–271) | Split into three displayed increments | **L277–288, p. 7.** It uses x = Q on each leg, so B(x) is fixed. With h = \|b′−b\| < d/4, η = h/d and M_m = εd‖B‖_∞/\|m\|, it displays Δ_measure ≲ M_m(√η+η+√h), Δ_phase ≲ M_m min(2,\|m\|√η) ≲ M_m\|m\|^{1/4}η^{1/8} and Δ_coefficient ≲ M_mϖ(√η) ≲ M_mϖ(η). "The first line includes the parts outside the overlap." The arcsine densities differ in L¹ by O(√η), w by O(η), the multipliers by O(h) and the inverse twist by O(√h). Conventions dϖ(h/d) ≲ ϖ(h) and η^{1/8} ≲ ϖ(η) give a C^{0,ϖ}_y bound of Cε\|m\|^{−3/4}‖B‖, which is summable. The case h ≥ d/4 uses the pointwise bound. | The L¹ difference of the two arcsine densities is **exactly** (4/π)·arcsin√(η/(1+η)) = O(√η). The clipped output angle handles q ∈ (b,b′). min(2,x) ≤ 2^{3/4}x^{1/4}, with equality at x=2. Σ_m\|m\|^{−1}\|m\|^{−3/4} = 2ζ(7/4) < ∞. | Sup ratio/√η = 1.2732 → 4/π, with an mpmath 50-digit cross-check. The angle ratio is 2.0000. 2^{3/4} is sharp at x=2, and both negative controls are detected. log sup η^{1/8}/ϖ = 1.2592·10⁶ and log sup dϖ(h/d)/ϖ(h) = 3.4722·10⁵ are finite but astronomical (OBS-1). Both Dini integrals are finite; a non-Dini control diverges. The rough-B (Weierstrass, Hölder 0.05) numerator increment stays ≤ 0.010 of the bound for m ≤ 64. Phase-line negative control: slope 0.250, so the \|m\|^{1/4} factor is necessary. Fixed-θ negative control: slope 0.084 < 1/8, so the leg variable x = Q is necessary. | **CLOSED** |
| **LRG-3** (4.13) tail \|i\| > T^{10}: "Sobolev on unit bands" sketched (v2 L400–414) | One sentence with the unit-band Sobolev inequality | **L420–427, p. 11.** "On every unit band" the fundamental theorem of calculus, applied to \|F\|² from a point at or below the band mean, gives sup_{𝒰_j}\|F\|² ≤ ∫_{𝒰_j}(\|F\|²+2\|F\|\|F′\|). Summing, then Cauchy–Schwarz and Plancherel with ‖tX‖ ≤ T‖X‖, gives ‖(sup_{𝒰_j}\|X̂\|)_j‖_{ℓ²} ≲ √T‖X‖. This is applied to the tail, whose L²_τ bound is O(T^{−4}). | Correct. The auditor's derivation gives the explicit constant 2π(1+2T); the paper writes ≲. The tail is in fact O(T^{−5}); the stated O(T^{−4}) is conservative. The resulting √T·T^{−4} term is negligible for large L (see OBS-N2 for how large). | The band inequality holds on 1080 unit bands (9 signals, T ∈ {20, 80, 200}). Σ_j sup² ≤ 2π(1+2T)‖X‖², with max (Σsup²)/(T‖X‖²) = 0.654. Negative controls: sup\|F\|² ≤ ∫\|F\|² alone fails (416.8 vs 62.5), and the pure-tone ratios 27.2, 100.2, 398.4 show √T cannot be improved to T^{0.4}. | **CLOSED** |
| **LRG-4** §9 vanishing of the Cauchy arcs asserted in one sentence (v2 L999–1019) | State the arc estimate | **L1033–1045, pp. 27–28.** "Close the positive term below in the y-plane and the negative term above. Only the first encloses y = ω − iρ." On y = ω + Re^{∓iθ} with R > 2ρ: \|dy\|/\|ρ+i(ω−y)\| ≤ 2dθ and \|Re(±ρ+iy)\| ≥ ρ. Lemma 4 then bounds each arc by CAL∫_0^π log(2+⟨ω+R cos θ⟩/ρ)/⟨ω+R cos θ⟩ dθ = o(1). "The integrand is uniformly bounded and tends to zero except at π/2." | The residue at y = ω − iρ reproduces 𝓗_{2ρ+iω}. The upper closure encloses no pole. The arc geometry is elementary. The majorant goes to zero by dominated convergence. The (9.7) algebra and the jump kernel 2ρ/(ρ²+X²) re-derive. | Model F with logarithmic branch points: the full formula holds (rel. err. 1.79·10⁻¹⁰). The **positive term alone = F(2ρ+iω)** (\|diff\| 5.3·10⁻¹⁴) and the **negative term alone = 0** (3.1·10⁻¹⁶); these replace the ill-posed v2-style sign-flip test (§9). The arc geometry holds for R ∈ [10, 10⁴]. Both arcs decay as 2.32 → 2.0·10⁻³, and the majorant as 0.451 → 2.6·10⁻⁴. Negative controls: the wrong target, a kernel with its pole in the upper half-plane (it gives −2.1974−2.3453i vs 2.1974−2.3453i), and cB⁻ in (9.7) are all detected. Tamper **T06** (arc estimate removed, re-sealed) is rejected. | **CLOSED** |
| **LRG-5** Lem 2 Schauder compactness and continuity asserted (v2 L169) | One sentence | **L169, p. 4.** Arzelà–Ascoli gives relative compactness in C². The C^{2,ϖ} norm is lower semicontinuous under C² convergence, because difference quotients pass to the limit before the supremum. So the closed ball is C²-compact and convex, and Schauder applies. | Standard and correct. Lower semicontinuity, not continuity, is the right property. | The seminorm of the limit (0.6117) is at most the liminf of the sequence (1.347…1.463). The negative control shows the seminorm is **not** C²-continuous (a gap of 0.846 while sup\|W_j″−W″\| → 0.03). | **CLOSED** |
| **ES-1** Residual symbol overloading: K, J, v, j, s, r, T, h/n_h, φ, λ, e | Rename | Every overload is renamed (table below). HANDOFF.md carries a notation table whose equation references (𝒦_z in (3.3), Γ_ξ in (5.1), ℳ in (6.8), t′ in (8.1)) agree with build.log. | Read at every changed region. No formula is ambiguous; residual cosmetic echoes → OBS-N1. | `structure_check.log`: the stale-symbol scan has **0/24** categories firing on v3. The negative control (v2 scanned as if v3) fires **24/24**. A census of all new symbols is given. | **CLOSED** |
| **ES-2** Lem 4 "both inverse norms" ambiguous | Name the two half-planes | **L270, p. 7.** "‖(1−𝒦_z)^{−1}‖_{𝒴→𝒴} ≤ 2 uniformly on each of the half-planes Re z>0 and Re z<0." | This is a Neumann series from ‖𝒦_z‖ ≤ 1/2. The statement is more explicit, not weaker. | ‖K‖ ≤ 1/2 implies ‖(1−K)⁻¹‖ ≤ 2 on 200 random operators. Negative control: K = 0.6I gives 2.5. | **CLOSED** |

**ES-1 rename map, verified in every occurrence.**

| v2 | v3 |
|---|---|
| operator K_z / geometric K_ξ / product K | 𝒦_z / Γ_ξ / ℳ (block K kept) |
| J₀, 𝒥_j | 𝔍, 𝒰_j |
| v (input / shift / data / interval parameters) | X / ϑ / g(t′) / u₀, u₁ (thresholds v_s kept) |
| j (harmonic / time superscript) | m / t′ |
| s (exponent / resolvent real part) | 𝔰 / ρ |
| r (narrow width / Re-width / pole index) | r_∘ / r_z / i |
| T(R,z) | 𝒯 |
| h (smoothing lengths), n_h | h_m, h_D; ℓ_* |
| φ (Lemma 2) | Φ_0 |
| λ (width exponent) | λ_H |
| e (Euler / e_m, e_h / derivative order) | \mathrm e / e_{0,h_D} / δ_* |

---

## 4. 12/12 result regression table

The v2 verdicts come from the v2 report §3. The statement diff comes from `logs/structure_check.log` (token diff of each environment, v2 → v3).

| # | Result (label, v3 line) | v2 verdict | v3 statement vs v2 | Proof changes in v3 | v3 verdict |
|---|---|---|---|---|---|
| 1 | Thm 1 `th:shell` (L89) | SOUND | **byte-identical** (also enforced by the replay "theorem text" check; tamper T08 rejected) | LRG-3 (L420–427) and LRG-4 (L1033–1045) are in its proof; §6 corner Remark is byte-identical | **SOUND** |
| 2 | Lem 2 `le:proj` (L140) | SOUND | **byte-identical** | LRG-5 (L169); φ → Φ_0, T(R,z) → 𝒯 | **SOUND** |
| 3 | Lem 3 `le:abel` (L174) | SOUND | **byte-identical** | renames only | **SOUND** |
| 4 | Lem 4 `le:res` (L259) | SOUND | renames (𝒦_z, v→ϑ, s→𝔰, r→r_z) and the ES-2 clarification; ω = Im z and r_z moved from the display into the text | LRG-2 (L277–288), ES-2 (L270) | **SOUND** |
| 5 | Lem 5 `le:nest` (L306) | SOUND | e → \mathrm e only | renames only | **SOUND** |
| 6 | Lem 6 `le:jump` (L458) | SOUND | j → m (harmonic) only | renames only | **SOUND** |
| 7 | Lem 7 `le:walk` (L572) | SOUND | J₀ → 𝔍 only | LRG-1 (L714–725); depth margin 780 unchanged (L729) | **SOUND** |
| 8 | Lem 8 `le:gzero` (L781) | SOUND | **byte-identical** | h → h_D renames | **SOUND** |
| 9 | Lem 9 `le:meanmass` (L795) | SOUND | **byte-identical** | renames only | **SOUND** |
| 10 | Lem 10 `le:variation` (L949) | SOUND | j → t′, v → ϑ only | renames only | **SOUND** |
| 11 | Lem 11 `le:shear` (L983) | SOUND | r → r_∘ only | renames only | **SOUND** |
| 12 | Cor 12 `co:fil` (L1054) | SOUND | **byte-identical** (replay "corollary text" check) | none | **SOUND** |

**Equation regression.**
- All 61 equation labels are present, in the same order and with the same numbers. The replay requires the v3 build.log number map to equal the pinned v2 map, and tamper T15 is rejected.
- 37/61 are byte-identical. The other 24 differ only by the ES-1 renames (token list in `structure_check.log` §"LABELLED EQUATIONS").
- Numbered display structure: (49 single, 12 align rows) in both versions.
- Starred numbered environments: 0.
- The rebuilt PDF has exactly 61 right-margin equation tags, equal as a set to build.log (`logs/rebuild_cmp.log`).
- Results are numbered 1…12 consecutively.

---

## 5. Zero-slack corner, margins and threshold (`logs/ledger_v3.log`, 45/45, exact rationals)

| Quantity | Exact check | v3 text location |
|---|---|---|
| Corner 2−2ν ≤ κ ≤ 1+2ν | At ν = 1/4 the interval is [3/2, 3/2], so κ = 3/2 is unique. It is feasible iff ν ≥ 1/4. **Any d^{−ε} loss is infeasible** (ε = 10⁻⁶). | Remark "The unique diameter balance" (L768–769), **byte-identical to v2**. AUDIT.md L17 and HANDOFF.md L32 ("zero slack") |
| (6.6) | d^{1/4}√(T/P_D) with P_D = Td^{3/2}/L³ gives L^{3/2}d^{−1/2}; exponent 1/4 − 3/4 = −1/2 | L551, L615 |
| (6.10)→(6.2) | 1/4 − 5/2 + 3/4 = −3/2 | unchanged |
| T-power margins | u − 1/2 = 1/10; (1−u)/2 − 9/50 = 1/50; 9/50 − 1/6 = 1/75 | L1087 (unchanged), L354 |
| Depth ledger | 27+1+170+1 = 199 ≤ 220; λ_T = 20000 > 19220, margin **780** | L725, L729 (tamper T13: 199→198 rejected) |
| Gevrey and choices | ((p+δ_*)!/δ_*!)² ≤ (L+1)^{2p} for p ≤ L, failing at p = 3L; (2j+1)!! ≤ (3L)^j | unchanged |
| **Threshold** | 20000 log L ≤ L/2 ⇔ L ≥ L* = **526 998.088** (mpmath root, `logs/L_threshold_exact.log`), so the smallest integer is **526 999 ≈ 5.27·10⁵**; at that L, A ≤ e^{1−L} gives log₁₀A ≤ −228 872 | Remark "Size of the threshold" (L101–102), **byte-identical to v2**. It says: "The smallness threshold is qualitative… The proof also takes L … so large that 20000 log L ≤ L/2. We give no effective value of ε₀." Also L345: "we may take L arbitrarily large by reducing ε₀". |

**Consistency.** The corner and the threshold are consistent between v2 and v3: both remarks are byte-identical, and every v3 change is downstream of them and introduces no d^ε or log-power loss. The threshold is stated explicitly as an inequality. The numeral 5.27·10⁵ itself does not appear in the v3 paper or documents (0 literal occurrences). It is determined by the inequality and is recorded here and in the pinned v2 report; see OBS-N2 and OBS-N3.

---

## 6. Independent numerics (`scripts/numerics_lrg.py`, `logs/numerics_lrg.log`)

- **Toolchain.** The checks ran on a different toolchain from the author's: miniforge Python 3.10.14 with numpy 2.2.6, scipy 1.15.3 and mpmath 1.3.0. They used `python3 -B` with OMP/OPENBLAS/VECLIB/MKL/NUMEXPR_NUM_THREADS=1 and TMPDIR inside the audit directory.
- **Final result.** **25/25 checks pass and 14/14 negative controls are detected** (run 3). Every changed inequality or constant in LRG-1…5 and ES-2 has a positive check and at least one negative control, as listed per item in §3.
- **Structure check.** `scripts/structure_check.py` passes all checks: 73 labels, 12 environments and 61 equations; 0/24 stale categories on v3 and 24/24 on the v2 negative control.
- **Ledger.** `scripts/ledger_v3.py` passes 45/45.

---

## 7. Package, isolated replay, rebuild

| Check | Result | Log |
|---|---|---|
| Direct `shasum -a 256 -c PACKAGE.sha256` (real tree, read-only) | **21/21 OK**; START digests equal the PACKAGE entries for all 21 | `direct_package_check.log`, `start_vs_package.log` |
| Direct `shasum -a 256 -c verify/INPUTS.sha256` | **85/85 OK** (62 inherited, 22 v2 package files, plus the v2 REVIEW) | `direct_inputs_check.log` |
| Isolated mirror `replay/` (same recurrence/-relative layout) | 22 package files and 85 inputs copied with SHA-256 verified on every source and every copy; no symlinks | `replay_copy.log` |
| `sh verify/reproduce.sh --with-inputs` on the mirror, foreground, serial | **exit 0**, 5 s. Python 3.15.0, pdfTeX 3.141592653-2.6-1.40.29 (TeX Live 2026), pdfinfo/pdftotext 26.02.0, all identical to build.log; 0 "Toolchain" notices. Inventory and receipt agree (21) before and after; read-only context agrees (85). The v1/v2 label order, 73 v2 numbers, and Theorem 1 and Corollary 12 statements match. ledger, windows, chain, matrix and intervals all reproduce byte-identically. 65 rational checks, 27 budget rejections, 2 embedding rejections and 54 source anchors pass. **49 mathematical controls rejected.** **Final TeX log clean**; **5 warning controls rejected**; 29 pages, 12 results, 61 equations; PDF byte match with sha256 `41305077…899e`. | `replay_with_inputs.log`, `toolchain.log` |
| Stray scratch after the replay | **none** (`.replay.*`, `.work*`, `.make`, `__pycache__`, `*.pyc`) in the mirror or in the real target | `stray_scratch_after_replay.log` |
| Independent rebuild (separate copy, `build.sh $PWD/.make`) | exit 0; **`cmp` IDENTICAL** to `paper/main.pdf`; 0 warnings and 0 over/underfull boxes in pass2, pass3 and main.log; 29 pages; 61 PDF equation tags equal the build.log set; work copy removed | `rebuild_cmp.log` |
| Documentation page links | 14/14 STATUS/HANDOFF page links land on the right PDF page, including the five new LRG anchors (p. 4, 7, 11, 18, 27) | `doc_page_links.log` |

### Auditor tamper controls (`scripts/tamper.py`, `logs/tamper_controls.log`)

Each case ran on a fresh copy of the mirror. Where a mutation targets a deeper check, the copy was re-sealed: PACKAGE.sha256 and the receipt's evidence hashes were recomputed so that only the targeted check can fire. Each copy was then replayed, checked for stray scratch, and deleted. **16/16 REJECTED** with the expected diagnostic, exit 1 and 0 stray files.

| # | Mutation | Rejected by |
|---|---|---|
| T01 | PDF byte flip | `digest mismatch paper/main.pdf` |
| T02 | Unlisted file | `inventory mismatch` |
| T03 | Symlink inside package | `unexpected symlink inside package` |
| T04 | Modified sibling input (v2 REVIEW) | `upstream changed …REVIEW_SUB_BETA3_V2.md` |
| T05 | Receipt `unfiled: false` (re-sealed) | `receipt scope` |
| T06 | LRG-4 arc estimate removed from TeX (re-sealed) | ledger `source \|dy\|/\|\rho+\ii(\omega-y)\|\le2\,d\theta` |
| T07 | LRG-1 display `k^{j-s}` → `k^{j}` (re-sealed) | ledger `source k^{j-s}X^\#(\mathbf v)` |
| T08 | Theorem 1 `0<β≤1` → `0<β<1` (re-sealed) | `theorem text` (v2 verbatim check) |
| T09 | build.log pages 29 → 28 (re-sealed) | `build record mismatch` |
| T10 | Pinned v2 number map altered, full hash chain re-pinned | `v2 number map` |
| T11 | Missing pinned input | `FileNotFoundError …REVIEW_SUB_BETA3_V2.md` |
| T12 | Forged intervals.log (re-sealed) | `replay mismatch intervals` |
| T13 | TeX depth exponent 199 → 198 (re-sealed) | ledger `source 27+1+170+1=199` |
| T14 | Forged matrix.log (re-sealed) | `replay mismatch matrix` |
| T15 | Equation number 9.7 → 9.8 in v3 build.log (re-sealed) | `v2 number map` |
| T16 | Undefined reference `eq:circlz` (re-sealed) | build.sh final-log scan: `Reference 'eq:circlz' on page … undefined` |

---

## 8. Scope and overclaim scan (`logs/overclaim_scan.log`)

- **Strong-claim scan.** I searched for solve, resolve, settle, damping proved, unconditional, submitted, accepted, published, certify, establishes. Over main.tex, STATUS, HANDOFF, AUDIT and milestone.json this gives **0 genuine hits**; the only match is "let z solve P′(z)=2E", which is mathematics.
- **Paper (L1089).** "Bare C¹, arbitrary Dini gradients, rigidity in a connected stellar interior and the broader Rung 7 question remain open here." It also says the theorem "gives no damping statement for general data" and "We make no assertion for arbitrary Dini gradients" (L100). The amplitude lower bound "does not assert unbounded growth" (L1071).
- **STATUS, HANDOFF, AUDIT and milestone.json.** Each states that Dini, bare C¹, the connected interior and Rung 7 are **OPEN**. Each says independent review of v3 is pending, the receipt is "local, pending and unfiled", "No filing, submission or independent certification of v3", and "publication_target: Undecided".
- **Verdict.** The scope is honest.

---

## 9. Transparency: corrections to the auditor's own scripts

None of these corrections concerned the paper. Every earlier log is kept.

| Run | Issue (auditor-side) | Correction |
|---|---|---|
| structure_check run 1 (`…_run1_falsepositives.log`) | 3 false positives: a nested `\\` in `cases` counted as an align row (62 rows instead of 61); Lemma 2's integration variable s and k^{j−s} matched the "exponent s" pattern; the radius r in `h/r)` matched the "narrow width r" pattern | Blank nested environments before counting; tighten both regexes; re-validate with the v2-as-v3 negative control (24/24 fire) |
| numerics run 1 (`numerics_lrg_run1.log`) | 22/23, 10/13 NC. (i) The arcsine cross-check used a float64 1e-12 tolerance that asin near 1 cannot meet. (ii) The **sign-flip negative control was ill-posed**: the negative term integrates to 0, which *confirms* the paper. (iii) Two negative-control thresholds were set above the theoretical value. (iv) The Dini integrals underflowed. | (i) mpmath at 50 digits with the substitution x = b′ − s²; (ii) replaced as described below; (iii) slope or scaling tests; (iv) mpmath |
| numerics run 2 (`numerics_lrg_run2.log`) | 23/25, 13/14 NC. The new positive-only and negative-only checks were off by equal and opposite 8.03·10⁻⁴. Each term alone decays only like 1/y², so truncation at \|y\| = 4000 loses its tail (the tails cancel in the combined formula). The fixed-θ negative control used η down to 10⁻¹², below the 40-term Weierstrass cutoff of about 2.5·10⁻¹³. The phase-line q-grid was too coarse at m = 1024. | Full-line quadrature with both infinite tails; η ∈ [10⁻¹⁰, 10⁻²] with a log-log slope test; a refined q-grid in the zone of width dη |
| numerics run 3 (`numerics_lrg.log`) | **25/25, 14/14 NC.** One scipy `IntegrationWarning` (roundoff) on a finite segment of a full-line quadrature; the affected values agree with run 2 to the digits shown | none needed |
| ledger_v3 run 1 (`ledger_v3_run1.log`) | 44/45. The auditor hard-coded the v2 report's "L ≥ 526 998". The exact root is L* = 526 998.088, so 526 998 itself fails (20000 log L − L/2 = +0.041). | The assertion was corrected to the exact root. This is recorded as OBS-N3, an erratum to the v2 report, not the paper. |
| tamper run 1 (`tamper_controls_run1_12cases.log`) | 12/12 rejected, but four planned cases were missing | T13–T16 added; run 2 rejects 16/16 |

**Replacing the sign-flip test (per request).** The v2-style "flip the sign of the negative term" control could not fail, because that term is identically 0 after the upper closure. It is replaced by:
- two **positive** checks that verify the contour argument of LRG-4 directly: the positive term alone equals F(2ρ+iω) (5.3·10⁻¹⁴), and the negative term alone equals 0 (3.1·10⁻¹⁶);
- a genuine **negative** control: the kernel 1/(−ρ+i(ω−y)), whose pole is in the upper half-plane, must not reproduce F(2ρ+iω), and it does not (it gives −2.1974−2.3453i).

---

## 10. OBS register (non-defects)

| ID | Remark | Status in v3 |
|---|---|---|
| OBS-1 | Astronomical constants: 2^{100000}, 4^{100000}, log sup η^{1/8}/ϖ(η) ≈ 1.26·10⁶ and log sup dϖ(h/d)/ϖ(h) ≈ 3.47·10⁵. The theorem is qualitative. | Carried over; Remark L101–102 is byte-identical. The v2 value "L ≥ 526 998" is corrected to L ≥ 526 999 (OBS-N3). |
| OBS-2 | ϖ(r)/r is not monotone on (0,1]; every monotone-type use goes through convention 3 | Carried over |
| OBS-3 | Lem 7's moving-case hypothesis \|m₀\|W ≲ T√d is stronger than the proof uses | Carried over; the statement is unchanged apart from J₀ → 𝔍 |
| OBS-4 | The second clause of (4.2) is re-proved as an output by Lem 9 | Carried over |
| OBS-5 | Lem 8 needs P > 20200; P = 100000 leaves about 79 790 powers (replay "log derivative: 79790") | Carried over |
| OBS-6 | **Zero slack** at κ = 3/2, ν = 1/4; any d^ε loss is fatal | Carried over; Remark L768–769 is byte-identical; LP re-verified (§5) |
| OBS-7 | The Cor 12 constant degenerates as μ → 0 | Carried over |
| OBS-8 | The old β₃ ledger is sharp for the old system; v2/v3 replace that ledger rather than refine it | Carried over |
| OBS-9 | Thin exact T-power margins 1/10, 1/50, 1/75 | Carried over; re-verified (§5) |
| OBS-P1 | milestone.json keeps the provisional lane `astrophysics-nonlinear-3d-damping` at base_revision 0 with "Reconcile before filing" | Carried over; recordkeeping only. No filing is inferred, and this audit changed nothing. |
| **OBS-N1** (new) | Residual cosmetic notation after ES-1. All are decorated or local and documented in HANDOFF; **no formula is ambiguous**. <br>• ℓ_* (marked index) echoes the angular momentum ℓ, which also appears in the Lem 7 proof <br>• Φ_0 (Lem 2), Φ (lifted chart) and Φ_{m₀} (exterior test; m₀ = 0 in Lem 8, never written Φ_0) <br>• δ_* vs δ in the same proof <br>• u₀, u₁ (interval parameters) vs the radial velocity u <br>• ρ vs ρ_n <br>• dummy s reused for "order s" and for distances | Optional polish |
| **OBS-N2** (new) | 20000 log L ≤ L/2, i.e. L ≥ 5.27·10⁵, is a requirement the proof "also" imposes; it is **necessary, not sufficient**. Under the auditor's reading, the new LRG-3 sentence's √T·T^{−4} tail is absorbed by A²L^{26} only for L ≳ 6.22·10⁵ (≳ 4.7·10⁵ with the sharp T^{−5}). | Consistent with the paper: L is taken "arbitrarily large by reducing ε₀" (L345) and "We give no effective value of ε₀" (L102). Not a defect. |
| **OBS-N3** (new; erratum to the v2 *report*) | The v2 report's OBS-1 and E1 give "L ≥ 526 998". The exact root is L* = 526 998.088, so the smallest integer is **526 999**. The paper states only the inequality, so the paper is unaffected. | Recorded here |

---

## 11. UTC timeline (from `logs/TIMELINE_UTC.txt`)

The logged milestones are below. The manual line-by-line verification of the v3 changed regions (§3) took place between 00:08Z and 00:45Z. Entries 4–5 were appended together at 00:45:43Z and record outcomes, not start times.

```
2026-12-19T23:59:28Z  PROTOCOL-1 start: pin START sha256+stat of target alltime_rigidity_sub_beta3_v3/ (22 files)
2026-12-19T23:59:28Z  PROTOCOL-1 done: hashes/START_sha256.txt, START_stat.txt, START_tree.txt
2026-12-20T00:08:24Z  PROTOCOL-2 done: read REVIEW_SUB_BETA3_V2.md; diffs/main_tex.diff (776 lines), verify/ diffs (ledger.py, replay.py, logs), INPUTS 62->85 (+22 v2 package, +v2 REVIEW); v3 tex read in full at all changed regions (L1-1103)
2026-12-20T00:45:43Z  PROTOCOL-3 structure_check: run1 3 script false positives (nested-row count, Lemma 2 integration s, radius r) -> fixed; run2 ALL PASS (73 labels, 12 results, 61 eqs; 24/24 stale patterns fire on v2 NC, 0 on v3)
2026-12-20T00:45:43Z  PROTOCOL-3 numerics_lrg run1: 22/23 + 10/13 NC; all 4 misses traced to auditor script (float tol in arcsine cross-check; ill-posed sign-flip NC since negative term integrates to 0; NC thresholds above theory; Dini underflow) -> fixing
2026-12-20T00:47:19Z  PROTOCOL-3 numerics_lrg run2: 23/25 + 13/14 NC; sign-flip NC replaced (positive-only/negative-only terms + upper-pole kernel NC); residual auditor artifacts: line-integral truncation of separately 1/y^2 terms, Weierstrass cutoff below 2^-39, q-grid resolution at m=1024 -> fixing
2026-12-20T00:48:19Z  PROTOCOL-3 numerics_lrg run3 FINAL: 25/25 checks, 14/14 NC. ledger_v3 run1 44/45 (auditor hard-coded v2-report 526998; exact root L*=526998.088 -> integer 526999); run2 45/45
2026-12-20T00:48:42Z  PROTOCOL-4 replay start: mirror replay/ (22 package + 85 inputs, SHA-verified); sh verify/reproduce.sh --with-inputs, PATH python3=/opt/homebrew/bin 3.15.0
2026-12-20T00:48:47Z  PROTOCOL-4 replay end: reproduce.sh exit=0 elapsed=5s
2026-12-20T00:49:12Z  PROTOCOL-4 stray scratch: none in mirror or real target. Independent rebuild (separate copy, build.sh .make): exit 0, cmp IDENTICAL, sha 41305077..., 0 warnings pass2/pass3/main.log, 61 PDF equation tags == build.log set; work copy removed
2026-12-20T00:50:04Z  PROTOCOL-4 direct shasum -c (read-only, real tree): PACKAGE 21/21 OK, INPUTS 85/85 OK, START==PACKAGE 21/21. Tamper controls start (12 cases, fresh mirror copies under mut/)
2026-12-20T00:50:21Z  PROTOCOL-4 tamper controls end: 12/12 REJECTED (6 target v3-new code paths: LRG-1/LRG-4 anchors, theorem verbatim, v2 number map, pages, log forgery); mut/ removed
2026-12-20T00:51:04Z  PROTOCOL-4 overclaim scan: 0 strong-claim hits (1 false positive 'let z solve'); 14/14 STATUS/HANDOFF page links correct
2026-12-20T00:51:04Z  PROTOCOL-5 END pinned: START_sha256 == END_sha256: IDENTICAL;START_stat == END_stat: IDENTICAL;START_tree == END_tree: IDENTICAL;END INPUTS OK: 85/85;files:       22;
2026-12-20T00:53:39Z  PROTOCOL-4 tamper run2 (added T13 exponent 199->198, T14 forged matrix.log, T15 eq number in build.log, T16 undefined reference): ALL TAMPER CONTROLS REJECTED; mut/ removed
```

The report-writing and final re-verification entries are in §14.

---

## 12. Start/end hash table (target `alltime_rigidity_sub_beta3_v3/`, 22 files)

The START and END pins used identical commands: `shasum -a 256`, `stat -f '%z %m %Sm %N'` and `find | LC_ALL=C sort`. The three pairs START/END_{sha256, stat, tree} are **byte-identical** under `cmp`; §14 repeats this after the report was written. mtimes are shown in UTC.

| # | File | Size (B) | mtime (UTC) | START SHA-256 | END SHA-256 | Equal |
|---|---|---|---|---|---|---|
| 1 | `HANDOFF.md` | 4752 | 2026-12-19T20:08:22Z | `1b8d6efa25e97e86054e27feac0cb9cc5b6958035f50e4a6c0f21cdaca87c65c` | `1b8d6efa25e97e86054e27feac0cb9cc5b6958035f50e4a6c0f21cdaca87c65c` | ✓ |
| 2 | `PACKAGE.sha256` | 1740 | 2026-12-19T20:09:29Z | `e974ac9984794b4a10bb510cbe288949fcf6ee5fdac51c570c4248347643cca7` | `e974ac9984794b4a10bb510cbe288949fcf6ee5fdac51c570c4248347643cca7` | ✓ |
| 3 | `STATUS.md` | 3523 | 2026-12-19T20:08:22Z | `83d1fcf55a6055587c35ef24f4424e026e5f65efc87957aacdf93107b33e3ff1` | `83d1fcf55a6055587c35ef24f4424e026e5f65efc87957aacdf93107b33e3ff1` | ✓ |
| 4 | `milestone.json` | 9250 | 2026-12-19T20:09:29Z | `7378429557cfc00d5598c21535370085e510df49282cfbcf28bd3ad5471146c5` | `7378429557cfc00d5598c21535370085e510df49282cfbcf28bd3ad5471146c5` | ✓ |
| 5 | `paper/main.pdf` | 556080 | 2026-12-19T20:07:15Z | `41305077bd1566b55263f5f42c466a514b0dadd07d5be34653bb82bc36bd899e` | `41305077bd1566b55263f5f42c466a514b0dadd07d5be34653bb82bc36bd899e` | ✓ |
| 6 | `paper/main.tex` | 107380 | 2026-12-19T20:06:27Z | `08a5c7a5eeec18b9346ccae24ddac4ae1763dfc3c9d9158b07710a2fb7971acf` | `08a5c7a5eeec18b9346ccae24ddac4ae1763dfc3c9d9158b07710a2fb7971acf` | ✓ |
| 7 | `verify/AUDIT.md` | 7083 | 2026-12-19T20:09:29Z | `3197e863d0b15bfceffde6a263bc1d8524da692a5b9d36a1b0d3653f9e53ed8d` | `3197e863d0b15bfceffde6a263bc1d8524da692a5b9d36a1b0d3653f9e53ed8d` | ✓ |
| 8 | `verify/INPUTS.sha256` | 9972 | 2026-12-19T20:07:15Z | `a08d48e9533b5b9c0cd187bbbee8e6b35304af16d91c633ae2a5ad8e411032ec` | `a08d48e9533b5b9c0cd187bbbee8e6b35304af16d91c633ae2a5ad8e411032ec` | ✓ |
| 9 | `verify/build.log` | 2176 | 2026-12-19T20:07:15Z | `7b290556ac6423be7d07e47e37f557db477babc224acb1385a4bc4a0cab68ef0` | `7b290556ac6423be7d07e47e37f557db477babc224acb1385a4bc4a0cab68ef0` | ✓ |
| 10 | `verify/build.sh` | 1355 | 2026-12-19T20:03:43Z | `522623ed2fc76d7071b3a42ebcd60047eefe8eca8354e637917e73cd8a88fecf` | `522623ed2fc76d7071b3a42ebcd60047eefe8eca8354e637917e73cd8a88fecf` | ✓ |
| 11 | `verify/chain.log` | 267 | 2026-12-19T20:03:43Z | `94b66e26396a391a4dad2eee4d30822433602211df67023f80d530eca3873d10` | `94b66e26396a391a4dad2eee4d30822433602211df67023f80d530eca3873d10` | ✓ |
| 12 | `verify/chain.py` | 4300 | 2026-12-19T20:03:43Z | `0b534ecd3aa411a13eb93ce8521bc9b10bff60133d529c1e3621924d68472640` | `0b534ecd3aa411a13eb93ce8521bc9b10bff60133d529c1e3621924d68472640` | ✓ |
| 13 | `verify/intervals.log` | 184 | 2026-12-19T20:03:43Z | `4bda23c8f5be98377bfcfb828027c2e21c6aa7ad12f526e65b3fe24a9a8a6d7b` | `4bda23c8f5be98377bfcfb828027c2e21c6aa7ad12f526e65b3fe24a9a8a6d7b` | ✓ |
| 14 | `verify/intervals.py` | 2586 | 2026-12-19T20:03:43Z | `71643b1f75e4bc6fc1cdd77a2a003924628c836fb99f6b83670d845d1654d37c` | `71643b1f75e4bc6fc1cdd77a2a003924628c836fb99f6b83670d845d1654d37c` | ✓ |
| 15 | `verify/ledger.log` | 3376 | 2026-12-19T20:07:15Z | `3ce0790bb7453b46e04a10a0ad8d4bd7ae5e1041b6bab4c707dfde9a65b55776` | `3ce0790bb7453b46e04a10a0ad8d4bd7ae5e1041b6bab4c707dfde9a65b55776` | ✓ |
| 16 | `verify/ledger.py` | 10002 | 2026-12-19T20:07:15Z | `b2991adae6b36495ffdde7d7bf7d948171268e3ae35d9666880140c7af375531` | `b2991adae6b36495ffdde7d7bf7d948171268e3ae35d9666880140c7af375531` | ✓ |
| 17 | `verify/matrix.log` | 705 | 2026-12-19T20:03:43Z | `959f2627635a66f1d3c4ee16b2f1f76bbe09084fece5bd8dfe33acbb4440d6f8` | `959f2627635a66f1d3c4ee16b2f1f76bbe09084fece5bd8dfe33acbb4440d6f8` | ✓ |
| 18 | `verify/matrix.py` | 3463 | 2026-12-19T20:03:43Z | `3478d9e260c9429d8efa92c9dd0fdd2eac4e901d80c3dbce6ad4d9a16f81bec6` | `3478d9e260c9429d8efa92c9dd0fdd2eac4e901d80c3dbce6ad4d9a16f81bec6` | ✓ |
| 19 | `verify/replay.py` | 10818 | 2026-12-19T20:07:15Z | `655dd6b962f3ee0ff40a4ea3a45bbdafa21aecca91437d5f4715272bc11ede5b` | `655dd6b962f3ee0ff40a4ea3a45bbdafa21aecca91437d5f4715272bc11ede5b` | ✓ |
| 20 | `verify/reproduce.sh` | 573 | 2026-12-19T20:03:43Z | `26512f78686b518e40c8cfa538d89bf4447d63dea9bb975cd613eaef467a06e7` | `26512f78686b518e40c8cfa538d89bf4447d63dea9bb975cd613eaef467a06e7` | ✓ |
| 21 | `verify/windows.log` | 300 | 2026-12-19T20:03:43Z | `7e6e56cd01c4b39456495527d15cfe18c2e6585dc8d80a65ae0549984d57ffd1` | `7e6e56cd01c4b39456495527d15cfe18c2e6585dc8d80a65ae0549984d57ffd1` | ✓ |
| 22 | `verify/windows.py` | 4781 | 2026-12-19T20:03:43Z | `acef7401f5e7f81fa4ccc2fb214a1d2ae0504ed0129d2ed6072a0a6559d6b915` | `acef7401f5e7f81fa4ccc2fb214a1d2ae0504ed0129d2ed6072a0a6559d6b915` | ✓ |

---

## 13. Isolation, hygiene and audit-directory index

**Hygiene.**
- **Read-only target.** The target and every sibling directory were opened read-only. All 85 pinned inputs still verify at the end.
- **Writes.** Every write went inside `independent_audit_sub_beta3_v3_20261219/`.
- **Mirrors.** The replay, rebuild and tamper runs used copies under this directory (`replay/`, a removed `rebuild/`, and a removed `mut/`).
- **Version control and recordkeeping.** The auditor ran **zero git commands**. The git status snapshot in the session context was attached by the harness. No shared registry, handoff, memory or receipt was updated.
- **No /tmp.** Every command ran with `TMPDIR=<audit>/tmp`, which is **empty** at the end. No shell here-docs were used, and all scripts were written with the editor tool. The author's replay sets `HOME/TMPDIR=$PWD` itself.
- **Serial runs.** Everything ran in the foreground, serially, with thread variables set to 1, `python3 -B`, and output redirected to `logs/`.
- **No network.** Nothing was sent to any external service.

**Index.**

| Path | Content |
|---|---|
| `REVIEW_SUB_BETA3_V3.md` | This report |
| `hashes/START_{sha256,stat,tree}.txt`, `END_{…}.txt`, `HASH_TABLE.md`, `FINAL_{…}.txt` | Target pins (START before any reading, END after all checks, FINAL after this report) |
| `diffs/main_tex.diff`, `verify_{ledger_py,replay_py,ledger_log,build_log}.diff`, `inputs.diff`, `file_status.txt` | Exact v2 → v3 diffs (12 changed and 10 unchanged files; INPUTS +23/−0) |
| `scripts/structure_check.py` | Labels, results and equations, token diffs, display counts, stale-symbol scan with a negative control, symbol census |
| `scripts/numerics_lrg.py` | Independent numerics for LRG-1…5 and ES-2 (25 checks, 14 negative controls) |
| `scripts/ledger_v3.py` | Exact-rational corner, margin, depth and threshold ledger with v3 source anchors (45 checks) |
| `scripts/make_replay.py` | SHA-verified isolated mirror builder (107 files) |
| `scripts/tamper.py` | 16 tamper controls on throwaway mirror copies |
| `logs/structure_check*.log`, `stale_symbol_scan.log` | Structure runs (final, run 1, v2 negative control) and the initial crude grep |
| `logs/numerics_lrg{,_run1,_run2}.log` | Numerics runs 3 (final), 1 and 2 |
| `logs/ledger_v3{,_run1}.log`, `L_threshold_exact.log` | Ledger runs and the exact threshold root |
| `logs/replay_copy.log`, `replay_with_inputs.log`, `toolchain.log`, `stray_scratch_after_replay.log` | Isolated replay |
| `logs/rebuild_cmp.log` | Independent rebuild, `cmp`, warnings, equation tags |
| `logs/direct_{package,inputs}_check.log`, `start_vs_package.log`, `end_inputs_check.log`, `start_vs_end.log` | Direct hash checks |
| `logs/tamper_controls{,_run1_12cases}.log` | Tamper runs |
| `logs/overclaim_scan.log`, `doc_page_links.log` | Scope scan and documentation-link check |
| `logs/TIMELINE_UTC.txt` | UTC timeline |
| `replay/` | The isolated mirror (22 package files and 85 inputs, recurrence/-relative layout), left in place for re-inspection |
| `tmp/` | TMPDIR for every auditor command (empty) |

---

## 14. Final post-report re-verification (2026-12-20T00:57:43Z, `logs/final_reverification.log`)

This pass ran after §§1–13 were written. It repeated the START commands into `hashes/FINAL_{sha256,stat,tree}.txt`.

| Check | Result |
|---|---|
| START_sha256 vs FINAL_sha256 (22 files) | **IDENTICAL** (`cmp`) |
| START_stat vs FINAL_stat (size, mtime) | **IDENTICAL** |
| START_tree vs FINAL_tree | **IDENTICAL** |
| PACKAGE.sha256 on the real tree | **21/21 OK** |
| INPUTS.sha256 on the real tree | **85/85 OK** (all sibling inputs untouched) |
| Mirror `replay/` integrity after the 16 tamper copies | PACKAGE 21/21, INPUTS 85/85, 107 files (tampering touched only throwaway copies) |
| Stray scratch (`.replay.*`, `.work*`, `.make`, `__pycache__`, `*.pyc`, `rebuild/`, `mut/`) | 0 in the target, 0 in the audit directory |
| Audit `tmp/` | empty |

Auditor script digests (SHA-256) at report time:

```
9a8719c62f094fc543ec5b01ade7e6a9cd3189f7f81d9d170014f4aa2944b70d  scripts/ledger_v3.py
be4602fab8dc70eea264b3279023a69b8bb15cbd478e268a123d66c2a815dba4  scripts/make_replay.py
9da41e4b5c77278bcaa4957833c0f6e90484dbfb8bcac9ff1b28fe430a8df11a  scripts/numerics_lrg.py
82e2c03f6ad4932f1a4303e71b39263868d68bf5af155ff2a61af6c4a419c5a8  scripts/structure_check.py
ab29b0c9c1b8ede39f199fa5123384b04640f93a5352df1175386021e8f2c17c  scripts/tamper.py
```

Closing timeline entries:

```
2026-12-20T00:57:43Z  PROTOCOL-6 REVIEW_SUB_BETA3_V3.md written (F0 SG0 LRG0 FS0 ES0; OBS 13)
2026-12-20T00:57:43Z  PROTOCOL-6 FINAL re-verification: START_sha256 == FINAL_sha256: IDENTICAL;START_stat == FINAL_stat: IDENTICAL;START_tree == FINAL_tree: IDENTICAL;FINAL PACKAGE OK: 21/21;FINAL INPUTS OK: 85/85;
```

**The target `alltime_rigidity_sub_beta3_v3/` is byte-, size-, mtime- and tree-identical to its state before this audit began. The audit verdict stands: 0 F / 0 SG / 0 LRG / 0 FS / 0 ES.**
