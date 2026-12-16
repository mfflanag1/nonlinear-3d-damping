# Independent adversarial audit — Rung 7 packet (virial, angle_time, return_map)

Auditor: Claude (Opus 5.5), single worker, 15 December 2026.
Packet: `recurrence/virial/RUNG7-review.zip`, SHA-256
`59d6245132248c05c5604879e2f1ae8af299a53276dc1f79bdb4915742d4fb7b`.
Audit directory (everything written by this audit is here): `recurrence/independent_audit_rung7_20261215/`.

Verdict vocabulary: **holds** · **holds conditional on named input** · **repairable gap** ·
**major gap** · **false** · **unchecked**. A verdict of "holds" means that I re-derived the
argument at the level stated in the *Depth* column and found no error. Numerical tests can
falsify a coefficient or an exponent. They cannot certify a theorem.

---

## 0. Integrity, isolation and reading order

| Check | Result | Log |
|---|---|---|
| Zip SHA-256 at start (13:30:46 UTC) | matches the expected value | `logs/sha_start.log` |
| Zip SHA-256 at finish (13:51:48 UTC) | matches; identical to `virial/RUNG7-review.sha256` | `logs/sha_end.log` |
| `ARCHIVE.sha256` on the untouched extraction (`extract/`), 100 entries | 0 failures, at start and at finish | `logs/sha_end.log` |
| Extraction vs live project tree, byte comparison of all 101 files | 0 differences, at start and at finish | `logs/sha_end.log` |
| Symlinks or hard links into the originals | none (0 symlinks under the audit directory) | `logs/sha_end.log` |
| `git status` | unchanged from session start (only the pre-existing untracked directories) | `logs/sha_end.log` |

- **Isolation.** Originals and all other work were treated as read-only. The authors' reproduction
  ran on a second, disposable extraction (`repro_asshipped/`); its scratch went to
  `repro_asshipped/recurrence/work`. `TMPDIR` was `tmp/`.
- **Settings.** Everything ran under `nice -n 10`, sequentially, with
  `OPENBLAS_NUM_THREADS=OMP_NUM_THREADS=MKL_NUM_THREADS=VECLIB_MAXIMUM_THREADS=NUMEXPR_NUM_THREADS=1`
  and `PYTHONDONTWRITEBYTECODE=1`, using `/Users/maxf/miniforge3/bin/python3 -B`.
- **Restrictions honoured.** No network compute, no delegated reviews, no git or registry changes.
- **Reading order.** I read the three `main.tex` files in full first (virial 2243 lines,
  angle_time 2185, return_map 1240), then the imported statements in `inputs/levels/main.tex`. I
  opened `README.md` and `virial/STATUS.md` only after my own assessment, and only to compare
  claims; they are consistent with the papers.
- **Blind tests.** I did not read the authors' `verify/*.py`. I read only the shell driver
  `verify/reproduce.sh`, to confirm that it writes only below the extraction.

**Theorem numbering.** All three papers use a shared counter, which I confirmed from the
`\newtheorem` lines.
- virial: Thm 13 = `firstth` (l.1645), Cor 14 = `actual` (l.1957), Thm 15 = `gap` (l.1996).
- angle_time: Thm 7 = `long` (l.914), Thm 10 = `averaged` (l.1206).
- The virial paper cites "Theorem 7, Proposition 18, Corollary 19 of [angle]". These resolve
  correctly to angle_time l.914, l.2004 and l.2087.

---

## 1. Verdicts — virial (`recurrence/virial/paper/main.tex`)

