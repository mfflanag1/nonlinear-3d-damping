# Independent hostile cross-model re-audit: `alltime_rigidity_signed_double_denom_v2`

**Target.** *Signed double poles and all-time rigidity of exterior Vlasov–Poisson shells*, analytic research draft **V2** (29 pp., 18 December 2026). Producer: Codex GPT-6.3-Astra (max). Package: `recurrence/alltime_rigidity_signed_double_denom_v2/`.

**Purpose.** v2 claims to close the five findings of `independent_audit_signed_double_denom_20261218/REVIEW_SIGNED_DOUBLE_DENOM.md` (v1 tally 0 F / 0 SG / 1 LRG / 0 FS / 4 ES). This audit checks two things: whether those closures are real, and whether v2 silently weakened or regressed anything.

**Auditor.** Claude Opus 5.5 (`claude-opus-5-5`), cross-model with respect to the producer. This is a targeted, non-blind re-audit.

**Date.** 18 December 2026, 20:44–21:06 UTC.

**Output location.** All outputs are in this directory only.

Category legend, as in the v1 review: **F** fatal, **SG** substantial gap, **LRG** locally repairable gap, **FS** formula/sign slip, **ES** exposition/scope.

---

## 1. Verdict: **PASS**

| Class | Count | Items |
|---|---|---|
| **F** | **0** | none |
| **SG** | **0** | none |
| **LRG** | **0** | v1 LRG-1 is **closed** (§3). |
| **FS** | **0** | none. All 21 changed hunks were checked. Every new display was verified symbolically or numerically. |
| **ES** | **1** | **ES-v2-1** (new, cosmetic): reuse of the bound variable `s` was introduced by the revision (§4). v1 ES-1 to ES-4 are closed. |

**Final tally: 0 F / 0 SG / 0 LRG / 0 FS / 1 ES.** For comparison, v1 was 0/0/1/0/4.

**Bottom line**
- **LRG-1 is genuinely closed.**
  - Lemma 2 now proves that φ(y,z) = (y−z)√P[z,z,y] is **jointly C^{2,β}**. The proof uses the integration-by-parts identities 2G + xG_x = ∫P″ and xG_z = ∫P″ − P″(z), which never divide by x.
  - It follows that the inverse ι is jointly C^{2,β}.
  - The period T(R,z) = √2∫₀^π ∂_vι(R cos t, z)dt is therefore **jointly C^{1,β}** and even in signed R.
  - The class is **sharp**. The paper makes **no C^{2,β} claim for the period** anywhere, which I confirmed by grep: C^{2,β} is asserted only for W, W_s, φ/ι, the centre z and the Schauder ball.
  - The required input, P″ ∈ C^{1,β}, was already established at l.104 (unchanged from v1).
  - The repair matches the route that was reviewed and accepted in sharp_endpoint v2 (its Lemma 2).
- **No silent weakening.**
  - The 12 numbered results are byte-identical to v1 apart from the γ→μ rename in Corollary 11 (3 occurrences in the statement, 6 through the end of the proof).
  - The 70 numbered environments and 75 tags are byte-identical apart from (7.2), where max(d,d₀) became d. On the stated range d ≥ (AL)^{1/(p+γ)} > d₀ the two are identical.
  - All 92 compiled `key=number` labels are identical between my own v1 and v2 builds.
  - β₂ = 0.184357512604282 (more precisely 0.18435751260428175556…).
  - Depth-4 margin: 4θ\*−2η = 0.0204741041 > 0, while depth 3 fails (3θ\*−2η = −0.0089687).
  - s₄ = 3 − 7β/2 = 2.3547487 < 5/2.
- **Replay: clean.**
  - `reproduce.sh` ran on a read-only snapshot and exited 0 in 6.3 s.
  - Manifest 23/23 before and after.
  - Diagnostics 13/13, plus the exact period model.
  - Negative controls 31/31 rejected, each with its designated `ValueError`.
  - The guard passed: 29 pages, clean log, byte-identical PDF.
  - My independent three-pass pdfLaTeX rebuild is **byte-identical** to the package PDF (`7d330fb3…a67c`). My independent v1 rebuild is byte-identical to the v1 PDF (`cd3ea8ee…0ab6`).
- **Zero mutation.** All 24 target files have identical SHA-256, size and mtime_ns at start and end, and the inventory is identical. The v1 package and the v1 review directory are also unchanged (§8).

---

## 2. v1 → v2 closure table

