# Strict blind hostile audit of the low-β shell packages (Audit B)

**Objects (two Codex GPT-6.3-Astra packages):**

- **O** = `recurrence/alltime_rigidity_odd_cancellation/` — *Odd angular tests for all-time exterior shells*. The paper (`paper/main.tex`, 918 lines; `main.pdf`, 22 pp.; 18 manifest entries) contains:
  - Theorem 1 for β > β₁ ≈ 0.1938776 < 1/5;
  - Corollary 10;
  - Proposition 11 (band sharpness);
  - Proposition 12 (localized harmonic pole).
- **D** = `recurrence/alltime_rigidity_dini_closure/`, unique results only. The paper (`paper/main.tex`, 720 lines; `main.pdf`, 19 pp.; 14 manifest entries) contains:
  - Proposition 10 (spectral-spread condition for 0 < β ≤ β₀);
  - Corollary 11 (finite-N-line forces, every β > 0, any frequency spacing);
  - Proposition 12 (pinned polytrope cutoff, with full stationarity in case (c) for β > β₀ = √(3/2) − 1).

**Date and pins:** 18 Dec 2026. Start pin 16:56:42Z, blind freeze 18:08:56Z, end pin 18:11:22Z.

**Auditor:** Claude Opus 5.5 (`claude-opus-5-5`), as an independent cross-model hostile referee. I wrote no part of either package.

**Isolation:**
- I wrote only inside `recurrence/independent_audit_slow_drift_v2_and_low_beta_20261218/`.
- Every other directory was read-only. Replays ran on `scratch/snapshot_odd_cancellation/` and `scratch/snapshot_dini_closure/`.
- I ran no git, GitHub, network, registry or external-model commands.
- All scripts ran single-threaded (`OMP/OPENBLAS/VECLIB/MKL_NUM_THREADS=1`, `python3 -I -B`).

**Protocol:** strict blind. Each step is logged in `audit_b/blind_timeline_b.log`.
1. Pin the start hashes.
2. Read only `paper/main.tex` of each package.
3. Re-derive and test independently.
4. Freeze the blind notes and all script/output hashes.
5. Unblind and replay on snapshots.
6. Take end pins.

---

## 0. Verdict

**O: 0 F / 0 SG / 0 LRG / 0 FS + 2 ES.**
- I found no fatal error, gap or formula/sign slip in the 22-page paper.
- Every item the task names re-derives correctly:
  - the exact root;
  - the signed odd cancellation (5.2) and (5.8)–(5.13);
  - the divergence identity and the margin β/2;
  - endpoint separation (§7);
  - Proposition 11;
  - Proposition 12.
- The two ES items are notation only. The more serious one is a collision on ν that silently exceeds the range of Lemma 3. It causes no invalid use.

**D, unique results (Proposition 10, Corollary 11, Proposition 12): 0 F / 0 SG / 0 LRG / 0 FS + 1 ES.**
- I found no fatal error, gap or slip.
- The ES item concerns how Proposition 12(c) meets the hypothesis r₁ > R₀ of Theorem 1. It does so through the auxiliary rescaled polytrope. That step is correct but presented only as an "equivalent" aside.

| Class | **O (odd_cancellation)** | **D (dini_closure, unique results)** |
|---|---|---|
| Fatal (F) | **0** | **0** |
| Substantial gap (SG) | **0** | **0** |
| Locally repairable gap (LRG) | **0** | **0** |
| Formula/sign slip (FS) | **0** | **0** |
| Exposition/scope (ES) | **2** (ES-O-1, ES-O-2) | **1** (ES-D-1) |

The blind tallies frozen at 18:08:56Z are identical to these. Unblinding changed nothing (§4).

**Checks run:**

| Check | Result |
|---|---|
| Blind scripts b1–b8, final versions, my own code; nothing imports package code | **261/261 PASS** |
| Blind rebuild from `main.tex` alone (3× pdflatex) | O: 22 pp., D: 19 pp., both **byte-identical** to the shipped PDFs, 0 warnings |
| Replay of `verify/reproduce.sh` on snapshots | O: **PASS** (18/18 controls rejected); D: **PASS** (8/8) |
| Manifests on snapshots | O **18/18**, D **14/14**; inventory equal before and after replay |
| Milestone evidence hashes | O **6/6**, D **6/6** |
| Provenance pins cited by the authors | **4/4 MATCH** |
| Start-to-end pins, Audit B packages | O **19/19**, D **15/15**, file lists unchanged |
| Start-to-end pins, Audit A packages and the reference review | slow_drift_v2 **31/31**, slow_drift **20/20**, review **1/1** |

---

## 1. Blind protocol and integrity

