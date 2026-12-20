# REVIEW · Frontier C · 16D: `frontier_c_nonradial_3d_damping_k2`

**Type:** strict, blind-then-unblinded, hostile, cross-model audit.

**Auditor:** Claude Opus 5.5 (Anthropic). The package was produced by Codex ("Codex, Frontier C, 16D, 2026-12-19", per milestone.json).

**When:** 2026-12-20 02:35:39Z to 04:12Z, which is 19 Dec 2026 local time.

**Target:** `recurrence/frontier_c_nonradial_3d_damping_k2/`, read-only throughout. Its 23 files are byte-, size- and ns-mtime-identical at START and END (§9).

**Audit dir:** `recurrence/independent_audit_frontier_c_16d_nonradial_3d_20261219/`. Every output of this audit is inside it.

---

## 0. Bottom line

| Class | Blind (frozen 03:47:13Z) | Added in Phase B | **Final** |
|---|---|---|---|
| **F** Fatal | 0 | 0 | **0** |
| **SG** Substantial gap | 0 | 0 | **0** |
| **LRG** Locally repairable gap | 0 | 0 | **0** |
| **FS** Formula/sign slip | 0 | 0 | **0** |
| **ES** Exposition/scope | 8 (ES-1…ES-8) | 4 (ES-9…ES-12) | **12** |

### Mathematics

All **11 numbered results** and all **44 labelled equations** are correct as stated. This holds conditional on the premises the paper imports explicitly:

- occupied-mode exclusion in every degree, from [blocks];
- [real] §2–4;
- [bridge] Thm 32;
- [core] uniform sensitivity.

The package says it does **not** revalidate these premises, and this audit did not either (ES-2). No blind verdict changed after unblinding.

### Reproducibility

- **Hashes:** PACKAGE 22/22, INPUTS 67/67 and the receipt's 21/21 evidence hashes all verify.
- **Replay:** the official `sh verify/reproduce.sh --with-inputs` passes in an isolated mirror. It passes under the documented toolchain and also under Python 3.10.14, with and without `--with-inputs`.
- **PDF:** six clean replay rebuilds and one independent `build.sh` build are **byte-identical** to `paper/main.pdf`. `cmp` reports identical, sha `422d8df8…`.
- **TeX:** **0 final warnings**, bad boxes or missing glyphs. I checked with the package's own regex and with a broader scan.
- **Guards:** a 15-case mutation suite shows every replay guard fires at the intended stage, 15/15.
- **Logged numbers:** 24/24 cross-checks of the package's logged numbers against closed forms and my frozen blind values pass.

### Overclaiming

There is **none in the package**. STATUS, HANDOFF, milestone.json, AUDIT.md and the manuscript all say **Rung 7 (and global damping) remain OPEN**. They also say there is "no infinite-time conclusion or priority claim".

### The brief's framing

The brief's headline overstates the package (ES-1). Nothing is proved about Landau damping as t→∞. All results are:

- finite-horizon;
- conditional;
- stated for prepared, tiny C¹ neighbourhoods with error floors.

The brief also attributes the (1+t)^{-3/2} rate to "α=3 in Thm 1", and puts Cor 9 on the cδ^{-1}log(1/δ) horizon. See §1.

---

## 1. What is actually proved (exact statements, checked against the TeX)

The setting is classical gravitational 3D Vlasov–Poisson with ΔU = 4πρ and **no point mass**. The reference is the k = 2 polytrope φ(e) = a_*(e_c−e)_+², i.e. n = 7/2. Data are written as f = φ(𝓔), in terms of a transported defining energy. Throughout, F_f − F_* is measured in ‖·‖₂ + ‖·‖_∞, and C, C', b, c do not depend on δ.

| Result | Launch class (C¹ radius) | Force bound | Horizon | Also proved |
|---|---|---|---|---|
| **Thm 1** (p. 2) | 𝓔_c(0)+u, ‖u‖<**δ⁸**; mass M_*, zero centre and momentum. Nonempty and relatively open; **no imposed symmetry**. For each fixed ℓ≥1 a launch q exists. | C(δe^{−b√(1+t)}+δ⁵) ≤ C'δ(1+t)^{**−3**} | T_δ = cδ^{-1}log(1/δ) | ‖f(0)−f_*‖_{C¹} ≍ δ; degree-ℓ force ≍ δ; boundary-patch displacement ≍ δ; connected positivity; **whole closed support in one compact phase box** |
| **Cor 8** (p. 14) | same, ‖u‖<**δ⁴** | C(δe^{−b√(1+t)}+δ^{21/8}) ≤ C'δ(1+t)^{**−3/2**} | cδ^{-1}log(1/δ), with possibly smaller c | all conclusions of Thm 1 |
| **Cor 9** (p. 17) | E+δη+u, ‖u‖<**C₀δ²**, fixed direction η | C(δe^{−b√(1+t)}+δ^{85/64}) ≤ C'δ(1+t)^{**−21/32**} | **δ^{-1/2}** | box, positivity, visibility, interface |
| **Thm 10** (p. 18) | cubic launch with three fixed coefficients u₁, u₂, u₃ and velocity-sphere trace (7.2); deviation <**C₀δ⁴**; selected first-order direction | C(δe^{−b√(1+t)}+δ^{21/8}) ≤ C'δ(1+t)^{−3/2} | cδ^{-1}log(1/δ) | order-δ degree-ℓ force and boundary signal; all-label box; no symmetry restriction |
| **Thm 11** (p. 24) | one freely transported profile with its own Newton field; **free quadratic operator** | m≠2n pairs O_N(L^{−N}); pairs (2,0),(1,0) and (0,2ℓ),(0,ℓ) give a response ≥ cL near 2L+R₀ | — | no instability of the dressed or physical system is claimed |