| v1 finding | v1 class | v2 change (v2 lines) | Independent verification | Status |
|---|---|---|---|---|
| **LRG-1**: Lemma 2 drew a C^{1,β} period from a C^{1,β} inverse | LRG | l.119 two-sided Hermite–Genocchi chart and Ω(a,b)=Ω(b,a). l.133–149 joint C^{2,β} for φ and ι, the period formula and the counterexample. l.151 composition with R=\|(u/√2,φ)\| and z ∈ C^{2,β}. | §3. a02 parts A–G: identities exact for a generic degree-9 polynomial P; formula vs ODE ≤ 1.6e−13; C^{2,β} sharp for φ; T sharp C^{1,β} jointly; counter-model confirmed; chart symmetry to 1e−39. | **CLOSED** |
| **ES-1**: notation overloads; the γ clash affected Corollary 11's statement | ES | Corollary 11 and proof: γ→μ (l.1066, 1069, 1076–1078). Lemma 3: ν→ν₀ (l.221, 225, 227). Notation paragraph (l.311–313). "D budget" moved there (l.305). | a01: \mu appears only in Cor 11 and l.312, and was absent from v1, so no existing meaning is hijacked. Cor 11 has 6 μ and 0 γ. ν₀ is confined to Lemma 3's proof and λ = ν₀/2. I inspected all 58 remaining γ occurrences (43 lines) individually; each is the global weight γ = p/2 = (1+β)/2. Corollary exponents re-derived: θ=(1+μ)/(1+β), lower bound A₀^{−(β−μ)/(1+μ)}. | **CLOSED** (residual minor overloads: O-2) |
| **ES-2**: proof density and provenance | ES | (i) chart margin, l.121; (ii) Schauder C²-continuity, l.153; (iii) Privalov bound, Lemma 3, l.227; (iv) bootstrap continuity and per-orbit ℓ², l.328–330; (v) t/W averaging, Lemma 7, l.655–659; (vi) terminal subintervals, Lemma 10, l.1022; (vii) [EP] = sharp_endpoint v2, Lemma 2, l.101 and 1190–1191 | Each completed by hand, §5.2. Provenance: the sharp_endpoint_v2 `main.tex` hash `279754d1…6e7a` equals AUDIT.md's entry. Its title "Transport, shear and half-line rigidity…" matches [EP]. Its Lemma 2 (`le:proj`) carries the same φ-route proof (l.110–159). The re-attribution of nested-orbit arguments to [DC,OC] is consistent ("nested": DC 6×, OC 3×, EP v2 1×). [EP] is cited exactly once, so dropping "Sections 8 and 10" from the bibitem orphans no reference. | **CLOSED** |
| **ES-3**: non-effective smallness | ES | l.93: "The smallness threshold in both cases is qualitative and non-effective." | a01: placed directly after `\end{theorem}`, outside the statement. Accurate: the chart margin (l.121) is a contradiction/compactness argument and so is genuinely non-effective. | **CLOSED** |
| **ES-4**: redundant max in (7.2) | ES | l.935 adds "cutoff exceeds d₀ since L>1". l.938: max(d,d₀) → d. | a01: the only numbered display changed. It is identical to v1 after restoring the max. The range "for d ≥ (AL)^{1/(p+γ)}" is retained. d₀ = A^{1/(p+γ)} < (AL)^{1/(p+γ)} because L = log(e/A) > 1. The below-cutoff bound C(AL)^{β/(p+γ)} is ≤ (AL)^{β/p}d^{−γβ/p} for all d, so the use in Lemma 9 (l.963) is unaffected. | **CLOSED** |

---

## 3. LRG-1: detailed audit of the new Lemma 2

The v2 text is at l.128–154 (PDF p. 3). The steps and the evidence for each, from `outputs/a02_lrg1_period.txt`:

1. **G = ∫₀¹(1−s)P″(z+sx)ds = P[z,z,y] and φ² = P(y) − P(z) − P′(z)(y−z).** Taylor remainder. Verified symbolically for a generic polynomial of degree 9.
2. **2G + xG_x = ∫₀¹P″(z+sx)ds and xG_z = ∫₀¹P″(z+sx)ds − P″(z), with G_z at fixed x.**
   - Integration by parts with weights s(1−s) and (1−s); I re-derived it by hand and confirmed it symbolically (exact).
   - This is the decisive step. The naive G_x = ∫s(1−s)P‴ is only C^β, and xG_x is not visibly C^{1,β}. The identity shows 2G+xG_x is a plain average of P″, hence C^{1,β}.
