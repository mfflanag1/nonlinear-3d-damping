# Independent hostile audit: "Rare stellar excursions and signed work" (radial-trace-review.zip)

* **Object.** `recurrence/radial_trace/radial-trace-review.zip`, pinned SHA-256
  `108eeb90b0ec98243776ddf883e0aa658036a2ab18c87310a4c29276d80edb8b` (verified at start and end).
* **Auditor.** Claude (Opus 5.5) in Claude Code, single agent, no subagents, no network. Date: 16 December 2026.
* **Workspace.** This directory only. The originals, sibling `recurrence/` directories, git state and registries
  were left untouched (§1).
* **Vocabulary.** Verdicts: `holds` | `holds conditional on named input` | `repairable gap` | `major gap` | `false` | `unchecked`.
  Depth tags:
  * **R**: proof re-derived by hand, step by step.
  * **N**: independently tested numerically or symbolically, with negative controls that must fail.
  * **S**: structure and key estimates checked, but not every constant re-derived.
  * **E**: rests on an external imported input whose statement was checked but whose proof was not audited.

---

## 0. Summary

No result in the paper is `false`, and I found no `major gap` or `repairable gap`. Every global statement depends on one
imported input. That input is equation (6) = `\eqref{old}`: the global speed bound, the radius growth, field convergence,
`ℓ ≤ MR*`, `E∞ ≤ e0 + ℓ/(2R*²)`, and `Σ osc E ≲ (Aℓ)^{-1/8}`. It is quoted verbatim from Theorem 12 of the companion
paper `inputs/work.tex`. That theorem is stated there under the force budget alone, with no series condition. I checked
the statement and skimmed the start of its proof, but I did not audit it.

Theorems 10, 14 and 17–18 and Corollary 15 are correct implications. Their confinement conclusions, however, need
hypotheses that the critical budget does not supply: decay of α_N, β_N or γ_N, a summable or small signed current, and
a small transition term. The paper says so itself (§12, STATUS "Outstanding").

Eight independent test scripts, plus one diagnostic, finish with **232 positive checks passing and 63 of 63 negative
controls detected**. Every run-1 failure is disclosed in §6 with its cause. The shipped `verify/reproduce.sh` passes on
a disposable copy: 12 byte-exact logs and 3 warning-free PDF text matches.

---

## 1. Integrity, isolation and compute hygiene

| Check | Result | Evidence |
| --- | --- | --- |
| Zip SHA-256 at start | match, 1,756,732 bytes, mtime Dec 16 10:50:54 | `logs/sha_start.log` |
| Zip SHA-256 before the repro unzip and at end | match | `logs/sha_pre_repro.log`, `logs/sha_end.log` |
| Zip entries: no symlinks, absolute paths or `..` | none (the one grep hit was the `Archive:` header line) | `logs/zip_listing.log` |
| Clean read-only extraction `extract/` (`chmod -R a-w`) | `PACKAGE.sha256` 12/12 OK, `verify/SHA256SUMS` 26/26 OK; every file covered by a manifest; 0 symlinks; re-verified OK at end; no file modified | `logs/manifests_extract.log` |
| Original `radial_trace/` tree (43 files) | byte-identical start vs end; no file newer than audit start | `logs/radial_trace_tree_{start,end}.sha256` |
| git status of repo root `nonlinear_3d_damping` | identical start vs end (4 untracked entries, unchanged) | `logs/git_status_{start,end}.log` |
| Symlinks in audit directory | 0 | end check |
| `reproduce.sh` scratch | `../work/radial_trace` resolved to `<audit>/work/radial_trace/check.d0HU1MRI` (inside the audit dir). The pre-existing `recurrence/work/radial_trace` (born 09:48 local, last modified 10:51 local, before the audit started) was not touched | §5 below |
| `TMPDIR`, `TEXMFVAR`, `TEXMFCACHE` | pre-set to `<audit>/tmp/...` (reproduce.sh then sets `TMPDIR` to its own scratch) | `logs/reproduce.log` |
| Python hygiene | every script ran through `tests/run.sh`: refuses to start if another audit script is running, `nice -n 10`, all five thread variables set to 1, `PYTHONDONTWRITEBYTECODE=1`, `/Users/maxf/miniforge3/bin/python3 -B -I`. Start and end timestamps in each log show no overlap. No `__pycache__` or `.pyc` anywhere | `tests/run.sh`, footer of every `logs/t*.log` |
| No network, no subagents, no git or registry edits | complied | none |

**Disclosed deviations (all minor):**

1. **Interpreter wrapper for `reproduce.sh`.** `reproduce.sh` runs its scripts through `tests/py_isolated.sh`
   (`RADIAL_TRACE_PYTHON`). The wrapper uses `-B -I -W error`, but must re-insert the script's own directory into
   `sys.path`, because the shipped scripts do `from star import Star` and `-I` would otherwise block that import. The
   resulting flags were recorded (`logs/wrapper_flags.log`: isolated=1, dont_write_bytecode=1, warnings=['error']).
2. **One unnice'd helper run.** A single `python3 -B -I` call was used as a text-substitution helper to rewrite one
   block of `tests/t04_*.py`. It did no numerics, ran under 1 s and overlapped nothing, but it ran without `nice` and
   without the thread variables. All later edits used the editor.
