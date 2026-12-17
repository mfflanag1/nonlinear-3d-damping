# Blind hostile audit: lift_revision (single-orbit seal) and return_cost core

16–17 December 2026 (UTC) · Independent auditor: Claude Opus 5.5 (Claude Code session) · Read-only audit

**Scope, as fixed by the audit prompt**

- *Part I.* `recurrence/lift_revision/` sealing `recurrence/single_orbit/`:
  - `folds/main.tex`: §11 lift paragraph and Theorem 11; §13 Theorem 14 and Corollary 15.
  - `folds/from-audit.diff`.
  - `visits/main.tex`, to check it is unchanged.
- *Part II.* `recurrence/return_cost/`:
  - `drift/main.tex`: Theorems 1, 5, 7 and 8, and Corollary 9.
  - `normal/main.tex`: Theorems 1, 9 and 11.
  - `scattering/main.tex`: Theorems 1, 2, 6, 7, 8 and 9. Theorem 7 is included because the prompt's "Thm 8" item names its ε^{4/3} count.
- *Not audited, as instructed:* `return_cost/paper/`, `resonance/` and `dilation/`.

**Isolation**

- No existing file was modified. This report and `scratch/` are the only things written.
- No git operation was run except `git status`. No registry was touched. No network access was used.
- The two external theorems were checked against memory only, not fetched:
  - LMR, arXiv:1007.4095 (generalized Antonov inequality / orbital stability);
  - OSTTW, arXiv:0910.1555 (variation-norm Carleson).
- Theorem numbers below follow the shared LaTeX counter, confirmed by listing every theorem-type environment.

---

## 1. Executive summary

### Part I verdict: **SEAL PASS** for GitHub release #14 (`single_orbit/` + `lift_revision/`)

The revision repairs the false exactness assertion found by the 16 December single-orbit audit, and it does so correctly.

**What I checked**

- The endpoint lift D (folds l. 1780–1799) is a function of the two endpoint angles only. It cannot jump when an intermediate trajectory passes through the circular point.
- The identity dĈ = σ(i_T − J)dθ_T is correct, including the tilt sign S′ = σ(j₀ − J) and both signs of twist.
- The lattice/open–closed argument (l. 1801–1845) is sound. Points checked:
  - tied minimizers;
  - simultaneous full turns;
  - compactness for the fixed finite partition;
  - closedness of 𝒰_* under a strict margin.
- The O(ε^{4/3}) same-angle bound (l. 1847–1876) uses only sup|h_T| = O(ε^{2/3}). It does not depend on the derivative of the shift, so it survives arbitrarily rapid terminal shifts near the turns.
- Theorem 14 (l. 2238–2389) correctly treats:
  - (a) a boundary crossing;
  - (b) d ≠ 1, using ∮_Γβ = 2πJ(1 − d);
  - (c) d = 1, by contradiction with the a₂ prefix saving;
  - (d) the winding bound, now via the *subtracted, null-homologous* cycle (the old m1 item is fixed).
- Corollary 15 is unchanged and inherits Theorem 14.

**Independent checks**

- Applying `from-audit.diff` to the archived `single_orbit/folds/main.tex` reproduces the revised file byte-for-byte.
- All 15 statements are textually unchanged, and `visits/main.tex` is identical (T8).
- Three independent numerical falsification tests (T1–T3) confirm every mechanism, and their negative controls fail in the predicted ways.

**Residual caveats.** None is a gap.

- Wording item m-I-1: α-smallness is not what supplies the strict margin.
- Remark m-I-2: the d ≠ 1 branch is partly vacuous.
- Scope: unchanged §§3 and 8 and Visits Theorem 1 were taken as previously audited.

### Part II verdicts (return_cost core)

| Paper | Theorem | Verdict |
|---|---|---|
| drift | Thm 1 (integrable measurement ⇒ convergence) | **holds** |
| drift | Thm 5 (power p > 1 − α/(18−6α)) | **holds** |
| drift | Thm 7 (α = 1, p > 6/7) | **holds** |
| drift | Thm 8 (quiet-sequence dichotomy) | **holds** |
| drift | Cor 9 (field distance ≤ C·W₁ of action laws) | **holds** (one implicit smallness step; see m-II-4) |
| normal | Thm 1 (population readings, ε^{24/13}/ε^{16/9}) | **holds** |
| normal | Thm 9 (instantaneous filtered prediction) | **holds** |
| normal | Thm 11 (slow-field energy through ε^{−1−ν}) | **holds**, conditional on LMR odd-part coercivity (cited); its centre comes from scattering §8 (audited) |
| scattering | Thm 1 (sup A_N < ∞) | **holds** |
| scattering | Thm 2 (Σ A_N < ∞ ⇒ scattering) | **holds** (does not use OSTTW) |
| scattering | Thm 6 (Σ N^{1/3}D^{4/3} < ∞) | **holds** |
| scattering | Thm 7 (excursion count (ε/d)^{4/3}) | **holds**, conditional on LMR and the local companion *Secular evolution of orbital planes* (not audited) |
| scattering | Thm 8 (energy 2-variation ≤ C\|I\|ε²) | **holds**, conditional on the §8 LMR stability input |
| scattering | Thm 9 (variation-norm maximal estimate) | **holds**, conditional on OSTTW Thm 1.2 |

The published LMR generalized Antonov inequality (cited as Prop 3.6) underlies more than the rows marked above:

- every drift theorem, through the bound ∫p_*\|V − P_EV\|² ≤ (1 − γ)‖V′‖² at drift l. 189–196 and the positive form of §3;
- normal §5 and Thm 11;
- scattering §8.

"Holds" means: correct given the cited published theorems.

**Overall findings**

- No fatal or substantive gap was found, and no repairable gap either.
- Every exponent ledger was replayed exactly in rational arithmetic (T4), and every feasibility window claimed was located exactly by direct search.
- The geometric and orbit inputs were checked numerically in an independent model star (T5–T7).
- The findings are minor slips and conservative constants (§4).

---

## 2. Theorem-by-theorem tables

### 2.1 Part I: `lift_revision/folds/main.tex` (sha256 3e123687…)

| Item | Claim | What was attacked | Result |
|---|---|---|---|
| §11 lift paragraph, l. 1762–1799 | Ĉ = S + σ[∫(wṙ − 𝓗) + B(z₀) − B(z_T) − JD] satisfies dĈ = σ(i_T − J)dθ_T, so Ĉ − Π ≡ κ₀ on the terminal circle. D is a real lift of the endpoint difference θ_T − θ₀ (degree 0). | (i) Jump of D at a circular-point crossing. (ii) Separating endpoint winding from time winding. (iii) Sign of S′ = σ(j₀ − J). (iv) Negative twist and σ = −1. | **Holds.** D is defined from endpoints only. Its two ends agree because the degrees are equal; T1 gives D(2π) − D(0) = 3e−16. Hamilton's equations give the variation w_Tdr_T − w₀dr₀. With dB = wdr − idθ and S′ = σ(j₀ − J), the launch terms cancel exactly. T1 holds Ĉ − Π constant to 1e−5 in all three sign cases, while trajectories pass within 9e−4 of the circular point. Wrong-sign S fails (NC1). |
| l. 1801–1817 | κ = 𝒞 − Π = κ₀ − σJ(Δθ − D) ∈ κ₀ + 2πJℤ; locally constant on the staying set 𝒰. | Does the time lift really differ from D by whole turns, and only on 𝒰? | **Holds.** The B boundary terms telescope, so 𝒞 − Ĉ = −σJ(Δθ − D). In T1, κ takes integer lattice values to 1e−6 and jumps by exactly 2πJ precisely at the launches whose paths graze the circular point (NC3: time lift spread 2π). |
| l. 1819–1835 | All minimizers share one κ_*. | Tied minimizers at a switch; simultaneous full turns; compactness. | **Holds.** Minimizers at one angle have equal real cost, because a common 2π shift of all nodes leaves every step cost and −σJΔθ unchanged. Their κ then differ by ≤ b < πJ, less than half the lattice spacing. The sequence argument needs only coercivity of the extended steps for the *fixed* partition, which comes from the quadratic behaviour at infinity. |
| l. 1837–1845 | 𝒰_* is open and closed, hence the whole launch circle. | Disconnected staying sets; order of threshold choices. | **Holds.** Openness comes from local constancy. Closedness needs only that limits of 𝒰_* paths stay in the tube, which the strict margin gives, since excess ≤ b gives closeness to J by the block estimates. No property of other components is used. |
| Thm 11, l. 1847–1876 | On the shifted oval, the same-angle Π difference is O(ε^{4/3}), so b = Cε^{4/3} < πJ. | A rapidly varying terminal shift h_T near a turn; whether O(ε^{4/3}) pins one lattice value. | **Holds.** The primitive is ∫^r h − ∫_vert η_J. The vertical term is O(‖h‖²_∞), because −(i − J)θ_w vanishes on the unshifted oval. At equal final angles the *unshifted* angles differ by O(‖h‖_∞·sup\|θ_w\|), independent of h′, so the radii differ by O(‖h‖_∞) and the first terms by O(‖h‖²_∞). T2 holds A·k = 8.5 fixed over about 250 folds: Π-difference/A² = 0.24, fitted exponent 2.002. Controls: a branch-dependent shift makes Π multivalued at O(A) (NC1); a slow shift has O(A) *global* oscillation (NC2), confirming that only the same-angle statement is true and needed. Since 2πJ ≫ Cε^{4/3}, one lattice value is pinned. |
| Thm 14 (a), l. 2253–2262 | A boundary crossing gives (arc) directly. | — | **Holds.** The crossing traverses a fixed action interval separated from the launch graph, and chart derivatives are bounded. |
| Thm 14 (b), l. 2264–2277 | ∮_Γβ = 2πJ(1 − d); d ≠ 1 gives \|∮β\| ≥ 2πJ. | The degree identity; possible vacuity. | **Holds.** ∮wdr = 2πJ by area preservation, wdr − idθ is exact on the chart, and ∮j₀dθ = 2πJd. T3(a) gives d = 1 → 0 and d = 0 → 2πJ exactly; scaling by 1.15 (not area-preserving) fails. See m-I-2 on vacuity. |
| Thm 14 (c), l. 2279–2315 | d = 1: some staying-start–minimizer subarc has \|∫β\| > α. | Choice of α < min(a₂, π inf J); "along either arc"; strict margin; order of choices. | **Holds.** Π(x) − Π(m) = σ∫β along either arc, since ∮β = 0 when d = 1 and the periodic primitive of (j₀ − J)dθ cancels at equal angles. §11 applies with b = α < πJ. Block replacement saves ≤ α, so \|v̄ − u(J)\| ≤ C(√μ + √(α/L) + 1/L) with L ≍ μ^{−1/2}. The strict margin closes 𝒰_*. The excluded start then has excess ≤ α < a₂, yet replacing its prefix saves ≥ a₂: a contradiction. Ordering note: m-I-1. |
| Thm 14 (d), l. 2328–2389 | \|∫β\| ≤ ∫_strip \|n − n₀1_O\| ≤ C(1+T)·Cη ⇒ η ≥ c/(1+T). | m1: is the cycle exact or only closed? Sign of the ray-crossing count. | **Holds; m1 fixed.** wdr − (i − j₀)dθ is closed, not exact, on the strip, with period 2πJ. It integrates to zero on c − n₀O, which is null-homologous because its winding about the hole is zero. T3(b), on five curves (backtracking, a 2-turn self-crossing curve, reversed, contractible, arc + action segment): ∮β = −∫(n − n₀1_O) to grid accuracy. Without the hole removal the identity fails by \|n₀\|·2πJ, and ∮η = 2πJ·(−n₀) on c itself while about 1e−7 on c − n₀O. |
| Cor 15, l. 2392 ff. | ‖F(t) − F_*‖² − ‖F(0) − F_*‖² ≥ c_α e^{−α\|t\|}. | — | **Holds given Thm 14.** The text is unchanged (T8). It uses only (product) of Thm 14 and the fixed compact ℓ-band variational estimate. |

