# REVIEW_SUB_BETA3: strict blind hostile cross-model audit

| Item | Value |
|---|---|
| Target | `recurrence/alltime_rigidity_sub_beta3/` (Paper 4B, "Frequency windows and all-time rigidity", draft of 18 Dec 2026) |
| Claim audited | Theorem 1. All-time stationarity of a small, uniformly confined spherical exterior shell when sup_t ‖S‖_{C^{1,ϖ}} ≤ ε₀, with ϖ(h) = [log(e+1/h)]^{-100000}. This covers every 0 < β ≤ 1, so the predecessor root β₃ = (√187−13)/6 is gone. Corollary 12 gives an amplitude-dependent C^{1,β} floor. |
| Auditor | Claude Opus 5.5 (cross-model, independent of the Codex author). This is an AI referee-grade audit, not a formal proof certificate. |
| Output location | All writes are inside `recurrence/independent_audit_sub_beta3_20261219/`. No git commands were run, no `/tmp` writes were made (TMPDIR pointed inside this directory), and no registry or handoff was updated. The target and all siblings stayed read-only. |
| Protocol | Pin START hashes. Phase A: blind reading of `paper/main.tex` only, plus 5 blind scripts. Freeze and hash `blind/`. Phase B: unblinded reading, isolated replay, rebuild, mutation controls. Pin END hashes. |

---

## 1. Verdict

**No fatal error (F) and no substantive gap (SG) was found.** The mechanisms that are supposed to remove the old barrier 6β²+26β−3 = 0 hold together at every level I could test:
- the orders of the suprema in the witness;
- the singular nested-orbit kernels;
- the bootstrap, including the fixed-angle bound;
- the two window scales and the conjugated harmonic matrices;
- the quarter power;
- the branch differentiation with the marked index;
- mean smoothing;
- non-circular §8 closure;
- §9 recovery;
- the complete logarithmic ledger.

The same holds down to every β > 0 and for the stated logarithmic modulus.

**Final counts: F 0 · SG 0 · LRG 5 · FS 4 · ES 8.**
- The 6 paper-level ES are from the blind phase. The 2 package-level ES were added in Phase B.
- No blind verdict changed after unblinding.

**Calibrated bottom line.** The draft **survives a maximum-effort hostile blind audit**, but it is **not referee-ready as written**:
- **Exposition (LRG1–5).** Lemma 7 (§6) and §8 are written as compressed rules and need a formal inductive write-up (LRG1, LRG4). Three further gaps (LRG2, LRG3, LRG5) need a paragraph each.
- **Zero slack (FS1).** The d-power bookkeeping closes with zero slack: κ = 3/2 is forced exactly by ν = 1/4. A loss of d^ε anywhere in Lemma 6 or in the marked step of Lemma 7 would break the scheme.
- **Qualitative result (FS3).** The theorem is purely qualitative, with astronomically large hidden constants, for example (10⁵/e)^{10⁵} and A ≲ e^{-2.3·10⁵}.

Given the size of the claim, an expanded write-up and **independent human expert refereeing are essential** before any of this is treated as established. My reconstruction of Lemma 7's induction was done by hand. The numerical tests use toy models, Kepler and model potentials, not the self-consistent reference field.

### Finding-code rubric
| Code | Meaning |
|---|---|
| **F** | Fatal. An error that invalidates a numbered result, with no evident local repair. |
| **SG** | Substantive gap. An asserted step I could not confirm, whose repair would need a new idea or would change an exponent, threshold or scope. |
| **LRG** | Locally repairable gap. A step I confirmed by reconstruction or computation, but whose written justification is incomplete. A paragraph or sub-lemma fixes it, and nothing stated changes. |
| **FS** | Fragile step. Correct, but with zero or tiny slack, or with astronomically large hidden constants. |
| **ES** | Editorial or style. Notation, conservative exponents, tooling and presentation. |

---

## 2. Findings