3. **∇_{x,z}(x√G) = (2G+xG_x, xG_z)/(2√G) ∈ C^{1,β} uniformly, with first component ≥ c > 0.**
   - Numerator and √G are C^{1,β}, and G ≥ c > 0 because P″ ≥ c.
   - The first component equals ∫P″/(2√G).
   - Hence φ ∈ C^{2,β} jointly, after the linear change (x,z) ↔ (y,z). By the inverse function theorem applied to (y,z) ↦ (φ,z), ι ∈ C^{2,β} jointly.
   - Numerics on the model P″(y) = 1 − y/3 + |y|^{1+β₂}/2, which is C^{3,β} exactly at y = 0:
     - all second-difference quotients of ∇φ divided by h^{1+β} stay ≤ 0.33, in the x-direction and the z-direction;
     - divided by h², they blow up: 3.1e5 in x at z=0 and 9.7e5 for Φ_z in z.
   - So φ is C^{2,β} and **not** C³. The class claimed is exactly the class available.
4. **T(R,z) = √2∫₀^π∂_vι(R cos t,z)dt.**
   - This follows from u²/2 = R² − φ² and q̇ = u (paper l.115). At equality R² = 2Ez − P(z) − ℓ = u²/2 + φ², with 2E = P′(z).
   - Checked against direct DOP853 integration of q̈ = P′(z) − P′(q) at four (R,z): relative differences ≤ 1.6e−13, turn positions within 1.2e−13.
   - T(0,z) = 2π/√P″(z), the harmonic limit, to 1e−25.
5. **Joint C^{1,β} and evenness in signed R** (differentiation under the integral, t ↦ π−t).
   - Evenness holds to 1e−26.
   - At a singular circle (z=0):
     - T − T(0) has local log-slope 1.126 → 1.184327, converging to 1+β₂ = 1.184358;
     - T_R/R^β → −1.06267 (bounded and converging);
     - T_R/R → −9014 at R = 2^{−16} (diverging).
   - Joint test: across eight dyadic scales, with pairs straddling R=0 and the singular curve R=\|φ(0,z)\|, the β-Hölder quotient of ∇T stays between 1.69 and 1.82. The Lipschitz quotient grows from 6.7 to 366, i.e. like ρ^{β−1}.
   - **Conclusion: T is C^{1,β}, sharply. A C^{2,β} (even C^{1,1}) period would be false, and the paper does not claim one.**
6. **Composition with R = \|(u/√2,φ(q,z))\|** (l.151).
   - T_R(0,z) = 0 gives \|T_R(r)\| ≤ Cr^β.
   - The unit-vector change is ≤ 2h/r for the smaller radius r.
   - The case split r ≤ h versus r > h gives ≲ h^β. Re-derived by hand.
   - z = (P′)^{−1}(2E) is C^{2,β}, because 2E = (u²/2 + P(q) + ℓ)/q is C^{3,β} and P″ ≥ c.
7. **Counter-model and the new negative control.**
   - With ι = z + v + sgn(v)\|v\|^q/q and q = k+β, the closed form √2π + √2R^{q−1}·√π Γ(q/2)/Γ((q+1)/2) matches quadrature to 1e−25.
   - **k=1:** ι_v = 1+\|v\|^β, so ι ∈ C^{1,β}. Yet (T(R)−T(0))/R = 169 → 7.2e3 → 3.1e5 → 1.3e7 for R = 1e−2 … 1e−8. The period is not even differentiable, which confirms that v1's "therefore" was an invalid inference.
   - **k=2:** the quotient decreases like R^β, so the period is C^{1,β}.
   - `period.py --weak-inverse` fails with the designated `ValueError: circular period loses a derivative`, and the default run passes (replay §6).
   - See O-1: `period.py` itself is exponent bookkeeping, and the numerical confirmation above is what gives the control content.
8. **Chart route (l.119).**
   - Hermite–Genocchi averages P″ at points affine in (a,b) at fixed θ, so the C^{1,β} bound extends across a=b.
   - Swapping a and b sends Q(θ) to Q(π−θ), so Ω(a,b) = Ω(b,a). Numerically \|Ω(a,b)−Ω(b,a)\| ≤ 9.8e−40 for pairs on both orderings.
   - Ω_a, Ω_b < 0 on both sides of the diagonal (eq. 2.2).
   - \|Ω_a−Ω_b\|/d^β → 0.098735 at the kink, which is the claimed O(d^β) in (5.1).
9. **Schauder** (l.153).
   - The closed C^{2,β} ball is compact and convex in C² (Arzelà–Ascoli; the Hölder bound survives uniform limits).
   - From W_j → W in C²: P″ converges uniformly, so φ and φ_y converge uniformly with φ_y ≥ c, so ι and ∂_vι converge, so the periods converge, so 𝒜(W_j) → 𝒜(W) uniformly.
   - Every C² cluster point of 𝒜(W_j) lies in the compact ball and equals the uniform limit, which gives C² continuity.
   - Correct.

