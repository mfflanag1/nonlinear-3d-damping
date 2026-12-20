# Independent review: Frontier C · Shot 1 — Connected oscillations inside the star

**Audited package**: `recurrence/frontier_c_connected_oscillation/`, written by GPT-6.3-Astra max. The paper is *"Oscillations inside a Lane–Emden star: A resonant return condition and instabilities at fixed density"*. Its source is `paper/main.tex`: 1627 lines, 21 pages, 14 numbered results, 38 numbered equations.
**Reviewer**: Claude Opus 5.5 (cross-model). This was a strict, blind, hostile two-phase audit run on 18 Dec 2026.
**Isolation**: every output is in `recurrence/independent_audit_frontier_c_shot1_20261218/`. I ran no git commands and made no registry or shared-file updates. The replay ran on a copy, never in place. Every script ran single-threaded (`OMP/OPENBLAS/VECLIB/MKL_NUM_THREADS=1`) under `python3 -I`. One harness-side exception is disclosed in §9.

---

## 0. Verdict

# **PASS**

| Class | Count | Items |
|---|---:|---|
| **F**: Fatal | **0** | none |
| **SG**: Substantial gap | **0** | none |
| **LRG**: Locally repairable gap | **3** | L-1 (Prop 3, the k↓1 limit), L-2 (Thm 6, Hölder trace estimates), L-3 (§3, the C^{2,α} regularity paragraph) |
| **FS**: Formula/sign slip | **0** | none. Every displayed formula I re-derived is correct, including signs, constants, the Abel prefactor, the Lie factor ½, the Fejér mass 2π and the −8/35 pairing. |
| **ES**: Exposition/scope | **8** | ES-1 … ES-8 |

**Bottom line.**
- **Theorem 1 holds as stated for every 1<k<7/2.** This is the headline result: matched-density internal instabilities, and confined connected solutions whose contrast decays like e^{−γt}. I checked its chain by hand at every step: Lemmas 9–10, Prop 11, Lemma 12, Prop 13, time reversal and Newton maximality. I also checked it numerically in toy models. The chain uses no external premise and no computed quantity. None of the three LRGs is in Theorem 1's proof chain.
- **§§2–4 hold, with their hypotheses stated openly.** These are the original-star results: Lemma 2, Props 3–4, Thms 5–6, Cor 7 and Thm 8. The conditional parts are explicitly conditional: (3.1), (4.3), and the invertibility of 1−K_+ in Thm 8. The three LRGs are sketches that need expanding (about one page each), not doubtful steps.
- **§8 holds.** Prop 14 is correct under its explicitly listed hypotheses, and I checked the [train] §3 import against the pinned source.
- **The clause table is honest.** 6/7 contract clauses hold. Clause 7, the absolute gap after independent fits, **fails**, because the contrast (1.5) is two-sided ≍ e^{−γt_m} → 0. The paper, STATUS, HANDOFF, AUDIT and milestone.json all say this consistently. **I found no overclaim.** The original Rung 7 question remains open.
- **The replay is clean.**
  - PACKAGE.sha256 checks 14/14 and the INPUTS pins 20/20.
  - The **29 paired checks** pass, and identities.log and response.log match byte for byte.
  - The 3-pass PDF rebuild has **0 warnings** and is **byte-identical** (`df177b03…12f78c`). It has **21 pages, 14 results and 38 equations**.
  - I obtained these results three times: the author's replay under Python 3.10.14 and again under 3.15.0, both in a snapshot copy, plus my own pdflatex build outside the author's scripts.
- **Zero mutation.** All 15 package files are byte-identical at the end. Their sizes are unchanged and every mtime predates the audit start (§8).

**What this PASS does not certify:**
- the internal correctness of cited drafts ([alltime], [p3], [shell], [train], [decision]). None of them is a premise of Theorem 1; for §8 I checked only the transcription of the [train] §3 profile data;
- the floating-point screens in `verify/response.py`: the dressed coefficient values and the sign of Γ(h). These are not proof inputs, and the package says so;
- anything about the open Rung 7 problem itself: a recurring absolute gap, or convergence on an open set.

---

## 1. Rubric and protocol

| Code | Meaning |
|---|---|
| **F** | Fatal: a numbered result is false, or its proof cannot be repaired within the paper's framework |
| **SG** | Substantial gap: an essential step is missing or needs a new idea or argument |
| **LRG** | Locally repairable gap: a step is asserted with insufficient argument but can be repaired locally with standard tools, without changing any statement |
| **FS** | Formula/sign slip: a wrong constant, sign, exponent or formula that does not affect the conclusions |
| **ES** | Exposition/scope: wording, cross-references, placement of claims, implicit hypotheses, scope phrasing or evidence description |

**Rubric-letter note.** The frozen blind file `blind/BLIND_VERDICT.md` used the same five codes but expanded FS as "framing-scope" and ES as "expository". This report uses the standard expansions above. The two blind "FS" items were scope observations, not formula slips. They are re-coded in §2.1. No blind F/SG/LRG count depended on the letter expansion.

### UTC timeline

