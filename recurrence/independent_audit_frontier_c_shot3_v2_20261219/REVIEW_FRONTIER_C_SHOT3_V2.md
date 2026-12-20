# Independent blind hostile re-audit · Frontier C · Shot 3 v2

**Target:** `recurrence/frontier_c_outgoing_and_fgr_v2/` ("Outgoing orbits and the second harmonic", v2, 23 pp.)
**Predecessor:** `recurrence/frontier_c_outgoing_and_fgr/` (v1, 21 pp.), audited in
`../independent_audit_frontier_c_shot3_20261218/REVIEW_FRONTIER_C_SHOT3.md` (0 F, 0 SG, 1 LRG, 0 FS, 7 ES)
**Audit window:** 2026-12-19 17:58:25Z – 18:39:28Z (UTC)
**Auditor:** Claude Opus 5.5 (Claude Code), single session. No git commands, no registry or handoff edits, no
writes outside this directory. Target and siblings were read-only throughout, verified by START = END pins (§8).

---

## 1. Verdict

**The v2 repair is sound and complete.** v1's single LRG (L-1, trace class of the singular principal-value
operator) is closed by a full proof in §8.1. All seven v1 ES items are closed. The repair introduces **no new defect
and no regression.** Every one of the 51 equations and 12 results keeps its v1 label, number and hyperref anchor, and
the claims of all 12 statements are textually unchanged. Thm 4 and Thm 11 are unregressed. Package replay is
byte-identical: the PDF matches via `cmp`, the final TeX log has 0 warnings, and 18/18 adversarial mutations are
rejected. Rung 7 is nowhere overclaimed.

| Finding class | F | SG | LRG | FS | ES | OBS |
|---|:-:|:-:|:-:|:-:|:-:|:-:|
| **New findings in v2** | **0** | **0** | **0** | **0** | **0** | 7 |
| v1 findings still open | 0 | 0 | 0 (L-1 closed) | 0 | 0 (ES-1…ES-7 closed) | — |

Rubric, as in the v1 review: F = stated result false or proof unrepairable; SG = needs a new argument or stronger
hypothesis; LRG = repairable by standard tools without changing a statement; FS = wrong constant, sign or index with
no effect on a result; ES = editorial or scope slip; OBS = observation, not a defect.

## 2. Verdicts on the v1 items