**Downstream.** The statement of Lemma 2 is byte-identical to v1. Its consumers, as listed by the v1 review, are unchanged and now rest on a complete proof: the C^{1,β} projection bound, W_s ∈ C^{2,β}, c ∈ C^β in (2.3), and label regularity in (4.12), Lemma 9 and (7.2).

---

## 4. Findings on v2

### ES-v2-1 (new, cosmetic): bound-variable `s` reused by the revision

- **(a) Lemma 2 proof (l.135–141 and l.153).** The new displays use `s` as the Taylor/averaging parameter in G, 2G+xG_x and xG_z. The same proof still writes 𝒜(W) = 𝓜𝒫_W S(s), and the lemma's statement speaks of "each time s", with s as time.
- **(b) Terminal-subinterval averaging.** v1 used `l` (I∩[l,W], dl/W). v2 uses `s` in Lemma 7 (I_s = I∩[s,W], l.655) and Lemma 10 ([s,W], l.1022). Proposition 12 (l.1138, unchanged) still says "[l,W] in dl/W as in Lemma 7" and, in the same sentence, inserts min(t,s)/W, where t and s are the two times of (5.6).

**Impact.** None on any estimate. Every use is locally bound, and Proposition 12 is internally consistent.

**Fix.** One word each: for example ϑ for the Taylor parameter, and `l` restored in Lemmas 7 and 10.

### Observations (not counted)

- **O-1.** `verify/period.py` is exact exponent bookkeeping (increment = k+β−1, slope = increment−1), not a numerical model. Its `--weak-inverse` rejection is therefore true by construction: it shows that the script encodes the right formula, not an independent measurement. AUDIT.md describes it accurately ("checks the affine exponents by rational arithmetic"), and no numerics enter the proof. The independent numerical content is a02 §§D–F.
- **O-2.** The new notation paragraph names γ, μ, T(R,z), R, W, D, r, J, K and Y. Other reused letters fall under "Other reused letters have local definitions": h, p (p_m, p_j(ψ), p₁), b (labels, bump, b(t), b_j, b\_\*), λ (λ, λ₀, λ_s, λ′) and c. This is acceptable for a research draft. The γ clash, which was the only overload inside a statement, is gone.
- **O-3.** `guard.py` compares against hardcoded v1 digests. I recomputed all six (V1_RESULTS, V1_COROLLARY, V1_MATH, V1_LABELS, V1_SCRIPTS, V1_CONTROLS) from the v1 sources and from my own v1 build's aux file. All match, so the baselines are authentic.
- **O-4.** `integrity.py` checks the package name recorded in `milestone.json`, not the actual directory name. This is what makes a renamed or relocated snapshot replay possible, and it opens no external path.
- **O-5.** The v1 review's observations O-1 to O-5 concern text that is byte-identical in v2: L^{10} vs L^7 in Lemma 6, AL^{−29.84}, the necessity of depth 4, the order (4.12)→(4.16), and the Proposition 12 upper bound. They persist unchanged as non-findings. a03 independently re-confirms 3η < β < 4η and 3θ\*−2η < 0.

---

## 5. Preservation check: v1 → v2 diff

### 5.1 Structural preservation (a01: 39/39 PASS; does not rely on guard.py)

| Item | v1 | v2 | Method | Result |
|---|---|---|---|---|
| Numbered results (Theorem 1, Lemmas 2–10, Corollary 11, Proposition 12) | 12 | 12 | Direct block comparison plus compiled numbers | Identical except #11. Identical after μ→γ. |
| Numbered math environments / tags | 70 / 75 | 70 / 75 | Direct block comparison; tag parser plus PDF max-tag per section | Identical except `eq:der` (7.2). Identical after restoring max(d,d₀). |
| Per-section equation counts | 2,4,7,16,18,18,6,4 | same | Aux of own builds plus PDF text | Identical. No unlabelled numbered row exists. |
| `\label` list (source order) | 92 | 92 | Direct comparison | Identical |
| Compiled `key=number` | 92 | 92 | My own v1 and v2 aux | Identical. 69 labels moved page, from p.3→4 up to p.26→27. |
| Unnumbered `\[…\]` displays | 70 | 74 | Count | +4 new: 3 in Lemma 2, 1 in Lemma 7. All unnumbered, as HANDOFF states. |
| 13 diagnostic scripts / 30 v1 control lines | — | — | Byte comparison plus recomputed V1_SCRIPTS and V1_CONTROLS | Unchanged |
| β₂ (root of (1.1) in (0.1843, 0.1844)) | 0.184357512604282 | same | a03: exact signs, F′ ∈ [−32.736, −32.733] on the hull (unique root), 40-digit root | 0.1843575126042817555563575867… |
| Depth-4 margin 4θ\*−2η | 0.0204741 | same | a03 interval enclosure [0.01923, 0.02140] on the bracket | 0.0204741041 > 0 |
| s₄ = s\*+4κ | 2.3547 | same | a03 exact identity s₄ = 3−7β/2 | 2.3547487 < 5/2; diameter margin 0.1452513 |
| §8.4 table (9 rows, 10 margins), the l.295–296 decimal bounds, 19 further strict inequalities, 10 identities, 4 limiting ratios, §8.3 elimination, old-residual root | — | — | a03 (62/62) | All hold over the whole bracket. Old root 0.193877625180. |

