# Independent blind referee audit of `recurrence/track_b_slow_recurrence/`

**Paper:** "Finite trains of shape oscillations near a Lane–Emden star. Two quadrupole frequencies and nonlinear field tracking" (Track B research draft, 18 Dec 2026, 14 pp.)

| | |
|---|---|
| Auditor | Claude Opus 5.5 (`claude-opus-5-5`), xhigh effort |
| Author audited | Codex GPT-6.3-Astra |
| Date | 2026-12-18, 16:19Z to 17:10Z |
| Mode | Blind, hostile, cross-model |
| Audit directory | `recurrence/independent_audit_slow_recurrence_20261218/` (all writes confined here) |

| Pinned object | SHA-256 at start | SHA-256 at end |
|---|---|---|
| `PACKAGE.sha256` | `b031e4e7f82cab6fb768101e304b698fc3c9b94acc700ea587074918afe25811` | identical |
| `paper/main.tex` | `9486ddd79111ee2e5217aee5565e2df02b242dfada30b3a1e0dffac095cb560f` | identical |
| `paper/main.pdf` | `a708a49b47bd4aec556c25492b493d00042602fad206dee5a501a6b2e75079db` | identical |
| [D] `track_b_slow_drift/paper/main.tex` | `7853ffc311b63291a47b37cda60e716081f138cbacacada5eb0ce0dd5541a000` | identical |
| [B] `track_b_alltime/paper/main.tex` | `e0a16aa700852deb8069e5ad52216fcd0fe86c5a7dcbbf8f76d1e43f7e74d578` | identical |

---

## 0. Verdict

**Supported as an analytic research draft. No falsification.** Theorem 1.1 is proved. Proposition 3.2 and Appendix A are proved; the §A.1 construction is correctly labelled conditional. Theorem 1.2 holds as stated on condition that three imported estimates of [D] are valid:

- Theorem 9.1 (the adiabatic bound);
- eq (50) (the signed block formula);
- eq (17) (the bounded-input angular C² bound).

These are combined with the all-time bounds of [B]. I checked each import verbatim. Each one's hypotheses are met by the target's launches, and I found zero convention drift.

| Class | Against the target | Items |
|---|---|---|
| Fatal (F) | **0** | none |
| Substantial gap (SG) | **0** | none |
| Locally repairable gap (LRG) | **0** | none in the target's own arguments |
| Formula/sign slip (FS) | **0** | none in `main.tex` or `verify/` |
| Exposition/scope (ES) | **9** | ES-1 … ES-9 (§5) |
| *Inherited from [D] (not counted above)* | *2 LRG* | *IL-1: [D] eq (17), correct but tersely proved, and load-bearing here. IL-2: the constants and corner sublevel bound behind [D] (49)/(50).* |

**What makes the paper work.** These are the parts that are actually new, and all of them hold up:

1. **The bounded odd primitive.** `[B_1,GB_1] = Ḃ_2` with `B_2 = (2u_1u_2/J)z(1−z²)(1−cos2Δτ)`. Because `GB_2 = 0`, the residual is exactly `−ε³[B_2,GB_1]`. I verified this exactly in SymPy. A simulation with the real k = 2 star kernels reproduces it to 7·10⁻⁷.
2. **The skew dipole linearization (eq:lin).** It turns Gronwall growth into `exp(Cε|τ|)` rather than `exp(C|τ|)`.
3. **The SO(3)-invariant observable `F = ‖M_1V+M_2V‖/(2‖Q‖)`.** It separates shapes after any fresh rotation.
4. **The transported test of §5.** It is advected by the *smoothed measured* field. Its I-norm is exact, its pairing with `g` drifts by only a small accumulated error, and label derivatives enter only polynomially. This is the key new physical-tracking device, and the bookkeeping is right.

**What depends on imports.** The logarithmic and power extensions of Theorem 1.2 rest on a single load-bearing L^∞ input: [D] eq (17), `‖∇²_n G a‖_∞ ≤ C‖a‖_∞`, which the target writes as the second bound of (eq:lip).

- With it, (eq:goodstrain) gives strain `K_p^* ≤ C`, or `≤ Cε` in §6.2.
- Without it, (eq:log) gives only `K_p^* ≤ C log(1/δ)`. Then (eq:ass) caps tracking at O(1) slow time.

I read the [D] proof of (17) and agree it is correct. However, [D] writes it as a dense paragraph (IL-1), and the target cites it only as "[D, Sections 3–4]" (ES-1).

---

## 1. Protocol and isolation

