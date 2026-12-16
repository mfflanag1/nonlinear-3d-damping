# Independent hostile audit: relay §3 + physical_echo App. A–B (foundation) and columns + slow_band (blind)

Date: 2026-12-15. Auditor: Claude Opus 5.5 (Claude Code), one sequential session, no subagents, no network.
Scope: as set in the audit prompt `audit_prompt_foundation_and_waveA_20261215.md` (Part 1: line-by-line check of the
load-bearing structure-only inputs in `feedback-window-review.zip`; Part 2: full blind audit of `columns-review.zip`
and `slow_band-review.zip`).

Verdict vocabulary used below, and only this: `holds` | `holds conditional on named input` | `repairable gap` |
`major gap` | `false` | `unchecked`.

**Summary.** I found nothing `false`, no `major gap` and no `repairable gap` in the audited material.
* Every audited Part 1 input `holds` and none uses a spectral hypothesis. That covers relay §2 polynomial flow bounds and (rough), relay §3 (Lemma 3, (mix), time weights), the requested parts of relay Lemmas 6–7, and physical_echo Lemma 3 and App. A–B.
* Every numbered result in columns `holds` unconditionally, Lemma 11 included.
* In slow_band, Thm 12 (26), Prop 13 and Thm 15 `hold conditional on named input` (S). The rest of slow_band `holds`.
* The theorems that sit *on top of* the Part 1 inputs are **not** sealed by this audit: relay Thms 1, 2, 10 and feedback_window Thm 1. Their remaining proof steps were outside the assigned scope and are `unchecked` (see the bottom line).

---

## 1. Integrity, isolation and hygiene

| Check | Result | Evidence |
|---|---|---|
| Zip SHA-256 at start (3 archives vs external pins) | all MATCH | `logs/sha_start.log` (2026-12-15T22:11:36Z) |
| Zip SHA-256 at end | all MATCH | `logs/sha_end.log` (2026-12-15T23:41:13Z) |
| Internal manifests on clean extractions | all OK: fw `PACKAGE.sha256` + `verify/SHA256SUMS`; columns and slow_band `PACKAGE.sha256` + `verify/SHA256SUMS` + `verify/inputs.sha256` | `logs/manifests.log` (start and end-of-audit re-check) |
| Extractions read-only | 0 writable files in `extract_fw/`, `extract_columns/`, `extract_slow/` | `logs/manifests.log` |
| Symlinks | 0 anywhere in the audit dir; none created elsewhere | `logs/manifests.log` |
| Cross-package pin | columns `inputs/slow_band/main.tex` is byte-identical to slow_band `paper/main.tex` (both `feadc4c0…c3fb8f`, the value pinned in columns `DEPENDENCIES.md`). Columns therefore cites exactly the slow_band text audited here. | `logs/manifests.log` |
| Appendix provenance | columns App. A–B vs physical_echo App. A–B: identical except App. A's intro sentence and its support paragraph ("Support and height for Hε→0" vs "Support for 3δ/ε"). Both were audited. | diff during the audit |
| `reproduce.sh` | Run only on disposable copies `repro_columns/`, `repro_slow/`, with `TMPDIR`, `TEXMFVAR` and `TEXMFCACHE` inside `tmp/`, under `nice -n 10` and with single-threaded BLAS. columns: `PASS columns pins, 10 byte-exact logs, warning-free build and matching PDF text` (20 pp.). slow_band: `PASS slow_band pins, 6 byte-exact logs, warning-free build and matching PDF text` (25 pp.). Both exit 0. Scratch output stayed under `repro_*/recurrence/work/`. | `logs/repro_columns.log`, `logs/repro_slow.log`, `tmp/run_repro.sh` |
| Outside state | `~/Library/texlive` absent before and after the builds (TeX caches redirected) | `logs/outside_state_{before,after}_repro.log` |
| Originals, siblings, git, registries | Untouched. No git command that writes, and no edit of any registry. The global CLAUDE.md research-handoff step was deliberately **not** run because the audit prompt forbids registry edits. | none written |
| Compute hygiene | All Python runs were sequential, used `nice -n 10`, ran `/Users/maxf/miniforge3/bin/python3 -B -I`, had thread counts pinned to 1 and set `PYTHONDONTWRITEBYTECODE=1`. One stuck test process of my own was killed. No other process was touched. | logs |

