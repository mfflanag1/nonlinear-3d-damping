# Independent hostile re-audit: `alltime_rigidity_sharp_endpoint_v2` (Release #31 v2)

**Target.** *Transport, shear and half-line rigidity in spherical Vlasov–Poisson flow*, v2, 23 pp. Package `recurrence/alltime_rigidity_sharp_endpoint_v2/`.
**Baseline.** v1 package `recurrence/alltime_rigidity_sharp_endpoint/` and its review `recurrence/independent_audit_sharp_endpoint_20261218/REVIEW_SHARP_ENDPOINT.md` (SHA-256 `fce384aa…23f3`). That review found 0 F / 0 SG / 1 LRG / 0 FS / 5 ES.
**Auditor.** Claude Opus 5.5 (`claude-opus-5-5`), cross-model. **Date.** 18 December 2026.
**Scope.**
- Every declared repair: LRG-1 and ES-1 to ES-5.
- The complete v1→v2 diff, including the bibliography and the companion files STATUS, HANDOFF, DIFF, AUDIT and milestone.
- Replay on a snapshot and an independent rebuild of both PDFs.
- Text that is unchanged from v1 was re-read only where a repair depends on it.

## 1. Verdict

| Class | v1 | **v2** | Disposition |
|---|---:|---:|---|
| **F**: Fatal | 0 | **0** | none |
| **SG**: Substantial gap | 0 | **0** | none |
| **LRG**: Locally repairable gap | 1 | **0** | LRG-1 is **closed**. The new Lemma 2 proof is correct and complete at research-draft level. |
| **FS**: Formula/sign slip | 0 | **0** | Every new display was re-derived. None contains a slip. |
| **ES**: Exposition/scope | 5 | **0** | ES-1 to ES-5 are all **closed**. No new item rises to ES level. Five minor observations are listed in §6 and not counted. |

**Answer to the mission question: yes.** v2 achieves **0 F / 0 SG / 0 LRG / 0 FS**, with 0 ES as well.

- **Every repair is correct.** I checked each one by hand. Each also passed independent SymPy, NumPy, SciPy and mpmath checks that include negative controls (§4).
- **The repairs stay local.** All 15 result statements are byte-identical to v1. 29 of the 30 numbered displays are identical; the one that changed is (7.3), which is the ES-2 repair. All 58 compiled label numbers, including the 33 equation numbers, are unchanged. Citations [1]–[4] keep their numbers, and [5] is the new ASreview entry.
  - The diff has 15 hunks. Every one lies in a declared range except a one-word header change, which is cosmetic.
  - No v1 sentence was dropped without an equivalent or stronger replacement (§3).
- **Reproducibility is confirmed.**
  - `reproduce.sh` on the snapshot: exit 0, 123/123 exact checks, manifest 11/11, 23 pages, 0 warnings or bad boxes, byte-identical PDF.
  - My own three-pass builds reproduce both PDFs byte for byte: v2 `c4264d0b…e01e0` and v1 `ecdfc7b2…384b`.
  - The target's hashes were identical at the start and end of the audit.
- **Residual risk is scope, unchanged from v1 and disclosed by the target (§7).**
  - The connected-star results import Release #30 estimates. Release #30 now has a cross-model review but has not been refereed by a journal.
  - At k = 3/2 and 2 the moving-cutoff conclusion still assumes Λ = ∅, which is the computer-assisted [RE, Thm 1.1].
  - Below β_c the shell problem remains open.

## 2. Protocol and custody (full log: `scratch/timeline.log`)