### LRG (5)
| # | Location | Finding | Repair |
|---|---|---|---|
| LRG1 | Lemma 7, §6 (L499–615) | Differentiation rules (a)–(c), the branch rule (6.8) and the marking (6.10) are given as prose plus a worked branch, not as a formal induction. Four steps are left implicit: (i) the backward use of (5.5) on sup-over-near-frequency sequences; (ii) the bookkeeping by which earlier factors keep their older intervals after a terminal restriction; (iii) the iterated majorant for Gevrey bump derivatives; (iv) the choice count. I reconstructed each step. The per-step cost is L^{199} derived vs L^{220} stated. The branch count is (2j+1)!! ≤ (CL)^j for j ≤ L. Depth ⌊L⌋ kills the terminal √T. | State an inductive hypothesis on depth-j partial sums, covering the interval, weight and derivative-count structure, and prove the step. |
| LRG2 | Bootstrap, L342 | The continuity argument ("positive floor … compactness … fractions of t_*") is terse. It needs continuity in t_* of the window-rms and translation quantities. These follow from B ∈ C_t(Y). | One paragraph. |
| LRG3 | Lemma 6 proof, L451–458 | The label-gradient variant for \|j\| ≥ d^{-1/4} is only sketched: the cosine primitive for the differentiated sine, and the d/⟨j⟩ normalisation. I verified it, and both moving-endpoint boundary terms vanish. | Write out both endpoint cases. |
| LRG4 | §8.2, L742 | The list of derivative cases omits the denominator derivative, which is only recovered in §8.3 ("term left after differentiating the denominator"). The logic is correct. | Add a forward reference. |
| LRG5 | Lemma 2, L163 | The per-coefficient comparison relies on unstated phase alignment: the angle origins of the two orbits differ by a rotation, so the absolute values of the coefficients are compared. | One sentence. |

### FS (4)
| # | Finding |
|---|---|
| FS1 | **κ = 3/2 is the unique feasible corner.** After the d^ν gain the constraints are 2−2ν ≤ κ ≤ 1+2ν, and ν = 1/4 forces κ = 3/2 with equality in both. The paper acknowledges this at L930 and AUDIT.md does too. My negative controls κ = 7/5 and κ = 8/5, and ν = 0, all fail as they should. |
| FS2 | **Small T-power margins.** The translation floor 9/50 leaves 1/50 against the allowance 1/5. The floor needs at least 1/6 for the quarter power down to T^{-2/3}, so the margin there is 1/75. The ledger negative controls (floor 0.16 and 0.21, u = 1/2 and 13/20) fail as they should. |
| FS3 | **Astronomical hidden constants.** Examples: 2^{100000} in ϖ(√h) ≲ ϖ(h); 4^{100000} in (7.1); about (10⁵/e)^{10⁵} in d·ϖ(h/d) ≲ ϖ(h); C_β = sup h^β/ϖ(h) for the Hölder corollary. The regime log T ≍ L needs L ≳ 2.3·10⁵. This is consistent with "The smallness threshold is qualitative" (L96). |
| FS4 | **The stated normalisation (6.9) needs τ > 19220.** With L^{220}AT ≤ L^{-19000}, the chosen τ = 20000 leaves 780 powers. The author's ledger row "depth contraction: 780" matches my LP exactly. The per-step power actually derived only needs τ ≳ 1202 and p ≳ 1413. That is an observation, not a paper claim. |

### ES (8)
| # | Finding |
|---|---|
| ES1 | B₁ means a spatial function in (5.2) and a frequency size in Lemma 6. |
| ES2 | Overloaded symbols. D: D(z), sup D, dyadic D, D'_n, D⁰_m, 𝒟_l. W: W_s vs the window W. M: star mass vs mode size. H: ⟨ω⟩, H(E,q), H_z. h: shift, h^j_m, bump radius, §10 allowance. b: label, b_i, b_mn, §10 exponent. Also c, and i (index vs imaginary unit). |
| ES3 | Stated log powers are conservative. (4.5) states CAL where CA holds. L^{1000} in (6.2)/(6.3) where about L^{150} is derived. Every stated power dominates my derived power (37 rows, s4). |
| ES4 | The bibliography cites only same-day internal drafts. The text re-proves what it uses: Lemmas 2–4 and §9. |
| ES5 | Heuristic prose in the abstract and §1 should point to Lemmas 5–6. |
| ES6 | Lemma 7 uses "(i)" both for the undifferentiated bound and as an enumerate label. |
| ES7 (Phase B) | The protocol expected a `verify/build.log` toolchain record, but the package has none. The toolchain is stated in prose in `verify/AUDIT.md` (Python 3.15.0, pdfTeX 1.40.29 / TL2026, Poppler 26.02.0). A machine-readable build log would help. |
| ES8 (Phase B) | Several author diagnostics in `verify/windows.py` are exact algebraic identities or near-tautologies rather than tests of the analytic claim. Example: the "matrix orientation" check (c/a)(1/(bc)) = 1/(ba) is an identity. Nothing in the author's tooling tests the operator-norm bound (5.4) uniformly in T. AUDIT.md honestly calls these checks "diagnostic". My blind s2 supplies the missing evidence: ‖k‖/log T and the conjugated norm divided by log T are flat in T (log-slopes −0.003 and +0.016). |