**Blind order (Part 2).** I read both TeX manuscripts in full first.
* Before that, I opened only `verify/reproduce.sh`, for isolation.
* I opened `STATUS.md`, `HANDOFF.md`, `DEPENDENCIES.md`, `notes/CONTRACT.md` and `verify/AUDIT.md` only afterwards, once my own analysis and my own tests were written and passing.
* I scanned `verify/*.py` only for isolation (they write to stdout only, make no network calls and import only sibling modules). They were not used as a source for any test or verdict.
* I read no prior audit reports and no other `recurrence/` directory.
* For Part 1, the feedback_window `STATUS.md`, `DEPENDENCIES.md` and `HANDOFF.md` were opened only at the end, to state the bottom line's dependency scope. Its `verify/*.py` were not read and its `reproduce.sh` was not run (not requested).

**No numerical evidence enters a verdict as proof.** The tests below are falsification attempts. Each has a negative control that must fail and does.

---

## 2. Independent tests (`tests/`, logs in `logs/`)

| Script | Log | Result | What it attacks | Negative controls (all behave as predicted) |
|---|---|---|---|---|
| `relay_s3_checks.py` | `relay_s3_checks.log` | 46 PASS, 0 FAIL | **(osc):** Z = ξ·∇r_u is periodic with Z′(0) = Ω_ℓ, and its sublevel exponent is a ≈ 0.99 on 6 real orbits. **(HS):** the Rolle/TV preimage bound; the preimage sum grows like D^1.96. **Flow growth:** first variation ~u^1.14 (bound u^3); monodromy det = 1 and Gram-preserving, with ‖M^n‖ ≤ C(1+n) down to ℓ = 10⁻⁶. **Time weights:** Schur sums backward/forward, the constant-coefficient cost exponent 0.220 ≤ p(M+4) = 0.320, and the tail integral. **(mix):** super-algebraic Gevrey decay. | The wrong vector (Ω_ℓ, +Ω_w) is secular. The harmonic potential gives a full sublevel set. A flat zero gives a ≈ 0. Hyperbolic stretching gives super-polynomial preimages. Non-Gram monodromy blows up (‖M^200‖ ≈ 10³²). p(M+1) > θ makes the weighted kernel grow. A C³ bump decays only algebraically. |
| `pe_appB_exponents.py` | `pe_appB_exponents.log` | 27 PASS | **App. B:** size bound \|m\|a^{1/4}‖v_m‖ bounded; (turnH) h-exponent 0.97/0.95 with a-scaling no worse than a^{−3/4}; sympy interpolation exponents a^{−1/4−u₁/2} and a^{−(1+u₁)/2}. **Vacuum power:** ‖Δ_h x_+^{k−1}χ‖² ~ h^{min(2k−1,2)}, with fitted exponents 1.000/1.199/1.897/2.000/2.000 for k = 1, 1.1, 1.5, 2.5, 3.4. **H^s:** finite for s < min(1, k−½), with increment ratios 0.63 and 0.57. **K_+ ∈ L¹ summations:** s > ½. | cos (no zero at the turn) gives only h^{1/2}. s above the threshold diverges (ratios 1.59, 2.23). A k = 1 jump diverges. s = ½ and u₁ = 1 give log divergence. |
| `corner_lane_emden.py` | `corner_lane_emden.log` | 184 PASS | **columns Lemma 11** on real Lane–Emden polytropes k = 1.1, 1.5, 2.5, 3.4 (and n = 4.9). It checks D = μ−3+3z/5 > 0, G = v+v²/4−μ > 0 and q″ < 0. It also checks A′(e) > 0 for e ∈ [0.02, 1] including the vacuum corner e = 1, with p_ℓ(E,0) = −A′(e) to about 10⁻⁹. Further checks: the sympy identities behind the barrier ODEs, ξ₁(n = 3) = 6.896848619, and my own central-series coefficient for G matching ν(40−ν)/5040. | Harmonic and isochrone potentials give p_ℓ ≡ 0. A convex-q profile gives p_ℓ = +0.3π/√2 > 0 and the sign claim fails as it should. n = 5 gives D ≡ 0. n = 6: D < 0 (min −1.73), G < 0 for ξ ≳ 14.2, and the sign of p_ℓ(E,0) **flips** at e = 0.85 and 0.9. Mutated identities are rejected. |
| `columns_checks.py` | `columns_checks.log` | 101 PASS | **RS-type pairs** (ξ = √3/2, η = ½): \|P\|²+\|Q\|² = 2, coefficient law ξ^lη^{j−l}·C(j,l), and weak-ℓ² ~ j^{−1/4}; 2(3/4)^{3/5}(1/4)^{2/5} = 0.96664 < 1. L^p (1 ≤ p < 2) and L^{2,q} (q < 2) divergence. Plancherel choice. **Prop 8:** the exact reset identity on a 30-dim time-dependent orthogonal transport, error < 10⁻⁷. **Thm 10:** the push bound (2/k+√2)ε^{σ₀}, with σ₀ attained exactly by a block swap (0.6875, 0.75, 0.8333, 0.8718); the weight W = 1+x^{k−2} inequalities; the coarea density; the alltimes partition. **Cor 12:** exponent 5/12, inner mass (2/5)h^{5/2}, log angle average. | Classical RS (flat) and ξ = η give weak-ℓ² = 1. q = 2 tends to zero. 1+z kills the band. Stellar (non-orthogonal) transport breaks the identity (error 0.76), and the absolute integral grows while the signed one stays bounded. A Lipschitz exponent fails. k = 0.7 fails. No weight is unbounded. k = 1 diverges. Ω_ℓ = 0 is unbounded. An r^{−2} average blows up. |
| `slow_band_checks.py` | `slow_band_checks.log` | 78 PASS | **Lemma 4** ramp response. **Lemma 5** exact central-passage sublevel ratios (max 2.32 over 300 passages); the d^{4/5} cutoff (slope 0.8000). **Multiplier** 1−ρ̂ > 0 off 0. **Λ(m) = [m log(e/m)]^{2/3}:** concave, subadditive, with its convolution sums. **Rigid alignment** sinc ≥ −1/π. **Cor 7** dyadic rate (p = 1.6 summable). **Thm 8:** ∫₀^∞ x^{1/2}(1/(x+i)−1/(x+2i))dx = π(√2−1)e^{iπ/4}, and the model Δ/√β converges to the predicted constant (rel. err 2.6×10⁻³). **Lemma 10:** tangency exponent 0.500 vs transversal 0.999. **Vacuum harmonic modulus** exponents. **Thm 14/15:** angle/phase identities; exact-rational exponent bookkeeping (147/100, threshold 97/100); ∫(1+x²)^{−41/80} closed form; (narrow) slope 0.997. **Thm 16:** dyadic crossover for p > 3/2. **App. A:** −D²p₁ = (4πρ+U′/r)p₁ symbolically, and 4πρ/(4πρ+U′/r) ≤ ¾ on real polytropes. | ŵ inside supp ψ̂ gives the error 1−ψ̂. Log divergence without a cutoff. A two-point ρ gives a zero multiplier. p ≤ 3/2 gives no decay. N ~ u gives slope 0.97, not ½. A μ⁴ tangency gives ¼. An even φ gives 0 in (diag). σ = ½ diverges. The mutated App. A coefficient is rejected. A shell density gives ratio 1. |
| Author suites (not evidence) | `repro_*.log` | PASS | byte-exact author logs and builds | n/a |