3. **Sibling names printed.** Two shell listings meant to confirm that no `../work` was created outside the audit dir
   printed the *names* (and a few file names) of sibling `recurrence/` entries, including `recurrence/work/single_orbit/*`.
   No sibling file was opened or read, and no prior audit report was read.

## 2. Method and blind order

1. I read `extract/paper/main.tex` in full (lines 1–2422) and re-derived the arguments by hand. Notes were saved in
   `notes/blind_reading_notes.md` before any other package file was opened (`logs/reading_order.log`, 17:13:07Z). Before
   writing my own tests I looked only at the side-effect structure and the imports of `reproduce.sh` and `verify/*.py`.
2. I wrote and ran the independent tests T01–T08 (§6). The package's scripts were never used as a reference.
3. I then ran `reproduce.sh` on `repro/`, a fresh unzip of the pinned archive.
4. Only after that did I open STATUS, HANDOFF, DEPENDENCIES, CONTRACT and AUDIT (logged at 17:48:49Z), plus the
   statement of [work, Thm 12]. I did not read the bodies of the shipped `verify/*.py` beyond a grep for
   file, network and process side effects, which found none.

Equation numbers in the compiled PDF (from the rebuilt `.aux`, `logs/label_map.log`):

* (1) budget; (6) old; (7) slab; (8) onecell; (9) manycell; (12) avg; (13)–(14) chart; (15) error; (20) residual; (23) clock
* (36) every; (37) timep; (38)–(41) reading, readavg, rearrange, loc; (42) arith; (43) mean
* (44)–(48) thin, instant, prediction, root, current; (49) scalarbound; (50) smallimpact
* (51) drift1; (52) drift2; (53) oneclock; (54) less; (55) chain; (56) sample; (57) oneact

The prompt's "(51)–(52) and (57)" are therefore drift1, drift2 and oneact.

**Labelling note.** The audit prompt's "Corollary 15's L^p (p>2) annular sufficiency" is the remark (37) `timep` right
after Theorem 10. Corollary 15 is the temporal Fourier projection test. Both are reviewed below.

---

## 3. Verdict table

| Result | Verdict | Depth | Main evidence |
| --- | --- | --- | --- |
| (6) imported [work, Thm 12] | `unchecked` (imported; statement matches the source verbatim; the source theorem uses the budget only, no series condition) | E | `extract/inputs/work.tex`, Thm 12 `positive` |
| Lemma 3 (short cell, mass-step primitive, (8)–(9)) | `holds` | R N | T01 (λ, σ = √λ, K^{5/8}D^{3/4}R^{-1/4}, dividing radius); T02 (compact primitive, a.e. chain rule; non-even kernel control) |
| Lemma 4 (two-torus coincidences) | `holds` | R N | T02: measured |{K ≥ 2}| = (8–13)·η²/(Pλ³); P-slope −1.08 to −1.17; η-slope 2.00 |
| Lemma 5 (pairs; lifted integer vs total hits; two-label term) | `holds` | R N | T02 Hölder chain and ∫min(1, A/u³) = 1.5A^{1/3}; two controls |
| Theorem 2 (signed accumulation (rad), (all)) | `holds conditional on named input` (6) (speed bound; the one-window version needs only bounded speeds) | R N | T01 shell and cap ledger, crossovers, 4/33 and 1/14 |
| Theorem 1 (O(A^{-5/4}) area on every slice incl. occupied diameter trace; O(A^{-9/4}) volume; moments p < 27/8; maximal radius) | `holds conditional on named input` (6) | R N | T01; finite-time transfer of strict excursions re-derived (§4.1) |
| Corollary 6 | `holds conditional on named input` (6) | R N | T01 (A^{-5/33}, A^{-9/56}) |
| Proposition 7 (K(t) ≳ t^{5/8}) | `holds conditional on named input` (6); the geometric condition is a hypothesis of the statement | R N | T01 (5/8; 9/4 → 9/8 control) |
| Proposition 8 | `holds conditional on named input` (6) | R | none |
| Theorem 9 (comparison: moment equations to order 2, both powers in one window, residual ≍ εd) | `holds` | R N S | T03 (real polytropes), T04 (tensors, virial, outer control, period), T01 ledger |
| Proposition 13 (≥ cεd for every bounded-height, bounded-speed realisation) | `holds` | R | analyticity argument; residual scaling in T01 |
| Theorem 10 (annular observation) | `holds conditional on named input` (6) | R N | T05, T01 |
| Remark (37) timep (L^p, p>2 ⇒ summable q_N, whole support incl. ℓ = 0) | `holds conditional on named input` (6) | R N | T01 (α ≲ d^{1/2−1/p}; σ > 2/3) |
| Lemma 11 (signed smoothing, K^{-3/2}) | `holds` | R S N | T05 layer geometry; T01 exponents |
| Lemma 12 (local constancy) | `holds` | R N | T05 (window support and tail, symbol gap, Lagrange extrapolation, constant order) |
| Theorem 14 (β_N ≲ α_N, osc ≲ q_N(β_N)) | `holds conditional on named input` (6) | R N | T06, T01 |
| Corollary 15 (β ≲ γ + P^{-1/6}) | `holds conditional on named input` (6) | R N | T06 (multiplier ≤ πP^{-2/3}; exact decomposition) |
| Theorem 16 (work formula, error O(N^{-1/200}); two-root; scalar current) | `holds conditional on named input` (6) (via Thm 1 for the fast-source mass) | R N | T07 kernels and filter; T08 end-to-end curved-orbit passages on a real polytrope; T01 |
| Theorem 17 (scalar bound (49)) | `holds conditional on named input` (6) | R N | T08 window sum; T01 x^{1/5} and A^{-1/200} |
| Theorem 18 (single drifting clock, (54)–(55)) | `holds conditional on named input` (6); a sound reduction (§4.4) | R N | T08 (G₁′ normalisation on three polytropes, ΔG₁ = current reading end to end, linear-phase drift); T01 matching costs |