| Result (line) | Verdict | Depth | Main reasons and checks |
|---|---|---|---|
| **Thm 15** force alternative (l.1996–2119) | **holds conditional on** the zero-frequency inverse of levels (Lemma 5 "strictness", l.354 of the levels input; quoted in levels Lemma 8, "Zero is regular by strictness"). The stated L² hypothesis is supplied for the two launches by levels Lemma 6 (l.440). | Line by line. Every inequality re-derived. | See §1.1. Tests T02–T07. |
| **Thm 13** amplification (l.1645–1955) | **holds conditional on (S)** (l.138) | Line by line, apart from the "transported gradient" justification of differentiating `I_1` for C¹ solutions, which I accept at structure level | See §1.2. Tests T01–T06. |
| **Cor 14** initial amplification (l.1957–1986) | **holds conditional on (S)**, levels Lemma 6, and angle_time Thm 7 (itself conditional on levels Lemmas 6–8 and 12) | Line by line | Data: ε ≍ \|λ\|; the field term is O(λ⁴); C¹ error is O(ε); 6γ/5 < 9/7 for all k. Objection V-2 (topology sentence missing). |
| Thm 1 rigidity (l.161) | **holds conditional on (S)**. Prop 10 (l.935–1082) and Lemma 5 (l.586) were checked at structure level only. | Virial identity, sliding average, tails, fibre estimate and terminal argument re-derived. Prop 10 bookkeeping not re-derived. | Lemma 3: X E = Y[a,c] and 1−q ≍ c verified (T01). Tail and fibre exponents verified (T06). |
| Cor 2 (l.194) | holds given Thm 1 | Structure | — |
| Lemma 3 dilation (l.399) | **holds** | Identity re-derived symbolically and numerically | T01: identity to 1e-14 for k = 1.5, 2.5, 3.4. (1−q)/c > 0 also at the center, at coincident turns and at a→0. |
| Prop 4, Lemmas 6, 8, 9 | holds (structure) | Structure | — |
| Thm 11 positive-side regularity (l.1183) | holds conditional on (S) and (G); structure only | Structure + margins | T06: kp₁ > 3/2; thin exponent > 0; 2kη₁ < 1/2; dyadic exponent 2 − 16/(7p₁) < 0. |
| Thm 12 window (l.1398) | holds conditional on (S) (and on (G) where indicated); structure | Rearrangement step re-derived | T06: b = N^{1/12} gives N^{5/6}; exponent max(3/5, k/(k+1)); kη₁q < 1 needs k > 1.4384, and 29/20 lies above it. |
| Cor 16 interval of indices (l.2145) | holds conditional on angle_time Prop 18 / Cor 19 and on the external computer-assisted manuscript [full], whose certificates were **not** rerun (the paper says so at l.2203) | Structure | — |

### 1.1 Theorem 15 — what was checked

1. **Phase control without (S)** (via l.2021–2023, which reuses l.1691–1718).
   - Sup-closeness follows from ‖u‖₂ ≤ C₀ε and the Lipschitz bound K. This gives density
     closeness, hence B″ closeness, hence (rearr) in the current potential.
   - **Area comparison:**
     - **Orbit minima are monotone.** A superlevel below the outer orbit minimum contains that
       orbit. By simple connectivity (planar Jordan argument) it contains the interior, so
       m(E) is nonincreasing.
     - **Contraction.** ‖G−m‖ ≤ ‖f−m‖, because m is its own decreasing rearrangement. Then
       ‖f−G‖ ≤ 2‖f−m‖ ≤ C‖Df‖ by orbit oscillation.
     - **Inversion at zero.** ‖B₁‖ + ‖u‖ ≤ C√Z.
   - All verified in T02. Its annulus control (f a non-monotone function of E) has Df = 0 but
     f ≠ G, and m(E) is non-monotone. So the topology hypothesis is necessary for this step,
     and the step correctly uses it.
2. **Floor** c ε^{4γ} ≤ Z (l.1720–1733).
   - Equal slice areas give equal total positive volume. Splitting the missing volume at depth
     `a = d^{2/(2k+1)}` and applying Cauchy–Schwarz gives exterior mass ≤ C d^{1/γ}.
   - Interior convex cost is ≤ C d^{1+1/k}.
   - Re-derived; also ε² = ∫d_f − ½‖B₁‖² ≤ ∫d_f.
   - **T03:** the exponent 1/γ is attained by moving the boundary layer outward. Fitted slopes
     are 1.2955, 1.2511, 1.1674 and 1.1288 against 1/γ = 1.2941, 1.25, 1.1667 and 1.1282. The
     bound is never exceeded. The stronger d² bound fails, as expected.
3. **Virial with fixed stellar coefficients** (`endvir`, `firstI`, l.1736–1810).
   - I recomputed `[D_t, A] = a D_t + B₁[∂_w,A] − ((r/R_*²)∂_r B₁ + a B₁)∂_w`.
   - Parity kills the pure reference term. The quadratic term is ≤ Cδ²‖Ḟ‖. The cut-off cost is
     Cδτ^k‖Ḟ‖ with τ = δ^{1/k}. The crossed terms are ≤ C√Z(D_δ‖Ḟ‖ + ‖ρ_h‖).
   - For non-small δ, the paper's replacement D_δ² ≤ C/δ is correct for k ≥ 1.