### 5.2 The 21 `diff` hunks, each judged for weakening

`diff` reports 21 hunks; difflib merges adjacent ones into 18. Every hunk matches a row of HANDOFF's change table.

| # | v1 → v2 lines | Finding | Content | Weakening / regression? |
|---|---|---|---|---|
| 1 | 60 → 60 | version | "ANALYTIC RESEARCH DRAFT V2" | none |
| 2 | +93 | ES-3 | non-effectivity sentence outside Theorem 1 | none |
| 3 | 100 → 101 | ES-2 | provenance: [EP §§2–4], [DC,OC], [EP Lemma 2] | none (attribution verified) |
| 4 | 118 → 119 | LRG-1 | two-sided HG chart, Ω symmetric | none. Strengthens. Verified (a02-G). |
| 5 | 120 → 121 | ES-2 | chart-margin compactness argument expanded | none. Same quantifier ("sufficiently small shell and reference fields"). Kepler dichotomy and concavity of 2Eq−ℓ−P verified by hand. |
| 6 | 132 → 133–149 | LRG-1 | φ, ι ∈ C^{2,β}; T formula; T ∈ C^{1,β}; counterexample | none. Every v1 claim of l.132 is retained and now proved (§3). |
| 7 | +151–154 | LRG-1 / ES-2 | composition with \|X\|; z ∈ C^{2,β}; Schauder detail | none |
| 8–10 | 200, 204, 206 → 221, 225, 227 | ES-1 / ES-2 | ν→ν₀; explicit Privalov bound | none. Same range 0<ν₀<min(β/2,1/8), same λ=ν₀/2. Bounds re-derived: 2[f]/ν₀, ∫₋₁¹(s−iσ)^{−1}ds = 2i·arctan(1/σ), so \|·\| ≤ π. Translation estimate 2[f]min(\|h\|,k)^{ν₀}. Σ\|m\|^{−2+2ν₀} < ∞. |
| 11–12 | 284 → 305; +311–313 | ES-1 | "D budget" moved into the notation paragraph | none. Information preserved; paragraph statements checked against usage. |
| 13 | 304 → 328–330 | ES-2 | bootstrap continuity; finite band set | none. \|ΔI\| ≤ 2\|h\| for I = [a′t\*, b′t\*]. L¹-compactness plus Riemann–Lebesgue gives finitely many bands above AL⁸. D_I ≥ DT^{−2η} > 0. |
| 14 | 627 → 653–659 | ES-2 | t/W = W^{−1}∫₀^W 1_{[s,W]}(t)ds | none. Needs I ⊂ [0,W], which holds in case (ii). (5.9)–(5.10) are uniform in I, so Fubini applies. |
| 15–16 | 903, 906 → 935, 938 | ES-4 | L>1 remark; max(d,d₀) → d | none (equal on the stated range) |
| 17 | 990 → 1022 | ES-2 | D_{[s,W]} ≤ 2DT^{−2η} on every terminal subinterval | none. D_I = D(√(\|I\|/T)+T^{−2η}) and \|I\| ≤ W ≤ T^{1−4η}. The same averaging identity, then the triangle inequality. |
| 18–20 | 1034, 1037, 1044–1046 → 1066, 1069, 1076–1078 | ES-1 | γ→μ (6 occurrences) | none. Exponents re-derived. |
| 21 | 1158 → 1190–1191 | ES-2 | [EP] = version 2, Lemma 2, local source | none. "Sections 8 and 10" dropped; [EP] is cited once, l.101. |

---

## 6. Replay (read-only snapshot) and independent rebuild