---

## 3. Part 1: foundation inputs in `feedback-window-review.zip`

### 3a. `relay` (`extract_fw/inputs/relay.tex`)

| Item | Location | Verdict | Notes |
|---|---|---|---|
| §2 polynomial flow bounds (p₁,p₂,p₃) = (3,10,17) | l.229–258 | holds | Period of s = r² bounded above and below. The derivative of s(u) = s(u−np) costs C(1+\|u\|). Over one period the fundamental matrix preserves the Gram matrix with det 1, so Cayley–Hamilton gives ‖M^n‖ ≤ C(1+n). The linear propagator with source C(1+\|u\|) then gives u³. Second variation: source ~u⁶ propagated by u³ gives u¹⁰. Third: sources u⁹ and u¹³ propagated by u³ give u¹⁷. This needs bounded F‴, which holds since ρ ∝ (e₀−U)^{k+3/2} with k > ½ makes ρ″ bounded. The bounds are not sharp (numerically ∂r_u ~ u), but they are valid. |
| (rough) | l.260–269 | holds | Cauchy–Schwarz on ∫B b Z(r_u)∂_w r_u dz, \|∂_w r_u\| ≤ C(1+\|u\|)³, and phase-volume preservation. |
| Bounded Volterra correction | l.192–200 | holds | On ker Π, ‖h‖²_𝓗 − ‖Ch‖²_X is conserved by G(t), and ‖Ch‖² ≤ ¾‖h‖² (the static inequality, pe App. A), so ‖G(t)‖ ≤ 2. The high-band inverse (inverse) at l.201–218 is outside the listed items: `unchecked`. |
| (mix) Gevrey phase mixing | l.294–316 | holds | n integrations by parts in Ω cost C^{n+1}(n!)^{1/β}/\|s\|^n. Taking n ≍ c\|s\|^β gives e^{−c\|s\|^β}. The cutoff exp(−x^{−β/(1−β)}) has Gevrey order 1/β. The Leibniz, chain-rule and reciprocal closure steps are correct. |
| Lemma 3 (osc): sublevel bound \|{\|Z\|<2h}\| ≤ Ch^a | l.337–354 | holds | ξ = (Ω_ℓ, −Ω_w) kills the secular term (Z is periodic), and Z′(0) = Ω_ℓ ≠ 0. Finite-order nonvanishing plus the divided-difference lemma gives l ≤ C_n h^{1/n}. **Remark (non-blocking):** a uniform order needs Z jointly real-analytic in (phase point, delay) on the compact closed patch × one period. That is true on the analytic chart the paper uses, but only implicit in "a finite cover suffices". |
| Lemma 3 (osc): amplitude-derivative cost (D/h)^{M′} and the exponents | l.356–366 | holds | The vector (∂_ℓ r_u, −∂_w r_u) at fixed r gives phase derivative −msZ, so each integration gains (\|ms\|h)^{−1}. With h = (1+j)^{−1/(2M′+2)}: discard C D³(1+j)^{−a/(4M′+4)} and integration D^{M′}(1+j)^{−(M′+2)/(2M′+2)}. Hence θ = min(a/(4M′+4), (M′+2)/(2M′+2)) > 0 and M = max(3, M′). |
| Lemma 3 (HS): preimage sum ≤ C D^M | l.368–386 | holds | By Rolle, ∂_w r_u vanishes between successive preimages, so Σ\|∂_w r_u\| ≤ sup + TV ≤ C D^{p₂}. Critical preimages carry zero weight. Cauchy–Schwarz then gives Hilbert–Schmidt, with ℓ ≥ ℓ₀ keeping both radii off zero. |
| Compatibility p₀(M+6) < θ/2 | l.392 | holds | A free choice of p = 1−β. It is consistent with the requirement p(M+3) < θ used in the Schur sums (it leaves slack). |
| Time weights, item 1 | l.404–409, 415–423 | holds | The weight ratio is ≤ C exp[−c n/(1+j+n)^p]. For n ≤ (1+j)/2, Σ(1+n)^{M+2}e^{−cn/(1+j)^p} ≲ (1+j)^{p(M+3)}, which (1+j)^{−θ} absorbs. For n > (1+j)/2 the decay is stretched-exponential. Row and column sums are bounded, so Schur applies. The forward weight with (T−j)₊ is analogous. |
| Time weights, item 2 | l.410–414 | holds | A constant coefficient costs (1+T)^{p(M+3)} ≤ (1+T)^{p(M+4)} (test: 0.220 vs 0.320). C D₀ e^{−c(T−j)₊^β} costs C′D₀. |
| Tail integrals | l.424–433 | holds | Cauchy–Schwarz gives (1+s)^{d+(1−β)/2}e^{−as^β} ≤ C(1+s)^{d+1}e^{−as^β}, and similarly for the forward version. |
| Lemma 6: final block summation (d = 2M+12, η = min(θ,1)/2) | l.804–827 | holds | Σ_{j≥T/2−1}(1+\|T−j\|)^{M+2}V_j ≤ Cε(1+R)^{M+3}. This uses Cauchy–Schwarz on [T−R, H] and the weight W ≥ e^{a(T−j)^β} before T−R. The lag ≤ C(1+R)(1+\|T−j\|) and the bounded inverse add at most (1+R)^{M+4}, so (1+R)^{2M+7} ≤ (1+R)^{2M+12}. (osc) at j ≍ T gives T^{−θ} ≤ T^{−η}. The constants have slack. |
| Lemma 6: (HS)/(rough) split for λ𝒯_v V | l.776–780, 811–813 | holds | (HS) with ‖v‖₂ on ℓ ≥ ℓ₀, and (rough)/(linear) with ‖v‖_∞ ≤ CN^{2/5} on small ℓ, where ∂_wℓ = 0 avoids differentiating the partition. Gives λ[(1+T)N + N^{2/5}]N before the collision and λ(1+R)(δ+ε^{2/5}) after. The rest of the Lemma 6 bootstrap (margin closure, (pclose)) was not in the listed items: `unchecked`. |
| Lemma 7: (resid) and 𝓔(s) | l.901–931 | holds | The equal-sign harmonics give phase ±(n+m)(θ−(s−s₀)Ω), and the adjoint of 𝒥 gives exactly (t_c−s)(D, Y_c(s−s₀))_X. The opposite signs have detuning n t_c −(n−m)s ≥ m t_c for s ≤ t_c, and the fixed-(r,w) proof of (mix) applies. |
| Lemma 7: γ-averaging O_N(T^{−N}) | l.933–944 | holds | For \|v\| > T^{1/8}: Schwartz tails × (linear). For \|v\| ≤ T^{1/8}: L integrations by parts against the winding factor give C_L T^{−L}(1+\|v\|)^{L+1}. No derivative of D occurs. |
| (linear) \|∂_w r_u\| ≤ C(1+\|u\|) | l.878–899 | holds | This is the one-period identity trick. It is also used independently in slow_band Lemma 2, where I re-derived it. |

