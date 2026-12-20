# Hostile re-audit: `recurrence/alltime_shell_rigidity_v2/` (Conjecture 6, Release #30 v2)

*All-time rigidity for spherical Vlasov–Poisson shells*, analytic draft v2, 18 December 2026, 20 pp. Audited against `independent_audit_alltime_shell_and_recurrence_20261218/REVIEW_ALLTIME_SHELL.md` (v1: 0 F / 0 SG / 2 LRG / 0 FS / 7 ES).

| | |
|---|---|
| Auditor | Claude Opus 5.5 (`claude-opus-5-5`), hostile referee |
| Author under audit | Codex (`milestone.json` producer: "Codex, alltime_shell_rigidity_v2, 2026-12-18") |
| Protocol | **Delta audit, not blind.** As briefed, I read the v1 review and `DIFF_V1_TO_V2.md` first. Then: start hash pin → full read of v2 `main.tex` and the complete `diff` v1→v2 → hand check of every repair → own SymPy and NumPy scripts → package replay on a scratch snapshot → independent builds of v1 and v2 → end hash pin |
| Timeline (UTC) | start pin 17:39:06Z · snapshot `cp -Rp` 17:39Z · replay 17:45:07Z · end pin 18:01:57Z |
| Isolation | Writes only under `independent_audit_alltime_shell_v2_20261218/`. No git, GitHub, network, registry or external-model commands. Every other directory was only read. All Python ran with OMP/OPENBLAS/VECLIB/MKL threads = 1. |

## 0. Hash pins (start = end)

| file | sha256 at start (17:39:06Z) | end (18:01:57Z) |
|---|---|---|
| v2 `PACKAGE.sha256` (11 entries) | `ba799102c514a38094be55a01ee075f9f6b6e6602b2a20962fbb85a6e047a0d7` | identical |
| v2 `paper/main.tex` | `e5b75c01400d6a507b7fee1eb97dedc3b5cebed97955c6e5bab177f8e1b4b127` | identical |
| v2 `paper/main.pdf` | `bbb6706ca3649894f4ebd12282aa87204506ebe6a9d8c88a220316878c72c2e5` | identical |
| v1 `PACKAGE.sha256` | `71ecfff21d002d3166d0897f360ab51858ae23044170f15bb9d154be496f39e0` | identical, and equal to the v1 review pin |
| v1 `paper/main.tex` | `038a4be88ff61c16b05516cafc2719f3712dad1d26651cbcf94743d2fea21e65` | identical, and equal to the v1 review pin |
| v1 `paper/main.pdf` | `f32c5b95339d394fde4a826657db0dc6266bf5aec461b1c15304e687e260ab13` | identical, and equal to the v1 review pin |

- **All 30 files** of v1 (18) and v2 (12) are byte-identical at start and end (`scratch/START_HASHES_all_v1_v2.txt` = `scratch/END_HASHES_all_v1_v2.txt`).
- `shasum -a 256 -c`: v2 **11/11 OK**, v1 **17/17 OK**, run on the originals as a read-only check.
- The v1 review (`0b4e84b8…8fd5`) and `fable_phase4/paper/main.tex` (`09154793…7f3207`) match the hashes declared in `DIFF_V1_TO_V2.md`.
- After the replay the snapshot is still `diff -r` identical to the original, with no `.replay.*` residue in either.

## 1. Verdict

**v2 achieves 0 F / 0 SG / 0 LRG / 0 FS.**

- **Both LRGs are closed.** L‑1 now has a complete, R₀‑independent point-mass buffer. L‑2 now has an explicit truncated Hilbert–Schmidt kernel, uniform moving-chart deletion, the finite-delay phase bound, and compactness, continuity and decay of 𝒦(ω).
- **All seven ES items are resolved as requested.**
- **Two new minor ES items** are recorded in §6. Neither touches a proof step.
- **Preservation holds.** All 9 numbered results and all 42 equations keep their numbering, and every v1 display survives verbatim up to the declared renames. The only exception is the intended r₀ clause in Theorem 6.

