# Independent hostile audit: `single-orbit-review.zip`

16 December 2026 · Auditor: Claude Opus 5.5 (Claude Code), working alone (no subagents, no network) · Input SHA-256 `2fa4e6573b3dab75aafd45463cf1894e2690a777e6bbf5616fb7582366b89487`

This is a local, internal mathematical audit. It is not external validation, does not certify the manuscripts as a whole, and makes no priority claims. Nothing here was sent anywhere. Git and registries were not touched.

---

## Summary

* **One false statement in the proofs Codex is building on.** folds §11 asserts a *single-valued* primitive `B_J` with `dB_J = w dr − (i−J) dθ` on the annular chart, and says "periods vanish by the area formula" (`folds/main.tex:1766–1781`). That is false. The area formula makes `w dr − i dθ` exact, but the extra term `J dθ` leaves a period of **2πJ ≠ 0**. Test `t01` confirms this to within 4.1×10⁻⁶ in a real stellar-type potential. Theorem 14 uses the same device: "This holds regardless of exits by intervening paths" (`folds/main.tex:2199`). For particles that leave the chart, the lifted tilted action can jump by ±2πJ between neighbouring starts. A toy flow in `t01` shows this.
* **The conclusions survive.** I give a repair (§4.3) that needs no single-valued `B_J`. The cost-minus-primitive function takes values in a lattice `κ₀ + 2πJℤ`. Running the open/closed argument only on the set of starts that share the minimizers' lattice value restores the conclusions of Theorem 11 and Theorem 14. The verdict is therefore **repairable gap** for Thm 11 and Thm 14, not major. Corollary 15 inherits it only through Thm 14.
* **Everything else I checked holds, with stated depth.** This covers:
  - folds Thm 1, the §7 exponent ledger, the Riccati and virial identities, the hole-removal/winding identity for curves with many turns, and Cor 15's Lyapunov/compactness step;
  - visits' all-time energy estimate;
  - the clocks ledger ε^(−7/6)L^(−5/2);
  - the paper's Plummer, torus and Beta-function formulae.

  I found no counterexample and no further sign or quantifier errors, apart from the wording defects listed in §4.4.
* **Prompt numbering does not match the PDF** (§3). The audit follows the PDF numbering.

The full bottom line is in §9.

---

## 1. Integrity and isolation log

| Check | Result | Log |
|---|---|---|
| Zip SHA-256 at start (`Wed Dec 16 20:02:35 UTC 2026`) | `2fa4e657…89487`, **match** | `logs/sha_start.log` |
| Zip listing (59 entries; no absolute or `..` paths) | clean | `logs/zip_listing.log` |
| Clean extraction to `extract/`, then `chmod -R a-w` | done; 0 symlinks | `logs/symlinks_extract.log` |
| `PACKAGE.sha256` (16 entries) on `extract/` | all OK | `logs/package_sha256_check.log` |
| `verify/SHA256SUMS` (42 entries) on `extract/` | all OK | `logs/verify_sha256sums_check.log` |
| Every extracted file is covered by one of the two manifests (except `PACKAGE.sha256` itself) | yes | `tmp/all_files.txt`, `tmp/*_names.txt` |
| `reproduce.sh` and `verify/*.py` imports scanned before running | numpy/scipy/sympy/mpmath plus a sibling `orbits` import only; no network, subprocess or file writes in the Python; the shell script writes only to `$PWD/../work/single_orbit` | n/a |
| `sh verify/reproduce.sh` run on the disposable copy `repro/` | **PASS**: pins, 14 byte-exact logs, 5 warning-free PDF text matches; 23.8 s | `logs/reproduce.log` |
| Scratch location | `repro/../work` = `independent_audit_single_orbit_20261216/work/` (inside the audit dir); `TMPDIR`, `TEXMFVAR` and `TEXMFCACHE` were preset under `tmp/` | n/a |
| Python used by `reproduce.sh` | `tmp/py_wrapper.sh` → `python3 -B -E -s` | n/a |
| Zip SHA-256 at end (`Wed Dec 16 20:51:10 UTC 2026`) | **match**; extracted manifests re-verified OK | `logs/sha_end.log` |
| Symlinks anywhere in the audit dir at end | 0 | `logs/symlinks_end.log` |
| Writes outside the audit dir | none by this audit | n/a |

Notes on the table:

* **Why the wrapper uses `-E -s` instead of `-I`.** The package's scripts import the sibling module `orbits`, and `-I` would drop the script directory from the import path. The wrapper ran only on the disposable copy, from inside the audit dir.
* **Sibling changes.** During the audit, `recurrence/return_cost/` and `recurrence/work/return_cost/` gained newer timestamps. That is the concurrent Codex run the prompt mentions. I did not open or touch them.
* **Compute hygiene.** All my own Python ran strictly one script at a time via `tests/run_one.sh`, under `nice -n 10`, with all five thread variables set to 1, `PYTHONDONTWRITEBYTECODE=1`, and `/Users/maxf/miniforge3/bin/python3 -B -I`. Short debugging runs in `tmp/dbg/` used the same interpreter flags and limits. No two runs overlapped.

## 2. Method

**Blind order.** I read all five TeX manuscripts in full (folds 2423 lines, visits 1332, periods 1437, clocks 596, paper 1092) before opening `STATUS.md`, `HANDOFF.md`, `DEPENDENCIES.md`, `notes/CONTRACT.md` and `verify/AUDIT.md`. I opened those only after I had written my own tests and formed my main finding. I did **not** read any `verify/*_REVIEW.md` (prior internal audit reports), the `parallel/` notes, or any other `recurrence/` directory. I did not read the bodies of `verify/*.py`; I scanned only their imports and I/O for isolation.

**Verdicts** use only: `holds` · `holds conditional on named input` · `repairable gap` · `major gap` · `false` · `unchecked`.

**Depth tags** (the prompt does not define them, so I define them here):

* **R**: read line by line in this audit, with the key steps re-derived by hand.
* **N**: independently computed or checked, numerically or symbolically, in `tests/`, with a working negative control.
* **S**: read for statement and proof structure during the full blind pass; individual estimates were not re-derived. "holds (S)" means no defect was found at that depth, not that the step is certified.
* **E**: established only by the package's own executable checks (`reproduce.sh`).

## 3. Theorem numbering: prompt vs PDF

The prompt calls folds Theorems 11 and 14 "near-return product and open-class defect". The PDF (24 pp., numbering confirmed from `pdftotext`) numbers them differently:

* Thm 11 (`full`) is the **radial streaming energy** maximum K(t) < K(0), in §11.
* Thm 14 (`wind`) contains the coarea bound, the windbound ‖g(t)−g_in‖_{L∞(D)} ≥ a₀/(1+|t|), and the **product** Δ(t)‖∇₂g(t)‖² ≥ a₁.
* The open-class derivative defect is Thm 2 (`fold`) / Thm 7 (`mass`).

I audited every item the prompt describes under its PDF number.

## 4. Principal finding: the primitive `B_J` is not single-valued

### 4.1 Statement in the manuscript

`folds/main.tex:1763–1781` (proof of Thm 11, "Every path has small excess"):

> On the whole unshifted annular chart use the single-valued primitive `B_J` given by `dB_J = w dr − (i−J) dθ`. Periods vanish by the area formula. … adding σB_J at launch and subtracting it at the end. This is defined even if the path exits the chart in between … This comparison has no ambiguity between disconnected sets of paths staying in the chart.

`folds/main.tex:2192–2199` (proof of Thm 14) reuses it:

> Use the physical action comparison in Section 11 … the cost difference is the signed integral over a terminal subarc of (i−j₀)dθ. Indeed (j₀−J)dθ has a periodic primitive. **This holds regardless of exits by intervening paths.**

`DEPENDENCIES.md` item 5 confirms that Thm 14 needs "the physical primitive identity also used in §11". `verify/AUDIT.md` also says the terminal geometry "needs a common physical action even between disconnected parts of a circle".

### 4.2 Why it is false — verdict: **false as stated** (R, N)

The action-angle map is symplectic (`dr∧dw = dθ∧di`; `t02(f)` checks the area element to 10⁻⁷). So `w dr − i dθ` is closed. Its period around the annulus is ∮w dr − ∮i dθ = 2πi − 2πi = 0, so it is exact. That is what the area formula gives.

But `w dr − (i−J) dθ = (w dr − i dθ) + J dθ`. Its period around the annulus is therefore **2πJ ≠ 0** (J is bounded below on the chart). No single-valued `B_J` exists. The paper also cannot evaluate `B_J` at the start and end of a path that "exits the chart in between" without choosing a lift of θ along that path.