---

## 3. The brief's mechanism checklist (a)–(i)
| Item | Verdict | Evidence |
|---|---|---|
| (a) Witness (2.4): order of sups, frozen chart | **PASS** | The m-sum is taken on one orbit, at one time, in one chart, before the sup over (s, W_s, a, b). Charts at later times enter only through the Lemma 2 comparison in (4.5). The A = 0 ⇒ stationary step was checked. The final bound O(A/L) is on the same quantity (§9, jump (9.7) plus Cauchy projection). |
| (b) Singular kernels (Lemma 5), (3.6), ∇²Ω = O(d^{-1/2}) | **PASS** | Both singular D/u weights cancel against the reciprocal phase slope. Kepler Galerkin numerics (s3): bounded ratio 0.75–1.13; singular D/u ratio 1.11–1.84, grid-converged. The frozen-phase control loses all m-decay. The small-separation log is integrable, and the octave table was re-derived. Diagonal subtraction was checked numerically with P'' = 1+\|x\|^{3/2}: Hess D(Q) slope −0.500 and Ω_a−Ω_b ∝ √d. The smooth control has slope 0 (s5). |
| (c) Bootstrap (4.2)–(4.4), fixed angle (4.9), (4.13) | **PASS** (LRG2) | The fixed-angle bound is proved by Duhamel along the free rotation, not by angular Parseval, so there is **no illicit pointwise-in-angle claim**. (4.13) applies the fixed-angle bound first and then Young's inequality ℓ¹*ℓ². There is **no circular use of the shear estimate**: §9 is never invoked before §8 closes. |
| (d) Two window scales, conjugated matrices w_n/w_m | **PASS** | ‖k‖/log T = 3.08–3.13, and the conjugated norm divided by log T = 3.38–3.57, for T = 64…2048 and J ∈ {1, √T, T/4}. **There is no hidden T-power.** w_n ≤ w_m+√b was checked. Negative controls: λ = 2 conjugation grows like T^{0.44}, and the pointwise residual grows like T^{0.64} (s2). The pole ratio is \|n\|/ρ_n ≤ T. |
| (e) Lemma 6 quarter power on d ≳ T^{-2/3} | **PASS** (LRG3, FS2) | The floor T^{-9/50} ≤ d^{1/4} holds iff d ≥ T^{-18/25} ⊃ [T^{-2/3}, 1]. The moving endpoint vanishes in both cases: the sine through the weight u/d, and the cosine through its primitive sin(jψ)/j. The two diameter inequalities match at T d^{3/2} up to logs (FS1). |
| (f) Lemma 7: branch derivatives, chain rule, terminal restriction, marking | **PASS** (LRG1, FS1) | The moving-frequency chain rule was checked symbolically (s1). The terminal subinterval restricts both new factors. The marked index uses 1+\|n_h\| ≲ √(L P_D) w_{n_h}, with a conjugated prefix and an unweighted suffix, and the product telescopes. The combinatorics hold: (2j+1)!! = ∏(2i+1) ≤ (3L)^j for j ≤ L, and s4 C2b checks j! ≤ L^j. The depth ⌊L⌋ bound (L^{-19000})^L √T → 0 holds (s4 C2). **There is no √T loss and no super-log constant blow-up.** |
| (g) Lemmas 8–9: mean smoothing | **PASS** | The circle scales are d_c = T^{-1/2} (observation bin) and T^{-2/3} (transfer limit). The instantaneous mean comparison happens before the velocity transfer. The Gevrey-2 bump bound was checked numerically: sup ≤ 1.98 for j ≤ 18 (s5). The negative controls μ_d ≡ 1 and d_c = T^{-2/3} fail by a T-power (s4). |
| (h) §8 closure | **PASS** (LRG4) | Variable widths stay on the right side of (8.2). The frequency mean square (8.5) is taken at fixed labels, and √H cancels H^{-1/2}. The pole denominator is bounded by its center majorant. The double pole (8.6) is handled per octave. Closure is a strict improvement: CAL² < AL⁴, AL⁷ < AL²⁰, and the floor part is L^{1400}T^{-1/50}. |
| (i) §9: recovery, label comparison, Cauchy projection, log exponents | **PASS** | W = Td/(C_d K) ∈ [1,T]. Choosing the larger upper turning point keeps the second diameter above 2p_K. The chord satisfies \|e^{imh}−1\| ≥ √2 for K ≤ m < 2K (control: h = π/K fails). The jump (9.7) holds for non-commuting matrices, with error 6.7e-16. The Cauchy projection toy has error 7.8e-8, and the conjugated-kernel control fails with error 2.40. **Log ledger at T = A^{-1}L^{-20000}, ϖ = L^{-100000}:** all 32 asymptotic constraints hold. The LP gives τ_min = 19220 and p_min = 19431. The binding constraints are (6.9) and (9.3), and (9.3) needs p > τ+211. 17 negative controls each fail as they should. |