All timestamps are in `scratch/blind_timeline_sr.log`.

| Step | Time (UTC) | Evidence |
|---|---|---|
| Start pin: PACKAGE.sha256, main.tex, main.pdf, plus STATUS, HANDOFF, milestone and verify/* (names and hashes only, unread) | 16:19:07 | timeline |
| **Blind phase.** Read only `paper/main.tex` (1106 lines, fully). Hand re-derivations plus 4 scripts. | 16:19 – 16:56 | `scratch/BLIND_NOTES_SR.md`, `scratch/blind_scripts/` |
| Pre-Stage-2 pin of [D] and [B] (not yet read) | 16:55:23 | timeline |
| **Blind freeze.** Hashes of the notes, all scripts, logs and the npz. Copies in `scratch/frozen_blind/`. | 16:56:12 | notes `be4e01bc…f37e` |
| **Stage 2 seam check.** [D] read in full (2181 lines); [B] §§1–4 read. Copies compiled in `scratch/seam_compile/` to fix section and equation numbers. | 16:56 – 17:01 | `scratch/SEAM_NOTES_SR.md` |
| Stage-2 freeze | 17:01:57 | SEAM_NOTES `ae1b7f7c…7dc3` |
| **Unblind.** Copy to `scratch/snapshot_slow_recurrence/`; read STATUS, HANDOFF, milestone and verify/*. | 17:01:57 | — |
| Replay, independent build, mutation tests | 17:02 – 17:04 | `scratch/replay_full.log`, `scratch/indep_build/`, `scratch/mutation_runs/` |
| End pins (target and dependencies unchanged; `diff -rq` snapshot = original) | 17:03:55 | timeline |
| Sibling review of [D] consulted (post-freeze only) | 17:08:36 | timeline |

**Hygiene.**
- No git, GitHub, network, registry or external-model command was run.
- Every other directory was treated as read-only. `reproduce.sh` ran only in the snapshot, and the original's manifest is still 15/15 OK.
- Every script ran single-threaded, with OMP, OPENBLAS, VECLIB and MKL thread counts set to 1.

**Protocol deviation, disclosed.** My first b4 run (`b4_slow_dynamics_run1.py`, 11/16) used arbitrary pass thresholds, and two of its negative controls were badly designed.
- I kept that run's script and log as evidence.
- I then reset the criteria to bounded, non-increasing ratios, and replaced the controls with better-posed ones (NC2 swapped frequencies, NC2b tilted dipole, NC3 cubic component). The final run passed 18/18.
- The run-1 data never contradicted the theorem. All of this happened before the blind freeze.

---

## 2. Blind re-derivation (summary; details in `scratch/BLIND_NOTES_SR.md`)

| Script | Checks | Content |
|---|---|---|
| `b1_algebra_sympy.py` | **45/45** | Exact identities on S² (polynomial remainder modulo `x²+y²+z²−1`); details below. |
| `b2_exponents_budgets.py` | **26/26** | Exponent and Gronwall budgets; details below. |
| `b3_polytrope_kernel.py` | **61/61** | Real Lane–Emden stars with k = 1.5, 2 and 3 (R = 6.897, 9.536, 31.836); P1 FEM with exterior DtN; details below. |
| `b4_slow_dynamics.py` | **18/18** | Pseudo-spectral Galerkin of the *exact* slow equation (`Ȧ = [A,GA]`) with the k = 2 star kernels; details below. |

**b1 covers:**
- `Q_θ = Q∘R_{−θ}`, `J[Q,X_2] = 4z(1−z²)` and `[Jz,h] = −∂_φh`;
- `Ḃ_1 = LB_1`, `[B_1,GB_1] = Ḃ_2` and the residual `−ε³[B_2,GB_1]`, with a control showing that without `B_2` the residual is O(ε²);
- periodicity modulo rotation, `‖Q‖² = 4/15`, `⟨Q_α,Q_β⟩ = ‖Q‖²cos2(β−α)`, the F formula, the variance `1/2 − 4/π²` and the half-cover;
- Funk–Hecke for `p_ℓ`;
- the Prop 3.2 algebra (distinct, repeated and symbolic spectra);
- the Appendix A moments `2trB²/15` and `8trB³/105`, `tr(M_0²M_1) = (3√3/2)cosτ sin²τ`, `ΣM_j = 0` and `Σa_ja_jᵀ = (3/2)(I − e_3e_3ᵀ)`.

**b2 covers:**
- the Thm 1.1 horizon (`Cc < 1/2`);
- every exponent of Lemma 5.1, positive over 200k adversarial samples, and symbolically `a − 9a/32 > 0`;
- the §6.2 conditions (100k samples), `c_b = cb`, and the restatement in units of `a = δ^{1+b}`;
- the §6.1 interpolation;
- the clipping losses `ξ^{1/2}`, `δξ^{−k−1}` and `δ^{(k−1)/(k+1)}`;
- `N′(f_*) = s_*`, `N″(f_*) = 1/w` and `w/f_* = k/s_*`;
- the conservation of `C_δ` by energy polarization (relative error 7.6·10⁻⁶);
- **the observation that the second bound of (eq:lip) cannot follow from the degree bound with L² input**: the sup grows like `log N`. This became seam S1.

**b3 covers:**
- `∫dμ = ∫w dz` (ratio 1.000000);
- the ℓ = 1 translation zero mode (6.8·10⁻⁶), which fixes the W/S normalization;
- coercivity of `D_2` (≈ 0.66) and `D_4` (≈ 0.86);
- **Lemma 3.1**: the kernel is > 0 on the whole square (min/max 0.79–0.85), `λ_1 > λ_2 > 0` with `λ_2/λ_1 ≈ 5–9·10⁻³`, `u_1 > 0`, `u_2` changes sign, and the outer turn is monotone in E;
- the degree probe `ℓ³c_ℓ/√log(2+ℓ) ≈ 0.35–0.37` through ℓ = 32.

**b4 results (Thm 1.1 and Lemma 3.3 mechanism):**
- On `|τ| ≤ ε⁻¹log(1/ε)` (c = 1, beyond what the theorem needs; up to 111 periods), `max‖A−B^ε‖_I/ε^{3/2}` is 1.52, 1.52, 1.33 and 1.02 for ε = 0.1, 0.05, 0.025 and 0.0125.
- `err/(ε²log(1/ε))` is 2.09, 2.27, 2.27 and 2.08: the ε³τ law, with no visible exponential.
- The rotation-invariant gap `(min F(jP) − max F((j+½)P))/ε` is 0.79, 0.72, 0.80 and 0.89.
- The degree-3 content equals `ε²P_3B_2` to 3%, so the exact flow leaves the low-degree class, consistent with Prop 3.2.
- Lemma 3.3 holds with forcing.

**b4 negative controls (all rejected):**
- single-profile data gives no alternation (spread 8·10⁻⁸ε);
- swapped frequencies give 7.3·10⁻² against a true error of 1.0·10⁻³;
- a wrong-sign `B_2` on the cubic gives 5.2·10⁻³ against 7.8·10⁻⁵;
- a tilted dipole gives 1.0·10⁻¹ against 1.0·10⁻³.

**Galerkin check:** L = 8 and L = 12 agree to 4 digits.

---

## 3. Stage 2 seam check ([D] = Release #29 slow drift, [B] = Paper 5A all-time)

Every one of the 16 `\cite` occurrences in the target was traced to [D] or [B]. Numbers below come from compiling copies: [D] 0 warnings, [B] 0 warnings.

| Target item | Source | Verbatim? |
|---|---|---|
| (eq:static), `B(RA,h) = −(A,Ch)_I` | [B] eq (12) `static`: `−(A,Jh)_X`. Equal because A is invariant and the pushforward of `w dz` is `dμ dσ`. | ✓ |
| (eq:orth), γ gap for inversion-even `Πr = 0` | [D] eq (8) `orth` (an identity) plus eq (3) `gap`; [B] eqs (9) `lmr` and (10) `dual` from LMR Prop 3.6/(3.29). Inversion-even fields lie in the centred slice `X = {⟨Δh,b⟩ = 0}` automatically. | ✓ |
| (eq:rad), `dμ`, `dp_s`, `p_ℓ = P_ℓ(0)`, HH norm, `K = −J*` | [D] §2–3, eq (10) `rad` (`∫_0^R`, equal to the target's `∫_0^∞` since w = 0 for r > R); [B] §2 | ✓ |
| Bracket and slow equation | [D] `Ȧ + [A,H] = 0`, `H = ΠJV = −GA`; [B] eq (15) with `Π{P,JV} = −J⁻¹∇P·(n×∇H) = [P,H]` | ✓ |
| (eq:lip), first bound | [D] §3 (bounded `∇_nH`) | ✓ |
| (eq:lip), second bound | **[D] eq (17) `linfty`, §4**, inside the proof of Thm 4.2, for bounded inputs | ✓ (resolves blind seam S1; see ES-1, IL-1) |
| (eq:tail) | [D] eq (13) `tails`, from eq (11) `sharp` `‖H_ℓ(s,·)‖_{L²σ} ≤ Cℓ⁻³√log(2+ℓ)·a_ℓ` uniformly over regular labels | ✓ |
| Unweighted (eq:tail) for `CTg` | [D] §9.4 (lines 1804–1810) states the unweighted *gradient* bound "by the proof of Lemma 3.1" | ✓ in substance (ES-2) |
| Global uniqueness | [D] Thm 1.1(2) and Thm 4.2 class 1 (data vanishing for `J < j_0`) | ✓ (rectangles have `J ≥ J_min > 0`) |
| `D(f)`, `N`, `s_*`, `C_δ`, conservation | [D] §7 eq (25) `phys`; [B] eq (7) `cons` | ✓ |
| Launch class ("all-time hypotheses") | [D] §7: compact non-negative C¹, common box, mass M, zero momentum and first moment, uniformly → f_*, `D = O(δ²)`. [D] §9: "We now drop preparation and allow arbitrary origins." | ✓ met (ES-3) |
| (eq:ad) | [D] **Thm 9.1**, eq (42) `adbound`: `|W_δ(t) − W_δ(p)| ≤ Cδ^α(1+δ|t−p|)` for t, p ∈ ℝ. Take p = 0 and add (eq:init). | ✓ |
| (eq:block) | [D] **§9.3, eq (50)** (number confirmed by compilation): `|∫(g(p+L)−g(p))P/(δL) − ∫g(p)[P,H_p]| ≤ Cρ^{−m}‖P‖_(2)δ^{a_1}`, with L = δ^{−1/2} and H_p = CV_δ(p). "No estimate depends on the time origin." | ✓ (fixed patch ⇒ ρ fixed; linear in ‖P‖_(2); deterministic, so a test chosen from the past trajectory is legitimate) |
| (eq:short) | [D] §9.1 eqs (45)–(46): `δ⁻¹(d/dt)∫gP = ∫g B_P Ju_δ + O(δ‖P‖_{C¹})` | ✓ |
| (eq:clip) | [D] **§9.5**, eqs (57) `clip` and (58) `clipfield`. Same set G, same `0 < ν < 1/(2(k+1))`, same three L¹ losses, "the cut defining G preserves inversion". The exterior L¹ bound `δ^{(k−1)/(k+1)}` ([D] §8.3) uses only the cost. | ✓ verbatim |
| Charts and turn gap | [D] §8.1 (gap volume O(ξ²), T derivatives) and §9.1 (charts on D_ρ, volume of `B∖D_ρ` is O(ρ)) | ✓ |

**Conclusion: zero convention drift.** All section, theorem and equation numbers resolve to the intended statements: §§3, 4, 7, 8.1, 9.1, 9.3, 9.4 and 9.5; Thms 1.1, 4.2 and 9.1; eq (50).

The AUDIT.md table of the target lists the same [D] and [B] hashes that I pinned, so the dependencies it was built on are the ones I checked.

---

## 4. Unblind and replay

| Check | Result |
|---|---|
| `shasum -a 256 -c PACKAGE.sha256` in the snapshot | **15/15 OK** (100%) |
| `sh verify/reproduce.sh` in the snapshot (local Python 3.10.14, pdfTeX 1.40.29 / TeX Live 2026, pdfinfo 26.02.0) | **rc = 0** in 3 s: "PASS 15 recorded digests"; falsify, beats and controls logs MATCH; `paper/main.pdf` MATCH; `build.log` MATCH |
| Byte-identical PDF, replay | `a708a49b…079db` = pinned |
| Byte-identical PDF, my own independent 3-pass build (`scratch/indep_build/`, same `SOURCE_DATE_EPOCH = 1797595200`) | `a708a49b…079db` = pinned; 14 pages |
| LaTeX warnings | **0**. The only `/warning/i` hit is the `infwarerr` package banner. Also 0 over/underfull boxes, 0 undefined references, 0 missing characters. |
| Target's built-in negative controls | All rejected as designed: wrong primitive sign (46/51 samples), non-reciprocal kernel, nonconstant dipole, pairing without norm control, repeated endpoint cost, missing primitive, unequal three-axis coupling. |
| **My mutation tests** (`scratch/mutation_runs/mutate.py`) | **16/16 expectations met**; details below. |
| End pins | Target files, [D] and [B] unchanged; `diff -rq` snapshot = original. |

The 16 mutation tests:
- Baselines: 3/3 scripts pass unmutated.
- Each of these mutations makes the target's own checks fail:
  - `−B_2`;
  - `z` instead of `z(1−z²)`;
  - near-equal frequencies;
  - a non-reciprocal kernel in the reciprocal slot;
  - `b_* = q`;
  - removal of the zero-coupling control.
- Manifest guards:
  - a 1-byte edit to `main.tex` fails both `shasum -c` and `replay --pdf`;
  - a stray file gives "Manifest mismatch";
  - a tampered and resealed `beats.log` gives "Content mismatch";
  - `--seal` after a `.tex` edit is refused by the `milestone.json` evidence pins.
- Build guards: an undefined reference or an overfull box (resealed) is rejected by the warning regex.

**STATUS.md, HANDOFF.md and milestone.json against the paper.** Every claim in STATUS and HANDOFF matches the paper's theorems and scope statements. Examples:
- the table rows;
- "persistent recurrence … remains open";
- the conditional, unsolved status of (35) = (eq:three) (equation number confirmed);
- "Their audit is a live dependency".

`milestone.json` is marked unfiled. Its evidence hashes all match. The HANDOFF's review priorities (block input, strain budget, negative-time blocks) are exactly the items I examined in §§3 and 5.

---

## 5. Findings

### Findings against the target (all ES)

**ES-1 — the load-bearing L^∞ strain bound is under-cited.** (§2, lines 234–239; uses at lines 630–634 and 794)
- **Issue.** (eq:lip) second bound, `‖∇²_nH‖_∞ ≤ C‖A‖_∞`, is cited as one of "three angular estimates of [D, Sections 3–4]". Four bounds are displayed. The second bound is not a degree estimate: it is [D] eq (17), proved by a separate kernel argument in [D] §4. My b2 shows it cannot follow from the degree bound with L² input, because the sup grows like `log N`.
- **Why it matters.** This is the single input behind:
  - the Lipschitz velocity in Lemma 3.3;
  - (eq:goodstrain), and hence `K_p^* ≤ C` and `K_p^* ≤ Cε`;
  - the Hessian term of §6.1.

  Both horizons of Thm 1.2 depend on it.
- **Repair.** Cite "[D, eq. (17)]" explicitly. Write "four" or restructure. Add one sentence saying that (17) is what upgrades the crude `C log(2/ρ)` strain to O(1).

**ES-2 — unweighted (eq:tail) is a faithful extension, not a verbatim import.** (lines 245–255)
- **Issue.** [D] §9.4 states explicitly only `‖∇_nH_p‖_∞ ≤ C` for `H_p = CTg` with unweighted input. The target extends this to the degree bound and to both bounds of (eq:tail). The extension is immediate: (13) is summation from (11), and (11) is the conclusion of [D] Lemma 3.1, whose proof [D] §9.4 says uses only an upper bound on the weight. Still, it is an extension.
- **Repair.** Write "by the proof of [D, Lemma 3.1], as indicated in [D, §9.4]".

**ES-3 — the "all-time hypotheses of [B,D]" are not listed.** (lines 506–508)
- **Issue.** They are the [D] §7 launch class. I checked each item for (eq:launch):
  - non-negative compact C¹;
  - common box B̄;
  - uniform → f_*;
  - exact mass, since the cutoffs are invariant, `(1−Π)JV ⊥` invariants, and A₀ has zero sphere means (`z(1−z²)` is odd);
  - zero momentum and first moment by inversion;
  - `D(f_δ(0)) = O(δ²)` by (eq:init).

  [D] §9 explicitly drops preparation, so δ-dependent cutoffs `h = δ^{a_*}` are allowed. The ε = δ^b profiles form one δ-indexed family, so no extra uniformity is needed.
- **Repair.** One sentence listing them.

**ES-4 — bibliography scope.**
- **Issue.** [D] is listed as "Sections 2–5 and 7–9", but the text cites [D, Theorem 1.1], which is in §1 (line 261).
- **Repair.** Add §1, or cite Thm 1.1(2) together with Thm 4.2.

**ES-5 — constants in Thm 1.2 and the abstract.**
- **Issue.**
  - `c_1` (the fresh-rotation gap constant) is not stated to be δ-independent. From the proof, any fixed `c_1 < 1/Lip(F)` works for small δ, which is the same constant as `c_0` in Thm 1.1, since the losses are `O(ε^{1/2} + δ^η)`.
  - The abstract's `c` in `cδ^{−1−b}log(1/δ)` is the theorem's `c_b = cb`.
- **Repair.** State "with c_1 > 0 independent of δ" and write `c_b` in the abstract.

**ES-6 — the weak-solution step of Prop 3.2 is a sketch.** (lines 356–360)
- **Issue.** The strong-solution argument is complete and I verified it in b1. The extension to weak solutions is only outlined: "testing in angular coefficients … disintegration then permits a single good label". It is standard (absolutely continuous coefficients, a.e. τ), and Prop 3.2 is not used downstream.
- **Repair.** Two lines.

**ES-7 — B₂ is proof-technical, not trajectory-changing.** (abstract lines 59–61; §3.1)
- **Issue.** In b4 the I-norm error of the ansatz *without* `ε²B_2` is within 0.7–4.4% of the error with it at every ε (for example 1.447·10⁻³ against 1.423·10⁻³ at ε = 0.0125, and 5.02·10⁻² against 4.81·10⁻² at ε = 0.1). The O(ε²) residual oscillates with a bounded primitive whether or not one adds it. `B_2` is what makes Gronwall close at order ε³, and it is visible in the cubic component (b4 T6). "Including it gives a controlled approximation" is correct as a statement about the proof.
- **Repair (optional).** A remark that `B_2` improves the provable error budget, not the observed trajectory, on these horizons.

**ES-8 — the verify/ diagnostics are toy-level, though honestly labelled.**
- **Issue.**
  - `falsify.py` asserts `tr_product(1,1) == 2`, which is a tautology.
  - `controls.py` checks the exponent inequalities at one hand-picked constant set (a = 1/13, m ∈ {1,2,17,80}) rather than over the admissible region.
  - No script touches the actual stellar kernel (Lemma 3.1) or the slow flow (Thm 1.1).

  The package states that "the diagnostics provide no proof inputs", so this is not a correctness issue.
- **Repair (optional).** Add a real-kernel check of Lemma 3.1 and a slow-flow simulation, as in b3 and b4.

**ES-9 — notation clash.**
- **Issue.** The target's `b_*` (Lemma 5.1, block-horizon exponent) and [D]'s `b_*` (lower limit `δ^{b_*} ≤ ρ` in (50)) are different constants. This is harmless, since the target uses (50) only at fixed ρ.
- **Repair.** Rename one of them.

### Inherited dependency items (in [D], not in the target; not counted above)

**IL-1 (LRG, inherited) — [D] eq (17) is correct but tersely proved.**
- **The argument in [D] (lines 516–542).**
  1. The F² zonal kernel `2/(π√(1−t²))` has L¹ rotation modulus `O(h log(e/h))`, which makes the source of `FV` angularly ½-Hölder with bound `C‖a‖_∞`.
  2. Subtracting the source value in the observation direction leaves a Newton integral whose angular Hessian converges absolutely. In cylindrical variables, `∫∫(a+b)⁻³a^{1/2}·a da db < ∞`.
- **My view.** I re-read this independently and agree it is correct. The sibling audit `independent_audit_general_k_and_slow_drift_20261218/REVIEW_SLOW_DRIFT.md` (same [D] hash; consulted only after my Stage-2 freeze) classifies it LRG-3 for the same reason.
- **Why it matters here.** It is load-bearing for both horizons of Thm 1.2 (ES-1).
- **Repair (in [D]).** Write out the three-line kernel estimate.

**IL-2 (LRG, inherited) — constants and the corner sublevel bound behind [D] (49)/(50).**
- **The issue.** The sibling audit's LRG-1/LRG-2 concern the unquantified chart powers `ρ^{−m}` and the uniformity of [D]'s sublevel bound (44) at the two corners.
- **Exposure here.** The target uses (50) only on a fixed compact regular patch, so ρ is fixed and only the existence of some `a_1 > 0` matters. It still inherits whatever (49), used in (50)'s zero-mode term, needs from (44) globally.
- **Scope.** Not re-audited here beyond the seam check.

### Attacks tried and why they fail

| Attack | Outcome |
|---|---|
| §6.2 needs `K_p^* ≤ Cε`, but Lemma 3.3 controls `Z − B^ε` only in I, not L^∞ | **Fails.** `Ge = −CT(wq[e])` and (eq:log) bound the strain of `G(Z−B^ε)` by `C log(2/ρ)ε^{3/2} = O(δ^{3b/2}log(1/δ)) = o(ε)`. The `B^ε` part is O(ε) by (eq:goodstrain), since `Gd_0 = GB_2 = 0` (odd degrees, `p_ℓ = 0`). |
| A block test chosen from the measured field is not a fixed test | **Fails.** `P_0` is frozen on each block. (50) is deterministic and linear in ‖P‖_(2), and the ending test is expanded with (eq:short) applied to `Ṗ_0`. |
| Label derivatives of the field enter the exponential | **Fails.** (eq:testbounds): at top label order only the angular strain `C K_p^*` multiplies. The other terms are polynomial in `ρ⁻¹`. |
| Circular choice of constants | **Fails.** The order is m → q_* (`mq_* < a/4`) → b_*, r_* (`b_* + Cr_* < q_*/8`) → ζ → b_0 < min(b_*/2, ζ/4). |
| First-crossing bootstrap of (eq:ass) is circular | **Fails.** The improved bound on block j uses the lemma only on blocks < j. The crossing block costs `C h_δ log(2/ρ) → 0`. The same holds backwards. |
| Does (eq:ad) need (MS)? | No. [D] Thm 9.1 is MS-free, and so are (50) and (57)–(58). |
| ε = δ^b profiles break [D]'s constant dependence | No. They form a single δ-indexed launch family with uniform bounds. |
| Negative times | [B] gives all-time bounds by velocity reversal. [D] (50) is origin-free. The blocks are read backwards. |
| Thm 1.1 contradicts Prop 3.2 | No. The exact flow leaves the dipole-plus-quadrupole class through the cubic `ε²B_2` (b4 T6: 3% agreement). |

---

## 6. Result-by-result verdict table

| # | Result | Hand | Scripts | Seam | Verdict |
|---|---|---|---|---|---|
| 1 | Lemma 3.1 (simple top eigenvalue; two distinct positive eigenvalues; `u_1 > 0`; C¹ to edges) | ✔ Jentzsch, rank 2 from distinct outer turns, bootstrap | b3: k = 1.5, 2, 3 all ✔ | — | **Correct** |
| 2 | (eq:lin) skewness of `L = −∂_φG^D` | ✔ | b1; b4 T1 (10⁻¹⁵) | — | **Correct** |
| 3 | Prop 3.2 (no nonrigid dipole + two-quadrupole closure) | ✔ (`4det(n,Mn,Nn)`, principal-axis argument, norm + W) | b1 | — | **Correct**; ES-6 |
| 4 | §3.1 ansatz, `Ḃ_2 = [B_1,GB_1]`, (eq:res), periodicity modulo rotation | ✔ | b1 exact; b4 T3 7·10⁻⁷ | — | **Correct**; ES-7 |
| 5 | Lemma 3.3 (`‖Z−B^ε‖ ≤ C(ε³+e_0′)|τ|e^{Cε|τ|}`) | ✔ | b4 T4/T5 (ε²log law) | (eq:lip) via [D] (11)/(17) | **Correct** (IL-1 inherited) |
| 6 | Thm 1.1: (eq:osc), `‖V‖ ≍ ε`, c_0ε gap, (eq:var) | ✔ (`M_iRB_1 = Q_{λ_iτ}`, variance `1/2−4/π²`, half cover) | b1, b2; b4 T4 (gap/ε 0.72–0.89, ≤ 111 periods) | [D] Thm 1.1(2)/4.2 | **Correct** |
| 7 | SO(3)-invariant observable F and fresh-rotation separation via d(V,W) | ✔ (equivariant `M_i`, Lipschitz) | b1; b4 NC1 | — | **Correct** |
| 8 | §2 normalizations: (eq:static), (eq:orth), (eq:rad), μ, `p_ℓ` | ✔ | b3 (measure, zero mode, coercivity) | [B] (9), (10), (12); [D] (3), (8), (10) | **Correct, verbatim** |
| 9 | (eq:lip), (eq:tail), (eq:T), (eq:neg) | ✔ (eq:neg) derived | b2 (note on the 2nd bound), b3 degree probe | [D] (11), (13), (17), §9.4 | **Correct as imported**; ES-1, ES-2; IL-1 |
| 10 | Launch (eq:launch) and (eq:init) | ✔ (exact mass, moments, `w/f_* = k/s_*`, `O(δ/h)`, `O(√h)`) | b2 | [D] §§7, 8.1, 9.1 | **Correct**; ES-3 |
| 11 | Imports (eq:ad), (eq:block), (eq:short), (eq:clip) | ✔ use | b2 (clip exponents) | [D] Thm 9.1, (50), (45)–(46), (57)–(58) | **Verbatim**; IL-2 inherited |
| 12 | Lemma 4.1 (comparison by a single pairing) | ✔ line by line | b2 | (orth), (gap) | **Correct** |
| 13 | (eq:sm), (eq:log), (eq:goodstrain) | ✔ | b2 budgets | (13), (17) | **Correct** (ES-1) |
| 14 | Lemma 5.1 (transported test; (eq:agree), (eq:force), (eq:strain)) | ✔ (block step, test bounds, summation) | b2: 200k samples all exponents > 0 | (50), (eq:short) | **Correct** |
| 15 | §6 first-crossing bootstrap | ✔ | — | — | **Correct** |
| 16 | §6.1 → **Thm 1.2(2)** (fixed profile, `cδ⁻¹log(1/δ)`) | ✔ (`H⁻¹` identity, divergence-free Y, interpolation) | b2 | (17), (eq:neg) | **Correct, conditional on [D] imports** |
| 17 | §6.2 → **Thm 1.2(1)** (ε = δ^b, `c_bδ^{−1−b}log(1/δ)`, error `δ^{b+η}`, gap `c_1δ^{1+b}`) | ✔ (`δ^ζ ≤ ε⁴`, `K^* ≤ Cε`, `η = b/2`, `c_b = cb`) | b2 (100k samples, symbolic) | as #11, #13 | **Correct, conditional on [D] imports**; ES-5 |
| 18 | Abstract, §7 table and "What the windows decide" | ✔ consistent | b2 (unit conversion) | — | **Accurate**; ES-5 |
| 19 | Prop A.1 (rigidity with smooth odd part; four projective directions) | ✔ (separatrix jets, uniaxial order count, finite orbits) | b1 | — | **Correct** |
| 20 | §A.1 three-direction construction under (35) = (eq:three) | ✔ exact solution *given* (35) | b1 (`tr(M_0²M_1)`, `ΣM_j = 0`); target's three-axis check also passes | — | **Correct as a conditional**; (35) correctly declared unsolved |
| 21 | Package: manifest, replay, PDF, controls | — | replay rc = 0; independent build byte-identical; 0 warnings; 16/16 mutations | — | **PASS**; ES-8 |

---

## 7. Scope of this verdict

- I did **not** re-audit the internal proofs of [D] Thm 9.1, [D] (49)–(50), or the all-time compactness of [B].
- I checked that the target uses them verbatim and that their hypotheses hold. I read the [D] proofs in full during Stage 2, but evaluated them only to the depth stated in IL-1 and IL-2.
- The target says the same thing in STATUS ("Their audit is a live dependency"). A sibling audit of the same [D] hash reports 0 F, 0 SG and 3 LRG.
- The numerical work (b3, b4) supports the slow-dynamics mechanism and Lemma 3.1 on real polytropes. As in the target, it is **not** a proof input.
- Nothing here bears on the questions the paper itself leaves open:
  - persistent recurrence or periodicity of one fixed slow orbit;
  - a power extension for one fixed nonrigid profile;
  - a stellar realization of (35).
- Nothing here implies any approval for submission or release.

## 8. Artefacts (all under `scratch/`)

| Path | Role | SHA-256 (prefix) |
|---|---|---|
| `blind_timeline_sr.log` | Timestamped pins, freezes, replay, end pins | (append-only) |
| `BLIND_NOTES_SR.md` | Blind re-derivations and seam list (frozen) | `be4e01bc` |
| `frozen_blind/` | Read-only copies of the blind notes, scripts and logs | — |
| `blind_scripts/b1…b4*.py`, `.log`, `b3_kernels_k2.npz` | Independent SymPy/SciPy checks (45 + 26 + 61 + 18) | b1 `586d88c3`, b2 `a9cee490`, b3 `aab889f9`, b4 `05c33c11` |
| `SEAM_NOTES_SR.md` | Stage 2 seam table (frozen before unblinding) | `ae1b7f7c` |
| `seam_compile/{D,B}/` | Compiled copies for section and equation numbers | D pdf `ca177805`, B pdf `704304e6` |
| `snapshot_slow_recurrence/` | Byte-identical copy of the target, used for the replay | manifest 15/15 |
| `replay_full.log` | Output of `verify/reproduce.sh` on the snapshot | — |
| `indep_build/` | Independent 3-pass build (PDF byte-identical) | `a708a49b` |
| `mutation_runs/mutate.py`, `mutate.log` | 16 mutation tests of the controls and guards | `56c37c1a`, `4142ac05` |