---

## 4. Detail by priority target

### 4.1 Rare excursions (Theorems 1–2, Lemmas 3–5, Corollary 6, Propositions 7–8)

**Lemma 3.** The mass step is smoothed by an even kernel at width Δ = λR. The step minus its smoothing has a compact,
bounded primitive in (r − r′)/Δ. T02 confirms that this needs evenness: a shifted kernel leaves Ψ(+∞) = 0.3, which the
test detects.

* **Near-equal radial speeds.** The |u| ≤ 2σ layer has source phase volume ≲ ΔR²σ, giving a cost of KR²λσ. Integration
  by parts on |u| > σ costs KΔ²/σ, both at the endpoints and from the variation of W.
* **Optimisation.** σ = √λ and λ = (D/(√K R³))^{1/2} give K^{5/8}D^{3/4}R^{-1/4}. This is consistent with the crude
  bound KR² at λ = 1/8 (T01; the σ = λ control is detected).
* **Arbitrary subintervals J′ ⊂ J.** These enter only through endpoint terms, which are bounded uniformly. The chain
  rule for the primitive holds almost everywhere. T02 checks it with the crossing points masked; run 1 failed only at
  the jump of ψ, see §6.
* **Variation bound on longer intervals.** The bound uses ∫ℓ/r³ ≤ C + CP from ẇ = ℓ/r³ + F, which is correct.

**Lemma 4.** I re-derived the pigeonhole/continued-fraction argument with both torus variables (β, α) kept.

* The case P|δ| ≥ 1 forces K ≲ Pη, a contradiction. Otherwise |δ| ≲ η/(qλP) and dist(β, Z/q) ≲ η/(qλ).
* Summing over q ≤ C/λ gives Cη²/(Pλ³).
* **Measured independently (T02).** On a jittered α grid (2^17 points) with exact interval sweeps, the measure of
  {K ≥ 2} scales like P^{-1.08…-1.17} and like η^{2.00}. The constant is 8–13 across λ ∈ [0.07, 0.3].
* **Controls.** Single meetings (K ≥ 1) do not decay in P, as the paper remarks. A sharper fake bound η²/(P²λ³) is
  violated: the ratio grows ×3.2–3.6 from P = 50 to 200.

**Lemma 5.**

* When the angular error is small (prediction error < 1/4), the true and the predicted hit share the same lifted
  integer. Otherwise the total-hit count is used. Both branches were checked.
* The two-label (area-dependent) term uses the Jacobian 1/x₁ of (θ₂, x₂) → (β, α) and ∫min(m, A/ℓ³)dℓ ≲ mA^{1/3}.
* T02 shows that the Hölder step Σ D^{3/4}m ≤ (ΣD²)^{3/8}(Σm)^{1/4}(Σm²)^{3/8} holds in 20,000 random trials. Dropping
  the (Σm)^{1/4} factor is false: the random search finds a ratio of 1.107, and equal cells give n versus n^{7/8}.

**Small-shell cap before summing in radius (§5).** The three terms d^{3/8}L^{1/8}, d^{3/16}L^{-7/16} and
X^{1/8}L^{β/4−1/16} are each capped by min(L², L^{-1/4}) before the sum over L. This gives the crossovers
d^{1/13}, X^{2/33}→X^{4/33} and X^{-2/7}→X^{1/14}, including the edge cases (T01, exact rationals). Omitting the cap on
the second term leaves d^{-1/4}, which is detected. With X = d^{5/2+2β}/m this gives (A^{-5/4}/m)^{4/33} and
(A^{-9/4}/m)^{1/14}, hence the A^{-5/4} area and the A^{-9/4} volume in Theorem 1.

**Theorem 1 and the occupied diameter trace.** A label in H_A(b₁) with ℓ > 0 has V_A ≥ b₂ − a, because
(6) gives E∞ ≤ e₀/2 < a < b₂ < b₁. Theorem 2 then forces m ≲ A^{-5/4}.

At ℓ = 0, the strict excursion sup_{s≥A} E > b₁ is attained at a *finite* time. Adding a transverse √ℓ_j/r at
launch keeps it strict for large j by continuous dependence at that fixed time. Fatou is applied only afterwards, with
|S∖S_{ℓj}| → 0 subtracted. For the occupied trace the area approximation follows from continuity of the launch
density. The paper correctly warns that a uniform return time is not available at ℓ = 0. This is sound.

**Moments.** r > 3R* implies E ≥ e₀/3. The outer moment is O(t^{-9/4+2p/3}), so p < 27/8. The maximal-radius tails
L^{-27/8} and L^{-15/8} follow because a first visit needs time ≳ L^{3/2} (T01).