| Phase | UTC | Evidence |
|---|---|---|
| Start-hash pinning (15 files: 14 in the manifest plus PACKAGE.sha256) | **2026-12-18T21:15:05Z** | `hashes/start_hashes.sha256`, `hashes/timeline.txt` |
| **Phase A (blind)**: only `paper/main.tex` read, in five chunks (l.1–350, 351–847, 848–1203, 1204–1426, 1427–1627), with a notes file after each | 21:15 → 21:54 | `blind/NOTES_A1…A5*.md` |
| Phase A scripts S01–S09, final clean run | 21:52:01 → 21:53:20Z (79 s) | `blind/run_all_blind.sh`, `blind/logs/*.log`, `blind/logs/RUN_SUMMARY.txt` |
| **Blind freeze**: 26 files hashed, `blind/` set read-only (`chmod -R a-w`) | **2026-12-18T21:54:28Z** | `blind/FREEZE_MANIFEST.sha256` (digest `c6be6f04…dcf9a`, pinned in `hashes/blind_freeze_manifest_digest.sha256`) |
| **Unblind**: first opening of STATUS, HANDOFF, verify/*, milestone.json, PACKAGE.sha256 | **2026-12-18T21:54:34Z** | `hashes/timeline.txt` |
| Snapshot copy created, hash-identical to the start pin | 21:55:46Z | `replay/snapshot_hashes.sha256` |
| Replay A (Python 3.10.14) and B (Python 3.15.0) | 21:55:58 → 21:56:08Z | `replay/replay_A.log`, `replay/replay_B.log` |
| Independent pdflatex rebuild | 21:56:45Z | `phaseB/build/` |
| P01: author/auditor gap-ratio cross-check | 21:57:05 → 21:58:50Z | `phaseB/p01_ratio_crosscheck.{py,log}` |
| End-hash verification | **2026-12-18T22:03:15Z** | `hashes/END_hashes.sha256`, `hashes/END_stat.txt` |
| Final re-verification after this report was written | see §8 | `hashes/FINAL_hashes.sha256`, `hashes/timeline.txt` |

At the end check the blind manifest still verifies (26/26) and its pinned digest matches, so no blind note or script changed after the freeze.

---

## 2. Findings, final after Phase B

### 2.1 Phase A findings and how Phase B resolved them

| Phase A code | Phase B disposition | Reason |
|---|---|---|
| LRG-1 (Prop 3, k↓1 limit) | **Kept → L-1** | Unblinding supplied nothing new. AUDIT.md (§2 row) and HANDOFF Route 1.2 confirm that the argument uses "compact convergence below the edge only". It is a sketch. |
| LRG-2 (Thm 6, l.601–616) | **Kept → L-2** | AUDIT.md (§4 row) lists the same strip estimate. The text is unchanged. |
| LRG-3 (§3 regularity paragraph) | **Kept → L-3** | Not addressed elsewhere in the package. |
| LRG-4 (Lem 12, "by continuity") | **Downgraded → ES-5** | On re-examination the repair is a single paragraph and needs no new idea. Write M=Q^{-1}DΦ_T = U(Λ+N)U^* with \|Λ\|=1 and N strictly upper triangular (6×6). Then ‖M^j‖ ≤ Σ_{m≤5} C(j,m)(‖M‖+1)^m. That depends only on sup‖M‖, which is bounded on the compact sublevel because T is bounded there. So the constant is uniform on the non-degenerate set. DΦ_t(z) is continuous in z at fixed t, so the bound passes to radial and circular points. Non-integer times follow from DΦ_{jT+s}=DΦ_s·DΦ_{jT} with s ≤ max T. This is my own reasoning; no unblinded file was needed for it. |
| FS-1 (blind "framing-scope": Prop 14 rests on [train]) | **Re-coded → ES-4** | Prop 14 lists its hypotheses explicitly (l.1441–1455). Pinned [train] §3 "Two active profiles and their torque" does state λ₁>λ₂>0, real orthonormal bounded u₁,u₂ (u₁>0), u₁u₂≠0 on positive measure, and the torque (λ₂−λ₁)u₁u₂[Q₁,Q₂] = 4Δu₁u₂z(1−z²)/J, which matches my S08. The transcription is correct. What remains is that the angular-derivative estimate is only sketched. |
| FS-2 (blind "framing-scope": §§3–4 conditional) | **Withdrawn (not a defect)** | The conditions (3.1), (4.3) and the invertibility of 1−K_+ are stated in the theorems and repeated identically in STATUS, HANDOFF, AUDIT and milestone.json `scope_limits`. Thm 1 does not use §§3–4. |
| ES-1, ES-2, ES-3 | Kept | See below. |
| — | **New in Phase B: ES-6, ES-7, ES-8** | Found by package-level scope alignment and the identities.py review (§§6–7). |

### 2.2 Final findings

**L-1 (LRG). Prop 3: the k↓1 limit lim r_k = r₁ ∈ (1/2,1].**
- *Where:* the proof of Prop 3, l.338–348 ("on bounded common phase sets … A finite net by Rellich gives convergence in operator norm").
- *Issue:* the operators b_k(q) live on k-dependent normalized phase sets with different radii R_k. The argument asserts operator-norm convergence at fixed q<1 via "bounded common phase sets" (a Rellich net), plus strict monotonicity in q. Both are standard but not written out.
- *Repair:* pull everything back to a common normalized label domain. Show that the kernels converge in Hilbert–Schmidt norm on compact subsets of q<1, which follows from continuity of the Lane–Emden profiles in k in C¹ on compacts. Then run the bracketing argument (about half a page).
- *Impact:* only on the limit statement. It does not touch the bounds Σ/2<ω<Σ or b_k(0)<3/4, which are fully proved.

**L-2 (LRG). Thm 6: uniform Hölder control of the first-harmonic trace near the resonant arc.**
- *Where:* l.601–616 ("Discard α<d^{1/8} at cost O(d^{1/16})", l.610).
- *Issue:* Plemelj needs Hölder continuity of the weighted numerator uniformly in the family. This is compressed into a few sentences.
- *Repair:* write the strip estimate explicitly (the AUDIT §4 row already lists its ingredients).
- *Impact:* Thm 6 only. Thm 6 is itself conditional on (4.3) and is not used by Thm 1.

**L-3 (LRG). §3 regularity paragraph.**
- *Where:* the paragraph starting at l.434 ("We give regularity details…").
- *Issue:* it asserts C^{2,α} periods near double turns and analyticity in height via arcsine averaging, at sketch level. The normal form (3.5) needs exactly two derivatives of H and S to give o_{C¹}(η²).
- *Repair:* half a page of elliptic regularity for h, plus a turning-point regularity lemma for the period. Both are standard.
- *Impact:* the conditional periodic route (Thm 5, Thm 6). Not Thm 1.

**ES-1. (6.3) error bound.**
- *Issue:* the stated error κ|ζ|^{1/4} is weaker than the argument gives, which is κ|ζ|^{1/2} from the Hölder-½ freeze.
- *Impact:* harmless, since either bound is o(κ) on the circles used.

**ES-2. References.**
- *Issue:* all citations except [hrs] (Hadžić–Rein–Straub, ARMA 2022) are internal, provisional project paths.
- *Impact:* acceptable for a research draft. It is stated at l.152 and l.1625.

**ES-3. Smoothness of f_e.**
- *Issue:* ‖f_e‖_{C²} grows like 1/w₀ = e^{2L₀/κ}. Thm 1 claims only C¹ closeness and uses C² of f_e only at fixed w₀ (t₀ is chosen after w₀). AUDIT §5 says "No uniform C² bound … is claimed".
- *Repair:* a one-line remark in the paper.

**ES-4. Prop 14 and [train].**
- *Issue:* the angular-derivative estimate ‖∇_n Gb‖ ≤ C‖b‖ is justified by a sketch through [train]'s block formula (O(l⁻²) block norm). It is listed as a hypothesis, so the proposition is correct as stated.

**ES-5. Lemma 12 extension (was LRG-4).**
- *Issue:* the extension to radial and circular points and to non-integer times "by continuity" is correct but terse.
- *Repair:* add the paragraph in §2.1.

**ES-6. STATUS promotes a proof-internal claim.**
- *Issue:* STATUS lists "the positive radial essential spectrum is [Σ,∞)" under *What the draft proves*. In the paper this appears only as a paragraph inside the proof of Prop 3 (l.304–316), not in a numbered statement.
- *Assessment:* the argument itself is adequate. It uses compactness of g↦DU_{wg}, the free operator as a direct sum of multiplications by lΩ, and Weyl's theorem. The band union [Σ,∞) is Lemma 2.
- *Repair:* move the claim into Prop 3's statement or a remark.

**ES-7. STATUS wording on flattening.**
- *Issue:* STATUS says "cannot flatten the stellar slope on the entire interior resonance". The paper (l.532–533) says the stronger "even on an arbitrarily thin set".
- *Impact:* an understatement, not an overclaim. Harmonize the two.

**ES-8. Evidence description.**
- *Issue:* AUDIT says each of the 29 identities.py comparisons "has a changed prediction which must be rejected". At least seven are algebraic tautologies that cannot fail short of a typo:
  - #18 `3**3//3 == 9`;
  - #19–20 `t−t == 0`;
  - #21–22 `g+g/2 == 3/2^{2j+1}`;
  - #27 `(3/5)²+(4/5)² == 1`;
  - #29 `(1−ξ)/(1−ξ²) == 1/(1+ξ)`.
  They record a normalization rather than test the paper.
- *Impact:* consistent with "Diagnostic use only", but the count overstates the testing power. No proof uses them.

---

## 3. Result-by-result verdicts (14/14)

| # | Result | Where (line / PDF page) | Verdict | Basis | Findings |
|---|---|---|---|---|---|
| 1 | **Thm 1** Internal instabilities and confined oscillations | l.101 / p.1 | **Holds as stated** | Assembly of Lem 9–10, Prop 11, Lem 12, Prop 13, mass scaling (6.5), time reversal, Newton maximality. All checked by hand; S06, S07, S09 | ES-3 |
| 2 | **Lem 2** Width of the radial band | l.198 / p.3 | **Holds** | Pohozaev, M/R<(5−p)/(p+1), y^{p−1}≤(1+r²/4)^{−1}, Liouville q≤9/2, Sturm. Exact rational margin 2sinh(π√2/3)=4.16975 > √(120/7)=4.14039. Σ²≤8M/R³<1/3. S01 (exact) and S02 (9 indices k∈[1,3.45]) | — |
| 3 | **Prop 3** gap location, simplicity, k↓1 limit | l.259 / p.3 | **Holds**; the limit is a sketch | Static bound by Picone/Wirtinger with s₁=x·v, ∫w v_iv_j=ρ₀δ_ij, and 4πρ₀<3m/r³. b_k(0)<3/4 ⇒ b_k(1/2)<1. Sine formula (2.4) and Green kernel checked. S03: b_k(0)=0.58–0.60. P01: r_k matches the author's screen | L-1, ES-6 |
| 4 | **Prop 4** Cost at the moving surface, cη^{k−1} | l.367 / p.5 | **Holds** | L(θ) first coefficient −Ω(e^{2πiΩ/ω}−1)(h₁/(Ω−ω)+h̄₁/(Ω+ω)) ≠ 0. The two-depth second difference a₀\|(D₀+1−L)^k−(D₀+1)^k−(D₀−L)^k+D₀^k\|η^k>0 by strict convexity. S04, with controls at Ω/ω=2 and k=1 | — |
| 5 | **Thm 5** Interior return test (3.6) | l.478 / p.6 | **Holds** (a necessary condition) | Invariant circles from C¹ closeness. Rotation number exactly 2 by the strict sign of Ω_b, with no twist needed. ∮İ=0 ⇒ the (1,2) Fourier selection. Lie factor ½{H,S}. S04 | L-3 |
| 6 | **Thm 6** Dressed trace (4.1)–(4.2) | l.563 / p.7 | **Holds** (conditional on (4.3), stated) | Only l=1 is singular at λ=2ω. Plemelj gives πλδ. Signs of the density pairing, of the physical correction and of Poisson all re-derived. The kernel V=K_+V forces V₁=0, so Γ is well defined. S05 | L-2 |
| 7 | **Cor 7** Exact alternative at quadratic order | l.698 / p.9 | **Holds** | (D−iλ){g₁,S}={φ'Dh,S}+{g₁,h}. The φ'' cancellation {φ'Dh,S}−{g₁,h}=φ'D{h,S}. Integrability ⇔ zero first trace. S05 (symbolic) | — |
| 8 | **Thm 8** Quadratic radiation rate 2λΓ(h) | l.754 / p.10 | **Holds** (conditional on invertibility of 1−K_+, stated as unverified) | Reduction to u̇=Lu+e^{−iλt}p with p=−D(B−U_C). L is skew in [·,·]_*. ‖u‖_*²≥‖u‖_w²/4. Spectral density λΓ/π and Fejér mass 2π give 2λΓ. S05: Fejér 6.28302, Friedrichs toy | — |
| 9 | **Lem 9** A frequency below the core band | l.889 / p.12 | **Holds** | Collar orbits e∈(−d,−d/2) with both turns inside R_d and Ω<Σ_d. Ω_e≠0 by analyticity on a connected domain. S09: collars exist for d=0.08…0.01, Ω_e≈−1.1, Σ_d↓Σ | — |
| 10 | **Lem 10** Uniform compensation (Abel) | l.950 / p.12 | **Holds** | s=Ω−ω_* used as a velocity variable, so the cusp is never differentiated in r. (5.6) with B(3/2,1/2)=π/2. C is supported deeper, inside the core. Exact density cancellation at every radius gives the same potential. S06: Abel round trip error 1e−14 including the tail above supp D | — |
| 11 | **Prop 11** Multiple oscillatory instabilities | l.1123 / p.15 | **Holds** | B₀=A_*^{1/2}D₀^{−1}A_*^{1/2} with D₀^{−1}=I+compact, which has only a finite negative subspace, so infinitely many positive eigenvalues remain. Pencil 1−K=D−tA_*+E with t=2κlog(Δ/(−iζ)). Woodbury. Circles stay in the cone (1/4<π/4). w₀=e^{−2L₀/κ}≤\|ζ\|². ‖E‖=o(κ) against a resolvent ≤C/κ, so Rouché/Gohberg–Sigal applies. 2κlog(1/γ_j)→1/b_j. S06 | ES-1 |
| 12 | **Lem 12** Steady transport and polynomial sources | l.1218 / p.16 | **Holds** | DΦ_{jT}=Q^j(Q^{−1}DΦ_T)^j; \|eig\|=1 ⇒ (1+j)^5. Laurent trick j!·coef_{(μ−μ₀)^j} absorbs Jordan resonances. S07: Plummer slope 1.002, chaotic control | ES-5 |
| 13 | **Prop 13** A past asymptote with specified exponent | l.1284 / p.17 | **Holds** | Order n → B₀' → t₀. Duhamel contraction in a weighted C⁰ norm with α=(n+½)γ. Interpolation to C¹. Wave map W_t ⇒ f=f_e∘W_t, which gives positivity, equimeasurability, connected positive set and exact mass. Support control by ∫‖F_f−F_e‖<∞ | — |
| 14 | **Prop 14** Loss from the two measured copies | l.1475 / p.19 | **Holds under its listed hypotheses** | ‖b‖²=c₁²+c₂² conserved. Integrand = ‖(1−P)b‖². ż=2iλz. [Q,X]=4n₃(1−n₃²)/J. P₃ pairing −8/35. Integration by parts over one beat T_*=π/\|λ₁−λ₂\|. Pure-path exclusion. (8.3) via the Casimir primitive. S08. [train] §3 transcription verified | ES-4 |

---

## 4. Answers to the audit brief

**(a) Theorem 1 and §§5–7.**
- *Lemma 9.* The collar chart exists. Ω_e≠0 off a nowhere-dense set by real analyticity of the trimmed density for y>d.
- *Lemma 10.* The compensation is exact at every radius. The key device is to use s=Ω−ω_* as a velocity coordinate (∂_{p_r}s=Ω_e p_r; at p_r=0 vary J with one turn fixed), so the √(s²+w₀²) cusp is never differentiated in r. C(u)≠0 beyond the top of supp D (the Abel tail), but that tail stays inside the core, where q_d>0. Hence positivity holds for small κ.
- *Prop 11.* The compression A_*^{1/2}(1−K_d(ω_*))^{−1}A_*^{1/2} keeps infinitely many positive eigenvalues even for an indefinite D₀. Reason: D₀^{−1} is identity plus compact, so its negative subspace N is finite-dimensional. Then (B₀x,x)>0 on the finite-codimension subspace {A_*^{1/2}x ⊥ N} of (ker A_*)^⊥, and A_* has infinite rank by nested trace supports.
  - S06 confirms this in finite dimensions. My first flipped-sign control was mis-designed: an indefinite D₀ creates extra zeros from negative B₀ eigenvalues, a feature of the control and not of the paper. I redesigned it with a positive-definite D₀.
- *Order of limits.* d → chart and ω_* → κ → width w₀=exp(−2L₀/κ) → τ → mass scaling (6.5).
  - The constraint w₀ ≤ |ζ|² = Δ²e^{−t/κ} holds because L₀ > max t_j + 1.
  - τ is chosen last, by norm continuity at fixed Im z, and τ=o(d).
  - The mass of the (5.1) solution is M+o(d). Scaling f♯=c^{−1/2}f(x,v/√c) gives mass exactly M, potential cU and frequencies ×√c, at a cost of o(d) in the potential margin. Support stays in E−E₀ ≤ −d/2+o(d), so inside 𝔅.
  - The HANDOFF Route 2.3 order matches the paper's quantifiers exactly. No rate uniform in d is claimed, and none is needed.
- *Lemma 12.* Holds; see the table and ES-5.
- *Prop 13.* Holds. The selected pole need not be the fastest, because α=(n+½)γ dominates every other rate once n is large. Time reversal gives Z=e^{λt₀}F_g.
- *Contrast (1.5).* Newton's shell theorem makes the translation cross term 4π∫(ρ∗ρ̃)/|b−y| maximal at b=0. Radial fields make the rotation fit trivial. So the optimized and unshifted distances are **equal**, and (1.5) is two-sided.

**(b) §§2–4.**
- *Lemma 2:* see the table. The margin 4.16975 vs 4.14039 is thin but exactly verified in rationals (S01).
- *Prop 3:* the static bound is a complete argument.
- *"Eq. (2.3) k↓1 limit".* (2.3) is the definition of b_k and r_k, and the limit is an **unnumbered** display in Prop 3. This is a brief-vs-paper numbering point, not a defect; STATUS uses the same reading. The limit is correct, but its proof is the L-1 sketch.
- *Prop 4:* cη^{k−1} holds by the two-depth strict-convexity argument. The no-differentiable-continuation corollary for 1<k<2 holds, and C¹ convergence is still permitted.
- *Thm 5:* (3.6) holds as a necessary condition with no Dini bound and no twist assumption.
- *(4.1)–(4.2):* every sign is re-derived (Thm 6).
- *Cor 7:* the φ'' cancellation is verified symbolically.
- *Thm 8:* 2λΓ(h) is correct given the stated invertibility hypothesis, which the paper explicitly does not verify.

**(c) §8, Prop 14.** Correct under its listed hypotheses. Every constant was re-derived:
- the bracket [Q,X]=4n₃(1−n₃²)/J;
- the torque (λ₂−λ₁)u₁u₂ Im(z̄₁z₂);
- the P₃ pairing −8/35.

The paper states that no conclusion for (1.1) is drawn from the averaged equation.

**(d) The contract clause table** (main.tex §9 l.1588–1602; STATUS table; contract `../angle_time/notes/CONTRACT.md` l.3, hash-pinned in INPUTS and verified):

| # | Contract clause (CONTRACT l.3) | Paper §9 | STATUS | Audit verdict |
|---|---|---|---|---|
| 1 | Classical attractive 3D VP, no external point mass | Exact, spherical | Exact, in spherical symmetry | **Holds**: §§5–7 use (1.1) only |
| 2 | Fixed pure isotropic LE reference; match mass, remove centre and momentum drift | Exact after (6.5) | Exact by mass scaling, equimeasurability, symmetry | **Holds**: mass exactly M by (6.5) and Prop 13; first moments 0 by spherical symmetry |
| 3 | Phase C¹ initial smallness | Holds throughout the future | Even the supremum over the future is below tolerance | **Holds**: (1.3), with t₀ chosen early |
| 4 | Connected positivity, compact support | Inside the original positive set, by the past map | Diffeomorphic to a connected sublevel; inside {E<E₀} | **Holds**: f=f_e∘W_t |
| 5 | One compact phase box common to the sequence and the whole future | Any closed box ⊃ 𝔅̄ | Same | **Holds** |
| 6 | Two time sequences →∞ on the same orbit | Pairs (1.5) on that launch | Antiphase pairs on the same solution | **Holds** |
| 7 | Absolute positive L² force gap after independent fits | **Fails**, by (1.4) | **Fails**; late diameter → 0 | **Fails, confirmed**: F_f(t)→F_e, contrast ≍ e^{−γt_m}→0 |

**6/7 clauses hold and clause 7 fails, exactly as the package claims.** The decaying contrast cannot supply a launch-dependent but index-uniform c_f in (1.2).

---

## 5. Independent checks

All blind scripts are in `blind/` (frozen, read-only), with logs in `blind/logs/`. They ran under Python 3.10.14, SymPy 1.14.0, SciPy 1.15.3 and NumPy 2.2.6, single-threaded, with `python3 -I -W ignore`, `PYTHONDONTWRITEBYTECODE=1` and `TMPDIR` inside the audit directory. They were written from `main.tex` alone, before unblinding.

| Script | Scope | Checks | Negative controls detected |
|---|---|---:|---:|
| S01 `s01_geometry_sympy` | −A'' formula, Pohozaev, Liouville q (symbolic), exact rational R bound, Kepler period, Wirtinger, ∫w v_iv_j=ρδ | 17/17 | 4/4 |
| S02 `s02_lane_emden_orbits` | Lane–Emden for k∈{1,1.01,1.1,1.5,2,2.5,3,3.4,3.45}: R>√(120/7), M/R bound, y^{p−1} bound, Σ<1/√3, Σ²≤8M/R³<1/3, Ω_c=2/√3, Ω_a,Ω_b<0, Σ at the radial orbit. Also the period formula, the Jacobian, mass via dμ = M, the sine formula (2.4) and the Green kernel | 81/81 | 3/3 |
| S03 `s03_static_bound` | Numerical b_k(q) for k=1.01, 1.5, 2.5: b_k(0)<3/4, b_k(1/2)<1, mass check | 15/15 | — |
| S04 `s04_periodic_route` | Prop 4 L-coefficient; vanishing at Ω/ω=2; two-depth difference (zero at k=1); (3.4); Lie transform O(η²)=½{H,S}; B_l via FFT; the Thm 5 (1,2) selection | 19/19 | 7/7 |
| S05 `s05_radiation_identities` | Cor 7 identities (symbolic); Thm 8 reduction; skewness; Plemelj πλ; Fejér mass 2π; Friedrichs rate | 11/11 | 3/3 |
| S06 `s06_layer_poles` | q_d error ~d^{min(2,k)}; Abel round trip 1e−14; log integral; pencil 2κlog(1/γ)→1/b_j; Woodbury; B₀ positivity count; cone geometry; (6.5) scaling | 35/35 | 7/7 |
| S07 `s07_nonlinear_step` | ‖DΦ_t‖ log-log slope 1.002 (Plummer); \|eig(Q^{−1}DΦ_T)\|=1; DΦ_{7T} identity; chaotic Hénon–Heiles control; Laurent/Jordan; Newton maximality (signed control argmax ≠ 0); contrast formula | 11/11 | 3/3 |
| S08 `s08_slow_quadrupole` | Bracket 4n₃(1−n₃²)/J, [Jn₃,c]=−∂_φc, ż=2iλz, torque, −8/35, parity, zonal orthogonality, T_* | 13/13 | 2/2 |
| S09 `s09_collar_chart` | r·m(r) increasing; collar orbits for d=0.08, 0.04, 0.02, 0.01 with Ω_e≈−1.1; Σ_d↓Σ (k=1.5: 0.21267) | 14/14 | — |
| **Total (Phase A)** | | **216/216 PASS, 0 FAIL** | **29/29 detected, 0 missed** |
| P01 (Phase B) `phaseB/p01_ratio_crosscheck` | Frozen S03 solver applied to the author's indices k=1, 1.01, 1.1 at 3 resolutions | 6/6 | — |

**Phase B cross-validation with the author's independent float code.**
- *Radial edge Σ.* The author's response.log gives 0.31664, 0.31436 and 0.29423 at k=1, 1.01, 1.1. My S02/P01 values agree to all 5 printed digits.
- *Gap ratio r_k.* My values are 0.93212, 0.93529 and 0.96320; the author's are 0.93212, 0.93529 and 0.96322.
- These are two implementations with different quadrature, basis and code base. Both assume the edge at the radial cutoff orbit, which S02 supports numerically. None of these numbers is a proof input in the paper.
- *Not reproduced:* the dressed and bare Γ(h) screens (2.18–2.51 and 7.92–8.49), which are floating screens only.

**Development errors (all script-side, none in the paper).**
- scalar/0-d masking;
- ill-conditioned divided differences near circular orbits, fixed by switching to the paper's Hermite–Genocchi representation;
- a wrong c^{−1/2} factor in my own (6.5) target. The hand derivation shows the operator transforms with factor 1;
- three weak or mis-designed negative controls, which I redesigned;
- a SymPy integration hang in S04, replaced by an FFT check (see §9).

---

## 6. Phase B replay (in a copy, never in place)

**Why a copy.** `verify/replay.py` creates `tempfile.TemporaryDirectory(dir=ROOT, prefix=".replay.")` inside the package root, and `build.sh` writes TeX output there. Running it in place would create (temporary) files in the audited package, which would violate isolation rule (1). So I made a `cp -Rp` snapshot at `replay/snapshot/`. Its 15 hashes equal the start pin (`replay/snapshot_hashes.sha256`).

| Check | Run A (Python 3.10.14) | Run B (Python 3.15.0, the author's recorded version) |
|---|---|---|
| Exit status, wall time | 0, 6.3 s | 0, 4.5 s |
| Inventory and receipt (before and after) | 14 files, agree ×2 | 14 files, agree ×2 |
| identities.log byte match, one-byte mutation rejected | ✔ | ✔ |
| **29 paired checks** | 29/29 pass/reject | 29/29 pass/reject |
| response.log byte match (12 screen rows, controls, 3-resolution test) | ✔ | ✔ |
| 3 pdflatex passes, final log clean | ✔ | ✔ |
| 5 injected warning controls rejected | ✔ | ✔ |
| Pages / results / equations | **21 / 14 / 38** | **21 / 14 / 38** |
| PDF bytes vs shipped `main.pdf` | **identical** `df177b03…12f78c`, one-byte mutation rejected | **identical** |
| Snapshot after the run | hashes unchanged; `.replay.*` removed | same |

**`--with-inputs`.** Not run in the snapshot, because its `../` siblings do not exist there. I did the equivalent by read-only `shasum` of the 20 pinned inputs at their original locations: **20/20 match**, including `../angle_time/notes/CONTRACT.md`.

**Independent rebuild outside the author's scripts.**
- *Build:* 3× `pdflatex -no-shell-escape` with `SOURCE_DATE_EPOCH=1797595200`, `FORCE_SOURCE_DATE=1`, and HOME/TMPDIR/TEXMF* inside `phaseB/build/`.
- *Bytes:* `df177b03410097443bad56401dab153f3b079a59d491f251b6d207999b12f78c`, **byte-identical** to the shipped PDF.
- *Counts:* pdfinfo gives 21 pages; the aux file has 14 `thm` labels and 38 `equation` labels.
- *Warnings:* my broader regex (warning|overfull|underfull|undefined|missing character|rerun|^!) matches only package-description lines (infwarerr, and rerunfilecheck's "has not changed"). There are **0 real warnings**.

**identities.py review.** These are 29 rational or elementary paired checks. Their substantive values overlap with my blind results: Jacobian ½, the 2sinh threshold, the Lie ½, Abel monomials, indefinite compression, Jordan resonance, radial fit, sectoral bracket, −8/35, Plemelj. Some are tautological (ES-8). **response.py** is a scalar float screen with an assumed radial edge; it is honestly labelled "FP ONLY".

---

## 7. Scope alignment: paper ↔ STATUS ↔ HANDOFF ↔ AUDIT ↔ milestone.json ↔ CONTRACT

| Claim | main.tex | STATUS | HANDOFF | AUDIT / milestone | Aligned? |
|---|---|---|---|---|---|
| Rung 7 remains open; no recurring absolute gap; no open-set convergence | l.97–99, §9 | "remains open" | "Read first" | milestone `scope_limits`: "No … recurrent witness is claimed" | ✔ |
| Thm 1: same mass M, same density, potential and connected positive set; supports ⊂ 𝔅; ≥N modes with distinct γ_j; frequencies near the lower radial frequency; max γ small | l.101–135 | "What the draft proves" bullets 1–3 | Route 2 | AUDIT §5–7 rows | ✔ (the reference density changes slightly; both STATUS and AUDIT say so) |
| Forward orbit confined for t≥0; contrast → 0; outgoing future uncontrolled | (1.3)–(1.5), l.1581–1585 | bullet 3 | Route 2.5 | milestone `blockers` | ✔ |
| Order of limits d → κ → w₀ → τ → (6.5) | Prop 11, §6 | — | Route 2.3 | AUDIT §6 row | ✔ |
| Σ/2<ω<Σ; Ω_c>2Σ; only l=1 resonates at 2ω | Lem 2, Prop 3 | §§2–4 bullet 1 | Route 1.1 | AUDIT §2 row | ✔ |
| Essential spectrum [Σ,∞); embedded eigenvalues possible | proof of Prop 3, l.304–316 | listed as proved | — | — | ✔ in content; placement is ES-6 |
| k↓1 limit; crossing, closed form and existence on 1<k≤1.1 unproved; Track B and fable scans not proof inputs | Prop 3, l.145–152 | §§2–4 bullet 2 | Route 1.2 | AUDIT "Scope" | ✔ |
| Edge cost cη^{k−1}; for 1<k<2 no differentiable continuation; C¹ convergence allowed | Prop 4 | bullet 3 | Route 1.3 | AUDIT §3 row | ✔ |
| (3.6) without Dini; no C¹ flattening of the phase slope; the field could still cancel | Thm 5, l.532–536 | bullet 4 ("entire interior resonance") | Route 1.3–1.4 | AUDIT §3 row | ✔ (STATUS understates; ES-7) |
| Thm 8 assumes the inverse; Γ>0 not established; no nonlinear radiation law | Thm 8, l.1574–1580 | bullet 5 (bold) | Route 1.4–1.5 | milestone `blockers`: "sign … undetermined" | ✔ |
| §8: pure two-speed path impossible; loss over one beat; locking allowed; no lift to VP | Prop 14, (8.3), l.1431 | "Three-dimensional slow beating" | Route 2.6 | AUDIT §8 row | ✔ |
| Clause table 6/7, clause 7 fails | §9 table (p.21, last row) | contract audit table | "final row of the table on p. 21" (verified on PDF p.21) | — | ✔ |
| 21 pp., 14 results, 38 equations, 29 paired checks; review pending; unfiled | — | "Evidence" | "Replay and provenance" | milestone `unfiled: true`, `review.status: pending` | ✔ (replayed) |

Every page link in STATUS and HANDOFF was checked against the rebuilt PDF:
- Thm 1: p.1; §2: p.2; Lem 2 and Prop 3: p.3; Prop 4: p.5; Thm 5: p.6;
- Thm 8: p.10; §5: p.11; Lem 9–10: p.12; Prop 11: p.15; Lem 12: p.16;
- §8 and Prop 14: p.19; table: p.21.

**Alignment is exact except for the two wording points ES-6 and ES-7. Neither is an overclaim.**

---

## 8. Zero-mutation proof: start and end hashes

The start pin is from 2026-12-18T21:15:05Z, before any package file was opened. The end check ran at 2026-12-18T22:03:15Z (`verify_zero_mutation.sh END`). Sizes and mtimes are from the end stat. Every mtime (20:43–20:50Z) **predates the audit start**.

| File | Size (B) | mtime (UTC) | SHA-256 at start | SHA-256 at end | Match |
|---|---:|---|---|---|---|
| `HANDOFF.md` | 5786 | 2026-12-18T20:49:30Z | `f9d6b7f8749caa3ea1dd9a6789cc3595984256323c5c076d9060cc1b2f39b7d2` | `f9d6b7f8749caa3ea1dd9a6789cc3595984256323c5c076d9060cc1b2f39b7d2` | ✔ identical |
| `PACKAGE.sha256` | 1162 | 2026-12-18T20:50:47Z | `bfebbac238a4bfef8e5f621ed31df1417fde7c8bc05334266eef6a9478052f24` | `bfebbac238a4bfef8e5f621ed31df1417fde7c8bc05334266eef6a9478052f24` | ✔ identical |
| `STATUS.md` | 6281 | 2026-12-18T20:49:01Z | `3b5b4d9d9146761c5fc0da7326d7e55cd47dc261f26045619ccc4ca14978b561` | `3b5b4d9d9146761c5fc0da7326d7e55cd47dc261f26045619ccc4ca14978b561` | ✔ identical |
| `milestone.json` | 4198 | 2026-12-18T20:50:47Z | `929db7860be81eec4166f9afeda895edb73540ff39350bfcfe3ff976173c2f27` | `929db7860be81eec4166f9afeda895edb73540ff39350bfcfe3ff976173c2f27` | ✔ identical |
| `paper/main.pdf` | 458993 | 2026-12-18T20:48:12Z | `df177b03410097443bad56401dab153f3b079a59d491f251b6d207999b12f78c` | `df177b03410097443bad56401dab153f3b079a59d491f251b6d207999b12f78c` | ✔ identical |
| `paper/main.tex` | 78360 | 2026-12-18T20:48:09Z | `52ffde716d9e353bcdffbf81a6abc398fa77a53ca94693bf428adcbba5d899b0` | `52ffde716d9e353bcdffbf81a6abc398fa77a53ca94693bf428adcbba5d899b0` | ✔ identical |
| `verify/AUDIT.md` | 10719 | 2026-12-18T20:50:23Z | `6f755d1c98b1bb11bfb85518123d3bd7b335d789aa93ab1237c8a3856a831afa` | `6f755d1c98b1bb11bfb85518123d3bd7b335d789aa93ab1237c8a3856a831afa` | ✔ identical |
| `verify/INPUTS.sha256` | 2139 | 2026-12-18T20:48:28Z | `5a92567f5856ebb0b120ecdf7062314cef98a20e794d7d5e17161cce5768ba9c` | `5a92567f5856ebb0b120ecdf7062314cef98a20e794d7d5e17161cce5768ba9c` | ✔ identical |
| `verify/build.sh` | 1037 | 2026-12-18T20:43:16Z | `deafc504abfab153e0f36c44af6a11ebacd3e2d440f4c020f763dda23ffbd368` | `deafc504abfab153e0f36c44af6a11ebacd3e2d440f4c020f763dda23ffbd368` | ✔ identical |
| `verify/identities.log` | 1782 | 2026-12-18T20:46:04Z | `31398bcaabb25bb5650df3d20a636aea0a195295f84669333a410d9f1d77494b` | `31398bcaabb25bb5650df3d20a636aea0a195295f84669333a410d9f1d77494b` | ✔ identical |
| `verify/identities.py` | 5387 | 2026-12-18T20:46:04Z | `5caaa2419ad83170cc5583f178862378b33af361febb11cb7c578e2be8ad0659` | `5caaa2419ad83170cc5583f178862378b33af361febb11cb7c578e2be8ad0659` | ✔ identical |
| `verify/replay.py` | 4847 | 2026-12-18T20:48:09Z | `d4fc2155ea22b75e545d5bd85b9cc5fca49d58893e027dbfecd4ea728eceb458` | `d4fc2155ea22b75e545d5bd85b9cc5fca49d58893e027dbfecd4ea728eceb458` | ✔ identical |
| `verify/reproduce.sh` | 501 | 2026-12-18T20:46:50Z | `7a33acf9ced2335a2d2b3656e45320647d329243b706d47fbd4cc2ade647bb75` | `7a33acf9ced2335a2d2b3656e45320647d329243b706d47fbd4cc2ade647bb75` | ✔ identical |
| `verify/response.log` | 1321 | 2026-12-18T20:46:07Z | `d7020d5ec2d4a6acacef22d3508966df2acc31d9e8f6ae2ea7b4b02ab8fb38f4` | `d7020d5ec2d4a6acacef22d3508966df2acc31d9e8f6ae2ea7b4b02ab8fb38f4` | ✔ identical |
| `verify/response.py` | 10554 | 2026-12-18T20:46:04Z | `61e58c391556b54552c6773b119ef535496535553efc3642b11008cd83ffb52e` | `61e58c391556b54552c6773b119ef535496535553efc3642b11008cd83ffb52e` | ✔ identical |

- **15/15 identical.** No hidden files or `__pycache__` in the package (count 0). Blind freeze manifest: 26/26 OK; manifest digest OK.
- The final re-verification, run after this report was written, is appended below and to `hashes/timeline.txt`.

---

## 9. Hygiene disclosures

- **No git commands** of any kind were run. **No registry update.** The research-handoff registry was not touched, per hard rule (3), which overrides the generic CLAUDE.md handoff instruction. No shared file was edited.
- **All my scripts wrote only inside this audit directory.** TMPDIR, HOME (for the builds), TEXMF caches and logs were all redirected into it. No file was written by my scripts to `/tmp`.
- **One harness-side write outside the audit directory (disclosed).** During Phase A development the Claude Code tool harness auto-backgrounded a slow S04 run (a SymPy integration that hung, later replaced by an FFT check). The harness captured that task's stdout to its own task-output file under `/private/tmp/claude-501/…`. My script did not write this file. It lies outside both the audited package and the sibling directories, and it contains only S04 progress output. Every later run redirected its output into `blind/logs/` so that backgrounding could not recur. The harness also keeps its own session transcript under `~/.claude/`, as it always does.
- **Read-only access outside the package.** I read `../angle_time/notes/CONTRACT.md` and `../track_b_slow_recurrence/paper/main.tex` §3, and computed `shasum` over the 20 INPUTS-pinned files. All of this was read-only and happened after unblinding.
- **Single-threaded throughout.** The blind suite took 79 s, P01 took 105 s at about 99% of one core, and each replay took about 5 s.

---

## 10. Recommended (non-blocking) edits for the author

1. **L-1.** Write out the k↓1 operator convergence on a common normalized label domain.
2. **L-2.** Expand the Hölder trace strip estimate (l.601–616) into a lemma.
3. **L-3.** Add a turning-point regularity lemma for the periods (C^{2,α}), plus elliptic regularity for h.
4. **ES-5.** Add the one-paragraph uniform-constant and continuity extension to Lemma 12 (§2.1 above).
5. **ES-1.** Replace κ|ζ|^{1/4} with κ|ζ|^{1/2} in (6.3), or say why the weaker bound is stated.
6. **ES-3.** Add a remark that ‖f_e‖_{C²} ~ e^{2L₀/κ} and that only C¹ closeness is claimed.
7. **ES-6.** Move the essential-spectrum statement into Prop 3 (or a remark). **ES-7:** harmonize the STATUS wording with l.532–533.
8. **ES-8.** In AUDIT.md, separate the tautological normalization records (#18–22, #27, #29) from the genuine falsifiers.

---

## 11. Limits of this audit

- This is a careful referee-grade audit, not a formal proof certificate. The numerical scripts are falsification tests on the actual Lane–Emden profiles and on toy models. They cannot prove an inequality or an asymptotic statement.
- The Lane–Emden numerics cover 9 indices in [1, 3.45]. The analytic proofs cover the whole range 1<k<7/2, and the paper uses no computed quantity.
- The cited drafts were not audited, apart from the [train] §3 transcription used in §8.

---

### Final re-verification (appended after writing this report)

`2026-12-18T22:08:09Z FINAL_HASH_CHECK package=IDENTICAL files=15 hidden_or_pycache=0 blind_manifest=OK manifest_digest=OK`

- `hashes/FINAL_hashes.sha256` is byte-identical to both `hashes/start_hashes.sha256` and `hashes/END_hashes.sha256`.
- `hashes/FINAL_stat.txt` is identical to `hashes/END_stat.txt` (same sizes and mtimes).
- **Zero mutation of the audited package is confirmed at the finish.**
