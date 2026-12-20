# Independent blind cross-model audit: `frontier_c_gemini_gevrey_echo_barrier_k2`

- **Target:** `recurrence/frontier_c_gemini_gevrey_echo_barrier_k2/`. 19-page paper, 13 numbered statements,
  39 labeled equations. Topics: Gevrey-gliding obstructions, the k = 2 vacuum-corner Hardy singularity and echo
  cascade, and direct unprepared high-harmonic Gevrey-s forward horizons.
- **Author model:** Gemini Neon XHigh. **Auditor:** Claude Opus 5.5 (cross-family).
- **Audit window (UTC):** 2026-12-20 02:54:31Z to 05:03:34Z (final re-check). Local clock UTC−6, local date
  2026-12-19.
- **Audit directory:** `recurrence/independent_audit_gemini_gevrey_k2_20261219/`. This is the only place anything
  was written.
- **Protocol:**
  - START pins.
  - Phase A, strictly blind: only `paper/*.tex` opened, all 1595 lines read in 7 chunks of ≤ 250 lines with
    notes after each.
  - 12 independent scripts.
  - 13/13 verdicts, then freeze.
  - Phase B, unblinded: documents, replay, hashes, PDF.
  - END pins compared with START.

---

## 0. Bottom line

**No fatal error and no substantial gap. All 13 numbered statements survive at the level of rigour the paper
claims** (several are explicitly formal, sketch-level, or conditional on (R), (H-Per)/(H-BS) and on provisional
project manuscripts).

Every headline mechanism and exponent that can be tested was reproduced independently, on the actual k = 2
(n = 7/2) Lane–Emden star where it matters:
- pericenter Fresnel focusing ξ^{-1/2} → ξ^{-5/2} → ξ^{-3} and the glided frequency c_0Tξ (Theorem 2);
- the one-sided Hardy singularity −δ²log|δ| + iπδ_+², with its −4π/η³ spectrum and the H^{5/2} log divergence
  (Theorem 5);
- the unique echo chain, peak times and the t^{r−3} law (Theorem 6);
- the turning-point Schur bound ‖S_m‖ ≤ C|m|^{-1/2} on real orbits up to m = 1024, with a sharp constant (Lemma 9);
- all four Theorem 11 horizons, including constants and log powers.

The main defect is **LRG-f**.
- Theorem 13(1)'s "in particular" F-norm decay envelope ‖U_f(t) − U_*‖_F ≤ C'ρ_p(1+t)^{-β} on [0,T_F] does not
  follow from the theorem's own tracking bound eq:probe-F.
- The error at T_F is a fixed fraction c² of ρ_p, while (1+T_F)^{-β} → 0.
- The tracking bounds themselves, and the H-norm envelope of Theorem 13(2), are fine.

Further findings:
- Five more local repairable gaps.
- Four formula slips.
- Fifteen editorial or scope slips, one of them found only after unblinding (ES-15: STATUS.md calls Theorem 11's
  force *bound* a force *decay*).

Overclaiming:
- There is **no Rung-7 or global-damping overclaim** anywhere in the paper, STATUS, HANDOFF, AUDIT or milestone.

Package replay:
- All PACKAGE (17 + manifest) and INPUTS (35) hashes verify.
- `sh verify/reproduce.sh --with-inputs` passes in an isolated replay copy, serially, in 5.2 s:
  - 96/96 exact pairs;
  - 19/19 numerical pairs;
  - 0 final TeX warnings;
  - a 19-page PDF byte-identical to `paper/main.pdf`, confirmed twice by the package and once by an independent
    auditor rebuild.
- No `.replay.*` or `.work` directory is left behind.

The target is **100% unchanged**: START = END for SHA-256, size, high-precision mtime, tree and directory mtimes.

## 1. Counts

| Stage | F | SG | LRG | FS | ES |
|---|---|---|---|---|---|
| Blind (frozen 04:52:20Z) | **0** | **0** | **6** | **4** | **14** |
| Final (after unblinding) | **0** | **0** | **6** | **4** | **15** |

Unblinding added one ES (ES-15, metadata) and withdrew or regraded nothing.

**Severity legend.** I fixed these definitions blind and then compared them with the repository legend found in
sibling reviews after the freeze:
- **F (Fatal):** a stated result is false, or its proof fails beyond repair without changing the claim.
- **SG (Substantial/Serious Gap):** repair needs a genuinely new argument or a materially stronger hypothesis.
- **LRG (Local/Repairable Gap):** a step is missing, invalid or misstated, and a short standard repair exists.
- **FS (Formula Slip):** a wrong constant, exponent, sign, index or range in a formula that does not affect the main
  conclusions.
- **ES (Editorial/Scope Slip):** notation, wording, metadata, citation or scope description.

