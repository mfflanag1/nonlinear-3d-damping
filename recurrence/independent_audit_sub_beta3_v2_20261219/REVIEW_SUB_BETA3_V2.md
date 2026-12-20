# REVIEW_SUB_BETA3_V2: second independent blind hostile audit, from fresh eyes

| Item | Value |
|---|---|
| Target | `recurrence/alltime_rigidity_sub_beta3_v2/`: Paper 4B v2, "Frequency windows and all-time rigidity", 19 Dec 2026. 28 pp., 12 numbered results, 61 numbered equations. |
| Claim audited | **Theorem 1.** A classical spherical solution of attractive gravitational VP in 3D with exterior shell S, uniformly confined in a box at a positive gap outside a stationary positive-mass star, on [0,∞), (−∞,0] or ℝ. If sup_t ‖S(t)‖_{C^{1,ϖ}} ≤ ε₀ with ϖ(h)=[log(e+1/h)]^{-100000}, then S is stationary. Hence the conclusion holds for **every 0<β≤1**, with a β-dependent threshold. **Corollary 12** is an amplitude-dependent tail obstruction. The previous barrier β₃=(√187−13)/6≈0.112466 is claimed to be removed. |
| Auditor | Claude Opus 5.5. Cross-model, independent of the Codex author, and a second auditor after the v1 report. This is an AI referee-grade audit, **not** a formal proof certificate. |
| Venue standard | The hostile standard of a top journal (Inventiones / CPAM / Duke), including a maximal attempt to **break** the jump from β₃ to every β>0. |
| Output location | Everything is inside `recurrence/independent_audit_sub_beta3_v2_20261219/`. |
| Hygiene | - **Zero** git commands.<br>- **Zero** `/tmp` writes. TMPDIR was set to `tmp/` inside the audit directory, and every run was in the foreground with logs redirected.<br>- No registry, handoff or memory updates.<br>- The target and all siblings were read-only throughout: START == END for all 22 files, and 62/62 sibling inputs are unchanged. |
| Protocol | 1. START hashes.<br>2. **Phase A (blind):** only `paper/main.tex`, read in chunks of about 250 lines with notes; independent Python ledger, numerics and negative controls; 12/12 blind verdicts; FREEZE of `blind/`.<br>3. **Phase B (unblinded):** package documents, the v1 report, isolated replay with inputs, `cmp` rebuild, tamper controls, overclaiming scan.<br>4. END hashes.<br>5. This report. |

---

## 1. Verdict

**No fatal error (F), no substantive gap (SG) and no formula or sign slip (FS) was found.** Every load-bearing mechanism checks out under hostile line-by-line reconstruction, independent computation and adversarial negative controls. These are the mechanisms behind the jump from β₃ to every β>0:
- the joint witness supremum;
- the nested-orbit kernels;
- the uniform conjugated matrix bounds;
- the Duhamel fixed-angle bound;
- the quarter power with both moving endpoints;
- the depth-⌊L⌋ induction with zero-slack diameter balance;
- mean smoothing;
- non-circular field closure;
- endpoint recovery.

### Final counts (legend in §2)

| F | SG | LRG | FS | ES | OBS (kept separate) |
|---|---|---|---|---|---|
| **0** | **0** | **5** | **0** | **2** | 10 (9 paper-level, 1 package-level) |

- **12/12 numbered results: SOUND**, both blind and unblinded. No verdict changed after unblinding (§9).
- **All five v1 LRG and all eight v1 ES items are closed** (§8). The one partial closure is that v1-ES2's overloading of `h` persists, and it is folded into the new ES-1. The v1 "FS1–FS4" items were *fragility* remarks in v1's rubric. They are acknowledged in the v2 text and appear here as OBS, under this brief's legend.
- **Package:**
  - `sh verify/reproduce.sh --with-inputs` passes on an isolated mirror with the **exact recorded toolchain**: Python 3.15.0, pdfTeX 1.40.29/TL2026, Poppler 26.02.0.
  - 21/21 PACKAGE and 62/62 INPUTS hashes are OK.
  - An independent rebuild is **byte-identical** to the shipped PDF under `cmp` (28 pp.), with **0** TeX warnings in the converged passes and the final log.
  - **10/10** auditor tamper controls are rejected.
  - **Zero overclaiming.**

**Calibrated bottom line.** v2 is a substantial and successful revision. The five exposition gaps of v1 are now written out, and I could not break the argument at any point. The new local rigor gaps (LRG-1…5) are lighter than v1's: each needs a displayed inequality or one or two sentences, and none changes any statement. The result is still **purely qualitative**:
- hidden constants include 2^{100000}, 4^{100000} and a convention-3 constant with log ≳ 10⁶;
- the proof needs L ≥ 5.27·10⁵, i.e. A ≲ e^{−5.27·10⁵};
- the diameter bookkeeping closes with **zero slack** (κ=3/2 forced by ν=1/4).

Given the size of the claim, **independent human expert refereeing remains essential** before this is treated as established. My numerics use toy, Kepler and perturbed-Kepler models, not the self-consistent reference field.

---

## 2. Severity legend (standard; as fixed by the brief)

| Code | Meaning |
|---|---|
| **F** | Fatal. An error invalidating a numbered result, with no evident local repair. |
| **SG** | Serious or substantive gap. An asserted step I could not confirm, whose repair needs a new idea or changes an exponent, threshold or scope. |
| **LRG** | Local rigor gap. A step I confirmed by reconstruction or computation, but whose written justification is terse or incomplete. A sentence, paragraph or displayed inequality fixes it, and nothing stated changes. |
| **FS** | **Formula or sign slip.** A wrong formula, sign, exponent, constant or reference in the text, even if harmless. |
| **ES** | Exposition slip. Notation, presentation, tooling. |
| **OBS** | Fragility remark. Correct, but with zero or tiny slack, astronomically large constants, or hypotheses stronger than used. **Not a defect.** Counted separately. *Note: v1's "FS" code meant "fragile step"; those items map to OBS here.* |

---

## 3. 12/12 verdict table

The blind column was frozen at 19:23:18Z; the unblinded column is after Phase B. Equation numbers are parsed from the source; see `blind/logs/eq_map.txt`.