4. **Compactness with just the zero inverse** (l.2030–2061).
   - In the contradiction sequence, the vanishing of the normalized Ḟ comes from the diverging
     coefficient of ∫‖Ḟ‖², together with bounded normalized densities (objection V-3, wording
     only).
   - The u-limit solves (∂_t + D_*)y = P_*J B with B constant. Then y = p_B + S(t)(y₀ − p_B),
     where y₀ − p_B has zero mean. This uses ∫d_f = o(√Z), which holds because d = ‖u‖ → 0 by
     the hypothesis ‖u‖₂ ≤ C₀ε even when Z does not tend to zero.
   - Then L‖(1−M(0))B‖² ≤ C, so ‖B‖ ≤ C/√L. Free-group averaging gives the contradiction.
   - The h-limit has zero field, hence zero density.
   - **T04:** in a twist-mixing model the zero-mean free observation is square integrable (the
     integral saturates at 5.697). Removing the zero mean, or removing the twist, makes it grow
     linearly in L. Both hypotheses are therefore used, and both are supplied.
5. **Current smoothing** (l.2069–2077).
   - The explicit constant is ‖Ḟ‖ ≤ √2((2/d)√V + (d/2)‖F̈‖), with F̈ = J₀h.
   - **T05:** the worst ratio is 0.239 over 160 random cases. Dropping the F̈ term is violated
     by a factor of 12.5.
6. **Parameter choice and quantified endpoints** (l.2079–2096).
   - μ = ε^{2γ}/δ², d = bμ.
   - μ²/δ = ε^{4γ}δ^{−5} ≤ 1 if and only if δ ≥ ε^{4γ/5}. Also δ²μ = ε^{2γ}.
   - Y ≥ c l ε^{4γ} absorbs both W terms.
   - The ODE on [|J|/4, |J|/2] gives |J| ≤ C_K(δ²/(|J|ε^{4γ}) + log(2/ε)), which contradicts
     T ≥ C_K δ ε^{−2γ}.
   - **T06:** symbolic checks. A tolerance below ε^{4γ/5} makes μ²/δ diverge (control).
7. **Rigid alignment** (l.2098–2118).
   - The perturbative argument is correct: the translation derivative is even, centered
     differences are odd, the group acts isometrically, and the pairwise-variance identity holds.
   - **T07:** for nonnegative radial densities, ⟨F₁, F₂(·−y)⟩ is maximal at y = 0 exactly (the
     shell-formula argument of angle_time l.1816–1828). A signed density moves the optimum to
     |y| = 3.3 (control).
8. **Endpoint example** (l.2134–2141). The powers 16/25, 24/25 and 56/25 at k = 3/2 are
   verified, and 6γ/5 < 9/7 on all of (1, 7/2) (T06).

### 1.2 Theorem 13 — what was checked

- **Inputs reused from §1.1:** phase control, floor, `endvir`/`firstI`.
- **`twodens`** (l.1815–1842).
  - Zero mean of the u-limit uses the oriented identity, with a test-function cost
    C_Φ∫d_f = O(Z^{1/(2γ)}) = o(√Z).
  - The flat-norm versions of `freeobs` and `avg` follow by dropping the R^{±2} weights; checked.
- **`fieldq`** (l.1846–1913).
  - J₀ = −C D_* annihilates stationary laws. The stationary linear solution
    y₀ = m₀ + P_*(1−Π)C^*B₀ has field B₀ and zero current (checked).
  - The free current estimate includes the m = 0 harmonic because the w-weight kills it.
  - Duhamel/Minkowski on windows of length 1/δ, averaged over grid offsets.
- **Length** (l.1915–1954).
  - The absorption needs 5α/2 ≥ 2γ. The restriction T ≤ δ^{−2}/2 never binds because 3α > 2γ.
  - D_δ² log(2/ε) = o(δ^{−1}) ≤ O(δε^{−2γ}) when α ≤ γ.
  - **T06:** numerical integration of the worst-case ODE gives T/(δε^{−2γ}) → 2 for every k and α
    tested. Observation V-4: near k = 1 with α = γ convergence is slow (24.9 at ε = 1e-2 for
    k = 1.2); this concerns "sufficiently small ε", not correctness.

### 1.3 Objections and repairs (virial)