- **Snapshot.** `cp -Rp` into `scratch/snapshot/alltime_rigidity_signed_double_denom_v2/`. All 24 files matched the live tree in hash, size and path before the replay. After the replay the snapshot was unchanged in hash, size and mtime_ns, and no `.replay.*` remnant remained.
- **Pre-run review.** I read `reproduce.sh`, `guard.py`, `integrity.py` and `period.py`. `os` is used only to set thread variables. There are no subprocess, network or git calls, and no file writes outside the self-deleting `.replay.*` directory inside the snapshot. TeX caches are redirected into that directory.
- **`sh verify/reproduce.sh`** (PYTHON=python, Python 3.10.14, NumPy 2.2.6, pdfTeX 1.40.29 / TeX Live 2026, Poppler 26.02.0). Exit 0 in 6.3 s. Log: `logs/replay_reproduce.log` (sha256 `66ccb160…c156`).
  - `PASS exact SHA-256 inventory of 23 files`, at start and at end.
  - 13 diagnostics passed. Their outputs match the v1 review's table: budget root 0.184357512604, four-step margin 0.0204741, diameter margin 0.1452513; pulses 0.00789 → 0.00825 → 0.00843; transfer discrepancy ≤ 1.13e−11; bands 2.86–3.12; projection residual 1.331e−10; particles 4.29e−6 → 1.07e−6 → 2.68e−7.
  - Period model: `PASS exact circular model`.
  - **31/31 controls rejected**, each matched by `grep -Fx "ValueError: <designated>"`. These are the 30 original controls plus `period --weak-inverse`.
  - The guard reported: `PASS v1 statements, Corollary 11 proof and numbered math with only the two allowed edits`; `PASS 13 unchanged diagnostic scripts and 30 unchanged v1 control invocations`; `PASS all 92 labels, 12 results and 75 PDF tags. 29 pages, clean log, identical bytes`.
- **Manifest, independently.** `shasum -a 256 -c PACKAGE.sha256` on the live tree: 23/23 OK, 0 failures (`logs/live_manifest_check.txt`).
- **Independent rebuild** in `scratch/rebuild_v2/`. Three passes with `-no-shell-escape`, SOURCE_DATE_EPOCH=1735689600, FORCE_SOURCE_DATE=1, TZ=UTC, and all TeX caches redirected.
  - Result: "Output written … (29 pages, 532156 bytes)", **byte-identical** (`cmp`) to `paper/main.pdf` `7d330fb3…a67c`.
  - Log grep for `^!|warning|underfull|overfull|missing character|undefined|multiply defined` matches only the benign `infwarerr` package banner, so there are 0 warnings.
  - The v1 rebuild, done for the label comparison, gave 28 pages and 497,345 bytes, byte-identical to `cd3ea8ee…0ab6`.
  - Rendered pages 3, 23 and 26 were inspected visually. The new Lemma 2 displays, (7.2) and Corollary 11 typeset correctly.

---

## 7. Independent scripts (this directory)

All scripts are single-threaded and read-only on the target. Each final run ends `RESULT: ALL PASS`.

| Script | Purpose | Checks | Output |
|---|---|---|---|
| `scripts/pin_hashes.py` | sha256 + size + mtime_ns + inventory pins | — | `hashes/*.txt` |
| `scripts/a01_preservation.py` | structural v1↔v2 comparison, guard baselines, notation, ES-3/ES-4 placement | 39 | `outputs/a01_preservation.txt` |
| `scripts/a02_lrg1_period.py` | LRG-1: identities, φ regularity, period formula vs ODE, sharp joint C^{1,β}, counter-model, chart symmetry | 23 | `outputs/a02_lrg1_period.txt` |
| `scripts/a03_budget_exact.py` | exact/interval budget: root, margins, ratios, §8.3 | 62 | `outputs/a03_budget_exact.txt` |

**Corrections to my own test design, recorded for transparency:**
- **a01.** The first tag parser miscounted 76 tags in *both* versions, because of the nested `cases` inside `eq:bootB`. I fixed it by stripping nested environments and added a cross-check of PDF tag maxima against label counts.
- **a02.**
  - The first sharpness test wrongly expected x-direction roughness of ∇φ at z ≠ 0. In fact M = (P′(z+x) − P′(z))/x averages the kink there, and the roughness enters through P″(z) in the z-direction. The test was restated, and both directions were tested.
  - A coincident tanh-sinh node made Q==b in the chart quadrature; I switched to a symmetric divided difference.
- **a03.** The interval hull was first built incorrectly, as a point interval. That made the first "F′<0" pass vacuous, so I discarded it. The hull was rebuilt from outward-rounded decimal endpoints, and both its width and the F′ enclosure are now checked.

None of these corrections concerned the target's mathematics.

---

## 8. Start/end hash table: zero mutation