### 3b. `physical_echo` (`extract_fw/inputs/physical_echo.tex`)

| Item | Location | Verdict | Notes |
|---|---|---|---|
| App. A: static inequality ∫P\|V−ΠV\|² ≤ ¾‖V′‖²_X | l.1357–1389 | holds | 4πρ_* ≤ 3U_*′/r follows from radial decrease (ρ ≤ mean density). The identity −D²p₁ = (4πρ+U′/r)p₁ (sympy, generic U; a mutated coefficient is rejected), together with orbit integration, gives the factor 4πρ/(4πρ+U′/r) ≤ ¾ (numerically maximal at the centre, = 0.75). |
| App. A: continuation, stability, support for 3δ/ε | l.1390–1480 | holds | Global classical spherical continuation with a common speed bound, and relative energy–Casimir stability (convex integral). The exterior penalty gives g = 0 outside the stellar disk. The columns variant ("Support and height for Hε→0") was audited too: `holds`. |
| App. B: size bound \|v_m\| ≤ C a^{−1/4}/\|m\| | l.1481–1495 | holds | Leg integration by parts; tested numerically. |
| App. B: (turnH) moving-turn difference bound | l.1496–1520 | holds | The sin-type vanishing at the turn gives h\|log h\|^{1/2}, and so every τ < 1, with a-cost ≤ a^{−3/4}. The cos control shows only h^{1/2}, so the turning-point zero is genuinely used. |
| App. B: (sob) ‖Z_m‖_{H^s} and the a^{−1/4−u₁/2} edge singularity | l.1521–1545 | holds | Interpolation exponents re-derived symbolically. The vacuum power x_+^{k−1} lies in H^s iff s < k−½. The edge singularity a^{−(1+u₁)/2} is integrable for u₁ < 1. |
| App. B: K_+ ∈ L¹ and the free observations, s > ½ closure | l.1545–end | holds | Σ_m(m^{−2}+m^{−2s}) < ∞ and ∫(1+\|t\|)^{−2s} < ∞ need s > ½, and s < min(1, k−½) is nonempty since k > 1. The k = 1 jump control shows k > 1 is needed. |
| Lemma 3 (Reading a small solution) | l.299–350 | holds | The weak/strong extraction is correct. (sqrt) holds by Taylor plus bounded height, and weak limits vanish outside 𝒪 by the exterior penalty. Weak equicontinuity holds because B∂_w u is O(ε) after moving the derivative. The scattering limits h_± exist because (Ch, 𝒥*S(v)q)_X is integrable for q ∈ 𝒜. |