| Class | v1 | **v2** | IDs (v2) |
|---|---:|---:|---|
| **F**: Fatal | 0 | **0** | none |
| **SG**: Substantial Gap | 0 | **0** | none |
| **LRG**: Locally Repairable Gap | 2 | **0** | L‑1, L‑2 resolved |
| **FS**: Formula/Sign Slip | 0 | **0** | none; all new formulas re-derived |
| **ES**: Exposition/Scope | 7 | **2** | E‑1…E‑7 resolved. New: N‑1 (overloads introduced by the revision), N‑2 (one §10 figure understated) |

This is a careful audit, not a formal certificate. Theorem 6 stays conditional on its explicit hypotheses, as stated: instantaneous centre control and spectral separation from Λ. That was already v1's E‑6 scope point, and v2 states it honestly.

## 2. Disposition of the v1 findings

| v1 ID | v2 site | Status | Basis (details in §3) |
|---|---|---|---|
| L‑1 | §2.1, lines 155–189 | **Resolved** | Items (i)–(v) all present and correct; margin depends only on M, r₁, r₂; s1 and s2 checks |
| L‑2 | Lemma 8 proof, lines 637–741 | **Resolved** | Explicit kernel; uniform deletion; phase bound; HS comparison; compactness, continuity, decay; s1, s2‑B, s2‑C |
| E‑1 | macros 49–51; §§3, 5, 6, 7, 9 | **Resolved as specified** | Every listed collision is gone (grep evidence in §3). See N‑1 for new ones. |
| E‑2 | lines 76–83 | **Resolved** | Quote is byte-identical to P4 line 154; P4's PDF prints "Conjecture 6" |
| E‑3 | lines 278–294 | **Resolved** | Normalised-angle argument plus second-order chain rule; s1 symbolic, s2‑A numeric with control |
| E‑4 | §10, lines 845–885 | **Resolved** | Self-contained, no "audit" pointer. All figures match the v1 logs except N‑2. |
| E‑5 | Cor. 2 proof, lines 104–133 | **Resolved** | A ≤ C‖∇S‖∞, explicit interpolation, explicit c_{α,β}, backward Gronwall; s1 |
| E‑6 | Thm 6 (i), lines 468–479, 482 | **Resolved** | Unit-free r₀; threshold may depend on r₀; proof uses (i) on r < r₀ and the norm on r ≥ r₀ |
| E‑7 | lines 500, 605–611, 774 | **Resolved** | 19/300, > 53/3000, 1/50, σ < 0.504 strict, 1 < p < 50/49 displayed; all re-derived (s1) |

## 3. Hostile checks of each repair

### L‑1: buffer independent of R₀ (lines 155–189)

The buffer is fixed from the box alone: q₋ = r₁²/4 ⇔ r = r₁/√2 and q₊ = r₂² ⇔ r = √2·r₂. The chart uses P̃ = −M√(2q) + 2qU_S.

