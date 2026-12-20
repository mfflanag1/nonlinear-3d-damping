# REVIEW — `recurrence/frontier_c_spherical_cutoff_damping/` (Stream B)

**Strict blind, hostile, cross-model audit.** Auditor: Claude Opus 5.5 (`claude-opus-5-5`), independent of the producing model (Codex).
Window: 2026-12-20T00:02:40Z – 2026-12-20T02:25Z (UTC). Audit root: `recurrence/independent_audit_spherical_cutoff_damping_20261219/`.

Target: *Finite-time nonlinear damping at a moving stellar boundary — two launch classes for a self-gravitating polytrope of index two*.
- Paper: 27 pp., 16 numbered results, 60 labeled equations.
- Topic: cutoff-adapted, free-boundary, defining-energy spherical Vlasov–Poisson at k=2 with no point mass.

---

## 0. Verdict at a glance

| F | SG | LRG | FS | ES |
|:-:|:-:|:-:|:-:|:-:|
| **0** | **0** | **0** | **1** | **5** |

- **All 16 results are correct as stated.** Each is conditional on imports the package declares itself: (R); the causal inverse (1.3); the static gap; and [smooth, Thm A] with (H-Per)/(H-BS). I found no fatal error, no serious gap and no locally repairable gap.
- **The six attack targets all held**:
  - free-boundary estimates and the (3.5) slab;
  - the moving-cutoff derivative gain;
  - the static-mean polarization B₀;
  - Lemma 6;
  - the backward→forward prepared-packet transition;
  - zero-height edge-label confinement.
- **The hardest attack was a direct numerical computation of the trace operator norm (2.15)** behind Lemma 6, which the package's own diagnostics never test.
  - It first produced an apparent violation. Grid-resolved computations up to m = 16384 then showed that √m‖T_m‖ converges.
  - The limit is the straight-line/Plancherel constant √(4πv₀/Ω). Aitken extrapolation gives 11.4162 against the theoretical 11.416.
  - So (2.15) holds. The earlier flag was pre-asymptotic, combined with a crude criterion of mine, and I retracted it before the freeze.
- **The replay reproduced everything.**
  - `sh verify/reproduce.sh --with-inputs` passed twice: with Python 3.15.0 (the reference toolchain) and with 3.10.14.
  - Hashes: all 20 PACKAGE files plus the manifest, all 19 milestone evidence digests, and all **11/11 INPUTS** match.
  - Diagnostics: **490 rejected controls** (421 exact + 69 numerical).
  - Build: **0 final TeX warnings**, **27 pages**.
  - The PDF is **byte-identical** to the shipped one (`cmp`), both inside the package's script and in my own independent rebuild.
- **No overclaiming of Rung 7 or global damping.** Every package text states that Rung 7 and global damping remain open.
  - The words "breakthrough" and "beats" do not occur anywhere in the package.
  - The Chaturvedi–Luk (CL) comparison is explicitly called "solely a comparison of time scales". The "BREAKTHROUGH CANDIDATE / beats CL by log²" framing exists only outside the package (ES-3).
- **The target is 100% unchanged START→END.** SHA-256, size, mtime_ns, mode and inode match for all 21 files. The START and END hash lists are byte-identical (both digest to `88471b8f…`). The 11 sibling inputs are unchanged in place.

---

## 1. Protocol actually followed

1. **START pin** (00:02:55Z). I recorded SHA-256 and stat for the 21 target files with Python hashlib and cross-checked them with `shasum`.
2. **Phase A (blind)**, 00:03Z–02:14Z.
   - I read only `paper/*.tex`: main, lag, result, current, tube, precision and closure, 2127/2127 lines.
   - Reading went in chunks of about 250 lines, each followed by a notes append (`blind/BLIND_NOTES.md`, chunks 1–11).
   - Everything else in the package stayed unopened until the freeze: STATUS.md, HANDOFF.md, milestone.json, PACKAGE.sha256, every file in `verify/`, `paper/main.pdf`, every sibling and every prior review.
   - I wrote nine single-threaded blind scripts, run with `python3 -B`, thread variables set to 1, and TMPDIR/TMPPREFIX pointing inside the audit `tmp/`.
   - The blind verdicts are in `blind/BLIND_VERDICTS.md`.
3. **FREEZE** (02:14:50Z). I hashed the 29 files of `blind/` into `hashes/BLIND_FREEZE_SHA256.txt`; that file's own digest is `cdf029ff…ecd944`. Python and shasum agreed. I then set `blind/` to `chmod a-w` and re-pinned the target, which still equalled START.
4. **Phase B (unblinded)**, 02:15Z–02:24Z.
   - Read STATUS, HANDOFF, milestone, AUDIT, `verify/*`, PACKAGE and INPUTS.
   - Built the isolated mirrored replay.
   - Ran two serial replays, an independent rebuild, an overclaiming scan and extra premise checks.
5. **END pin** (02:24:13Z) and comparison: everything identical (see §11).

---

## 2. Severity scale (fixed before reading)