**Propositions 7–8.** The clipped energy is Lipschitz along the neighbour curves. A neighbour area cδ² against
Ct^{-5/4} gives K ≳ t^{5/8}. The determinant of u → (E, θ) is x(E, ℓ) (T01, with a control). Proposition 8 follows by
Fubini and the mean-value theorem. These hold under their stated hypotheses; the paper does not claim them from the
budget alone.

### 4.2 Moment-equation obstruction (Theorem 9, Proposition 13)

All checks below were run on real Lane–Emden polytropes n = k + 3/2 with k ∈ {1.5, 2, 3}, units G = 1, ρ_c = 1/(4π).

* **Chart claims (T03).** B″ > 0 and B‴ < 0 on (0, 3R*] for all three stars. T(E, 0) is strictly increasing
  on the interior band, and T → π/√g(0) as E → U_c.
* **Kick law (T03).**
  * Direct ODE passage through the pulse εd²χ((t−s)/d)Ψ(Y/d) gives E⁺ − E + κd²q = O(d⁴), with measured log-slope 4.00
    at z = 0 and at z = 0.5. Also q_out − q = O(d²), log-slope 2.00. Here κ = 2εu².
  * A non-even χ breaks the law at order d² (detected).
* **Discrete quadratic form (T03).** The symplectic step P′ = P − hκQ, Q′ = Q + hλP′ preserves
  L = κQ² + λP² − hλκQP to 1.5·10⁻¹⁴ over 20,000 steps; forward Euler does not (detected). I re-derived (linear) and
  (linear2) and the exact cancellation of the recentring.
  * **Blind-reading flag withdrawn.** I had noted that the "O(εh⁵)" shift of P should read O(h⁵). It is in fact
    O(εh⁵), as written, because e_{n+1} − e_n = a₀h⁴ with a₀ = O(ε).
* **Impact-parameter period shift (T04).**
  * The paper's divided-difference period formula equals direct radial quadrature to relative ≤ 2·10⁻⁹ at
    ℓ ∈ {0, 10⁻³, 5·10⁻²} and E − U_c ∈ {0.3, 0.7}. Using the local B″/2 instead gives a wrong period (detected).
  * T(E, ℓ) is smooth in ℓ = |L|²: (T(ℓ) − T(0))/ℓ fits a quadratic to 7·10⁻⁸, and T_ℓ = −0.1109 ≠ 0. A √ℓ term is
    rejected by the same fit (detected).
  * The recentred energy e − ℓT_ℓ/T_E restores T(e, 0) to O(ℓ²) (slope 2.00); the wrong sign leaves O(ℓ) (detected).
* **Full train (T03, d = 0.04, 125 pulses).**
  * The synchronised particle gains exactly a₀n*d², ratio 1.000; a nearby particle gains 1.04×.
  * The paper's reduced map (linear)/(linear2) reproduces the full-ODE gains to 10⁻⁶, including a far particle with
    a large elliptic oscillation. Without the T_E feedback the reduced map fails (detected). Without the energy ramp
    there is no sustained gain (detected).
* **Third-moment tensors (T04, sympy).**
  * Tangential divergence C′ + 4C/r; trace (A+5C)′ + 2(A+5C)/r (A+3C is rejected).
  * T_iik = (A+5C)n_k. The H-tensor (A = H, B = H + rH′/2) is divergence-free, while B = H + rH′ is not (detected).
  * The trace density is (r³H)′, and ∫r⁴p_t picks up −(3/2)∫r⁴H.
* **Integrated identities (T04, analytic perturbation of the n = 3.5 star).**
  * I_b = 6∫r²U_b and the W_b formula hold to relative 1.0·10⁻¹⁴ and 8.4·10⁻¹⁴.
  * Virial 3∫p = I″/2 − W holds to 3.1·10⁻¹¹; omitting −∂_t j gives an O(1) residual (detected).
  * ∫Fj = −W′ (3.5·10⁻¹⁶), and ∫(2Fj − ∂_t trΠ) = −W′ − I‴/2 to 3.4·10⁻¹¹. Hence A+5C is compact iff I″ + 2W is constant, which
    Hamiltonian conservation supplies.
  * With the (stress) choice, C vanishes past 2D; without H it has an r⁻⁴ tail (detected).
  * lim A/r = 0, so A = O(r³), while A+3C would leave A = O(r) (detected).
* **Outer controls (T04).** After the (4πρ_c/6)I subtraction, the normalised 2×2 map (I/D³, (W − …)/D⁵) has a
  condition number of about 95–101 for D ∈ {0.2, 0.1, 0.05}. It tends to 4πρ₂D⁵m₄, with ρ₂ = −n/(24π) confirmed.
  Without the subtraction the condition number grows like D⁻² (detected).
* **Residual bookkeeping (T01).** d^{5/2} area and d^{9/2} volume, εd residual, budget compliance, α-exponents
  (4, 11/3, 10/3, 7/3, 4/3), transport errors O(d³) and violating mass d^{2/3}; using D = d^{1/2} is detected.
* **Proposition 13.** A test with Fourier support in |ω| > (1+V₀)|k| pairs nontrivially with χ(s)ΔΨ(y), by
  analyticity of a compactly supported transform. The scaled residual and the d⁴ Jacobian give the d⁻³-weighted L¹
  bound, and summing over d⁻² pulses gives ≥ cεd. This is what proves the "every realisation" lower bound in STATUS.