**Reconciliation caveat.** The repo legend defines LRG as a repair "without changing any statement". Four findings
need a statement edit confined to an endpoint, a hypothesis class or an "in particular" sentence:
- LRG-b: s ≥ 1 → s > 1 in Theorem 2.
- LRG-f: shrink the window or reduce β in Theorem 13(1).
- FS-1: ≤ 4/3 → < 4/3.
- FS-3: C_c^∞ → G^s_c.

None needs a new idea (so none is SG), and none touches a headline mechanism or main estimate. I keep the frozen
grades. A maximally literal grader could promote LRG-b (the s = 1 sub-case) and LRG-f (the envelope sentence) to F
at sub-claim level. I record that as a caveat, not as a count change.

## 2. Verdicts on the 13 numbered statements

| # | Statement | Blind verdict (frozen) | Final verdict | Findings | Independent evidence |
|---|---|---|---|---|---|
| 1 | Prop 1: formal s_crit = 4 | FORMAL, consistent | **same** | ES-7, ES-8 | hand bookkeeping; b07 T6: ∏(D/l⁴) max = e^{4N}/(2πN)² at N = D^{1/4} vs torus e^{3N} |
| 2 | Thm 2: curved-orbit Gevrey-gliding no-go | mechanism correct; sketch-level proof; LRG | **same**. AUDIT.md shows the authors knew G^1_c = {0} (Thm 5 restricted to s > 1) but left Thm 2 at s ≥ 1, which corroborates LRG-b | LRG-a, LRG-b, LRG-c, ES-9 | b03 10/10 on actual orbits (Fresnel constant 1.8e−4; eq:afree-focus 2.2e−4; ξ^{-3} slope −3.024; ξ∂_xr envelope 1.8%; 3 negative controls); b00 S2 |
| 3 | Rem 3: physical vs glided | fair | **same** | — | re-derived |
| 4 | Prop 4: curved-coordinate / fixed-well barriers | correct, one FS | **same**. exact.py never tests s = 4/3 and repeats the endpoint slip (O-4) | FS-1 | 16π²i/k² re-derived; b07 T7 |
| 5 | Thm 5: vacuum-corner Hardy singularity and Gevrey blowup | correct, conditional on (H-Per)/(H-BS) and imports; LRG | **same** | LRG-d, FS-2, ES-11 | b00 S3; b04 9/9 (both-side −2log\|δ\| curvature, Plemelj, one-sided −4π/η³ with 2 cutoffs, 16π² log-divergence slope, exponent −3+(s−1)/(2s), window fraction, 2 negative controls) |
| 6 | Thm 6: vacuum-corner echo cascade vs apocenter dispersion | core (raw J_Q^0) correct; LRG and FS | **same**. numerical.py's own apocenter check uses a Gevrey bump, matching the FS-3 repair (O-5) | LRG-e, FS-3, ES-13 | b00 S4/S5 (r ≤ 5, K ≤ 9); b05 E1 (unique chain for 2 ≤ K ≤ 12; wider window gives 65 counterexamples), E2 (t^{r−3}, r = 1..4, 1 + O(1/t)), E4 (Gram sign-definiteness on the star), E5 (FS-3 counter-model) |
| 7 | Rem 7: epistemic scope | fair, wording too strong | **same** | ES-10 | — |
| 8 | Prop 8: analyticity across turns; Gevrey free decay | correct | **same** | ES-4 | Liouville Jacobian = 1; b01 B01.5 (twist sign on the star) |
| 9 | Lem 9: turning-point oscillatory Schur bound | correct; sharp on actual orbits | **same**. The package's own check is a toy model at m = 8, 32 only (O-1) | — | b06 5/5 (two levels, slopes −0.482/−0.480); b06b–d up to m = 1024: Richardson √m‖S_m‖ = 0.926/0.935/0.943 < Γ = 0.9535; no √log m or m^{-1/3} loss; a-independent-phase control |
| 10 | Thm 10: "Sharp" K^{-2} echo contraction | correct at sketch level given the imports | **same** | ES-5, ES-6 | all three terms re-derived; b07 T1: Σ_{\|m−n\|=K}(\|m\|\|n\|)^{-1} = 4(H_K+H_{K−1})/K ≲ K^{-1}log K |
| 11 | Thm 11: direct unprepared forward horizons | correct, conditional on (R) and imports | **same**, plus ES-15 (STATUS.md calls the bound "decay") | ES-1, ES-15; scope S-1 | eq:b-true, eq:b-lin, eq:mu-bound, eq:master-force re-derived; b07 T2/T2b/T3/T3-neg/T8 |
| 12 | Rem 12: trade-offs | fair and honest | **same** | — | — |
| 13 | Thm 13: visible-probe damping in F and H | tracking bounds correct; the (1) "in particular" envelope is not established; LRG | **same**. The package checks only tracking, and its own K^{7/8} example lies inside the failing range (O-3) | LRG-f, FS-4, ES-7, ES-12, ES-14 | b07 T4/T4b (sup_t E(t)(1+t)^β diverges on [0,T_F]; threshold ε ≥ (ν+1)/(2ν²+3ν)); T5/T5b ((2) envelope holds for K = δ^{-ν}, δ^{-4ν}, e^{δ^{-1/2}}; T_H = cδ^{-5/3}L^{-4/3}) |