| Stage | UTC | Record |
|---|---|---|
| Start pin | 18:07:02 | v2 `PACKAGE.sha256` **10f317e3b23b0fa5759247012b3558ea669477a52f82558bb9f4712a2e9949fd** (11/11 OK), `paper/main.tex` **279754d1…6e7a**, `paper/main.pdf` **c4264d0b…e01e0**. v1 `PACKAGE.sha256` **8710973b…f80b** (15/15 OK), `main.tex` **c701956a…7b04**, `main.pdf` **ecdfc7b2…384b**. The v1 values are identical to the v1 review's recorded start and end pins. Per-file list of all 28 v1+v2 files: `scratch/start_all_files.sha256`. |
| Read | → 18:12 | Read the v1 review, DIFF_V1_TO_V2.md, STATUS, HANDOFF, milestone, verify/AUDIT.md, the full v1→v2 diff, and v2 `main.tex` around every change (ll. 1–170, 400–760, 840–872). I read `reproduce.sh`, `guard.py` and `analytic.py` in full before running them: they do pure computation and a local TeX build, with no network or file I/O outside the package. This re-audit was not blind. The mission is to verify declared repairs, so the line map was read first. |
| Snapshot and replay | 18:12:45 → 18:12:51 | `cp -Rp` to `scratch/snapshot_sharp_endpoint_v2/`, identical under `diff -r`. `PYTHON=python3 sh verify/reproduce.sh` gave exit 0 in 5.45 s (`scratch/replay_reproduce.txt`). Afterwards the snapshot was again identical to the original: the replay's `.replay.*` tree was removed. |
| Independent rebuild | after replay | Three pdflatex passes per version in `scratch/rebuild_v{1,2}/`, with `SOURCE_DATE_EPOCH=1797595200` and `FORCE_SOURCE_DATE=1`. Both builds are byte-identical to the package PDFs. |
| Scripts | after rebuild | `scratch/scripts/a01–a03`, run with `python3 -I -B` and one thread. All PASS. Outputs are in `scratch/outputs/`. |
| End pin | 18:25:47 | All 28 v1+v2 files are identical to the start list (`cmp`). Manifests: v2 11/11, v1 15/15. |

**Toolchain.** Python 3.10.14, SymPy 1.14.0, NumPy 2.2.6, SciPy 1.15.3, mpmath 1.3.0, pdfTeX 1.40.29 (TeX Live 2026), Poppler 26.02.0. These match the versions recorded in the package's AUDIT.md.

**Hygiene.**
- I wrote only inside `independent_audit_sharp_endpoint_v2_20261218/`. Every other directory was opened read-only, including v1, v2, the v1 review, REVIEW_ALLTIME_SHELL.md, the AS source and PDF, and the RE/GK/P3 sources, which were only hashed.
- **No git, GitHub, network, registry or external-model command was run.**
- All jobs were serial and single-threaded (`OMP/OPENBLAS/VECLIB/MKL_NUM_THREADS=1`).
- The first run of `a02` aborted on a bug in my own script: the Newton step divided by zero at y = z. I fixed the guard and re-ran the whole script. No target file was involved.

## 3. Preservation of v1 (mission item 2): `scratch/outputs/a01.txt`

| Check | Result |
|---|---|
| Result statements (theorem, lemma, proposition, corollary environments) | 15 in v1, 15 in v2, **byte-identical and in the same order** |
| Numbered displays (every unstarred `equation`, `align`, `gather`, `multline`, `eqnarray`, `flalign`, `alignat`) | 30 and 30. **Exactly one differs, `eq:edgeint` = (7.3)**, which is the ES-2 repair. |
| Unnumbered displays | 0 removed or altered, 6 added. The 6 are the LRG-1 Taylor identity, the integration-by-parts `align*`, the φ derivatives, the period formula, the 319/315 display and the k>2 majorant. |
| Compiled labels (from my own v1 and v2 builds) | 58 = 58, **identical label→number map**, 33 equation labels. Only page numbers shift: Lemma 2 grew by about one page. |
| Bibliography | `AS=1, P3=2, RE=3, GK=4` unchanged, plus `ASreview=5` |
| `\label` list in the source | identical and in the same order |
| `guard.py` baselines | I recomputed `V1_STATEMENTS` and `V1_EQUATIONS_EXCEPT_EDGE` from the **v1** TeX, and `V1_NUMBERING` from **my own v1 build**. All three equal the hard-coded values, so the guard really compares against v1 and is not circular. `V2_EDGE` equals the digest of the v2 (7.3) block. |