| Id | Line | Severity | Objection | Repair |
|---|---|---|---|---|
| V-1 | 2098–2118 | nit (simplification) | The perturbative rigid-alignment argument needs ‖∇(F−F_*)‖ = O(ε), a modulus ω_*(d₀) and a compactness argument for large translations. | For nonnegative densities, use the exact identity ⟨F₁, F₂(·−y)⟩ = 4π∫(−U₁)ρ₂(·−y), maximal at y = 0 (angle_time l.1816–1828; verified in T07). This gives the centered distance with constant one and no smallness. |
| V-2 | 1957–1986 | minor gap in exposition | Thm 13 requires simply connected superlevels. The proof of Cor 14 does not say why its Hamiltonian-flow data satisfy this. The paper gives the reason only for the shear (l.1666–1669). | Add: "the time-λ flow of a spherical Hamiltonian, and the later radial transport, act on each ℓ > 0 slice as area-preserving diffeomorphisms of the half plane, so superlevels remain disks." |
| V-3 | 2036–2038 | wording | "By (grow) … and (phasecontrol), the normalized force derivative tends to zero." In fact it follows from the contradiction hypothesis (the coefficient of ∫‖Ḟ‖² diverges), with (grow) and (phasecontrol) bounding the normalized densities. | Rephrase. |
| V-4 | 1916–1954 | observation | The "sufficiently small ε" threshold degrades as k ↓ 1 with α = γ, through τ^{2k−3} and the logarithm in D_δ². | None needed. Optionally state the explicit dependence. |
| V-5 | 2121–2132 | scope (already stated by the authors) | Alternative (b) of Thm 15 is an RMS force variation of order ε^{14γ/5}, far below the O(ε) field size. The theorem does not decide recurrence; the paper says so explicitly. | None. |

---

## 2. Verdicts — angle_time (`recurrence/angle_time/paper/main.tex`)

| Result (line) | Verdict | Depth | Main reasons and checks |
|---|---|---|---|
| **Thm 7** longer work and confinement (l.914–1188) | **holds conditional on** levels Lemmas 6, 7, 8 and 12 (inputs list l.205–296) | Line by line for the material identity, Lemma 8 and the bootstrap. Lemmas 4–6 re-derived at the level of their bounds. | See below. T06: the table, ζ ≤ 1, αΛ³ = o(1), αΛ⁶ bounded, ε^{2/3}h ≤ 1, and T_b = ε^{−9/7}Λ^{−4} and ε^{−4/3}Λ^{−6}. Control: H_w = ε^{−3/5} breaks ζ ≤ 1. |
| **Thm 10** mean and fluctuation (l.1206–1691) | **holds conditional on** levels Lemmas 5–8 (inverse at zero, stability, high-frequency decay, compact countable Σ). Lemmas 11, 13 and 14 were checked at structure level; the key bound (resint) was verified numerically. | (signed), Lemma 12, the spectral identity (specid), (D1), and the long-time commutator re-derived | T09: ∫D^{−2}dμ_S / (S²j) ≤ 0.58 for S up to 1e6. Without (1+\|λ\|)^{3/2} the ratio grows (78.6), and without j it grows (530). |
| Thm 1 work (l.124) | holds conditional on the same inputs | Absorption arithmetic and Lemma 6 ledger checked | T06 |
| Thm 2 sharpness (l.135) | holds (structure) | Lower-limit sign checked: Im∫ρ/(y−iL) ≥ c/L | — |
| Thm 3 box (l.151) | holds conditional on the inputs | Band-crossing arithmetic | T06 |
| Thm 15 attain (l.1696) | holds (structure). The rigid-alignment step holds exactly. | {f_*, G} = g₀ checked; alignment verified | T07 |
| Thm 16 cold (l.1838) | holds (structure) | Scales checked: d = ε^{1/5} to ε^{−4/5}, ε^{−5/6} and ε^{1/2} | T06 |
| Prop 18, Cor 19 | holds conditional on the external manuscript [full] (certificates not rerun, as stated at l.2083) | Structure | — |

**Theorem 7 detail.**
- **Material identity** (l.1067–1124). I re-derived J_n′ = −i(1+d)z_n(J_n+K_n) + Q^y − Q^0.
  - The lower endpoint vanishes because ν_{f_*} = 1.
  - H₀A^{ν} = V_n + z̄νA^ν makes the primitive terms cancel.