**Result: 13/13 survive.** Two are formal or heuristic by design and labeled as such (Prop 1, Rem 3). Three are
conditional on stated premises (Thm 5, Thm 11, Thm 13). The verdict on every statement depends on the six
provisional project manuscripts it imports (S-2).

## 3. Findings

### 3.1 Local repairable gaps (6)

- **LRG-a (Thm 2, Gevrey norm on P_int).** The norm is defined by Fourier transform in the action–angle chart, but
  Ã_free(T) and h_lin(T) are not supported in P_int.
  - Repair: insert a fixed Gevrey cutoff in the norm's definition.
- **LRG-b (Thm 2, s = 1).** G^1_c(P_int) = {0}: compactly supported real-analytic functions vanish. So "for every
  s ≥ 1" and "not even in the analytic case s = 1" are vacuous in the paper's own framework, and the "Gaussian
  truncation" mentioned is neither analytic-and-compact nor supported in the chart.
  - The authors noticed exactly this for Thm 5 (AUDIT.md: "restricted to g(0) ∈ G^s_c (s > 1)").
  - Repair: state Thm 2 for s > 1, or redo s = 1 in an analytic class without compact support.
- **LRG-c (Thm 2, linear/quadratic extensions).** The adiabatic boundary terms re-derive correctly. The Volterra step
  (K_int * A_free) = O(ξ^{-2})A_free is asserted heuristically.
- **LRG-d (Thm 5, remainder).** eq:hardy-sing is stated with remainder o(δ²). The conclusions ∉ C^{1,1}_loc ∪
  H^{5/2}_loc need the remainder in C^{1,1} ∩ H^{5/2}. Prefactor variation also generates δ³log|δ|, which is not C³.
  - Repair: state a C^{2,1/2}-type remainder.
- **LRG-e (Thm 6, dressed remark).** (I−K*)^{-1} after each J_Q^0 preserves the t^{r−3} power. The sign-definiteness
  used for c_r ≠ 0 does not survive K^+((K−j)²x_res²).
  - Repair: say "generically non-zero".
- **LRG-f (Thm 13(1), envelope).** "In particular, for K = ⌊δ^{-ν}⌋ (ν > 1), ‖U_f(t)−U_*‖_F ≤ C'ρ_p(1+t)^{-β} with
  β = min(31/25, 1/(ν+1)) across [0,T_F]" does not follow from eq:probe-F.
  - The second error term at t ≈ T_F equals c²·log(2+T_F)/log(2+K/δ) ≈ c², a constant.
  - Even on the "e.g." window cδ^{-1}K^{1−ε}, the envelope needs ε ≥ (ν+1)/(2ν²+3ν) (3/14 at ν = 2).
  - The package's own example T_F ∝ K^{7/8} (ε = 1/8; exact.py l.166–168, exact.log l.92) violates this.
  - Verified time-resolved (b07 T4b: sup_t E(t)(1+t)^β grows from 1e5 to 1e124 as δ goes from 1e−8 to 1e−128).
  - Repair: shrink the window, lower β = β(ν,ε), or state damping down to the floor (δ + c²)ρ_p.
  - The H-norm envelope of (2) is valid (b07 T5b), so "visible-probe damping" survives in 𝓗.

### 3.2 Formula slips (4)