- **(i)** The star is static, so ∂ₜP̃ = 2q∂ₜU_S = 2q∂ₜU = 2qY. Confirmed by s1.
- **(ii)** supp S ⊂ {r ≥ r₁} and R₀ < r₁, so P̃ = P on a neighbourhood of supp S, and (∂ₜg)∘Φ̃ = −Ω̃∂_ψ(g∘Φ̃) holds there. The two Hamiltonian fields agree pointwise for r > R₀.
- **(iii)** Where P̃ ≠ P we have r < R₀ < r₁. There g ≡ 0 on an open set, so every derivative of g vanishes. Both (∂ₜ + Ω∂_ψ)G and 𝒮ₜ(g,H) in (2.8) are pointwise linear in derivatives of g, so both vanish. Also H = J/(2q)^{3/2} = 0 for r < r₁.
- **(iv)** (2.1) is a phase-space integral. (2.5) is its change of variables in any chart that covers supp g. Coverage follows from the compactness step.
- **(v)** P̃'' = (M+μ_S)/r³ + 4πρ_S. Where U_S is constant (r < r₁), this is exactly M/r³, and P̃''' = −3M/r⁵. Both checked in s1. So (2.3) holds with constants that depend on M, r₁, r₂ and on ε₁ only.
- **Kepler limit.** I verified 2Eq − ℓ + Mr = −M(r−r_p)(r−r_a)/(r_p+r_a) with E = −M/(r_p+r_a) and ℓ = Mr_pr_a/(r_p+r_a). I also checked that the chart energy equals the physical energy, with ℓ = |x×v|²/2 and effective potential ℓ/r² − M/r.
- **Margins.** For r₁ ≤ r_p ≤ r_a ≤ r₂, both end products are at least (r₁(1−1/√2))² and (r₂(√2−1))², and r_p + r_a ≤ 2r₂. s1 checks this by polynomial non-negativity in the gaps. This gives a margin that depends only on M, r₁, r₂, including the circular case.
- **Turn separation.** "Losing half the margin contradicts the limit", together with strict concavity (−P̃'' < 0) and bounded first derivatives, gives turns uniformly inside the buffer. The true characteristics stay in r ≥ r₁, so they never feel the star's interior, even along a sequence with R₀ ↑ r₁.

**No residual gap.** The four sentences the v1 review asked for are present, and nothing else in §§3–5 depends on the interior field.

### L‑2: Lemma 8 (lines 637–741)

**Delay and label cutoffs.**
- The S‑part is O(ε₀) by (6.6) and (5.1).
- The tail bound ∫_{D₀}^∞‖K(T)v‖dT ≤ ‖⟨T⟩^{−σ}‖_{L²(D₀,∞)}·‖⟨T⟩^σK(T)v‖ ≲ D₀^{1/2−σ}‖v‖ is correct (Cauchy–Schwarz, σ > 1/2). It is uniform under damping and needs no integrability of ‖K(T)‖_op.
- The label and harmonic cutoffs use Prop. 7's tails, which depend only on chart bounds and so hold uniformly over the moving charts.

**Deletion in moving charts.**
- ψ_s(0) = 0, ψ_s(π) = π and dψ_s/dθ ≍ 1 uniformly, so E_ε lies in {dist(θ,πℤ) < Cε} for every chart, and conversely.
- At fixed (θ, d), the arguments of A_a and A_b are a + γd with γ = s·sin²(θ/2) and 1 − s·cos²(θ/2), translation-invariant in a. Jensen and Fubini then give ≤ Cε∫_{c_χ}|H|².
- 𝒫 is bounded on L²(𝕋), and observing finitely many harmonics with q ≥ c_χ is bounded. This gives a cost of C_{χ,m*}·D₀·√ε in both the retarded and the transform norm.
- A_ab needs no deletion because d ≥ c_χ.

**Truncated kernel.**
- W(·,·;y)·z reproduces A_a, A_b and A_ab exactly (s1). k^ε_s, V_s and the observer prefactor −16π²i·q^λ/(2q)^{3/2} agree with (2.5), (2.7) and (6.5); −8π²(e^{imψ} − e^{−imψ}) = −16π²i·sin mψ is checked in s1.
- Retained intervals have length ≥ c·d·ε², since sin²(θ/2) ≥ θ²/π². With q, y ≥ c_χ the kernel is bounded on (0,q₊)², hence Hilbert–Schmidt.

**Uniform comparison.**
- sup_s‖P_s − P₀‖_{C²} = O(ε₀): P'' differs by μ_S/r³ + 4πρ_S, and μ_S = O(r³‖ρ_S‖∞) at the centre.
- D, w, Ω, ψ, Q, u, ℓ and the crossing angles follow through the simplex formula and the bi-Lipschitz angle inversion.
- |Θ − TΩ₀| ≤ D₀·O(ε₀) holds for T ≤ D₀.
- The normalised indicators of [i, Q_s] and [i, Q₀] differ in L²_y by √(e/(ℓ(ℓ+e))) = O(√ε₀) (s1).
- Minkowski gives uniform HS closeness, and Schur gives the factor D₀.
- The order D₀ → (χ, m*) → ε → ε₀ is the correct one, and §5 of s2 shows it is necessary.

**𝒦(ω).**
- HS continuity in T comes from the finite phases.
- Step approximants have compact, continuous transforms that decay like (e^{−iωT_j} − e^{−iωT_{j+1}})/(iω).
- The tail and cutoff errors are uniform in ω, so compactness, norm continuity and decay pass to the limit.
- Fubini, Plancherel and density give the multiplier identity.

**No residual gap.** One page of explicit kernel and uniformity, exactly as requested.

### E‑1 … E‑7

- **E‑1 (notation).** Grep of v2:
  - D₀ appears only as a delay (417–455, 643–733, 860–862). P[0,a,b] is now D_c (484–528).
  - B_* is only δ^{−1/2−λ} (536–584). The interval centre is B_mid (258).
  - A is only the amplitude (Cor. 2) or an average A_i/A_ab. The scale is Q_∘, the Fourier amplitude is c_t, and the window ends are t_±.
  - h is only the radial band (533–603, plus the §10 centre probe).
  - K is only the impulse and 𝒦. 𝒰/𝒱 replace S/K in Lemma 3.
  - L is only a length. D_max is the echo horizon.
  - B is only a label. 𝒯 denotes columns, F the rotated data, and R_bg the background rotation.
  - Every collision listed in v1 is gone. See N‑1 for the new ones.
- **E‑2.** Line 81 is byte-identical to `fable_phase4/paper/main.tex` line 154 (270 bytes, sha256 `bf3f2072…759c`). Lines 153 and 155 there are `\begin{conjecture}` and `\end{conjecture}`, and the P4 PDF prints "Conjecture 6." The surrounding setup sentence (76–78) adds M > 0, V < ∞ and the convention 0 < β ≤ 1. These are harmless: for β > 1, C^{1,β} forces a constant gradient, so compactly supported S ≡ 0.
- **E‑3.** Ψ_x and Ψ_xx vanish at θ = 0 and θ = π by ∫₀^π j dθ = π. The second-order chain rule on line 286 is verified in s1 on concrete non-polynomial test functions. The arctangent branches are O(p) with p = √(L/δ), exactly (s1). The "otherwise" branch has bounded derivatives as q − a → 0 (s1). Numerically (s2‑A), on a non-Kepler chart:
  - sup‖ψ_q − e‖_{C²_x}/p converges to (2.51, 1.37, 1.14) for B = b and (2.21, 1.21, 1.01) for B = a as L/δ goes from 1 to 10⁻³.
  - |∂ₓᵏΨ|/min(θ, π−θ) ≤ 0.055 down to θ = 10⁻³ and π − 10⁻³.
  - Control: the unnormalised angle gives a ratio of 0.14 → 700 as θ → π.
- **E‑4.** §10 has no pointer to an audit. Its figures match the v1 logs:
  - echo.log: σ = .60; γ = .30 and .50 grow (0.017 → 0.060 and 0.0108 → 0.0166); γ = .70 falls (0.0068 → 0.0046).
  - gradient_echo.log: 0.545, 0.272, 0.136 at delays 160, 320, 640.
  - center.log: 120.88 and 3.7632e5 at h = 2⁻¹³; center.py H = (q+h)^{−0.96}.
  - identities.log: six orbits; max abs error 9.2e‑11 < 1e‑10; Jacobian error 6.0e‑10 < 1e‑9; half-factor error ≥ 0.006197 > 0.006.
  - response.log: the corner curve grows to delay 80; flat late/early ≈ 1.06.
  - Exception: the grid-refinement figure (N‑2).
- **E‑5.** A ≤ C‖∇S‖∞ ≤ CN holds by integrating to the outside of the compact support.
  - The step τ = (A/N)^{1/(1+β)} balances 2A/τ + Nτ^β ≈ A^{β/(1+β)}N^{1/(1+β)}.
  - Hölder interpolation gives exponents (β−α)/(1+β) on A and (1+α)/(1+β) on N.
  - The stated c_{α,β} makes C_I·c^{(1+α)/(1+β)} ≤ ε₁(α)/2, putting the tail in Theorem 1's ball (all checked in s1).
  - The Gronwall inequality follows from L_t(S − S̄) = ∇(U−Ū)·∇_vS̄ along true characteristics, with ‖∇(U−Ū)‖ ≤ Ce by the mass formula.
  - c_{α,β} → 0 is now enforced through the min with α − ½. That is valid, but it is by construction rather than an explanation; no finding.
- **E‑6.** (i) now reads "near the center, 0 < r < r₀", with r₀ fixed and the threshold allowed to depend on it. Line 482 uses (i) for r < r₀ and the C^{1,β} norm for r ≥ r₀. For r ≥ r₀, ρ_q = ρ_r/r and (ρ − ρ_ball)/r² are bounded by constants depending on r₀, so (6.3) keeps the same exponents. For r₀ ≤ 1, v2's Theorem 6 contains v1's.
- **E‑7.** All re-derived from (3.7) symbolically (s1):
  - 12/25 − 1/4 − 1/6 = 19/300.
  - 12/25 − σ + 1/24 = 53/3000 + (0.504 − σ), so it exceeds 53/3000 strictly.
  - 1/2 − λ = 1/50.
  - The η = ξ^{1/12} window is (0.048, 0.115).
  - min{2, 1/(1−ν)} = 50/49.
  - The remainder and upper power counts are δ^{3/2−σ}·ξ^{19/300}·(h/Q_*)^{1−λ} and δ^{3/2−σ}·ξ^{λ−σ+1/24}·(h/Q_*)^{1/2−λ}.

## 4. Preservation of results and equations (independent of `guard.py`)

`guard.py` compares one digest after a global reverse-rename. A global map could in principle hide an edit, so I compared label by label and block by block with my own scripts.

- `scripts/a1_preservation.py`:
  - Both versions have 42 `eq:` labels and 42 numbered display rows, so no numbered equation is unlabelled.
  - The 51 non-section aux labels have identical numbers: 9 results (Thm 1, Cor 2, Lem 3, Prop 4, Prop 5, Thm 6, Prop 7, Lem 8, Lem 9) and 42 equations (2.1–2.9, 3.1–3.7, 4.1–4.3, 5.1, 6.1–6.14, 7.1–7.2, 8.1–8.4, 9.1–9.2).
  - Equations: 30 are identical up to whitespace, and 12 differ only by declared renames (block, cart, col, comp, end, energy, flux, gamma, imp, sign, sum, vperp). 0 differ in substance.
  - Results: 6 are identical, 2 differ only by renames (Lemma 3, Lemma 8), and 1 is substantive. That one is Theorem 6: the intended r₀ clause (E‑6), word diff shown in the script output.
- `scripts/a2_all_blocks.py` covers all displays, including unlabelled ones:
  - v1 has 74 blocks and v2 has 87. 73 v1 blocks are verbatim after the rename map, and Theorem 6 is the one replaced block.
  - There are 13 insertions: 3 in Cor 2, 1 in (3.4), 1 for the margins, 7 in Lemma 8, and 1 for the p window.
  - No v1 display was deleted or altered.
- **Full diff** (`scratch/diff_v1_v2_tex.txt`, 379 changed lines): every hunk maps to a row of the DIFF line map. There are no undeclared proof edits.

## 5. Replay and independent build

| Check | Result |
|---|---|
| `verify/reproduce.sh` on `scratch/snapshot_alltime_shell_v2/` | exit 0, 3.95 s. Manifest complete, 11 files, evidence hashes match (before and after). Python 3.10.14, SymPy 1.14.0. 122/122 exact checks. 20 pp, letter. "Source matches 74 normalized v1 blocks, 13 new displays and the verbatim P4 text." "20 pages, 9 results, 42 equation labels, 0 final warnings or bad boxes, identical PDF." Stdout sha256 `f72e9480…6a54` |
| Independent v2 build (own directory, pdfTeX 1.40.29 / TeX Live 2026, 3 passes, `SOURCE_DATE_EPOCH=1797595200`, `FORCE_SOURCE_DATE=1`) | `bbb6706c…c2e5`, `cmp`-identical to the shipped PDF. **20 pages**. Final pass: **0 warnings or bad boxes** (the only log match is the `infwarerr` banner); passes 2 and 3 have 0 matches; pass 1 has the expected 127 unresolved-reference warnings |
| Independent v1 build (same recipe) | `f32c5b95…ab13`, `cmp`-identical, 18 pages, used for the aux-number comparison |
| Manifests | v2 **11/11 OK**, v1 17/17 OK |

I read `reproduce.sh`, `guard.py` and `analytic.py` before running them. They do no network access or git, and they write only into a `.replay.*` directory inside the package root, which is why I ran them on the copy.

## 6. New findings (both ES)

### N‑1 (ES): the revision adds new symbol overloads, mostly in Lemma 8

The listed E‑1 collisions are gone, but the new text reuses letters:

- `W(v,w;y)` (683) clashes in three ways. W already bounds the fixed-label range in (3.7) (355–365, 400, 530, 589, 598). Its node letters are the velocity v and the phase weight w, and w_t appears in the very next display (701).
- `V_s` (690) clashes with the velocity bound V (77–88) and with 𝒱.
- `E_ε` (660) clashes with the energy E.
- γ ∈ [0,1] (665) is a fourth meaning of γ, after the §5.1/Prop 5 exponent, the mode γ and the interpolation exponent.
- τ now also denotes the difference step (113, 322) and the translation (816). It already meant time and the angular distance |ψ−π|.
- v is the column vector in (5.1) and Lemma 8 (415, 644–649), and a dummy variable (282–283, 771).

**Repair.** For example, use 𝒲(y₁,y₂;y), Σ_s, N_ε, ϑ ∈ [0,1], and ζ ∈ 𝖷. This affects readability only; no step changes.

### N‑2 (ES): §10 item 1 understates the grid-refinement change

The text says grid refinement changed "the sampled flux norm curve by about 0.4%". v1 `response.log` reports relative grid differences of 7.56e‑3, 3.65e‑3 and 4.81e‑5 for the local, frozen and corner curves. The largest change is therefore 0.76%. The wording is inherited from v1 ("about 0.004"), and the figure does not enter any proof.

**Repair.** Write "at most about 0.8% (0.76%, 0.36%, 0.005% for the three curves)".

**No FS.** I re-derived every new formula. These include:
- the Kepler factor and margins;
- P̃'' and P̃''';
- q± ↔ radii;
- the arctangent forms and O(p) scaling;
- the chain rule;
- the Cor 2 exponents and constant;
- the W-kernel averages;
- the −16π²i prefactor and normalised-indicator distance;
- 19/300, 53/3000, 1/50 and 50/49.