**How the brief's claims compare with the paper**

| Claim in the brief | What the paper says |
|---|---|
| "first full 3D non-radial free-boundary nonlinear Landau damping" | **Not supported** as t→∞ damping. The package itself disclaims priority. |
| "no symmetry restriction" | ✔ |
| "no point mass" | ✔ |
| "≤ C'(δ)(1+t)^{-3/2} [α=3 in Thm 1]" | **Conflated.** Thm 1 has α=3, i.e. (1+t)^{-3}, in a δ⁸ ball. The (1+t)^{-3/2} rate is in Cor 8 and Thm 10. The constant is C'δ with C' independent of δ. |
| "box through cδ^{-1}log(1/δ) [Thms 1, 10, Cors 8–9]" | True for Thm 1, Thm 10 and Cor 8. **Cor 9 only reaches δ^{-1/2}.** |
| echo statements | ✔ for the free quadratic operator on free transport |

---

## 2. Result-by-result verdicts (final)

All verdicts are conditional on the imported premises listed in §0 (ES-2).

| Result (page) | Blind verdict (frozen) | Phase B corroboration | **Final** |
|---|---|---|---|
| **Thm 1** th:main (p. 2) | Correct. Rate δ(1+t)^{-3}; floor δ⁵ (δ^{11/2} actually proved); δ⁸ ball nonempty and relatively open under 7 constraints; all-label box. | STATUS/HANDOFF table (δ⁸, α=3) agrees; page anchor p. 2 ✓ | **Correct (conditional)**; ES-3, ES-4 |
| **Lem 2** lem:boundary (p. 3) | Correct modulo imported regularity (Hölder-β line densities, frequency chart, curvature, [bridge] vacuum-edge bound). Every local step was re-derived, including Hardy with constant 4. | milestone.json lists "boundary divisibility in Lemma 2" as a review point; the blind derivation found no gap there | **Correct (conditional)** |
| **Prop 3** pr:causal (p. 6) | Correct. M(ζ)b_i = b_i+ζ²M(ζ)X_i; Schur complement −ζ²M_*I; the double pole sits only on the translation range and is removed by P. | exact.py's 2×2 rational translation model has the same structure as blind E4 | **Correct (conditional)** |
| **Lem 4** lem:trace (p. 7) | Correct. Co-area plus the 1-D trace give exactly the H¹ budget, uniformly in frequency. | — | **Correct** |
| **Prop 5** pr:packet (p. 7) | Correct. One power δH is gained through the split (t−s)e^{−λ(t−s)}. | — | **Correct** |
| **Lem 6** lem:future (p. 9) | Correct. The coercivity premise comes from [real]. | — | **Correct (conditional)** |
| **Lem 7** lem:acc (p. 10) | Correct. The 20-step recursion reaches δ^{11}; the t>L extension needs (a−b)A₀≥10. | Both AUDIT.md Section 4 points agree: the corrected azimuth controls radial sidebands, and seven corrections fix mass and first moments. The numerical.py sideband check is consistent but only checks a Bessel identity. | **Correct** |
| **Cor 8** cor:four (p. 14) | Correct. Loss 2−1/16; chain gives δ^{127/48} > δ^{21/8}; α=3/2 holds and α=2 fails. | exact.py exponents (gain 31/16, field 127/48, lag margin 1/32) equal blind A. milestone.json flags "the rough action gain in Section 6"; blind found no gap. | **Correct**; ES-3, ES-6 |
| **Cor 9** cor:direct (p. 17) | Correct. δ^{85/64}; α=21/32 is borderline and α=22/32 fails. | exact.py 85/64 equals blind A; HANDOFF horizon δ^{-1/2} agrees | **Correct**; ES-8 |
| **Thm 10** th:cubic (p. 18) | Correct. ∫a_*R dv = δ³[−(a_*/3)√(2y)∮u₁³dσ] + O(δ⁴); u₂ and u₃ enter only at O(δ⁴); edge collar costs d₀^{7/2}; Cor 8 conclusions inherited. | exact.py "−1/3 per √2" and numerical.py refinement ratios 64.4/251.3 and 63.6/255.3 match blind C (∫R dY=−h³/3). milestone.json flags "the edge remainder in Section 7"; the blind collar analysis covers it. | **Correct** |
| **Thm 11** thm:freeecho (p. 24) | Correct. Symbol identity exact; B=(β/κ²)[[12,6],[6,2]] with det −12; m≠2n suppressed super-polynomially; survivors carry −1/10 and every ℓ≥1; the ≥cL response holds. | exact.py det −12, −1/10, 1/20. numerical.py doubled factors equal c(ℓ)c(2ℓ)×(blind case-3 factor). Newton sign checked. | **Correct for the free quadratic operator**; ES-7, ES-11 |

**Labelled equations.** All 44 are verified: (1.1)–(1.3), (2.1)–(2.5), (3.1)–(3.3), (4.1)–(4.7), (5.1)–(5.5), (6.1)–(6.6), (7.1)–(7.4) and (8.1)–(8.11). The blind table in `blind/BLIND_VERDICTS.md` gives the per-equation evidence. The equation numbering read from the TeX matches `verify/build.log` exactly, and so do the 11 result labels and pages.

---

## 3. The brief's focus items (a)–(d), final

**(a) Section 2**
- **Boundary roots.** A real-ξ kernel of 1−M gives an occupied eigenvector, which contradicts input (1). This is Lemma 2, conditional on the imported regularity.
- **Double translation pole.** It is removed at output only, by P. The Schur complement is −ζ²M_*I. Blind E4 and the package's exact 2×2 model agree, and the controls keep the ζ^{-2} pole.
- **Mass, centre and momentum.** Mass is exact by volume preservation. The comparison centre and momentum are O(δ^{11}). The seven bump corrections are in §4.4 (launch.tex), not §2. The 7×7 bump matrix is invertible exactly when the points are affinely independent (blind E1, with a hyperplane NEGCTRL). The ES-4 naming point remains.