| v1 item | Verdict | Basis (blind = Phase A, frozen before unblinding; B = Phase B) |
|---|---|---|
| **L-1** (LRG): trace class of the singular part of K_pv only sketched | **CLOSED** | v2 §8.1 (l.1321–1414, pp. 17–18) now proves every missing step: (i) HS lift ‖𝒥‖²_HS ≤ ∫w/r < ∞ and the bounded regular multiplier (λ<2Σ); (ii) the singular form as pv∫(H₁(x′)u,v)dx′/x′ with H = dψ⊗ψ, where the factor λ+x′ sits inside d; (iii) **measurability**: Borel occupied set, smooth-test ONB, strong trace-norm measurability via ‖p⊗q‖_tr = ‖p‖‖q‖; (iv) **uniform-in-a trace-norm Hölder bound** ‖H−H̃‖_tr ≤ C′\|h′\|^σ through the excess-weight split, with d_* ≤ Cm cancelling the 1/√m loss of (8.4), including slices that end inside the strip; (v) **Bochner** ‖∫·‖_tr ≤ ∫‖·‖_tr, symmetric cancellation of H₁(0)/x′, and ‖∫_{−ε}^{ε}‖_tr ≤ 2C′R²ε^σ/σ. Each step was hand-verified (blind notes §2.5). b07 checks it numerically on real Lane–Emden stars (k = 1.5, 1.3): C′ is finite uniformly over all slices; local exponents are exactly k−1 at surface endpoints and 2 at diagonal endpoints; ‖S_ε‖_tr ≤ Bochner sum ≤ bound at three ε; and the controls fail as they should (σ+¼ blows up, the unsubtracted truncation grows like log 1/ε, dropping the excess-weight term breaks the identity). |
| **ES-1** conditionality not in statements and abstract | **CLOSED** | The abstract carries two "Assuming …" clauses (outgoing branch and past wave map of §1.1; regular radial gap mode of §7). Hypothesis sentences were added to Thms 1–3, 5, 7, 11, Props 8 and 10, Lemma 9 and Cor 12. Thm 4 is scoped to "the equilibrium in (1.1) with the properties of Section 1.1. No outgoing history is needed." That scope is accurate: the proof uses only §1.1 bullets 1–2. Prop 6 correctly stays unconditional. |
| **ES-2** E′ quantifier in Thm 3 | **CLOSED** | "fix E₀<E′<0" now precedes (3.6). |
| **ES-3** symbol overloading | **CLOSED** | Notation paragraphs in §1, §6 and §7, plus local flags in §8.1, cover every reuse the v1 review listed. The residue is OBS-V2-1 and OBS-V2-2. |
| **ES-4** ambiguous "−b<0" | **CLOSED** | Now "half of (4.1), so the change is −ba²+o(a²)". Checked by Taylor's theorem and by b06: energy change/a² = half of (4.1) to 3.5e−4, and the "full" reading is off by exactly 2. The new continuity paragraph (shift annulus disjoint from the patch, so b₁σ² holds exactly; endpoint values b₁σ² and (b₁−bL²)σ²+o(σ²); σ chosen before ℓ) is correct. b06 also shows that reversing the order of choices can fail. |
| **ES-5** "sufficiently late member" (Thm 5) | **CLOSED** | Now "for every member beyond some sequence index", and the proof says "every sufficiently large index". No "late member" phrasing remains. |
| **ES-6** implicit one-line steps (Thm 1) | **CLOSED** | (a) ‖G_t−G‖² ≤ 2 sup\|G′\|(D_G−L_G) ≤ C_d D_G, from (2.6) and L_G ≥ 0. Verified by b05; the constant 2 is sharp. (b) m_*/r³ ≥ c_* gives Q ≥ c_*/4 and T ≤ 2π/√c_* via −A″ = ½(4πρ+m/r³) ≥ c_*/2. Verified on 5 cores by b04: min Q/c_* = 0.250000, max T√c_*/2π = 1.000000, so the bound is sharp at a flat edge. |
| **ES-7** tautological diagnostic "controls" (package) | **CLOSED** (B) | All four named tautologies are gone. The atom control, edge suppression and non-flat control were deleted. `t>r0` became a genuine input mutation of the parabolic-time identity (unit-speed time r₀−1 must fail it). AUDIT.md no longer lists "flat-edge loss" among diagnostic tests and says the flat-edge and atom results "rely entirely on their proofs". The new `singular_slice` fixture was verified by hand: Boole weights (7,32,12,32,7)/90 are exact to degree 5; x²-interpolation weights to 0 are (3/2, −3/5, 1/10); the paired integrands 2−2x², 4−4x², 2x²−2x⁴ give 4/3, 8/3, 4/15. Its two negative controls are genuine (each freeze zeroes entries). Residual weak checks that predate v2 and are accurately described are OBS-V2-6 and OBS-V2-7. |
| v1 OBS-3, OBS-6 | incorporated, correct | (3.7) is now proved in the stronger form via liminf N ≤ N_* ≤ limsup N for N ≥ 0 (b05). Thm 4's continuity and order-of-choices step is explicit (b06). |

## 3. Phase A — blind (inputs: v2 `main.tex`, v1 `main.tex`, v1 review only)

### 3.1 Unregressed: line-by-line v1→v2 diff
- `blind/diff_v1_v2_main_tex.diff` has 22 hunks, +155/−37 lines. Every hunk is classified and verified in
  `blind/notes_A_hand_verification.md` §1.
- **Equations:** all 47 numbered display environments (41 `equation` + 6 `align` = **51 numbered equations**) are
  **byte-identical** (b03).
- **Labels:** 73/73 v1 labels keep identical printed numbers and hyperref anchors. The only new label is `sec:inputs`,
  on the existing §1.1 (b01).
- **PDF destinations:** the sets are identical. There are 51 equations, split by section as 2/8/7/4/3/5/8/6/8, 12
  results, 10 sections and 2 subsections (`pdfinfo -dests`).