### 2.2 Part II: `return_cost/drift/main.tex` (sha256 0ea0a6f5…)

| Thm | Claim | Steps verified | Independent test | Verdict |
|---|---|---|---|---|
| **1** (main, l. 93) | ∫₁^∞‖QF‖_X < ∞ ⇒ F → F_∞ uniformly and in X; particle energies converge a.e.; stationary law by orbit/rotation averaging. | §4 (l. 397–509), point by point: (i) the H bound via (1 − χ̂(λ/h))/(1 − ρ̂(λ)) = 1 + Schwartz; (ii) (small) for A″; (iii) (freeze), where an even ζ kills the first Taylor term; (iv) Duhamel against −ψ′, whose free term vanishes because ∫e^{inΩs}(−ψ′) = inΩψ̂(nΩ) = 0 under spherical force with supp ψ̂ below Ω₁; (v) the uA′ replacement ledger. §2 frozen wells and lower mass bound via low-ℓ transits; §5 selected equilibrium. | T7(e): free term ≤ 4e−6 (numerical floor) versus 0.735 when supp ψ̂ exceeds Ω. Even ζ residual/k² → sin(1)/4; shifted ζ leaves O(k). | **holds** |
| **5** (slowrate, l. 603) | RMS ≤ CN^{−p}, p > 1 − α/(18 − 6α), under (disp) ⇒ convergence and a unique limit field. | β = 2α/(3 − 2α), γ₀ = β/4, and α/2 − β(1 − α)/2 = γ₀. Summation (l. 886–910): C[√ND((√uD)^{1/3} + u^{−γ₀}√log) + u^{3+β}D²]. The window (1 − p)/γ₀ < σ < (2p − 1)/(3 + β) is nonempty iff p > 1 − α/(18 − 6α), giving 11/12 at α = 1. | T4: symbolic identity, and direct feasibility search over (p, σ) at α = 1/4, 1/2, 3/4, 1, which finds exactly 65/66, 29/30, 17/18, 11/12. | **holds** |
| **7** (six, l. 1046) | α = 1 and p > 6/7 suffice. | (better) = C(D_J + u^{5/2}D_J² + δ^{5/3}) with δ = √u D_J. Freezing after integration gives e = Cδ^{2/3} and \|V(r′) − V(r)\|² ≤ e∫\|b\|². The output bound with κ = 1/u gives 2u^{5/2}D_J. Summation (l. 1231–1240): C(√(N/u)D + u^{5/2}D² + √ND(√uD)^{2/3}). | T4: the three constraints σ > 2(1 − p), σ < (4p − 2)/5, σ < 5p − 4 all meet at p = 6/7 (2/7 = 2/7 = 2/7). The window is empty at 5/6 and at 6/7, nonempty at 6/7 + 1e−6. NC: with the Thm-5 freezing power 1/3 the threshold moves to 9/10. | **holds** |
| **8** (binary, l. 1261) | A quiet sequence forces F(s_i) → F₀ along any s_i with the same action-law limit; dichotomy. | Field sign +½‖F‖²; (strict) ≥ cd² − Cd^{11/5} from ∫₀¹[τd² − ((1 − γ/4)τd + Cd^{6/5})d]dτ. Hole: d² ≥ cr⁵ ⇒ R = C_*d^{2/5}. Retained orbits have r₊ > 2R; discarded labels {I + √ℓ ≤ 2HR²} have r₊, \|v\| ≤ C_H R and volume O(R⁶), costing R³ = C_*³d^{6/5}. Second weight C R^{−2} on volume R⁶ costs R². Fixed-action ∂_τE = Π_W V. | T4 exact; T5(c): ∂_τE at fixed (I, L) equals the orbit time-average to 1e−11 (NCs: the unweighted radial average is off by 8–19%, the fixed-pericentre derivative by 50–175%). T6(a): hollowed Plummer d²/r⁵ = 15.08, slope 4.9994 (NC density-L² slope 3). T6(b): volume of {I + L ≤ s} ∝ s^{3.001}, matching (2π)³s³/3, with max r₊/√s ≤ 2.01 (NC I + ℓ: slope 2, radii ∼ s^{1/4}). | **holds** |
| **Cor 9** (wasser, l. 1433) | ‖F(t) − F₀‖² ≤ C W₁(ν_t, ν_lim) in (I, √ℓ). | ∂E/∂I = 2π/P is bounded by the period lower bound. ∂E/∂j = Ψ/P ≤ √C by Sturm comparison on x″ + k(s)x = 0 with 0 ≤ k = M/r³ ≤ C. The joining path stays in the negative-energy range. The d^{11/5} term is absorbed (see m-II-4). | T5(d): over a 3600-orbit Plummer grid, max Ω₂ = 0.999999 ≤ √sup(M/r³) = 1, while Ω₁ reaches 2.0, so the bound is specific to the angular frequency. | **holds** |

### 2.3 Part II: `return_cost/normal/main.tex` (sha256 e59798be…)