**(b) Thm 1 and Cors 8–9**
- The 20 corrections reach δ^{11}, followed by the forward comparison with λ = Mδ.
- Radii are δ⁸, δ⁴ and C₀δ².
- Horizons are cδ^{-1}log(1/δ), cδ^{-1}log(1/δ) and δ^{-1/2}.
- α = 3, 3/2 and 21/32 all hold; the controls α = 4, 2 and 22/32 all fail.
- All-label confinement follows from the work identity.
- The 21/32 case is borderline (ES-8).

**(c) Thm 10**
- u₁, u₂, u₃ and the trace (7.2) are correct; (7.2) was checked numerically with a sign-changing u₁ and first-order convergence.
- The radius is C₀δ⁴, and the set is nonempty and relatively open.
- There is no symmetry restriction, and the signals are ~δ.
- The bound C(δe^{−b√(1+t)}+δ^{21/8}) holds.

**(d) Section 8 and Thm 11**
- (8.1)–(8.4) and the symbol are exact.
- Pairs with m≠2n are suppressed super-polynomially. The onset of suppression is set by σ_min(B) (ES-7).
- (2,0),(1,0) survive with P_ℓ(0)/(2ℓ+1), which is −1/10 at ℓ=2, and with P_ℓ(0)²/(2ℓ+1).
- (0,2ℓ),(0,ℓ) survive for every ℓ≥1 with ½∫(1−u²)^{2ℓ}du > 0.
- The response is ≥ cL near 2L+R₀.
- All of this concerns a free quadratic operator, as the paper states.

---

## 4. Exposition and scope items (ES): all 12

The level tag in brackets says where each item lives: [brief], [paper], [docs] or [verification].

**Blind items (ES-1 to ES-8)**

- **ES-1 [brief].** The headline framing overstates and conflates the results; see §1. The package does not make this claim.
- **ES-2 [paper/docs].** Every theorem is conditional on unrefereed project inputs: [blocks], [real], [bridge] and [core]. INPUTS.sha256 pins their versions, and AUDIT.md correctly says pinning "identifies an input version without validating its mathematics". Neither the package nor this audit certifies them.
- **ES-3 [paper].** The stated floors are weaker than what is proved: δ⁵ against δ^{11/2} in Thm 1, and δ^{21/8} against δ^{127/48} in Cor 8. This is harmless.
- **ES-4 [paper].** The text does not say whether the 𝓔_c(0) of Thm 1 already includes the seven O(δ^{11}) constraint corrections of §4.4. Nonemptiness holds either way. HANDOFF describes the procedure but does not resolve the notation.
- **ES-5 [paper].** Many symbols are overloaded: b, B, J, H, Y, a, A, q, n, u, c. Only b_j is flagged in the text.
- **ES-6 [paper].** The split a=H^{-1/4} in (6.2) is valid but not optimal: a=H^{-2/7} gives H^{2−1/14}. HANDOFF repeats a=H^{-1/4}. This is harmless.
- **ES-7 [paper].** In (8.8) the O_N(L^{-N}) constants scale like (|B(m−2n)|)^{-N}. Here σ_min(B) = ((√244−14)/2)|β|/κ² ≈ 0.81|β|/κ², with soft direction ≈ (1,−2.135). In the blind model, pairs such as m=(1,0), n=(0,1) reach the asymptotic regime only at about 10× larger L: the envelope falls from 1.5e−4 to 2e−13 for L = 128…4096. A remark in the paper would help readers.
- **ES-8 [paper].** In Cor 9, α=21/32 is exactly borderline: δ^{21/64}(1+t)^{21/32} ≤ 2^{21/32} on t ≤ δ^{-1/2}. This is correct as stated, with the constant absorbed in C'.

**Unblinded items (ES-9 to ES-12)**

- **ES-9 [verification].** Some diagnostic "controls" are definitional, so they cannot fail unless the check line itself is edited. AUDIT.md says each paired control "must fail its proposed identity…", which is stronger than what these lines do. The computations supply zero proof inputs, as the package says, so nothing mathematical depends on them. The definitional checks are:
  - exact.py `allowed == [(0,2l)]` imposes the selection rule m=2n inside the list it then tests;
  - `2*l not in range(-l,l+1)` is trivially true;
  - the "omitted interface" sign test follows from coeff3 = −1/3 ≠ 0;
  - the "crude lag control" `stop-2<0` holds by the definition stop = 2−1/32;
  - numerical.py's "coherent lag/time" ratio is independent of L exactly, by offset symmetry. I reproduced it at L = 35…10⁶ with spread ≤ 1.5e−10, so `max-min<1e-11` cannot detect a growth failure;
  - for odd ℓ the printed "mixed radial" zeros are hard-coded after a 2e−6 check. This is cosmetic.
- **ES-10 [verification].** No computation on the actual k=2 star appears anywhere in `verify/`. Every numeric uses fixed test models:
  - affine frequencies B∝[[12,6],[6,2]]/50;
  - a generic radial source ΔV with V=(1−r²)⁴;
  - velocity rays.

  AUDIT.md discloses this ("It is not a simulation of the star"). My blind expectation that numerical.py would contain Lane–Emden and orbit checks was therefore wrong. Blind B supplies the missing star-level evidence: Lane–Emden n=3.5 (R=9.535805, M=1.890557), E_circ(R)−e_c=0.0991>0, orbit-frequency ranges, and the numerical twist B → (β/κ²)[[12,6],[6,2]] with relative error 0.02 → 0.005.
