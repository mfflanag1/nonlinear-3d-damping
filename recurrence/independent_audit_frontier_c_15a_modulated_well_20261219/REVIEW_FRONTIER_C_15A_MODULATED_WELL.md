# Independent hostile cross-model audit — Frontier C 15A (modulated well)

**Target:** `recurrence/frontier_c_modulated_well_global_damping/`, "Instantaneous stellar equilibria and
longer forward damping intervals" (20 pp., 12 numbered results, 52 numbered equations).
**Auditor:** Claude Opus 5.5 (cross-model; the package producer is Codex). **Date:** 2026-12-20 UTC.
**Protocol:** strict blind Phase A (paper TeX only) → SHA-256 freeze → unblinded Phase B (package, replay,
hashes) → END pin. Target and all sibling directories were kept read-only throughout.

## 1. Bottom line

- **The mathematics holds up.** None of the 12 numbered results is false or unproved as stated, under
  the paper's own disclosed premises. Theorem 1, Corollary 4 and Theorem 10 are conditional on
  explicitly listed imports ((R), the smooth linear theorem, the static gap, and the spherical-cutoff
  manuscript's lemmas). Corollary 4 is a conditional statement and is labeled as such.
- **One local repairable gap (LRG-1, Lemma 8).** The repair uses an estimate already in the paper, and
  no stated result changes.
- **One harmless formula slip (FS-1)** and **two editorial items** (ES-1, ES-2).
- **Package integrity is complete.** All 15 PACKAGE hashes, the 14 receipt evidence hashes and the 30
  pinned predecessor hashes match. All 50 paired diagnostics pass, and each paired control is
  rejected. The final log has 0 TeX diagnostics. Two fresh builds plus my own independent build are
  byte-identical to the distributed 20-page PDF. The target is 100% identical at START and END.
- **No overclaiming in the package.** Every mention of Rung 7, global damping and C-POS-HIGH says it
  remains open. The prompt's framing ("MAJOR TARGET C-POS-HIGH BREAKTHROUGH", "beating Chaturvedi–Luk
  by log³") is **not** made anywhere in the package, and is contradicted by STATUS.md line 11. The paper
  cites no external damping result.

### Finding counts

| F (fatal) | SG (significant gap) | LRG (local repairable gap) | FS (formula slip) | ES (editorial/scope slip) |
|:-:|:-:|:-:|:-:|:-:|
| **0** | **0** | **1** | **1** | **2** |

Definitions: **F** = a result is false or unproved as stated. **SG** = the proof needs a new idea.
**LRG** = a step fails as written but has a local repair. **FS** = a wrong formula that is harmless to
the conclusions. **ES** = an editorial or scope slip. Observations O-1 to O-4 (§4) are not counted.

## 2. Result-by-result verdicts (12/12)

The "Unblinded" column compares each blind verdict with the author's checks and package documents.

| # | Result | Blind verdict | Unblinded | Final |
|---|---|---|---|---|
| 1 | **Thm 1** Direct forward interval, T = cδ⁻¹log(1/δ) | VERIFIED, conditional on disclosed imports. Carries FS-1 and LRG-1 (via Lem 8). | exact.log has the same margins (17/20000, 3/20000, 1/375). STATUS row matches. | **VERIFIED (conditional)** |
| 2 | **Lem 2** Change of mean | VERIFIED | numerical.py has the orbit-mean checks | **VERIFIED** |
| 3 | **Prop 3** Instantaneous equilibrium & variation | VERIFIED | AUDIT.md rows 1–2 are consistent | **VERIFIED** |
| 4 | **Cor 4** One stopped bound for infinite time | VERIFIED, as a conditional statement | STATUS and HANDOFF label it conditional | **VERIFIED (conditional statement)** |
| 5 | **Lem 5** The B′ term | VERIFIED (the displayed bound is weaker than the one proved) | exact.py "inner/outer path" | **VERIFIED** |
| 6 | **Lem 6** Discarding fine scales | VERIFIED (uses the imported −∂_yΩ ≳ 1) | exact.py "high radial frequencies" | **VERIFIED** |
| 7 | **Lem 7** Two static derivatives | VERIFIED ((4.9) is exact symbolically) | exact.py "double static derivative" uses a scalar model; my check is the general operator identity | **VERIFIED** |
| 8 | **Lem 8** Local derivative of the field | VERIFIED WITH **LRG-1** | Not mentioned in the package | **VERIFIED with LRG-1** |
| 9 | **Lem 9** Phase correction on I | VERIFIED | HANDOFF item 5 (local X_I is essential) | **VERIFIED** |
| 10 | **Thm 10** Packet, T = δ^{-4/3} | VERIFIED, conditional on (R), plus the linear premises for the probe | exact.py packet exponents match | **VERIFIED (conditional)** |
| 11 | **Lem 11** Transverse oscillation | VERIFIED | exact.py "causal rectangles"; numerical.py "transverse cancellation" | **VERIFIED** |
| 12 | **Prop 12** Resonant pair of pulses | VERIFIED (constant 2) | numerical.py "delayed pulse", reference 2.0 | **VERIFIED** |

## 3. Focus items

### (a) Lemma 2 and Proposition 3: the instantaneous well
- **The construction is genuinely chart-free.** The mean is written as ∫χ(τ)Z(Φ_τ)dτ, with χ̂ supported
  below the minimum radial frequency. The change of mean interpolates between flows,
  Φ^Q_{τ−z}∘Φ^P_z, and uses the shear bound |∂_w r_τ| ≲ 1+|τ|. In that bound the period derivative
  √c₁/d is multiplied by ṙ ≲ d/√c₁.
  - b03/N6 checks the shear bound numerically, uniformly over orbits including near-circular ones. The
    control with √τ normalisation keeps growing.
- **The contraction identity holds exactly.** The identity (Π_P−Π_Q)φ(E_Q) = −(1−Π_P)(p_PQ(P−Q)) is
  checked in b02/S12, and the static gap gives the contraction in H.
  - Force-sup control comes from the indicator R² law (2.3) and Gauss's law.
  - Ball invariance uses ‖Z‖_∞ ≲ r₀^{2/3}.
- **The (2.6) variation bound is correct.** It rests on Π_P∂_t f = Π_P{R_f′∂_w(f−φ(E_P))}, which is
  checked symbolically in b02/S8 and S8b. ∂_w is then transferred onto Π_PZ.
  - Gives Var_𝒳P ≤ C∫η‖U_f−P‖_𝒴 for (H,H) and (B,F).
  - This is local uniqueness only, which is exactly what the paper states.

### (b) Corollary 4: the conditional global criterion
- **The bootstrap closes.** With β>1, Var_B P = O(δ) and the energy drift along true orbits is O(δ).
  The drift formula dE_P/dt = P_t − wR_f′ is checked in b02/S9. This gives η ≲ δ, which strictly
  improves both stops.
- **The tail rate is right.** The tail is δ²(1+t)^{1−β}, with a constant proportional to 1/(β−1). This
  gives the stated C′[δ(1+t)^{−β}+δ²(1+t)^{1−β}].
- **The limit identification is sound.** The limiting action pushforward and the weak limit of the
  projected laws are correctly identified. The paper explicitly disclaims weak convergence of f.
- **Hypothesis (2.7) is unproved, and the paper says so** (Scope, Seventh condition).

### (c) Theorem 1: the direct forward interval
- **Weight e^{−Mδt}.** Choosing M large and then Mc < a/2 recovers the unweighted bound at a cost of
  δ^{−a/2}, which is below X/2.
- **Static coordinate B₀.** B₀ = (1−𝓜₀)⁻¹U_{Πq}. The key cancellation is
  U_f−P = L + B − (P−U_*−B₀). It gives ∫‖U_f−P‖_H ≲ δ, hence Var_H P ≲ δ² and cubic accuracy δ³. This
  supersedes the cruder ‖B₀‖ ≲ δ^{2−a/2} from (4.11).
- **(4.9) "double" true-flow identity.** It is verified symbolically for generic q, F, B₀, A (b02/S5).
  The control that drops ½B₀²F fails, as it should.
- **Phase restart on h_* = δ^{−1+3/2000}.**
  - The losses in units of 1/20000 are (b+3a)/2 = 13, a+u₀/2 = **17**, 2b−u₀ = 10 and
    a+b−u₀/2 = 7. The maximum is 17/20000 < b = 20/20000 (b01, exact). The 17/20000 is the maximum
    loss; the margin is 3/20000.
  - The admissible u₀ window is (1/1000, 9/5000), and 3/2000 lies inside it.
  - Counterfactual: charging TX on every interval would cost a+b = 22/20000 > b. This confirms the
    paper's remark that the local X_I is essential.
- **Uniform force.** The ball estimate ‖U_q′‖_∞ ≲ ‖q‖_∞^{1/3}‖q‖_2^{2/3} is correct with L², not L¹
  (b03/N1, with an L¹-exponent control).
  - The floor exponent 631/375 exceeds 1+17/25 by exactly 1/375. Since
    sup_δ δ^{1/375}log^{17/25}(1/δ) ≈ 22, this is absorbed in a fixed constant.
- **Support confinement, including zero-height labels.** ∫‖A′‖_∞ ≲_log δ^{1−b}, and the residence
  estimate covers the central labels.
- **Disclosure is honest.** (R), the smooth linear theorem, the period/edge tests and the
  [cutoff] Thm 4 initial interval are all disclosed (main.tex 94–109, 474–478). The paper states that
  "None of the numerical parts of these premises is verified here."

### (d) Theorem 10 and Lemma 11: the oscillatory packet
- **Parameters check out.** M = δ^{−1/4}, d = M^{−5} = δ^{5/4}, T = M^{16/3} = δ^{−4/3}. The phase C¹
  size is dM = δ, and dT = M^{1/3}.
- **α = 7/8 gives the gain.** dTM^{−7/8} = M^{−13/24}, so the coefficient is O(M^{−1/2}) even after the
  log factor. The threshold is α > 5/6, and the α = 1/2 control fails.
- **Separated time-rectangle transform.** Exact cover, causality, per-generation disjointness and
  ⌈log₂S⌉ generations are all verified (b04). The swapped-halves control breaks causality.
- **Harmonic absorption n = m ± 1 holds**, with the |m|/|n| ≤ 2 cancellation.
  - The Hölder modulus h√log(2/h) of the sine map is **numerically sharp**: the ratio is flat at about
    0.45. d/h grows, so the map is not Lipschitz and α < 1 is genuinely needed (b03/N8).
- **Exponents are exact.** μ = δ^{11/3}, sup‖b‖₂ ~ δ^{20−17/12}, ‖b‖_∞ ~ δ^{12−17/12} ≪ δ⁹, and
  δ¹² ≤ d(1+T)^{−3} = δ^{21/4}. For the probe, M^{−1/6} = T^{−1/32} = δ^{1/24}, and
  Tμ(ρ²+sup b) = ρδ^{11/12}.

### (e) Section 7 and Proposition 12
- **(7.1) is exact.** The frozen-well Duhamel identity is verified symbolically, with a sign control
  (b02/S10).
- **Pulse selection holds.** With s ≈ L and t ≈ 2L, the phase (m−2n)Lx together with |m−n| = 1 leaves
  only (2,1) and (−2,−1). The trig reduction gives −2xV₂Z₁cos(2φ₁−φ₂), and the limit constant
  **2**∫xΩ_E A V₂Z₁ζ̂(2x)ζ̂(x) is confirmed symbolically (b02/S14b).
- **The numerical model confirms the limit with relative error 1.5·10⁻⁵ at L = 200** (b03/N2). Four
  adversarial controls give zero: V₂ = 0, Z₁ = 0, an output window at 3L, and e^{iMℓ} transverse
  oscillation.
- The paper honestly calls this an operator lower bound only.

## 4. Findings in detail

**LRG-1: Lemma 8, proof of (5.2), main.tex 865–870.**
- *The step.* The text says: "A phase source in L¹_tL² ∩ L²_tL² gives an H¹ estimate … For pḂ₀ use
  (4.11) and ‖Ḃ₀‖_H ≲ Q at every time."
- *Why it fails as written.* Those two inputs give only ‖pḂ₀‖_{L²(I;L²)} ≲ √h_*·Q ≫ Q. Interpolating
  between the L² and H¹ bounds gives only δ^{≈1.75}, which is far above Q = δ^{1.999}. So the cited
  justification does not close.
- *Repair, using the paper's own (3.12).* Use ‖Ḃ₀‖_H ≲ δ‖A‖_H + ‖A′q‖₂ in L²(I). This gives
  ≲ δ(δ+√h_*X+X) + Q(δ+√h_*Q) = δ² + δ^{1/2+u₀/2}X + δQ + δ^{−1/2+u₀/2}Q² ≪ Q.
- *Scope.* The same repair covers χḂ₀C in (4.3). Statement (5.1) and everything downstream are
  unaffected.

**FS-1: (4.1), main.tex 587–592.**
- *The slip.* The text has δλ^{−1/2}X_ω. With the same weight ω = e^{−λt} in both V_ω and X_ω,
  Cauchy–Schwarz gives √S·X_ω, or (2λ)^{−1/2}‖B‖_{L²} unweighted.
- *Why it is harmless.* δ√T·X ≲ δ^{5/2−a}√n ≪ δ² (b01).

**ES-1.** §"An order-one change in accumulated phase" is a `\subsection` placed after `\input{packet}`.
It is therefore numbered inside the packet's §6, although it concerns "either class above".

**ES-2.** Symbols are overloaded across sections:
- Q: budget, packet wave, and generic well.
- a: 1/10000 and squared pericenter.
- b: 1/1000 and the packet remainder.
- d: the §4 phase variable and the packet height.
- n: log(1/δ) and harmonic index.
- R, X and C also carry more than one meaning.

The paper flags only u₀ vs u and C. HANDOFF.md:40 acknowledges Q/X, but the paper does not.

**Observations (not counted).**
- **O-1.** The smallness is purely qualitative. Beating log^k with the 3/20000 margin needs
  log(1/δ) ≳ 8.0·10⁴ for k = 1 and 2.5·10⁵ for k = 3 (b01). This is valid as "δ sufficiently small",
  but it has no quantitative content.
- **O-2.** The prompt-level claims (breakthrough; Chaturvedi–Luk) are absent from the package and
  unsupported by it.
- **O-3.** The packet's own field is ≤ C_n dM^{−n}, super-polynomially small. The visible signal is the
  ρ = δ²⁰ probe, with relative accuracy δ^{1/24}. The abstract, §6 closing caveat and STATUS all
  disclose this.
- **O-4.** Imported estimates were checked only for dimensional and exponent consistency: (3.2)–(3.7),
  (3.10), (4.4), (4.5), (6.4), and [cutoff] Lemmas 1–3 and 5–8. As numerical sanity checks of the
  imported frequency premises on the n = 7/2 polytrope: ξ₁ = 9.53581, curvature > 0, Ω strictly
  decreasing in both squared turns (0/144 violations), and −∂_ℓΩ|_{r,w} > 0 (60/60).

## 5. Equation coverage (52/52)
- **Accounting.** All 52 numbered equations are identified (b00; the control that ignores `\nonumber`
  gives 63).
- **Closed-form identities: symbolic or exact.** (1.2), (3.8), (4.2)–(4.3), (4.9), (5.4), (6.6), (7.1);
  the identity behind (2.6); Lemma 2's W″ and Newton form; the scaling homology (§6.3).
- **Exponent and margin claims: exact Fractions.** (1.5)–(1.7), (3.1), (3.11), (4.1), (4.11), (5.5),
  (5.6), (5.7), (6.1), (6.3), (6.5), (6.7).
- **Model numerics.** (2.3), (4.4) log law, (4.7), (5.3), (6.5) modulus, Prop 12.
- **Imported estimates, consistency only.** (3.2)–(3.7), (3.10), (4.5), (6.4).

## 6. Phase B: unblinded replay and integrity
- **Replay setup.** The package plus the 30 pinned inputs were mirrored into `replay/` with the same
  relative paths (46 files). Mirror hashes equal INPUTS.sha256. Run:
  `sh verify/reproduce.sh --with-inputs`, serial, 01:33:48Z–01:33:52Z, **exit 0**:
  - PASS package files 15, receipt evidence 14.
  - PASS read-only input hashes 30, with the verbatim contract line.
  - PASS exact **29** pairs and numerical **21** pairs (**50/50**), all controls rejected. Both logs are
    byte-identical to verify/*.log under Python 3.10.14 (the package's reference is 3.15.0).
  - PASS fresh builds first and second. Each `cmp` is byte-identical to `paper/main.pdf`, and they match
    each other.
  - PASS zero final TeX warnings, missing characters and bad boxes. PASS 20 pages of text and raster.
    PASS 66 labels and 7 cited items. 12 statements, 52 equations.
  - No `.replay.*` or `.work` was left behind (find count 0, in both the mirror and the target).
- **Independent checks (my own code, not the author's checker):**
  - u02: PACKAGE and START pins agree. Milestone evidence covers 14/14. The INPUTS self-digest is
    a7b79b12…. All 30 predecessors were re-hashed **live** and match. Contract line 3 is verbatim in
    STATUS, HANDOFF and main.tex.
  - u03: my own 3-pass pdfLaTeX build is **byte-identical**, sha256
    45ab3ccdb9a0aef21fb73e1e8aad40479da213bafff60bead5b03815c9bbf376. It has 20 pages and 0 genuine
    diagnostics. The 4 broad-grep hits are package banners (`infwarerr`, `rerunfilecheck`).
    STATUS/HANDOFF page anchors are all correct: Thm 1 p.2, Lem 2 p.3, Prop 3 p.4, Cor 4 p.5,
    Thm 10 p.14, Lem 11 p.15, (7.1) p.18, Prop 12 p.19.
  - u04 mutation tests, all on copies, all **rejected** as required:
    - M1: u₀ = 1/1000 in exact.py.
    - M2: 2L/3L swapped in numerical.py.
    - M3: a one-byte change to main.tex.
    - M4: an extra file.
    - M5: predecessor drift. Rejected only with `--with-inputs`, as documented.
    - M6: an injected overfull box.
    - M7: a deleted `\label{price}`.

    The baseline copy passes.
  - u05 overclaim scan of STATUS, HANDOFF, milestone, AUDIT and both TeX files: 0 hits for
    breakthrough, Chaturvedi/Luk, log³, beat or unconditional. All Rung 7 (5), C-POS (1) and global
    (2) hits are "remains open" or "neither … resolution" statements. **Zero Rung 7 or global-damping
    overclaiming.**

## 7. Blind vs unblinded diff
- **No blind verdict changed after unblinding.**
- **Agreements:**
  - 12 results and 52 equations (build.log, AUDIT.md).
  - Every exponent in exact.log: 17/20000, 3/20000, 1/375, 11/3, 17/12, 1/32, 11/12, 1/24.
  - Prop 12 limit 2 (numerical.log).
  - HANDOFF's emphasis on keeping TX_I local.
- **New in this audit (absent from the package):** LRG-1, FS-1, ES-1, ES-2, and O-1, the quantitative
  smallness threshold.
- **Breadth of checking.** The author's "double static derivative" check is a scalar instance. The
  blind check (b02/S5) verifies the full operator identity for generic functions. The author's pulse
  check fixes unit coefficients. The blind check (b03/N2) uses x-dependent coefficients and four
  vanishing controls.
- **Unverifiable claim.** AUDIT.md's claim of earlier "scratch tests" of the checker could not be
  replayed as such. I reproduced the equivalent rejections independently (M6, M7 and others).

## 8. UTC timeline (2026-12-20)
| Time (Z) | Event |
|---|---|
| 01:01:11 | Target listed; audit dir confirmed absent and created |
| 01:01:16 | START pin (sha256, stat, tree; 16 files) |
| 01:01–01:20 | Phase A: 8 chunks (main 1–250, 251–500, 501–750, 751–1000, 1000–1083, packet 1–250, 250–347, main 1084–1278) with notes after each |
| 01:20:55 | b00 structure census |
| 01:23:03 | b01 exponents (67/67) |
| 01:24:40 | b02 symbolic (33/33) |
| 01:29:20 | b03 numeric (25/25) |
| 01:29:45 | b04 rectangles (25/25) |
| 01:32:23 | **Blind freeze**: BLIND_VERDICTS.md; blind/ hashed to BLIND_FREEZE_SHA256.txt (sha256 of manifest 3a5b082e…) |
| 01:32–01:33 | Phase B: STATUS, HANDOFF, milestone, verify/*, PACKAGE, INPUTS read |
| 01:33:40 | Replay mirror built (46 files; 30 input hashes match) |
| 01:33:48–01:33:52 | `reproduce.sh --with-inputs`, exit 0 |
| 01:34:33 | u02 independent hash cross-check |
| 01:35:06 | u03 independent build, byte-identical |
| 01:35:46 | u04 mutation tests (7/7 rejected) |
| 01:36:07 | u05 overclaim scan |
| 01:36:35 | **END pin**: identical to START; 30 live inputs unchanged |

## 9. START / END hash table (target)
Stat mtimes are local time (UTC−06:00). They are identical at START and END for all 16 files.

| File | Size | START sha256 = END sha256 | Status |
|---|--:|---|---|
| HANDOFF.md | 6759 | 8be828c6ead35690bd2a7dc6f50c1b39f754fa2c50a44f1c1d02cb6d2c616fd0 | IDENTICAL |
| PACKAGE.sha256 | 1237 | b578c6cee8b2fd438803d4ca12fc7a3134f551f5c1666f997890f7abd5d7df9a | IDENTICAL |
| STATUS.md | 6651 | f9e717539c0a804f69ac5e4aeff60555d557293c8387ca92a1c835d7c325d96d | IDENTICAL |
| milestone.json | 7849 | 32269bf4575631d689feef2f7dd926721720d1307274ff67b311db50e5475d95 | IDENTICAL |
| paper/main.pdf | 474143 | 45ab3ccdb9a0aef21fb73e1e8aad40479da213bafff60bead5b03815c9bbf376 | IDENTICAL |
| paper/main.tex | 58187 | 892a276d72c8bf4f85f63371d4ba5b0364627a09caf15a71d3d10eedc1d34f45 | IDENTICAL |
| paper/packet.tex | 15460 | 69e39ce49fa7aee0781a71c8e4c9da59d7b84a55b2f9095abd687f085fc62dff | IDENTICAL |
| verify/AUDIT.md | 6056 | 3f75558362faf85a9fbc11419db6f4a008578cf0b242cba389b7e15b1174bb96 | IDENTICAL |
| verify/INPUTS.sha256 | 3575 | a7b79b12363853f31782f8780404eb0ff87c10c96559a6d27cb8c06240cb957f | IDENTICAL |
| verify/build.log | 311 | bea2d4bdc4b19b1c784f1254925494cffd2f0beb47c3f317bd382abf2466c2d0 | IDENTICAL |
| verify/check.py | 7319 | 805cc1b6c6060ed4edb861de3b513680c2bbb357a0904c30f5e297530e8b1cae | IDENTICAL |
| verify/exact.log | 1394 | a69291d30998f230f2c51f37470adbc0b39697b6e3774eb48ae3b4e5704c65b9 | IDENTICAL |
| verify/exact.py | 3992 | 4b3be4d2449ccec1121195b8978216d2ee21c9d6e57567c191e74b04246f7054 | IDENTICAL |
| verify/numerical.log | 1607 | 4f984bad200629d50fd7432e27173e04fc62226d134ece4de76395034b4ff32a | IDENTICAL |
| verify/numerical.py | 3194 | 55115c050bb468dd92e73b8e833221ba8674368a086974315540e7cfd0beca09 | IDENTICAL |
| verify/reproduce.sh | 2077 | 4b729c58bb3b2b22a6ceb112c9ee94a3d895cf07adbbb5a08f9d17a581c6f3ae | IDENTICAL |

**Result:** START and END are 100% identical (sha256, size/mtime, and tree of 19 entries).

## 10. Compliance and limitations
- **Commands and side effects.**
  - Zero git commands.
  - No registry, handoff or memory update. The CLAUDE.md handoff instruction was overridden as
    requested.
  - Target and siblings were only read (`cp -p` sources, hashing, TeX reads from the mirror).
  - All writes went under this audit directory.
  - TMPDIR was set to `tmp/` inside the audit dir for every command, and the package replay set
    TMPDIR and HOME to its own in-mirror scratch.
  - No shell here-docs. Scripts were written with the Write tool. Runs were serial, with
    OMP/OPENBLAS/VECLIB/MKL/NUMEXPR threads set to 1 and `python3 -B` (or `-IB`).
  - Mutant tree copies were deleted after logging; their `.out` logs are kept.
- **Limitation 1.** I cannot attest to files the Claude Code harness itself may keep in its own
  session scratch area. None were created by my commands.
- **Limitation 2.** The imported predecessor results ((R), smooth linear theorem, [cutoff] lemmas,
  static gap) were not re-audited. Verdicts 1, 4 and 10 are conditional on them, exactly as the paper
  states.
- **Limitation 3.** The replay used Python 3.10.14 rather than the reference 3.15.0. The logs were
  still byte-identical.

## Artifacts
- `hashes/`: START_*, END_*, BLIND_FREEZE_*, END_INPUTS_LIVE_SHA256.txt
- `blind/`: BLIND_NOTES.md, BLIND_VERDICTS.md, scripts/b00–b04, logs/ (frozen)
- `unblinded/`: scripts/u01–u05, logs/, build_indep/, mutants/*.out
- `replay/`: the isolated mirror used for `reproduce.sh --with-inputs`