---

## 4. Part 2: `columns` (`extract_columns/recurrence/columns/paper/main.tex`)

| Result | Location | Verdict | Notes |
|---|---|---|---|
| Thm 1 (Unbounded delayed response): disproof of (U) on a small C¹ ball, with peak → 0, N(J) → 0 and N(Z_f) → 0 | l.133, proof l.935–974 | holds | No (S). The RS-type superposition with (ξ,η) = (√3/2, ½) has coefficient law ξ^lη^{j−l}·C(j,l) and weak-ℓ² ~ j^{−1/4}, with constant 0.96664 < 1. The Plancherel choice ‖P^tY‖²+‖Q^tY‖² = 2‖Y‖² leaves at least ‖Y‖² in one of the two channels. The translated weak-limit extraction, the high-frequency translation sign and the order localization → annulus → removal of free transport were checked in the proof as written. |
| Lemma 2 (Moving test) | l.376 | holds | The material-level test, stated and proved in this paper (with a second transported factor and a bounded polynomial in phase advances). The signed coefficients avoid the (ξ+η)^j loss. |
| Lemma 3 (Passive transport on a compact band) | l.458 | holds | |
| Lemma 4 (Nonzero field), Y ≠ 0 | l.666 | holds | |
| Lemma 5 (The two filters) | l.735 | holds | |
| Lemma 6 (Removal of the long derivative) | l.806 | holds | The oscillatory cancellation survives with the true force carrying modes: the cancellation is on the passive measurement side, and the frequency cutoff leaves one orbital harmonic per contributing orbit. |
| Cor 7 (Near the square-integrable endpoint) | l.975 | holds | L^p_t (1 ≤ p < 2), L^{2,q}_t (1 ≤ q < 2) and any divergent-weight L²_t blow-up. The q = 2 control tends to zero, consistent with Thm 10. |
| Prop 8 (Signed input on every subinterval) | l.1038 | holds | ∫_l^v K_f(t,s)J(s)ds = 𝖫S_f(t,v)r_v − 𝖫S_f(t,l)r_l is an exact identity of signed history (tested to < 10⁻⁷; non-orthogonal transport breaks it). It gives a uniform O(ε) bound for all time with no future confinement. Absolute integrals grow, signed ones do not. |
| Cor 9 (A single injection at launch) | l.1078 | holds | Restart at s_i → 0. The inverse-derivative-matrix comparison at a common launch point is consistent with the C¹ bound. |
| Thm 10 (Unfiltered scalar response) | l.1139 | holds | Bound C_b(εH + ε^{2k/(2k+1)}√H), plus the all-times √(1+εH) bound with the input supremum inside the time norm. Verified steps: (push) h-split with constant (2/k+√2), h = ε^{2/(2k+1)}; the G_a discard; the terminal and escaping-label cutoff; coarea with W = 1+x^{k−2} (P²/W ≤ x^k, P/√W ≤ 1, ∫x^{k−2} < ∞ for k > 1) and the Lemma 11 corner sign; smoothcoef \|A_m\|+\|∂_wA_m\| ≤ C/m²; deficit/(Rbound) including the overshoot via the exterior penalty; free term C\|m\|^{−5/2} and error C\|m\|^{−3/2}εH; the alltimes partition (σ₀ > ½). The circular-orbit velocity derivative and the radial-vacuum-corner log factor were checked. **Note:** σ₀ = 2k/(2k+1) is attained by an explicit block swap, so the *push argument* cannot give more. This is a sharpness remark on the method, not a defect. |
| Lemma 11 (Radial edge): ∂_ℓ p(E,0) < 0 for U_*(0) < E ≤ e₀, including the vacuum corner (e₀,0), for 1 < k < 7/2 | l.1177 | holds | Re-derived independently: the barrier ODEs for D = μ−3+3z/5 > 0 and G = v+v²/4−μ > 0 (forcing term (1/ν−1/5)z² > 0 needs ν < 5), then x^{3/2}q″ = −G/(rv²) < 0, then A′(e) > 0 with p_ℓ(E,0) = −A′(e). The central series G ≈ ν(40−ν)r⁴/5040 matches my own expansion. Verified on real Lane–Emden polytropes k = 1.1, 1.5, 2.5, 3.4 up to and including e = 1. **ν < 5 is genuinely used:** for n = 6 the barriers fail and the sign of p_ℓ(E,0) flips near the edge. The statement concerns ℓ = 0 only. No global period monotonicity is claimed, and none follows. |
| Cor 12 (Inputs in the energy norm) | l.1490 | holds | Weighted coarea with the log angle average r^{−1} ≤ Cβ^{−1/2}(1+\|log α/β\|); rough exponent 5/12 with h = X^{1/6}; inner mass (2/5)h^{5/2}; adjoint via v_r. |
| App. A (stability and support/height) | l.1599– | holds | Adapted from slow_band App. A, which is itself audited. |
| App. B (integrability of the reference response) | | holds | Identical to physical_echo App. B (audited in Part 1). It uses only the (S)-free parts (24)–(25) of slow_band Thm 12. |

