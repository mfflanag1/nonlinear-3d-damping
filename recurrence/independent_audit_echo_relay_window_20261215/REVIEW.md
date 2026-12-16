# Independent hostile audit: feedback_window, relay and physical_echo

**Audit date:** 15 December 2026.

**Object:** `feedback-window-review.zip`.

- SHA-256 `5b89fb2d05fa1d13b1e262f95f40ac31d320f01826d99e6173ee80d8187bfd15`.
- The hash was verified at the start (18:37:37Z) and the end (19:38:24Z). Both results are identical. See `logs/sha_start.log` and `logs/sha_end.log`.

**Manuscripts:**

- `paper/main.tex` (*feedback_window*, 1777 lines).
- `inputs/relay.tex` (*relay*, 1799 lines).
- `inputs/physical_echo.tex` (*physical_echo*, abbreviated *pe*, 1603 lines).

**Verdict vocabulary.** Every verdict is one of `holds`, `holds conditional on named input`, `repairable gap`, `major gap`, `false` or `unchecked`. A verdict is only as strong as the depth column next to it. §3 lists what was checked line by line, what was checked at structure level only, and what was not checked.

---

## 0. Summary

- **Errors.** I found **no false statement and no major gap** in any of the three manuscripts.
- **Repairable gap.** There is one repairable gap. It sits in a side remark of relay that no theorem uses: the non-axisymmetric paragraph names the wrong symmetry (§4, F1).
- **Documentation.** There are two documentation inconsistencies (F2, F3).
- **Independent tests.** I wrote 9 independent falsification scripts. They contain 259 checks in total, 38 of which are negative controls. All checks pass, and every negative control fails when the relevant hypothesis or term is dropped. These numerical checks were written from the TeX alone, before I opened any author script.
- **Shipped reproduction.** The shipped `verify/reproduce.sh` passes on a disposable copy (`repro_asshipped/`). It produced 7 byte-exact logs, 3 warning-free builds and matching PDF text.
- **Dependency.** feedback_window's main Theorem 1 holds conditional on relay and pe inputs. These inputs are the relay §3 block estimates (osc)/(HS), the relay Lemma 4–6 bootstraps and pe Appendices A–B. I checked their bootstrap arithmetic, but not the underlying operator estimates line by line.

---

## 1. Isolation, blind order and compute hygiene

| Rule | Status |
|---|---|
| Zip SHA-256 at start and end | Both match the expected hash. Zip mtime is 13:33:07−0500, before the session started. |
| Clean extraction to `extract/` | 32 entries, no symlinks, no path traversal (`logs/zip_listing.log`). The tree was made read-only after extraction. |
| `PACKAGE.sha256` and `verify/SHA256SUMS` at start and end | 12 + 19 entries OK at both ends (`logs/integrity_start.log`, `logs/integrity_end.log`). The repro copy also verifies. |
| `reproduce.sh` only on a disposable copy | Run only in `repro_asshipped/`. Its scratch went to `<audit>/work/feedback_window/check.07QOiOxg`, inside the audit dir. Sibling `recurrence/work` mtimes (13:33 and 13:36) predate the session; I checked metadata only and listed nothing. |
| Git status unchanged | `git --no-optional-locks status --short` is identical at start and end. |
| Symlinks | 0 in the audit dir. |
| Writes outside the audit dir | None. There are 0 entries newer than the session start under `recurrence/feedback_window/`. No registry edit was made; the research-handoff update from CLAUDE.md was deliberately skipped because the audit rules forbid it. |
| Blind order | All three TeX sources were read in full first: main, then relay, then physical_echo. `STATUS.md`, `HANDOFF.md`, `DEPENDENCIES.md`, `notes/CONTRACT.md` and `verify/AUDIT.md` were opened only after my tests had run. `verify/*.py` was read only after my tests had run; before that, only `verify/reproduce.sh` was inspected, for isolation. I did not open any other `recurrence/` folder or prior audit. |
| Hygiene | All runs were sequential under `nice -n 10`, with all five thread variables set to 1, `PYTHONDONTWRITEBYTECODE=1` and `/Users/maxf/miniforge3/bin/python3 -B -I`, using `tests/run.sh`. The scripts live in `tests/`, not `extract/`. No network, no subagents, no git. |
| Shipped runner exception | The shipped runner calls `python3 -B -W error` without `-I`, which is needed for its sibling imports. Before running it I screened all `verify/*.py`: imports are numpy, scipy, fractions and the local `orb/osc/star/chart` modules only, with no I/O, subprocess or network calls. |
| Aborted run | My first t04 run hung inside `leggauss(24000)`, an O(n³) eigen-solve. I killed it by its own PID after 606 s and rewrote the script with composite quadrature. |
| My own TeX build | Copies of the three sources were built in `tmp/texbuild/` with `-no-shell-escape`, to read `relay.aux` for the cross-reference check. Page counts are 18, 18 and 17. |