- **Statements:** claims are verbatim. Only hypothesis sentences were added, plus ES-5's rewording.
- **Proofs:** byte-identical for Thm 2, Prop 6, Thm 7, Prop 8, Lemma 9, Prop 10, Thm 11 and Cor 12. Edits are
  confined to Thm 1 (ES-6), Thm 3 (OBS-3), Thm 4 (ES-4, OBS-6) and Thm 5 (ES-5), and all are correct.
- **Thm 4:** the escaping VP solution matches the exact Hamiltonian, mass and all joint (E,L)-level volumes with J.
  The statement and its claims are unchanged, and the new scope line is accurate. **Unregressed.**
- **Thm 11:** the singular-operator 2ω radiation, cancellation and incompatibility law has a byte-identical statement
  and proof, apart from "Assume the gap-mode inputs of Section 7". **Unregressed.**
- **Independent blind rebuild:** plain `pdflatex` ×3 gives 23 pages with 0 warnings and 0 boxes, and is
  **byte-identical to the shipped `paper/main.pdf`** (`7fa87aa2…dc87`). The v1 rebuild equals the v1 PDF
  (`ae2056d8…c471`).

### 3.2 Blind verification scripts
All scripts are fresh, run single-threaded (OMP/OPENBLAS/VECLIB/MKL/NUMEXPR=1) under `python3 -B` with TMPDIR inside
this directory. The clean rerun was `blind/run_all.sh` at 18:28:04–18:28:47Z.

| Script | Target | PASS | NEGCTRL-OK |
|---|---|--:|--:|
| b01_numbering | label→number→anchor maps, both versions | 8 | 1 |
| b03_structure | display bodies byte-identical; per-result statement and proof deltas | 3 | 1 |
| b04_period_bound | ES-6(b) on Lane–Emden k = 1.1, 1.5, 2.5, 3.4 and a trimmed core | 35 | 15 |
| b05_cas_diam | ES-6(a), identity (2.6) and bound; Thm 3 (3.7) refinement | 13 | 3 |
| b06_thm4_half_ivt | ES-4 factor ½; stationarity; endpoint values; order of σ and ℓ | 8 | 3 |
| b07_traceclass | L-1: rank-one algebra, point evaluation, (6.2), (7.8), uniform trace-norm Hölder (surface and diagonal endpoints), pv in trace norm | 23 | 6 |
| **Total** | | **90** | **29** |

There were 0 FAIL, 0 NEGCTRL-FAIL and 0 Python warnings. The harness defects found and fixed during Phase A are listed
in the notes §4. All were my own scripting errors (tolerances, quadrature resolution, toy placement, bracket
consistency, one missing endpoint type); **none was a paper error.**

### 3.3 Blind freeze
`BLIND_VERDICTS.md` was written; at 18:30:29Z the 38 files in `blind/` were hashed into
`hashes/BLIND_FREEZE_SHA256.txt` (manifest sha256 `f25176c9e2c5477a1a410106d925d26b5a021cab961403d7bab3c693e06abb29`)
and `blind/` was made read-only. A recheck at END gives 38/38 OK with the manifest digest unchanged.
**Unblinding (18:30:35Z) came after the freeze.**

## 4. Observations (not defects)

- **OBS-V2-1.** Residual local symbols, all defined where they are used:
  - §8.1: ρ (strip half-width), m = min(l₀,l̃₀), and H and d (explicitly flagged);
  - §4: A = p₁−p₀;
  - §2: the constant L;
  - D_B and L_B, next to the transport D;
  - Q(a+l₀t) in Lemma 9's proof, after §7 says "Q below projects in trace space".
- **OBS-V2-2.** §7's notation paragraph calls P "the principal-value operator". Strictly, P = 1−K_pv, the operator
  of the principal-value equation (7.2), which is printed just above.
- **OBS-V2-3.** The measurability argument in §8.1 is compact. Its omitted step is the rank-one estimate applied to
  partial sums of ψ, which is standard.
- **OBS-V2-4.** "All constants below are independent of a" relies on Lemma 9's proof working on one fixed compact
  strip. It is correct (b07 confirms it on real stars) but asserted rather than re-derived.
- **OBS-V2-5.** The PDF grew from 21 to 23 pages, and the package metadata consistently says 23.
- **OBS-V2-6** (B, predates v2). Some fixtures in `identities.py` that ES-7 did not name are still non-discriminating.
  - The translation check m/max(s,r) ≤ m/r cannot fail.
  - The "virial wrong norm", "frozen and reversed work" and "radial fourth moment" checks are near-trivial
    constant arithmetic or negative controls.
  - AUDIT.md describes them accurately, without claiming flat-edge or atom content, and no diagnostic enters any proof.