| # | Result (label) | Blind | Unblinded | Findings | Key independent evidence |
|---|---|---|---|---|---|
| 1 | **Thm 1** `th:shell` | SOUND | SOUND | OBS-1, OBS-6, OBS-9 | Architecture reconstructed: witness (2.4), bootstrap (4.2)–(4.4) on [0,T], strict improvement in §§7–8, recovery in §9, contradiction. Ledger 77/77. Replay ledger 65 rows. |
| 2 | **Lem 2** `le:proj` (fixed point, profile comparison) | SOUND | SOUND | LRG-5 | Angle-origin alignment e^{imα}S_m plus reverse triangle. Period formula T=√2∫∂_vι(R cos t)dt (N3.8: 10.7524004 vs 2π/Ω=10.7523998). R² identity (N3.9). |
| 3 | **Lem 3** `le:abel` (C^{2,1/2}) | SOUND | SOUND | none | Dini integral via convention 3 (D4, D5). |
| 4 | **Lem 4** `le:res` (signed resolvents) | SOUND | SOUND | LRG-2, ES-2 | Cauchy bound ‖f‖₁+π‖f‖_∞+2∫osc dh/h (N6: worst ratio 0.43). Non-Dini control diverges like 2log(1+log 1/s) (NC10). |
| 5 | **Lem 5** `le:nest` (nested orbits, DΛ_m) | SOUND | SOUND | none | Harmonic nested model: ‖T‖/(DΛ_m) ∈ [0.70,1.02] (p=1) and [1.04,1.67] (p=D/u_a), m ≤ 128, exactly linear in D (N2). Removing oscillation gives no decay; a crossing (non-nested) family decays at exponent −0.19 vs −0.43 (NC3). |
| 6 | **Lem 6** `le:jump` (quarter power) | SOUND | SOUND | none | Moving-limit terms vanish: FD = interior formula to <1e-6 (N10.1). The cosine variant re-creates exactly the boundary term (NEG). Both IBP endpoints vanish (N10.4/5). A_0, A_η and their angular derivatives are O(1) uniformly in d (N10.2). Floor margin 1/75 (B12, NC5). |
| 7 | **Lem 7** `le:walk` (depth-⌊L⌋ transfer induction) | SOUND | SOUND | LRG-1; OBS-3, OBS-6 | Matrices ‖k‖≤2R_N and ‖k w_n/w_m‖≤3R_N (N1, 12 cases up to N=800; package matrix.py agrees). Exact DP for histories ≤∏(2l+4); pure-pole count = (2j+1)!! (N4; package chain.py agrees). Gevrey-2 constant ≤3.57 (N5). Exponent 199≤220; margin 780; √T killed (E3, E4). Corner LP: ν_min=1/4, κ=3/2 unique (C1, C2). Infeasible under any d^ε loss (NC4). |
| 8 | **Lem 8** `le:gzero` (d\|g₀\| ≲ AL^{-200}) | SOUND | SOUND | OBS-5 | ϱ=c/(Td) ≤ d/4 on d ≥ T^{-1/2}. Weighted cost A(AT)L^{1000} (B22, B23). Modulus budget (E5). Exponent P ≤ 20200 fails (NC8). |
| 9 | **Lem 9** `le:meanmass` | SOUND | SOUND | none | Smoothing scalings ∫\|e−e_h\| ≍ h^{3/2}/√d and ∫\|e_h''\| ≍ (dh)^{-1/2}: ratios flat within 10% (N7). Thresholds T^{-1/2} vs 2T^{-2/3} consistent (B24, B25). |
| 10 | **Lem 10** `le:variation` | SOUND | SOUND | none | Shift budget (E6). Chord ≥ √2 on K ≤ \|m\| < 2K (N9). |
| 11 | **Lem 11** `le:shear` (sample recovery) | SOUND | SOUND | OBS-3 | Exact algebra: K W ϱ* = 1/(C L^8); J = CK/d; \|m\|W ≤ 2Td/C ≤ T√d; angular stop √(KT/C)/d; transfer cost TL^8 + T√d/C (B26–B31). |
| 12 | **Cor 12** `co:fil` | SOUND | SOUND | OBS-7 | Interpolation weights; threshold X=(ε/C)^{(1+β)/(1+μ)}A₀^{-(β−μ)/(1+μ)} (B32, B33). Backward uniqueness. |

§8 (field estimates, non-circular closure, double pole (8.6)) and §9's conclusion (jump (9.7), Cauchy projection) are parts of Thm 1's proof. Both are **SOUND**, with LRG-3 and LRG-4.

---

## 4. Findings register

### F / SG / FS: none

### LRG (5). All confirmed by reconstruction; all lighter than v1's LRG1–5.

| ID | Location | Gap | Suggested fix |
|---|---|---|---|
| LRG-1 | Lem 7, "Backward estimates for the partial sums" (L673–717) | The history-indexed backward estimate is in compressed prose: the time-multiplier average (t/W)1_I = W^{-1}∫_0^W 1_{I∩[v,W]}dv with Fubini in v; the supremum over τ' taken before ℓ²; extra pole copies pulled out as \|ν_r\|/\|𝒟_r\|. Every step checks: −∂_u𝒟^{-1}=+iνΩ_u𝒟^{-2}; time factor (−iδm₀W); copies distinguished; interval retention; uniformity of (5.5) in τ'. | One displayed inequality quantified over (history, v_s, τ_s). |
| LRG-2 | Lem 4 (L259–271) | The numerator-modulus increment of V_m(𝔠B(Q))_m/\|Ω_b\| combines the arcsine L¹ change, min(2,\|m\|√(h/d)) ≤ C\|m\|^{1/4}(h/d)^{1/8} and the C^{0,ϖ} modulus with dϖ(h/d) ≲ ϖ(h) (convention 3) in one paragraph. Verified. | Split into three displayed increments. |
| LRG-3 | (4.13) (L400–414) | The tail \|i\|>T^{10} ("Sobolev on unit bands", ‖(sup_{𝒥_j}\|v̂\|)_j‖₂ ≲ √T‖v‖) is sketched. Verified. | One sentence with the unit-band Sobolev inequality. |
| LRG-4 | §9 conclusion (L999–1019) | Vanishing of the arcs in the Cauchy projection is asserted in one sentence (\|F\| ≲ log/\|Im z\| off the real direction, bounded near it). Verified by dominated convergence. | State the arc estimate. |
| LRG-5 | Lem 2 (L169) | Schauder: compactness of the C^{2,ϖ} ball in C² and C²-continuity of the map are asserted. Standard (Arzelà–Ascoli and lower semicontinuity of the C^{2,ϖ} norm). | One sentence. |

### ES (2)