**Hunk inventory.** difflib finds 15 changed hunks against the declared v1 ranges in DIFF_V1_TO_V2.md.
- **14 lie in declared ranges**: v1 116 (+ the inserted 149–161), 395, 444–447, 485, 497, 505, 526, 530, 535, 579, 629 (+ the inserted 738–747), 747, and the bibliography insertion.
- **One is undeclared: line 59**, a header change from "ANALYTIC RESEARCH DRAFT" to "ANALYTIC DRAFT V2". It is cosmetic (O-1).

I compared every v1 sentence that is missing verbatim from v2 against its replacement. Each was **replaced by an equivalent or stronger statement**:
- the v1 "u_c<2" became "u_c<315/319";
- "We do not claim the converse bridge for every other index" became the explicit 1<k<2, k≠3/2 restriction;
- "Analyticity follows by the same truncations" became "locally uniform convergence gives interior analyticity";
- "Use its instantaneous chart" became "Use the instantaneous chart".

The deleted lead-in "We give the details for the new cutoff case as well." carried no claim. **There are no unannounced substantive edits.**

The only new mathematical assertion outside the proofs is the k>2 converse in the Remark after Theorem 10. That is the declared ES-4 repair and is not a numbered result.

**Cross-references.**
- Every page anchor in DIFF, HANDOFF and STATUS resolves in the compiled PDF:
  - LRG-1 is on pp. 2–3, ES-1 on p. 13, ES-2 on pp. 12–13, ES-3 on pp. 16, 18 and 23, and ES-4 on p. 14;
  - ES-5 is on pp. 3, 10, 15, 15 and 19;
  - Prop 9 is on pp. 9–10, Thm 10 on pp. 11–14, Thm 11 and Prop 12 on pp. 14–18, Lemma 13 on pp. 19–20, and the chirp on p. 23.
- Every `main.tex#Lxx` link points at the stated passage.
- The DIFF "Report" line ranges (54–71, 73–74, 76–79, 81–85, 87–91, 93–99) match the v1 review.
- The analytic.py line ranges in AUDIT.md (31–79, …, 244–273) match its `group =` boundaries.
- The milestone evidence hashes equal the manifest minus `milestone.json`.
- Review status is `pending`, and the note reads "unfiled local proposal".

## 4. Repair-by-repair verification (mission item 3)

### LRG-1: Lemma 2, period regularity through circles (v2 ll. 111–147, PDF pp. 2–3). **CLOSED.**

**Hand check against the paper's own chart.** From (2.1), u²/2 = 2Eq − P(q) − ℓ and q̇ = u, so u̇ = 2E − P′(q) = P′(z) − P′(q) with P′(z) = 2E. This gives R² = u²/2 + φ(q,z)², where φ² = P(y) − P(z) − P′(z)(y−z) (l. 120). On the orbit, dq = −R sin t ∂_vι dt and |u| = √2 R sin t. The full period is therefore √2∫₀^π ∂_vι(R cos t, z) dt (l. 140). Each step follows:
- **The integrations by parts (ll. 124–127).** Write F = P″. Then x∂_x F(z+sx) = s∂_s F and x∂_z F(z+sx) = ∂_s F. Integrating by parts, with boundary terms s(1−s)F|₀¹ = 0 and (1−s)F|₀¹ = −F(z), gives both identities.
- **φ ∈ C^{2,β}.** Both right-hand sides are C^{1,β} in (x,z), including x = 0, because P ∈ C^{3,β} by l. 87. Moreover 2M + xM_x = ∫₀¹F(z+sx)ds, so ∂_x(x√M) = ∫F/(2√M) ≥ c > 0 and ∂_z(x√M) = xM_z/(2√M). Both are C^{1,β}, so φ ∈ C^{2,β} jointly.
- **The inverse.** The map (y,z) ↦ (φ,z) is a C^{2,β} diffeomorphism, so ι ∈ C^{2,β} jointly.
- **The period.** ∂_vι ∈ C^{1,β}, so Per ∈ C^{1,β} jointly. Evenness under t ↦ π−t needs no symmetry in z, and ∂_R Per(0,z) = √2 ∂²_vι(0,z)∫₀^π cos t dt = 0.
- **The radial substitution.** It holds by |ŵ₁−ŵ₂| ≤ 2h/r and r^β min(2, 2h/r) ≤ 2h^β.