**Dependency check.** columns cites slow_band only for (S)-free statements, and proves those in its own appendices. It cites levels only through the material-level argument, which it restates and proves in Lemma 2. No step of columns uses (S).

---

## 5. Part 2: `slow_band` (`extract_slow/recurrence/slow_band/paper/main.tex`)

| Result | Location | Verdict | Notes |
|---|---|---|---|
| Thm 1 (Control on a half line) | l.115 | holds | Derivative-free half-line closure without (S). The ending observation at arbitrary T and the comparison of frozen exterior force with moving exterior law (mismatch e(t), tail absorption) were checked via Lemma 4. The limiting weak equilibrium is identified without (S). |
| Lemma 2 (A derivative moved off the distribution), ‖K_U(v₁,g)b‖_Z ≤ C(1+\|v₁\|)‖g‖_∞‖b‖_Z | l.263 | holds | One-period identity ∂_w r_s = ∂_w r_u + n(∂_w r_{u+p} − ∂_w r_u). No period-derivative estimate is needed. |
| Lemma 3 (Static response), ‖b‖_Z ≤ C‖(1−M_U)b‖_Z uniformly over frozen potentials | l.309 | holds | ‖M_*‖ < 1 from the strict radial inequality, which is proved in this paper's App. A. Operator-norm convergence holds by dominated convergence with the majorant C c^{−1/4}. |
| Lemma 4 (Slow variation) | l.359 | holds | The ramp response is 1 off supp ψ̂ (tested: 0.99974). Inside, the error is 1−ψ̂ (control). The free term is negligible. |
| Lemma 5 (Central passage) | l.495 | holds | Exact sublevel ratios stay bounded (≤ 2.32). The d^{4/5} cutoff is correct, and without it the log diverges. |
| Thm 6 (Energy norm test) | l.635 | holds | Central-crossing log loss checked. **Note:** N > 3/2 suffices where the paper uses N > 3. This is slack, not an error. |
| Cor 7 (A rate sufficient to continue) | l.737 | holds | A true implication from its stated rate hypothesis p > 3/2 (dyadic sum ratio 2^{1−2p/3}). Thm 16 shows this hypothesis cannot hold uniformly on a full C¹ neighbourhood. |
| Thm 8 (An interior obstruction), W^{1,1} gradient half-moment | l.797 | holds | Linear flow bounded in L²(P^{−1}dz); the √β vertical-difference singularity at an interior radial turning point is checked. ∫₀^∞x^{1/2}(1/(x+i)−1/(x+2i))dx = π(√2−1)e^{iπ/4} ≠ 0, its integrand has positive real part, and the model Δ/√β converges to the predicted constant. Exponent ½ cannot be replaced by 1. |
| Lemma 9 (High harmonics) | l.851 | holds | Cites the turn calculation of [levels] but re-derives what it uses in-line: divided differences, B_*‴ < 0 including the endpoints, the Jacobian (c−a)Q(a)Q(c)/2, and a Cauchy-integral log bound with a summable majorant. So no unaudited input is load-bearing. |
| Lemma 10 (Vacuum incidence) | l.959 | holds | Coincidence mΩ(e₀,0) = nΩ(U_*(0),0) and the √y sublevel bound. Tangency exponent ½ vs transversal 1, and μ⁴ tangency control ¼. Fitted vacuum-harmonic modulus exponents are 0.600, 1.000 and 2.000 for k = 1.1, 1.5 and 2.5; the μ⁴ control at k = 1.1 gives 0.350. |
| Cor 11 (An obstruction on finite nonlinear horizons) | l.1096 | holds | Triangle inequality on top of Thm 8. Independent of the subtracted comparison. |
| Thm 12 (24) kernelL2, (25) freeL2 | l.1158–1167 | holds | No spectral hypothesis. 1/2 < s < min(1, k−½), via a turning-point analysis of the same type as pe App. B. |
| Thm 12 (26) survive: N(1_{[0,∞)}∂_tB) ≤ C‖h₀‖_{C¹} | l.1169–1181 | holds conditional on named input | Input: (S), invertibility of 1−M(z) on X for Im z ≥ 0. The paper states this and does not verify (S). |
| Prop 13 (Two passive observations) | l.1378 | holds conditional on named input | (S), plus the proposition's own stated hypotheses (inn)/(long). It is an implication. |
| Thm 14 (Test of the long-delay hypothesis) | l.1456 | holds | Both sides of the (diag) identity evaluate to 1.835089×10⁻² (an even-φ control gives 3×10⁻¹⁸). The (filter) signs and factors are checked for m = 1, 2, 3. |
| Thm 15 (A limitation of weighted response bounds), s > 97/100 echo | l.1596 | holds conditional on named input | Input: (S). The arithmetic was verified in exact rationals: θ₀ = 41/100, y = T^{−3/50}, σ = 41/80, both bracket terms T^{147/100}, threshold 97/100. Also checked: (narrow), (narrowder), (height) (Σb_j ≤ Cε via the s₀ > ½ weighting plus bootstrap), (smoothX), (outX), the Strauss-type bound and the selection/Plancherel step. **Note:** the "pass to scalar magnitude" step must use \|B\| (reverse triangle inequality), not signed B. The text says "magnitude", so it is fine as written. **Slack:** as θ₀ → 2/5 the bookkeeping reaches 29/30 < 97/100. |
| Thm 16 (Delayed discrepancy) | l.2029 | holds | No (S). It uses the material-level integral and proves the short version in-line. The contradiction chain is QB = 0 ⇒ B constant, then the Casimir-type I(s), then 𝖫h(0) = 𝖫h^# ≠ 0. The c δ/T discrepancy rules out a uniform N^{−p} rate (p > 3/2) on C¹, with a finite dyadic crossover for every p > 3/2. |
| App. A (The two reference estimates) | l.2174 | holds | Static inequality (identical mechanism to pe App. A, re-derived) and stability. |