| Thm | Claim | Steps verified | Independent test | Verdict |
|---|---|---|---|---|
| **1** (actions, l. 138) | \|∫ψ(f^c(b) − f^c(a))\| ≤ C min{ε^{24/13} + \|I\|ε^{27/13}, ε^{16/9} + \|I\|ε^{19/9}}. | (eq) in the regular chart; the inversion cancellation of the c′ term; Lemma 3 (local); (smoothed) r ≤ λM + εM²λ^{−2}; the 𝒩′ identity and skewness of the quadratic correction; (rawbound) with d = M^{−2}, λ = M^{−4−ι}. Second bound: L^{3/2}→L² interpolation with weight 1/3 on L¹ gives λ^{−4/3}M^{2/3}; with M = ε^{−1/9} every cost is O(ε^{1/9}). Lemma 4: j² = abB[0,a,b], Jacobian (b − a)∂_aB∂_bB, B‴ < 0, (subl). Lemma 5: M = T₀^{α/10}. | T4: every rawbound term at ι = 0, 1 gives ε^{24/13}, ε^{27/13} (and, for Thm 2 *plane*, ε^{29/16} = ε·ε^{13/16} with σ = 1/16); improvement costs [1/9, 1/9, 1/3] give ε^{16/9}, ε^{19/9}; horizon ε^{−10/9}. T5(a): B″ = M/(2r³) + 2πρ symbolically for every spherical potential; max B‴ = −4.4e−5 < 0 on (0, 50] for Plummer. T5(b): divided-difference T and Ψ to 2e−10 (NC: dropping the 1/s weight, error 5.75). | **holds** |
| **9** (instant, l. 1065) | Filtered predictions O(ε), O(ε^{2/3}) in the stated norms; o(ε) prediction from launch data for t = o(ε^{−10/9}). | Πz = 0, so neither the recalled [energytime, Lemma 11] argument nor (invariant) (l. 858) is needed; ΠR derivative bounds; the W_d − W(ℛq) = o(1) step. §5 coercivity ‖(1 − Π)W‖ ≤ ‖(1 − P_E)W‖ with odd translation modes. Lemma 4 geometry: Φ^{2T} is a rotation by 2(Ψ − π) about L, and (Ψ − π)/L stays bounded through radial orbits for a regular centre, so the rotation is smooth at j = 0. | T5(e): Φ^{2T} = R_{2(Ψ−π)} to 2e−13 (NC rotation by Ψ − π: 0.24). G₁ = (Ψ − π)/L = 1.30195 constant down to L = 8e−7 (NC cusp U = √r: (Ψ − π)/√L → 1.1, so (Ψ − π)/L is unbounded and the regular-centre hypothesis is essential). T5(f): ‖DΦ^t‖ ≤ (1 + t) uniformly as L → 0. T7(d): bracket. | **holds** |
| **11** (all, l. 1220) | \|𝒜(q(b)) − 𝒜(q(a))\| ≤ Cε^c for \|b − a\| ≤ ε^{−1−ν}; ‖V_J − W(q(t))‖ ≤ Cε^{α/400} on J of length ε^{−1/8}; o(ε) prediction of the full recentred mean. | (block) with δ = ε^{1/50}, T₀ = ε^{−1/40}: exponents 1/40, 1/150, α/400 (m-II-1, m-II-2: two conservative constants). §7 𝒥-identities with D𝒥 = Q, (carry), rough-test exponents. §10: strip cost (M²d^α)^{1/6} = M^{−1} at D₁ = 8/α; kernel εM^{3D₁+11}; endpoint εM^{1+D₁} with exponent > 1/2. Order of choices x_* → m → ζ → x → ν is non-circular. (logbr) via Jensen and the j-log, then Hölder 2,4,4; (changeZ) 5ζ/8 ≥ ζ/4; ν < 1/9. (full) uses LMR odd-part coercivity and centring tests. [a,b]_j = j^{−1}e·(∇_e a × ∇_e b) with {L_x, L_y} = L_z. | T4 exact §10 ledger at α = 1/6, 1/2, 1, plus 20 000 random admissible (α, ζ, m, x, ν) with zero violations. NCs: ν = ζ kills decay; mx = ζ/2 makes ζ/16 − mx/4 < 0. T7(d): {L_x, L_y} = L_z, {E, L_k} = 0, and both reductions of the bracket to 1e−10 (NC: the reversed convention flips the sign). | **holds** (conditional on LMR, cited) |

### 2.4 Part II: `return_cost/scattering/main.tex` (sha256 bda1d4c4…)

| Thm | Claim | Steps verified | Independent test | Verdict |
|---|---|---|---|---|
| **1** (critical, l. 109) | sup A_N < ∞ ⇒ eventually regular orbits, a bounded stationary law H, and ∫_N^{2N}\|∫a(f − H)\|² ≤ C_a. | §2: phase volume j dr dw dj × frame; energy expansion α/(2ω²)(3(2I + j)² − j²), Hessian determinant −48(α/2ω²)², α < 0. §3: no turn boundary term (φ = nπ at turns); the phase is independent of n. §4: the sampling inequality, Jacobian C/K, strip kernel and per-piece C/K, the h^σ thin-strip bound, T and Ψ analytic. Lemma 4 (nonlin, p = 10/9): 1/p = 1/2 + α/p, level sums, self-improvement B₁ ≤ C(1 + B₁^α). Lemma 5 (hilbert). | T4: A_N bounded ⟺ RMS exponent 3/2; level-sum identity; short-level exponent −5/36; terminal u^{1/2+2β}; 7/16 and 7/12 interpolations; D^{5/6} exterior; Lemma free strip cost sup K·cost = 3.0 over a dyadic grid K ≤ 2³⁹, δ ≥ h ≥ 2⁻⁵⁹. | **holds** |
| **2** (summable, l. 125) | Σ A_N < ∞ ⇒ Z_+ with \|Z_t − Φ^tZ_+\| → 0; weak convergence. | Proof l. 858 ff.: ∫_N^{2N}‖P(Z_t) − P_∞‖_{L^p} ≤ CN Σ_{M≥N} D_M, summed by Σ_{N≤M} N ≤ 2M; angle errors by Σ√N D_N < ∞; chart-overlap consistency. §9 says explicitly that no earlier section uses OSTTW. | T4 (adapt) counts. | **holds** |
| **6** (slowthm, l. 923) | Σ N^{1/3}D^{4/3} < ∞ (RMS O(N^{−3/4−η})) ⇒ P(Z_t) converges; (LT), (et) converge. | (weaker) ⟺ exponent 3/4; (adapt) partition counts #J ≲ (ND)^{2/3} and ΣD_J ≲ N^{1/3}D^{4/3}; the §7 terminal exponent −1/9; equatorial coefficients (below). | T4: exact threshold 3/4; (adapt) ratios bounded, 2.0–2.3 and 3.8–4.3 over N = 10²…10⁸. | **holds** |
| **7** (excursions, l. 1162) | ∫N_d(h; I)f(0) ≤ C\|I\|(ε/d)^{4/3}; (tag) ≤ C_A(1 + \|I\|ε^{2/3}); \|c′\| ≤ Cε². | §8: 𝒟 decomposition, 𝒟^{5/6} exterior bound, energy-Casimir identity 2𝒟 − ‖∇U‖² = const, contradiction argument, \|c′\| = O(ε²) from tail mass and kinetic energy outside the ball. (localend) ≤ Cε√u for 1 ≤ u ≤ ε^{−2/3}. Balance at v = (d/ε)^{2/3}. In (tag), ε⁴u⁵ = ε^{2/3} at u = ε^{−2/3}, which the paper states as O(1) (true and conservative). | T4: count balance (ε/d)^{4/3}, both terms equal. | **holds** (conditional on LMR and the *secular* companion, l. 1198) |
| **8** (energyonly, l. 1294) | ∫sup_𝒫 Σ\|y_t − y_s\|² f(0) ≤ C_b\|I\|ε²; a count of (ε/d)² per disjoint change. | Proof following the statement: ∫\|s₀ − G\| ≥ c s₀d² for every subinterval of length d; Ė formula; Cauchy–Schwarz; Chebyshev for the count. | — (by hand only) | **holds** (conditional on the §8 LMR stability input) |
| **9** (maxthm, l. 1453) | ‖𝒱^r_{t∈I}(P(Z_t) − P(Z_a))‖_{L^{10/9}} ≤ C_r D_I for r > 2; then t\|P(Z_t) − P_∞\| → 0 and Φ^{−t}Z_t → Z_+ a.s. | Entropy/variation lemma exponent β = (1/2 − 1/r₁)/(1/2 − 1/r₂); OSTTW at p = 2, r > 2; Minkowski for r₁ ≥ 2; synthesis B_∞ ≤ CK; β₀ < 1/2 − α = 1/18. (circle) via the Haar average ‖c_ℓ‖²\|Y_ℓ^ν(π/2,0)\|²/(2ℓ + 1). Consequence: Σ_{M≥N} M·V_M is an a.s.-finite tail, so t\|P − P_∞\| ≤ Σ_{M≥N} M V_M → 0. | T7(a): the equatorial binomial formula to 2e−15 for all ℓ ≤ 80; bounded (≤ 0.117) for \|ν\| ≤ ℓ/2 (NC: \|ν\| = ℓ grows like √ℓ, 0.81 at ℓ = 80). T7(b): Haar Monte Carlo matches the formula to 0.7%, with odd ℓ + ν exactly zero. T7(c): sup (L₀/K)Σ_{\|ν\|≤2K} = 0.253. | **holds** (conditional on OSTTW Thm 1.2) |

---

## 3. Independent computational checks and negative controls

**Environment and conventions**

- Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3, SymPy 1.14.0.
- Every run used `env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 python3 -B -I`.
- Scripts and outputs are in `scratch/`; the outputs below are copied verbatim from `scratch/tN_output.txt`.
- No script reads from or writes to `lift_revision/` or `return_cost/`. T8 reads `single_orbit/` and `lift_revision/` and writes only into `scratch/`.

**Model choices, stated honestly**

- The orbit tests use the Plummer sphere. It has a regular centre, analytic B, B‴ < 0 and bounded density, which is the class of geometric hypotheses the papers use for orbit identities.
- Plummer is the k = 7/2 polytrope, the *excluded endpoint*, and it is not compact. It is used only for identities that hold in every regular-centred spherical well.
- T1 and T3 use an exact area-preserving twist-map model in which the circular point is reachable. Neither is a Vlasov–Poisson simulation.

**Bugs found in my own scripts during the audit.** All were mine, not the papers'; each was fixed and re-run before the outputs below were taken.

- T1: the first design never crossed the circular point; it was replaced by a translate/twist/translate-back protocol.
- T2: cancellation near the turns was fixed by a turn-anchored s² substitution; the fold count was decaying, fixed by holding A·k constant; a zero-mean control profile was replaced by a half-sine.
- T4: I mis-encoded the §10 kernel exponent as 3D₁+12. The paper's 3D₁+11 is right.
- T5: the second divided difference needed a Hermite–Genocchi simplex rule, and the Duffy weight was off by a factor of 2.
- T6: the two turning-point bisections were swapped.

**What each test checks**