* **`t01` part 1** works in the Plummer-plus-centrifugal potential V(r) = −(1+r²)^(−1/2) + ℓ/(2r²) with ℓ = 0.3. The period of `w dr − (i−J₀)dθ` is 0.553152 against 2πJ₀ = 0.553154. This holds on the J₀ oval, on another oval, and on a wiggly loop (relative deviation ≤ 4.1×10⁻⁶). The control `w dr − i dθ` has period ≤ 2.3×10⁻⁶.
* **`t01` part 2** is a toy Hamiltonian flow in a harmonic chart. The launch oval is translated around a square loop, so every particle returns to its own start and every terminal-arc integral of (i−j₀)dθ is zero. The physical action is continuous (jumps ≤ 4×10⁻¹³). Yet the lifted tilted cost `P − J·lift` jumps by exactly **±2πJ** at the two starts whose paths sweep across the chart centre.

The mechanism transfers to the real problem. The planar lift of θ around the chart centre (the circular orbit at that ℓ) is continuous in the start x, except where a path of the family passes through the centre. A one-parameter family over [0,T] generically does so at isolated (x,t) once paths leave the chart. Between two in-chart starts the paper's identity "cost difference = terminal subarc integral" is then off by 2πJ·k, where k is the signed number of such passages.

### 4.3 Repair — consequence: **repairable gap** for Thm 11 and Thm 14 (R)

The jump is a multiple of 2πJ, while the quantities the arguments control are small. That makes a lattice argument possible.

**Setup.**

1. Define the lifted physical cost 𝒞(x) with the planar argument around the chart centre. It is defined and continuous on the open set A of starts whose paths avoid the centre on [0,T].
2. Along A, 𝒞 has differential σ(i_T−J)dθ_T, by endpoint variation; the chart is not needed for this.
3. On U ⊂ A (starts whose paths stay in the tube) it equals the tilted cost.
4. Let Π be a primitive of (i−J)dθ, equivalently of (i−j₀)dθ, along the terminal curve Γ.
5. Then κ(x) = 𝒞(x) − Π(z_T(x)) is locally constant on A and takes values in κ₀ + 2πJℤ.

**Theorem 14, staying case.**

1. Γ lies in the tube. If its θ-degree is not 1, then ∮_Γ(i−j₀)dθ = ∮_Γ w dr − 2πJ·deg = 2πJ(1−deg), using the Poincaré invariant. One of the two subarcs between any same-angle pair then has |integral| ≥ πJ, and the desired lower bound holds outright.
2. If the degree is 1, Π is single-valued. Suppose every same-angle pair (in-tube start, minimizer) has subarc integral ≤ α < min(a₂, πJ).
3. Two minimizers at the same angle have equal cost, so their κ values differ by at most α. Hence they are equal.
4. Limits of minimizers are minimizers, and A is open. So θ ↦ κ(minimizer at θ) is locally constant, hence constant, say κ*.
5. On U* = {x ∈ U : κ(x) = κ*}, the excess equals the subarc integral, so it is ≤ α. That gives the strict-interior margin, which makes U* closed. U* is also open and nonempty.
6. So U* is the whole circle. The excluded start then has excess ≥ a₂ > α: contradiction.

This recovers the paper's conclusion, and equation (arc), without a single-valued `B_J`.

**§11 (Thm 11).**

1. The terminal curve is the explicit shifted oval. Its degree is 1, since it is homotopic in the collar to the unshifted oval via (r, w + s·h_T(r)).
2. Π is single-valued on it, because ∮(i−J)dθ = ∮h_T dr = 0.
3. Same-angle points differ in Π by O(ε^{4/3}) (paper, lines 1783–1796).
4. Then F(θ) = P(θ) − Π̃(θ) is continuous up to O(ε^{4/3}) and takes values in a single class of the lattice.
5. The open/closed argument on U* goes through as above and gives the excess bound Cε^{4/3} for every path.

The repair uses only facts proved in the paper, but **it is not in the manuscript and must be written in**. The sentences at lines 1766–1781 and 2199 should be replaced: "periods vanish" is wrong, and "regardless of exits" is unjustified as written.

### 4.4 Related minor items

* **m1** (`folds/main.tex:2246`), wording: "w dr − (i−j₀)dθ is exact there". On the strip (an annulus) this closed form has period ∮_launch w dr = 2πJ, so it is not exact. What is true, and what the text then does, is that its integral vanishes on the null-homologous cycle (curve − n₀·launch oval). `t03` part A checks the resulting identity ∮(i−j₀)dθ = −∫(n − n₀1_launch)dz to 10⁻⁹. It covers curves with 1, 6, 11 and −4 turns with back-tracking, has a consistent orientation sign, and checks that n − n₀1 vanishes off the strip. The negative control (no hole removal) misses by n₀·2πJ.
* **m2**, unaddressed case: in Thm 14 the terminal circle Γ can sit inside the tube with θ-degree ≠ 1 if intermediate paths crossed the chart centre. This is harmless (§4.3 step 1) but the text does not mention it.
* **m3**, not an error: in the clocks paper the choice T = ε^(−1/3)/L is not log-optimal. The constraints would allow T ≈ (ε√L)^(−1/3), giving L^(−25/12) instead of L^(−5/2). The stated horizon is correct.