- **OBS-V2-7** (B, predates v2). The in-script control "one-byte mutation rejected" in `replay.py:byte_check` flips a
  byte after equality has already been established. It cannot fail short of a SHA-256 collision. My end-to-end mutation
  controls (§5.6) show the real pipeline does detect each class of tampering.

## 5. Phase B — unblinded

### 5.1 Package documents
I read in full: STATUS.md, HANDOFF.md, milestone.json, verify/AUDIT.md, PACKAGE.sha256, verify/INPUTS.sha256, and
verify/{reproduce.sh, build.sh, replay.py, identities.py, identities.log, response.log}. `response.py` and
`response.log` are byte-identical to v1's (pinned in INPUTS), so the v1 review's assessment carries over.

- **STATUS "Changes from v1"** matches my blind findings item by item:
  - L-1 → §8.1 on pp. 17–18, with "both moving endpoints" (b07 exercised both) and the bound 2C′R²ε^σ/σ;
  - the ES-1 to ES-6 descriptions are accurate;
  - ES-7 is as described.
- **HANDOFF's new reviewer notes** ("λ+x′ inside the numerator", "zero extension of inactive slices before
  subtraction", "the smaller weight pays for 1/√min(l₀,l̃₀)", "the proof establishes finiteness") agree with my
  independent reading of §8.1.
- **AUDIT.md**:
  - its L-1 row is accurate;
  - its numeric response table matches the replayed `response.log` exactly (1.64070 / 2.51073 / 2.41071;
    1.68701 / 8.49318 / 8.18228; 0.091024 vs 0.100263);
  - its pinned-input description is accurate (31 = 15 original + 15 v1 files + the v1 report).
- **milestone.json:**
  - all 13 evidence digests equal the START digests;
  - it is `unfiled: true`, review `pending`, "No authorization to submit";
  - no registry or handoff change is implied.
- **Pinned inputs:** all 15 original-context digests in v2 INPUTS equal v1's (so "the pinned Shot 1 source is
  unchanged" holds), and all 14 v1 package digests equal v1's PACKAGE.