Start pin 2026-12-18T20:44:43Z; end pin 21:05:44Z (a final re-check after writing this report is appended below). Each row is identical at start and end in SHA-256, size and mtime_ns. Files: 24. Directories: `.`, `paper`, `verify`.

| File (`alltime_rigidity_signed_double_denom_v2/`) | Bytes | SHA-256 (start = end) |
|---|---:|---|
| HANDOFF.md | 10076 | `9ac63982c4fb6832517680fae978b092b95dea2ff56876b7d1006c8fea75b44b` |
| PACKAGE.sha256 | 1900 | `bf0afd0712d1924843e30839fb6c135f8550e4d7533b2d8697a6716378868cc4` |
| STATUS.md | 5414 | `58cddc05b7e97d70a2515c27c5d9484323c2d3572f5a351c3ee27262511eded0` |
| milestone.json | 9466 | `73c5975cb0f9af4cd6217e4bbd1c803a22df1ad8b9aa429c3a87d61b69bfb395` |
| paper/main.pdf | 532156 | `7d330fb3ebbab878486793b64fab74ca88842c24efbe1538b16294fd26e1a67c` |
| paper/main.tex | 101782 | `b14c1f2afb773d47fd48f3e36a929f157dae231bf2a2362545361082c7643915` |
| verify/AUDIT.md | 13581 | `1c2d5ea3417ee56fe4c8f3d77ac6a2de95fd629abfbffe290dcb2d25963906fe` |
| verify/bands.py | 1790 | `17f1a6530d78e7551a71965acbc69fd04abed5a0096260ace2eec6a3afed10f7` |
| verify/budget.py | 1976 | `ce75bb66acf801398c8b55b1fe975bf229649a876dffb6fecbdf89aa2b7d4d2e` |
| verify/chain.py | 2500 | `93d3e9660b475f86bedae4a5c3af57aa1a7073d383fcac79060b282d261e6ee4` |
| verify/diameter.py | 1137 | `8d78d5658945fad6168e627105b8d47fb93c149925aa9ab9e360affc20b94efe` |
| verify/fold.py | 2806 | `5ab2d8eca22ead81c58448f669f16d27e8bac9c33de31089e32575ee32998d62` |
| verify/guard.py | 5223 | `19d76e977cef857964e51a653a68bb2bef0e7deb9fc971edf746a336d77a712e` |
| verify/integrity.py | 1541 | `c3bc88ad0a547d775c523814c3cbe0978fddfbcb527d5e043808260640c652a4` |
| verify/nested.py | 1518 | `c6550d3ec57c091df709eae215fd61fb02f8a09ebb827d6154e472816c288194` |
| verify/odd.py | 2321 | `3113758cd3ebefb9191264a507fa1291923067a139d9adfe4a15eba94a1767d0` |
| verify/particles.py | 2064 | `2daab7631cd7eeac00918d47040829faeb425a97a05944acef37157ff687a1ee` |
| verify/period.py | 1729 | `9538f6aa39202e7d5596c194a30fa20187c108a45e01c27d1022560c644063d9` |
| verify/projection.py | 1018 | `63b5247eccbf10f8b5da98fb91bbddf6865b6c38a9b545c54f58f7e55cfef4b3` |
| verify/pulses.py | 4136 | `d4f1c42a421460356991e9ee963312bfef3c734a6f2d8a62b94ef02e1f0176b2` |
| verify/reproduce.sh | 3986 | `513d3dea59aeae67057d84b8605e6e188169f62adac33ccd992e3571c31696b0` |
| verify/sampling.py | 1788 | `a3d8b98ba143cfa7c052e8b3f1cf7e268385e21e0186007c5bb53ecbed468665` |
| verify/signed.py | 1540 | `4167993947be341288247766de17ffa22254ddf075f153523d3303a65649408f` |
| verify/transfer.py | 2390 | `e649b3376dab77892968f7d78befc732e6ec1c6f9de3b90e556c1881e2b663bd` |

Also pinned and unchanged from start to end:
- the v1 package, 22 files (pin file `hashes/START_v1.txt` = `END_v1.txt`, sha256 `dcdbd16e…16f4`);
- the v1 review directory, 59 files (`START_v1review.txt` = `END_v1review.txt`, sha256 `7b229882…e16f`).

The live v1 and provenance hashes equal the values cited in v2's AUDIT.md:

| Input | sha256 |
|---|---|
| v1 PACKAGE.sha256 | `51bc5c52…035e` |
| v1 main.tex | `b2424be4…7cc0` |
| v1 main.pdf | `cd3ea8ee…0ab6` |
| v1 REVIEW | `f9329aa6…1034` |
| sharp_endpoint_v2 main.tex | `279754d1…6e7a` |
| odd_cancellation main.tex | `6ef66715…3f6b` |