- **Qbound** follows from (JK). The costs (S^{−1} + δ_n + Nκ)·εΛd_N/δ_n² + N·εΛd_N/(Nδ_n) +
  |Q^y| all reduce to εΛ²(1+κS)d_N/δ_n.
- **Lemma 8.**
  - Integration by parts in the numerator gives |A^ν| ≤ C d_N L_a/(Nδ).
  - Bound (extra) follows by duality with fields of size ≤ 1/r², using the Lemma 4 proof with
    ‖Φ_n‖_X ≤ C√N.
  - The bound (Agrad) is uniform in the height y because the denominator does not depend on w
    at fixed y.
- **Bootstrap.** Setting Z = Y/√h gives Z ≤ CΛ³(1 + αZ + √(α(1+Z))). Absorption is checked in
  both rows; in row 2, αΛ⁶ = 1 is still enough.

| Id | Line | Severity | Objection | Repair |
|---|---|---|---|---|
| A-1 | 1131–1138 | nit | √(εY)·log(2/(εY)) ≤ CΛ√(ε(1+Y)) uses monotonicity near zero. That is fine, but the constant depends on Λ ≥ log(1/ε). | None. |
| A-2 | 1557–1600 | unchecked detail | Lemma 14's endpoint and detuning costs integrate the fundamental theorem in ν *after* (resint). I checked (resint) itself, but not the full chain of Cauchy–Schwarz estimates. | Independent re-derivation recommended. |
| A-3 | 1409–1444 | unchecked detail | Lemma 13 (Mlimit) freezes the width per (a, m). I did not re-derive the S^{−1/16} bookkeeping. | Independent re-derivation recommended. |

---

## 3. Verdicts — return_map (`recurrence/return_map/paper/main.tex`)

| Result (line) | Verdict | Depth | Checks |
|---|---|---|---|
| Lemma 8, mixed period derivative (l.645) | **holds** | Independent symbolic re-derivation from my own Lane–Emden recursion and θ-averaging, with no reference to the paper's displayed intermediate formulas | T08: ∂_uv log(T_u/T_v) = (u−v)c(n) with exactly the paper's polynomial. Numerator coefficients in n − 5/2 are all positive (12716009, 273616135/2, 1031596675/4, 1553161125/8). The series matches quadrature of T to 1e-12. |
| Thm 6 closed loop (l.574) | **holds** (the IFT in Lemma 7 was checked at structure level) | The sign of the cross ratio was checked numerically | T08: the log cross ratio is negative for n = 3 and n = 4, within 4–18% of the leading prediction −c(n)ΔuΔv(v̄−ū). |
| Thm 1 main bound (l.180) | holds (structure) | The exact identity (unit) was verified symbolically; the row identity and telescoping were re-derived | T08(d) |
| Lemma 2, Cor 3, Thm 4, Cor 5 | holds (structure) | Convexity of P∘Q^{−1} and the P, Q asymptotics checked by hand | — |
| Prop 9, Thm 10, Lemma 11, Cors 12–13 | **unchecked** beyond reading | — | — |

---

## 4. Imported inputs (checked separately; statements only)

| Input | Used by | Status in this audit |
|---|---|---|
| levels Lemma 5, strict radial inequality → 1 − M(0) invertible (l.354; "Zero is regular by strictness" in Lemma 8) | virial Thm 15 and all (rearr) inversions; angle_time Thm 10 | Statement read; matches its use. Proof not audited. |
| levels Lemma 6, stability: D ≤ Cε², ‖u‖₂ + ‖ρ−ρ_*‖₂ + ‖B‖_X ≤ Cε for all t ∈ ℝ (l.440) | virial Thm 15 (L² hypothesis), Cor 14, Thm 1 reduction; angle_time (stability) | Statement read; it supplies exactly what is used. Proof not audited. |
| levels Lemma 7, ‖T(z)‖ ≤ C A^{−1/4} (l.603) | angle_time input 1 | Statement matches. Proof not audited. |
| levels Lemma 8, Σ compact and countable (l.668) | angle_time Thms 1, 7, 10 | Statement matches. Proof not audited. |
| levels Lemma 12, regular bands (l.1508) | angle_time Thms 3, 7 | Statement matches. Proof not audited. |
| [full], computer-assisted k = 3/2 no-mode and closed-box certificates (external, unrefereed draft, 6 Dec 2026) | virial Cor 16; angle_time Prop 18 / Cor 19 | Not available in the packet; certificates not rerun. Both papers disclose this. |
| [clocks] | angle_time motivation only | Not a premise (l.194–195). |