**Not re-derived constant by constant (S):** nonnegativity of f_d with height error Cε, and the matching upper bound
O(εd) on the total residual. I followed the arguments and found no flaw. The paper itself disclaims sharpness for
exact Vlasov transport and for exterior excursions.

### 4.3 Field-only annular confinement (Theorems 10 and 14, Lemmas 11–12, Corollary 15, remark (37))

* **Central scaling (R).** The scaled acceleration is dF(t_i+ds, d|y|)·ŷ = O(d²|y|).
* **Division by the free-transport multiplier (T05).**
  * On supp Z one has |ω| ≥ δ and |k| ≤ 2aδ. With 4a(1+V₀) < 1, |ω + v·k| ≥ δ/2 even for |v| ≤ 1+V₀
    (measured minimum 0.52δ). With 4a(1+V₀) = 2.4 the gap closes (detected).
  * The window Φ_K has Fourier support radius ≤ (1/2 + √3/5)aδ ≤ aδ, and |1 − Φ_K| ≤ Cδ²|y|² with C = O(a²).
* **Core cutoff and polynomial interpolation (T05, 2500-digit mpmath).**
  * Extrapolating from p = ⌈30K⌉ equispaced nodes on [−aδ, aδ] to ξ = 2K leaves a remainder far below
    ‖g‖₁(9M₀K)^p/p! ≤ e^{−K}.
  * Σ|ℓ_j| ≤ p(3Kp/(aδ))^{p−1}.
  * The amplification is exp(C₃K log K), with log Σ|ℓ_j|/(K log K) = 226, 204, 193, 186 at K = 3–6: bounded and
    independent of B₁.
  * With p ~ K the extrapolation is O(1) wrong (detected).
* **Order of constants (T05).**
  * For m = ⌈B₁K⌉ the sinc tail is ≤ exp(−2B₁K log K) for all K ≥ K₀(B₁, a) ≈ 17.3B₁/a, so "large K" is genuinely
    needed. With m fixed the tail is only polynomial (detected).
  * B₁ > C₃ + 2 is chosen after C₃, and K = cL/log(2+L) with c = 1/(2C′) gives exp(C′K log K) ≤ e^{L/2} for all L.
    With K = cL this fails (detected). K^{-3/2} ≍ q_N. There is no circularity.
  * Consequence: Theorem 10 is a purely asymptotic statement. With C₃ ≈ 200, K must be of order 10⁴ before the tail
    estimate applies. This is not a gap, since the statement is asymptotic, and HANDOFF says the power errors can be
    very large at accessible times.
* **(rearrange) and (readavg) (T05).** ∫Wg ≤ (sup W + ∫W/(Nd))·sup_{|S|≤Nd}∫_S g held exactly in 240
  random and adversarial cases (maximum ratio 0.674). The readavg weight is bounded with H = O(Nd).
  * **Hostile point confirmed.** The supremum must run over *measurable* (disconnected) time sets, as the theorem
    states. With connected intervals only, the inequality fails by ×22 (detected).
* **Lemma 11 (T05).** Translated balls versus |Y| + a·n ≤ r differ in a layer of volume ~ (4π/3)r|a|², slope 2.00.
  Without the a·n correction the layer is first order, slope 1.00 (detected). The annular split at L = α⁻² gives
  Θ(α^{1/2}); without the L^{-1/4} cap the sum grows with the shell range (detected).
* **Remark (37).** Hölder gives α_N ≲ d^{1/2−1/p}, so L_N ≳ log N and q_N ~ (log log N/log N)^{3/2}, which is summable
  over dyadic N. Theorem 10 then covers the entire support, including the closed diameter trace (ℓ = 0) (T01; p = 3, 4, 10).
* **Theorem 14: signed averaging before the norm (R, T06).** The paper averages the weak transport identities over the
  progression *before* replacing the field by its annular cutoff. This is why Z_J, the norm of the signed mean, appears.
  * β_N ≤ √(C₄′⌈2C₄′⌉)α_N, with constant 7.66.
  * A period-locked same-sign train has β/α = 0.50. On the resonant period, an alternating train gives β/α = 0.042.
  * **Finding (not an error).** Over the full range T ∈ [3, 6], the alternating train still has β/α = 0.142. The cause
    is T = 16/3 ∈ 𝒯, which hits every 4th burst, all of the same sign. The supremum over T ∈ 𝒯 detects coherent
    sub-progressions, and so does the physics: a particle of that period is kicked coherently. Sign alternation
    alone does not make β_N small.
* **Corollary 15 (T06).**
  * Off the projection, |(1/P)Σ_{j<m}e^{ijx}| ≤ πP^{-2/3} for every m ≤ C₄′P (max ratio 2.0 < π).
  * The decomposition Z ≤ √m P⁻¹d⁻³‖Π_T b_J‖ + πP^{-2/3}d⁻³D_J holds exactly on a grid (max ratio 0.35).
  * The off-projection term alone does not bound a coherent train (×3.9, detected). A projection width P⁻¹ breaks the
    multiplier bound (detected).
  * The budget gives β_off² ≤ π²C₀²P^{-1/3} = π²C₀²N^{-1/60}.
  * Caveat (asymptotic only): the projection width P^{-1/3} must exceed the spectral main lobe 2πT/P. That needs
    P ≳ 10³, i.e. N ≳ 10⁶⁰ at P = d^{-1/10}. The run-1 negative control at P = 50 was not discriminating for this
    reason (§6).