- **FS-1 (Prop 4(2)).** "1 < s ≤ 4/3" should be "1 < s < 4/3". At s = 4/3, echo-peak coverage
  l ≤ (l³/δ)^{s−1} holds with a δ^{-1/3} margin (the proof's own criterion; b07 T7).
- **FS-2 (Thm 5).** The crossing-avoidance range "1 ≤ n < m" should be "1 ≤ n < p_0", the resonant range the proof
  uses. Harmless, since crossings give only Δ³log|Δ|.
- **FS-3 (Thm 6(2), eq:apocenter-gain).** With a, Z ∈ C_c^∞ the weak bound is only O_N(t^{-N}), not e^{−ct^{1/s}}.
  - Counter-model b05 E5b: a lacunary C^∞ amplitude has an effective rate c_eff → 0, while a Gevrey-2 amplitude keeps
    c_eff ≈ √(2h).
  - Repair: assume G^s_c. The package's numerical check already uses a Gevrey bump.
- **FS-4 (Thm 13 proof).** "V'∂_wb costs … ≪ ρ_p²" should read ≈ poly·ρ_p^{3/2}. That is still ≪ δρ_p, so nothing
  changes.

### 3.3 Editorial / scope slips (15)

1. **Notation overloads:**
   - T: radial period vs horizon, plus the transport operator 𝒯.
   - k: polytropic index vs harmonic.
   - s: Gevrey index vs time variable.
   - D: flow derivative vs spectral densities.
   - δ: amplitude vs local variable.
   - α_m vs α_l.
   - c_0 / c_tw used for three different constants.
2. **Unit clash:** x_* and Λ_* are squared frequencies while x = Ω, in "p_0²Σ ∉ {n²x_*, n²Λ_*}".
3. **Raw label:** "\texttt{prop:vacuum}" is printed in the PDF.
4. **Prop 8:** "c_tw − |∂_ℓθ|/T_* ≥ c_tw/2" does not follow from eq:Tstar. The pointwise chain ≥ |∂_ℓx|/2 does.
5. **Thm 10 wording:** "Sharp" is unsupported (no lower bound). Abstract, §1, STATUS and HANDOFF drop the δ(1+T),
   δ/K and δ√T/K² factors.
6. **Thm 10 proof:** a_m(V_I) is written with T pulled out; the rigorous form is a_m(sV_I).
7. **Premise ledger (main.tex 184–207; repeated in STATUS and AUDIT; ambiguous in milestone `scope_limits`):**
   - (R) is attributed to Thm 11 only, but Thm 13 also assumes (R).
   - The formal Prop 1 is listed among "unconditional analytic results".
8. **Prop 1:** "η ≫ l⁴" vs the δη ≳ l⁴ needed for amplification (clarity).
9. **Thm 2:** "nondegenerate stationary point" asserted, but ∂_θ²r(θ_0) ≠ 0 is not assumed. Harmless for a lower
   bound; it holds on the b03 orbit.
10. **"Rigorous" wording:** "rigorous barrier" (Rem 7), "rigorously negative" (abstract), "fails rigorously" (STATUS)
    and "Ruled out rigorously" (AUDIT) overstate the sketch-level proofs of Thm 2/6.
11. **Thm 5 proof:** c_0 should read εc_0 in the κ choice.
12. **Thm 13 proof:** ε_J is silently redefined as the third Thm 10 term only.
13. **eq:cr-formula:** ψ_K and Z_{K−r} are undefined, so the explicit prefactor is unverifiable.
    - The auditor recount differs by π²K²∏n_j/2^r, a pattern consistent with convention choices.
    - Neither exact.py nor numerical.py checks this constant.
14. **Thm 13 β wording:**
    - "Explicit β_0" is not displayed; one valid choice is (1/12)/(4/3+1/ν) (b07 T5b).
    - min(31/25, 1/(ν+1)) is vacuous for ν > 1.
15. **(Phase B, metadata) STATUS.md "force decay":** it says Theorem 11 proves "simultaneous L²/uniform force decay
    through T". eq:master-force is a uniform smallness bound sup_t‖U_f−U_*‖_F ≤ Ce^{−(3/4)c_1K^{1/s}}; no time decay
    is claimed or proved. The paper itself says "force bound".

### 3.4 Scope remarks (not counted)

- **S-1.** "Beating 15A's δ^{-4/3}" compares different launch classes.
  - Here Q is pre-phase-mixed: its force at t = 0 is e^{-c_0K^{1/s}}, with radius e^{-c_1K^{1/s}}.
  - With unit constants, 2^{-1/2}δ^{-2}L^{-7/2} overtakes δ^{-4/3} only for δ ≲ 4.6e−7 (b07 T8).
  - "W^{3,∞}-small" means δK² = (log 1/δ)^{-2}.
  - All of this is disclosed in Rem 12 and in the STATUS table.
- **S-2.** Every imported estimate rests on six provisional, unrefereed project manuscripts plus earlier certificates.
  The paper and STATUS state this. Those manuscripts were not audited here; their hashes were verified (35/35 inputs).
- **S-3.** No Rung-7 or global-damping overclaim. Contract clause 7 is marked OPEN in the paper (main.tex 239–259),
  STATUS, HANDOFF, AUDIT and milestone.

### 3.5 Observations from unblinding (not counted)

- **O-1.** The package numerics are toy models:
  - 1D Fresnel integral;
  - model orbit r = r_0 + ½(1−cos θ);
  - model Schur family b = 1.1 − a at m ∈ {0, 8, 32} with ±0.15 tolerance;
  - scalar one-step cascade.
  The blind scripts tested the same claims on the actual k = 2 star; that is stronger and independent. Where the two
  can be compared they agree:
  - package Ω_max/Ω_0 = 8.97025 vs blind 8.9703;
  - package R_* = 9.535805 vs blind ξ_1 = 9.535805;
  - u02: package toy ratio ‖S_32‖/‖S_8‖ = 0.535 vs blind actual-orbit 0.585 (pre-asymptotic).
- **O-2.** exact.py's 96 pairs are rational arithmetic on hard-coded exponents and constants. Examples:
  - the "Blow 2A amplification" margin does not depend on s;
  - the Hardy-FT constants are typed in as ±2 rather than computed.
  The package correctly describes them as supplying zero proof inputs.
- **O-3.** The request mentions "54 numerical diagnostics". The package contains **19 numerical pairs**, i.e. 19
  diagnostics plus 19 rejected controls = 38 values. All pass. The count 54 matches nothing in the package.
- **O-4.** exact.py's K_ll echo-compatibility check drops the δ factor in t = l³/δ ("need l ≤ (l³)^{s−1}"). It therefore
  reproduces the FS-1 endpoint slip, and it never evaluates s = 4/3.
- **O-5.** numerical.py's apocenter check uses a Gevrey bump, which is exactly the hypothesis FS-3 asks for.
- **O-6.** AUDIT.md's "Overclaiming visible-probe F-norm tracking" row shows the authors caught the tracking-window
  issue at K^{4/3}. They did not catch the envelope sentence (LRG-f).

## 4. Independent blind verification (Phase A; frozen)

All scripts are auditor-written. Run single-threaded (OMP, OPENBLAS, VECLIB, MKL and NUMEXPR thread counts = 1),
`python3 -B`, foreground, TMPDIR inside the audit dir. Own Lane–Emden n = 7/2 solver (DOP853, rtol 1e−13) and own orbit
geometry. **73 PASS, 2 FAIL.**

| Script | Target | Result | Key numbers |
|---|---|---|---|
| b00_symbolic | eq:aa-vlasov, Thm 2(2), Thm 5 δ-expansion, Thm 6 algebra, eq:b-lin | 14/14 | exact sympy identities (r ≤ 5, K ≤ 9) |
| b01_lane_emden_premises | star premises | 8/8 | ξ_1 = 9.5358053; ρ ~ (R−r)^{7/2}; Ω_max/Ω_0 = 8.9703; ∂_EΩ < 0 (312/312); twist > 0; x_res attained |
| b02_modal_identities | eq:alpha-harm, measure, eq:field-modal | 4/4 | 8e−12; mass to 9e−9; 8π² to 7.5e−9; 4π² rejected |
| b03_pericenter_focusing | Thm 2(1) | 10/10 | Fresnel c_* (arg −π/4) to 1.8e−4; A ~ ξ^{-5/2} to 2.2e−4; α_l ~ ξ^{-3}; envelope theorem 1.8% |
| b04_hardy_singularity | Thm 5 | 9/9 | −2log\|δ\| curvature both sides; −4π/η³ to 4e−5; 16π² slope; blow-up exponent; y^{5/2} control |
| b05_echo_cascade | Thm 6 | 6/6 + 1 doc | unique chain; t^{r−3}; Gram > 0; FS-3 counter-model; c_r recount (doc) |
| b06_lemma9_schur | Lem 9 | 5/5 | √m‖S_m‖ flat, slope −0.48 on two levels; a-flat control no decay |
| b06b_lemma9_highm | Lem 9, m = 512 | 1 PASS, **1 FAIL (auditor criterion)** | L5 raw increments non-monotone, an m/N grid effect, still ≪ √log m increments |
| b06c_lemma9_asymptotic | Lem 9 sharp constant | 2 PASS, **1 FAIL (auditor criterion)** | Γ = 0.95350 (bulk); L7 raw G3 values above Γ at m ≥ 512 (unconverged grid) |
| b06d_lemma9_richardson | resolves L5/L7 | 2/2 | first-order E_∞ + c/N fits to ≤ 1.3e−3; c ∝ m; extrapolated 0.926/0.935/0.943 < Γ |
| b07_horizon_arithmetic | Thms 10, 11, 13; Props 1, 4(2) | 12/12 | lattice-sum closed form; T → 2^{-1/2}δ^{-2}L^{-7/2}, (1/3)δ^{-3}L^{-3/2}; LRG-f time-resolved; Thm 13(2) envelope; FS-1; crossover 4.6e−7 |

The two FAILs are the auditor's own convergence criteria applied to raw values from grids that had not yet converged.
The discretisation error grows like m/N, and b06d's Richardson analysis settles both FAILs. They are disclosed and
the logs are unedited. Two auditor bugs were found and fixed before any verdict:
- a turning-point cancellation in u²;
- scipy `cumulative_simpson` dropping imaginary parts.
Details: `blind/BLIND_NOTES.md` §S.

## 5. Phase B: package replay and reproducibility

| Check | Result |
|---|---|
| `PACKAGE.sha256` on the original target | **17/17 OK**; manifest self-hash `d36285ea…` = START |
| `PACKAGE.sha256` on the replay copy | **17/17 OK** |
| `verify/INPUTS.sha256` on the original siblings | **35/35 OK**, at the start of Phase B and again at the end of Phase C |
| `verify/INPUTS.sha256` on the replay copy | **35/35 OK**; file digest `26fd8453…` = `check.py` INPUT_DIGEST |
| milestone.json evidence | 16 entries = PACKAGE rows minus the receipt (checked by `check.py`; also matches START hashes) |
| `sh verify/reproduce.sh --with-inputs` | **exit 0**, 5.17 s real, serial, foreground, in `replay/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_gemini_gevrey_echo_barrier_k2/` |
| exact diagnostics | **96/96 pairs**, all controls rejected; output `cmp`-identical to `verify/exact.log` |
| numerical diagnostics | **19/19 pairs**, all controls rejected; output `cmp`-identical to `verify/numerical.log` (see O-3 on "54") |
| TeX | two clean 3-pass builds; pass-2 and pass-3 `.aux` identical; **0 final warnings, bad boxes, missing characters or undefined references** |
| PDF | **19 pages**, text and grayscale raster checks pass; both rebuilds `cmp`-identical to `paper/main.pdf` and to each other |
| Independent auditor rebuild | own 3-pass pdflatex (same SOURCE_DATE_EPOCH and FORCE_SOURCE_DATE settings) into `unblinded/build/b1`: **`cmp` byte-identical** to `paper/main.pdf`, SHA-256 `768e806d…`, 19 pages, final log 0 LaTeX/package/pdfTeX warnings, 0 over/underfull, 0 missing characters, 0 undefined |
| Inventory | 57 labels, 9 cited items, 13 statements (6 theorems, 3 propositions, 3 remarks, 1 lemma), 39 equations: all as claimed |
| Leftovers | no `.replay.*`, `.work*` or `__pycache__` anywhere; replay package still exactly 18 files (closed membership) |

## 6. Overclaiming check

- **Rung 7 / global C-POS-HIGH:** stated OPEN in the abstract, the scope section, STATUS, HANDOFF, AUDIT and the
  milestone summary. **Zero overclaim.**
- **Physical instability:** Rem 7, STATUS and HANDOFF disclaim it explicitly. ✓
- **Residual overstatements:** ES-10 ("rigorous") and ES-15 ("force decay"), both metadata or wording. They do not
  amount to a global-damping claim.

## 7. Blind vs unblinded

| Item | Blind (frozen) | After unblinding | Change |
|---|---|---|---|
| Counts | F0 SG0 LRG6 FS4 ES14 | F0 SG0 LRG6 FS4 ES15 | +ES-15 (STATUS.md "force decay") |
| 13 verdicts | as in §2 | identical | none |
| LRG-b | s = 1 vacuous | corroborated by AUDIT.md (authors restricted Thm 5, not Thm 2) | none |
| LRG-f | envelope not implied | corroborated: package checks only tracking, its K^{7/8} example violates the envelope | none |
| FS-1 | endpoint s = 4/3 | corroborated: exact.py drops δ and never evaluates s = 4/3 | none |
| FS-3 | Gevrey hypothesis needed | corroborated: the package test uses a Gevrey bump | none |
| ES-7 | ledger omits (R) for Thm 13 | repeated in STATUS and AUDIT; ambiguous in milestone | none |
| ES-13 | c_r constant unverifiable | not checked by the package either | none |
| Pre-registered expectations E-B1..E-B3 | stated before unblinding | all three borne out | — |
| Ω_max/Ω_0 | 8.9703 (blind) | package 8.97025 | agreement 5e−5 |

## 8. 39-equation ledger

The full table is in `blind/BLIND_VERDICTS.md` (frozen). The categories do not overlap and sum to 39:
- 32 re-derived or confirmed, 21 of them also confirmed by script.
- 4 definitions or hypotheses: eq:split, eq:nondeg, eq:Qdef, eq:launch-test.
- 1 formal: eq:scrit-bound.
- 1 unverifiable constant: eq:cr-formula.
- 1 with FS-3: eq:apocenter-gain.

No labeled equation was found false. LRG-d attaches to eq:hardy-sing's remainder, and LRG-f to the sentence after
eq:probe-F.

## 9. UTC timeline (from `TIMELINE_UTC.md`)

- 2026-12-20T02:54:31Z  Phase 0: audit tree created (TMPDIR inside the audit dir)
- 2026-12-20T02:54:41Z  Phase 0: START SHA-256 + stat pinned for 18 target files
- 2026-12-20T02:54:48Z  Phase A (BLIND) start: only paper/*.tex opened
- ~2026-12-20T03:22Z    all 1595 lines read (7 chunks, notes C1–C7)
- 2026-12-20T03:34:38Z  blind scripts started (b01)
- 2026-12-20T03:54:01Z  **DEVIATION.**
  - An over-long b02 run (old unvectorised version) exceeded the 600 s tool limit.
  - The harness auto-backgrounded it (task bsm0h1yx6) and wrote its own task-output file under
    `/private/tmp/claude-501/…/tasks/bsm0h1yx6.output`. That file held only shell time/echo lines; Python output went
    to blind/logs.
  - Stopped via TaskStop.
  - No audit script wrote to /tmp.
- 2026-12-20T04:13:45Z  b00–b03 pass (count for b01 corrected later to 8)
- 2026-12-20T04:38:39Z  b04–b07 (b06b-L5 and b06c-L7 auditor-criterion FAILs, resolved by b06d)
- 2026-12-20T04:52:20Z  b07 extended to 12/12. Count correction: 73 PASS / 2 FAIL. BLIND_VERDICTS written.
- 2026-12-20T04:52:20Z  **BLIND FREEZE:** 25 files → `hashes/BLIND_FREEZE_SHA256.txt` (self-hash `838ff1df…`)
- 2026-12-20T04:52:27Z  Phase B start (first opening of STATUS, HANDOFF, milestone, verify/*)
- 2026-12-20T04:54:35Z  replay mirror built (18 package files + 35 inputs)
- 2026-12-20T04:54:58Z  reproduce.sh started; 04:55:04Z finished (exit 0)
- 2026-12-20T04:58:12Z  Phase C: END pins written, compared with START; blind/ re-verified against the freeze (25/25)
- 2026-12-20T05:00:28Z  writing this review (final entries are appended in `TIMELINE_UTC.md`)

## 10. START / END pins of the target (all 18 files)

START = END for every file:
- **SHA-256:** `START_SHA256.txt` and `END_SHA256.txt` are byte-identical (file hash `1d845e05…`).
- **Size and high-precision mtime:** `START_STAT.txt` and `END_STAT.txt` are byte-identical (`1ac8b10e…`).
- **Tree:** 21 entries, identical.
- **Directory mtimes:** 3 directories, identical.

**100% IDENTICAL.**

| File | SHA-256 (START = END) | Size (bytes) | mtime (UTC) |
|---|---|---|---|
| `HANDOFF.md` | `925d8ef944475d41dd61bdc0351365582930eb637fa5597854f0bf077f9df297` | 7615 | 2026-12-20T02:36:03Z |
| `PACKAGE.sha256` | `d36285eacfd2aba83974d44655867ac77cb7cf66522439f1edfc4829e9c363b9` | 1405 | 2026-12-20T02:36:17Z |
| `STATUS.md` | `a16e1bd423da34b979c94c2f813a7a738f9e7156401d05c8a27d768c53ea2ef4` | 9030 | 2026-12-20T02:36:03Z |
| `milestone.json` | `7ae6874b2fcc97dd3fac5c5c1aeddec7fb80b9becc7d540050db0ea1feef20bd` | 10177 | 2026-12-20T02:36:17Z |
| `paper/edge.tex` | `04fa4e9fa00de7ede88cc952591fdc81f56491a97ef661aab2439a2be8b4c51d` | 20736 | 2026-12-20T02:33:39Z |
| `paper/horizons.tex` | `fd6a67d1be7c9447ca0683bb31a43ba0cdba69d59e891bc395bb386c2811d4a0` | 31730 | 2026-12-20T02:33:05Z |
| `paper/interior.tex` | `ba720744e29baf0048a265a0b8153e6925a8dcf1efcbc7677c41116b477005bd` | 18717 | 2026-12-20T02:33:05Z |
| `paper/main.pdf` | `768e806d610b27a766693fafc0ef699963b4c9c089197c52db25fa4a10d2a163` | 556494 | 2026-12-20T02:35:28Z |
| `paper/main.tex` | `6f4f99f16cd3f38d0c950e1a2dfc59b98eaa3aea46e826c0c5a0056bf83aaeda` | 17027 | 2026-12-20T02:34:02Z |
| `verify/AUDIT.md` | `84bb72aed2b1b54d2511c3c4a89e5e2bc62f75a154efd30e7a5dff8fffc8cdbe` | 6750 | 2026-12-20T02:36:03Z |
| `verify/INPUTS.sha256` | `26fd84534463365fd291a28d9856c3c702ae6f4f41d4def4e4134e891b88f398` | 4199 | 2026-12-20T02:34:11Z |
| `verify/build.log` | `fe210b8d4a6b169ea944942aba20255618a0047bf31216b4e6f998d61167cf08` | 308 | 2026-12-20T02:35:28Z |
| `verify/check.py` | `828f335c2c91e65a0544b60f1a875cca317874a25f18f61cd673e9abfbddf2f2` | 7342 | 2026-12-20T02:35:17Z |
| `verify/exact.log` | `7d0edb59e1ab9920b99b94293cad298eb7554682a26a04fad6f6c808ca14a6c3` | 5053 | 2026-12-20T02:28:36Z |
| `verify/exact.py` | `7948b31121ef18404cc6dfe4464c1b58c0d65eb99f67b421e49b0d23ca82be7a` | 9640 | 2026-12-20T02:26:13Z |
| `verify/numerical.log` | `c749c9807511f6a78281401a49b98a3bcfde7a9c1fd6d556305a9a89c66d4a7f` | 1630 | 2026-12-20T02:28:36Z |
| `verify/numerical.py` | `7dacc4d7ef33f8bafa7ca83c1de6a44f5e165320dd1478291200b7d805b3731c` | 16450 | 2026-12-20T02:28:32Z |
| `verify/reproduce.sh` | `4b729c58bb3b2b22a6ceb112c9ee94a3d895cf07adbbb5a08f9d17a581c6f3ae` | 2077 | 2026-12-20T02:35:17Z |

The 35 sibling inputs re-verified 35/35 against their pins at the end of the audit (`unblinded/logs/u03_inputs_original_end.log`).

## 11. Protocol compliance and deviations

**Followed:**
- **Git and records:** zero git commands; no shared registry, handoff, milestone or git state touched (the CLAUDE.md
  research-handoff instruction was overridden as requested); no memory files written.
- **Read-only targets:** the target and all sibling directories stayed read-only (proved by §10 and the INPUTS
  re-check). The replay ran only in the audit-local mirror.
- **Blinding:** Phase A opened only `paper/*.tex`. STATUS, HANDOFF, milestone, verify/*, PACKAGE.sha256, INPUTS.sha256
  and sibling REVIEW files were first opened after the freeze. START hashes were computed without displaying contents.
- **Shell and execution discipline:**
  - scripts written with the Write tool;
  - no here-docs, here-strings or process substitution;
  - TMPDIR set inside the audit dir;
  - all runs in the foreground with redirected logs, single-threaded, `python3 -B` (no `__pycache__`);
  - no `/tmp/zsh*` files exist.

**Deviations, disclosed:**
1. The one harness-written file under `/private/tmp/claude-501/…/tasks/` (timeline 03:54:01Z). It was created by the
   tool harness's auto-backgrounding, not by any audit command, and was left in place.
2. Two Unix-domain sockets, `/private/tmp/zeb_def_ipc_40139` and `_74904` (created 03:04:48Z and 04:05:19Z), are newer
   than the START pin. They belong to an unrelated process: no audit command creates sockets, and their PIDs were no
   longer running. They are reported for completeness only.
3. My own slip at ~05:05Z: the final manifest command ended with a stray no-op `cmp <(echo) <(echo)`, a zsh process
   substitution that breaks my no-process-substitution rule.
   - A probe with TMPPREFIX and TMPDIR pointed into the audit tmp/ showed that this zsh implements `<(…)` through
     `/dev/fd/N` (it printed `/dev/fd/11`, with no FIFO created).
   - So the slip wrote no file anywhere, and no `/tmp/zsh*` file exists.

## 12. Output inventory (audit directory)

- `REVIEW_GEMINI_GEVREY_K2.md`: this report.
- `TIMELINE_UTC.md`
- `blind/`, frozen:
  - `BLIND_NOTES.md`: C1–C7 chunk notes and §S script notes.
  - `BLIND_VERDICTS.md`: 13/13 verdicts and the 39-equation ledger.
  - `scripts/`: 12 scripts.
  - `logs/`: 11 logs.
- `hashes/`: START_{SHA256, STAT, TREE, DIRSTAT}, END_{SHA256, STAT, TREE, DIRSTAT}, BLIND_FREEZE_{SHA256, STAT}, and
  the final output manifest.
- `unblinded/`:
  - `scripts/u02_pkg_crosscheck.py`
  - `logs/` (u00 hash checks, u01 reproduce log and stderr, u02, u03)
  - `build/b1` (independent rebuild)
- `replay/landau-damping/…`: audit-local mirror (18 package files + 35 pinned inputs).
- `tmp/`: TMPDIR, holding only small auditor list files.