| Time (UTC) | Step |
|---|---|
| 16:56:42 | **Start pins.** All files: O 19, D 15 (`pins/start_alltime_rigidity_*.sha256`). Exposure before the blind phase was a listing of file names only. |
| 17:19:11 → 17:33:22 | **Blind reading** of `paper/main.tex` of each package in full: O lines 1–918, D lines 1–720. Nothing else was opened. |
| 17:38:53 | **Blind builds** from copies of `main.tex` alone in `audit_b/build_blind_{odd,dini}/`. Both PDFs are byte-identical to the start pins (O `3833af22…3db53`, D `90c0a982…bdd3`). Neither `main.log` has a warning. The equation and result map came from the blind `.aux`. |
| … → 18:08:56 | **Blind scripts** b1–b8 written and run (§2, §3, §5). Targeted re-reads touched only `main.tex`. |
| 18:08:56 | **FREEZE.** I recorded sha256 of `blind_notes/BLIND_NOTES_B.md`, all 9 scripts, all 15 outputs (8 final runs and 7 retained harness runs) and the blind builds. The timeline hash at freeze, `6fcaf5f6…bec63a`, is in `pins/blind_freeze_b.txt`. |
| 18:09:34 → 18:09:43 | **Unblind.** Snapshots made with `cp -Rp`. Both replays run (§6). |
| ~18:10 | **Unblinded documents read:** STATUS, HANDOFF, milestone, `verify/AUDIT.md`, `reproduce.sh`, `integrity.py` (both packages) and D's `window.py`. Manifests, milestone evidence and provenance pins checked. |
| 18:11:22 | **End pins.** All five pinned sets unchanged. `pins/end_audit_b_*.sha256` are byte-identical to the start pin files. |

| Package | `PACKAGE.sha256` | `paper/main.tex` | `paper/main.pdf` |
|---|---|---|---|
| O | `1c26759c…b5386` | `6ef66715…cd3f6b` | `3833af22…3db53` |
| D | `a1cb4679…9cfab` | `d0db108b…15d9` | `90c0a982…bdd3` |

---

## 2. Package O — item-by-item (blind)

### 2.1 The exact root (1.1). **Verified.** (b1)

**The root itself:**
- (5+β)(1/2−2β−β²) = 2β is equivalent to 2β³ + 14β² + 23β − 5 = 0.
- A Sturm count shows exactly one root in (19/100, 1/5), with exact rational endpoint signs.
- The derivative of the difference is −3β² − 14β − 23/2 < 0. This confirms the sentence at line 76, "decreases strictly there with opposite endpoint signs".
- The other two real roots are −3.806 and −3.388, so β₁ is the only positive root.
- β₁ = 0.19387762517959…, matching the stated 0.1938776. β₁ < 1/5 < β₀.
- The Cardano closed form agrees.

**Consequences of the cubic.** Modulo the cubic: η = β/(4+p), ν = β − η, λ₀ = (1+p)η and δ = β + 2η. In particular η = (δ−β)/2 = z/2, and the scale identities hold exactly. At β₁ the values are:

| Quantity | Value |
|---|---|
| p | 1.19388 |
| γ | 0.59694 |
| s_* | 1.09694 |
| δ | 0.26853 |
| η | 0.037328 |
| η₂ | 0.044565 |
| λ₀ | 0.081893 |
| ν | 0.15655 |

The paper's bounds η < 1/25, λ₀ < 9/100, ν < 17/100 and δ < 7/25 all hold.

**Ledger.** All of about 60 T^a L^b inequalities in §§4–7 pass, including (4.3), (5.12) and (6.x). The tightest margins:
- 8η = 0.2986 < 1/3;
- 2η = 0.0747 < 1/8 (§6.1 smoothing);
- 4η < 2λ₀;
- (2−γ)/3 = 0.468 > δ, and (2−s_*)/3 = 0.301 > 2η. These two come from the authors' audit table and were checked after unblinding.

### 2.2 Signed odd-Ω_u cancellation (5.2) and pair expansion (5.8). **Verified.** (b2)

The model is the **non-Kepler** potential P(q) = −(2q)^{1/2} − 0.2(2q)^{1/4}, with d = 0.4 and d = 0.1.

**Chart:**
- The u² identity holds to 3e-16, and ψ(π) = π.
- |∂(2E,ℓ)/∂(a,b)| = 2w.
- The phase-measure Jacobian is 2qw/Ω to 1.4e-10, i.e. 8π²(w/Ω)dψ da db.

**Velocity transfers.** a_u, b_u and Ω_u, obtained by perturbing u at fixed (q,ℓ) and re-solving the turning points, equal (u/q)K_i to a relative error ≤ 9e-8. Here K_a = −a/(dD(a)), K_b = b/(dD(b)) and K_Ω = Ω_a K_a + Ω_b K_b. The twist (2.2) holds.