The bundled `inputs/levels/main.tex` and `inputs/linear/main.pdf` are byte-identical across the
virial and angle_time packets. `virial/inputs/angle_time/main.tex` is byte-identical to the
angle_time paper.

---

## 5. Tests (independent; `tests/`, logs in `logs/`)

| Test | Target | Result | Negative control (must fail) | Result |
|---|---|---|---|---|
| T01 `t01_dilation.py` | virial Lemma 3: X E = Y[a,c] orbit-constant; ℓ = acB[0,a,c]; (1−q)/c two-sided, including degenerate limits | PASS (error 3e-14; limits 0.13–0.66) | Plain dilation q = b = 1: X E varies along orbits | fails as expected (relative variation 0.72–0.85) |
| T02 `t02_area_topology.py` | Disk condition → monotone m(E); ‖G−m‖ ≤ ‖f−m‖; ‖f−G‖ ≤ 2‖f−m‖ ≤ C‖Df‖; G = stellar profile | PASS (‖f−G‖/‖Df‖ ≈ 0.64, stable in λ) | Annular superlevels: Df = 0, f ≠ G; m(E) non-monotone | fails as expected |
| T03 `t03_floor_exponent.py` | ε² ≤ ∫d_f ≤ C d^{1/γ} | PASS (exponent attained, never exceeded, k = 1.2–3.4) | ∫d_f ≤ C d² | diverges as expected |
| T04 `t04_zero_inverse_mixing.py` | Compactness with only the zero inverse: zero-mean free observation in L²_t; constant field forced to O(L^{−1/2}) | PASS (saturates at 5.697) | Nonzero mean; no twist | both grow linearly in L, as expected |
| T05 `t05_current_smoothing.py` | ‖Ḟ‖ ≤ √2((2/d)√V + (d/2)‖F̈‖) | PASS (worst 0.239) | F̈ term dropped | violated ×12.5, as expected |
| T06 `t06_exponents_endpoints.py` | 107 exact checks: virial Thms 1, 11, 12, 13, 15, Cor 14; angle_time Thms 1, 3, 7, 15, 16, Lemma 6. Endpoint ODE for Thm 13. | PASS (ODE ratio → 2) | α = 0.7γ; tolerance below ε^{4γ/5}; H_w = ε^{−3/5} | break absorption, as expected |
| T07 `t07_rigid_alignment.py` | Centered alignment is optimal for nonnegative densities; template inequality | PASS | Signed density | optimum at \|y\| = 3.3, as expected |
| T08 `t08_return_map.py` | c(n) from scratch; series vs quadrature; loop sign; (unit) | PASS | Expansion truncated at quadratic order | loses the coefficient (gives 0), as expected |
| T09 `t09_resint.py` | (resint) ≤ C S² j | PASS (≤ 0.58 up to S = 1e6) | Width without (1+\|λ\|)^{3/2}; width without j | grow like √S, as expected |

**Misdesigned tests and auditor errors** (all logs kept):

| Log | What went wrong (my error) | Fix |
|---|---|---|
| `t01_dilation_MISDESIGNED_v1.log` | Asserted an arbitrary spread bound (<50) on (1−q)/c over a disk reaching into the Kepler exterior. The lemma only claims disk-dependent constants. | Replaced by positivity plus checks at the degenerate limits. |
| `t01_dilation_MISDESIGNED_v2.log` | Spurious (1−q)/c = −16 at k = 3.4: cancellation in finite divided differences on a coarse linear spline grid. | Geometric grid; Hermite–Genocchi simplex quadrature of B″ and Y″. |
| `t04_zero_inverse_mixing_MISDESIGNED_v1.log` | Rough datum (noise smoothed over 25 points), with mixing time longer than the window, so no saturation was visible. | Smooth datum. |
| `t06_exponents_endpoints_MISDESIGNED_v1.log` | Fixed threshold 20 on the ODE ratio; k = 1.2 gave 24.9 at moderate ε. | Test boundedness (non-increasing tail down to ε = 1e-9); the ratio → 2. |
| `t07_rigid_alignment_MISDESIGNED_v1.log` | The signed-density control was shell-dominated, so it was effectively nonnegative and did not test anything. | Core-dominated signed density. |
| `t09_resint_MISDESIGNED_v1.log` | The per-period shortcut froze δ and mis-placed edge poles (41% off brute force). | Exact adaptive quadrature around each pole; agrees with brute force. |
| (no log) | A zip listing truncated at 100 lines made me briefly think `virial/verify/vacuum.{py,log}` were missing from the packet. **False alarm:** the files are present (101 entries). | Retracted before reporting. |