- **T1** (`t1_endpoint_lift.py`): endpoint lift through the circular point, Thm 11 lift paragraph. NC1 uses the wrong-sign S, NC2 drops B, and NC3 uses the time lift.
- **T2** (`t2_shifted_oval.py`): shifted-oval primitive and the same-angle O(‖h‖²) bound under rapid shifts near the turn (A·k fixed).
- **T3** (`t3_winding.py`): degree identity ∮β = 2πJ(1 − d) and the winding identity with the subtracted null-homologous cycle.
- **T4** (`t4_ledgers.py`): exact rational and symbolic replay of every exponent ledger, with direct window searches and negative controls.
- **T5** (`t5_plummer_orbits.py`): orbit identities, namely B″ and B‴, divided-difference T and Ψ, fixed-action ∂_τE, Cor 9 Sturm bound, two-period rotation and (Ψ − π)/L, and ‖DΦ^t‖.
- **T6** (`t6_hole_volume.py`): drift Thm 8 scalings, namely d² ∝ r⁵ for a hollow and the R⁶ discard volume.
- **T7** (`t7_harmonics_bracket.py`): equatorial harmonics and (circle), the Lie–Poisson bracket reduction, and the drift measurement and freeze Fourier facts.
- **T8** (shell; `t8_output.txt`): the diff reproduces the revised source.

### T1 — endpoint lift through the circular point (folds §11 lift paragraph)

`scratch/t1_output.txt`:

```text
translation c = [2.0, 0.6], launch a = 0.2, J = 1.0
--- twist g=+0.020, sigma=+1 ---
Gamma: degree=1.000000; i_T in [0.4957,2.7510]; D(2pi)-D(0) over one launch turn = +3.33e-16
closest approach of any path to circular point: 9.166e-04
loop integral of sigma(i-J)dth over Gamma (must be ~0): +8.061e-06
(A) C_hat - Pi: spread = 8.951e-06  [2 pi J = 6.2832]
(C) endpoint lift D: max |neighbour difference| = 4.199e-03
    time lift Delta theta: 2 jumps, sizes/(2pi) = [-0.999997, 0.999961]
(B) (kappa - kappa0)/(2 pi J): integer values [-1, 0]; max distance to an integer = 9.388e-07
    kappa jumps between launches [861, 907]; closest approach there [0.00156, 0.000917]; median elsewhere 1.20e+00
NC1 wrong-sign S : spread of C_hat - Pi = 8.000e-01  (expected O(a) failure)
NC2 dropping B   : spread of C_hat - Pi = 1.643e+00  (expected failure)
NC3 time lift    : spread of C - Pi     = 6.283e+00  (expected 2 pi J multiples)
--- twist g=-0.020, sigma=-1 ---
Gamma: degree=1.000000; i_T in [0.5098,2.8081]; D(2pi)-D(0) over one launch turn = -2.22e-16
closest approach of any path to circular point: 9.166e-04
loop integral of sigma(i-J)dth over Gamma (must be ~0): -9.510e-06
(A) C_hat - Pi: spread = 1.024e-05  [2 pi J = 6.2832]
(C) endpoint lift D: max |neighbour difference| = 4.736e-03
    time lift Delta theta: 2 jumps, sizes/(2pi) = [0.999943, -1.000007]
(B) (kappa - kappa0)/(2 pi J): integer values [1, 2]; max distance to an integer = 1.211e-06
    kappa jumps between launches [907, 958]; closest approach there [0.000917, 0.00179]; median elsewhere 1.24e+00
NC1 wrong-sign S : spread of C_hat - Pi = 8.000e-01  (expected O(a) failure)
NC2 dropping B   : spread of C_hat - Pi = 1.779e+00  (expected failure)
NC3 time lift    : spread of C - Pi     = 6.283e+00  (expected 2 pi J multiples)
--- twist g=+0.020, sigma=-1 ---
Gamma: degree=1.000000; i_T in [0.4957,2.7510]; D(2pi)-D(0) over one launch turn = +3.33e-16
closest approach of any path to circular point: 9.166e-04
loop integral of sigma(i-J)dth over Gamma (must be ~0): -8.061e-06
(A) C_hat - Pi: spread = 8.951e-06  [2 pi J = 6.2832]
(C) endpoint lift D: max |neighbour difference| = 4.199e-03
    time lift Delta theta: 2 jumps, sizes/(2pi) = [-0.999997, 0.999961]
(B) (kappa - kappa0)/(2 pi J): integer values [0, 1]; max distance to an integer = 9.388e-07
    kappa jumps between launches [861, 907]; closest approach there [0.00156, 0.000917]; median elsewhere 1.20e+00
NC1 wrong-sign S : spread of C_hat - Pi = 8.000e-01  (expected O(a) failure)
NC2 dropping B   : spread of C_hat - Pi = 1.643e+00  (expected failure)
NC3 time lift    : spread of C - Pi     = 6.283e+00  (expected 2 pi J multiples)
```

### T2 — shifted-oval primitive under rapid terminal shifts (folds Thm 11)

`scratch/t2_output.txt`:

```text
Plummer L=0.5: oval E_J=-0.529239, J=0.060000, turns r-=0.62695, r+=1.33579; max|i-J| on sampled oval = 6.94e-18

(3) rapid shift near the outer turn, slope amplitude A*k = 8.5 held fixed (k = 8.5/A):
   A        k      ||h||   folds(targets)  maxSameAnglePi  /A^2      maxSameAngleUnshifted/A
  0.0200     425.0  1.99e-02     249        9.819e-05     0.2455      8.979   [deg=1.000, loop=+1.8e-10]
  0.0100     850.0  9.98e-03     251        2.399e-05     0.2399     10.076   [deg=1.000, loop=+1.8e-10]
  0.0050    1700.0  5.00e-03     252        5.993e-06     0.2397     10.049   [deg=1.000, loop=+1.8e-10]
  0.0025    3400.0  2.50e-03     260        1.505e-06     0.2409     10.059   [deg=1.000, loop=+1.8e-10]
  0.0013    6800.0  1.25e-03     246        3.808e-07     0.2437     10.085   [deg=1.000, loop=+1.8e-10]
   fitted exponent of same-angle Pi difference in ||h||: 2.002  (claim: 2)

(1)-(2) formula check, A=0.01, fast shift: Pi_direct vs int^r h - vertical term
   max |Pi_direct - formula| (up to constant) = 7.80e-10; max |vertical term| = 1.59e-05 (A^2 = 1.0e-04)

NC1 branch-dependent shift (upper branch only, half-sine bump vanishing at the turns):
   A=0.02    loop integral of (i-J)dtheta = +9.025e-03  ratio/A = +0.451  [Pi multivalued: O(A)]
   A=0.01    loop integral of (i-J)dtheta = +4.513e-03  ratio/A = +0.451  [Pi multivalued: O(A)]
   A=0.005   loop integral of (i-J)dtheta = +2.256e-03  ratio/A = +0.451  [Pi multivalued: O(A)]
NC2 slow r-only shift: oscillation of Pi over the whole of Gamma vs same-angle difference
   A=0.02    osc(Pi)=4.513e-03 osc/A=0.226;  loop=+5.5e-12 (area preserved)
   A=0.01    osc(Pi)=2.256e-03 osc/A=0.226;  loop=+1.4e-12 (area preserved)
   A=0.005   osc(Pi)=1.128e-03 osc/A=0.226;  loop=+3.4e-13 (area preserved)
```

### T3 — degree and winding identities (folds Thm 14 (b)–(d))

`scratch/t3_output.txt`:

```text
launch oval: oint p dq (increasing th) = 6.283185  vs 2 pi J = 6.283185

(a) degree identity  oint_Gamma beta = 2 pi J (1 - d):
   exact shears, d=+1.000: oint beta = +0.000000  predicted +0.000000
   translation,  d=-0.000: oint beta = +6.283185  predicted +6.283185
   transl.+shear d=-0.000: oint beta = +6.283185  predicted +6.283185
   NC scaling x1.15 (not exact), d=+1.000: oint beta = +2.026327  vs 2piJ(1-d) = +0.000000  -> FAILS as expected

(b) winding identity on closed curves in the strip (grid h=0.0025):
   backtracking, 1 turn           n0=-1 (grid n at centre -1): oint beta = +0.00000; -int(n - n0 1_O) = +0.00028;  NC no hole removal: +6.28336
                                  oint_c eta = +6.28318 (= -n0 * 2 pi J = +6.28319); on c - n0' O: -3.40e-07
   backtracking, 2 turns          n0=-2 (grid n at centre -2): oint beta = +0.00000; -int(n - n0 1_O) = +0.00050;  NC no hole removal: +12.56665
                                  oint_c eta = +12.56637 (= -n0 * 2 pi J = +12.56637); on c - n0' O: -7.33e-07
   reversed, 1 turn               n0=+1 (grid n at centre +1): oint beta = +0.31416; -int(n - n0 1_O) = +0.31421;  NC no hole removal: -5.96886
                                  oint_c eta = -6.28319 (= -n0 * 2 pi J = -6.28319); on c - n0' O: +4.32e-08
   contractible loop              n0=+0 (grid n at centre +0): oint beta = +0.04456; -int(n - n0 1_O) = +0.04456;  NC no hole removal: +0.04456
                                  oint_c eta = -0.00000 (= -n0 * 2 pi J = +0.00000); on c - n0' O: -8.21e-11
   arc + closing action segment   n0=-1 (grid n at centre -1): oint beta = +0.11600; -int(n - n0 1_O) = +0.11581;  NC no hole removal: +6.39889
                                  oint_c eta = +6.28319 (= -n0 * 2 pi J = +6.28319); on c - n0' O: -7.15e-08
```

### T4 — exact exponent ledgers (drift, normal, scattering)

`scratch/t4_output.txt`:

```text
=== DRIFT ===
  [PASS] Thm5: alpha/2 - beta(1-alpha)/2 == gamma0 
  [PASS] Thm5: (1-p)/gamma0 < (2p-1)/(3+beta)  <=>  p > 1 - alpha/(18-6alpha) (threshold = (7*alpha - 18)/(6*(alpha - 3)))
  [PASS] Thm5 window search alpha=1/4 found p*=0.984848485, claimed 65/66 = 0.984848485
  [PASS] Thm5 window search alpha=1/2 found p*=0.966666667, claimed 29/30 = 0.966666667
  [PASS] Thm5 window search alpha=3/4 found p*=0.944444444, claimed 17/18 = 0.944444444
  [PASS] Thm5 window search alpha=1 found p*=0.916666667, claimed 11/12 = 0.916666667
  [PASS] Thm5 alpha=1 threshold is 11/12 
 Thm7 ledger: C( sqrt(N/u) D + u^(5/2) D^2 + sqrt(N) D (sqrt(u) D)^(2/3) ), D=N^(1/2-p), u=N^sigma
   exponents: [-p - sigma/2 + 1, -2*p + 5*sigma/2 + 1, -5*p/3 + sigma/3 + 4/3]
  [PASS] Thm7 exponents give sigma>2(1-p), sigma<(4p-2)/5, sigma<5p-4 
  [PASS] Thm7 window threshold is 6/7 (found 0.857142857143)
  [PASS] Thm7 window empty at p=5/6 and at p=6/7 
  [PASS] Thm7 window nonempty at p=6/7+1e-6 
  [PASS] Thm7 both upper bounds meet 2(1-p) exactly at 6/7 (2/7, 2/7, 2/7)
  [PASS] Thm7 output bound with kappa=1/u is 2 u^2 delta = 2 u^(5/2) D_J 
  [PASS] NC Thm7 with freezing (sqrt(u)D)^(1/3): threshold moves above 6/7 (threshold 0.900000 = 9/10)
 Thm8 ledger
  [PASS] R^3 = C*^3 d^(6/5) 
  [PASS] hole of radius r: d^2 >= c r^5 gives r <= C d^(2/5) (see T6 for the numerical scaling)
  [PASS] strict: int_0^1 [tau d^2 - ((1-g/4)tau d + d^(6/5)) d] = (g/8) d^2 - d^(11/5) 
  [PASS] second weight R^-2 times |set|^(2/3) with |set|=R^6 is R^2 

=== NORMAL ===
  [PASS] rawbound iota=0: endpoint eps*M^iota/d 
  [PASS] rawbound iota=0: commutator lam*M*corr 
  [PASS] rawbound iota=0: kernel eps*M^2*lam^-2*corr 
  [PASS] rawbound iota=0: strip sqrt(d) 
   iota=0: physical endpoint epsilon**(24/13), rate epsilon**(27/13) (balanced with epsilon**(27/13))
  [PASS] Thm1 first bound eps^(24/13) + |I| eps^(27/13) 
  [PASS] rawbound iota=1: endpoint eps*M^iota/d 
  [PASS] rawbound iota=1: commutator lam*M*corr 
  [PASS] rawbound iota=1: kernel eps*M^2*lam^-2*corr 
  [PASS] rawbound iota=1: strip sqrt(d) 
   iota=1: physical endpoint epsilon**(29/16), rate epsilon**(33/16) (balanced with epsilon**(33/16))
  [PASS] Thm2 eps^(13/16), sigma=1/16 (normalized) 
  [PASS] L^{3/2}->L^2 interpolation weight 1/3 on L^1 
  [PASS] interpolated norm (M^2 lam^-2)^(1/3) (lam^-1)^(2/3) = lam^(-4/3) M^(2/3) 
   improvement: cost exponents in eps: [1/9, 1/9, 1/3]
  [PASS] improvement costs O(eps^(1/9)) 
  [PASS] improvement endpoint eps^2 M^2 = eps^(16/9), rate eps^(19/9) 
  [PASS] horizon: eps^(19/9)|I| = o(eps) iff |I| = o(eps^(-10/9)) 
  [PASS] Lemma average: (M^2 T0^(-a/2))^(1/3) = T0^(-a/10) = 1/M 
  [PASS] block alpha=1/10: min(1/40, 1/150, alpha/400) = alpha/400 (eps^1/40 with delta^-5/2; eps^9/200 with the sufficient delta^-3/2)
  [PASS] block alpha=1/2: min(1/40, 1/150, alpha/400) = alpha/400 (eps^1/40 with delta^-5/2; eps^9/200 with the sufficient delta^-3/2)
  [PASS] block alpha=1: min(1/40, 1/150, alpha/400) = alpha/400 (eps^1/40 with delta^-5/2; eps^9/200 with the sufficient delta^-3/2)
  [PASS] exterior: ||u||_{6/5} <= ||u||_1^(2/3)||u||_2^(1/3) -> eps^(1/3) >= claimed eps^(1/6) 
 Section 10 / Thm 11 ledger
  [PASS] alpha=1/6: strip M^-1, comm*corr M^-2, kernel eps M^(3D1+11), endpoint > 1/2 (rate eps^3/158, M^-1=eps^1/158, endpoint eps^109/158, tau=1/2400)
  [PASS] alpha=1/2: strip M^-1, comm*corr M^-2, kernel eps M^(3D1+11), endpoint > 1/2 (rate eps^3/62, M^-1=eps^1/62, endpoint eps^45/62, tau=1/800)
  [PASS] alpha=1: strip M^-1, comm*corr M^-2, kernel eps M^(3D1+11), endpoint > 1/2 (rate eps^3/38, M^-1=eps^1/38, endpoint eps^29/38, tau=1/400)
  [PASS] Thm11: 20000 random admissible (alpha,zeta,m,x,nu): every final exponent > 0 (violations 0)
  [PASS] NC Thm11: nu = zeta makes the endpoint sum exponent zeta-nu = 0 (no decay) 
  [PASS] NC Thm11: m x = zeta/2 (violating m x < zeta/8) makes zeta/16 - m x/4 < 0 (-7813/500000000)

=== SCATTERING ===
  [PASS] p=10/9, alpha=4/9: 1/p = 1/2 + alpha/p 
  [PASS] sum_K K^(-1/2+alpha) converges (alpha<1/2) and 3 alpha > 1 
  [PASS] level sum identity u^a (v0/u)^((1-a)/2) D^(1+a) = D (v0 D)^a (u/v0)^((3a-1)/2) 
  [PASS] short levels: (1-3a)/2 + (1/2-a)/2 < 0 (= -5/36)
  [PASS] Sec.7 terminal at N^-1: (1-3a)/2 + 1/2 - a < 0 (= -1/9)
  [PASS] beta=2/3: 1/2 + 3beta/5 = 1/p 
  [PASS] terminal: int ||b||^(1-b)(u^(3/2)D)^b over length u = u^(1/2+2b) D 
  [PASS] terminal sums: sqrt(N) u^(2b) <= 1 at u=N^-1/2;  sqrt(N)(N^-1/4 N^-1)^(4/5) <= 1 
  [PASS] 7/16 interpolation of L^2 between L^(5/4) and L^(15/4) 
  [PASS] ||rho||_{6/5}^2 <= C K^(1/2): theta=7/12, 2(1-theta)(3/5) = 1/2 
  [PASS] exterior field O(D^(5/6)): 7/12 + (3/5)(5/12) = 5/6 
  [PASS] Thm1: A_N = N D bounded <=> RMS exponent >= 3/2 
  [PASS] Thm6 (weaker): N^(1/3) D^(4/3) summable <=> RMS exponent > 3/4 
  [PASS] (adapt): #J / (ND)^(2/3) and sum D_J /(N^(1/3) D^(4/3)) bounded (ratios [2.043, 2.084, 2.197, 2.27, 2.135, 2.081, 2.117] ; [3.769, 4.052, 4.237, 4.329, 4.287, 4.274, 4.302])
  [PASS] Thm7 count balance v=(d/eps)^(2/3): eps/(d sqrt v) = v eps^2/d^2 = (eps/d)^(4/3) 
  [PASS] Thm7 (tag) discarded: eps^4 u^5 at u=eps^(-2/3) is eps^(2/3) (paper: O(1)) 
  [PASS] Lemma free strip cost (1+1/(Kh)+delta/sqrt h) min(delta h, sqrt h/K) <= C/K (sup K*cost = 3.0000)

ALL LEDGER CHECKS PASS
```

### T5 — orbit identities in a regular-centred well (drift Thm 8 / Cor 9, normal Lemma 4, scattering §2)

`scratch/t5_output.txt`:

```text
(a) generic (Poisson U''+2U'/r=4 pi rho, U'=M/r^2, M'=4 pi r^2 rho): B''(s) - [M/(2r^3) + 2 pi rho] = 0
    Plummer: B'' - [M/(2r^3)+2 pi rho] = 0
    Plummer: max B'''(s) on (0,50] = -4.434e-05  (<0 required)

(b) period/apsis: divided-difference formula vs direct quadrature
    max rel. error T: 1.37e-10, Psi: 2.05e-10;  NC (no 1/s weight) Psi error: 5.75e+00
    Psi = pi + L G1 check: Psi=3.916221807503, pi+L G1=3.916221807503;  D(0) vs L^2/(a c): 0.277053596165 0.277053596165

(c) fixed-action energy derivative: d/dtau E(I,L) at tau=0 vs orbit average Pi V
    E0=-0.60 L=0.30: dE/dtau=0.183074047  Pi V=0.183074047  |diff|=1.3e-11;  NC radial avg=0.198509, NC fixed-pericentre=0.274476
    E0=-0.40 L=0.60: dE/dtau=0.120713082  Pi V=0.120713082  |diff|=1.4e-11;  NC radial avg=0.130626, NC fixed-pericentre=0.228769
    E0=-0.25 L=0.20: dE/dtau=0.107249742  Pi V=0.107249742  |diff|=6.3e-14;  NC radial avg=0.127547, NC fixed-pericentre=0.294608

(d) Cor 9 angular-advance bound: Omega_2 = Psi/T <= sqrt(sup M/r^3) = 1 (Plummer)
    max Omega_2 over 3600-orbit grid = 0.999999 (<= 1 required);  NC max Omega_1 = 1.999997 (> 1); non-finite orbits: 0

(e) apsidal angle near radial orbits at fixed apocentre r+=1 (adaptive quadrature)
    r-=1e-01: Plummer L=7.627e-02 G1=(Psi-pi)/L= 1.303479 [quad (Psi-pi)/L= 1.303479] | cusp L=1.175e-01 Psi-pi=+4.896e-01 (Psi-pi)/L=     4.17 (Psi-pi)/sqrt(L)=+1.4281
    r-=1e-02: Plummer L=7.653e-03 G1=(Psi-pi)/L= 1.301969 [quad (Psi-pi)/L= 1.301969] | cusp L=1.342e-02 Psi-pi=+1.581e-01 (Psi-pi)/L=    11.78 (Psi-pi)/sqrt(L)=+1.3649
    r-=1e-03: Plummer L=7.654e-04 G1=(Psi-pi)/L= 1.301954 [quad (Psi-pi)/L= 1.301961] | cusp L=1.392e-03 Psi-pi=+4.604e-02 (Psi-pi)/L=    33.09 (Psi-pi)/sqrt(L)=+1.2343
    r-=1e-04: Plummer L=7.654e-05 G1=(Psi-pi)/L= 1.301954 [quad (Psi-pi)/L= 1.300022] | cusp L=1.407e-04 Psi-pi=+1.375e-02 (Psi-pi)/L=    97.71 (Psi-pi)/sqrt(L)=+1.1590
    r-=1e-05: Plummer L=7.654e-06 G1=(Psi-pi)/L= 1.301954 [quad: below double-precision resolution of Psi-pi] | cusp L=1.412e-05 Psi-pi=+4.151e-03 (Psi-pi)/L=   293.97 (Psi-pi)/sqrt(L)=+1.1046
    r-=1e-06: Plummer L=7.654e-07 G1=(Psi-pi)/L= 1.301954 [quad: below double-precision resolution of Psi-pi] | cusp L=1.414e-06 Psi-pi=+1.304e-03 (Psi-pi)/L=   922.27 (Psi-pi)/sqrt(L)=+1.0965
    cross-check at r-=0.1: divided-difference Psi=3.241006150232, adaptive quadrature Psi=3.241006149675
    Phi^(2T) vs rotation by 2(Psi-pi) about L: |error| = 1.77e-13; NC rotation by (Psi - pi) only: 2.42e-01

(f) flow derivative growth ||D Phi^t||/(1+t) through near-radial orbits (normal Lemma 4)
    L=2e-01: max_t ||DPhi^t||/(1+t) on [0,200] = 1.000;  ||DPhi^200|| = 109.2
    L=2e-02: max_t ||DPhi^t||/(1+t) on [0,200] = 1.000;  ||DPhi^200|| = 104.0
    L=2e-03: max_t ||DPhi^t||/(1+t) on [0,200] = 1.000;  ||DPhi^200|| = 104.2
    L=2e-04: max_t ||DPhi^t||/(1+t) on [0,200] = 1.000;  ||DPhi^200|| = 104.2
```

### T6 — hole and discard-volume scalings (drift Thm 8)

`scratch/t6_output.txt`:

```text
(a) hollowed Plummer: hole radius r -> force distance d
    r=1.000e-03  d^2=1.5080e-14  d^2/r^5=15.079602  d^(2/5)/r=1.720592
    r=1.626e-03  d^2=1.7119e-13  d^2/r^5=15.079531  d^(2/5)/r=1.720591
    r=2.643e-03  d^2=1.9434e-12  d^2/r^5=15.079344  d^(2/5)/r=1.720586
    r=4.296e-03  d^2=2.2061e-11  d^2/r^5=15.078850  d^(2/5)/r=1.720575
    r=6.983e-03  d^2=2.5042e-10  d^2/r^5=15.077544  d^(2/5)/r=1.720545
    r=1.135e-02  d^2=2.8423e-09  d^2/r^5=15.074094  d^(2/5)/r=1.720467
    r=1.845e-02  d^2=3.2247e-08  d^2/r^5=15.064981  d^(2/5)/r=1.720259
    r=3.000e-02  d^2=3.6549e-07  d^2/r^5=15.040936  d^(2/5)/r=1.719709
    fitted slope log d^2 / log r = 4.9994 (claimed 5);  NC density-L^2 slope = 2.9994 (3)

(b) phase volume of {I + L <= s} (ell = L^2, so sqrt(ell) = L) in Plummer, Monte Carlo 4e5 pts
    s=0.002: vol/s^3=  83.092 (hits   6132)  max r/sqrt(s)=1.914  max r_+/sqrt(s)=1.995  max|v|/sqrt(s)=1.928  (box 2.6)
    s=0.004: vol/s^3=  81.507 (hits   6015)  max r/sqrt(s)=1.887  max r_+/sqrt(s)=1.966  max|v|/sqrt(s)=1.921  (box 2.6)
    s=0.008: vol/s^3=  81.886 (hits   6043)  max r/sqrt(s)=1.919  max r_+/sqrt(s)=1.965  max|v|/sqrt(s)=1.916  (box 2.6)
    s=0.016: vol/s^3=  82.970 (hits   6123)  max r/sqrt(s)=1.925  max r_+/sqrt(s)=1.986  max|v|/sqrt(s)=1.926  (box 2.6)
    s=0.032: vol/s^3=  82.509 (hits   6089)  max r/sqrt(s)=1.937  max r_+/sqrt(s)=2.012  max|v|/sqrt(s)=1.900  (box 2.6)
    fitted volume exponent = 3.001 (claimed 3, i.e. R^6)
    exact harmonic-core value (2pi)^3 * int int_{I+L<=s} 2L dI dL = (2pi)^3 s^3/3 = 82.683 * s^3

 NC: cutoff on I + ell = I + L^2 (no square root)
    s=0.002: vol/s^2= 123.108 (hits   1107)  max r_+/sqrt(s)=5.020  max r_+/s^(1/4)=1.062
    s=0.004: vol/s^2= 127.312 (hits   1619)  max r_+/sqrt(s)=4.331  max r_+/s^(1/4)=1.089
    s=0.008: vol/s^2= 126.945 (hits   2283)  max r_+/sqrt(s)=3.773  max r_+/s^(1/4)=1.128
    s=0.016: vol/s^2= 125.464 (hits   3191)  max r_+/sqrt(s)=3.339  max r_+/s^(1/4)=1.187
    s=0.032: vol/s^2= 122.163 (hits   4394)  max r_+/sqrt(s)=3.022  max r_+/s^(1/4)=1.278
    fitted volume exponent = 1.996 (2: not R^6; radii not O(R))
```

### T7 — equatorial harmonics, bracket, measurement/freeze Fourier facts (scattering §9, normal §1, drift §4)

`scratch/t7_output.txt`:

```text
(a) equatorial formula, l<=80: max rel. error 1.84e-15;  sup_(|nu|<=l/2)|Y|^2 = 0.1167 (bounded);  NC sup over all |nu|<=l = 0.8069
    l=10: |Y_l^l(pi/2,0)|^2 = 0.2944;  |Y_l^4(pi/2,0)|^2 = 0.1094  (largest admissible nu <= l/2 with l+nu even)
    l=40: |Y_l^l(pi/2,0)|^2 = 0.5732;  |Y_l^20(pi/2,0)|^2 = 0.1165  (largest admissible nu <= l/2 with l+nu even)
    l=80: |Y_l^l(pi/2,0)|^2 = 0.8069;  |Y_l^40(pi/2,0)|^2 = 0.1167  (largest admissible nu <= l/2 with l+nu even)
(b) Haar average, l=6, 20000 rotations: max |MC - formula| / max(formula) = 7.394e-03;  odd l+nu MC values max 8.10e-32
    MC:      [0.4767, 0.0, 0.2621, 0.0, 0.2183, 0.0, 0.2085, 0.0, 0.2192, 0.0, 0.261, 0.0, 0.4779]
    formula: [0.4802, 0.0, 0.2619, 0.0, 0.2183, 0.0, 0.2079, 0.0, 0.2183, 0.0, 0.2619, 0.0, 0.4802]
(c) (circle): sup over K<=32, 4K<L0<=2048 of (L0/K) sum_(|nu|<=2K) max_l |Y_l^nu|^2/(2l+1) = 0.2532
(d) {L_x,L_y} - L_z = 0 ; {E, L_k} = [0, 0, 0] ; NC reversed convention {L_x,L_y} + L_z = 0
    {a(E,L), b(E,L)} vs L.(grad_L a x grad_L b) at 200 random points: max |diff| = 1.16e-10
    L.(grad_L a x grad_L b) vs j^-1 e.(grad_e a x grad_e b) (spherical chart): max |diff| = 1.24e-14
(e) supp psihat below Omega: |int e^(i n Om s)(-psi') ds|, n=0..3 = 1.81e-16, 3.56e-06, 1.72e-07, 3.30e-07
(e) NC: supp psihat above Omega: |int e^(i n Om s)(-psi') ds|, n=0..3 = 3.56e-17, 7.35e-01, 3.59e-06, 4.01e-08
    freeze, A=sin(k t+1) at t=0, k= 1.00: even zeta residual/k^2 = 0.1861 (-> sin(1)/4 = 0.2104);  NC shifted zeta residual/k = 0.0911 (-> 0.3 cos 1 = 0.1621), residual/k^2 = 0.1
    freeze, A=sin(k t+1) at t=0, k= 0.10: even zeta residual/k^2 = 0.2101 (-> sin(1)/4 = 0.2104);  NC shifted zeta residual/k = 0.1369 (-> 0.3 cos 1 = 0.1621), residual/k^2 = 1.4
    freeze, A=sin(k t+1) at t=0, k= 0.01: even zeta residual/k^2 = 0.2104 (-> sin(1)/4 = 0.2104);  NC shifted zeta residual/k = 0.1596 (-> 0.3 cos 1 = 0.1621), residual/k^2 = 16.0
```