**(5.2):**
- The half-orbit sine formula C_j^i = (iΩK_i/π)∫ sin(jψ_x)B₁/(x√(2x)) dx matches the direct full-orbit average to ≤ 1.6e-8 of scale.
- **C₀^i = 0** to 1e-11 of scale for i = a, b, Ω.
- d·K_Ω = O(d): halving ratios are 1.96–1.997, whereas d·K_a ≈ −5. This is the symmetry Ω_a − Ω_b → 0 that the authors' audit invokes.

**(5.8):**
- The pair expansion holds to 1e-15.
- **The n = m summand is eliminated exactly.** Adding 1000 to g_m changes the result by 1e-13 relative.
- Parseval (5.3) holds.

### 2.3 Transfer algebra (5.9)–(5.13). **Verified.** (b3)

- **(4.7)/(5.9):** the finite-interval Fourier identity with both endpoint terms and the width residual holds to 1e-14. So do the backward representation and the ρ-identity.
- **(5.8):** the time convolution of the I-restricted factors agrees, to truncation (2.9e-3 at S = 4000).
- **(5.11):** exact SymPy check of the chain rule with a label-dependent time frequency, using concrete Z(u,t) and ω(u).
  - The term ω_u ∂_τ Ẑ is precisely the frequency derivative that must be subtracted.
  - ∂_u(1/D′_n) = −i(nΩ_u + ω_u)/D′_n².
  - Numerical integration by parts with a label-dependent frequency agrees to 5e-11.
- **(5.10):** the sums are bounded. The maximum ratios are 2.575 (j = 1) and 0.183 (j = 2), and Σ 1/⟨ω+ny⟩ / log N ≤ 0.794.
- **(5.13):** the per-band recentred bound has maximum ratio 12.44 ≤ 4π. Row and column sums are bounded, and ‖M‖ ≤ √(row·col).

### 2.4 Divergence identity and the square-integrability margin β/2 (§§5.2, 6). **Verified.** (b4)

These checks run on true level sets {Ω = y} of the model chart.

**Label-space form behind (5.5)/(5.11).**
- The identity ∫J₀ ξ av(∂_u G) = −∫J₀ av((a_u ξ_a + b_u ξ_b)G) holds to 1e-6 relative, with J₀ = w/Ω.
- This is the physical-measure integration by parts in u that the paper uses. There is no derivative of the density 1/q.

**Fold bound and arcsine mass.**
- The fold bound (3.5), ∫(b−a)/√((q−a)(b−q)) da, has maximum 1.2004 along a level (1.1942 at the circle).
- The arcsine mass at fixed d is exactly π: 3.141592653589793 at d = 0.3 and d = 0.01. This is the mass used in (4.10) and §6.1.

**The margin.** The Y amplitude d^{−1/2+β/2} is square integrable along a level. β·∫d^{−1+β} da takes the values:

| β | β·∫d^{−1+β} da |
|---|---|
| β₁ | 0.5079 |
| β₁/2 | 0.5030 |
| β₁/4 | 0.5012 |
| β₁/8 | 0.5006 |

- The square integral is therefore ≍ 1/(2β). The margin is **exactly β/2** in the amplitude exponent, and it disappears as β → 0, as the authors state.
- The cutoff integrals increase to the full value with a gap ∝ ε^β (fitted exponent 0.1939), uniformly in the T^{−1/3} cutoff.
- The X amplitudes have squared exponents 0.194 and −0.418, both > −1.
- §6.1 has s = s_* + 1/2 − β = 1.403 < 2.

**Lemma 4 (nested orbits).** ‖T_m‖² ≤ C log(2+m)/m. The normalised constants are 0.28–0.48 for m = 1…64, grid-converged to 2e-4 at m = 32. The fitted decay exponent is −0.73, the log-corrected −1.

### 2.5 Endpoint separation, Lemma 9 (§7). **Verified.** (b5)

The test covers 400 random (T, L, m, a, d) with d > 2p_m in the asymptotic regime L^{10} ≫ πC_d/c.
- A second label b′ with **exactly** opposite phase e^{imΩW} exists at distance ≤ (πC_d/c)/(T√d). The maximum ratio to this bound is 0.934.
- The h_* disks stay off coalescence with comparable diameters: max (|b′−b| + 2h_*)/d = 9.3e-4, because T d^{3/2} ≳ |m| L^{10}.
- The phase change across a disk is ≤ C L^{−8}.
- W ≤ T and 1/J ≤ √d.
- **Both branches occur:** branch 1 in 157 trials and branch 2 in 243. In branch 2, J < T^{4η}, |m| < T^{4η} and d > T^{−8η}. Since 8η = 0.2986 < 1/3, d ≳ T^{−1/3}.
- Lemma 7(ii) requires 1 ≤ J ≤ CT^{1/3}. It is invoked only in branch 2, where J < T^{4η}, so the hypothesis holds.
- The concluding algebra, adding the two opposite-sign equations, bounds h_m^0 (20 000 random instances).

### 2.6 Power balance (§8.2). **Verified.** (b1, by hand)