This is precisely the repair proposed in the v1 review, with the details written out.

**Independent checks (`a02`, ALL PASS).**
- **(A) Symbolic identities.** SymPy, with the transcendental test family P = e^y − cos(3y)/9 + y⁴/12. This deliberately differs from the package's polynomial jet. Checked at 50 digits:
  - x²M = Taylor remainder;
  - xM_x = −∫(1−2s)F;
  - xM_z = ∫F − F(z);
  - 2M + xM_x = (P′(z+x) − P′(z))/x;
  - both derivatives of φ;
  - the limit √(F(z)/2) at the circle.
  All residuals are 0. The flipped-sign negative control is detected (residual 0.367).
- **(B) The period formula against the dynamics.** For an anharmonic P, √2∫∂_vι dt = 4.00500695868608 and direct DOP853 integration of q̇ = u, u̇ = P′(z) − P′(q) gives 4.005006958686089. Per(R→0) = 2π/√P″(z) to 15 digits. Evenness holds for asymmetric P.
- **(C) Sharp regularity.** Take P″ = 2 + y + |y−y₀|^γ with the cusp on the circle and β = 0.4.
  - With γ = 1+β, which is the paper's hypothesis P ∈ C^{3,β}, the log-slopes of Per(R) − Per(0) are 1.362 → 1.3989, approaching 1+β. ∂_R Per(R,y₀) → 0 like R^{0.398}. So Per ∈ C^{1,β} with ∂_R Per(0) = 0, as claimed.
  - **Negative control** with γ = β, where P is only C^{2,β}: the slopes approach 0.396 and ∂_R Per grows like R^{−0.61}. This confirms the v1 finding that a C^{1,β} inverse gives only a C^β period. It also confirms that v2's added derivative is exactly what is needed.
  - Joint regularity: at R = 0.02 the z-Hölder quotients |Δ_z ∂_R Per|/h^β stay bounded (they decrease) for h = 10⁻²…10⁻⁴. At z = y₀ the R-Hölder quotients of ∂_z Per stay bounded too.

**ES-5(a), the Schauder step (ll. 149–160).**
- The closed C^{2,β} ball on the compact chart is convex. It is compact in C² by Arzelà–Ascoli together with lower semicontinuity of the Hölder seminorm under uniform limits.
- Continuity: if W_j → W in C², then P″_j → P″ uniformly. With φ_y ≥ c this gives ι_j → ι and ∂_vι_j = 1/φ_y(ι_j) → ∂_vι uniformly, hence Per_j → Per, and the normalized averages converge in C⁰. Since 𝒜(W_j) lies in a C²-compact set, every C² cluster point equals 𝒜(W), so 𝒜 is C²-continuous.
- Schauder applies. The argument is correct.

### ES-1: §7.2, exact moment (ll. 544–551, p. 13). **CLOSED.**
- Here A = −y′/r = m/r³. It decreases strictly, and v = r²A/y = 2 at the circle. So y(tr_c) − y(r_c) = ∫rA > A(r_c)r_c²(1−t²)/2 = y(r_c)(1−t²).
- The mass formula 1/u_c = ∫₀¹t²(y(tr_c)/y_c)^p dt with p = 3 follows from u = y^p/A and 3A = ball average of y^p.
- ∫₀¹t²(2−t²)³dt = 8/3 − 12/5 + 6/7 − 1/9 = **319/315** exactly (SymPy and Fractions). Hence u_c < 315/319 < 1, and the downstream 1 + 31u − 12u² > 0 holds on (0,1]; its roots are −0.0319 and 2.615.
- A Lane–Emden p = 3 solve (`a03`) gives R = 6.8968486194, r_c = 3.64958694, u_c = 0.432024682 and x = 0.921143591, identical to the v1 audit.
  - The circle relation, strict decrease of A, the mass formula (2.3146825686 both ways) and y(tr_c) > y_c(2−t²) all hold, with a minimum margin of 2.6·10⁻⁸ at t → 1.