| Code | Meaning |
|---|---|
| **F** | Fatal: a stated result is false, or its proof has an error the paper's own tools cannot repair. |
| **SG** | Serious gap: a load-bearing step is missing or unjustified with no routine repair visible. |
| **LRG** | Locally repairable gap: an incomplete or misstated step with a short standard repair. |
| **FS** | Formal slip: a wrong constant, sign, index, exponent or reference that does not affect truth. |
| **ES** | Editorial or scope: presentation, overclaiming risk, missing caveat or labeling. |

---

## 3. Findings (final, after unblinding)

**FS-1 — forward reference for −Ω_a ≳ 1** (result.tex, Lemma 5; lag.tex L57; current.tex L28–30).
- The step in Lemma 5's pointwise phase mixing, "Their sum is bounded below, hence −Ω_y ≳ 1", needs both −Ω_a ≳ 1 and −Ω_c ≳ 1.
- Lemma 1 states only −Ω_c ≳ 1. The two-sided statement −Ω_a, −Ω_c ≍ 1 first appears inside the proof of Lemma 6, which comes after Lemma 5.
- The claim is true. It follows by the symmetric third-divided-difference argument, ∂_aP[a,c,s(φ)] = P[a,a,c,s] + cos²(φ/2)P[a,c,s,s] < 0. Numerically, Ω_a ≤ −0.020 and Ω_c ≤ −0.0196 on the band.
- Fix: state −Ω_a ≳ 1 in Lemma 1.

**ES-1 — conditionality on unrefereed project manuscripts.**
- Every main result rests on:
  - [radial]: computer-assisted proofs of (R), (H-Per) and (H-BS);
  - [launch] and [echo]: the causal inverse (1.3) and the static gap;
  - [smooth, Thm A]: (2.7)/(2.8).
- All of these are declared in the abstract, in the theorems, in STATUS ("This package does not reproduce the computer-assisted proof") and in HANDOFF ("Keep that application conditional").
- *Sharpened after unblinding:*
  - The pinned [smooth] manuscript says its (H-Per) and (H-BS) "are certified only at the single benchmark index k = 3/2 (unrefereed)".
  - At k=2, Theorem 4 therefore depends on the target's own two-paragraph bridge (result.tex L112–147). That bridge maps the [radial] §4.1 period comparison onto (H-Per), and the edge form bound plus the (R) kernel exclusion onto (H-BS).
  - The bridge is coherent. I independently confirmed its period part numerically (§8). It is still a new, unrefereed step and should be named as such in any external summary.

**ES-2 — α is presented as a "decay" exponent.**
- α = 2/3 (Theorem 4) and α = 3/2 (Theorem 12, Corollary 14, Theorem 15) appear as decay exponents in the abstract, the guide table and the STATUS table.
- In fact they re-express constant floors, δ^{5/3} and δ^{61/24}, on a finite window.
  - Theorem 4's linear term falls below its floor at 1+t ≈ δ^{−50/93}.
  - In Theorem 12, any α < 37/24 would follow equally.
- The statements are literally true; the word "decay" overstates.

**ES-3 — external horizon framing.**
- The CL comparison compares different problems: an external Kepler mass versus self-consistent gravity, with different data classes and different observed quantities.
- The package text is honest about this (result.tex L62–65, tube.tex L435–447; STATUS: "solely a comparison of time scales").
- Framings such as "BREAKTHROUGH CANDIDATE" or "beating CL by log²/log³" (as in the audit request) are not supported without those caveats.

**ES-4 — thin, horizon-dependent prepared classes.**
- The prepared classes are balls of radius δ⁴, e^{−4N} = exp(−4δ^{1−m}), or exp(−4e^{η/δ}).
- They are centred on δ-dependent, backward-prepared centres, so they are not open sets of generic data.
- The non-uniformity in N at fixed δ is stated honestly in the text: "no uniform interval of infinite length and no optimality".

**ES-6 — presentation.**
- Notation collisions: the letter *a* stands for the squared pericenter, for S(s)c_s (Lemma 2) and for support endpoints (Lemma 3).
- "smaller turn length" (Lemma 3) is unclear.
- Seven labels are never referenced.
- Several proofs are sketch-dense: Lemma 6, the time-triangle multipliers in Lemma 10, and the Theorem 15 majorant.

**~~ES-5~~ — withdrawn after unblinding.**
- Blind concern: (R) also excludes *gap* frequencies, but [radial]'s title says "embedded".
- The pinned [radial] input settles it. Its Theorem 1.1 reads "no nonzero radial mode … at real ω≠0. This includes the lower edge w₀ … and all internal band endpoints" (main.tex L60), and its proof states "The index computation excludes the entire lower gap and its endpoint" (L459).
- Its STATUS adds that it "covers the principal gap, the first edge, the overlapping bands and their internal endpoints". The field-free case is handled by its level-set argument.
- So (R), gap included, is exactly the cited theorem.

---

## 4. 16/16 result-by-result verdicts