**Elimination.** Eliminating v and w from v ≥ z + (1+p)h, w ≤ β − h and v − w ≤ β − z − (2+p)h gives 2β ≥ 2z + (4+2p)h. With h ≥ z/2 this becomes 2β ≥ (4+p)z with z = 1/2 − 2β − β², which is exactly (1.1).

**LP (HiGHS) check:**
- The bisection threshold is 0.193877618, within LP tolerance of β₁.
- The LP is infeasible at β₁ − 1e-5 and feasible at β₁ + 1e-5.
- h = η and v = w = ν are tight in all three constraints.

### 2.7 Proposition 11 (band sharpness). **Verified.** (b3)

**Upper bound.** The exact sup over unit ℓ² nonnegative z of Σ_{n≤K} Σ_j z_j ∫_j^{j+1} dτ/(r′² + (τ+ny)²) satisfies sup·r′/√K ∈ [1.46, 5.23]. Fitted log-log slopes are 0.4996 in K and −1.019 in r′.

**Lower bound.** The pole-band construction (equal weights on the bands containing −ny) attains ≥ √K·arctan(1/(2r′))/r′.
- The same holds for K < n ≤ 2K.
- Deleting one summand leaves ratio 0.9985, which confirms "deleting one diagonal summand cannot improve this power".

### 2.8 Proposition 12 (localized harmonic pole). **Verified.** (b6)

The test uses U = U_c + κq, with a patch a ∈ (0.8, 1.0), b ∈ (1.6, 1.8), q_c = 1.3 and F = e^{−E}(1+ℓ) (so F_E < 0).

**Harmonic chart:**
- Ω ≡ 2√κ to 1e-15.
- ψ = θ.
- ℓ = 2κab.

**The input c B₁:**
- c B₁ = F_E u B₁/(2Q√(2Q)) is real and odd, so c₁ is purely imaginary (|Re| ≈ 2e-16) with Im c₁ > 0.
- E_u = u/(2q) at fixed (q,ℓ).
- V₁(q_c) > 0.

**The pole.** Im K^loc_{s−iy_c} B₁(q_c) ~ C/s: the log-log slope is −1.000001, and s·Im K → the m = 1 numerator 0.1250536.

**Persistence.**
- C³ perturbations with sup|Ω − y_c| ≤ s keep ≥ 0.78 of the limit (0.797 and 0.786 at s = 1e-2 and 1e-3).
- Re c₁ = 0 holds for every potential, by oddness under time reversal. This strengthens the "persist by compactness" step.

### 2.9 Corollary 10. **Verified by hand.**

**Interpolation inequality.** The exponents in ‖S‖_{C^{1,γ}} ≲ A₀^{(β−γ)/(1+β)} ‖S‖_{C^{1,β}}^{(1+γ)/(1+β)} are the correct convex combination.

**Contrapositive.** If the limsup were ≤ c·A₀^{−(β−γ)/(1+γ)}, the C^{1,γ} norm on a tail would be ≤ C c^{(1+γ)/(1+β)}. Theorem 1 at exponent γ > β₁ then gives stationarity on the tail, and backward uniqueness (Gronwall) extends it to all times.

### 2.10 Further hostile checks of O (no finding)

**(4.11).** In the proof, the T P_* T^η term equals A T^{3η} L^{30p−1980}, using δ − β = 2η. This is the stated T-power with a better log power than the stated A T^{3η} L^{50}, so the stated bound is harmless.
- The averaging at d ≥ T^{−2/3}, with h = c/(T√d) ≤ d/4, keeps the bump off the diagonal.
- Linear extrapolation below T^{−2/3} costs O(T^{−2p/3}).
- So the "uniform C^{1,β} in the labels" step needs nothing near circles.

**Where the post-§4 ν is used.** Every use after §4 is the (4.1) value:

| Line | Condition | Value |
|---|---|---|
| 256 | N_* = T^{2ν} | — |
| 499 | ν + η = β | — |
| 517 | 2ν + (3/2+β)/3 < 1 | 0.878 |
| 535 | λ₀ < ν | — |
| 548 | η + ν = β < δ + λ₀ | — |
| 875 | §8.2 | — |

All of these hold.

### 2.11 Exposition/scope items for O

**ES-O-1 — the ν collision.**
- Lemma 3 (line 198) states the resolvent-coefficient Hölder bound for "some 0 < ν < min(β/2, 1/8)".
- (4.1) (line 250) redefines ν = (3+p)η = β − η ≈ 0.157. This exceeds β₁/2 ≈ 0.097 and the cap 1/8.
- §7 silently renames the Lemma 3 exponent ν₁ (lines 768, 780).
- I checked every use. None applies Lemma 3 with the (4.1) value, and there is no invalid inequality. A C^{ν′} bound does not control a C^ν norm for ν > ν′, so a reader who conflates the two would be outside Lemma 3's range.
- *Fix:* name the Lemma 3 exponent ν₁ in Lemma 3 itself, or rename (4.1).