---

## 4. Result-by-result verdicts (blind → unblinded)
Equation numbers are the paper's (see `blind/logs/label_numbering.log`). The provisional numbers in my notes are mapped in the erratum section of `blind/BLIND_NOTES.md`, written before the freeze.

| Result | Blind | Unblinded | Code(s) | Independent evidence |
|---|---|---|---|---|
| Thm 1 (1.1) | PASS | PASS | FS3, FS4 | full chain reconstructed; s4 ledger 23/23 |
| (2.1)–(2.2) chart, Ω_a, Ω_b ≤ −c | PASS | PASS | — | s1 symbolic (Jacobian 2w, dℓ/da, dℓ/db, a_u, b_u) |
| Lemma 2 (fixed point, comparison) | PASS | PASS | LRG5 | s1 G-identities |
| Lemma 3 (Poisson C^{2,1/2}) | PASS | PASS | — | s1 H(E,q) |
| (2.3)–(2.6) witness, transport | PASS | PASS | — | hand |
| (3.1)–(3.2) mass tests | PASS | PASS | — | hand |
| Lemma 4 (resolvents) | PASS | PASS | FS3 | s5 Cauchy-integral bound 5.56 ≤ 20.94; Dini ∫√ϖ dh/h needs p > 2 (s4 NC) |
| (3.5) fold | PASS | PASS | — | s3 max 0.862, per octave 1.042 |
| Lemma 5 (nested orbits) | PASS | PASS | — | s3 (bounded and singular weights, frozen control) |
| (3.6) octave table | PASS | PASS | — | hand |
| (4.1)–(4.4) scales, bootstrap | PASS | PASS | LRG2 | s4 |
| (4.5)–(4.8) instantaneous | PASS | PASS | ES3 | hand; s4 |
| (4.9) fixed angle | PASS | PASS | — | hand (Duhamel) |
| (4.10)–(4.13) | PASS | PASS | — | s3 foldB constants 0.450, 4/π |
| (5.1) geometry, ∇²Ω | PASS | PASS | — | s1; s5 slopes |
| (5.2) odd coefficient | PASS | PASS | ES1 | s1 |
| Lemma 6 (5.3) quarter power | PASS | PASS | LRG3, FS2 | s4 floor/u controls |
| (5.4)–(5.6) matrices, pole integrals | PASS | PASS | — | s2 14/14 |
| (6.1) cutoff P_D | PASS | PASS | FS1 | s4 κ/ν controls |
| Lemma 7 (6.2)–(6.10) | PASS | PASS | LRG1, FS1, FS4, ES6 | s1 chain rule and interval average; s4 C1, C2, C2b; author chain.py (paths (2l+1)!!) |
| (7.1), Lemma 8 | PASS | PASS | FS3 | s5 Gevrey; s4 C3–C5, C46 |
| Lemma 9 (7.2)–(7.6) | PASS | PASS | — | s4 C6–C9, C12, C45, μ_d control |
| (8.1)–(8.5) | PASS | PASS | LRG4 | s4 C13–C14, C19–C21 |
| (8.6) double pole, §8.4 closure | PASS | PASS | FS2 | s4 C15, C16, C18, C34 |
| (9.1)–(9.2) | PASS | PASS | — | hand |
| Lemma 10 (9.3)–(9.4) | PASS | PASS | — | s5 circle 0.26; s4 C23–C28 (binding C26) |
| Lemma 11 (9.5)–(9.6) | PASS | PASS | — | s2 chord; s4 C29–C31, L^8 control |
| (9.7) and conclusion | PASS | PASS | — | s1 scalar, s2 matrix jump; s5 Cauchy projection |
| Cor 12 | PASS | PASS | — | s1 interpolation exponents |
| §10 power ledger, old barrier | PASS | PASS | — | s1: 3b−9z/2 = (3/8)(6b²+26b−3), root 0.112466 |