Imports: (R) = [radial, Thm 1.1]; (1.3) = [launch]/[echo] causal inverse; SG₀ = static gap from [launch]; ThA = [smooth, Thm A] with (H-Per)/(H-BS) at k=2 via result.tex L112–147. "Correct" always means correct given these imports.

| # | Result (label, page) | Statement in brief | Imports | Blind verdict | Final verdict | Findings |
|---|---|---|---|---|---|---|
| 1 | Lemma 1 `lem:tools` p2 | (1.1) free field and current; (1.2) a^{−1/4} dual; (1.3) weighted causal inverse | (1.3), (R) | Correct | **Correct** | FS-1 (only −Ω_c stated) |
| 2 | Lemma 2 `lem:lag` p2 | lag/secular bound with a single factor H = min(T, 1/λ) | — | Correct | **Correct** | — |
| 3 | Lemma 3 `lem:kerdecay` p3 | ‖K\*B‖_{H^{1/2}(H)} ≤ C‖B‖_{L²H}, without (R) | — | Correct | **Correct** | ES-6 |
| 4 | Theorem 4 `th:generic` p4 | direct launch: confinement and (2.3)–(2.6) through T = c/δ | (R), (1.3), SG₀, ThA | Correct (conditional) | **Correct (conditional)** | ES-1, ES-2, ES-3 |
| 5 | Lemma 5 `lem:linearcut` p6 | ‖h_j‖_∞ ≲ δ; ρ ≲ δ(1+t)^{−2/5}; ‖P_j'‖_∞ ≲ δ(1+t)^{−31/25} | ThA | Correct | **Correct** | **FS-1** |
| 6 | Lemma 6 `lem:halfcurrent` p7 | H^{1/2}_t free current; (2.13); trace bound (2.15) | — | Correct (attacked numerically) | **Correct** (confirmed, §6) | ES-6 |
| 7 | Lemma 7 `lem:residence` p9 | ∫_I dt/(r+δ^N) ≤ C_N log(1/δ)/Λ | — | Correct | **Correct** | — |
| 8 | Lemma 8 `lem:unitforce` p9 | two-ball AA\* unit-interval force bound | — | Correct | **Correct** | — |
| 9 | Lemma 9 `lem:pathforce` p10 | trajectory force bounds (2.21)–(2.23); origin of the W weight | — | Correct | **Correct** | — |
| 10 | Lemma 10 `lem:dualcut` p13 | fractional-field cut (2.32)/(2.33); time triangle (2.34) | Lemmas 2, 3, 6 | Correct | **Correct** | ES-6 |
| 11 | Lemma 11 `lem:freeZcut` p15 | ‖Y_b/Λ‖₂ ≲ X; (2.37)–(2.39) | (2.13) | Correct | **Correct** | — |
| 12 | Theorem 12 `th:tube` p17 | prepared packet: radius δ⁴, T = cδ^{−1}log(1/δ), (3.4) | (R), (1.3) | Correct (conditional) | **Correct (conditional)** | ES-1, ES-2, ES-3, ES-4 |
| 13 | Proposition 13 `pr:material` p18 | transported defining energy, W^{3,∞}, radial gain, (3.5) slab | — | Correct | **Correct** | — |
| 14 | Corollary 14 `cor:precision` p23 | T = cN/δ at radius e^{−4N}; any polynomial horizon δ^{−m} | (R), (1.3) | Correct | **Correct** | ES-2, ES-4 |
| 15 | Theorem 15 `th:exp` p24 | T = cδ^{−1}e^{η/δ} at radius exp(−4e^{η/δ}) | (R), (1.3) | Correct | **Correct** | ES-2, ES-4, ES-6 |
| 16 | Proposition 16 `pr:blocks` p26 | (4.1)–(4.2) with β > 1 imply no contact for all time and convergence | SG₀ | Correct (as an implication) | **Correct (as an implication)** | — ((4.1)–(4.2) stated as OPEN) |

No verdict changed between the blind and unblinded phases.

---

## 5. The requested attack targets

**(a) Free-boundary estimates.**
- f = φ(𝓔) with T_A𝓔 = 0, so the interface is the level set 𝓔 = e_c. Prop 13 bootstraps C¹ → W^{2,∞} → W^{3,∞} for 𝓔, while f itself is only W^{2,∞}.
- **No Gevrey-at-boundary fallacy:** stretched-exponential decay is claimed only for interior packet observables.
- (3.5): the φ''-jump integral is supported on the velocity slab |E−e_c| ≤ ‖W−E‖_∞. Numerically:
  - the slab volume is ≤ 35.5η uniformly and ∝ η^{3/2} at the vacuum surface, where the exponent check gave 1.500000;
  - the η² negative control fails, as it should;
  - the jump integral divided by ‖W−E‖_∞ is ≤ 27.
- ρ_* = 4πa_*2^{3/2}(8/105)(e_c−U)^{7/2} was checked by sympy; the numerical local surface exponent is 3.5004.