### T8 — the diff reproduces the revised source; statements and Visits unchanged

`scratch/t8_output.txt`:

```text
T8: from-audit.diff reproduces the revised folds source (patch written only to scratch via --output)
command: patch -p1 --output=scratch/t8_patched_folds_main.tex single_orbit/folds/main.tex < lift_revision/folds/from-audit.diff
2c998844850ade2a56a50db5348f2dbcbe200f188867154d783cf617da9b6869  single_orbit/folds/main.tex
3e123687bf3b904110da7e6e1ff63b0d582236f59eb80952def02514408074d3  independent_audit_return_cost_20261216/scratch/t8_patched_folds_main.tex
3e123687bf3b904110da7e6e1ff63b0d582236f59eb80952def02514408074d3  lift_revision/folds/main.tex
cmp: patched archive == lift_revision/folds/main.tex (byte identical)
cmp: single_orbit/visits/main.tex == lift_revision/visits/main.tex
diffstat:
  added lines: 179
  removed lines: 80
  hunk @@ -29,7 +29,7 @@
  hunk @@ -1759,53 +1759,123 @@
  hunk @@ -2176,9 +2246,13 @@
  hunk @@ -2187,38 +2261,64 @@
  hunk @@ -2229,10 +2329,11 @@
  hunk @@ -2243,8 +2344,13 @@
  hunk @@ -2277,7 +2383,7 @@
```

Additional T8 check (inline, same session): a regex extraction of all theorem/lemma/corollary/proposition environments from `single_orbit/folds/main.tex` and `lift_revision/folds/main.tex` printed `15 15 statements; identical text: True`. After the patch step, `single_orbit/folds/main.tex` still hashed to `2c998844…6869`, and `single_orbit/PACKAGE.sha256` verified OK for all 16 entries.


---

## 4. Categorized findings

### 4.1 Fatal or substantive gaps

**None found.** This is not a non-search. These are the attack lines that were tried and failed to break anything.

- **Part I**
  - D jumping at a circular-point crossing.
  - Endpoint winding confused with winding in time.
  - Tilt sign, including negative twist.
  - Tied minimizers at a switch.
  - Cross-component κ values.
  - Closedness without a margin.
  - Rapid terminal shifts.
  - Degree ≠ 1.
  - The "exact" versus "closed" winding cycle.
- **drift**
  - Window feasibility at 5/6, 6/7 and 11/12.
  - The sign of the field term.
  - Fixed-action versus fixed-energy derivatives.
  - The hole exponent.
  - Volume of the discard set.
  - Sturm bound versus radial frequency.
- **normal**
  - Every exponent in (rawbound), (block) and §10.
  - Circularity in the order of choices.
  - Regular-centre smoothness of the two-period rotation.
  - The bracket sign.
- **scattering**
  - Thresholds 3/2 and 3/4.
  - Level sums.
  - Strip costs.
  - The equatorial formula and its band restriction.
  - Dependence of Thm 2 on OSTTW.

### 4.2 Repairable gaps

**None.**

### 4.3 Minor slips and clarity items (no effect on any statement)

- **m-I-1** (folds l. 2308–2310). "Choose α small enough for a strict uniform margin" misattributes the source of the margin.
  - The margin terms are C(√μ + √(α/L) + 1/L) + CμL with L ≍ μ^{−1/2}, i.e. C(√μ + √α μ^{1/4}).
  - Every term tends to 0 with the launch thresholds for any fixed α ≤ a₂, so smallness of α is not needed. The stated order (thresholds, then α) is consistent and non-circular either way.
  - If α is allowed to depend on the launch, Thm 14 already permits this ("a₀ … possibly depending on the launch").
  - Suggested wording: "after reducing the launch thresholds, the right side is below the margin".
- **m-I-2** (folds l. 2276–2277). The d ≠ 1 branch is partly vacuous.
  - Γ is the diffeomorphic image of the launch circle, hence embedded. In the transported orientation it bounds signed area ∮wdr = +2πJ, so d = −1 is impossible.
  - d = 0 is possible only if the region Γ bounds fits inside the tube, i.e. only if the tube's area is at least 2πJ. The tube is *fixed* (l. 2238), not shrinking, so this case cannot be dismissed in general.
  - The paper's treatment through 2πJ(1 − d) is correct as written, and nothing needs to change. A remark would pre-empt the reviewer question raised in the single-orbit audit (its m2).
- **m-I-3** (folds l. 1866). "The unshifted angles differ modulo a turn by O(ε^{2/3})" silently uses sup|h_T| ≤ Cε^{2/3} from (shiftbound) and the bounded chart derivative θ_w.
  - Stating that the constant is independent of h_T′ would make the robustness to rapid shifts explicit; T2 shows that it is.
- **m-II-1** (normal l. 606, 624, 633). The factor δ^{−5/2} for the mollified test gradient is conservative; δ^{−3/2} suffices in my accounting.
  - The (block) exponent becomes 9/200 instead of 1/40. The final min{…} = α/400 is unchanged.
- **m-II-2** (normal l. 566). ‖U_{1_{B^c}u}‖ = O(ε^{1/6}) is conservative. Interpolating ‖u‖_{6/5} ≤ ‖u‖₁^{2/3}‖u‖₂^{1/3} gives O(ε^{1/3}). No effect.
- **m-II-3** (scattering l. 1426). The leaving-label cost ε⁴u⁵ at u = ε^{−2/3} is ε^{2/3}, stated as O(1). True and conservative. No effect.
- **m-II-4** (drift Cor 9, l. 1466–1467). "Absorb the higher power in (strict)" needs d small.
  - This holds because, under (box) and the smallness condition, ‖F(t) − F_*‖_X = o_η(1) uniformly in t (used throughout §4, e.g. l. 437–438), and the quiet limit F₀ is within o_η(1) of F_*.
  - One sentence would make this explicit.

### 4.4 Scope and honest limits

1. **External theorems were not re-derived.**
   - LMR (generalized Antonov / coercivity) enters:
     - drift §2 (l. 189–196, the 1 − γ bound behind §3 and all of Thms 1, 5, 7, 8 and Cor 9);
     - normal §5 and Thm 11 (full);
     - scattering §8 (Thms 7, 8 and Cor 10).
   - OSTTW variation-norm Carleson enters only scattering §9 (Thm 9, Cor 10).
   - Their use (exponent ranges, p = 2 with r > 2, odd-part coercivity) matches my recollection of those papers, but I did not fetch them. Theorem *numbers* such as "Prop 3.6" and "Thm 1.2" were not confirmed.
2. **Local companion manuscripts were not audited:**
   - drift's [slow] (*Slow drift and orbital focusing*, §§2–3);
   - normal's [energytime] (its Theorem 10 and Lemma 11, recalled in-text in §7 for (invariant) and used by Thm 7/Cor 8 and Thm 10). A cross-reference scan of §§8–10 shows that Thms 9 and 11 never invoke Thm 7, Cor 8 or (invariant), and Thm 1 lives in §§2–4. normal's [motion] is the scattering manuscript itself; its §2 coordinates and §8 centre c(t) were audited here;
   - scattering's [old] (Forward VII), [secular] (used in Thm 7, l. 1198) and [cycles] (motivational).
   The verdicts are conditional on these where cited.
3. **Unchanged Part I material was taken from the prior audit.** The lift argument uses the §3 block estimates, the §8 fixed prefix with saving a₂, Lemma steps, and Visits Thm 1 via Thm 1.
   - These are unchanged (T8: statements identical; diff hunks only in §11, §13 and the subtitle) and were reviewed by the 16 December single-orbit audit.
   - I re-checked only their interfaces with the new lift argument.
   - That audit's m3 (clock exponents not log-optimal) is out of scope here and does not affect the verdict.
4. **The numerics are falsification tests on model problems,** not proofs and not simulations of the polytrope f_* = C(e₀ − E)₊^k. They check identities and scalings that the proofs assert in general. Monte Carlo (T6b, T7b) carries the quoted statistical noise.
5. **Sections outside the named theorems were read only as needed** for the cited dependencies. Excluded entirely: paper/, resonance/, dilation/, revision/clocks/.

---

## 5. SHA-256 integrity log and Rung 7 assessment

### 5.1 Pinned digests