**ES-O-2 — other overloaded symbols.** None causes a wrong inequality in the checked ledger. This is a readability item.
- J: J := T/W (line 441), J_j and J_k (unit bands), J₀ = w/Ω (label density). STATUS also uses J = ∂_tμ, and the HANDOFF has to warn that "this J is … unrelated to the mass current".
- W: the reference mass W(q) and the window length W.
- R: in Lemma 2 and as the width.
- D: D(z), the budget D, D_I, D_m, D′_n, D_*, D₁.
- γ: Corollary 10's interpolation exponent vs γ = p/2.
- h: the secant step, h_m^j, and the §8.2 exponent.
- H: ⟨ω⟩ vs the resolvent H_z.
- c/C: coefficient vs generic constants. This one is partly acknowledged, through C_abs.

**Observations (not scored):**
- The paper restates and adapts §§2–3 and parts of §7 from the D draft and from [EP]. The authors pin the comparison TeX `d0db108b…`, which matches D. I re-derived the restated identities that O uses, not the cited drafts.
- The §6 smoothing condition 8η < 1/3 has a 10 % margin.

---

## 3. Package D — unique results (blind)

### 3.1 Proposition 10 (spectral spread, 0 < β ≤ β₀). **Verified.** (b1, by hand)

**Parseval.** 𝒱 = L²([q₋,q₊], dq) (line 614) is a Hilbert space, so Parseval with Cauchy–Schwarz is legitimate: Σ_{j≠0}‖μ_j‖² ≥ Z_*²/(4W²).

**Stopping rule:**
- Z_*/(AL⁴) = T^{a₀²−1} L^{−244−30a₀²} → ∞, so subtracting the mean leaves at least Z_*/2.
- Z_*/2 ≳ A T^{a₀²−1} L^{−285} reduces to 30a₀² ≤ 45, with equality exactly at β₀.

**Ledger:**
- The moving-error ledger A^β L^{30β+1} Z_* ≤ D L^{−15} needs 30β ≤ 24.
- D/A = T^β L^{…} ≤ T^{β₀}, and s_* ≤ 1 + β₀/2.
- The cardinality bound comes out as c T^{2(a₀²−1)} L^{−578}, at least the stated L^{−600}.
- The ledger holds on a 400-point grid in (0, β₀]. The truncation tail is T^{−9−40β}.

### 3.2 Corollary 11 (finite-N-line forces, every β > 0). **Verified.** (b7, by hand)

**The compactness lemma (line 657).** Every nonzero Hilbert-valued sum of ≤ n exponentials has half its squared L²(0,1) norm in a number of Fourier indices bounded in terms of n alone. The proof is correct:
- pass to pairwise bounded or diverging frequency differences;
- remodulate each class by its nearest carrier integer;
- bound H¹ ≤ C·L² on the ODE solution space. This holds uniformly on a compact coefficient set and survives coalescence. It is applied in an orthonormal basis of the coefficient span;
- cross-class inner products are O(‖·‖_{H¹}²/separation);
- each class has Fourier tail C‖v‖²/J;
- the windows are eventually disjoint and capture at least half the mass.

**Numerics:**
- 18 000 trials over random, clustered, nearly confluent, half-integer-carrier, near-cancelling and 2π-spaced families, n = 1…6. The maximum count is **n + 1**.
- Adversarial hill-climbing for n = 2, 3 also gives at most n + 1.

**Coalescence (80-digit confluent Newton basis).** sup‖v′‖/‖v‖ on the span is continuous through coalescence. Spacings 1e-5, 1e-9 and 1e-14 agree to 1e-7, giving 3.503, 7.766 and 13.055 for n = 2, 3, 4.

**Tail and cross terms.** Fourier tail · J/‖v‖²_{H¹} ≤ 0.041, and cross-class |⟨u, v e^{2πiKt}⟩|·K/(‖u‖_{H¹}‖v‖_{H¹}) ≤ 0.126.

**Reduction to Proposition 10.**
- Subtract the mean, so n = N + 1.
- Rescale the interval of Proposition 10 to unit length; the lemma is uniform in frequencies.
- The count c T^{2(a₀²−1)} L^{−600} → ∞ contradicts the bound for small A.
- β > β₀ is covered by Theorem 1.
- A nonstationary solution on ℝ is nonstationary on one half-line.

### 3.3 Proposition 12 (pinned polytrope). **Verified.** (b8, by hand)

**Background:**
- The density constant is ρ = 2^{3/2} π B(3/2, k+1) c₀ Ψ^{k+3/2}.
- Lane–Emden gives a finite radius for k = 1.2, 1.5, 1.9 and 3.4 (n < 5). For k = 7/2 (Plummer) it does not terminate.
- ρ₀ is strictly decreasing.
- U₀ joins −M/r at R and exceeds E_c outside R, so supp f₀ ⊂ {r ≤ R}.
- Σ = {E₀ = E_c} is compact and regular. min|∇E₀| on Σ equals the surface gravity M/R², which is > 0.