---

## 5. Blind scripts (Phase A, single-threaded, `python3 -B`, TMPDIR inside the audit dir)
| Script | Content | Result |
|---|---|---|
| `s1_symbolic.py` (sympy) | chart, turning, Jacobian, Lemma 2/3 identities, (5.2), (6.7), (6.8), interval average, (9.7), old barrier, κ/ν corner, Cor 12 | **28/28** |
| `s2_matrix.py` (numpy) | (5.4) plain and conjugated operator norms vs T, triangle w_n ≤ w_m+√b, pole ratios, λ and pointwise-residual controls, non-commutative (9.7), chord | **14/14** |
| `s3_nested_kepler.py` | Lemma 5 on Kepler orbits (exact cell integrals dq/u = dψ/Ω), frozen-phase control, fold (3.5), foldB constants | **6/6** |
| `s4_ledger.py` | 32 asymptotic constraints plus depth and combinatorics; stated vs derived (37 rows); LP for τ, p; 17 negative controls | **23/23** |
| `s5_kernels.py` (mpmath) | diagonal subtraction slopes, Gevrey bump, Cauchy projection, Lemma 4 integral, (9.4) circle | **8/8** |

The first-run logs of s2, s3 and s5 are kept, with descriptive names. Each run-1 failure was a defect in my own script: wrong threshold, unconverged grid, or float underflow. None was a defect in the paper.

---

## 6. Phase B: replay, rebuild, controls

| Check | Result |
|---|---|
| Toolchain | Python **3.15.0** through the audit-local symlink `bin/python3 → /opt/homebrew/bin/python3.15`; pdfTeX **1.40.29** (TeX Live 2026); Poppler **26.02.0**. This matches AUDIT.md. No `verify/build.log` exists (ES7). |
| Live PACKAGE.sha256 (originals, read-only `shasum -c`) | **16/16 OK**. The manifest covers exactly every file except itself. All 15 milestone evidence hashes equal the manifest. |
| Live verify/INPUTS.sha256 | **42/42 OK** at the start of Phase B and again at END. |
| Isolated replay | `replay/` holds the target plus exactly the 42 pinned input files at their relative paths, 59 files in total. `sh verify/reproduce.sh --with-inputs` gave **exit 0** (17:45:21–17:45:23Z). Inventory 16, inputs 42. ledger, windows and chain logs are **byte-identical**. PDF **byte-identical**, 25 pages, 12 results, 61 equations. Final TeX log clean. 44 author mathematical controls and 5 warning controls rejected. |
| Independent rebuild (`build.sh`, fresh `.make`, done twice) | `cmp` shows the **PDF identical** to the target `paper/main.pdf`, SHA-256 `7329ff12…88b5`. In the final `main.log` the counts are all **0**: LaTeX Warning, Package Warning, Overfull, Underfull, undefined, Missing character, `!`. pass2 and pass3 have 0 warning lines. pass1 has 195, all first-pass unresolved Reference/Citation/Label/rerunfilecheck warnings, which is expected. The aux file has 61 eq labels and 12 result labels. |
| Default-interpreter replay (Python 3.10.14) | exit 0 with byte-identical logs and PDF, so replay does not depend on the 3.15 interpreter. |
| Stray scratch | **0** `.replay.*`, `.make`, `.work` or `__pycache__` in `replay/` and in every mutation copy. The target directory's mtime is unchanged (Dec 18 22:48 local). No user-owned files newer than the Phase B start appeared under `/private/tmp`, excluding the harness's own folder. |