### 4.4 Theorems 16, 17 and 18 (§§10–11)

* **Scales (T01).** P = d^{-1/10}, S = d^{24/25}, D = d^{49/50}. Every error term in (46) has exponent ≥ 1/100. The
  binding term is (d/S)^{1/4} = d^{1/100} = N^{-1/200}, and NS²(D/S)⁸ = ND⁸S⁻⁶ = d^{2/25}. D = S or S = d is detected.
* **Two-root formula (T07).** Direct adaptive quadrature of (44), with indicator transitions found by bisection and
  independent of the root formula, equals 1/R(s₋) − 1/R(s₊) to 6·10⁻¹³ for |v| < u.
  * At B = 0 this is exactly 2X·v/(u|X|²) by Vieta (10⁻¹³). The kernel is odd in v, and |K| ≤ (1+|v|/u)/|X|.
  * Applying the root formula with |v| > u gives the wrong answer; the paper uses zero there (detected). Dropping the
    factor 2 is detected.
* **Removing η.** If |X| < 4λS, B ≤ λS, |v| ≤ u_c and 4λ < 1 − u_c/u, both root radii are < S (max 0.912S). With
  4λ = 1.2 a root reaches S (detected). AUDIT.md says this speed-gap condition was added during development; I
  confirm it is necessary.
* **Filter H_D (T07).** With 4 dilates and a Vandermonde solve, ϑ has mass 1 and radial moments of degree 2, 4, 6 below
  10⁻⁴².
  * The decay is |H_D(X/|X|²)| ∝ D⁸|X|⁻⁹ (slope −9.05); a single bump gives D²|X|⁻³ (detected).
  * H_D(X/|X|²) is exactly homogeneous, so ‖W‖₁ = O(D²) and ‖∇W‖₁ = O(D) reduce to finiteness at D = 1: the
    integrals are stable from R = 10 to 20 to 10⁻⁶. With a single bump ‖W‖₁ diverges logarithmically (detected).
  * div(X/|X|²) = 1/|X|² carries no delta mass, so the integration by parts behind (56) is legitimate.
* **C_N is field-only (T07).** ∫W·j_f dX = ∫w(r)r²∂_tF(r)dr agrees to 4·10⁻³ with a particle evaluation. Dropping r²
  is detected. Neither p_A nor c_N carries a hidden dependence on particle coordinates.
* **End-to-end on a real n = 3.5 polytrope (T08).** A curved probe orbit crosses the centre, and the sources move on
  curved orbits in U*. The true first-order work comes from each source's enclosed-mass field, integrated exactly
  between numerically located indicator changes.
  * B = 0: the work equals the root reading with relative error 1.9·10⁻², 5.2·10⁻³, 1.3·10⁻³, 3.3·10⁻⁴ for
    σ = 0.4–0.05 (slope 1.95).
  * B = 0.5σ: same accuracy (slope 1.97).
  * The diameter reading applied at B = 0.5σ is 6–8% wrong and does not decay (detected).
* **G₁′ normalisation (T08).**
  * G₁′(E)·2/u(E, B) = √((E−U_c)/(E−U*(B))) = 1 + g₀B²/(4(E−U_c)): slope 2.0000, coefficient ratio 1.00000. This
    holds on the three polytropes, at two interior energies and at the band energy E = e₀/4 ∈ (e₀/2, 0).
  * End to end: ΔG₁ = G₁′·work equals the unfiltered current reading ΣX·v/|X|², to 3.3·10⁻⁴ inside the star and
    1.7·10⁻⁴ at E = e₀/4.
  * Without the 1/2 the multiplier is 2 (detected). Referencing U(R*) instead of U_c gives multipliers 0.20–0.42 in
    the band (detected).
* **Theorem 17 (T08, T01).** With successive x values in ratio √2,
  Σ min(δ, x^{1/5})[x<1] + min(δ, x^{-1/4})[x≥1] ≤ 31.7·δ log(2/δ), uniformly over offsets and δ ∈ [10⁻⁸, 0.5].
  Without the x^{1/5} small-impact bound the cost is unbounded as ℓ → 0 (detected). (50) gives NdxR₀ ≤ x^{1/5} and
  N^{5/8}D^{3/4}R₀^{-1/4} ≲ x^{1/5} + d^{1/100}.
  * **Why N D_N → 0 makes the transition small.** δ_A ≤ sup_{N≥A}(ND_N)^{2/3} → 0, because a window traversal changes
    energy by ≲ (PD_B)^{2/3} with P = N (Lemma 3).
  * **Under the critical budget alone** one only has δ_A ≤ min(1, C·C₀^{2/3}): bounded, not small.