**(b) Moving-cutoff derivative gain.**
- The radial Poisson gain ‖∇U‖_{W^{j+1,∞}} ≲ ‖ρ‖_{W^{j,∞}} comes from the Hessian identity ∂_i∂_lU = 4π[δ_il ρ̄/3 + (x_ix_l/r²)(ρ−ρ̄)], checked by sympy, together with Taylor subtraction.
- It is valid only by spherical symmetry (Calderón–Zygmund fails at L^∞ in general), and the paper restricts to radial densities.

**(c) Static-mean polarization B₀.**
- B₀ = (1−M₀)^{−1}U_{Πq}, and ⟨M₀Z,Z⟩_H = ∫p|(1−Π)Z|² ≥ 0, so invertibility is exactly the imported static gap.
- The time variation of B₀ is handled by moving ∂_w onto ΠZ.
- d = Nq + pNB₀ and (2.27) were checked.
- In (2.35) the static terms pDB₀ and χC·DB₀ cancel. Sympy confirmed this, and the mutation dropping −A'B₀∂_w(p+χC) was rejected. The package's exact.py B3 independently checks the same corrected transport.

**(d) Lemma 6 (half-derivative current).** Survived the strongest attack of the audit; details in §6.

**(e) Backward→forward prepared-packet transition.**
- The exact backward VP solve on [0,L] starts from f_*+Q(L) ≥ 0, which holds because the packet is interior.
- f̃ is continuous at L, and B = U_g + 1_{t>L}U_Q, so the jump is U_{Q(L)} = O(δ^{12}).
- The full B, free tail included, is polarized in (3.10).
- Exponents: 47/16 > 23/8, 31/16 > 15/8, 61/24 > 5/2, 69/24, and δ^{37/24}(1+T)^{3/2} → 0. All were verified exactly with Fractions; the controls α = 37/24 + 0.01 and Mc = 1/8 were rejected.

**(f) All-label confinement at zero-height edge particles.**
- Theorem 4 stops at the first contact of the closed support with E = e_b, "including labels of zero height".
- The work bound C(δ+TQ) holds per trajectory, so it applies to labels with f = 0.
- Theorem 12 improves the slack "on every label in the closed initial support".
- AUDIT.md's failure-mode table agrees.

---

## 6. Lemma 6 / (2.15): the decisive numerical attack

The claim, at current.tex L52–59: T_m g(a) = √(d/c)∫_{√a}^{√c} e^{imθ(a,r)} g(r) dr/r on one Ω-level, with ‖T_m‖_{L²(dr)→L²(da)} ≤ C|m|^{−1/2}, C uniform in the level.

**Discretization.**
- Matrix entries are exact cell integrals ∫e^{imθ}dr/r. Since (c−a)sinφ/(4s)dφ = dr/r, they are computed through the orbit angle φ.
- θ comes from cumulative quadrature of (Ω/2)P[a,c,s]^{−1/2}.
- The level curve c(a) is solved to a residual ≤ 5e−10.
- σ_max is computed with `svds`. Restricting to piecewise-constant g makes every value a lower bound, up to label quadrature.

| Stage (script) | Range | Outcome |
|---|---|---|
| `lemma6_trace.py` | m ≤ 64; levels 0.02, 0.25, 0.90 R_b² | √m‖T_m‖ still increasing at m = 64. The untwisted control's σ stays constant, so √mσ grows ×8.00, and the control was rejected. The automatic "VIOLATED" flag used a crude criterion and was **retracted**. |
| `lemma6_highm.py` | full operator, m ≤ 1024 | Increments of m‖T_m‖² per doubling: 1.26, 1.08, 0.88, 0.66 (decreasing). Grid refinement at m = 1024 changed the result by 0.2%. The top singular vectors sit on near-radial labels, a/a_circ < 0.01, at small r. |
| `lemma6_zoom.py` | near-centre compression | Agrees with the full operator to ≤ 0.9%. At m ≥ 8192 it jumped (13.45, 25.22), which I diagnosed as **aliasing** from an under-resolved label grid (inter-row phase 2–22 rad). Kept as a documented artefact. |
| `lemma6_resolved.py` | m-adapted grid (inter-row phase ≤ 0.3 rad), m ≤ 16384 | **Level 0.25:** m‖T_m‖² = 9.789, 10.296, 10.655, 10.903, 11.070; increments 0.507, 0.359, 0.247, 0.167 (ratios 0.71, 0.69, 0.68). **Aitken limit 11.4162 vs 4πv₀/Ω = 11.416.** **Level 0.90:** 23.956 → 29.290; Aitken estimates 31.30 → 31.02 vs 30.83. |

**Interpretation.**
- Near the centre, near-radial orbits are nearly straight lines with θ ≈ (Ω/v₀)√(r²−a).
- After scaling, T_mT_m\* = ∫_{u>1/L}|φ_u⟩⟨φ_u|du with φ_u(α) = 1{α<u^{−2}}e^{−iαu/2}. This is a truncated Fourier transform whose Plancherel value is 4π, so m‖T_m‖² → 4πv₀/Ω.
- The slow, geometric approach to the limit matches the proof's dyadic structure. Separated-radii blocks are ≲ √(R/R')/|m|, with summable rows, so there is no log loss.
- Hence (2.15) holds with C(level) ≈ √(4πv₀/Ω): 3.38 at level 0.25 and 5.55 at level 0.90. It is uniformly bounded on the band, since Ω ≥ 0.195 and v₀ ≤ 1.45 give C ≲ 9.7.