---

## 9. Protocol and hygiene record

**Timeline (UTC)**

| Time | Step |
|---|---|
| 20:44:43 | Start pins |
| (reading) | Read the v1 review, STATUS, HANDOFF, AUDIT, milestone, reproduce/guard/integrity/period, the full v2 `main.tex` (1195 lines) and the full v1→v2 `diff` |
| 20:51:04 | Snapshot pinned |
| 20:51:15 | Replay done |
| 20:51:25 | Snapshot re-pinned; live manifest checked |
| ~20:52 | Independent v1 and v2 rebuilds |
| 20:53 | a01 |
| 21:01 | a02 |
| 21:03 | a03 |
| 21:04 | Page renders |
| 21:05:44 | End pins |

**Writes**
- All my writes are under `independent_audit_signed_double_denom_v2_20261218/`: `scripts/`, `outputs/`, `logs/`, `hashes/`, `scratch/` and this report.
- TMPDIR, TEXMFVAR, TEXMFCONFIG, TEXMFCACHE, VARTEXFONTS and XDG_CACHE_HOME pointed at `scratch/tmp/`, with MKTEXPK=0 and MKTEXTFM=0. `scratch/tmp/` was still empty at the end: no TeX font generation and no temp files.
- No heredoc, `tempfile` or `/tmp` path was used by any audit command, and the session scratchpad was not used.
- Python ran with `-I`, and with `-B` for all analysis scripts. No stdlib `.pyc` newer than the start pin exists.
- Claude Code's shell wrapper may keep its own session bookkeeping. That is harness infrastructure, not audit output.

**Forbidden actions**
- **Zero git commands** of any kind.
- No network, registry or research-handoff update. This audit does not touch `registry.json`, despite the global CLAUDE.md default, per your instruction.
- No external-model calls and no subagents.

**Execution.** Every process was serial and single-threaded (OMP/OPENBLAS/MKL/VECLIB/NUMEXPR_NUM_THREADS=1).

**Other directories.** I only read or grepped them:
- sharp_endpoint_v2 (Lemma 2, sections, hash);
- odd_cancellation and dini_closure (titles, "nested" counts, hash);
- a read-only title grep over `*/paper/main.tex`.

**Concurrent third-party activity (disclosed, not caused by this audit).** An outside-write scan found 33 files modified during the audit window (20:46:04–21:06:02 UTC) in three *unrelated* directories:
- `frontier_c_connected_oscillation/` (14 files);
- `independent_audit_c1_nondini_exact_20261218/` (18 files);
- `independent_audit_c1_rigidity_transport_20261218/` (1 file).

No audit command wrote to them. They are outside the pinned scope and appear to be other sessions working in the same tree. All three pinned trees are bit-identical from start to end.

---

## 10. Scope limits and residual risk

- **Depth of the mathematical re-audit.** I re-audited every changed line. Unchanged text (byte-identical to v1 per §5.1) inherits the v1 review's hand verification, which found 0 F and 0 SG. I did not repeat the full hand audit of §§4–8.
  - The exponent budget, margins and ratios were independently re-verified (a03).
  - The replayed diagnostics reproduce v1's numbers exactly.
- **Numerics are diagnostics on model data, not proofs.** The model data are P″ = 1 − y/3 + \|y\|^{1+β₂}/2, the counter-model inverses, and the package's own models.
- **Predecessor drafts** ([EP, DC, OC, AS, P3]) were not audited. Only [EP v2]'s Lemma 2 was compared, for provenance.
- **Limits stated by the paper.** Smallness is non-effective, and the paper now states this. The plain endpoint, 0 < β < β₂, Dini and C¹ remain open. Proposition 12 is an orbit-norm example that fails transport, and the paper says so.

**Verdict: PASS.** Tally 0 F / 0 SG / 0 LRG / 0 FS / 1 ES (ES-v2-1, cosmetic). All five v1 findings are closed, and nothing was weakened.

---

## Final seal (after this report was written)

- **E2 re-pin, 2026-12-18T21:09:56Z.** The v2 target (24 files), the v1 package (22 files) and the v1 review directory (59 files) are **all identical to the 20:44:43Z start pins** in SHA-256, size, mtime_ns and inventory. Pin files: `hashes/END2_{v2,v1,v1review}.txt`.
- **Residue.** `scratch/tmp/` has 0 entries, and there is no `.replay.*` directory in the live target.
- **Audit manifest.** `AUDIT_MANIFEST.sha256` lists every file in this audit directory except itself and the replay snapshot copy, whose files are covered by `hashes/SNAPSHOT_v2_post.txt`.