### Auditor mutation controls (each on a fresh copy under `unblinded/mut/`)
| Control | Mutation | Expected | Result |
|---|---|---|---|
| M1 | flip one bit in `paper/main.pdf` | digest mismatch | **rejected** |
| M2 | add `verify/extra.txt` | inventory mismatch | **rejected** |
| M3 | append a newline to a sibling input (`sub_beta2/STATUS.md`), `--with-inputs` | upstream changed | **rejected** |
| M3b | same mutation, plain mode | passes (inputs not checked) | passed, as documented |
| M4 | delete the pinned `REVIEW_SUB_BETA2.md` | FileNotFound | **rejected** |
| M5 | change `ledger.log` "780"→"781", then re-seal the manifest and receipt | replay mismatch ledger | **rejected** |
| M6 | change the source anchor `T=A^{-1}L^{-20000}`→`…-2000}`, then re-seal | ledger source anchor | **rejected** |
| M7 | inject an undefined `\ref` into `main.tex`, then re-seal | TeX warning, build fails | **rejected** (on "Reference … undefined") |
| M8 | change receipt review status from pending to accepted, then re-seal | receipt scope | **rejected** |
| M9 | add a symlink inside the package | unexpected symlink | **rejected** |
| P0 | no mutation (plain mode) | passes | passed |

### Overclaiming audit: **zero overclaiming**
| Claim | Where | Verdict |
|---|---|---|
| Plain C¹ is open | paper L932; STATUS L15; milestone `blockers` | explicitly OPEN |
| General Dini is open | paper L95 ("no assertion for arbitrary Dini gradients") and L932; STATUS L15; HANDOFF L20; AUDIT L7 | explicitly OPEN |
| Connected interior | paper L932 ("no claim … rigidity in a connected stellar interior"); STATUS L35 | explicitly excluded |
| Rung 7 | paper L932; STATUS L3; HANDOFF L22; milestone L7/L14/L16; AUDIT L3 | explicitly OPEN |
| Review status | STATUS L3 and AUDIT L3 ("Independent review pending"); milestone `unfiled: true`, `review.status: pending` | honest |
| Cor 12 | paper L914: amplitude-dependent, and does not assert growth for a fixed launch; STATUS L17 | consistent |
| Damping or convergence | paper L932; STATUS L35 | not claimed |

The "top-journal breakthrough" framing in the audit brief does not appear anywhere in the package. The package's own language is modest ("local research draft").

---

## 7. Blind-vs-unblinded diff

| Aspect | Blind (Phase A) | Unblinded (Phase B) | Change |
|---|---|---|---|
| All numbered-result verdicts | PASS (F0, SG0) | PASS | **none** |
| Depth contraction margin | LP τ_min = 19220, so 780 spare (FS4) | author ledger row "depth contraction: 780" | exact agreement |
| Binding modulus constraint | (9.3) needs p > τ+211 (C26) | author row "frequency translation: regularity−loss−110−1−100" = p−τ−211 | exact agreement |
| Per-step log power | derived L^{199} (27+1+1+170) | author row "per step allowance: 220−(170+27+1+1)" | exact agreement |
| Terminal cut | derived L^{54.5} ≤ L^{80} | author row "80−54−2" | agreement |
| Floor margins | 1/50 and 1/75 (FS2) | author rows "translated window floor: 1/75", AUDIT "1/5−9/50 = 1/50" | agreement |
| κ = 3/2 zero slack | FS1 | AUDIT row "Geometry"; paper L930 "are equalities" | author acknowledges it |
| Proof guide items 1–10 (HANDOFF) | all ten items were independently checked blind as (a)–(i) | no item revealed a point not already examined | none |
| Strength of the author's tooling | — | windows.py and chain.py are exact finite consistency checks. The (5.4) operator norm is not tested. | new ES8; my s2 fills the gap |
| Toolchain record | — | no `verify/build.log` | new ES7 |
| Replay and hashes | — | all pass, byte-identical | — |

**Erratum in my frozen blind files.** These are recorded here, not edited, because `blind/` is frozen.
- `BLIND_VERDICTS.md` says "all 33 asymptotic constraints hold". The s4 log lists **32** asymptotic constraints plus the 2 depth and combinatorics checks (C2, C2b), all passing.
- It says "Negative controls (16)", but its own list, and the log, contain **17**.
- Neither affects any verdict.

**Predecessor context.** `REVIEW_SUB_BETA2.md` (the sub_beta2 audit) accepted the older theorem, which stopped at β₃. It does not transfer to this draft. The present audit is the first independent review of the sub_beta3 mechanisms, and it finds 5 LRG where that audit found none. The extra LRGs reflect how compressed the new §6 and §8 are, not an error.

---