| File | Pinned SHA-256 | Start | End |
|---|---|---|---|
| lift_revision `folds/main.tex` | 3e123687bf3b904110da7e6e1ff63b0d582236f59eb80952def02514408074d3 | match | match |
| lift_revision `folds/from-audit.diff` | e42060746b208010f694e218064f1e636cd10061fe5e6b7c68f7f2b5b3a026ab | match | match |
| lift_revision `visits/main.tex` | 100ab09268cf5049f9f69cfd2c328898dee09ea509bc7c6214a97b2eab46d445 | match | match |
| return_cost `drift/main.tex` | 0ea0a6f55dc408f2fe825d9839598fbea0a0ffebe0d0195fbeb5952b9898397f | match | match |
| return_cost `normal/main.tex` | e59798bee13d6eaf2e3df113744925c1cbe7d19c8dcc294b71b8878df6f3b6cd | match | match |
| return_cost `scattering/main.tex` | bda1d4c46bf28be55242cd91fdf8b002988af1ed3d2766bad2c4c81abc028a63 | match | match |

**Zero drift.** The package manifests were checked at both ends: all 8 `lift_revision/PACKAGE.sha256` entries and all 25 `return_cost/PACKAGE.sha256` entries are OK at start and at end. In addition:

- `single_orbit/PACKAGE.sha256`, read by T8, has all 16 entries OK at end.
- No file in `lift_revision/`, `return_cost/` or `single_orbit/` is newer than the audit start.
- `git status --short` is identical at start and end. Every untracked path predates this audit, apart from this audit's own directory inside the already-untracked `recurrence/`.

### 5.2 Start of audit (verbatim)

`scratch/start_integrity.txt`:

```text
(recovered verbatim from this session's transcript, read-only. Record 53, tool result at 2026-12-16T23:43:49.753Z: first line `date -u`, the rest was an `ls -la` of recurrence/ (omitted). Record 60, tool result at 2026-12-16T23:43:52.763Z: PACKAGE.sha256 checks, pinned hashes, and confirmation that this audit directory did not yet exist.)
Wed Dec 16 23:43:49 UTC 2026
[... ls -la of recurrence/ omitted ...]
== lift_revision ==
STATUS.md: OK
HANDOFF.md: OK
folds/main.tex: OK
folds/main.pdf: OK
folds/from-audit.diff: OK
visits/main.tex: OK
visits/main.pdf: OK
verify/SHA256SUMS: OK
== return_cost ==
normal/main.tex: OK
normal/main.pdf: OK
scattering/main.tex: OK
scattering/main.pdf: OK
drift/main.tex: OK
drift/main.pdf: OK
paper/main.tex: OK
paper/main.pdf: OK
resonance/main.tex: OK
resonance/main.pdf: OK
dilation/main.tex: OK
dilation/main.pdf: OK
revision/RESPONSE.md: OK
revision/clocks/main.tex: OK
revision/folds/main.tex: OK
revision/clocks/main.pdf: OK
revision/folds/main.pdf: OK
revision/clocks/update.diff: OK
revision/folds/update.diff: OK
notes/CONTRACT.md: OK
verify/SHA256SUMS: OK
STATUS.md: OK
HANDOFF.md: OK
DEPENDENCIES.md: OK
verify/AUDIT.md: OK
== extra ==
3e123687bf3b904110da7e6e1ff63b0d582236f59eb80952def02514408074d3  lift_revision/folds/main.tex
e42060746b208010f694e218064f1e636cd10061fe5e6b7c68f7f2b5b3a026ab  lift_revision/folds/from-audit.diff
100ab09268cf5049f9f69cfd2c328898dee09ea509bc7c6214a97b2eab46d445  lift_revision/visits/main.tex
0ea0a6f55dc408f2fe825d9839598fbea0a0ffebe0d0195fbeb5952b9898397f  return_cost/drift/main.tex
e59798bee13d6eaf2e3df113744925c1cbe7d19c8dcc294b71b8878df6f3b6cd  return_cost/normal/main.tex
bda1d4c46bf28be55242cd91fdf8b002988af1ed3d2766bad2c4c81abc028a63  return_cost/scattering/main.tex
ls: independent_audit_return_cost_20261216: No such file or directory
?? independent_audit_catchup_20261213/
?? independent_audit_forward_xvi_xvii_20261213/
?? independent_audit_vacuum_20261213/
?? recurrence/
```

### 5.3 End of audit (verbatim)

`scratch/end_integrity.txt`:

```text
Thu Dec 17 01:05:12 UTC 2026
== lift_revision ==
STATUS.md: OK
HANDOFF.md: OK
folds/main.tex: OK
folds/main.pdf: OK
folds/from-audit.diff: OK
visits/main.tex: OK
visits/main.pdf: OK
verify/SHA256SUMS: OK
== return_cost ==
normal/main.tex: OK
normal/main.pdf: OK
scattering/main.tex: OK
scattering/main.pdf: OK
drift/main.tex: OK
drift/main.pdf: OK
paper/main.tex: OK
paper/main.pdf: OK
resonance/main.tex: OK
resonance/main.pdf: OK
dilation/main.tex: OK
dilation/main.pdf: OK
revision/RESPONSE.md: OK
revision/clocks/main.tex: OK
revision/folds/main.tex: OK
revision/clocks/main.pdf: OK
revision/folds/main.pdf: OK
revision/clocks/update.diff: OK
revision/folds/update.diff: OK
notes/CONTRACT.md: OK
verify/SHA256SUMS: OK
STATUS.md: OK
HANDOFF.md: OK
DEPENDENCIES.md: OK
verify/AUDIT.md: OK
== extra (pinned) ==
3e123687bf3b904110da7e6e1ff63b0d582236f59eb80952def02514408074d3  lift_revision/folds/main.tex
e42060746b208010f694e218064f1e636cd10061fe5e6b7c68f7f2b5b3a026ab  lift_revision/folds/from-audit.diff
100ab09268cf5049f9f69cfd2c328898dee09ea509bc7c6214a97b2eab46d445  lift_revision/visits/main.tex
0ea0a6f55dc408f2fe825d9839598fbea0a0ffebe0d0195fbeb5952b9898397f  return_cost/drift/main.tex
e59798bee13d6eaf2e3df113744925c1cbe7d19c8dcc294b71b8878df6f3b6cd  return_cost/normal/main.tex
bda1d4c46bf28be55242cd91fdf8b002988af1ed3d2766bad2c4c81abc028a63  return_cost/scattering/main.tex
== single_orbit (read by T8) ==
entries OK: 16
== files newer than audit start (2026-12-16T23:43:49Z) in audited trees, re-run with ISO timestamp ==
(end of newer list)
== git status --short (from nonlinear_3d_damping) ==
?? independent_audit_catchup_20261213/
?? independent_audit_forward_xvi_xvii_20261213/
?? independent_audit_vacuum_20261213/
?? recurrence/
```

(The first `find -newermt` attempt in that command rejected its timestamp format. It was re-run with an ISO timestamp, and the re-run's result replaced that section of the file. The empty list is the result.)

### 5.4 What genuinely survives for Rung 7

The Rung 7 contract (`return_cost/notes/CONTRACT.md`) asks for one of two things, for the fixed compact isotropic polytrope 1 < k < 7/2 with spherical, classical solutions and no point mass:

- **positive answer:** an open initial class and a selected limiting equilibrium; or
- **negative answer:** one launch per tolerance, with a common phase box forever and an absolute force gap on two infinite time sequences, modulo independent rigid motions.

This audit confirms the following as correct mathematics. None of it decides either side.

1. **Part I (sealed).**
   - Folds Thm 14 and Cor 15: a late approach to the sorted minimum forces divergence of an interior derivative norm.
   - The excess squared field distance is ≥ c_α e^{−α|t|}.
   - This is a no-smooth-return obstruction with a *decaying* lower bound. It is not an absolute force gap, so the negative side stays open.
2. **drift (all hold).**
   - These are conditional decision criteria. Thm 1 (integrable measurement), Thm 5 (power p > 1 − α/(18 − 6α)) and Thm 7 (p > 6/7 under bounded frequency density) would give the *positive* answer for the trajectory at hand.
   - Thm 8 and Cor 9 reduce the decision, *given action-law convergence*, to the existence of a quiet sequence. Otherwise they produce a recurrent positive force separation on every long late interval. That separation is close to the negative-side requirement, but it is conditional on action-law convergence, and the fixed separation is not shown to persist along two infinite sequences for one launch.
   - None of the hypotheses (integrability or decay of ‖QF‖, frequency non-concentration in the moving wells, action-law convergence, confinement) is derived from launch data.
3. **normal (all hold).**
   - These are unconditional full-3D estimates, but on finite ε-dependent horizons: o(ε^{−10/9}) for population readings and predictions, and ε^{−1−ν} for slow-field energy.
   - They constrain any construction on those horizons, and they cannot reach infinite time.
4. **scattering (all hold, given LMR, OSTTW and the *secular* companion).**
   - Thms 1, 2, 6 and 9 turn assumed force decay toward the *specified* star into scattering.
   - Thms 7 and 8 are unconditional material counts: (ε/d)^{4/3} excursions and ε² energy 2-variation per unit time, with negligible affected mass through o(ε^{−4/3}) and o(ε^{−2}).
   - The required decay is an input, not an output.

**Bottom line.** The audited material is sound as stated, and the STATUS files describe its reach accurately. Both STATUS files state that Rung 7 stays open, and I concur. The strongest surviving tools for a decision are drift Thm 8 / Cor 9, as the reduction to a quiet sequence and a W₁-controlled field distance, and the Part I no-smooth-return obstruction. The missing ingredient on the positive side is a mechanism, derived from the launch, that produces integrability or decay of the measured fluctuation. On the negative side it is a launch for which the action law converges while no quiet sequence exists.