**Package coverage.** The package's own `numerical.py` B4 ("free Fourier trace") only checks the integral ∫u²(1−u)²cos(2πku)du = −24/(2πk)⁴, and AUDIT.md concedes that the checks "do not enclose an operator norm". This audit's computation is new evidence for (2.15) beyond the package. (Theorems 12–15 do not use Lemma 6 in any case; HANDOFF confirms they need only Lemmas 1, 2 and 8.)

---

## 7. Phase B — replay and package verification

**Replay tree.** `setup_replay.py` copied the package and its inputs into `replay/landau-damping/nonlinear_3d_damping/recurrence/frontier_c_spherical_cutoff_damping/`, with the 11 inputs at the same relative offsets: `../…` and `../../../…`.
- Each file's hash was checked in place against PACKAGE.sha256 or INPUTS.sha256, and again after copying: **32/32 PASS**.
- The package membership is exactly the manifest plus PACKAGE.sha256, with no hidden files.
- `check.py` checks the milestone's absolute evidence paths only as strings, so the replay never reads the original target.

| Check | Result |
|---|---|
| `sh verify/reproduce.sh --with-inputs`, run 1 (Python 3.15.0, pdfTeX 1.40.29 / TeX Live 2026, Poppler 26.02.0; the reference toolchain) | **exit 0**, 5.58 s, `PASS serial offline replay` |
| Run 2 (Python 3.10.14, default PATH) | **exit 0**, 5.82 s; output identical to run 1 apart from timing |
| PACKAGE hashes | **20/20** plus manifest membership; **19/19** milestone evidence digests |
| INPUTS hashes | **11/11** (replay copies, and again in place at END) |
| Contract line 3 quoted verbatim in STATUS.md | PASS |
| Diagnostics | exact.py **2610 comparisons / 421 rejected controls**; numerical.py **87 / 69**; logs byte-identical to `verify/*.log` (`cmp`); **total 490 rejected controls** |
| TeX | three passes × two fresh builds; aux stable; **0 final warnings, missing characters or bad boxes** |
| PDF | **27 pages**; text and raster checks on every page; **byte-identical** to the shipped `paper/main.pdf` (`cmp`), first build = second build |
| Numbering | 83 labels; 60 equation numbers, consecutive per section (5/41/12/2); 7 citations; **16 numbered statements**, p02–p26 |
| Independent rebuild (`independent_build.py`, outside the package's scripts) | own three-pass pdflatex; own `cmp` against the replay copy **and the target's shipped PDF: identical**; SHA-256 `fb02683b…a673e`; 27 pages; 0 diagnostics; my 7 synthetic negative controls fired and 4 benign package-name lines were not flagged |
| Stray artefacts | no `.replay.*`, `.work` or `__pycache__` left; audit `tmp/` empty |

**Overclaiming scan** (`overclaim_scan.py`: STATUS, HANDOFF, milestone, AUDIT, all `.tex` files and the PDF text; 238 hits classified):
- "breakthrough" and "beat": **0** hits.
- "Rung 7": 2 hits, both "remain OPEN/open".
- "global": only disclaimers ("Global C-POS-HIGH and Rung 7 remain OPEN"; "no … global selection theorem"; the AUDIT row "Inferring global decay from longer preparation"), the conditional title of Prop 16 ("sufficient for global damping", with (4.1)–(4.2) stated as open), and a bibliographic title.
- "optimal": only "no … optimal horizon", "no optimality", and the [smooth] title.
- **Verdict: zero Rung 7 or global-damping overclaiming.**

---

## 8. Extra Phase B premise checks

- **(H-Per), period part, at k=2** (`hper_check.py`, `hper_circle.py`). This is new evidence for a Theorem 4 import.
  - In labels (a,c), dT/dℓ|_E has the sign of S = Ω_cQ_a − Ω_aQ_c.
  - **dT/dℓ|_E < 0** at all 235 grid labels with E < e_c (max S/(c−a) = −3.07e−3) and at all 119 labels near the triple point (max −2.95e−3).
  - At the triple point itself, s_* = 0.2617R² (the circular orbit at E = e_c, r_* = 0.512R), the limit is L(s_*) = −2.85e−3, stable for ε = 1e−2 … 1e−4.
  - The circular-orbit sign change does exist, but at s = 0.3497R², **outside D₀** (E_circ > e_c there), a margin of 0.088R².
  - T is maximal at the radial vacuum corner (T = 8.367245), with Ω_c = −0.204 < 0 there, so dT/dE > 0.
  - Controls: the harmonic well (S ≡ 0) and the isochrone (T_r = T_r(E)) were both rejected by the strict test.
  - (H-BS) is a [radial] computer-assisted bound and was not re-checked.
- **Cited clauses exist in the pinned inputs.**
  - [smooth]: Theorem A with (H-Per)/(H-BS) and the "p·H, 3/2 ≤ k < 7/2" clause; α_opt(2) = min(3, 5/2) = 5/2 matches (2.8).
  - [launch] HANDOFF: the causal inverse via [radial] Thm 1.1 and Shot 7 v2 Prop 31/Thm 32.
  - [echo] STATUS: Theorem 32, the spectral bridge into the occupied generator domain.
  - [rapid]: Theorem 2's first-moment obstruction at k = 3/2, cited correctly in closure.tex.

---

## 9. Blind vs unblinded: what changed

| Item | Blind (frozen 02:14:50Z) | Unblinded | Change |
|---|---|---|---|
| Counts | F0 SG0 LRG0 FS1 ES6 | F0 SG0 LRG0 FS1 **ES5** | ES-5 withdrawn |
| 16 results / 60 equations / numbering | 16 / 60 (5/41/12/2) from TeX parse | build.log and replay: 16 / 60 / 83 labels, pages p02–p26 | confirmed |
| 27 pages | predicted | confirmed by replay and own rebuild | confirmed |
| Package diagnostics test (2.15)? | predicted "no" | AUDIT: "do not enclose an operator norm"; B4 is a model Fourier integral | prediction confirmed; my §6 numerics are additional evidence |
| Package wording on CL, breakthrough, Rung 7 | predicted TeX clean; package files unknown | all package files clean ("solely a comparison of time scales"; Rung 7 OPEN) | ES-3 is about external framing only |
| ES-2 (α as "decay") | flagged in TeX | STATUS table repeats the "α" framing without the floor caveat | stands |
| ES-5 (gap modes in (R)) | flagged provenance | [radial] Thm 1.1 covers the gap, the edge, the bands and their endpoints | **withdrawn** |
| ES-1 (imports) | flagged | [smooth] certifies its hypotheses only at k = 3/2; the k = 2 transfer is the target's own bridge; period part confirmed (§8) | sharpened, unchanged in class |
| Thm 12–15 independent of Lemma 6 | from TeX ("independent of the first theorem") | HANDOFF: the prepared route uses only Lemmas 1, 2 and 8 | confirmed |
| Zero-height confinement, transition at L | verified in TeX | AUDIT failure-mode table states the same mechanisms | confirmed |
| Any verdict on the 16 results | as in §4 | identical | none |

---

## 10. UTC timeline (chronological; `[log mtime]` entries were reconstructed from file mtimes at 02:13Z)

| UTC | Event |
|---|---|
| 00:02:40 | audit directory created; TMPDIR/TMPPREFIX set to audit `tmp/` |
| 00:02:55 | START SHA-256 + stat pinned (21 files), hashlib and shasum |
| 00:03:04 | Phase A (blind) start, reading `paper/*.tex` only |
| 01:07:25 | reading complete (2127/2127 lines, 7 files); notes chunks 1–9 |
| 01:08:26 | `tex_structure.py`: 16 results, 60 equations, 6/6 controls rejected [log mtime] |
| 01:08:37 | `symbolic_identities.py`: 35/35 identities, 7/7 controls [log mtime] |
| 01:25:26 | `polytrope_numerics.py` run 1: 20/21 (my ad hoc N5a threshold; log kept) [log mtime] |
| 01:29:43 | `debug_fast_omega.py` [log mtime] |
| 01:30:39 | `lemma6_trace.py` start; exceeded the 600 s foreground limit and was moved to the background by the harness (see §12) |
| 01:42:18 / 01:42:53 | `exponents.py` run 1: 43/45 (my test-design errors); run 2: 46/46 [log mtime] |
| 01:45:44 | `lemma6_trace.py` finished (904.8 s); crude "VIOLATED" flag [log mtime] |
| 01:45:52 | `polytrope_numerics.py` run 2: 22/22 [log mtime] |
| 01:50:50–01:54:47 | `lemma6_highm` validation, level 0.25, convergence, level 0.90 [log mtime] |
| 02:04:02 | timeline note: lemma6_zoom started |
| 02:04:12–02:05:49 | `lemma6_zoom` runs; m ≥ 8192 aliasing diagnosed [log mtime] |
| 02:08:35 / 02:10:01 | `lemma6_resolved` levels 0.25 and 0.90: (2.15) confirmed [log mtime] |
| 02:13:24 | chunk 11 appended (flag retracted) |
| 02:14:50 | **BLIND FREEZE** (29 files; `chmod a-w`); target re-pinned and equal to START |
| 02:15:00 | **Phase B start** |
| 02:16:50 | replay tree built (32/32 hashes PASS) |
| 02:17:01–02:17:06 | replay run 1 (Python 3.15.0): exit 0 |
| 02:17:45 | independent rebuild run 1: substantive PASS; 2 false-positive grep FAILs of mine (log kept; timeline corrected at 02:18:19) |
| 02:17:45–02:17:51 | replay run 2 (Python 3.10.14): exit 0, identical output |
| 02:18:19 | independent rebuild run 2: ALL PASS |
| 02:24:13 | overclaim scan; ES-5 provenance; (H-Per) checks (run 1 control-design error kept; run 2 PASS) |
| 02:24:13 | END SHA-256 + stat pinned; comparison ALL PASS |
| 02:24:35 | writing this report |

---

## 11. START / END hash and stat table (target, 21 files)

Hash, size, mtime_ns, mode and inode are **identical START → END for 21/21 files**. `hashes/START_SHA256.txt` and `hashes/END_SHA256.txt` are byte-identical (both digest to `88471b8fc34633a958c4f656bc8f766597502e75f93a6a68e700cfb5713babb3`). Hashlib and shasum agree at both pins. The pre-unblind re-pin at 02:14Z also equals START.

| File | Size | SHA-256 (START = END) | mtime (UTC) | mode | inode | identical |
|---|---:|---|---|---|---:|---|
| HANDOFF.md | 6758 | `b0c3e6602adea51da1ae1327f4ba2ffd9604c3036037189cb41d06b0c98ce146` | 2026-12-19T21:22:27Z | 100644 | 218251072 | YES |
| PACKAGE.sha256 | 1652 | `039238e03f7ea17e391bf95b4bf0dd10da221e67c28ad9325c76571698b2b7d1` | 2026-12-19T21:25:30Z | 100644 | 218258407 | YES |
| STATUS.md | 6716 | `c2b7eddc5ef52ba4663883b844dc3e688c85621203c9080fbdd5faaa4a5f6ace` | 2026-12-19T21:21:04Z | 100644 | 218246208 | YES |
| milestone.json | 9299 | `66d43aa8788e7bafec0b3fdde544e47a3f096555f4ceefffa4cf5231c4f77f12` | 2026-12-19T21:25:30Z | 100644 | 218258406 | YES |
| paper/closure.tex | 4732 | `cf7da0c3abf432b6f5ecb3ea98bbc410430b26b5579e490870227f9529d5941e` | 2026-12-19T21:02:37Z | 100644 | 218242825 | YES |
| paper/current.tex | 10567 | `bd8915e80bba4e2dca0f6bdf5e6fc6c805f7babdb4c33fd02c51e579868279f8` | 2026-12-19T21:07:38Z | 100644 | 218226775 | YES |
| paper/lag.tex | 10001 | `8be85985adcd203306e6ce152a1130e27ce054141d651842c26e01c59a1aa81f` | 2026-12-19T21:10:07Z | 100644 | 218223965 | YES |
| paper/main.pdf | 535035 | `fb02683ba2b85e3befa6dbe8aa78a22b51fd226a08a585533e334760a6ec673e` | 2026-12-19T21:19:55Z | 100644 | 218245989 | YES |
| paper/main.tex | 6429 | `041c69b81eb0a07d6e470936571734623dfb51198a52b31f0bbe95d1f643e85e` | 2026-12-19T21:19:53Z | 100644 | 218242994 | YES |
| paper/precision.tex | 5143 | `2bd62f2d78a44f568a9c66b08ae380095a5de157338660b2c09c5353007fbe02` | 2026-12-19T21:17:45Z | 100644 | 218245304 | YES |
| paper/result.tex | 36855 | `b6cbb94a13e6eb0293c79c1bb9fbe497609e8a37c209eddbeaef2136a0655f65` | 2026-12-19T21:08:45Z | 100644 | 218228177 | YES |
| paper/tube.tex | 28095 | `c44eacb8f75e6c5bed1795173f6f0ab67607c021d7be2eda5be8c329c02d5e35` | 2026-12-19T21:17:45Z | 100644 | 218224435 | YES |
| verify/AUDIT.md | 6149 | `389539b6926f9b3acf492c946913de109acbc7896b4cbc81d0f2bf26afe7465a` | 2026-12-19T21:24:42Z | 100644 | 218257915 | YES |
| verify/INPUTS.sha256 | 1243 | `d5033106781f3ee0a393fcf16fa3df46c15c8839ace1477c64340006c5db95e0` | 2026-12-19T21:18:11Z | 100644 | 218245816 | YES |
| verify/build.log | 610 | `0355ae1e639296986c5b29d18421f8657e850d73a1314d7baa6ff554b1388a4e` | 2026-12-19T21:19:55Z | 100644 | 218245988 | YES |
| verify/check.py | 8304 | `6185ccae8e2926ec7e5af0900d058d566d0224e34dc3b09e26f7a65e7c15e3f5` | 2026-12-19T21:25:30Z | 100644 | 218245942 | YES |
| verify/exact.log | 554 | `5b89b4bde9510de0ab5f4fd06bf4710e07e9829f5324e454f69d1ce17b5caa38` | 2026-12-19T21:18:01Z | 100644 | 218245431 | YES |
| verify/exact.py | 4633 | `4097b0643561421220b4b1e9914f97f1ea10010ff9a48f47c19977d2acf6a8d4` | 2026-12-19T21:18:01Z | 100644 | 218243457 | YES |
| verify/numerical.log | 513 | `84975cb885b79f29dc969306be4dc12e37534c51f275497e14fcd9a61b723480` | 2026-12-19T21:16:22Z | 100644 | 218245432 | YES |
| verify/numerical.py | 5851 | `b4cff94b4dc86f2277b50a0e4a7375fc9b3e6a7a97ed69da23ab03cc22e401bd` | 2026-12-19T21:16:21Z | 100644 | 218243751 | YES |
| verify/reproduce.sh | 2048 | `384ecff28270ad3af496dcb30258d5635e51f58fff9fb4ec2052afeefef9d013` | 2026-12-19T21:25:30Z | 100644 | 218245981 | YES |

Sibling inputs: all 11 re-hashed in place at END and equal to the INPUTS.sha256 pins.

---

## 12. Process disclosures and deviations

**1. Harness writes under /private/tmp (outside my control).**
- `lemma6_trace.py` ran for 904.8 s, beyond the 600 s foreground limit. The harness moved it to a background task (`bwj236e23`) and captured its stdout under `/private/tmp/claude-501/…/tasks/`. The script itself wrote only into `blind/logs/`.
- The harness's Bash wrapper also records the working directory in `/tmp/claude-*-cwd` files on each call.
- Neither write was made by my commands. Every later long job was split so it finished well under 600 s.

**2. Everything else stayed inside the audit directory.**
- I made no writes outside the audit directory, used no here-docs, and wrote every script with the Write tool.
- `diff` comparisons used zsh process substitution, which uses `/dev/fd` pipes; TMPPREFIX pointed at the audit `tmp/`, which is empty at the end.
- **Zero git commands.**
- **No shared registry or handoff update.** The user's override of the CLAUDE.md research-handoff instruction was honoured.

**3. Read-only discipline.**
- The target and all siblings stayed read-only, proven by the hash+stat comparison for the target and the in-place hash check for the 11 inputs.
- The replay ran only on copies.
- `polytrope_core.py` from the frozen `blind/` was imported read-only by the Phase B (H-Per) scripts; the freeze was re-verified intact at END (29/29).

**4. My own test-design errors (logs kept, none affected any verdict on the target).**
- `polytrope_numerics` N5a: an ad hoc ratio threshold.
- `exponents.py`: a float grid that landed on γ = 1−1/m, and one test outside the small-δ regime.
- `lemma6_trace`: the crude growth criterion, which I retracted.
- `lemma6_zoom`: label-grid aliasing at m ≥ 8192.
- `independent_build` run 1: bare `warning`/`rerun` patterns matched package names.
- `hper_check` run 1: an anti-well control whose expected sign flip was wrong, plus near-circle points not filtered to the support.
- `hper_circle` run 1: the import executed `hper_check`'s exit.
- One timeline entry logged the exit code of `cat`; I corrected it with an appended CORRECTION line.

**5. Toolchain.** Replay 1 used the reference Python 3.15.0, by putting `/opt/homebrew/bin` first in PATH. Replay 2 used the default Python 3.10.14 as a cross-version check. Every Python run of mine used `-B`, single-thread variables, and TMPDIR inside the audit directory.

---

## 13. Artifact index (inside the audit directory)

- `blind/BLIND_NOTES.md` (chunks 1–11)
- `blind/BLIND_VERDICTS.md`
- `blind/scripts/*.py` (10)
- `blind/logs/*.log` (17)
- `hashes/`:
  - `START_*`, `END_*`, `PREUNBLIND_TARGET_*`;
  - `BLIND_FREEZE_SHA256.txt` and its stat and shasum cross-checks.
- `unblinded/scripts/`: `setup_replay.py`, `independent_build.py`, `overclaim_scan.py`, `hper_check.py`, `hper_circle.py`, `compare_start_end.py`
- `unblinded/logs/`:
  - `setup_replay.log`;
  - `reproduce_with_inputs_py315.log` and `reproduce_with_inputs_py310.log`;
  - `independent_build*.log`, `overclaim_scan.log`, `hper_*.log`, `compare_start_end.log`, `shasum_start_end.log`.
- `unblinded/build/`, `unblinded/build_run1/`: own-rebuild outputs.
- `replay/landau-damping/…`: the isolated mirrored replay tree.
- `TIMELINE_UTC.tsv`

**Bottom line.**
- The package is a careful, honestly scoped conditional research draft. Its 16 results survive a hostile blind reading, exact and numerical re-derivation, and a direct operator-norm attack on its most delicate lemma.
- Its reproducibility claims all hold, down to a byte-identical PDF.
- What remains open is what the package itself says is open:
  - global C-POS-HIGH and Rung 7;
  - (4.1)–(4.2);
  - independent review of the computer-assisted premises from [radial], and of the k=2 transfer of (H-Per)/(H-BS).