## 5. Tier 1 verdicts

### 5.1 folds (`folds/main.tex`, 24 pp.)

| Item | Verdict | Depth | Notes |
|---|---|---|---|
| **Thm 1** (`minimum`): Δ(t) > 0 for every t ≠ 0; no exact return even modulo rigid motion | **holds conditional on named input**: visits Thm 1 (`global`) and folds Thm 2 | R | See below. |
| Thm 2 (`fold`), the §2 contradiction setup (exhaustion with n, κ = 1/n, δ₀ ≤ 1/n) | holds conditional on visits Thm 1 and visits §§5–8 | S/R | Quantifiers are coherent; the constants of the exhaustion depend only on the star, 𝒦, I and the box. |
| Uniform bounds (`small`), (`W`) | holds | R | The ‖g − Φ(E⁰,ℓ)‖ term uses bounded energy slopes and the L² bound on V. The phase perturbation δ may be much larger than λ. All late estimates are at scale λ via D ≤ Cλ², so δ enters only through C¹ chart closeness; no ratio λ/δ is assumed. |
| Lemma 3 (`steps`): short maps, O(λ) in value and O(√λ) in derivative; moving-radius crossing count | holds | S | Not re-derived. |
| Lemma 4 (`graphs`) | holds | R | Discrete Aubry–Mather setup with G_xy < 0 in signed coordinates (h₀ = σH(σp), h₀'' = \|u_i\| > 0; `t02(e)`, N). Block interpolation gives \|v̄ − h₀'(p₀)\| ≤ C(√λ + 1/L). Dyadic nesting to λ^(−1/2) gives C√λ log(2/λ). All initial points are minimizers because a closed graph inside an embedded circle is the whole circle, so no chart-exit issue arises here. |
| Lemma 5 (`tight`): virial identity (`vir`), (`adot`), (`virgap`), Riccati (`ric1`) | holds | R + N | Both equalities in (vir) re-derived and checked spectrally (`t02(b)`): first equality to 10⁻¹⁶; second converges at rate O(dJ²) (ratio 16.1 per 4× refinement). Controls (drop w₁'; drop the factor 2) are detected. Limit order is d → 0 after λ → 0, as stated. |
| §5 (weak limit, material identity, harmonic pairing O_b(1/(dt))) | holds | S | n/a |
| Lemma 6 (`compression`): (`ric`), (`log`), (`slope`), (`ms`), entropy ≤ Cλ(1+t), (`initial`) λ^(4/7) | holds | R + N | (ric) and (log) checked symbolically, residual 0; the control with factor 1 instead of 2 is detected (`t02(a)`). The h = λ^(2/7) balance and Y(0) = O(λ^(8/7)) are verified (`t05`). The entropy bound needs no sup bound on z₁. |
| §7 shrinking scales (`terminal`, `Z`, `Zinfo`, `height`) and the contradiction | holds | R + N | Moving-radius Jacobian ∂_x r' = −(t+Θ_x)/Θ_{r'}, so \|∂_x r'\| ≤ Ct, re-derived. Ledger (`t05`): t ≥ cλ^(−7/20); S/\|E₁\| ≤ Ca^(9/16); the three normalized terms decay like a^(5/32) and a^(7/16), a^(1/16), and λ^(3/20); a_min³/λ = λ^(1/5). A numeric scan with a → 0 shows decay. Negative controls fail as they should: t = a/(Mλ) leaves a residual > 1, and M ≤ a^(−1) diverges. |
| Thm 7 (`mass`): lost open set ℒ, appended steps, area identity (`area`) | holds | R | The last-step coordinate change uses σI_* dy − σi dθ, whose period genuinely vanishes (equal enclosed areas; no J term). (area) comes from P_θ = σ(i₊−J₊) integrated over a turn. The missing-area argument uses only area conservation, so particles leaving the chart are correctly allowed. ν is uniform and 𝒟 depends on the launch, as stated. |
| Thm 8 / Cor 9 (direction, ray) | holds | S | n/a |
| Thm 10 (`shear`) and (`rad`) | holds | S | Uses visits' strict comparison plus a linear radiation argument with analytic blow-up of the central Lane–Emden germ. Not re-derived. |
| **Thm 11** (`full`, §§10–11): K(t) < K(0) = e for t ≠ 0 | **repairable gap** (§4) | R + N + S | The sub-steps are below. |
| Cor 12 (`anydelay`) / Cor 13 (`one`) | Cor 12 inherits Thm 11's repairable gap; Cor 13 holds | S | Cor 13 uses minimizers only; no exit issue. |
| **Thm 14** (`wind`): (`coarea`), (`windbound`), (`product`) | **repairable gap** (§4) | R + N | The sub-steps are below. |
| **Cor 15** (`slow`): Δ ≥ c_{in,α}e^(−α\|t\|) | **holds conditional on named input**: Thm 14 (`product`), as repaired | R + N | The sub-steps are below. |