All agree.

## 7. Independent scripts (auditor-written; none imports or copies the package's code)

| Script | Content | Result |
|---|---|---|
| `scripts/s1_symbolic.py` | SymPy (60-digit numeric fallback only for two integral identities): L‑1 (10), E‑3 (5), E‑5 (5), E‑7 (9), L‑2 (8) | **37/37 pass** |
| `scripts/s2_numeric.py` A | E‑3 on the chart P = −√(2q) + 0.105q² − 0.02q³ (M = 1), B = b and B = a, L/δ from 1 to 10⁻³ | C²/p ratios bounded and converging; Ψ‑derivative ratio ≤ 0.055; unnormalised control blows up (700) |
| s2 B | Deletion bound with rough H = \|y − 0.83\|^{−0.45} ∈ L² \ L^∞, over 7 moving charts | ∫_{E_ε}\|A_i\|²/(ε‖H‖²) = 0.253–0.267, flat for ε = 0.2…0.0125. Control: HS²·ε ≈ 1.38–1.44, so the kernel without deletion is not HS uniformly and deletion is needed |
| s2 C | Full truncated kernel ℋ_{s+T,s} vs ℋ_bg(T): f₀ = (E_c − E₀)₊^{2.5} with the cutoff crossing the patch, ε = 0.08, m* = 3, D₀ = 3, smooth time-dependent P_s | sup relative HS error 1.08, 0.76, 0.45, 0.25, 0.13 for ε₀ = 0.04 … 0.0025 (rate → linear). Background consistency ∂_ψ(f₀∘Φ₀) = 4e‑18. Control with constant drift and T = 2/ε₀: error 1.44, 1.87, 1.93, which does not shrink (the order of limits is necessary) |
| `scripts/a1_preservation.py`, `a2_all_blocks.py` | §4 | as stated |