**Dependency check.** The author's slow_band `DEPENDENCIES.md`/`STATUS.md` list exactly Thm 12 (26), Prop 13 and Thm 15 as (S)-dependent. My independent classification above, reached before reading those files, agrees.

---

## 6. Findings worth recording (none blocking)

1. **relay (osc), uniform finite order.** The finite-cover step needs joint real-analyticity of Z in (phase point, delay) and compactness of the closed patch × one period. Both hold on the paper's analytic chart, but the step should be said explicitly. Verdict unaffected.
2. **columns Lemma 11 uses ν < 5 essentially.** In the n = 6 control, D and G change sign and p_ℓ(E,0) becomes positive near the edge. The class 1 < k < 7/2 (5/2 < ν < 5) is exactly what the barrier needs. The lemma is an edge statement only, and the paper says so.
3. **columns Thm 10.** The push exponent σ₀ = 2k/(2k+1) is attained by a block swap, so improving Thm 10 needs a different argument.
4. **slow_band Thm 15.** The magnitude step must use \|B\|, which is fine as written. The threshold 97/100 has slack: the same bookkeeping reaches 29/30.
5. **slow_band Thm 6.** N > 3/2 suffices.
6. Several constants have slack (relay d = 2M+12, the M+4 cost, the cubic first-variation bound). None is tight enough to matter.