### ES-2: weight inside display (7.3) (ll. 496–506, 563–568, pp. 12–13). **CLOSED.**
- **Derivation.** The phase measure is 8π²(w/Ω)dψ da db (l. 98), and |g_m|²/F₀ = F₀m²Ω²|Y_m|²/(ω+mΩ)².
  - At fixed a, the edge gives F₀ ∝ (E_c−E)^{k−1} ∝ x^{k−1}, by E_b = D(b)/2 > 0 (checked symbolically).
  - The twist (2.2) gives |ω+mΩ| ≳ s(a) + x on the slices of the indicated sign.
  - So the displayed integrand with the factor w(a, b_e(a)−x) on 0 < x < b_e(a)−a is the correct majorant.
- **Inner bounds.** With w ≲ d_e − x ≤ d_e, the inner integral is at most (π/2)d_e s^{−1/2} at k = 3/2, using ∫₀^∞t^{1/2}(1+t)^{−2}dt = π/2 exactly, and at most d_e log(1 + d_e/s) at k = 2. Over 200 random (d_e, s), the maximum ratio to these bounds is 0.9994 and 0.881 respectively.
- **The corner.** In the model L = c_e − a, s = L², d_e = 2L:
  - with the weight, the inner integral tends to π, which is bounded, and the outer integral is 1.039;
  - **without** the weight, the inner integral is about 1.569/L and ∫_ε¹ grows by about 7.1 per factor 100 in ε, a log divergence.
  - So the v1 display as written was insufficient, and the v2 display is what the proof uses.
- **Other zeros.** A simple zero away from c_e is integrable (0.395). At k = 2 the corner with weight is finite (0.372).
- **Hypotheses used.** The text uses the strict monotonicity −T′ > 0, so zeros are simple away from c_e, and s ≍ (c_e−a)² with d_e ≲ c_e − a at the corner. Both are proved in §7.2 or follow from the nondegenerate minimum of W.

### ES-3: dependence on Release #30 (ll. 630–637, 666–685, 716–721, 864–870, pp. 16–18, 23). **CLOSED.**
- **Citation pins.**
  - The bibliography now identifies [AS] as the *original* Release #30. Its source `alltime_shell_rigidity/paper/main.tex` still has SHA-256 `038a4be8…1e65`, the value pinned by the v1 seam check and the Release #30 review.
  - [ASreview] is `REVIEW_ALLTIME_SHELL.md`, SHA-256 `0b4e84b8…8fd5`.
  - All five dependency hashes in v2 `verify/AUDIT.md` (AS, ASreview, RE, GK, P3) match the live files.
- **Content of the new paragraph.** "The two local proof requests there concern the shell buffer and Lemma 8" is accurate: they are that review's L-1 (point-mass buffer and uniformity of ε₁) and L-2 (Lemma 8 sketch). That review's verdict is 0 F / 0 SG. Its §2 table verifies Lemma 3 and (3.5)–(3.7), (6.3), (6.7), (6.9)–(6.14) and the two §6.4 exponents. Those are the inputs of AS Proposition 7, which is in §6 ("Weighted current through the center", AS PDF p. 11).
- **Imports.** The target does not import AS Lemma 8; its own Lemma 13 does that job. The AS shell-buffer device is not imported either, since the target's §2 has its own buffer argument.
- **The newly specific citation `[AS, eqs. (3.6), (3.7), (6.3)]` (l. 681) is correct** in the AS PDF:
  - (3.6) holds the scalar bounds with N^{1/2−α} and N^{1/2−σ} (p. 6);
  - (3.7) is the master estimate with CD^{3/2}δ√(WZ)W_q(pL^{−σ}M_ψ + √p l₀^{−σ}M_B) (p. 6);
  - (6.3) is D = 1 + δ^{−1/4} (p. 10), so D^{3/2} ≲ 1 + δ^{−3/8} as in the target's (8.6);
  - §§3.1, 6.3 and 6.4 and the (6.8)–(6.14) range are where the target cites them.