## 8. UTC timeline (2026-12-19; taken from audit-file mtimes and stamps)
| UTC | Event |
|---|---|
| 16:59:28 | **T0.** START SHA-256, stat and tree of the 17 target files pinned (`hashes/START_*`). |
| 16:59–17:25 | Phase A blind reading of `paper/main.tex` L1–943 in about 250-line chunks, with notes appended to `blind/BLIND_NOTES.md` after each chunk. No other target or sibling file was opened. |
| 17:25:41 | s1_symbolic 28/28 |
| 17:26:21 / 17:26:57 | s2 run-1 (my thresholds were mis-specified, log kept), then s2 14/14 |
| 17:28:16 / 17:29:07 | s3 run-1 (unconverged grid, log kept), then s3 6/6 |
| 17:32:07 | s4_ledger 23/23; s5 run-1 (endpoint underflow, log kept) |
| 17:41:36 | s5_kernels 8/8 |
| 17:42:59 | label-to-number map and erratum appended to the notes |
| 17:44:11 | `blind/BLIND_VERDICTS.md` written |
| **17:44:17** | **T1, BLIND FREEZE.** 16 blind files hashed into `hashes/BLIND_FREEZE_SHA256.txt` (aggregate `1292bef7…0898`; the file's own SHA-256 is `4370ebae…dc38f0`), then `chmod -R a-w blind`. |
| 17:44–17:45 | Phase B reading of STATUS.md, HANDOFF.md, milestone.json, verify/AUDIT.md, reproduce.sh, build.sh, replay.py, ledger.py, windows.py, chain.py, all logs, PACKAGE.sha256 and INPUTS.sha256 |
| 17:45:11 | live PACKAGE (16/16) and INPUTS (42/42) checks |
| 17:45:21–17:45:23 | isolated `reproduce.sh --with-inputs`, exit 0 |
| 17:46:50–17:47:08 | independent rebuild (cmp identical) and mutation controls M1–M9, P0 |
| 17:47:54 | default-Python replay, exit 0 |
| ~17:48 | predecessor review skimmed, scope grep, second rebuild with first-pass warning classification |
| **17:48:29** | **T2.** END SHA-256, stat and tree pinned; identical to START. INPUTS 42/42. `blind/` unchanged since freeze. |

---

## 9. Isolation and hygiene
- **No git commands** were run at any point.
- **No /tmp writes from my commands.** TMPDIR and TEMP pointed to `independent_audit_sub_beta3_20261219/tmp`, and replay scratch stays inside each copied package. All Python ran in the foreground with `-B` and single-threaded BLAS/OMP environment variables.
- **The target and all siblings were only read**, with `cat`, `grep`, `shasum`, `stat`, the Read tool, and `cp` on the source side. Every execution, including `reproduce.sh`, `build.sh` and the mutations, ran on copies under `replay/` and `unblinded/`. The mutation helper refuses to run outside `unblinded/mut/`.
- **No shared registry, handoff or milestone was touched.** The CLAUDE.md handoff instruction was overridden as the brief instructed.

---

## 10. Start/end hash table (target, 17 files)
Generated mechanically from `hashes/START_SHA256.txt` (T0 16:59:28Z) and `hashes/END_SHA256.txt` (T2 17:48:29Z). Sizes and mtimes are in `hashes/START_STAT.txt` and `hashes/END_STAT.txt`, which are identical. The trees are identical too.
| File | Size | mtime (local) | START SHA-256 | END SHA-256 | Identical |
|---|---|---|---|---|---|
| `HANDOFF.md` | 5799 | 2026-12-18T22:47:02 | `4754cf4658c52506c313cc6de4a707d59341ea6e2e32fc40625b15e07a4a9be6` | `4754cf4658c52506c313cc6de4a707d59341ea6e2e32fc40625b15e07a4a9be6` | yes |
| `PACKAGE.sha256` | 1317 | 2026-12-18T22:47:56 | `d814c85c903ca3c414dea42377047476828ece753e18f24dd2d15c0558a25249` | `d814c85c903ca3c414dea42377047476828ece753e18f24dd2d15c0558a25249` | yes |
| `STATUS.md` | 4018 | 2026-12-18T22:46:31 | `afd9cc6fb11c281852c9bb0514dd39505ca2a3f40b1d27a28c27dcc3eb0531ce` | `afd9cc6fb11c281852c9bb0514dd39505ca2a3f40b1d27a28c27dcc3eb0531ce` | yes |
| `milestone.json` | 7354 | 2026-12-18T22:47:56 | `b2d455c7b58a438edb5d02b92a4c84b3e43fad8c33cb8183f41b63e9781dfa68` | `b2d455c7b58a438edb5d02b92a4c84b3e43fad8c33cb8183f41b63e9781dfa68` | yes |
| `paper/main.pdf` | 500934 | 2026-12-18T22:45:57 | `7329ff1243a6cfd64a29317508e7329ebe472625881a4af53dc2b82fa56b88b5` | `7329ff1243a6cfd64a29317508e7329ebe472625881a4af53dc2b82fa56b88b5` | yes |
| `paper/main.tex` | 91166 | 2026-12-18T22:45:51 | `1f170f6a9e00d8085411424b99674001a513a374e49d6e821a500b182aca965b` | `1f170f6a9e00d8085411424b99674001a513a374e49d6e821a500b182aca965b` | yes |
| `verify/AUDIT.md` | 6027 | 2026-12-18T22:47:39 | `c4a58bd2d2e5e77974fbbf27ce53c93b41fcaec1ee8ab86089bc2d06552dfc2f` | `c4a58bd2d2e5e77974fbbf27ce53c93b41fcaec1ee8ab86089bc2d06552dfc2f` | yes |
| `verify/INPUTS.sha256` | 5055 | 2026-12-18T22:44:55 | `90bc59e6f54b97aaa6faed89fa1e2166efe9cefa517b35e17fc6c6d873cbf8ef` | `90bc59e6f54b97aaa6faed89fa1e2166efe9cefa517b35e17fc6c6d873cbf8ef` | yes |
| `verify/build.sh` | 1355 | 2026-12-18T22:28:08 | `81732db9355bd86409b27ebd3da11da4223898bf70e73ec726024af6c8a38652` | `81732db9355bd86409b27ebd3da11da4223898bf70e73ec726024af6c8a38652` | yes |
| `verify/chain.log` | 267 | 2026-12-18T22:44:55 | `94b66e26396a391a4dad2eee4d30822433602211df67023f80d530eca3873d10` | `94b66e26396a391a4dad2eee4d30822433602211df67023f80d530eca3873d10` | yes |
| `verify/chain.py` | 4300 | 2026-12-18T22:43:00 | `0b534ecd3aa411a13eb93ce8521bc9b10bff60133d529c1e3621924d68472640` | `0b534ecd3aa411a13eb93ce8521bc9b10bff60133d529c1e3621924d68472640` | yes |
| `verify/ledger.log` | 3376 | 2026-12-18T22:44:55 | `0bc64a0c6108c134ea3d878e496539dd9cbf32336f58e0fc8433db3395c958ac` | `0bc64a0c6108c134ea3d878e496539dd9cbf32336f58e0fc8433db3395c958ac` | yes |
| `verify/ledger.py` | 8858 | 2026-12-18T22:43:50 | `01c358604bc0033c2507c763ccc60285d6eb53ccda84aac65a774aadaf3b0934` | `01c358604bc0033c2507c763ccc60285d6eb53ccda84aac65a774aadaf3b0934` | yes |
| `verify/replay.py` | 6665 | 2026-12-18T22:45:10 | `c7957a3f55bae0a66d0c38b48f58e504908602f9b921a7b06e3eeab2e44b9a80` | `c7957a3f55bae0a66d0c38b48f58e504908602f9b921a7b06e3eeab2e44b9a80` | yes |
| `verify/reproduce.sh` | 573 | 2026-12-18T22:28:08 | `26512f78686b518e40c8cfa538d89bf4447d63dea9bb975cd613eaef467a06e7` | `26512f78686b518e40c8cfa538d89bf4447d63dea9bb975cd613eaef467a06e7` | yes |
| `verify/windows.log` | 300 | 2026-12-18T22:44:55 | `7e6e56cd01c4b39456495527d15cfe18c2e6585dc8d80a65ae0549984d57ffd1` | `7e6e56cd01c4b39456495527d15cfe18c2e6585dc8d80a65ae0549984d57ffd1` | yes |
| `verify/windows.py` | 4781 | 2026-12-18T22:43:32 | `acef7401f5e7f81fa4ccc2fb214a1d2ae0504ed0129d2ed6072a0a6559d6b915` | `acef7401f5e7f81fa4ccc2fb214a1d2ae0504ed0129d2ed6072a0a6559d6b915` | yes |

**Result: 17 START = 17 END files; all identical: True.** The END stat and tree are identical to START (`diff` is empty). The sibling inputs were re-checked at END: 42/42 OK.