**Singular-set detection:**
- The limiting local β-Hölder seminorm of s_+^{k−1} is ∞ for k−1 < β, exactly 1 for equality, and decays like ε^{0.3000} → 0 for k−1 > β.
- It is invariant up to a fixed multiple under C^{1,1} reparametrisation and Lipschitz matrix factors: A(0)φ′(0)^β, with 1.700001 vs 1.7 and 1.581139 vs 2.5^{1/2}. This is "the variation of the derivative matrix contributes zero since β < 1".

**Flow regularity:**
- The force formula −4πx∫₀¹t²ρ(t|x|)dt equals −M(r)x/r³ to 9e-16.
- DF = −(4π/3)[ρ̄I + 3(ρ−ρ̄)x̂x̂] with ρ − ρ̄ = O(r).
- DF is Lipschitz up to the centre (constant 9.33 for a density with a kink). This is the C^{1,1} flow the transport of the singular set needs.

**Tangency (SymPy).** d/dt E₀ = v·(∇U₀ − ∇U) along the true flow. Vanishing on a velocity sphere of positive radius forces ∇U = ∇U₀.

**Restriction and rescaling:**
- Restriction lemma: [(g1_{s>0})′]_β ≤ [g′]_β when g(0) = g′(0) = 0.
- Stationary rescaling λ^{3/2} f₀(λx, v/√λ):
  - mass preserved to 3e-9;
  - Poisson residual 1e-7 for (λ³ρ₀(λx), λU₀(λx));
  - Kepler potential outside R/λ < R/2;
  - f_λ is a function of E_λ.
- f_aux + f_ext is again a classical solution, because positive exterior characteristics never reach r = R.

**Interior shear:**
- sign V_eff′ = sign(rM₀ − L_v), and rM₀ is strictly increasing.
- V_eff″(r_c) = 4πρ₀(r_c) + M₀(r_c)/r_c³ to 5e-6, strictly decreasing in r_c.
- The radial frequency tends to √V_eff″(r_c) on circles (≤ 7e-7). It is computed with the cancellation-free period T_r = 2∫₀^π dθ/√(2V[r₋,r₊,r(θ)]).
- Ω_r is nonconstant on the connected two-turn domain {0 < L_v < RM, V_eff(r_c) < E₀ < V_eff(R)}.

**Cases.** (a) holds by the empty separating sphere, (b) by conservation of exterior mass, and (c) by Theorem 1 through the auxiliary polytrope.

**Admissible range.** k − 1 ≤ β < 1 forces 1 < k < 2. k = 3/2 at β = 1/2 is included, and k = 2 at β < 1 is not, as the paper states.

### 3.4 Exposition/scope item for D

**ES-D-1 — how Proposition 12(c) meets r₁ > R₀.**
- Theorem 1 (line 81) requires the shell support to satisfy r₁ > R₀ strictly.
- In Proposition 12 the exterior distribution reaches r = R, the support radius of the interior star. The proof (line 688) acknowledges the contact, as does STATUS.
- The proof first says "The proof of Theorem 1 needs only that equation on an annulus bounded away from zero". That is a claim about the proof, not the statement.
- It then says "Equivalently one can place an auxiliary static polytrope of mass M in r < R/2". This auxiliary construction is precisely what makes Theorem 1's stated hypothesis hold, with R₀ = R/λ < R/2 < R = r₁. It also needs the one-line check that f_ext stays a classical solution of the auxiliary system.
- The argument is correct. Its logical role should be stated, not presented as an equivalent aside.
- *Fix:* one sentence.

**Observations (not scored):**
- Proposition 12(c) uses only the shell theorem on the exterior. If O's Theorem 1 is accepted, the same proof gives (c) for every β > β₁ ≈ 0.1939. Neither paper claims this.
- The bound in Corollary 11 comes from compactness and is not effective. The statement claims only N-dependence, and numerically n + 1 indices always sufficed (b7).

---

## 4. Unblinding comparison

- **Author audits vs my blind findings.** The authors name three sensitive steps, and I re-derived each independently before reading their list:
  1. The per-orbit square envelope: b3 (5.13) and Schur.
  2. The variable Fourier argument in (5.11): b3, exact chain rule.
  3. The weighted crossing estimate (6.8): b4, margin and fold.

  Their (6.4)–(6.10) row states "the worst power 1/2+β−s_* = −1/2+β/2 is square integrable at a circle". My b4 measured exactly that margin. Their §7 row, "Td^{3/2} ≳ |m|L^{10}" and "d^{β−1/2}/J ≲ d^β", is b5.