- The source is "Keep the existing source and exponent conventions": the citations at old ll. 564, 568 and 619 are unchanged and still correct.
- **Remaining.** The dependence is now on a reviewed but not journal-refereed draft, and the paper says so. This is scope, not a defect. See O-3 for one precision nit.

### ES-4: k>2 converse (ll. 575–587, p. 14; STATUS l. 29). **CLOSED.**
- **The sentence matches word for word.** "For $k>2$ in our range, every physical radial mode of nonzero frequency is an occupied mode at the same frequency." occurs once in `main.tex` (l. 576) and as an identical full line in STATUS.md (l. 29). The v1 STATUS over-claim "The reverse direction also works at \(k>2\)." is gone.
- The other v2 mentions (STATUS l. 31, HANDOFF l. 11, AUDIT l. 22, milestone) are consistent. None claims more than the Remark.
- **The proof is correct.** For k>2, x^{k−1}/(x+s)² ≤ x^{k−3}, and ∫₀^C x^{k−3} = C^{k−2}/(k−2) uniformly in s ≥ 0. Here w is bounded.
  - The other steps of the converse are index-free: the interior poles, the below-circle case, Parseval for large m, and the Ḣ¹ and Poisson conventions.
  - `a03` confirms the bound uniformly in s for k = 2.01, 2.25, 2.5, 3, 3.49, with equality at s = 0.
  - The **k = 2 control** grows like log(1/s) (3.6 → 17.4), so the restriction k>2 is necessary for this majorant.
- Theorem 10's statement is unchanged. The new assertion is correctly a Remark with proof, and the restriction to occupied-to-physical only for 1<k<2, k≠3/2 is explicit.

### ES-5: the five expansions. **ALL CLOSED.**

| Passage | v2 lines | Verdict and independent evidence |
|---|---|---|
| (a) Lemma 2, Schauder continuity | 149–160 | Correct (see LRG-1 above). Compactness, continuity via the cluster-point identification, and the self-map are all sound. |
| (b) Prop 9, Christ–Kiselev time order | 439–449 | Correct. Each pair s<t lies in left × right children of its smallest common dyadic interval (20 000 random pairs). Generation areas sum exactly to T²/2. On each rectangle the bound is min(\|m\|^{−1/2}, √ℓ_ν)·‖1_{I₋}j‖₂: the √ℓ_ν comes from the pointwise terminal bound (l. 437) in L²(I₊). Disjoint outputs plus Σ‖1_{I₋}j‖² ≤ ‖j‖² give the generation norm. Σ_ν min(\|m\|^{−1/2}, √(T2^{−ν−1})) / (\|m\|^{−1/2}log(2+T\|m\|)) ∈ [1.51, 2.46] for T ∈ [2, 10⁹] and m ∈ [1, 10⁶]. The density passage to L² is standard. This is the correct p = q = 2 bisection with the logarithmic loss, not the p<q lemma, and the text claims nothing more. |
| (c) (8.1), weak Hessian chain rule | 607–614 | Correct. For k>1, φ′ is continuous, so (φ_δ)″ = (φ″_{a.e.})_δ: the L¹ gap is ≤ 5·10⁻⁵ at k = 1.2 and 1.5. With the k = 1 control a mass-1 edge atom appears. (φ″)_δ → φ″ in L¹ (0.64 → 0.40 at k = 1.2, 0.15 → 0.05 at k = 1.5; the rate is δ^{k−1}, so convergence is slow). The bounded density of the energy pushforward in 3D velocity (strong convexity, polar coordinates) gives ∫\|g(W)\|dv ≤ C‖g‖_{L¹}. The strip-then-ε order closes (8.1). |
| (d) §8.1, null sets and Hessian congruence | 618–626 | Correct. D²(f∘X) = DXᵀ(D²f∘X)DX + Σ(∂_i f∘X)D²X_i was verified symbolically for generic 2D maps. X and X⁻¹ are locally bi-Lipschitz, so they preserve null sets and essential suprema transfer, and images of shrinking balls form neighbourhood bases. The additive term is continuous: X ∈ C² on short intervals, since a radial C¹ density gives a C² force. Freezing DX costs o(1). The congruence factors are independent of ε, so the 2ε versus 2c₀\|∇E₀\|² − 2ε gap pins Σ for small ε. |
| (e) Lemma 13, compactness, norm continuity and decay of 𝒦(z) | 731–746 | Correct. Phase error ≤ \|m\|L sup_τ‖Ω_τ − Ω₀‖_∞ on delays ≤ L. Minkowski in delay costs L times the uniform kernel error. The order L → cutoffs → τ → ε is right. The static truncated kernels are HS-continuous on [0,L], so operator-valued steps approximate them uniformly. For each step, ∫_u^v e^{−τz}dτ = (e^{−uz} − e^{−vz})/z is entire with value v−u at 0 and \|·\| ≤ min(v−u, 2/\|z\|) on Re z ≥ 0 (20 000 random samples, maximum ratio 1.000000). Uniform approximation, including the O(L^{1/2−σ}) column tail, gives compactness and norm continuity, and \|z\| → ∞ decay follows by an ε/2 argument. This also covers AS review L-2's concern for the target's own lemma. |