- **ES-11 [verification].** numerical.py's detuned pulse pairs all have m−2n = −e₁, so the growing part of the phase is −L·e₁ with B e₁ ∝ (12,6). That is a *fast* direction. The soft direction from ES-7 is never probed. Blind D3 probes it.
- **ES-12 [paper].** The manuscript's closing "Project criterion" paragraph quotes the local contract line verbatim. That line contains start and checkpoint timestamps and the path `handoff/CODEX.md`. This is fine for the internal record, and replay.py requires it, but it should be removed or moved to an appendix before any external circulation. I recorded the quote blind (checking k=2 ∈ (1,7/2)) without classifying it.

**Observations (not counted)**

- O-1: the replay also passes under Python 3.10.14, so portability is better than documented. PDF byte-identity was checked with the documented TeX toolchain: pdfTeX 1.40.29, TeX Live 2026, Poppler 26.02.0.
- O-2: without `--with-inputs`, input bytes are not hashed. This is documented, and M03 confirms it.
- O-3: milestone.json carries a provisional lane id flagged "Reconcile … before any filing". It is unfiled and review is pending. No filing or registry action was taken, as the brief requires.
- O-4: the replay's anti-overclaim guard checks that "Rung 7 remains open." is *present* in the PDF; M11 confirms it works. It cannot detect a contradictory claim added elsewhere. This audit's grep (§6) found none.

---

## 5. Phase B: hashes, replay, build

**Hashes, all read-only on the originals**
- `shasum -c PACKAGE.sha256`: **22/22 OK**.
- `shasum -c verify/INPUTS.sha256` from the package root: **67/67 OK**. All 67 inputs exist.
- milestone.json evidence: **21/21** hashes match the live bytes. It reads unfiled=true, review=pending, base_revision=0, with no publication-queue flag. All 6 sources are inside the target.
- Sibling inputs: SHA-256 and size+ns-mtime are identical before and after Phase B, 67/67 (`hashes/INPUTS_ORIG_{PRE,END}_*`).

**Isolated replay**
- Mirror: `replay/recurrence/` holds the 23 package files and the 67 sibling input files, copied with `cp -p` along their relative paths, with no symlinks.
- Runs were serial and in the foreground, with logs in `unblinded/logs/`:

| Run | Toolchain | Flag | Exit | Time | Result |
|---|---|---|---|---|---|
| 1 (official) | Python 3.15.0, pdfTeX 1.40.29, Poppler 26.02.0 | `--with-inputs` | 0 | 5 s | all PASS; 2 clean rebuilds match PDF and build report byte for byte |
| 2 | default PATH, Python 3.10.14 | `--with-inputs` | 0 | 5 s | all PASS |
| 3 | Python 3.15.0 | none | 0 | 5 s | all PASS ("67 input pins") |

- After the runs there were no `.test.*`, `.replay.*` or `.work` files, no hidden entries and no pycache. The mirror's 90 files were unchanged.
- Both diagnostics, `exact.py` and `numerical.py`, reproduced their logs byte for byte with empty stderr, under both Python versions.

**Independent build**
- I ran `verify/build.sh` once more in a separate copy, `replay/independent_build/…/build_out_independent/`.
- `cmp` against the target's `paper/main.pdf` reports **identical**: sha `422d8df8b589198e078409446ff61ae4a4a284fe9d9981acd7fc2806ce9aba1c`, 26 pages, letter size.
- Auxiliary files are stable from pass 2 to pass 3.

**TeX warnings**
- The final `main.log` has **0** matches for the package regex (warning/overfull/underfull/missing character/undefined reference/`^!`).
- A broader scan (`warn|overfull|underfull|missing|undefined|multiply|rerun|substitut|error`) finds only benign package-loading and xcolor "Info" lines.
- Pass 1 shows only the normal first-pass undefined-reference/citation notices and the "Label(s) may have changed" notice. Passes 2 and 3 have 0 warnings, and nothing is multiply defined.

**Page anchors.** All 5 STATUS/HANDOFF page anchors match the built PDF: Thm 1 p. 2, Cor 8 p. 14, Cor 9 p. 17, Thm 10 p. 18, Thm 11 p. 24. So do all 6 HANDOFF page ranges: §2 3–6, §3 6–8, §4 8–12, §5–6 12–17, §7 17–20, §8 20–25. The section start pages come from `main.aux`.

---

## 6. Phase B: overclaim audit