- **Their diagnostics vs mine.**
  - `nested.py` (shipped in both packages, identical output) gives √m·‖T_m‖ = 0.537 → 0.741 for m = 4 → 256, i.e. ‖T_m‖ ~ √(log m/m). This agrees with my Lemma 4 constants.
  - D's `window.py` captures 0.9807 of the energy in translated bands down to separation 1e-10. This agrees with b7.
  - O's `budget.py` gives root 0.193877625180, η 0.037328108, split 2λ₀ = 0.163786602 and tail 2ν = 0.313099034. These agree with b1.
- **HANDOFF and STATUS claims:**
  - (4.10) ⇒ (4.11) "removes the apparent circular dependence";
  - "J = T/W … local to Lemma 7" (J is defined at line 441 for Lemma 7(ii) and reused in Lemma 9 only through it);
  - "the square-integrability margin … is exactly β/2".

  All are accurate. No author statement contradicts the frozen blind notes. Neither package claims ES-O-1 or ES-D-1, but the HANDOFF's J warning independently confirms ES-O-2.
- **Provenance:**
  - D's `verify/AUDIT.md` pins `alltime_rigidity_sharp_endpoint`, `alltime_shell_rigidity` and `fable_phase3` main.tex (`c701956a…`, `038a4be8…`, `e466a83a…`).
  - O's audit pins D's main.tex `d0db108b…`.

  All four match the current files. The milestone evidence (6 + 6 hashes) matches the snapshots. Both milestones are marked unfiled, with review pending.

---

## 5. Numerical harness record (my defects, not the papers')

Each first output is kept as `audit_b/scripts/*_v1harness.out` (b8 also has `_v2harness.out`).

| Script | First run | Defect (mine) | Final |
|---|---|---|---|
| b1 | 104/107 | (i) asserted "one real root"; the cubic has three, two negative. (ii) A doubled T factor in the nΩ_u ledger line. (iii) LP tolerance 1e-9 below the HiGHS feasibility tolerance; replaced by 1e-7 plus a ±1e-5 bracket. | 108/108 |
| b2 | 41/44 | Relative error at d = 0.1, where C_j ≈ 1e-9; normalised by scale. | 44/44 |
| b3 | 18/19 | SymPy `Subs` dummies not canonicalised; replaced by an exact concrete-function check. | 19/19 |
| b4 | 11/16 | (i) Cancellation in q − a in the arcsine test (error 1e-11). (ii) zc − t^{1/β} rounded to zc, giving d = 0 and an infinite integral; fixed with the slope expansion at the circle. (iii) An ill-posed cutoff criterion, replaced by the gap ∝ ε^β test. | 16/16 |
| b5 | 6/8 | T up to 1e14 pushed m·Ω·W to about 1e14, beyond double precision. L ∈ [1.2, 2] was outside L^{10} ≫ πC_d/c. Moved to the asymptotic regime. | 8/8 |
| b6 | — | Pre-run removal of one dead line. | 10/10 |
| b7 | — | Pre-run: 80-digit precision; coalescence test restricted to spacings ≤ 1e-5. | 8/8 |
| b8 | crash; 41/48; crash; crash | (i) Crash on the n = 5 no-radius branch. (ii) An absolute regularity threshold for R = 38.5; an over-strict decay threshold; a Gauss rule across a density kink; a brentq turning-point tolerance that clipped E − V < 0 and gave Ω_r = 0. (iii) brentq rtol below 4·eps. (iv) E − V at the 1e-16 rounding level at the extreme nodes, fixed by the identity E − V = (r−r₋)(r₊−r)V[r₋,r₊,r]. The outputs of attempts 3 and 4 were overwritten; both are logged in the timeline. | 48/48 |

---

## 6. Replay (on snapshots)

The environment was Python 3.10.14, NumPy 2.2.6 and pdfTeX 1.40.29 (TeX Live 2026), with `PYTHON` set to miniforge python3 and single-threaded.

**O, `sh scratch/snapshot_odd_cancellation/verify/reproduce.sh` — exit 0, 5 s:**
- `integrity.py`: 18/18 before and after.
- 10 diagnostics passed: odd, transfer, bands, budget, mean_core, fold, nested, sampling, particles, projection. The largest transfer discrepancy was 1.13e-11.
- **18/18 negative controls rejected** with their designated messages.
- Three pdflatex passes give a byte-identical 22-page PDF with zero final warnings, boxes, missing characters or undefined references.
- No `.replay.*` scratch was left behind.

**D, `sh scratch/snapshot_dini_closure/verify/reproduce.sh` — exit 0, 4 s:**
- `integrity.py`: 14/14 before and after.
- 6 diagnostics passed: fold, nested, sampling, budget, particles, window. The β₀ margin changes sign between 0.22474 and 0.22475.
- **8/8 controls rejected.**
- Byte-identical 19-page PDF with zero final warnings or boxes.
- No leftover scratch.

Logs: `scratch/replay_odd_cancellation.log` and `scratch/replay_dini_closure.log`.