**Disclosure.** My first version of s2‑B used a coarse label grid that put one label exactly at b = y₀, where H is singular. That label is measure-zero but carries a non-integrable θ‑spike, so the run gave a spurious 1/ε growth. I rewrote the test in the proof's own Fubini order, with a fine, irrationally offset a‑grid, and that version is the one reported. The spike is consistent with the lemma, which is an L² statement over labels, not a pointwise one.

## 8. Limits of this audit

- **Not blind, and not cross-model with respect to v1's auditor.** The DIFF and v1 review were read first, per the brief. I am the same model family as the v1 auditor. The v2 author is a different system (Codex).
- **Delta scope.** Text that is unchanged from v1 was verified verbatim (§4), and its v1 audit carries over. I did not re-audit §§3–9 from scratch beyond the passages touched by the repairs.
- **Numerics are falsification tests** on auditor-chosen potentials and inputs. They certify nothing. In particular, s2‑C checks convergence for one smooth family and one f₀.
- **No proof assistant** was used.
- **Items now covered.** The three items the v1 review listed as unchecked are now covered: Lemma 8 uniformity and compactness, the full C² detail of (3.4), and the original wording of Conjecture 6.

## 9. Artefacts

| path | sha256 |
|---|---|
| `scripts/s1_symbolic.py` | `c32dbda4e7c5e499d218ade01e2b43447b01fa065bb6d46e8731680103753616` |
| `scripts/s1_symbolic_output.txt` | `fc8a6a71c34976338585cf5bdb28a16fec58b73794f48098a7ceac7350bced2f` |
| `scripts/s2_numeric.py` | `c7e8a1c8fdd2beecbb5df79511fa27e3b484b4d6b2f1122b05578ecea3b2081f` |
| `scripts/s2_numeric_output.txt` | `323653a811c0fbfbbc9be7d0b9c3213a59514f5a6ccd20ded553ff5476c1052a` |
| `scripts/a1_preservation.py` | `9d85f9f512888b01b721d46adf4e50b34049d7fb315ba900f3a471db41cbc1c5` |
| `scripts/a1_preservation_output.txt` | `413954188cfd782bcb34ccb1d4c3c293b66ad0b66eb1485a1cbd172d788455ed` |
| `scripts/a2_all_blocks.py` | `9f0ef53e6c6d02f4f57465769989db00dc91f850e4e47822a7437bf3d29fbfd9` |
| `scripts/a2_all_blocks_output.txt` | `823d715fd1b08971a08928b2245c527b394f41bf403056fc85efb8a7e00c6994` |
| `scratch/replay_v2_stdout.txt` | `f72e9480fdb258de8466e0a411098bec29e3d49cd44080735a630b59d5976a54` |
| `scratch/rebuild_v2/main.pdf` | `bbb6706ca3649894f4ebd12282aa87204506ebe6a9d8c88a220316878c72c2e5` |
| `scratch/rebuild_v1/main.pdf` | `f32c5b95339d394fde4a826657db0dc6266bf5aec461b1c15304e687e260ab13` |
| `scratch/diff_v1_v2_tex.txt` | `a726f8e7d388c9d2b177e8b571b4825a81c65908f00128ba547352081f171ca8` |
| `scratch/START_HASHES_all_v1_v2.txt` | `0da74ef881b538e4f6ae92822974a2f1c5af9b4046cc631f42330ed5742b318c` |
| `scratch/END_HASHES_all_v1_v2.txt` | `0da74ef881b538e4f6ae92822974a2f1c5af9b4046cc631f42330ed5742b318c` |

`START_HASHES_all_v1_v2.txt` and `END_HASHES_all_v1_v2.txt` list the same 30 files with identical digests. All other auditor scratch files are listed in `ARTEFACTS.sha256`.