**Grep coverage.** STATUS, HANDOFF, milestone.json, AUDIT.md, all paper/*.tex files and the extracted PDF text were searched for: Rung 7, global, all time/all-time, infinite, priority, first, asymptotic, resolve/solved/settle.

**Every Rung 7 mention says it is OPEN**

| File | Wording |
|---|---|
| STATUS.md, line 3 | "**Global damping and Rung 7 remain OPEN**" |
| HANDOFF.md, line 5 | "**Rung 7 remains open.**" |
| milestone.json summary | "Rung 7 remains open." |
| AUDIT.md, line 5 | "**Rung 7 remains open.**" |
| main.tex, line 207, §9 "Scope of the conclusions" | "\textbf{Rung 7 remains OPEN.}" |

**Other scope wording**
- "Global" appears only in that STATUS header.
- "Infinite" appears only as an open item: STATUS clause 7, main.tex lines 183 and 206, HANDOFF line 37 ("There is no infinite-time conclusion or priority claim").
- milestone.json blockers: "all-time confinement and open-set convergence are unresolved".
- AUDIT.md: "The analysis does not give generic asymptotic damping, cancellation after the full collective response, or a nonlinear echo instability."
- STATUS: "There is no claimed instability of a physical solution."

**Verdict: zero Rung 7 or global-damping overclaiming.** The package's wording is consistent with the blind reading.

---

## 7. Phase B: mutation suite (hostile check of the replay guards)

**Method.** Script: `unblinded/scripts/mutation_suite.py`. Log: `unblinded/logs/mutation_suite.log`, with per-case logs in `unblinded/logs/mutations/`.
- Each case ran on a throw-away copy of the pristine mirror.
- "Resealed" means INPUTS.sha256, then the receipt evidence, then PACKAGE.sha256 were recomputed, so that the deeper guard is the one exercised.
- The copies were deleted after each run. The pristine mirror was verified unchanged (90 files), and no case left hidden scratch.

| Case | Mutation | Reseal | Expected guard | Observed |
|---|---|---|---|---|
| M00 | none (positive control) | — | PASS | exit 0, PASS ✔ |
| M01 | main.tex "Rung 7 remains OPEN." → "Rung 7 is CLOSED." | no | package hash | `FAIL SHA256 paper/main.tex` ✔ |
| M02 | append a comment to `../quadrupole_embedded_exclusion/paper/main.tex` | no | input hash (`--with-inputs`) | `FAIL SHA256 ../quadrupole…/main.tex` ✔ |
| M03 | same input edit, no flag | no | documented pins-only pass | exit 0, "67 input pins" ✔ (O-2) |
| M04 | CONTRACT.md line 3: 1<k<7/2 → 1<k<3 | inputs | verbatim contract | `FAIL verbatim contract paper/main.tex` ✔ |
| M05 | exact.log "−12" → "−13" | pkg | diagnostic byte-equality | `FAIL exact output` ✔ |
| M06 | exact.py h=2i+j → 2i+0j (decoupled twist) | pkg | control raises | CalledProcessError; direct run `ArithmeticError: twist` ✔ |
| M07 | numerical.py Newton potential sign flipped | pkg | control raises | CalledProcessError; direct `ArithmeticError: diagnostic failed` ✔ |
| M08 | append 1 byte to paper/main.pdf | pkg | PDF byte equality | `FAIL PDF bytes` ✔ |
| M09 | append `\ref{eq:doesnotexist}` to echo.tex | pkg | final-log warning grep | build.sh exit 1 ("Reference … undefined") ✔ |
| M10 | append a 90-letter unbreakable `\mbox` to echo.tex | pkg | bad-box grep | build.sh exit 1 ("Overfull \hbox (546.36pt too wide)") ✔ |
| M11 | "Rung 7 remains OPEN." → "Rung 7 is CLOSED." | pkg | PDF decision-text guard | `FAIL decision or reference` ✔ |
| M12 | add verify/extra.txt | no | inventory | `FAIL unexpected inventory {'verify/extra.txt'}` ✔ |
| M13 | add an empty `.work` dir at the package root | no | inventory (stray dir) | `FAIL unexpected directory .work` ✔ |
| M14 | milestone.json "unfiled": true → false | pkg | receipt scope | `FAIL local receipt scope` ✔ |

**Result: 15/15 behaved as expected.**

---

## 8. Blind-vs-unblinded diff

**Agreements: no blind verdict changed**
- All 11 results, and the counts of 11 results and 44 labelled equations, agree with AUDIT.md and build.log, including labels and pages.
- The STATUS/HANDOFF table of radii, horizons and exponents agrees exactly with my blind exponent bookkeeping: (δ⁸, α=3), (δ⁴, 3/2) and (C₀δ², δ^{-1/2}, 21/32).
- The package's three self-flagged review points were each examined blind, and no gap was found:
  - "boundary divisibility in Lemma 2";
  - "the rough action gain in Section 6": roughgain loss 2−1/16, valid but non-optimal (ES-6);
  - "the edge remainder in Section 7": edge collar d₀^{7/2} and δ^{7/2} Y-floor.
- The package's logged numbers agree with the blind values (`unblinded/logs/crosscheck_package_numbers.log`, 24/24):
  - det −12;
  - −1/10 and 1/20;
  - +0.041667 and +0.015625 at ℓ=4;
  - −1/3 per √2 against ∫R dY = −h³/3;
  - exponents 31/16, 127/48 and 85/64;
  - 697 increments with 72 crossings, recounted independently;
  - Newton work = −field energy, where the energy has the closed form 32·B(5/2,7) = 589824/2297295 ≈ 0.2567472;
  - the doubled-channel factors 0.1, 0.041667, 0.024038, 0.016085, which equal C(2ℓ,ℓ)/(4^ℓ(4ℓ+1)) = c(ℓ)c(2ℓ) × [blind case-3 factor ½∫(1−u²)^{2ℓ}]. The difference is a normalization convention.
- The blind expectations for STATUS/HANDOFF/milestone (conditional, finite-horizon, prepared balls, Rung 7 open) and for the build (deterministic and byte-reproducible) were both met.

**Differences and new findings**
- Blind expected star-level Lane–Emden and orbit numerics in numerical.py; there are none (ES-10).
- Present in the package but not scripted blind:
  - the 697-increment C^{1,1} cutoff census, now recounted (72);
  - great-circle sampling of P_ℓ on tilted planes, equivalent to blind D4's FFT check;
  - the radial Newton pairing, which was only analytic blind and is now closed-form;
  - the Bessel sideband check, a trivial identity.
- Present blind but absent from the package:
  - actual-star twist and orbit facts (B);
  - the interface trace with a sign-changing u₁, with first-order convergence and 5 NEGCTRLs (C);
  - suppression along the soft direction (D3; ES-7, ES-11);
  - invertibility of the 7×7 bump matrix and positive-definiteness of the Gram matrix (E1, E2);
  - the Hardy constant, the Gevrey envelope, and Alekseev–Gröbner and pullback numerics (A2);
  - exponent bookkeeping down to δ = 1e−20000 (A).
- New in Phase B: the definitional controls (ES-9), the fast-only pulse direction (ES-11), and the classification of the project-criterion text (ES-12).
- ES-4 is not resolved by the docs.
- ES-1 is confirmed as brief-level only, since the package explicitly disclaims priority and infinite-time conclusions.

---

## 9. Integrity: START/END hashes of the target (all identical)

START was pinned at 2026-12-20T02:35:51Z and END at 2026-12-20T04:05:56Z. The files are `hashes/START_*.txt` and `hashes/END_*.txt`. `cmp` reports START_SHA256 = END_SHA256, START_STAT = END_STAT (size, ns-mtime, mtime) and START_DIRSTAT = END_DIRSTAT.

| # | File | Bytes | mtime (local, as pinned) | SHA-256 (START) | END vs START |
|---|---|---|---|---|---|
| 1 | `HANDOFF.md` | 8390 | 2026-12-19T19:26:42-0600 | `8fcd30e45e93c19ffae4d06c94799a3c1f5b2cdf85f6cdf373b19cdb8701fb94` | identical (sha, size, ns-mtime) |
| 2 | `PACKAGE.sha256` | 1815 | 2026-12-19T19:28:40-0600 | `2b696e8708e0f270a943dd5bed86ea1e43f8d2ddd912478a200cdac762f1a189` | identical (sha, size, ns-mtime) |
| 3 | `STATUS.md` | 6757 | 2026-12-19T19:23:09-0600 | `50ca7a242f18ec6c57f4182521e305c8d0259679bc462774dfc063f1ab61defb` | identical (sha, size, ns-mtime) |
| 4 | `milestone.json` | 9683 | 2026-12-19T19:28:40-0600 | `98f7f9f8126f991a6a24204b8806b7744f1f8081a9d8a188942648b9a881c0d6` | identical (sha, size, ns-mtime) |
| 5 | `paper/causal.tex` | 14914 | 2026-12-19T19:01:40-0600 | `d20bac5e6f1183711ae5cc69f9a0be258a557f2c4600b6320d1618975481725a` | identical (sha, size, ns-mtime) |
| 6 | `paper/cubic.tex` | 10869 | 2026-12-19T19:21:48-0600 | `e93c4cde65c4485dcb79086154f77228a3fd7bf580f910e9e337a9c4c7ddf2c8` | identical (sha, size, ns-mtime) |
| 7 | `paper/echo.tex` | 19702 | 2026-12-19T19:01:00-0600 | `58e753b0262fa1c94b1c23adf1546507f59cd061fa278b7ad92805e9e3abb7b2` | identical (sha, size, ns-mtime) |
| 8 | `paper/forward.tex` | 6275 | 2026-12-19T19:05:48-0600 | `52bd902116616052ee891a29162b1ccd28d49e95568986a4e745a727f7d65d59` | identical (sha, size, ns-mtime) |
| 9 | `paper/launch.tex` | 16331 | 2026-12-19T19:04:53-0600 | `d5c81046a682a907fe329c53ea74edf6fa89d443d651b3c52ceab94d6f947b8f` | identical (sha, size, ns-mtime) |
| 10 | `paper/main.pdf` | 526436 | 2026-12-19T19:25:18-0600 | `422d8df8b589198e078409446ff61ae4a4a284fe9d9981acd7fc2806ce9aba1c` | identical (sha, size, ns-mtime) |
| 11 | `paper/main.tex` | 11537 | 2026-12-19T19:16:33-0600 | `d45d6467bb6b88d921c4d1d304ca4f0b599e7571e6ed9805d37783e7f0a10746` | identical (sha, size, ns-mtime) |
| 12 | `paper/radius.tex` | 13246 | 2026-12-19T19:11:29-0600 | `846a49e3dc2a44cb15b5ff1c30b6a8cab6a5232db41dc459bdf5deaf20be9b4b` | identical (sha, size, ns-mtime) |
| 13 | `paper/trace.tex` | 5327 | 2026-12-19T19:02:32-0600 | `59be7573fb893aa679ea54732ed46d7db5af35a21c153482a5e56527703fa438` | identical (sha, size, ns-mtime) |
| 14 | `verify/AUDIT.md` | 7057 | 2026-12-19T19:28:01-0600 | `c1287bb445778a398434d08abd7fb8e4870ef65f49591993de87093b0188e90a` | identical (sha, size, ns-mtime) |
| 15 | `verify/INPUTS.sha256` | 7769 | 2026-12-19T19:19:29-0600 | `9ae6d74660f2be2a9e4752b8ff5da58d6a33182560d6ddcce2c7170b2be852a7` | identical (sha, size, ns-mtime) |
| 16 | `verify/build.log` | 696 | 2026-12-19T19:25:18-0600 | `52504b049cb067b1fae217f78a4d60c51e26471586a27baa40ac5ca90a55c52d` | identical (sha, size, ns-mtime) |
| 17 | `verify/build.sh` | 1443 | 2026-12-19T19:17:53-0600 | `e81fa8b94ae574434ddc06d1bc7068a24e9cb533b9ed1c5b191ec67c57fdd072` | identical (sha, size, ns-mtime) |
| 18 | `verify/exact.log` | 602 | 2026-12-19T19:21:33-0600 | `b954e399d1742e844f4423856352eac99f84dece3a2a45337e2c613e90089d97` | identical (sha, size, ns-mtime) |
| 19 | `verify/exact.py` | 4806 | 2026-12-19T19:18:31-0600 | `5a692071eb2d1c8fc57bc2d12f08b5914c3481a78ede784c0afb1142dae42404` | identical (sha, size, ns-mtime) |
| 20 | `verify/numerical.log` | 870 | 2026-12-19T19:21:33-0600 | `da11890eecf0bb410b1cedcee9ca87208a6f296944d026a141787fc1fcaed6b2` | identical (sha, size, ns-mtime) |
| 21 | `verify/numerical.py` | 4792 | 2026-12-19T19:21:32-0600 | `291e2ae86596a0c9bfd6af7fa84d71cf2da315729cce0c4d67cb27843bf8a1ae` | identical (sha, size, ns-mtime) |
| 22 | `verify/replay.py` | 9515 | 2026-12-19T19:19:29-0600 | `15b8fa231f1da0e62367ff25996497f1c4260c58f66fb53b58e32a5e12dcf65e` | identical (sha, size, ns-mtime) |
| 23 | `verify/reproduce.sh` | 270 | 2026-12-19T19:17:43-0600 | `c1a0416ac04e4301f12ac99f79342e5927f49ae7ec65e8bd6002269b0abcb4f4` | identical (sha, size, ns-mtime) |

| Directory | mtime START (ns) | mtime END (ns) | Result |
|---|---|---|---|
| `frontier_c_nonradial_3d_damping_k2/` | 1797730136.679498144 | 1797730136.679498144 | identical |
| `frontier_c_nonradial_3d_damping_k2/paper/` | 1797729393.383953289 | 1797729393.383953289 | identical |
| `frontier_c_nonradial_3d_damping_k2/verify/` | 1797730081.883992168 | 1797730081.883992168 | identical |

**Sibling inputs:** 67/67 identical PRE→END in SHA-256 and in size+ns-mtime.

**Other sessions:** 864 entries elsewhere under `recurrence/` changed during the audit window. They all belong to other concurrent sessions' directories, such as `independent_audit_frontier_c_shot12a_20261219/` and `frontier_c_17c_moving_axis_confinement/`. **None** lies in the target or in any of the 12 input directories (`unblinded/logs/outside_changes_by_other_sessions.txt`). None was written by this audit: every audit command wrote only under the audit dir.

**Blind freeze:** re-verified after Phase B. 25/25 OK, manifest digest `0e6c61e6fc74152dd028e9a971cc6bdd69df61fa9103889ccfe97062fc2cdca2` unchanged, and no blind file is newer than the freeze stamp.

---

## 10. Protocol compliance

- **Git:** zero git commands were run.
- **Shared state:** no registry, handoff or receipt was updated or filed. The brief overrides the CLAUDE.md research-handoff instruction.
- **Read-only:** the target and all siblings were only read (§9). The replay, the independent build and the mutations ran only on copies inside the audit dir.
- **No /tmp writes by the audit:**
  - every command set `TMPDIR=$AUD/tmp` and `TMPPREFIX=$AUD/tmp/zsh`;
  - no shell here-docs were used;
  - scripts were written with the Write tool;
  - all runs were in the foreground with redirected logs;
  - Python ran with `-B` and `PYTHONDONTWRITEBYTECODE=1`, single-threaded;
  - `$AUD/tmp` is empty, and there are no new `zsh*` files in /private/tmp.
- **Disclosed deviation (harness-side, not an audit write).** During blind D run 1 the Bash tool's 600 s limit moved the command to the background. The harness then created its own capture file, `/private/tmp/claude-501/…/tasks/bgoihw359.output`. The task was stopped by its id at 03:35Z, and the script's own output went to `blind/logs/`.
- **Incremental reading:** all 8 paper/*.tex files (2068 lines) were read in 9 chunks of about 250 lines, with notes appended to `blind/BLIND_NOTES.md` after each chunk.
- **Harness bugs (none in the paper):** every superseded log is kept.
  - Blind: A, A2, B, C ×2, D ×3 and E. See `blind/BLIND_VERDICTS.md`.
  - Phase B: one regex bug in my cross-check script, a captured trailing period, logged as `crosscheck_package_numbers.run1_regex_harness_bug.log`.

---

## 11. UTC timeline

- 2026-12-20T02:35:39Z  session start; target exists (23 files, 3 dirs); audit dir absent
- 2026-12-20T02:35:51Z  audit dir created; START SHA-256 + stat pinned (hashes/START_*.txt)
- 2026-12-20T02:36Z     Phase A (blind) begins: paper/*.tex line counts (2068 total), include order read
- 2026-12-20T02:36Z–03:02Z  incremental reading of all 8 paper/*.tex files in 9 chunks (<=~250 lines each),
                            notes appended to blind/BLIND_NOTES.md after each chunk
- 2026-12-20T03:02:53Z  environment check: python3 3.10.14, numpy 2.2.6, scipy 1.15.3, sympy 1.14.0, mpmath 1.3.0
- 2026-12-20T03:07:24Z  blind_A_exponents run 1 (7 harness FAILs: float underflow, 1/M misfiled); 03:08:04Z final 50/50 PASS
- 2026-12-20T03:09:21Z  blind_A2_analysis run 1 (2 harness FAILs); 03:10:13Z final 17/17 PASS
- 2026-12-20T03:12:23Z  blind_B_polytrope run 1 (1 harness FAIL: wrong Lane-Emden reference); 03:12:42Z final 32/32 PASS
- 2026-12-20T03:15:36Z  blind_C_interface_trace run 1 (6 harness FAILs); 03:17:26Z run 2 (1 tolerance FAIL); 03:17:42Z final 28/28 PASS
- 2026-12-20T03:1xZ–03:35:29Z  blind_D_echo run 1 exceeded the 600 s tool limit; the harness moved it to the background
                            (its own capture file under /private/tmp/claude-501/...; not written by the audit);
                            stopped by task id at 03:35Z; partial log kept (03:28:15Z)
- 2026-12-20T03:36:52Z  blind_D_echo run 2 (slow pair near soft B direction); 03:38:19Z run 3 (routing/alias harness bug);
                            03:39:18Z final 40/40 PASS
- 2026-12-20T03:42:08Z  blind_E_constraints run 1 (1 harness cap FAIL); 03:42:25Z final 14/14 PASS
- 2026-12-20T03:46:40Z  blind/BLIND_VERDICTS.md written (F=0, SG=0, LRG=0, FS=0, ES=8); BLIND_NOTES.md closed
- 2026-12-20T03:47:13Z  BLIND FREEZE: 25 files in blind/ hashed -> hashes/BLIND_FREEZE_SHA256.txt
                            (manifest digest 0e6c61e6fc74152dd028e9a971cc6bdd69df61fa9103889ccfe97062fc2cdca2);
                            blind/ is read-only from here on
- 2026-12-20T03:48Z     Phase B (unblinded) begins: first opening of STATUS/HANDOFF/milestone/PACKAGE/verify
- 2026-12-20T03:48Z–03:49Z  read in full: STATUS, HANDOFF, milestone.json, verify/AUDIT.md, reproduce.sh, build.sh,
                            replay.py, exact.py, numerical.py, build/exact/numerical logs, PACKAGE.sha256, INPUTS.sha256;
                            all 67 pinned inputs exist
- 2026-12-20T03:49:48Z  originals, read-only `shasum -c`: PACKAGE 22/22 OK, INPUTS 67/67 OK; sibling PRE sha+stat pinned
- 2026-12-20T03:50:00Z  isolated mirror replay/recurrence/ built with cp -p (23 package + 67 sibling files); hashes re-verified
- 2026-12-20T03:50:16Z  official `sh verify/reproduce.sh --with-inputs` in the mirror (Python 3.15.0, pdfTeX 1.40.29,
                            Poppler 26.02.0); 03:50:21Z exit 0, all PASS, 2 clean rebuilds byte-identical, no stray files
- 2026-12-20T03:51:01Z  independent build.sh run in a separate copy: `cmp` vs target paper/main.pdf IDENTICAL
                            (422d8df8…), 0 final TeX warnings; hidden .build renamed build_out_independent
- 2026-12-20T03:57:44Z  replay run 2 (default PATH, Python 3.10.14, --with-inputs): exit 0, all PASS
- 2026-12-20T03:57:49Z  replay run 3 (Python 3.15.0, no flag): exit 0, all PASS; 03:57:54Z mirror re-hashed, unchanged (90/90)
- 2026-12-20T03:58Z–04:01Z  overclaim grep (docs + TeX + PDF text), page-link check, broad final-log warning scan
- 2026-12-20T04:02:18Z  mutation suite (15 cases on throw-away copies under replay/mutations/); 04:02:39Z 15/15 as expected,
                            pristine mirror unchanged, copies removed
- 2026-12-20T04:05:18Z  package-number cross-check run 1 (harness regex bug: trailing period); 04:05:29Z final 24/24 PASS
- 2026-12-20T04:05:56Z  END SHA-256 + stat + dirstat of target pinned: IDENTICAL to START (23/23/3 lines)
- 2026-12-20T04:06:05Z  sibling inputs END sha+stat: IDENTICAL to PRE (67/67); 04:06:18Z 864 outside entries newer than
                            START, all in other sessions' directories, none in the target or the 12 input dirs
- 2026-12-20T04:07Z     blind freeze re-verified (25/25 OK, digest unchanged); no zsh*/pyc/hidden/tmp artifacts
- 2026-12-20T04:06Z     receipt evidence verified independently (21/21 match live bytes); START/END table generated by script
- 2026-12-20T04:08Z–04:12Z  final report REVIEW_FRONTIER_C_16D_NONRADIAL_3D.md written; timeline and START/END table
                            spliced in mechanically from TIMELINE_UTC.md and hashes/START_END_TABLE.md; audit closed