- **Citations:** "[2, Theorem 6]" on p. 22 is Shot 1's *Dressed trace* theorem. Its periodic-branch hypotheses
  (support in an energy enlargement of B̄; ‖f_η(0)−f₀‖_{C¹}log(1/η) → 0) and conclusion ("Γ(h)>0 excludes these
  periodic branches", Shot 1 l.590) match the use.
- **Protocol note:** the brief mentions `verify/build.log`, but the package contains none. The recorded toolchain is
  in AUDIT.md's Replay protocol (Python 3.15.0, pdfTeX 1.40.29 / TeX Live 2026, Poppler 26.02.0), and my replay
  matched it exactly (`unblind/logs/u00_toolchain.log`).

### 5.2 Hash inventories
- **Live tree:** `shasum -c PACKAGE.sha256` gives 14/14 OK, and `shasum -c verify/INPUTS.sha256` gives 31/31 OK.
  The same INPUTS check at END gives 31/31 OK again.
- **Inventory completeness:** 15 files on disk = 14 listed + the manifest itself, which excludes itself by design.
- **Replay copy:** the 15 package files + 31 inputs were copied with `cp -p` into `replay/recurrence/`, preserving
  relative paths. The copy hashes are identical to START, and INPUTS is 31/31 OK on the copy.

### 5.3 Replay: `sh verify/reproduce.sh --with-inputs`
The run used the isolated copy, was serial and in the foreground, with Python 3.15.0, pdfTeX 1.40.29 and Poppler
26.02.0. **rc = 0 in 4.6 s** (`unblind/logs/u01_replay_with_inputs.log`). It reported:
- inventory and receipt agree (14);
- read-only context agrees (31), and the contract text matches;
- identities and response logs are byte matches;
- 23 pages, letter, 474 887 bytes, "Final TeX log clean";
- 12 results and 51 equations, matching **v1 names and numbers** (a census by label name and number, stronger than
  v1's counts);
- PDF byte match, SHA-256 `7fa87aa23e4057c0e6b0054c4dda591ed02e985b05c53b86d83bdcfacc0cdc87`;
- package re-verified after scratch removal.

Further runs:
- **Cross-toolchain** (Python 3.10.14): rc = 0, byte-identical (`u06`).
- **Standalone package only**, without `--with-inputs`: rc = 0 (`u07`).
- **Stray-scratch scan** after every run: no `.replay.*`, `.make`, `.work` or `__pycache__` in the replay trees or the
  target.

### 5.4 TeX warnings and `cmp`
I ran the package's own `build.sh` into its permitted `.make` scratch, then removed the scratch
(`unblind/logs/u02_*`).

- `cmp` shows the rebuilt PDF is **byte-identical** to `paper/main.pdf`.
- The final `main.log`, pass 2 and pass 3 have **0** hits for the package's strict scanner pattern and **0**
  `LaTeX/Package/Font Warning` or "Label(s) may have changed" lines.
- My broader grep hits only package banners (`infwarerr`, `rerunfilecheck`) and one "main.out has not changed" info
  line. Pass 1 has the expected first-pass undefined references only.

### 5.5 Page references
`unblind/scripts/u03_pagerefs.py` checked every page link in STATUS, HANDOFF and AUDIT against the PDF text: **15/15
PASS**. Results start on pp. 3, 5, 6, 7, 9, 12, 13, 14, 15, 18, 19 and 21. §8.1's "The singular numerator" is on
p. 17 and "Principal value in trace norm" on p. 18. "The forward decision" is on p. 1. The periodic exclusion with
[2, Theorem 6] is on p. 22, and "Contract audit" on p. 23.

### 5.6 Adversarial mutation controls (`unblind/logs/u05_mutations.log`)
Each control ran on a fresh throwaway copy under `unblind/mut/`, which was deleted afterwards. "Re-bound" means
PACKAGE.sha256, the milestone evidence and INPUTS were recomputed, so only the targeted check can catch the mutation.
The harness control M00 (no mutation) passes. **18/18 mutations were rejected, each with its specific message**:

| # | Mutation | Rejected by |
|---|---|---|
| M01 / M02 | one-byte PDF flip, unbound / **fully re-bound** | digest mismatch / **replay mismatch PDF** |
| M03 | TeX: equation label `diam`→`diamx` with refs updated; PDF rebuilt; re-bound | equation audit |
| M04 | TeX: extra numbered equation in §8.1; rebuilt; re-bound | equation audit |
| M05 | TeX: extra lemma before Thm 5, shifting results 5–12; rebuilt; re-bound | numbered result audit |
| M06 | TeX: overfull box in §8.1; rebuilt; re-bound | build.sh warning scan (Overfull) |
| M07 | TeX: §8.1 heading "trace norm"→"operator norm"; rebuilt; re-bound | page anchor |
| M08 / M09 | identities.log / response.log one-word change, re-bound | replay mismatch identities / response |
| M10 / M11 / M12 | stray file / stray directory / symlink in package | inventory mismatch / unexpected directory / unexpected symlink |
| M13 | one-byte flip in pinned Shot 1 `main.tex` | upstream changed |
| M14 | contract line 3 "no external point mass"→"an external point mass", INPUTS re-bound | operative contract text |
| M15 | INPUTS drops the v1 report, re-bound | context inventory |
| M16 / M17 / M18 | milestone `unfiled=false` / one evidence entry dropped / wrong evidence digest, re-bound | receipt scope / incomplete receipt / unbound evidence |

### 5.7 Rung 7 overclaim scan (`unblind/logs/u04_overclaim_scan.log`)
**Zero overclaiming.**
- STATUS, HANDOFF and milestone each say "Rung 7 remains open."
- STATUS's requirement table marks the common phase box and the recurring absolute force gap **Open**.
- Every other strong verb is negated or scoped: "Neither strict positivity nor exact cancellation is proved", "no
  tuned breather or nonlinear Fermi golden rule theorem", "no proof of an open basin", "Neither … is certified".
  The sole positive "is proved" is Prop 6's strict improvement over homology. The v1 review verified it, and its
  statement and proof are byte-identical in v2.
- The paper itself says "Both decisions in Rung 7 remain open", "We have not proved this inequality", "Position bound
  open" and "Positive late diameter open".
- AUDIT says "No independent review is claimed", and STATUS says "No new independent score is claimed".

## 6. Blind vs unblinded

| Item | Blind (frozen 18:30:29Z) | Unblinded | Change |
|---|---|---|---|
| L-1 | CLOSED | STATUS, HANDOFF and AUDIT descriptions match the blind reading step for step | none |
| ES-1 … ES-6 | CLOSED | STATUS table matches | none |
| ES-7 | deferred (package-level) | CLOSED (§2) | resolved in B |
| Unregressed numbering and statements | PASS (labels, anchors, displays) | the replay census confirms 12 + 51 v1 names and numbers | none |
| Independent PDF | byte-identical to shipped PDF | replay, `cmp` and cross-toolchain all identical | none |
| Counts | 0/0/0/0/0 new, OBS 1–5 | 0/0/0/0/0 new, OBS 1–7 | +OBS-V2-6/7 (package diagnostics, predate v2) |

No blind verdict was revised after unblinding.

## 7. UTC timeline

| UTC | Event |
|---|---|
| 17:58:25Z | Session start; audit directory created; TMPDIR and thread limits set inside it (`env.sh`). |
| 17:58:34Z | **START** SHA-256 and stat pinned for all 15 target files and 3 directories. |
| 17:58:48Z | Phase A inputs pinned (v2 tex `9f3c4b14…`, v1 tex `cb7a64b3…`, v1 review `8964f228…`); v1 sibling tree pinned. **Phase A begins.** |
| 17:59Z – 18:28Z | Diff, full read, hand verification; b01–b07 written and debugged (harness defects only). |
| 18:28:04Z – 18:28:47Z | Clean `blind/run_all.sh`: 90 PASS + 29 NEGCTRL-OK, 0 FAIL. |
| 18:30:29Z | **BLIND FREEZE** (38 files; `blind/` read-only); target re-hashed, identical to START. |
| 18:30:35Z | **UNBLIND**: first opening of STATUS, HANDOFF, milestone, PACKAGE, verify/*. |
| 18:34:22Z | Pre-replay re-hash = START; live PACKAGE 14/14 and INPUTS 31/31; isolated copy verified. |
| 18:34:33Z – 18:34:38Z | `reproduce.sh --with-inputs`: rc 0. |
| ≈18:35Z – 18:37Z | Independent build.sh plus `cmp`; cross-toolchain and standalone replays; page refs 15/15. |
| ≈18:38Z – 18:39Z | 18/18 mutation controls rejected; input-consistency checks. |
| 18:39:28Z | **END** pinned: filelist, SHA-256, stat and directory stat all identical to START; v1 sibling identical; blind freeze 38/38 OK. |

## 8. Start / end hash table (target: zero mutation)

| File | SHA-256 (START = END) | Size | mtime (START = END) | END vs START |
|---|---|--:|---|---|
| `HANDOFF.md` | `fb2154f47d7c7f21c1921242250c688e22fbdc1dfaf936a5b818730316c331d2` | 8073 | 2026-12-18T22:25:08 | identical |
| `PACKAGE.sha256` | `f6294e293d4976ec5408bedd085178f94e7ac12cbfc18a219a7aa3a005e10395` | 1162 | 2026-12-18T22:44:46 | identical |
| `STATUS.md` | `23ebdcc45a6d314b7caee2fe8bc77dc9cc6102bd07881bde79550cc03087d6a6` | 8271 | 2026-12-18T22:24:48 | identical |
| `milestone.json` | `7b98b5f79a17ea24cbf8c36b54986479650ce1717b36b98a8f56b3debae27992` | 6956 | 2026-12-18T22:44:46 | identical |
| `paper/main.pdf` | `7fa87aa23e4057c0e6b0054c4dda591ed02e985b05c53b86d83bdcfacc0cdc87` | 474887 | 2026-12-18T22:24:11 | identical |
| `paper/main.tex` | `9f3c4b144880369405a8e85b4ffb2f67cef3f4a0f42846567f4273ba17f515c5` | 84559 | 2026-12-18T22:23:06 | identical |
| `verify/AUDIT.md` | `555e37b934a88176f0e7b904ec21e2f47f7ccaaa0aaad10f445b6e8297b4a292` | 9767 | 2026-12-18T22:25:08 | identical |
| `verify/INPUTS.sha256` | `c13f999f108d509546a4195930097273602edf991193a81d401dee2f1096c834` | 3476 | 2026-12-18T22:24:12 | identical |
| `verify/build.sh` | `deafc504abfab153e0f36c44af6a11ebacd3e2d440f4c020f763dda23ffbd368` | 1037 | 2026-12-18T22:20:44 | identical |
| `verify/identities.log` | `54af90cf7f7a070a861aebf55a78207c589dbc79459c932c514f65d2f577e3b9` | 621 | 2026-12-18T22:23:36 | identical |
| `verify/identities.py` | `13b02d38ceede8baa4bfa821db2a99b9c7b961fe757f7ac0a55e8c1131f01c47` | 5877 | 2026-12-18T22:23:29 | identical |
| `verify/replay.py` | `5d56592513326b382ed25b4149f88fba87b953260932c18cabaf593797b2a2b9` | 7209 | 2026-12-18T22:24:02 | identical |
| `verify/reproduce.sh` | `7a33acf9ced2335a2d2b3656e45320647d329243b706d47fbd4cc2ade647bb75` | 501 | 2026-12-18T22:20:44 | identical |
| `verify/response.log` | `3782b0ff2da395d81499ab103f6384ccaefbc2d32bac664ce27111a62f1096c1` | 1362 | 2026-12-18T22:20:44 | identical |
| `verify/response.py` | `ad7f9c2c33641286a9d9a5d41a74d88787474c09740ecf144f08a35e7023c668` | 14776 | 2026-12-18T22:20:44 | identical |

- **Manifest digests.** `START_SHA256.txt` = `END_SHA256.txt` = `7c1d4273ce79f6663f0d3524dad707e99a80e5ce38d76f9ed08c4ebf3e4975b1`.
  `START_STAT.txt` = `END_STAT.txt` = `b16cd883915bb0b00c5442c29d65b6c84e40707f44f1cb67c99fbbf1836578f6`.
- **Directory stats.** START_DIRSTAT = END_DIRSTAT; START_FILELIST = END_FILELIST (15).
- **Siblings.** The v1 sibling tree (15 files) is identical START vs END, and all 31 pinned inputs verify live at END.

## 9. Isolation statement
- **Commands run:** zero `git` commands; no registry, handoff or milestone was created or modified anywhere.
- **Scope of writes:** every file I wrote is inside this directory. TMPDIR, TMP, TEMP, HOME (for builds), TEXMFVAR,
  TEXMFCONFIG and MPLCONFIGDIR all pointed inside it, and `reproduce.sh` and `build.sh` confine their own scratch to
  the replay copy.
- **No /tmp:** no command wrote to `/tmp`, and the session scratchpad was not used. The Claude Code harness keeps its
  own transcript outside this directory, which is outside my control.
- **No background jobs:** all commands ran in the foreground with redirected logs.
- **Read-only target:** the target and siblings were only read, proved by §8.
- **No leftovers:** no `.replay.*`, `.make` or `.work` scratch remains, and the throwaway mutation copies were deleted.

## 10. Artifacts in this directory
- `blind/` (frozen, read-only):
  - `BLIND_VERDICTS.md` and `notes_A_hand_verification.md`;
  - `diff_v1_v2_main_tex.diff` and its normal-format twin;
  - `scripts/b00–b07` and `run_all.sh`;
  - `logs/` and `build/{v1,v2}`.
- `unblind/scripts/u03_pagerefs.py` and `u05_mutations.py`.
- `unblind/logs/u00`–`u10`: toolchain; live and replay hash checks; replay with inputs; independent build and TeX
  transcripts; page refs; overclaim scan; mutations; cross-toolchain; standalone; input consistency; freeze recheck.
- `replay/recurrence/` (isolated copy: package + 31 inputs) and `replay_standalone/`.
- `hashes/`: START, PHASEA_INPUTS, PRE_UNBLIND, PRE_REPLAY, REPLAY_COPY, BLIND_FREEZE, UNBLIND and END pins, plus the
  v1 sibling pins.
- `TIMELINE_UTC.md`, `env.sh`, and this report.