**Thm 1, why it holds.**

* visits Thm 1 gives c(‖g(t)−g⁰‖² + ‖F(t)−F(0)‖²) ≤ D(t) at every time. So Δ = 2D ≥ 0, and Δ(t₁) = 0 forces g(t₁) = g⁰.
* Uniqueness then gives g(nt₁) = g⁰ for all n. Take nt₁ ≥ C/λ and apply Thm 2 with g(0) = g⁰: (open) holds trivially, since ‖·‖_{C¹} = 0 < λ and D_in = 0 < κλ².
* Thm 2 then gives a point of ℬ with ∂_i g ≥ 0. But on ℬ, ∂_i g⁰ = Φ_E(u − V'r_i) < 0, because \|V'\| ≤ Cδ pointwise (\|F⁰−F_*\| = O(δ)) and Φ_E < 0 below the cutoff. Contradiction.
* No future derivative or confinement bound is used.
* Rigid motions: a translated radial field is radial about another centre, and compact nonzero densities have unique centres of mass, so the translation is zero. Rotations act trivially. So F(t) = F(0) up to a rigid motion forces Δ = 0, which is already excluded.

**Thm 11 sub-steps.**

* *Shorter delays and finite t₁* — holds (S).
* *(shiftbound) ‖h_T‖_∞ ≤ Cε^(2/3)* — holds (R + N).
  - Both velocity branches at the prescribed radius force h_T = o(1).
  - Semiconcavity of the last-step value gives σh_T' ≤ C, from the coefficient (w_J/u)².
  - A one-sided slope plus the L² bound gives H³ ≲ ε², so H ≲ ε^(2/3) (`t05`).
  - No derivative bound on h_T is assumed. The one-sided bound is *derived*.
* *"Every path has small excess"* — **repairable gap**: the false single-valued `B_J`, §4. The shifted-oval primitive ∫h_T − [B_J(r,w+h_T) − B_J(r,w)] is fine *locally*: it needs only a local primitive and the bracket is O(ε^(4/3)), since (B_J)_w = −(i−J)θ_w vanishes on the oval.
* *(HJ)*, *monotonicity of j_m* (nodewise max/min exchange, G_xy < 0) and *E_a ∈ [0, Cε^(4/3)]* (prefix replacement, so no ε⁴T accumulation) — hold (R). The step Ė_a ≥ c\|j_m−i\|² − Cε⁴ via Young absorption is verified in `t05`.
* *(costgap)* — holds (R). The constant 64 is re-derived: the J-set measure is ≤ 4D(i), giving ∫\|s\|² ≤ 64∫D².
* *(avira)*, *smoothed commutator*, *mean cancellation* — hold (R + N for the bracket).
  - ∂_i M(us) − u∂_i Ms = −∫ρ'(b)(u(i+b) − u(i))s(i+b)db, checked to 4×10⁻¹⁰ (`t02(c)`).
  - −bρ_d' is a probability density (mass 1.000000000, nonnegative).
  - The first bracket equals aNs + O(d).
  - The mean cancellation ∫[f(i,ℓ) − f(J,ℓ)] = 0 follows from area preservation (R).
* *Endpoints and slow time* — hold (R).
  - Y = o_d(1) at both ends, using the uniform unshifted angle and the O(ε) L¹ change.
  - For εT bounded: direct integration.
  - For εT → ∞: blow-up comparison for Z = Y + ∫E on [0,R], then the limits ε → 0, d → 0, R → ∞ in that order.
* *Radiation via Ns smoothing* — holds (S).
* *Sanity proxy (S)*, `t04`: in a fixed Plummer potential, a radial velocity translate has K(t)/K(0) ≤ 0.749 for all sampled 0.5 ≤ t ≤ 30 (noise σ ≈ 10⁻⁶). The isochronous harmonic control returns exactly: K(π)/K(0) = 0.9989 within noise. This illustrates that the strict maximum needs twist. It does **not** test the self-consistent theorem.

**Thm 14 sub-steps (the prompt's items a–e).**

* **(a) Same lost start for every terminal time** — holds (R). The fixed prefix from §8 gives a margin a₂, and costs are additive, so prefix replacement lowers the cost by ≥ a₂ at any T ≥ t₀. This uses the §8 partition with appended steps.
* **(b) Physical arc length in the coarea integral** — holds (R).
  - Planar coarea at fixed ℓ, with \|g(T) − g_in\| = \|Ψ(J) − g_in\| ≥ c\|i−j₀\| on Γ.
  - Chart derivatives are bounded on 𝒟₁, so \|dθ\| ≤ C ds_phys and the action gap translates into physical length.
  - Height intervals have dy = \|Ψ_J\|dJ.
  - Product: phase volume is dx dv = 4π² dr dw dℓ; Cauchy–Schwarz plus visits Thm 1 gives a₀² ≤ C·Δ·‖∇₂g‖².
* **(c) Winding with many full turns, and hole removal** — holds (R + N). `t03`:
  - Part A: identity to 10⁻⁹ for up to 11 turns with back-tracking (\|n\| up to 16).
  - Part B: \|n\| ≤ Lip·T/(2π) + 3 for a twist flow, while max\|n\| grows 1 → 8 as T goes 5 → 40, so no T-independent bound exists (negative control). The pointwise bound \|d arg(z_x − ζ)/dt\| ≤ Lip is verified.
  - The uniform Lipschitz constant needs a uniform density bound. This is available: visits §2 proves a time-uniform speed bound (speed grows only on inward legs, by at most the integral of a time-independent integrable majorant, and at an inward turning point ℓ/r² ≤ M(r)/r). That gives ρ ≤ ‖g‖_∞·\|B_{V_max}\| (R).
* **(d) Jacobian, signed mixed derivative, actual particles vs selected minimizers** — the Jacobian and sign hold (R + N; `t02(e,f)`). The distinction "later trajectory can leave the stellar chart" is exactly where the `B_J` claim fails: **repairable gap**, §4.3.
* **(e) Primitive identities of §§4–7, limit order, phase error ≫ potential error, log compression** — hold (see the Lemma 5, Lemma 6 and §7 rows).

**Cor 15 sub-steps.**

* Matrix bound (`matrix`), argued by contradiction: empirical time measures on the compactified base (s = 1/r, w, ℓ, n) converge weakly to an invariant measure of the projectivized stellar flow with ∫n·An ≥ γ. Re-derived (R):
  - Poincaré recurrence applies.
  - Recurrent base orbits are periodic (parabolic monodromy: unit multiplier and det 1), circular (elliptic, because 4πρ_* + U_*'/r > 0), or at s = 0 (shear [[0,1],[0,0]]). All have zero Lyapunov exponent.
  - Birkhoff plus bounded convergence therefore contradict the positive mean.
* r ≥ r₀ comes from the uniform speed bound at positive ℓ.
* Det 1 gives the same norm for the inverse, so ‖∇₂g(t)‖ ≤ C_γe^(γ\|t\|).
* γ = α/2 in (product) gives e^(−α\|t\|). The control γ = α fails (`t05`, N).
* The launch threshold depends on α through γ, as stated. The waiting time C/λ comes from Thm 14, and the window [1, C/λ] is handled by continuity plus Thm 1.
* Confinement on that horizon is not needed, because the speed bound holds for all time.
* One input was not re-derived: the uniform-in-time smallness of ∫\|F_r(t,r(t)) − F_*'(r(t))\| on unit intervals along paths, the "sampling proof of Lemma 3" (S).

### 5.2 visits (`visits/main.tex`, 13 pp.)

| Item | Verdict | Depth | Notes |
|---|---|---|---|
| **Thm 1 (`global`)**: all-time energy estimate c(‖g−g⁰‖² + ‖F(t)−F(0)‖²) ≤ D(t) ≤ Cλ² | holds | R + N | Re-derived: ∫d = ∫E_*u = D = −∫Vu + ½‖B‖²; the X-norm bookkeeping is checked by hand. The strict bound (`strict`) uses the Antonov-type identity 𝒟²(rw) = −(4πρ_* + U_*'/r)rw, checked symbolically for an arbitrary radial U (`t02(d)`; dropping U'/r is detected), with ξ = min U_*'/r/(4πρ_* + U_*'/r) > 0. The bootstrap "continuity from zero" is valid because D(0) = D_in and the estimate holds while D is small. |
| (`excl`): near-minima separated by < τ or > c_τ/b, b = ‖F(0)−F_*‖_∞ | holds | S | The contrary sequence (`contrary`) T ≥ τ, bT → 0 splits into the nonzero weak limit (§6) and the fine scale (§7). The test q = ψ1_{w>0}v₀ has ‖q‖_{C¹} ≤ Cb/λ, and the error λT‖q‖_{C¹} ≤ CbT → 0 is consistent. |
| Lemma 2 (`memory`): ∫(1+\|t\|)^{2σ}‖𝒪S(t)𝒥‖²_HS < ∞, ½ < σ < min(¾, k−½) | holds | S | Not re-derived (frequency and turning-point analysis). |
| Lemma 3 (`radiate`): central continuation, shrinking cone plus Abel | holds | S | n/a |
| Lemma 4 (`level`): material coefficient a₀ when a label leaves the test support | holds | S/R | a₀ is extended continuously with \|a₀−1\| ≤ Cδ, giving only δ(‖q‖₂ + λT‖q‖_{C¹}) errors; no derivative of a₀ is needed, as stated. |
| Lemma 5, Thm 6 (rough), Lemma 7 | **unchecked** beyond statement | n/a | Not on the folds critical path except via the uniform third-derivative bound on V, which was not re-derived. |
| Cor 8 (`open`, D̃ version) | holds | S | n/a |

## 6. Tier 2 verdicts

| Item | Verdict | Depth | Notes |
|---|---|---|---|
| **periods Thm 1**: P log(2+P) ≥ c log(1/δ) | holds | S + N | Ledger (`t05`): the Lagrange bound (2N+1)(CPN)^{2N}δ^γ with N ≍ P closes iff P log P ≪ log(1/δ); Gronwall e^{CP} is weaker; κ < γ₀/(2(k+2)) suffices for δ^{γ₀}λ^(−(k+1)) → 0. High temporal frequencies are retained through Prop 5 decay (1+\|ν_n\|)^(−1/2−σ) and the restriction Lemma 3 (log^{3/2}/⟨l⟩^{1/2}). That analysis was read, not re-derived. The hypotheses (central agreement on r < b, C^{1,α} bound M, C² smallness for j < j₀) are used as stated. |
| **periods Thm 8**: P ≥ δ^(−c) for C² perturbations on compact regular actions | holds | S | Lemmas 9–11 (polynomial flow bounds, whole-line weak limit, compact HS kernel) were read once. Not re-derived. |
| **clocks Thm 1**: common box through cε^(−7/6)L^(−5/2) | holds | R (ledger and structure) + N; S for (`stable`), (`rest`), (`xest`) | Ledger verified in `t05`: εT³ = L^(−3); Δ = CεT² = C/(TL³); (`nl`) ε(1+T)²√L ≤ C/T; the good-period window εT ≤ c₂T^(−2); the final c₃ ≤ CεT + CHεT^(−1/2)log² gives H ≳ ε^(−7/6)L^(−5/2), with the ratio bounded in [1.1, 5.2] over 15 decades. The control T = ε^(−1/2) breaks (nl). Every particle is covered: each ℓ ∈ [0, ℓ_max] gets a band above all occupied energies and below 0, with a finite subcover. ℓ = 0 uses \|r−R\| ≤ CΔ through the centre. The outer edge starts below its band because V is uniformly small. Escape needs a full band traversal, which lasts ≥ H. See m3 in §4.4. |
| **paper Lemma 3 (`patch`)**: Plummer core | holds | N | Symbolic (`t06`): a² = −3u'(0)/(2u''(0)), A₀ = 2a³u'(0), C = U_c + A₀/a give P(√s) − u(s) = O(s³). Doubling a² breaks it. ΔP = 4πη(C−P)⁵ with η = 3a²/(4πA₀⁴). B_u = (6u' + 4su'')/(4π). |
| **paper Lemma 4 (`tor`)**: exponents and shifted distribution | holds | N | Expansion of D (153 monomials): min n = 3, min(b−n) = 9 for h = 9, m = 20, so γ = B − N − 3/2 ≥ 15/2 + 10j. The control h = 10 gives min(b−n) = 8. The Beta-function normalization of (`shifted`) is checked against direct velocity quadrature to 3×10⁻⁹ for three (N, γ); B(N+½, γ+1) is detected as wrong. |
| paper Thm 1 (marker) / Thm 2 (axes: Hilbert cube) — positivity, exact isotropic compensation, trivial proper symmetry | holds | S + N | ∫ΔW dx = 0 for compactly supported W (net/abs 6×10⁻¹⁷), and the potential change vanishes off the torus, so the exterior field is exactly stellar. Positivity needs G_b ≥ c > 0 on the correction supports with \|correction\| = O(\|ε\|), which holds for small ε. Isotropic compensation is exact by construction (D includes η{y⁵ − (y−εW)⁵}). The injectivity and rotation-group claims were read, not re-derived. |
| paper (`pd`) period expansions and B_d > B_c | holds | N | P_d coefficient −3β/(4α²) and P_c coefficient −β/(2α²): the relative deviation of the coefficient is ≤ 0.7% and shrinks linearly in z. The swapped coefficient is detected. |
| paper Thm 5 (symp: D_∞ separation), Lemma 6 (Morse–Bott isolated action) | holds | S | The relative-homology argument was not re-derived. |
| paper final theorem (prescribed inclination, quadratic departure c_θt²) | holds | S | n/a |

## 7. Independent tests

All tests are in `tests/`, run with `sh tests/run_one.sh <name>`, one at a time; logs are in `logs/`.

| Test | What it checks | Negative control | Result |
|---|---|---|---|
| `t01_bj_period` | Period of w dr − (i−J)dθ in a stellar-type chart; lift jump of the tilted cost for exiting paths | w dr − i dθ has zero period | **B_J single-valuedness falsified** (period 2πJ; ±2πJ jumps) |
| `t02_identities` | (ric), (log), (vir), commutator bracket, N-kernel, 𝒟²(rw), signed G_xy < 0, chart area element | factor 2 → 1; drop w₁'; drop U'/r; unsigned concave H | all pass |
| `t03_winding` | Hole-removal identity and bound for multi-turn curves; Lipschitz winding growth; pointwise angular speed | no hole removal; T-independent winding bound | all pass |
| `t04_streaming` | K(t) < K(0) in a fixed non-isochronous potential (proxy, S) | harmonic exact return K(π) = K(0) | all pass |
| `t05_ledgers` | folds §§6, 7, 11, Thm 14/Cor 15; clocks; periods | t = a/(Mλ); M ≤ a^(−1); γ = α; T = ε^(−1/2) | all pass |
| `t06_paper` | Plummer patch, η, B_u, torus exponents, Beta normalization, ∫ΔW = 0, (pd) | doubled a²; h = 10; wrong Beta; swapped coefficient | all pass |

In addition, the package's own `reproduce.sh` passes on the disposable copy (depth E for its 14 scripts).

## 8. What this audit did not do

* No line-by-line re-derivation of visits Lemmas 2, 3 and 5, Thm 6 and Lemma 7; folds Lemma 3, §5, Thms 8–10; periods §§3–9; the clocks estimates (`stable`), (`rest`), (`xest`); or paper Thm 5 and Lemma 6. These are marked S or unchecked above.
* No self-consistent Vlasov–Poisson simulation. `t04` is a test-particle proxy only.
* The repair in §4.3 is my own argument. It has not been independently reviewed and is not in the manuscript.

## 9. Bottom line: can Codex build on folds Thms 1, 11, 14, Cor 15 and §§10–11 right now?

* **Thm 1: yes.** It holds, conditional only on visits Thm 1 and folds Thm 2. It does not touch the `B_J` device.
* **Thm 11 and §§10–11: not as written.** The proof uses a "single-valued primitive" B_J whose period is 2πJ. The claimed comparison between disconnected sets of in-chart paths is unjustified as stated. The conclusion is recoverable by the lattice/open-closed repair in §4.3. Treat Thm 11 as **repairable gap**: cite it only once that repair, or an equivalent lift bookkeeping, is written into §11. The rest of §11 checked out at the depth stated: the one-sided shift bound, HJ, the cost gap, the commutator and the endpoint analysis.
* **Thm 14: same status, repairable gap.** "This holds regardless of exits by intervening paths" rests on the same false primitive. The winding/hole-removal and coarea parts are fine (numerically confirmed), as are the lost-start/prefix part and the product. Add the degree ≠ 1 case and the lattice argument before building on it.
* **Cor 15: holds conditional on Thm 14's product**, and I found no defect of its own. Its compactness/Lyapunov step re-derives cleanly. Its strength is exactly as advertised: a launch- and α-dependent constant, and no uniform-in-α statement.

**Net:** building on Thm 1 now is safe. Building on Thms 11 and 14, and hence Cor 15, is safe only after the §11 primitive/lift step is rewritten. The fix is short and I expect it to go through. But as the packet stands, the cited justification is false, and the defect sits exactly at the step HANDOFF item 2 flags: actual terminal particles versus selected minimizers when a trajectory leaves the chart.