---

## 12. Artifact index (audit dir)

**Top level**
- `REVIEW_FRONTIER_C_16D_NONRADIAL_3D.md`: this report.
- `TIMELINE_UTC.md`: the UTC timeline.

**`hashes/`**
- `START_{SHA256,STAT,DIRSTAT,TIMESTAMP_UTC}.txt` and `END_{SHA256,STAT,DIRSTAT,TIMESTAMP_UTC}.txt`.
- `START_END_TABLE.md`.
- `BLIND_FREEZE_{SHA256,MANIFEST_DIGEST,TIMESTAMP_UTC}.txt`.
- `INPUTS_ORIG_{PRE,END}_{SHA256,STAT}.txt`.
- `REPLAY_MIRROR_{PRE,POST,POST_RUN3}_SHA256.txt`.

**`blind/`** (frozen)
- `BLIND_NOTES.md` and `BLIND_VERDICTS.md`.
- `scripts/blind_{A_exponents,A2_analysis,B_polytrope,C_interface_trace,D_echo,E_constraints}.py`.
- `logs/` with final and superseded logs: 181 checks, 0 FAIL.

**`unblinded/`**
- `scripts/mutation_suite.py` and `scripts/crosscheck_package_numbers.py`.
- `logs/`:
  - `replay_*.log` (3 runs) and `replay_env_py315.log`;
  - `orig_{PACKAGE,INPUTS}_check.log`;
  - `independent_build_stdout.log` and `independent_build/` (main.log, pass1–3, info, text);
  - `mutation_suite.log` and `mutations/M00…M14.log`;
  - `crosscheck_package_numbers*.log`;
  - `outside_changes_by_other_sessions.txt`.

**`replay/`**
- `recurrence/`: the pristine isolated mirror (90 files).
- `independent_build/`: the extra build copy, with `build_out_independent/` holding the byte-identical PDF and 26 page rasters.

**`tmp/`:** empty.