---

## 7. Bottom line

**(1) Are relay Thms 1, 2, 10 and feedback_window Thm 1 now sealed unconditionally?**
**No, not by this audit.** What this audit seals is the load-bearing, structure-only *foundation*:
* relay: §2 polynomial flow bounds, (rough) and the bounded Volterra correction; all of §3 (Lemma 3 (osc) and (HS), (mix), time-weight items 1–2 and the tail integrals); the final block summation and the (HS)/(rough) split of Lemma 6; Lemma 7 with 𝓔(s) and the O_N(T^{−N}) γ-averaging; (linear);
* physical_echo: App. A, App. B and Lemma 3.

Each of these `holds`, and none uses (S) or any spectral or embedded-mode exclusion. These inputs are therefore no longer an open condition for the four theorems.

The theorems themselves also rest on steps outside this audit's assigned scope, and those are `unchecked` here:
* in relay: the high-band inverse (inverse), Lemmas 4–5, the rest of the Lemma 6 bootstrap, §6 (two transfers), Prop 8, Lemma 9, and the bodies of Thms 1, 2 and 10;
* in feedback_window: the main paper (Thm 2, Cor 4, Lemma 6, Props 7–8, §§6–10).

So relay Thms 1, 2, 10 and feedback_window Thm 1 are **`unchecked` beyond their sealed foundation inputs**, not sealed unconditionally. Nothing found here argues against them.

**(2) Which results in columns and slow_band hold unconditionally (without (S) or any other unverified hypothesis)?**
* **columns, all numbered results hold:** Thm 1 (with Lemmas 2–6), Cor 7, Prop 8, Cor 9, Thm 10, **Lemma 11** (the radial-edge period sign, including the vacuum corner, for all 1 < k < 7/2), Cor 12, and Appendices A–B. The disproof of (U) on the small C¹ ball needs no spectral hypothesis.
* **slow_band, holding unconditionally:** Thm 1, Lemmas 2–5, Thm 6, Cor 7 (as an implication from its stated rate hypothesis), Thm 8, Lemmas 9–10, Cor 11, Thm 12 parts (24)–(25), Thm 14, Thm 16, and App. A.
* **slow_band, holding conditional on named input (S)** (1−M(z) invertible on X for Im z ≥ 0, unverified): Thm 12 part (26), Prop 13 (also under its stated hypotheses), and Thm 15.
* Nothing audited is `false`, and no `major gap` or `repairable gap` was found.