---

## 6. Reproduction on the extraction

- **Run.** `bash VERIFY.sh` on a fresh copy (`repro_asshipped/`), with miniforge `python3` first
  on `PATH`. Exit code 0.
  - **virial:** pins pass; 10 byte-exact logs; 24-page build, warning-free, PDF text matches.
  - **angle_time:** pins pass; 7 byte-exact logs; 23 pages.
  - **return_map:** pins pass; 6 byte-exact logs; 14 pages.
  - Final message: "PASS campaign files, 23 logs, three papers".
  - Log: `logs/verify_asshipped.log`.
- **After the run**, the reproduction copy still checks 0 failures against `ARCHIVE.sha256`.
- **Versions:** Python 3.10.14, numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, pdfTeX 1.40.29
  (TeX Live 2026).
- **Caveat.** This reproduces the authors' diagnostics and builds. It is not independent evidence
  for the theorems; my evidence is §5.

---

## 7. Not checked

- **virial:**
  - Prop 10 (products in the free response, l.935–1082): exponent bookkeeping, the C^{1/12}
    pole subtraction and the two-scale velocity partition.
  - Lemma 5 (boundary values) in detail, and Prop 7.
  - Thm 11's replacement of Prop 10 (l.1325–1369).
  - The rigorous justification of differentiating I and I₁ for classical solutions (accepted at
    structure level).
- **angle_time:**
  - Lemma 11 (approximation in energy).
  - Lemma 13 (variable widths) beyond (resint).
  - Lemma 14's full chain.
  - Lemmas 4 and 5 constants beyond their stated bounds.
  - Clock coordinates near ℓ = 0 (l.538–549).
  - The proofs of Thms 2, 15 and 16 beyond their scales and signs.
- **return_map:**
  - Thm 10, Lemma 11, Prop 9 and Cors 12–13 (read only).
  - The implicit-function step in Lemma 7.
  - The sharpness construction in Thm 1 (not computed).
- **Imported inputs:** all proofs in levels Lemmas 5–8 and 12, and the external [full]
  certificates.
- **The authors' own `verify/*.py`:** run, but not read.

---

## 8. Bottom line

- **No theorem in the Rung 7 packet was broken.** I found no false statement and no major gap.
- **virial Theorem 15** (the force alternative using only the inverse at zero):
  - **Verdict.** Holds conditional on the levels zero-frequency inverse. For the two launches it
    also needs levels Lemma 6, which supplies the L² hypothesis.
  - **Stress-tested steps.** Every step the packet invites reviewers to break survived
    independent re-derivation and adversarial tests with working negative controls:
    - the area comparison and topology;
    - the zero-inverse compactness with oscillatory modes allowed;
    - current smoothing by differences;
    - the quantified endpoints;
    - the rigid alignment.
- **virial Theorem 13 and Corollary 14** hold conditional on (S). Corollary 14 additionally needs
  angle_time Theorem 7. Its proof should state why its data keep simply connected superlevels
  (V-2, a one-sentence repair).
- **angle_time Theorem 7** (confinement to ε^{−9/7}Λ^{−4}, and ε^{−4/3}Λ^{−6} for ℓ ≥ ℓ₀) and
  **Theorem 10** hold conditional on levels Lemmas 5–8 and 12. Parts of Theorem 10's
  variable-width machinery (Lemmas 13 and 14) were checked only at structure level, and its key
  frequency bound only numerically.
- **return_map.** The Lemma 8 coefficient c(n) is confirmed exactly by an independent
  derivation, and the Theorem 6 loop sign is confirmed numerically. Theorem 10 is unchecked.
- **Repairs:** V-1 (simplify the alignment), V-2 (topology sentence in Cor 14) and V-3 (wording).
  None affects any conclusion.
- **Scope.** As the authors themselves state, none of these results decides forward relaxation
  versus recurrence. The k = 3/2 applications rest on unrerun external computer-assisted
  certificates.