* **Theorem 18 (R, T08, T01).**
  * **(54):** on a block, the linear phase differs from an admissible φ by C_Λ P^{5/3}N^{-2/3} = C_Λ d^{7/6}. T08
    measures a bounded ratio diff/d^{7/6} (3.2–2.7 for N = 10⁶–10¹⁸). The matching costs C_Λ[NDd^{7/6} + (N/P+P)D²]
    are all ≤ d^{1/100}, and their sum over windows is C A^{-1/200}.
  * **(57):** the Taylor freeze costs Σ_J(PD_J)^{4/3} ≲ Pd². The multiplier error O(d²) is charged against |C_N| ≲ D².
  * **The actual clock is admissible.** Take (ξ, φ) = (1/T(E(t), 0), θ(t)) with Nℓ ≤ 1. Drift1 follows from Lemma 3,
    since (1+t−s)^{5/8}N^{-3/4} ≤ ((1+t−s)/N)^{2/3}. Drift2 needs (t−s)/N ≤ ((t−s)/N)^{2/3} on a window, which holds,
    and fails for ratios above 1 (T01). T(E, ℓ) − T(E, 0) = O(ℓ) (T04).
  * **Cross-window cancellation is legitimate.** G₁ telescopes along the particle, and only one admissible continuous
    clock is used. The absolute value is taken once, on the total, which is what p_A bounds.
  * **Hidden particle dependence.** Λ, x± and the band depend only on the band and the a priori bounds, so there is
    none.
  * **Verdict.** Theorem 18 is a sound standalone *reduction*. Its hypotheses (small p_A and small δ_A) are field-only
    statistics, and its proof is complete, given (6) and the machinery of Theorems 1, 14, 16 and 17, all of which hold.
    It is *not* a confinement theorem under the budget. The paper states: "We have no proof that (53) is small under
    (1) alone."

---

## 5. Reproduction of the shipped checks

`sh verify/reproduce.sh` ran from `repro/` (a fresh unzip of the pinned archive) with:

* `RADIAL_TRACE_PYTHON=tests/py_isolated.sh`;
* `TMPDIR`, `TEXMFVAR`, `TEXMFCACHE` and `TEXMFHOME` inside `tmp/`;
* `nice -n 10` and single-threaded BLAS.

Result: `exit=0` at 17:49:01Z (16 s). Manifests pass before and after. **All 12 logs are byte-identical**
(count, powers, stellar_kick, clock, tensors, outer, cone, smoothing, trains, current, transition, drift). All three PDFs
(main 25 pp, work 20 pp, pulses 19 pp) rebuilt warning-free, with extracted layout text identical to the shipped PDFs.
Full output: `logs/reproduce.log`.

This confirms reproducibility only. The shipped scripts share `star.py` and are author diagnostics. My conclusions rest
on T01–T08, which share no code with them.

## 6. Independent tests (`tests/`, logs in `logs/`)

| Test | Scope | Final result |
| --- | --- | --- |
| T01 `t01_exponent_ledger.py` | Exact-rational exponent ledger: Lemma 3, §§4–5 caps and crossovers, Theorems 1–2, Corollary 6, Propositions 7–8, Theorem 9 α-ledger and residual, Theorem 10, Lemma 11, (39), (37), Theorem 14, Corollary 15, Theorem 16 errors, Theorem 17 x^{1/5} and A^{-1/200}, Theorem 18 errors and drift2 | 105/105 pass, 11/11 controls detected |
| T02 `t02_lemmas_3_4_5.py` | Lemma 3 primitive; Lemma 4 measured coincidence measure; Lemma 5 Hölder, quadrature | 13 pass, 5/5 detected |
| T03 `t03_polytrope_pulse_train.py` | Theorem 9 on real Lane–Emden stars: chart, kick O(d⁴), q_out O(d²), invariant, full train vs reduced map | 27 pass, 4/4 detected |
| T04 `t04_moments_tensors_period.py` | Theorem 9 §§7.2–7.3 tensors and integrated identities; outer control map; period formula and ℓ-shift | 30 pass, 10/10 detected |
| T05 `t05_cone_observe.py` | Theorem 10, Lemmas 11–12: rearrange, window, symbol, Lagrange (mpmath), constant order, layer, annular split | 22 pass, 9/9 detected |
| T06 `t06_trains_fourier.py` | Theorem 14 β vs α (brute-force sup), Corollary 15 multiplier and decomposition | 11 pass, 3/3 detected |
| T07 `t07_kernels_filter.py` (+ `t07b_cn_debug.py`) | Theorems 16–18: root formula vs direct quadrature, η removal, ϑ moments, H_D decay, L¹ finiteness, field-only C_N | 9 pass, 6/6 detected |
| T08 `t08_passage_normalization.py` | End-to-end curved passages, G₁′ normalisation on three polytropes (incl. band energy), Theorem 17 window sum, Theorem 18 phase drift | 15 pass, 15/15 detected |

**Totals:** 232 positive checks pass, 63 of 63 negative controls detected, 0 FAIL, 0 MISSED in the final logs.

**Revisions after a failing or weak first run** (all run-1 logs are kept as `logs/*.run1*.log`):

* **T01** (before its first run): replaced one placeholder control and one trivially true drift2 check.
* **T02 run 1:**
  * (i) The chain-rule check failed only at the jump of ψ (s = 0). The identity holds a.e., so ±2 grid points around
    sign changes are now masked.
  * (ii) An arbitrary "ratio ≤ 3" threshold was replaced by a band criterion (max/min ≤ 4) and a λ-trend check. The
    measured constant is 8–13; the load-bearing evidence is the P and η slopes.
  * (iii) An indexing bug in the fake-bound control was fixed.