## 5. Replay and independent compile (mission item 4): `scratch/replay_reproduce.txt`

| Item | Result |
|---|---|
| Package guard, before | `Verified all 11 manifest entries and the local receipt.` |
| `analytic.py` | 23 + 20 + 7 + 15 + 24 + 16 + 18 = **123 PASS**. Output is byte-identical (`cmp`) to the stored `verify/analytic.log`. |
| TeX, 3 passes, shell-escape off | `Pages: 23`, letter. Guard: "All 15 result statements and all original numbered math except (7.3) match v1"; "58 matching labels including 33 equations. 23 pages, 0 warnings or bad boxes, byte-identical PDF." |
| Package guard, after | 11/11 again, then `Local analytic replay complete.` Exit 0. |
| **Independent rebuild** (`scratch/rebuild_v2/`) | SHA-256 **c4264d0b179c1149956af3a7398fbd97a32c585ae04c1811727e7ecef46e01e0**, identical to the package PDF under `cmp`. 23 pages. The log has **0** warning, overfull, underfull, undefined, multiply-defined or missing-character lines; the only match on "warning" is the `infwarerr` package banner. |
| **Independent v1 rebuild** (`scratch/rebuild_v1/`) | SHA-256 **ecdfc7b2…384b**, identical to the v1 PDF, 22 pages, 0 warnings. This build supplied the independent v1 label map used in §3. |

## 6. Observations (not counted; none affects a result)

- **O-1: one undeclared cosmetic edit.** The header at l. 59 changed from "ANALYTIC RESEARCH DRAFT" to "ANALYTIC DRAFT V2". The DIFF map does not list it. It carries no content.
- **O-2: local notation reuse in the new Lemma 2 text.**
  - x, F and M are explicitly "temporarily" redefined: x = y − z, F = P″, and M(x,z) = P[z,z,y]. Elsewhere in the paper these letters mean the spatial position, the projected profile (l. 166) and the stellar mass (ll. 74, 87).
  - The scoping is stated and no formula becomes ambiguous.
  - The letter s is also both the s-integration variable (ll. 117–133) and the time in 𝒜(W) = 𝓜𝒫_W S(s) (l. 152).
  - Renaming (for example M ↦ 𝔪 and the integration variable s ↦ σ) would help a journal reader.