| ID | Item |
|---|---|
| ES-1 | **Residual symbol overloading** (fresh-eyes; v1's ES2 list was largely fixed): K (operator K_z, K_ξ, block K, product K in (6.10)); J (J₀, J=T/W, 𝒥_j); v (velocity, input v, shift v, data v^j, interval parameters v_s); j (harmonic, depth, time superscript); s (time, exponent, resolvent real part); r (radius, r=T^{-1}L^{-40}, widths r_m, pole index); T (period T(R,z) in Lem 2 vs duration T); **h (translation and smoothing length vs marked index n_h)**, which is the remnant of v1-ES2; φ (Lem 2 vs bump); λ (length, λ_T, width exponent); e (Euler e, e_m, e_h, derivative order e). Readable, but unfriendly to referees. |
| ES-2 | Lem 4: "both inverse norms" is ambiguous. From context it means the two half-planes Re z ≷ 0. |

### OBS (10, not defects)

| ID | Remark |
|---|---|
| OBS-1 | Astronomical constants: 2^{100000} (ϖ(√h) ≲ ϖ(h)), 4^{100000} ((7.1)), convention-3 constant (log ≳ 10⁶), C_β=sup h^β/ϖ(h) (log ≈ 1.05·10⁶ at β=1, larger as β↓0). The text's own requirement 20000 log L ≤ L/2 needs **L ≥ 526 998** (E1). The theorem is qualitative, and Remark "Size of the threshold" says so (= v1 FS3). |
| OBS-2 | ϖ(r)/r is **not** monotone on (0,1] (D6). Every monotone-type use goes through convention 3. |
| OBS-3 | Lem 7's moving-case hypothesis \|m₀\|W ≲ T√d is stronger than its proof uses (δ\|m₀\|W ≲ T). Of the four applications, three are at fixed frequency: Lem 8 (L763), Lem 9 (L808), §8.3 (L890, "at fixed τ"). The only moving one, Lem 11 (L989), has \|m\|W ≲ Td ≤ T√d with room. |
| OBS-4 | The second clause of (4.2), ‖B₀‖ ≤ (A/T)L^{-100}, is never consumed as an input. It is re-proved as an output by Lem 9. Harmless redundancy. |
| OBS-5 | Lem 8 consumes the modulus: exponent P > 20200 is needed (the author's ledger row "log derivative" uses P > 20210, including Lem 10's L^{-10}). P = 100000 leaves ~79790 powers. NC8: P = 20000 and P = 20200 fail. |
| OBS-6 | **Zero slack:** 2−2ν ≤ κ ≤ 1+2ν with ν=1/4 forces κ=3/2, and the exponents 1/4−3/4 = −1/2 in (6.6) and 1/4−5/2+3/4 = −3/2 in (6.10)→(6.2) are exact. Any d^ε loss in (5.5) or Lem 6 would be fatal (NC4: LP infeasible at ε=10^{-6}). The text states this at L745 (= v1 FS1). |
| OBS-7 | The Cor 12 constant depends on (μ,β,M⋆,box) through ε₀(μ) and degenerates as μ→0. The statement allows this. |
| OBS-8 | The old ledger threshold β₃ is **sharp for the old system** (exact Fourier–Motzkin: feasible at β₃, infeasible at β₃−10^{-15}). v2 does not refine that ledger. It replaces it: windows with forced λ=1 (§10.2), nested-orbit cancellation, quarter power and depth-⌊L⌋ transfer. |
| OBS-9 | Thin but exact T-power margins: 1/75 (Lem 6 floor vs T^{-2/3}), 1/50 ((1−u)/2 − 9/50) and 1/10 (u − 1/2). Moving u to 0.65, the floor to 0.16 or the threshold to T^{-3/4} breaks them (NC5) (= v1 FS2). |
| OBS-P1 (package) | `milestone.json` keeps a provisional lane id at base revision 0 with "Reconcile before filing". The author acknowledges this. It is recordkeeping, not mathematics. No filing was inferred and this audit changed nothing. |

---

## 5. The brief's checklist (a)–(h)

| Item | Result | Detail |
|---|---|---|
| (a) Thm 1 / Cor 12 statements; order of suprema in (2.4); Lem 2 angle-origin alignment | **PASS** | (2.4) is **one joint supremum** over (s, fixed point 𝒲_s, a, b) of d·(Σ_{m≠0}\|S_m\|²)^{1/2}. The order of suprema is therefore immaterial, and \|S_m\| does not depend on the angle origin. The snap (4.5) needs the witness at all times and for all fixed points, which the definition provides. Lem 2 starts both orbits at a common physical point; the coefficients are e^{imα}S_m and e^{imα'}S'_m; then the reverse triangle inequality and Parseval apply. |
| (b) Lem 5 singular kernels; §5.2 uniform Schur/HS bounds with w_n/w_m = √((J+\|n\|)/(J+\|m\|)) | **PASS** | Affine u_a²−u_{a'}² ≥ c(a'−a)d gives a T*T Schur bound D²log(2+\|m\|)/\|m\|. The singular weight cancels both speeds. The Schur row sums of b^{-1} are ≤ R_N; HS Σ(bw_n²)^{-1} ≤ R_N²; ‖k‖ ≤ 2R_N. The conjugated bound w_n ≤ w_m+√b gives ≤ 3R_N. N1 SVD (N ≤ 800) and the package's integer enclosures (N ≤ 256) agree: max 1.742 R_N. NC1/NC2: without the w-weight the norm grows ~N^{0.48}; squared weights break 3R_N. |
| (c) §4.1 continuity; fixed-angle bound (Duhamel, **not** Parseval) | **PASS** | Continuity in t*: \|ΔB̂_I\| ≤ 2\|Δt*\|sup‖B‖; window norms are a probability measure in z; divisor ≥ T^{-9/50} > 0. (4.9) uses free rotation on unit pieces, each angle covered ≤⌈C/2π⌉ times, with an O(A) source per unit time and ≤ 2W pieces, giving √W. There is no pointwise-in-angle Parseval claim. |
| (d) Lem 6 quarter power d^{1/4}; both moving-endpoint cases for \|j\| ≥ d^{-1/4} | **PASS** | Smoothing at h=d/\|j\| *after* the derivative formula; (Ξh)^{1/4} ≲ d^{1/4}; T^{-9/50} ≲ d^{1/4} for d ≳ T^{-2/3} (margin 1/75). Endpoints: [−cos(jψ)/j·A₀F_h]₀^π = 0 since u(0)=u(π)=0, and [sin(jψ)/j·A_ηF_h]₀^π = 0 since sin 0 = sin jπ = 0, with A_η only bounded. Moving limits in ∂_η(5.2) vanish (sin 0, sin jπ). All checked numerically (N10), with negative variants. |
| (e) Lem 7 complete induction | **PASS** (LRG-1) | Differentiated factors and signs; pole multiplicities as distinguished copies (sympy product rule); interval retention after terminal restriction (package intervals.py: suffix-minimum identity, 124 patterns, 3 mutations rejected); backward (5.5) on frequency suprema; Gevrey bump majorant (C(L+1)²/ϱ)^p with ((p+e)!/e!)² ≤ (L+1)^{2p} for p ≤ L, e ∈ {0,1} (fails at p=3L, NC9); choice count (2j+1)!! ≤ (3L)^j and ∏(2l+4) ≤ (CL)^j; per-step L^{199} ≤ L^{220}; marking one index (telescoping conjugated prefix and unweighted suffix, √(JW)=√T); depth ⌊L⌋ kills √T (fixed depth fails asymptotically, k_min(L) unbounded, NC7); **no hidden d^ε at κ=3/2** (exact). |
| (f) Lem 8–9 mean smoothing, T^{-1/2} vs T^{-2/3} | **PASS** | Lem 8 bump only for d ≥ d_c = T^{-1/2}, so ϱ ≤ d/4. Lem 9: smoothing partition down to T^{-1/2} (bottom h=L^{-200}T^{-1/2}); transfer split at 2T^{-2/3}. The band T^{-2/3} ≲ d ≲ T^{-1/2} is carried with ∫\|∇²E\| ≲ L^{200}√T and cutoff 1/d in the (B) term. |
| (g) §8 non-circular closure; denominator derivative §8.2→§8.3; §9 recovery | **PASS** (LRG-3, LRG-4) | Inputs are only (4.2)–(4.4) on [0,t*]. Outputs are strictly better: L⁴→L², L^{20}→L⁷, A→AL^{-200}, (A/T)L^{-100}→(A/T)L^{-180}. The only deferred term ∂_u(D^out)^{-1} = −imΩ_u(D^out)^{-2} becomes (8.6), with the divisor m cancelling, and is closed by Lem 7 at fixed τ with J=1, p*=2 (forward reference at L868). §9: (9.5) holds at the exact pole; (9.6) reproducing formula; jump (9.7); Cauchy projection; d‖v⁰_{m≠0}‖ = O(A/L) on every orbit, which contradicts the witness. |
| (h) Independent blind Python and negative controls | **PASS** | See §6. Single-threaded (OMP/OPENBLAS/VECLIB/MKL/NUMEXPR=1), `python3 -B`, TMPDIR inside the audit directory. |

### Maximal attempt to break β₃ → every β>0 (attack log)

1. **Hidden power of A or T drawn from the regularity.** I traced every use of ϖ: Lem 3, Lem 4, (7.1), Lem 8, Lem 10, Lem 11 and (9.3). Each needs only ϖ(T^{-c}) ≲ L^{-N} for N ≤ ~20210. **None** needs ϖ(h) ≤ h^α. No break.
2. **Zero-slack corner.** The (5.5) d^{1/4}, P_D ≤ L^{-3}TD^{3/2} with D ≤ d ≤ 2D, and the P_D=1 case covered by d ≳ T^{-2/3} are all exact. No break (OBS-6).
3. **Lem 7 hypotheses at every application.** The block case in Lem 11 has J = C_dK/d ≥ K, \|m₀\| ≤ 2K ≲ J and K ≲ P_D. No break.
4. **Gevrey radius vs diameter.** ϱ ≤ d/4 (Lem 8) and ϱ*/d = 1/(Td²L⁸) ≪ 1 (Lem 11). No break.
5. **Circularity.** None; the deferred term is closed in §8.3.
6. **Witness / supremum order.** A single joint supremum. No break.
7. **Lem 6 endpoints.** Both vanish identically. A non-vanishing weight would leave an O(1/j) *pointwise* term, which the L²-type fold bound does not control, and the NEG controls exhibit exactly that term. No break.
8. **Nesting in Lem 5.** b_a < 0 is exactly (2.2). A crossing family decays strictly slower (NC3b). No break.

---

## 6. Independent blind Python (Phase A, frozen)

| Script (`blind/py/`) | Result | Content |
|---|---|---|
| `ledger_blind.py main.tex` | **77/77 PASS** | - Numbering parsed: **12 results, 61 equations**, all labelled.<br>- β₃ root; identity 3γ−9z/2 = (3/8)(6γ²+26γ−3); equality point η=γ/3, v=3η, w=4η.<br>- Corner: symbolic plus LP (ν_min=1/4, κ=3/2 unique).<br>- Margins 1/10, 1/50, 1/75; 199 ≤ 220; margin 780.<br>- Algebra of Lem 8, 9 and 11 and Cor 12; λ=1 forcing.<br>- Modulus facts in log space.<br>- Asymptotic regime at L ∈ {6·10⁵, 10⁶, 10⁸}.<br>- Exact Fourier–Motzkin threshold of the old system. |
| `numerics_blind.py` | **101/101 PASS** | - N1 matrices; N2 nested kernels.<br>- N3 chart identities in the perturbed Kepler model P=−√(2q)+0.03q²: (2.1) to 1e-16; Jacobian 2w; phase-measure Jacobian 2qw/Ω; (2.2) signs; K_a, K_b; **odd formula (5.2) for ξ=a,b,Ω and j=1,2,5** to 1e-8; e_m; period formula; R² identity.<br>- N4 exact history DP; N5 Gevrey-2.<br>- N6 Cauchy; N7 smoothing scalings; N8 fold/octave O(1); N9 chords and (3.1).<br>- N10 Lem 6. |
| `negative_controls.py` | **33/33 DETECTED** | - NC1/2 matrix weights; NC3 oscillation and nesting.<br>- NC4 ε-loss corner and ν=0.24.<br>- NC5 margins.<br>- NC6 old ledger below β₃.<br>- NC7 depth (asymptotic).<br>- NC8 modulus exponent.<br>- NC9 Gevrey-1 and factorial beyond depth L.<br>- NC10 non-Dini Cauchy divergence, with a Dini control. |

**Transparency: corrections to MY scripts during Phase A.** All were before the freeze, and none reflects on the paper:
1. **C3:** HiGHS tolerance (~1e-7) limits LP bisection, so I added the exact Fourier–Motzkin check C4.
2. **N3.8:** float cancellation produced a NaN in my model, so I switched to a closed-form divided difference.
3. **N5:** I first used an arbitrary Gevrey threshold of 3, then a too-strict monotone test. I replaced both with a principled Cauchy ceiling of 8 plus a saturation test; the observed constant is ≤ 3.57.
4. **NC7:** I first asserted that constant depth fails already at L=10⁶, which is false there. I corrected this to the asymptotic statement that k_min(L) is unbounded.
5. **NC10:** quadrature breakpoints.

The freeze is `hashes/BLIND_FREEZE_SHA256.txt`: 9 files, freeze-file SHA-256 `b5df4097…cdfb26d`. I re-verified after Phase B that `blind/` still matches the freeze.

---

## 7. Phase B: package, replay, rebuild, controls

| Check | Result |
|---|---|
| Documents read after the freeze | STATUS.md, HANDOFF.md, milestone.json, verify/AUDIT.md, PACKAGE.sha256, verify/INPUTS.sha256, replay.py, reproduce.sh, build.sh, build.log, ledger.py/.log, windows.py/.log, chain.py/.log, **matrix.py/.log, intervals.py/.log** (new), and the v1 REVIEW_SUB_BETA3.md. |
| matrix.py (new) | **Rigorous.** Integer Collatz–Wielandt brackets on the even subspace. Positivity plus reflection symmetry make the Perron vector even. The floor-rounding inflation 2(2Σx−x₀) bounds the per-row error. There are 32 enclosures (N ≤ 256), and the two mutations are rejected by a *lower* bound exceeding the target. It checks finite sections only; the uniform bound is the analytic §5.2 proof, which I verified blind. |
| intervals.py (new) | Exact discrete form of the threshold-averaging identity. Summing over thresholds equals the suffix-minimum weight (124 patterns). Mutations rewrite-old, only-one and forget are rejected. Pole-choice and both bump orders checked through depth 256. |
| Isolated replay | Mirror `replay/` (22 package files plus 62 inputs, every copy SHA-verified). `PATH` resolves python3 to **3.15.0**. `sh verify/reproduce.sh --with-inputs` gives **exit 0** in 4.7 s:<br>- inventory and receipt agree (21 files);<br>- read-only context agrees (62 files);<br>- **73 numbered labels in v1 order**;<br>- all 5 diagnostic logs **byte-match**;<br>- "Final TeX log clean", 28 pages, 12 results, 61 equations;<br>- PDF byte match, SHA `a226d2da…7ddb77`;<br>- 49 mathematical controls rejected.<br>No "Toolchain differs" notice. Log: `logs/replay_with_inputs.log`. |
| No stray scratch | After the replay: **no** `.replay.*`, `.work*`, `.make`, `__pycache__` or `*.pyc` anywhere in the mirror or in the real target. |
| Independent rebuild with `cmp` | Separate copy, `sh verify/build.sh $PWD/.make`. `cmp .make/main.pdf paper/main.pdf` reports **IDENTICAL** (28 pp., 538 467 B). Warning count **0** in pass2, pass3 and main.log. Evidence in `unblinded/rebuild_evidence/`; work copy removed. |
| Direct hashes (`shasum -c`, read-only on the real tree) | PACKAGE **21/21 OK**. INPUTS **62/62 OK** (START and END). START hashes equal the PACKAGE entries for 21/21. |
| Inputs composition | 42 inherited from the v1 inventory (same path and hash), plus 17 v1 package files, the v1 audit, and the 2 chart manuscripts: **62**, exactly as AUDIT.md says. |
| v1 numbering claim | A clean scratch rebuild of the pinned v1 source is byte-identical to the pinned v1 PDF. Its 73 numbered labels have **0 differences** from v2's build.log numbers. This confirms "all 12 results and 61 equations keep their numbers". |
| Auditor tamper controls (fresh copy each) | **10/10 REJECTED**, with the expected diagnostics and no stray scratch:<br>- T01 PDF byte flip<br>- T02 unlisted file<br>- T03 symlink<br>- T04 modified sibling input<br>- T05 receipt set to filed (manifest recomputed)<br>- T06 exponent sum 199→198 in the TeX (recomputed; source anchor)<br>- T07 false matrix.log (recomputed)<br>- T08 equation number in the build record (recomputed)<br>- T09 undefined TeX reference (recomputed; build fails)<br>- T10 missing pinned input<br>Log: `logs/tamper_controls.log`. |
| Overclaiming | **Zero.** main.tex L1058, STATUS, HANDOFF, AUDIT and milestone consistently state that bare C¹, arbitrary/general Dini gradients, rigidity in a connected stellar interior and the broader **Rung 7** question remain **OPEN**, with no damping claim for general data. Strong-claim regex hits are false positives ("let z solve", "solves … VP"). No submission or filing is claimed. Log: `logs/overclaim_scan.log`. |
| Author tally | "49 mathematical controls" = 27+2 (ledger) + 9 (windows) + 6 (chain) + 2 (matrix) + 3 (intervals) ✓. The 21 page anchors, 40 source anchors, 312 window bounds, 15 552 marked products, 1 430 paths and 124 patterns all match the logs. |

---

## 8. Closure of the v1 report (`../independent_audit_sub_beta3_20261219/REVIEW_SUB_BETA3.md`)

| v1 item | v2 fix (verified in source) | Status |
|---|---|---|
| LRG1: Lem 7 needs a formal induction | Paragraphs "Induction on the partial sums" (L628), "Backward estimates for the partial sums" (L673), "Depth margin" (L705), "The unique diameter balance" (L745). The partial sum at depth j records differentiated factors, pole multiplicities and intervals. | **CLOSED.** A lighter residual remains as LRG-1 (one displayed quantified inequality). |
| LRG2: bootstrap continuity | Paragraph "Continuity in the terminal time" (L348) | **CLOSED** |
| LRG3: Lem 6, both endpoint cases | Both boundary evaluations displayed (L485–494); smoothing after differentiation (L477) | **CLOSED** |
| LRG4: §8.2 omits the denominator derivative | L868: "We keep this contribution separate until Section 8.3, equation (8.6)" | **CLOSED** |
| LRG5: Lem 2 phase alignment | L171 common physical start point; e^{imα}S_m | **CLOSED** |
| FS1 (v1 code = fragility): unique corner κ=3/2 | Remark at L745 | Acknowledged. Still OBS-6; inherent. |
| FS2: small margins | §10.2 computes 1/50 and 1/75 separately | Acknowledged. Still OBS-9. |
| FS3: astronomical constants | Remark "Size of the threshold" (L101) | Acknowledged. Still OBS-1. |
| FS4: normalization needs >19220 | L705: λ_T > 220+19000 = 19220, leaving 780 | Acknowledged. 780 spare is comfortable, so no OBS. |
| ES1: overloaded B₁ | 𝓑 (input) and Ξ (frequency size) | **CLOSED** |
| ES2: overloaded D, W, M, H, h, b, c, i | 𝔇(z), 𝒲_s, M⋆, ℋ/ℋ_z, γ, 𝔠, roman i | **LARGELY CLOSED.** `h` remains overloaded as length vs marked index n_h; folded into ES-1. |
| ES3: conservative powers, (4.5) CAL | (4.5) is now CA by Cauchy–Schwarz on each orbit (L351). The L^{1000} allowance is explained at L740. | **CLOSED** |
| ES4: bibliography only internal | CL (arXiv:2409.14626), HRSS (ARMA 249 (2025) art. 45), LZ (arXiv:1003.3005) added; proof self-contained | **CLOSED** |
| ES5: abstract/§1 should point to Lem 5–6 | Abstract and §1 cite `le:nest` and `le:jump` | **CLOSED** |
| ES6: "(i)" clash in Lem 7 | Alternatives (A)/(B), multiplier classes (a)–(c). No "(i)" remains in the source. | **CLOSED** |
| ES7: no machine-readable build log | `verify/build.log` JSON: toolchain, digests, epoch, pages, 73 numbers, warning counts | **CLOSED** |
| ES8: (5.4) operator norm untested | §5.2 explicit Schur/HS proof, plus `matrix.py` integer enclosures and 2 mutation controls | **CLOSED** |

---

## 9. Blind-vs-unblinded diff

| Item | Blind (frozen 19:23:18Z) | Unblinded | Change |
|---|---|---|---|
| 12 numbered verdicts | 12/12 SOUND | 12/12 SOUND | **none** |
| F / SG / FS | 0 / 0 / 0 | 0 / 0 / 0 | none |
| LRG | 5 (LRG-1…5) | 5 | none. Unblinding showed LRG-1 is the residual of v1-LRG1; LRG-2…5 are new fresh-eyes items absent from v1. |
| ES | 2 | 2 | none. ES-1 found to contain v1-ES2's remaining `h` overload. |
| OBS | 9 | 9 + OBS-P1 (package receipt lane) | +1 package-level remark |
| P1 ledger: β₃ and κ=3/2 | predicted | ledger.py: exact old-quadratic elimination; cut elimination gives ν=1/4, κ=3/2 | confirmed |
| P2 matrix.py tests 2R_N/3R_N | predicted | yes, rigorous integer enclosures | confirmed; values agree with N1 (for example J=1: 1.53 plain, 1.74–1.76 conjugated) |
| P3 intervals.py tests interval retention | predicted | yes, suffix-minimum identity plus mutations | confirmed |
| P4 overlap with v1 items | predicted "some" | LRG-1 ↔ v1 LRG1 (residual); OBS-1, 6, 9 ↔ v1 FS3, FS1, FS2; ES-1 ↔ v1 ES2 (residual) | confirmed |
| P5 28 pp. / 12 / 61 | 12 and 61 parsed blind | replay and rebuild: 28 pages, 12 results, 61 equations, 73 labels | confirmed |
| Depth margin 780; 199 ≤ 220 | B20, B21 | ledger rows "depth contraction: 780", "per step allowance: 21" | exact agreement |
| Floor margins 1/75, 1/50, 1/10 | B12, B13 | ledger rows 1/75, 1/50, 1/10 | exact agreement |
| Modulus exponent needed | P > 20200 (Lem 8, NC8) | ledger "log derivative" P > 20210 (adds Lem 10's L^{-10}) | consistent (author slightly more conservative) |
| (2j+1)!! pole histories | exact DP (N4) | chain.py Σ paths = (2·level+1)!!; intervals.py through depth 256 | agreement |
| L threshold | E1: L ≥ 526 998 from 20000 log L ≤ L/2 | Remark L101 states 20000 log L ≤ L/2 | consistent (v1's "L ≳ 2.3·10⁵" referred to v1's text) |
| Moving-case hypothesis | OBS-3 | AUDIT/HANDOFF silent | unchanged |

---

## 10. UTC timeline (2026-12-19; from `logs/TIMELINE_UTC.txt`)

```
2026-12-19T18:22:58Z  PROTOCOL-1 start: pin START hashes of target alltime_rigidity_sub_beta3_v2/
2026-12-19T18:22:59Z  PROTOCOL-1 done: 22 files hashed
2026-12-19T18:23:02Z  PHASE-A start (blind): only paper/main.tex opened
2026-12-19T18:36:07Z  PHASE-A chunk 2 (L251-500) read + notes appended
2026-12-19T18:47:51Z  PHASE-A chunk 3 (L500-749) read + notes appended
2026-12-19T18:52:27Z  PHASE-A chunk 4 (L749-918) read + notes appended
2026-12-19T19:01:41Z  PHASE-A chunk 5 (L918-1072) read + notes appended; full read complete
2026-12-19T19:11:00Z  PHASE-A (h) blind/py/ledger_blind.py run: 77/77 PASS (C3 numeric bisection tolerance fixed to HiGHS 1e-7; exact Fourier-Motzkin C4 added)
2026-12-19T19:11:00Z  PHASE-A (h) blind/py/numerics_blind.py run: 55/56 (N3.8 model NaN fixed via closed-form divided difference; N5 Gevrey threshold 3 too tight, under revision)
2026-12-19T19:18:55Z  PHASE-A (h) numerics_blind.py final run: SUMMARY: 101/101 checks passed (N10 Lemma 6 moving-limit/IBP/weights added; N5 ceiling principled)
2026-12-19T19:20:18Z  PHASE-A (h) negative_controls.py: SUMMARY: 33/33 negative controls detected (NC7 asymptotic-depth control corrected; NC10 quadrature breakpoints)
2026-12-19T19:23:18Z  PHASE-A blind/BLIND_VERDICTS.md written: 12/12 SOUND; F=0 SG=0 FS=0 LRG=5 ES=2 OBS=9
2026-12-19T19:23:18Z  BLIND FREEZE: 9 files under blind/ hashed into hashes/BLIND_FREEZE_SHA256.txt (sha256 of freeze file: b5df4097fd5cfc67bb3856024165efa24ca0f1ab3d85b02fb652f32dbcdfb26d)
2026-12-19T19:23:24Z  PHASE-B start (unblinded): reading STATUS, HANDOFF, milestone, verify/*, PACKAGE/INPUTS
2026-12-19T19:29:34Z  PHASE-B unblinded reading done (STATUS, HANDOFF, milestone, AUDIT, PACKAGE, INPUTS, replay.py, build.sh, reproduce.sh, 5 scripts+logs, v1 REVIEW); v1 items cross-checked in main.tex
2026-12-19T19:29:41Z  PHASE-B replay start: sh verify/reproduce.sh --with-inputs in replay/alltime_rigidity_sub_beta3_v2 (PATH python3=3.15.0)
2026-12-19T19:29:46Z  PHASE-B replay end: reproduce.sh exit=0
2026-12-19T19:30:46Z  PHASE-B tamper controls start (10 cases on fresh copies under unblinded/mut/)
2026-12-19T19:30:58Z  PHASE-B tamper controls end: ALL TAMPER CONTROLS REJECTED
2026-12-19T19:31:31Z  PHASE-B direct shasum -c: PACKAGE 21/21 OK, INPUTS 62/62 OK; START==PACKAGE for 21/21; rebuild cmp IDENTICAL; overclaim scan clean
2026-12-19T19:32:28Z  PHASE-B v1 clean rebuild (scratch): label numbers compared with v2 build.log; scratch removed
2026-12-19T19:32:50Z  PROTOCOL-4 END hashes pinned: START==END for SHA256/STAT/DIRS; 62/62 sibling inputs unchanged
2026-12-19T19:36:15Z  REPORT REVIEW_SUB_BETA3_V2.md drafted (placeholders for timeline/hash table/final check)
2026-12-19T19:36:15Z  FINAL re-verification (post-report): START vs FINAL: SHA256=IDENTICAL STAT=IDENTICAL DIRS=IDENTICAL; INPUTS 62/62 OK; blind/=FROZEN-MATCH; tmp/ entries=0; stray scratch=0
```

Notes:
- Chunk 1 (L1–250) was read between the PHASE-A start (18:23:02Z) and the chunk-2 entry; the chunk-1 notes are in `blind/BLIND_NOTES.md`.
- The independent `cmp` rebuild ran between the replay end (19:29:46Z) and the tamper start (19:30:46Z); it is recorded in the 19:31:31Z entry.

---

## 11. Isolation and hygiene

- **No git commands** were run. **No registry, handoff, memory or milestone** file was created or modified. The CLAUDE.md handoff instruction was overridden by the brief.
- **No `/tmp` writes.** Every command exported TMPDIR to `tmp/` inside the audit directory, and `tmp/` is empty at the end. Python ran with `-B` and PYTHONDONTWRITEBYTECODE=1, single-threaded. All runs were in the foreground with logs redirected under `logs/` and `blind/logs/`.
- **Target and siblings read-only.** Writes happened only inside this audit directory. All replays, rebuilds and mutations ran on copies (`replay/`, `unblinded/rebuild/` (removed), `unblinded/v1build/` (removed), `unblinded/mut/` (removed)). The real target has no `.replay.*`, `.work` or `.make`.
- START == END for SHA-256, stat (size and mtime) and directories (§12). The 62 sibling inputs verified OK at START and END.

---

## 12. Start/end hash table (target `alltime_rigidity_sub_beta3_v2/`, 22 files)

| # | File | Size (B) | mtime (UTC) | START SHA-256 | END SHA-256 | Equal |
|---|---|---|---|---|---|---|
| 1 | `HANDOFF.md` | 6652 | 2026-12-19T18:09:31Z | `0432694327dd4f2f0bb38ea4a2b217c8a2b92b7e93da5bad793f50b18c75690b` | `0432694327dd4f2f0bb38ea4a2b217c8a2b92b7e93da5bad793f50b18c75690b` | ✓ |
| 2 | `PACKAGE.sha256` | 1740 | 2026-12-19T18:11:31Z | `9f118c6e4bd8133841cd78bdd16816c6402ed6a256eaa6bf89f220e9031d0856` | `9f118c6e4bd8133841cd78bdd16816c6402ed6a256eaa6bf89f220e9031d0856` | ✓ |
| 3 | `STATUS.md` | 5662 | 2026-12-19T18:09:31Z | `34284b50d31414eef1c3c1a05649c728d338d3d36d28dd0916be7de78234d7f9` | `34284b50d31414eef1c3c1a05649c728d338d3d36d28dd0916be7de78234d7f9` | ✓ |
| 4 | `milestone.json` | 9276 | 2026-12-19T18:11:31Z | `99ccc3e1f656be4dfa9942b8b58f3cd4c21a822e08c53f601dfd324093de4052` | `99ccc3e1f656be4dfa9942b8b58f3cd4c21a822e08c53f601dfd324093de4052` | ✓ |
| 5 | `paper/main.pdf` | 538467 | 2026-12-19T18:06:59Z | `a226d2dafbb2c86b02bce3cf0b8de6c4049343888991173bf1175d2e0f7ddb77` | `a226d2dafbb2c86b02bce3cf0b8de6c4049343888991173bf1175d2e0f7ddb77` | ✓ |
| 6 | `paper/main.tex` | 103678 | 2026-12-19T18:06:19Z | `37bb344c921ad259a3aee5d47a6b449b63d56ab908766e436869aefb20327d45` | `37bb344c921ad259a3aee5d47a6b449b63d56ab908766e436869aefb20327d45` | ✓ |
| 7 | `verify/AUDIT.md` | 8211 | 2026-12-19T18:11:31Z | `3e33059c296c4ee9c9888e487cecff2568d9df19a3c528b05b392fcd92845d03` | `3e33059c296c4ee9c9888e487cecff2568d9df19a3c528b05b392fcd92845d03` | ✓ |
| 8 | `verify/INPUTS.sha256` | 7293 | 2026-12-19T18:06:33Z | `2086dc05f8c050dfe8dbc6911bcd8d497e0cc054f1aed90938463706e9c93514` | `2086dc05f8c050dfe8dbc6911bcd8d497e0cc054f1aed90938463706e9c93514` | ✓ |
| 9 | `verify/build.log` | 2176 | 2026-12-19T18:07:43Z | `962d4a21bdb58d446278afcaea3d2838c65bac9d6eb04b6041ccc3325216b769` | `962d4a21bdb58d446278afcaea3d2838c65bac9d6eb04b6041ccc3325216b769` | ✓ |
| 10 | `verify/build.sh` | 1355 | 2026-12-19T18:06:54Z | `522623ed2fc76d7071b3a42ebcd60047eefe8eca8354e637917e73cd8a88fecf` | `522623ed2fc76d7071b3a42ebcd60047eefe8eca8354e637917e73cd8a88fecf` | ✓ |
| 11 | `verify/chain.log` | 267 | 2026-12-19T18:06:54Z | `94b66e26396a391a4dad2eee4d30822433602211df67023f80d530eca3873d10` | `94b66e26396a391a4dad2eee4d30822433602211df67023f80d530eca3873d10` | ✓ |
| 12 | `verify/chain.py` | 4300 | 2026-12-19T17:56:42Z | `0b534ecd3aa411a13eb93ce8521bc9b10bff60133d529c1e3621924d68472640` | `0b534ecd3aa411a13eb93ce8521bc9b10bff60133d529c1e3621924d68472640` | ✓ |
| 13 | `verify/intervals.log` | 184 | 2026-12-19T18:06:57Z | `4bda23c8f5be98377bfcfb828027c2e21c6aa7ad12f526e65b3fe24a9a8a6d7b` | `4bda23c8f5be98377bfcfb828027c2e21c6aa7ad12f526e65b3fe24a9a8a6d7b` | ✓ |
| 14 | `verify/intervals.py` | 2586 | 2026-12-19T18:04:37Z | `71643b1f75e4bc6fc1cdd77a2a003924628c836fb99f6b83670d845d1654d37c` | `71643b1f75e4bc6fc1cdd77a2a003924628c836fb99f6b83670d845d1654d37c` | ✓ |
| 15 | `verify/ledger.log` | 3376 | 2026-12-19T18:06:54Z | `85008d68a438f8277f3e35a76b2d09451d15e84bd387fcdf1bcdfc2354bd889e` | `85008d68a438f8277f3e35a76b2d09451d15e84bd387fcdf1bcdfc2354bd889e` | ✓ |
| 16 | `verify/ledger.py` | 9463 | 2026-12-19T18:06:54Z | `ece1a9e7611bc0b7ac1a9ec9953423ffae3bd7dcdb7a622275d234e0f9b9a28f` | `ece1a9e7611bc0b7ac1a9ec9953423ffae3bd7dcdb7a622275d234e0f9b9a28f` | ✓ |
| 17 | `verify/matrix.log` | 705 | 2026-12-19T18:06:56Z | `959f2627635a66f1d3c4ee16b2f1f76bbe09084fece5bd8dfe33acbb4440d6f8` | `959f2627635a66f1d3c4ee16b2f1f76bbe09084fece5bd8dfe33acbb4440d6f8` | ✓ |
| 18 | `verify/matrix.py` | 3463 | 2026-12-19T18:04:18Z | `3478d9e260c9429d8efa92c9dd0fdd2eac4e901d80c3dbce6ad4d9a16f81bec6` | `3478d9e260c9429d8efa92c9dd0fdd2eac4e901d80c3dbce6ad4d9a16f81bec6` | ✓ |
| 19 | `verify/replay.py` | 9387 | 2026-12-19T18:07:41Z | `cb97110c17e35475e29e69e18fdcdf6315b4a731dcd558452d0fd5112ac2857f` | `cb97110c17e35475e29e69e18fdcdf6315b4a731dcd558452d0fd5112ac2857f` | ✓ |
| 20 | `verify/reproduce.sh` | 573 | 2026-12-19T17:56:42Z | `26512f78686b518e40c8cfa538d89bf4447d63dea9bb975cd613eaef467a06e7` | `26512f78686b518e40c8cfa538d89bf4447d63dea9bb975cd613eaef467a06e7` | ✓ |
| 21 | `verify/windows.log` | 300 | 2026-12-19T18:06:54Z | `7e6e56cd01c4b39456495527d15cfe18c2e6585dc8d80a65ae0549984d57ffd1` | `7e6e56cd01c4b39456495527d15cfe18c2e6585dc8d80a65ae0549984d57ffd1` | ✓ |
| 22 | `verify/windows.py` | 4781 | 2026-12-19T17:56:42Z | `acef7401f5e7f81fa4ccc2fb214a1d2ae0504ed0129d2ed6072a0a6559d6b915` | `acef7401f5e7f81fa4ccc2fb214a1d2ae0504ed0129d2ed6072a0a6559d6b915` | ✓ |

START and END were pinned with `shasum -a 256` and `stat -f "%z %m %Sm %N"` over every file (LC_ALL=C sorted). `cmp` START_SHA256 vs END_SHA256, START_STAT vs END_STAT and START_DIRS vs END_DIRS (3 dirs: `.`, `paper`, `verify`) are all **IDENTICAL**: 22/22 files byte-identical, with unchanged size and mtime. Freeze-file SHA-256 of `blind/`: `b5df4097fd5cfc67bb3856024165efa24ca0f1ab3d85b02fb652f32dbcdfb26d`.

**Post-report re-verification** (`hashes/FINAL_*`): FINAL re-verification (post-report): START vs FINAL: SHA256=IDENTICAL STAT=IDENTICAL DIRS=IDENTICAL; INPUTS 62/62 OK; blind/=FROZEN-MATCH; tmp/ entries=0; stray scratch=0. The target is still byte-identical to START after this report was drafted.

---

## 13. Audit-directory index

| Path | Content |
|---|---|
| `blind/BLIND_NOTES.md` | Line-by-line notes, chunks 1–5 (frozen). |
| `blind/BLIND_VERDICTS.md` | 12/12 blind verdicts, register, predictions, numbering erratum (frozen). |
| `blind/py/{ledger_blind,numerics_blind,negative_controls}.py`, `blind/logs/*.log`, `blind/logs/eq_map.txt` | Blind computations and logs (frozen). |
| `hashes/START_*`, `hashes/END_*`, `hashes/BLIND_FREEZE_SHA256.txt` | Pinned hashes. |
| `replay/` | Isolated mirror (22 package files plus 62 inputs) on which `reproduce.sh --with-inputs` passed. |
| `unblinded/py/make_replay.py`, `unblinded/py/tamper.py`, `unblinded/rebuild_evidence/` | Phase B tooling and rebuild evidence. |
| `logs/` | Timeline, replay, rebuild, tamper, direct hash checks, inputs composition, v1 label check, overclaim scan. |