* **T03 run 1:** a control assuming that a q₀ = 0.85 particle "does not follow the ramp" was wrong. The reduced map is
  globally elliptic, so that particle follows with a large oscillation (1.51×). It was replaced by a quantitative
  full-ODE vs reduced-map comparison and a no-feedback control.
* **T04 run 1:**
  * An arbitrary cond < 50 threshold (the actual value is about 95–101 and D-independent) was replaced by a stability
    criterion.
  * The ℓ-smoothness and recentring checks at ℓ ≤ 1.6·10⁻³ sat below the 10⁻¹⁰ quadrature noise floor. They were
    moved to larger ℓ with unchanged criteria.
* **T05 run 1:** the annular-split control varied α instead of the shell range. Corrected.
* **T06 run 1:**
  * The expectation "alternating ≤ coherent/5" over all T failed at 3.5×. This led to the T = 16/3 subharmonic finding
    (§4.3); the checks now separate the resonant period from the subharmonic.
  * The Corollary 15 control was not discriminating at P = 50, so P = 1000 is now used.
* **T07 runs 1–2:**
  * A fixed-grid trapezoid produced NaN at B = 0 and under-resolved small B. Replaced by bisection plus adaptive
    quadrature.
  * The C_N identity first differed by 1.5% and then 8%. The diagnostic `t07b` showed this was trapezoid noise
    amplified by a strongly cancelling signed sum; a 4·10⁵ grid brings it to 4·10⁻³.
* **T08 run 1:** everything passed, but the U(R*) control was vacuous below e₀ (the square root was undefined there).
  The band energy e₀/4 was added, where the control is a real test.

## 7. Comparison with the package's own assessment

I agree with STATUS, HANDOFF and AUDIT on scope:

* Rung 7 remains open.
* Theorems 10, 14 and 17–18 are tests whose hypotheses are not derived from the budget. The budget gives only
  α + β + γ = O(1), and "we have no proof that (53) is small".
* Theorem 9 is a non-Vlasov comparison that proves neither sharpness nor escape.
* Every global result leans on [work, Thm 12].

Points this audit adds:

1. **Measurable time sets are necessary.** The measurable-set supremum in α_N is essential; an interval version is
   false by a factor of about 22 (T05).
2. **Sign alternation does not make β_N small.** β_N detects subharmonic same-sign sub-progressions (T06).
3. **Asymptotic regime only.** The constants in Lemma 12 (K ≳ 17B₁/a with B₁ > C₃ + 2, C₃ ≈ 200) and the
   main-lobe condition in Corollary 15 (P ≳ 10³) make Theorems 10, 14 and Corollary 15 purely asymptotic.
4. **End-to-end confirmation of (48) and (57).** On a real polytrope with curved probe and source orbits, the readings
   behind (48) and the change of variable in (57) are reproduced end to end with O(σ²) errors (T08).
5. **Small budget constant does not obviously help.** Under the budget alone δ_A is bounded by C·C₀^{2/3}, which is
   bounded but not small. The paper makes no claim for small C₀, and its constants depend on C₀.

**Minor items (no verdict impact):**

* The audit prompt calls remark (37) "Corollary 15".
* My blind-reading flag on "O(εh⁵)" was withdrawn; it is correct as written (§4.2).

## 8. Bottom line

**Under the critical budget D_N ≤ C₀/N alone**, taking imported input (6) as given (`unchecked` here; it is stated in
the companion paper from the budget alone):

1. **What holds.** The rare-excursion results hold:
   * Theorem 1: O(A^{-5/4}) radial area on every slice, including the occupied diameter trace, and O(A^{-9/4}) phase
     volume of labels ever above b₁ > e₀/2; spatial moments for p < 27/8; maximal-radius tails.
   * Theorem 2 and Corollary 6, with Lemmas 3–5 underneath.
   * Propositions 7–8, under their own hypotheses.
   * Theorem 9 and Proposition 13 hold outright (independent of (6)): any bounded-height, bounded-speed source
     reproducing that field pays ≥ cεN^{-1/2} in transport error.
   * Lemmas 11–12 and the work formula of Theorem 16 (error O(N^{-1/200})) hold.
   * The inequalities of Theorems 10 and 14, Corollary 15 and Theorems 17–18 hold as stated.
2. **What does not follow.** None of these gives permanent confinement or uniform energy convergence of the whole
   support, including ℓ = 0, under the budget alone. Each confinement conclusion needs an extra hypothesis:
   * decay of α_N, β_N or γ_N (e.g. (37), or α_N ≲ exp(−(log N)^σ) with σ > 2/3);
   * Σc_N < ∞ with small δ_A; or
   * small p_A with small δ_A.

   The budget supplies only bounded versions of these. **Rung 7 is not settled by this paper.**
3. **Theorem 18.** It is a **sound standalone reduction**: correct, with no hidden dependence on particle coordinates.
   Its normalisation G₁′(E) = √(2(E−U_c))/2 is exact up to 1 + O(B²) = 1 + O(d²). The clock-matching cost is summable
   (C A^{-1/200}), and cross-window cancellation is legitimate through a single admissible continuous phase. It reduces
   confinement to two field-only quantities (p_A and δ_A), conditional on (6). It is not an unconditional confinement
   result, and the paper does not claim one.