---

## 7. Depth and limits of this audit

These verdicts rest on:
1. A full blind reading of both manuscripts.
2. Exact algebra (SymPy, Sturm, Cardano) for every closed-form identity named in the task.
3. The complete T^a L^b ledger of O §§4–7 and D Proposition 10, plus the §8.2 LP.
4. Numerical reconstruction on a **non-Kepler** chart of the geometric and analytic mechanisms: (5.2), (5.8)–(5.13), the label divergence, the margin β/2, Lemma 4, Lemma 9 and Propositions 11–12 of O; Corollary 11 and Proposition 12 of D.
5. Hand re-derivation of every proof step quoted in §§2–3.

**Limits:**
- Numerical checks of an inequality on model data cannot certify the inequality for all solutions. They can only fail to refute it.
- The §§2–3 machinery that O restates from the D and [EP] drafts was checked through the identities O actually uses, not re-audited as standalone papers.
- For D, only the three unique results were in scope. Theorem 1 of D and Lemmas 4–8 were used as stated.

No registry, filing or external action was taken.

---

## 8. Artefacts

All paths are relative to `recurrence/independent_audit_slow_drift_v2_and_low_beta_20261218/`.

**Protocol record:**
- `audit_b/blind_timeline_b.log` — the full protocol timeline, including the FROZEN hash lines.
- `pins/blind_freeze_b.txt` — the timeline hash at freeze.
- `audit_b/blind_notes/BLIND_NOTES_B.md` — the frozen blind notes, sha256 `2b915f1f77e5bf674af2fe0ba83d959d5ee1755c4dd75feaf6446576cc8f6a3d`.

**Builds, snapshots and pins:**
- `audit_b/build_blind_odd/` and `audit_b/build_blind_dini/` — the blind builds.
- `scratch/snapshot_odd_cancellation/` and `scratch/snapshot_dini_closure/` — the replay snapshots, with their replay logs.
- Pins: `pins/start_alltime_rigidity_*.sha256`, `pins/end_audit_b_*.sha256` and `pins/end_audit_b_time.txt`.

**Scripts in `audit_b/scripts/`** (frozen hashes):

| Script | sha256 | Final output sha256 | Result |
|---|---|---|---|
| `b_chart.py` (shared model chart) | `fdb49f2eca622be609a7a2994115eb37a021150b5176e426fb627655552f73d5` | — | — |
| `b1_root_exponents.py` | `b57db6fbea7682c85724463a82cc4fc0bc9d1beb015a8ab31a52c1829a2eacb6` | `37cbc72898b9849314b4dbc26743a8000b11d24b4fd3c096b0f1dfefbdc85e98` | 108/108 |
| `b2_odd_geometry.py` | `bed1a5b951b4477d7cb272cd74e955bc0beed19a1ed77d17ca15778a2fa7e70b` | `927f66ef9efc7e499b8b2a517fa53764006593fb2f9bddf23fe1dee566b7e06f` | 44/44 |
| `b3_transfer_algebra.py` | `247cbac210b2c783118081e252f849bd40fa72be9cddc8d9322396e9d3c8530c` | `424c0ac999ddd27a8ef07661078bb76928c69afda8889fe2594097b23efb7d1b` | 19/19 |
| `b4_divergence_margin.py` | `b29dbff8a230a76a7b42b31d4fe8aa7a1167d6fff75ef0f4a3b701afb43ac10f` | `263e9d8229faadb35810811ff42ceb77e0e25600fdf8e232ae714f56b0defc90` | 16/16 |
| `b5_endpoint_separation.py` | `654ad322c735e33a085b9df63b0e9522591f3e6d53aa0e35c28c0d6d7e355e8c` | `3a23a7e23b2e0993c035c6a6d5db4c17c7365a0c3c334f583b4b9b9cc5cd9452` | 8/8 |
| `b6_harmonic_pole.py` | `9042f7fc39d39990d7fe2b6a038bfa0bbcd6fdbd2b9e70f2b658afea114ab4ae` | `59ccf2f27f39acf2b46b37b8832c09edf332770d51a364e65151cdc8d19e94de` | 10/10 |
| `b7_finite_lines.py` | `6be1066b51fa42735661276a7a2673220f7641be91b73e648c09678fb172e300` | `edfed8a3e40067175a70fdf9156dd25b19a08eb5a2b9cbb1659a4aa6f9ab42da` | 8/8 |
| `b8_pinned_star.py` | `60ec0b619ade6bb3a3f0ae55256003b125d7e02543e6556e2a79417d36cf49a3` | `2a10fe78100a89cb030a86342c3af7ece2e797abd2a8027daffaf9a6bc3beb0c` | 48/48 |

Each script can be re-run from `audit_b/scripts/` with the thread variables set to 1 and `python3 -I -B <script>`. b4 takes about 3 minutes; the others take under 20 seconds.