---

## 2. Independent tests (`tests/`, logs in `logs/`)

All logs come from the final sequential rerun (`logs/all_tests_summary.log`). The rerun used Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3 and SymPy 1.14.0.

| Script | Checks / NEG | What it falsifies (paper) | Negative controls (each correctly FAILS) |
|---|---|---|---|
| `t01_exponent_ledgers` | 89 / 11 | Exact-rational ledgers: <br>• fw §8: weight 1/13, bracket exponent 1/3000, closure −17/150000 < −1/10000, o(1/U) requirement. <br>• fw Prop 7: bad blocks, good, exceptional and slow work, (follow) = −1/60+5ξ/2 ≤ −4ξ, shells. <br>• fw Thm 2 / Cor 4: q^{−1/8}, the dyadic N and l sums, admissible split window 2/3<s<1 containing 4/5. <br>• relay Lemma 9: −1/20, 25/14, 39/14, 69/70, the 1/70 margin; thresholds 11/6 and 43/24; the Hölder exclusions; κ conditions; Lemma 11 optimizer giving L^{3/7}J^{4/7}. <br>• pe: Cor 2 growth; the 0.9666 factor. | h₀=T^{−1/80}; η=T^{−1/400}; U=T^{1/10000}; interpolation weight 1/12; ξ=1/100; M=T^{1/2}; split s=1/2 and s=1; L₀=T^{1/2}; ε=T^{−4}; p=2 |
| `t02_lane_emden_geometry` | 37 / 3 | Real Lane–Emden polytropes at k=1.2, 2, 3, 3.4: <br>• D''>0 and D'''<0 on the disk and in the Kepler exterior; the D''' formula. <br>• Divided-difference period equals the shot period to 1e−6. <br>• Ω_a, Ω_b, Ω_E < 0 near noncentral diameters. <br>• ℓ-twist Ω_ℓ+Ω_E/(2r²) < 0 along the orbit; relay §3 turn formula equals Cramer's rule to 1e−8. <br>• **(period):** −Ω_E stays ≈ 0.91 as e → 10⁻³ with ℓ = 0.01e². <br>• 4πρ/(4πρ+U'/r) ≤ 3/4. | Halved period integrand; harmonic (isochronous) well gives Ω_E ≡ 0; stiffened well (D'''>0) gives Ω_E > 0 |
| `t03_band_fio` | 15 / 2 | fw (harmonic) formula, to 1.4e−8 against direct time sampling, and Θ(r₊)=π. <br>Lemma 3 (fio), Galerkin discretisation on a Plummer fixed-frequency slice, j = 8…256: <br>• ‖M_j‖ local slope −0.473 at the last step, approaching −1/2. <br>• j^{1/2}‖M_j‖ bounded, rising 0.27 → 0.36 with shrinking increments. <br>• ‖∂_ℓM_j‖ local slope 0.539, approaching +1/2. <br>• Resolution-converged to 0.1%. | Wrong normalization; frozen ℓ-phase (no twist) gives slope ≈ 0 |
| `t04_two_pulse_sharpness` | 9 / 2 | fw **Prop 8** in a kicked twist map with a=√2/8, b₁=√3/4. The extrapolated σ² coefficient equals ½(1−b₁)²∫χQ²\|j₋₁\|² to relative **2.3e−5**. The value is stable in T, positive, and insensitive to a third harmonic. | (1) Second kick at the free phase (no transport) gives ½(1−a)(1−b₁) (ratio 1.452). <br>(2) Rationally dependent a=1/10, b₁=11/20 with a 3rd harmonic opens the extra resonance (j,k)=(−3,3). |
| `t05_relay_sign_algebra` | 20 / 5 | relay Lemma 7 phase: equal-sign phase (n+m)(θ−(s−s₀)Ω) and detuning ≥ m t_c. <br>s₀=T and 3T/2; weights ½ and 3/2; 3α²/4. <br>**(vn)** and (wb)_j = i j x₁ v_j(b) on an orbit, to 1.7e−7. <br>(coeff) i-chain is real and proportional to Ω_E. <br>Strict sign: pairings within 0.0153 < 0.04 of 1; three-action integral > 0 in 400 adversarial draws; 𝔞 < 0. | s₀ = n t_c/(n−m); +sin in v_j; +i in (l₂); R = e^{0.9i}·Id; mixed-sign Ω_E |
| `t06_strip_work_sharpness` | 6 / 1 | relay Lemma 11: \|B\| r^{2/3} ≤ C‖B‖_X^{2/3}; work ≤ C J^{4/7} on random centre-vanishing fields. <br>B_d example: J ~ d^{3.500}, work ~ d^{2.000}, so the 4/7 exponent is attained. | Field not vanishing at the centre: J ~ d^{5/2}, work ~ d |
| `t07_echo_polynomials_profile` | 37 / 9 | pe (poly) Rudin–Shapiro: \|d_h\| = N^{−1/2}, \|p\|²+\|r\|² ≡ 2, sup ≤ √2. <br>Thm 13 unequal pair: squared sum 1, max ξ^j, multiplicities C(j,l), weak-ℓ² formula, j^{1/2}‖d‖²_{2,∞} ≤ 1.38 up to j=400. <br>Split threshold 3/5 lies in the admissible window (1/2, log2/log3). <br>Scalar sums: L¹ ~ N^{0.49}, sup ~ N^{−0.50}, L³ slope −0.167; unequal pair: sup ≈ 1.011 ξ^j. <br>(g_N,c_N)=0 exactly for g=−𝒟c, and κ_N → κ. <br>(prod) with d=2T+L; product coefficient −½; Thm 10 profile algebra. <br>Appendix A: −𝒟²p₁ = (4πρ+U'/r)p₁ and the integration-by-parts identity. | Random signs; thresholds 2/3 and 1/2; unequal sup at the equal rate; g ≠ −𝒟c; d=2T; shifts hD instead of 2hD; dropping 4πρ (twice) |
| `t08_crossrefs_constants` | 31 / 2 | Every hard-coded relay citation in main.tex resolves correctly in a fresh build of relay: <br>• (14)–(21) = pbound…vest; (22) qc; (34) onesign; (35) rig; (41) height. <br>• Thm 10 integrated; Lemmas 4–7. <br>• §§2, 3, 6, 10. <br>Neumann constants 1/3 and 1/101 ≤ 1/100; κ/2 bookkeeping; (p₁,p₂,p₃)=(3,10,17); ‖G‖ ≤ 2. | Off-by-one numbering; ‖K^h‖ = 1/2 |
| `t09_continuation` | 15 / 3 | fw §7: sup ≤ C‖f‖₂^{2/3}‖f'‖^{1/3}, giving T^{−1/3}. <br>Majorant is harmonic, 0 on three sides, ≥ −c log T on the bottom, ≤ −0.26 c log T on the r₀/8 disk. <br>Hadamard 1:2:4 halving, sharp for monomials. <br>κ < 1/C₀ makes A_T(g_T) → 0. | cosh "majorant"; radii 1:2:3; κ > 1/C₀ |

**Comparison with the authors' numerics (read after my runs):**

- The authors' `pulses.py` frozen-phase ratio (1.4499–1.4509) agrees with my independent no-transport value of 1.4519 = (1−a)/(1−b₁).
- Their `bands.py` fitted slopes (−0.44) and slowly rising √n‖M‖ match my pre-asymptotic behaviour.
- Their `windows.py` −17/150000 and the strip control match my t01 and t09.
- Their `scales.py` prints −89/6000 for (follow), using the unrelaxed ε₀ = T^{−1/3+2ξ/3}. The paper's stated −1/60+5ξ/2 = −85/6000 uses the relaxed ε₀ ≤ T^{−1/3+2ξ}. Both are ≤ −4ξ (F3).
- No author numeric contradicts mine.

---

## 3. What was checked at which depth

### 3a. Line by line (hand derivation, plus a numerical test where noted)

**feedback_window**
- §2: the identities Ė = wb, θ̇ = Ω + b∂_wθ and (angleexact); the measures dz = 4π²Ω⁻¹dEdℓdθ and dv = πr⁻²dℓdw; the (harmonic) formula including the sign and −iΩ/π (t03); the sign of D_ℓ\|_{x₁}.
- Lemma 3: the kernel bound and the d^{3/4} pieces; numerics in t03.
- Theorem 2:
  - the Hajłasz pair inequality and the stretched-metric volume cancellation;
  - (parent), the dyadic N and l sums, and q^{−1/8} (t01);
  - the short levels, the N₀ = T^{16} tail, the Chebyshev truncation and the A_* bootstrap.
- Corollary 4: exit volume; the Taylor and large-angle tails; orthogonality for N > n₀; (weightdiff); the (high)/(low) split at q₁ = N^{4/5} (t01).
- Lemma 5.
- §7 in full (t09). This includes the order of limits and the absence of any analyticity assumption on h.
- §8 and Lemma 6: the full exponent ledger (t01), the U-power room, the weak proximity U^{7/2}, the Z = ℛY band argument, and the causal-identity o(1/U) requirement.
- Proposition 7:
  - (radial), (slicethrough), the bad-block count, (localwork), and the good, exceptional and slow work;
  - (follow), the d₁ > T^{−1/10} case, (tube)/(ball), the shells and the outer Hölder step (t01);
  - **(period)**: re-derived ∂_E u_± and verified on real polytropes (t02).
- Proposition 8: the mixed coefficient −(1−b₁)², the unique resonance and positivity (t04).
- Theorem 1 completion: (late) after subtracting δ‖Z‖; (template); (read) via an RMS argument over J_T (quiet-interval contribution o(√δT^{−3/2})).
- All hard-coded relay citations (t08).

**relay**
- Theorem 1 deduction: UBP on the complete constrained C¹ space; bounded finite-horizon maps; mass-constraint ξ'(0) = 0; C¹ derivative for k > 2.
- Theorem 2: threshold k ≥ 11/6.
- §2: Neumann constant 1/102 → 1/101 ≤ 1/100; the p_j = (3,10,17) chain; ‖B‖_∞ ≤ C‖B‖_X^{2/5} and ≤ C‖∇B‖^{3/5}‖B‖^{2/5} (Lipschitz plus centre vanishing).
- §3 identities: ξ = (Ω_ℓ, −Ω_w) kills the period; Z'(0) = Ω_ℓ; the IBP vector kills r_u; turn formula = Cramer's rule (t02); Ω_a, Ω_b < 0 (t02).
- Lemma 4: the bootstrap closure C[α+(C₀α)^{2/5}], the interpolation exponent ν/(1+ν) < 1 closing M_H, and the composition C^{1,ν} bound.
- Lemma 5: D₀ ≤ Cε, and ε(1+T)^{p₀(M+4)} → 0 since p₀(M+6) < θ/2 < 1.
- Lemma 6: the (1+T)^{1/4} interpolation, the closing order (C₂, then α and δ₀), and the (1+R)^{M+3} block sum.
- Lemma 7: phases, s₀ and detuning (t05).
- §§6–7, (26)–(34): (first) and (second), the weak-* extraction, (vn) (t05), (slice), all three lines of (coeff) (t05), 𝔞 < 0, and the strict sign of the two-step product (t05).
- Proposition 8 and Lemma 9: every exponent (t01).
- Theorem 10 (int) contradiction and template.
- Lemma 11 and the B_d sharpness (t06).
- Corollary 12: T^{−1/7} crossing work and the √δ/T² gap.
- Non-axisymmetric paragraph (F1).

**physical_echo**
- §2:
  - the X-norm, the ball formula (𝖢g,b) = ∫gV_b and (𝓛g,b);
  - J = 𝓛f and 𝓛 = −𝖢𝒟; the factorization of (x·v)²;
  - E, ℓ and p from the turns (period shot in t02); the Jacobian (β−α)Q(α)Q(β)/2, re-derived;
  - the D'' and D''' formulas (t02);
  - ‖v_m‖_X ≤ α^{−1/4}/(π\|m\|).
- Energy–Casimir: d_f is a Bregman divergence, and 2∫d_f − ‖B‖²_X is conserved (re-derived).
- Lemma 3: Z ≈ u/(εP) since A₀''(f_*) = 1/P; the h equation; the derivative formula.
- Lemma 4: [h,g] conservation; ‖ℛ−1‖ ≤ 1/3; (pos) ≥ 2/3‖Y‖²; Ch^g = Z_g; (transmit).
- Choice of waves: a_m = −mΩv_m; q from γ̂ = χ; c from Π_{2m}(Ω_E A∂_θq); single-harmonic selection; positivity of a_m and a_{2m}; the 2m sine coefficient −mΩ_Eχ²a_m²; Y ≠ 0; κ > 0.
- (poly) Rudin–Shapiro (t07); (g_N, c_N) = 0, including for finite D (t07); κ_N → κ.
- Lemma 5 (read): (mj) and (out).
- Lemma 7: the material identity, ∂_yω = −Ω_E/P, and (rough).
- Lemma 8: the energy accounting with the 3/4 coercivity.
- Lemma 9: (start) and (middle), including the O(δ²) third-order term.
- (prod) with d = 2T+L, and (jump) (t07).
- (bound): 3κ/4 − κ/32 − κ/16 ≥ κ/2 (t08).
- Kernel conversion for QB, J and QJ, including signs and reality.
- (lp) interpolation N^{1/p−1/2} (t07); the counting argument cδ²N; windows; rigid motions via parity orthogonality.
- Theorem 10 profile algebra (t07).
- Corollaries 2 and 12.
- Theorem 13:
  - the unequal polynomial (t07);
  - the ℓ^{2,∞} binomial bound and its 3/5 split (t07);
  - the L^{p'} and L^{2,q'} interpolations;
  - the δ ~ 1/log j choice.
- Appendix A: (strict), including −𝒟²p₁ (t07) and the 4πρ ≤ 3U'/r ratio (t02, t07); the stability contradiction; the support bound \|B\| ≤ Cεr^{−1/2}.

### 3b. Structure level only (argument read and plausible; constants or sub-lemmas not re-derived)

- **relay Lemma 3, (osc)/(HS).** Not re-derived: the analytic sublevel-set bound \|{\|Z\|<2h}\| ≤ Ch^a, the amplitude-derivative cost (D/h)^{M'}, and HS preimage counting ≤ CD^M. The exponents θ and M are untracked; only their existence and the requirement p(M+6) < θ/2 matter.
- **relay (mix).** Not re-derived: Gevrey phase mixing e^{−c\|s\|^β} by n ~ \|s\|^β integrations by parts.
- **relay weight summation.** Not re-derived: Schur bounds with the stretched-exponential weights (items 1–2 of "Time weights").
- **relay Lemma 6.** Not re-derived: the final block summation giving d = 2M+12 and η = min(θ,1)/2, and the (HS)/(rough) split for the vV term.
- **relay Lemma 7.** Not re-derived: the remainder 𝓔(s) bound and the γ-averaging equivalence O_N(T^{−N}).
- **relay §2 flow bounds.** The Cayley–Hamilton linear-growth step was checked; the full p₂ and p₃ chain-rule bookkeeping was checked at exponent level only.
- **relay (rig).** Uses decay of correlations and absence of periods; this is the standard argument and matches pe.
- **fw Prop 7, (pairsused)/(47)–(49).** The radial phase area of two central passages was checked at structure level. The authors' `returns.py` fits power 2.0006 in support; I wrote no independent test.
- **fw Lemma 6.** The two-position Jacobian, and the velocity-averaging H^{1/4} constant (only the exponents were checked).
- **pe Lemma 3.** The weak and strong extraction, the "exterior penalty" and the compactness steps.
- **pe Appendix A, continuation.** Local existence and speed bounds.
- **pe Appendix B.** (turnH) and (sob) were not re-derived. The final exponent bookkeeping (u₁ < 1 integrability, s > 1/2) was checked.
- **pe Theorem 13.** Finite-slab differentiability of λ ↦ f_λ (standard Gronwall).
- **pe Corollary 11.**

### 3c. Not checked

- pe Proposition 14 (level areas). Only I_E = 1/Ω, u(0)/ε = PH and zero-mean area preservation were verified. It is optional and not used elsewhere.
- relay Appendix-level citations to the pe companion: these are covered by my reading of pe.
- pe's citations of the absent companions `columns`, `levels` and `slow` (not in the zip). pe states that it reproduces the needed parts in its appendices. Its §§2–9 never rely on an unreproduced statement from them, as far as I could determine.
- The physical relevance of the toy numerics, i.e. the authors' `late.py` scalar two-species model. It concerns a different system.

---

## 4. Findings (issues)

**F1 (relay, non-axisymmetric paragraph, lines 1750–1766). Verdict: repairable gap.**
- **The problem.** The paper says: "Velocity reversal gives zero density correction at each x." For the multiplier ψ(**L**) = L₁L₂L₃η₁(\|**L**\|²) this requires f to be even in w. The bootstrapped solutions are not time-reversal symmetric, so they need not be even in w.
- **Why the claim is still true.** The correct symmetry is rotation of v by π about the axis x̂ at fixed x. That rotation preserves r, w and \|**L**\|, and maps **L** ↦ −**L** because **L** ⊥ x. So ∫ψ f dv = 0 for every spherical f.
- **Fix.** Replace "velocity reversal" with "rotation of velocities by π about x/\|x\|". The momentum and spin assertions are correct as written.
- **Impact.** Nothing downstream; no theorem uses this paragraph.

**F2 (documentation).**
- **The inconsistency.** `DEPENDENCIES.md` lists the relay inputs as "(14)–(15) and (19)–(21)". `main.tex` line 756 cites "(14)–(21)" and line 779 cites "(22)".
- **Status.** The citations in main.tex resolve correctly (t08). The dependency file under-lists (16)–(18) (terms, hitsize, hitfield) and (22) (qc).
- **Impact.** Documentation only.

**F3 (cosmetic).** In Prop 7 the stated worst power −1/60+5ξ/2 assumes the relaxed slow-error bound T^{−1/3+2ξ}. With the sharper T^{−1/3+2ξ/3} the power is −89/6000, which is what the authors' `scales.py` prints. Both satisfy ≤ −4ξ, so nothing changes.

**F4 (scope and numerics, not a gap).**
- **Pre-asymptotic numerics.** The |j|^{∓1/2} rates in fw Lemma 3 are analytic statements. Mine and the authors' numerics are pre-asymptotic (local slope −0.47 at j = 256). They are consistent with the claim but do not certify it.
- **Slow growth in pe Cor 2.** The divergence in pe Cor 2 at p near 2 is asymptotically correct but extremely slow. At p = 1.9, N^{1/p−1/2}/(1+log N) only starts growing near log N ≈ 37.

**F5 (scope, acknowledged by the authors).** The main results concern fresh launches f_T for each delay T. fw Theorem 1 gives no single-orbit recurrence and no bound after the stop, and pe gives no unbounded absolute current. `STATUS.md` and `HANDOFF.md` state this honestly. I found no sentence in the TeX that over-claims.

---

## 5. Claim-by-claim verdicts

### feedback_window (main.tex)

| Claim | Verdict | Depth / named input |
|---|---|---|
| Thm 1 (physical): (profile) at O_δ(T^{−1/10000}), (late), (template), stopped version, (read) | **holds conditional on named input** | Depth: deduction line by line. Inputs: relay Thm 10 through (41), Lemmas 4–7, (14)–(22), (34), (35), §2 (causal inverse ℛ, (rough), p_j = (3,10,17)), and §3 (osc)/(HS); pe §2 and Appendices A–B. |
| Thm 2 (signed work estimate) | holds | Line by line. Prescribed fields; no scattering input. |
| Lemma 3 (half derivative on bands) | holds | Line by line, with numerics consistent (t03). |
| Cor 4 (quadratic S² error for the signed measurement) | holds | Line by line (t01 split window). |
| Lemma 5 (split) | holds | Line by line. |
| §7 analytic continuation, κ < 1/C₀ | holds | Line by line (t09). |
| Lemma 6 and §8 incoming profile on [−U,U] | **holds conditional on named input** | Ledger exact (t01). Inputs: relay §2 flow bounds and causal inverse. |
| Prop 7 (confinement to the square-norm stop) | **holds conditional on named input** | Ledger, (period) and the shells checked line by line (t01, t02). Inputs: pe §2 (D''' < 0, verified on polytropes in t02); (pairsused) area bound at structure level. |
| Prop 8 (two prescribed pulses, sharpness) | holds | Line by line, plus the toy check to 2e−5 (t04). |

### relay

| Claim | Verdict | Depth / named input |
|---|---|---|
| Thm 1 (unbounded linearized force, UBP) | **holds conditional on named input** | UBP, escape and sign checked line by line. Inputs: Lemma 3 (osc)/(HS), (mix), Lemmas 4–6, pe Appendices A–B. |
| Thm 2 (nonlinear, k ≥ 11/6) | **holds conditional on named input** | Same inputs; threshold checked (t01). |
| Lemma 3 (osc)/(HS) | **holds conditional on named input** | Structure level. Inputs: the analytic sublevel-set bound and the §2 polynomial flow bounds. Key vector identities verified (t02). |
| Lemma 4 (background) | **holds conditional on named input** | Bootstrap closure line by line. Inputs: (osc), (mix), weight summation. |
| Lemma 5 (incoming) | **holds conditional on named input** | Bootstrap closure line by line. Inputs: same. |
| Lemma 6 (hit) | **holds conditional on named input** | Bootstrap closure line by line. Inputs: same, plus (HS); final block summation at structure level. |
| Lemma 7 (resonance and remainder) | holds | Main term and phases line by line (t05); remainder at structure level. |
| (26)–(34): two transfers, (vn), (slice), (coeff), strict sign, 𝔞 < 0 | holds | Line by line (t05). |
| (35) rig | holds | Standard argument, consistent with pe. |
| Prop 8 (Hölder) and Lemma 9 (power gain) | **holds conditional on named input** | Exponents exact (t01). Inputs: Lemmas 4–6. |
| Thm 10 (integrated force), including (41) | **holds conditional on named input** | (int) contradiction line by line. Inputs: Lemmas 4–7. |
| Lemma 11 (strip work 4/7) | holds | Line by line, sharp (t06). |
| Cor 12 (two readings before loss of confinement) | **holds conditional on named input** | Inputs: Thm 10, Lemma 11. |
| Non-axisymmetric extension | **repairable gap** | F1 (wrong symmetry named; true statement). |

### physical_echo

| Claim | Verdict | Depth / named input |
|---|---|---|
| Thm 1 (physical echoes: (lp), (gap), windows) | **holds conditional on named input** | All algebra line by line (t07, t08). Inputs: Lemma 3 extraction and Appendix B integrability (Kplus)/(free). |
| Cor 2 (sensitivity) | holds | Given Thm 1. |
| Lemma 3 (reading a small solution) | **holds conditional on named input** | Structure level. Input: Appendix A compactness. |
| Lemma 4 (one scattering experiment), κ > 0 | holds | Line by line. |
| Lemma 5 (read) | holds | Line by line. |
| Prop 6 (mixed coefficient) | **holds conditional on named input** | Inputs: Lemma 8 and Appendices A–B; algebra line by line. |
| Lemma 7 (material identity, (rough)) | holds | Line by line. |
| Lemma 8 (strong comparison) | **holds conditional on named input** | Energy accounting line by line. Inputs: Lemma 3, (coerc). |
| Lemma 9 (quadratic contributions) | holds | Line by line, given Lemma 8. |
| Thm 10 (profile) | **holds conditional on named input** | Same inputs; algebra checked (t07). |
| Cor 11 (two observation times) | **holds conditional on named input** | Structure level. |
| Cor 12 (no decaying Lipschitz factor) | holds | Given (bound). |
| Thm 13 (fixed tangent input) | **holds conditional on named input** | Polynomial and Lorentz bounds line by line (t07). Input: finite-slab differentiability (structure level). |
| Prop 14 (level areas) | unchecked | Only the identities in §3c were verified. |
| App. A static inequality (strict), (coerc) | holds | Line by line (t02, t07). |
| App. A stability and support | holds | Line by line; compactness steps standard. |
| App. A continuation | **holds conditional on named input** | Input: standard spherical VP local theory. |
| App. B integrability of K₊ and free observations | **holds conditional on named input** | (turnH) and (sob) at structure level; final exponents checked. |

---

## 6. Reproduction of the shipped checks

`sh verify/reproduce.sh` ran in `repro_asshipped/` with `TMPDIR` inside the audit dir. It passed in 17 s: hash pins at start and end, 7 byte-exact logs (bands, paths, pulses, returns, late, scales, windows), 3 warning-free pdfLaTeX builds (18, 18 and 17 pages), and extracted PDF text identical to the shipped PDFs (`logs/repro_asshipped.log`).

This certifies that the packet is internally reproducible. As the authors themselves say, it does not certify the mathematics.

---

## 7. Bottom line: can Codex safely build on feedback_window and relay?

**Yes, as conditional results with the dependency named.** Do not treat them as certified unconditional theorems.

**Safe to use now (self-contained and verified here):**
- feedback_window Theorem 2, Corollary 4, Lemma 3, Lemma 5, §7, the §8 ledger, Proposition 7 (given pe §2 geometry, which I verified numerically on real polytropes) and Proposition 8.
- relay's algebraic core: the resonance and phase algebra of Lemma 7, the two transfers and the strict sign (26)–(34) with 𝔞 < 0, every exponent ledger (Prop 8, Lemma 9, Theorem 2 thresholds), Lemma 11 and its sharpness, and the UBP deduction.

I found no false statement, no sign error and no exponent error, and every cross-reference resolves.

**Load-bearing but only structure-checked.** Two inputs carry feedback_window Theorem 1 and relay Theorems 1, 2 and 10:
1. The relay §3 block-operator estimates (osc)/(HS), the (mix) Gevrey phase mixing and the weight summation. These feed the bootstraps of Lemmas 4–6, whose closure arithmetic I did verify.
2. pe Appendix B (integrability of the stellar response kernel K₊) and the compactness steps of pe Appendix A and Lemma 3.

These are compressed proofs with untracked constants (θ, M, d, η). None is implausible, and the closures they feed are consistent: p₀(M+6) < θ/2 gives T-decay. But they have not had an independent line-by-line referee pass, so any new result Codex derives from feedback_window Theorem 1 or relay Theorems 1, 2 or 10 inherits that dependency. Codex should cite it as "conditional on relay Lemma 3 / (mix) and pe Appendices A–B" until someone checks those line by line. That pass should be the next audit target if these results become foundational.

**Do not over-read the results.** They concern fresh launches per delay. There is no single-orbit recurrence, no control after the stop and no upper decay rate (F5). The only correction needed in the text is F1, a one-line symmetry fix in a side remark that does not affect any theorem.

---

## 8. File index (audit directory)

- `REVIEW.md`: this report.
- `tests/run.sh`: hygiene runner.
- `tests/t01_exponent_ledgers.py`
- `tests/t02_lane_emden_geometry.py`
- `tests/t03_band_fio.py`
- `tests/t04_two_pulse_sharpness.py`
- `tests/t05_relay_sign_algebra.py`
- `tests/t06_strip_work_sharpness.py`
- `tests/t07_echo_polynomials_profile.py`
- `tests/t08_crossrefs_constants.py`
- `tests/t09_continuation.py`
- `logs/`:
  - `sha_start.log` and `sha_end.log`;
  - `integrity_start.log` and `integrity_end.log`;
  - `git_status_start.log` and `git_status_end.log`;
  - `zip_listing.log`;
  - `repro_asshipped.log`;
  - `all_tests_summary.log`;
  - `t01`–`t09` logs.
- `extract/`: the read-only extraction.
- `repro_asshipped/`: the disposable copy used for `reproduce.sh`.
- `work/feedback_window/`: the runner's scratch.
- `tmp/texbuild/`: the auditor's `-no-shell-escape` builds used for `relay.aux`.