- **O-3: precision of the ES-3 sentence.**
  - "Checked the phase and center bounds in Sections 3 and 6" is true.
  - However, that review's E-3 and §6 record that the C² scaled-label bound (3.4), which is behind the O(p₁) crossing-angle factor quoted in (8.6), was re-derived only at the level of its arctangent scaling.
  - The [ASreview] bibitem names the file but not its directory; AUDIT.md gives the full path.
  - A revised `alltime_shell_rigidity_v2/` and its own review exist in the tree. The target deliberately pins the *original* Release #30 numbering, and my seam check confirms that choice is internally consistent.
- **O-4: the evidential weight of the package checks.**
  - Several of the 123 "exact checks" are arithmetic restatements, for example `5-30 = -25`, `exp(iπ) = -1` and `81·3 < 378`. The count therefore overstates their independent weight.
  - The package's AUDIT.md correctly says that the regularity, compactness and transport proofs are in the manuscript.
  - `guard.py` fingerprints only result statements and unstarred `equation`/`align` blocks. Prose and unnumbered displays are covered by my full diff (§3), not by the guard.
- **O-5: the pre-existing point-mass device (l. 87, unchanged from v1).**
  - The target uses the same one-sentence "auxiliary annulus with a point-mass star" device that the Release #30 review flagged as L-1 for AS.
  - In the target, the operative reason is stated ("Only the shell is transported there"), and l. 104 supplies the Kepler-limit buffer compactness.
  - I checked that the device is valid. S vanishes on an open neighbourhood of every point outside its support, so {S, H} there is independent of the Hamiltonian. F is stationary for the reference field. So g = S − F obeys (2.3) everywhere in the chart.
  - The v1 review accepted this. I do not count it.

## 7. Residual risk and scope (unchanged from v1 and disclosed by the target)
- **Release #30 dependence.** Prop 12 and Thm 11(i) for k−1 > β rest on Release #30 estimates: (3.6), (3.7), (6.3), (6.8)–(6.14) and Prop 7. These have now had a cross-model review with 0 F / 0 SG, but no journal refereeing. The target discloses this in STATUS, HANDOFF, AUDIT and the new paragraph at l. 631.
- **The spectral premise.** At k = 3/2 and 2 the moving-cutoff conclusion needs Λ = ∅. Theorem 10 identifies this as exactly [RE, Thm 1.1], which is computer-assisted. The target treats it as a premise and uses no computed bound.
- **What remains open.** The shell problem at and below β_c without the logarithmic refinement, and the Dini or bare C¹ case, are open as stated. The chirp on p. 23 is a limitation of interpolation, not a counterexample.
- **Limits of this audit.** My numerics are falsification tests with auditor-chosen test functions: a C^{1,β} cusp potential, a Lane–Emden p = 3 star, and corner models. They are not certificates. The hand verification is the proof check. No proof assistant was used.

## 8. Artifacts (all under `scratch/`; hashes in `scratch/artifacts.sha256`)

| Path | SHA-256 |
|---|---|
| `scripts/a01_preservation.py` → `outputs/a01.txt` | `2a4c623a…a0a4` → `f511b232…e690` |
| `scripts/a02_lrg1.py` → `outputs/a02.txt` | `7376b9d4…c87b` → `538b1061…44a5` |
| `scripts/a03_es.py` → `outputs/a03.txt` | `1ff1b7ab…74fe` → `25de6f00…c728` |
| `replay_reproduce.txt` (replay stdout and stderr, exit 0) | `ecac376a…52b3` |
| `tex_v1_v2.diff` (full diff(1) output) | `619d333a…d337` |
| `rebuild_v2/main.pdf`, `rebuild_v1/main.pdf` | `c4264d0b…e01e0`, `ecdfc7b2…384b` |
| `snapshot_sharp_endpoint_v2/` | replay copy, identical to the original before and after the replay |
| `seam/AS_main.txt` | text dump of AS `main.pdf` (`f32c5b95…ab13`) used for printed numbering |
| `start_*`, `end_*`, `timeline.log` | start and end pins (identical), per-file lists of 28 files |

**Per the request's explicit no-registry and write-isolation rules, the CLAUDE.md research-handoff registry was not updated.** Nothing was filed, sent, committed or submitted.
