# Independent blind hostile targeted re-audit — Frontier C · Shot 5 **v2** · *Poisson feedback on resonant currents*

| | |
|---|---|
| Target | `recurrence/frontier_c_poisson_feedback_v2/` (repair of Shot 5 v1 after `REVIEW_FRONTIER_C_SHOT5.md`; 36 pp., 26 numbered results, 72 labeled equations) |
| Auditor | Claude Opus 5.5 (cross-model, adversarial). Strict two-phase blind protocol. |
| Audit directory | `recurrence/independent_audit_frontier_c_shot5_v2_20261218/` (the only location written) |
| Audit window (UTC) | 2026-12-19T02:24:21Z – see §10 (local date 2026-12-18, EST) |
| Overrides honored | No registry/handoff/shared-state update; **zero git commands**; target and all siblings read-only; outputs only in the audit directory |

---

## 0. Verdict

**All v1 findings are repaired correctly. No new findings.**

| Count | F | SG | LRG | FS | ES |
|---|---|---|---|---|---|
| **Open in v2** | **0** | **0** | **0** | **0** | **0** |
| Closed by v2 | — | — | 1 (LRG-2) | — | 1 (ES-1) |
| v1 withdrawn notes, re-checked | — | — | — | FS-1, FS-2: wording now explicit and correct | — |

- **LRG-2: CLOSED.** The new proof of (5.4) in Lemma 9 (L788–864) is complete and correct line by line. It has the linear width d_v/|ξ| and Schur norm min{d_v^{p+3/2}X^{−1/2}, d_v^{p+2}}. The slow part (v ≤ 2/X) is bounded pointwise and never differentiated. Because of that lower cutoff, the derivative series is summable at p = 0. I found no remaining gap, no uncontrolled cutoff-derivative term, no circularity and no breakdown for d_v ≤ |ξ|⁻¹ or p = 0.
- **ES-1: CLOSED.** (2.5) is now stated for radial elements of 𝓗 (L223). The new density argument (L2722–2729) is correct and covers D = P_t − P_s.
- **FS-1 / FS-2 wordings (L77, L172; Cor 15): correct, no overclaim.** "L²_x force diameter O(δ^{11/6})" is exactly Cor 15's 𝓗 bound, since ‖V‖_𝓗 = (4π)^{−1/2}‖∇V‖₂. "One common box for the entire future" is exactly the standing hypothesis at L106–107. Cor 15's sup bound C′δ^{11/15} is on the force difference (unchanged from v1).
- **Numbering:** all 26 result numbers and all 72 equation numbers are identical to v1 (compiled aux, and the guard's frozen digest reproduced three times).
- **No regressions:** 2741 lines are byte-identical to v1. All changes are confined to L58, 77, 172, 223, 788–864 and 2722–2729.

**Package: everything claimed was reproduced on an isolated snapshot.**
- `PACKAGE.sha256` 15/15 and 17/17 inputs (in place, at start and end).
- 68/68 algebra pairs and 42/42 adversarial pairs, transcripts byte-identical under Python 3.15.0 **and** 3.10.14.
- `reproduce.sh --with-inputs` PASS. 36 pages, 0 final TeX warnings, **byte-identical PDF** `64aa66a9…2be0` (replay, independent rebuild, and my blind compile of a copy). No stray `.replay.*`/`.work`.

**Scope:** zero Rung 7 overclaim in STATUS.md, milestone.json, HANDOFF.md, AUDIT.md or the abstract. "Rung 7 remains open" is explicit, and the receipt is `unfiled`, review `pending`.

**Hygiene:** 16/16 target SHA-256, 16/16 stat (size, mtime) and 19/19 tree entries are identical at START and END. No git command was run.

**Recommendation: ACCEPT v2 as a conditional-results manuscript.** Every text change required in the v1 review (§2 of `REVIEW_FRONTIER_C_SHOT5.md`) has been implemented. **Rung 7 remains open.**

---

## 1. Finding-code rubric (unchanged from the v1 review)

| Code | Meaning |
|---|---|
| **F** | Fatal: a numbered result/labeled equation/headline is false as stated, or unrepairable. |
| **SG** | Substantive gap: a step is missing or unjustified and no short local repair is evident. |
| **LRG** | Local repairable gap: a step is false or incomplete, a short local argument restores the stated result. |
| **FS** | Framing/scope: a statement over- or under-states hypotheses or conclusions relative to what is proved. |
| **ES** | Editorial/style: wording or notation with no effect on correctness. |

---

## 2. Targeted verdicts

### 2.1 LRG-2 — Lemma 9, proof of (5.4) (v2 L788–864): **CLOSED**

Hand verification, line by line (full table in `blind/NOTES_A.md` §A5). Here X = |ξ|.

| v2 lines | Step | Verified content |
|---|---|---|
| 788–790 | Bounded X | Leg bound C‖g‖₂ and O(1) total mass of μ_X (≍ X admissible m, each mass ≤ C/X). |
| 790–796 | **Slow part, not differentiated** | Cutoff equal to 1 on v ≤ 1/X and 0 above 2/X. Simple turns (v² ≈ c\|r − r_±\|) give r-length O(X⁻²). Pointwise Cauchy–Schwarz gives CX^{−1−p}‖g‖₂, so the squared L²(μ_X) norm is ≤ CX^{−2−2p}‖g‖² ≤ CX⁻¹‖g‖². |
| 798–803 | Dyadic pieces d_v ≳ X⁻¹ | The two ends are separated by a **fixed spatial** partition, so no λ-derivative falls on it. The label cutoff is O(1). |
| 804–815 | Sampling inequality | Gaps ≥ c/X (spacing of ξ/m and \|Ω_E\| ≤ C). Weights ≤ C/X. The mean on disjoint intervals of length c′/X plus FTC and Cauchy–Schwarz give ‖L‖_{L²(μ)} ≤ C(‖L‖_{L²_λ} + X⁻¹‖∇_λL‖). |
| 817–823 | Costs | E-support O(d_v²) since ∂_E v² = 2. Each E or j derivative of the amplitude costs d_v⁻², **including the transition (1 − χ(Xv))**, whose derivative ≍ X² ≍ d_v⁻². \|∇_λτ\| ≤ C/d_v from a fixed interior r₀ (no moving endpoint). |
| 825–841 | Kernel | Same end, so v ≍ d_v between r and r′, and ∂_E(τ(r) − τ(r′)) ≍ \|r − r′\|d_v⁻³. In e = E/d_v²: ∂_eΦ ≍ M := X\|r − r′\|/d_v and ∂_e²Φ, ∂_e³Φ ≲ M. The amplitude is C_c^∞ in e (no boundary terms). Two IBPs give \|K\| ≤ Cd_v^{2p+2}(1 + M)⁻². |
| 842–848 | Schur | \|r − r′\| ≤ Cd_v². ∫d_v^{2p+2}(1 + Xs/d_v)⁻² ≤ Cd_v^{2p+2}min(d_v/X, d_v²), giving ‖L_{d_v}‖ ≤ C min{d_v^{p+3/2}X^{−1/2}, d_v^{p+2}}. |
| 849–852 | Label derivative | New amplitude ∂a + iξ∇τ·a of size d_v^p(d_v⁻² + X/d_v). Its first two rescaled derivatives keep that size. Same kernel proof. |
| 853–864 | Summation | X^{−1/2}Σ(d^{p+3/2} + X⁻¹d^{p−1/2} + d^{p+1/2}) with d ≥ X⁻¹. The middle term is ≤ C d^{p+1/2}, a geometric sum even at p = 0. Then add the slow part and square. Density holds because each piece maps L² into continuous functions of λ. |

**Adversarial hunts (all negative):**
- **d_v ≤ X⁻¹:** no such piece exists. The transition piece is charged d_v⁻².
- **p = 0:** summable because of the cutoff. s2 T9/T9b show the cutoff is *necessary*: without it each extra dyadic scale adds ≈ 1.66/X.
- **Circularity:** none.
- **Cutoff derivatives:** all charged (dyadic, transition, label; end partition λ-independent).
- **IBP boundary terms:** none (amplitudes vanish with derivatives before the turn).
- **High turn slope κ:** when X·d ≲ κ the kernel is support-limited, with width ∝ d²/κ. This is the second branch of the stated min, and is consistent with it (s3 P2b).

**Numerical evidence (blind, fresh, single-threaded):**

- **Exact local turn, s2 (54/54).**
  - Half-width = 5.643–5.663 · d/X (p = 0) and 7.38–7.41 · d/X (p = 1). The ratio per halving of d is **1.9945–2.0058**. The cubic law would give 8, and its normalized constant drifts ×4 per halving.
  - Schur slope **3.001 / 5.004** (2p + 5 rejected). Exact operator norm sup|B̂| slope **1.499 / 2.499**, X-slope −0.500.
  - Kernel envelope constant is uniform in d (22.0–22.5; 53.4–54.2). The cubic envelope negative control explodes from 5×10³ to 2×10⁷.
  - The derivative factor divided by (d⁻² + X/d) lies in [0.76, 1.07].
  - X^{1/2}·Σ_d(‖L_d‖ + X⁻¹‖∂L_d‖) over the **actual** pieces saturates: 8.31 → 9.87 (p = 0), 3.45 → 3.60 (p = 1), for X = 2⁶…2¹².
  - The slow part is exactly ∝ X^{−1−p}. Sampling-inequality constant 0.88; its negative control grows ∝ X.
- **Real potentials, s3 (47/47): Plummer, and the compact polytrope k = 2 (n = 3.5) in the paper's class.**
  - Linear half-width at **both** outer and inner turns: 5.6435–5.6458 · d/X at the outer turns; within 1–2.4 % at the inner turns. Ratio per halving 1.966–2.022; the cubic law is rejected.
  - Schur slopes 2.999–3.016 / 4.999–5.036.
  - \|∇_λτ\| = C/d (growth → 2.00 per halving).
  - **End-to-end sampled (5.4) at the actual resonances mΩ = ξ:** X‖S‖² saturates in all four cases:

    | Potential | p = 0 | p = 1 |
    |---|---|---|
    | Plummer | 0.094 → 0.152 | 0.039 → 0.076 |
    | Polytrope | 0.084 → 0.137 | 0.115 → 0.218 |

    The increments shrink by about ×0.68 ≈ 2^{−1/2} per doubling, which is saturation, not log growth. The negative control with the phase removed grows ×2.00 per doubling.

### 2.2 ES-1 — (2.5) hypothesis and density (v2 L223, L2722–2729): **CLOSED**

- **Density:** smooth radial functions are dense in radial 𝓗 (Ḣ¹ with the L⁶ representative).
- **Pullback continuity:** {E_P ≤ −d} (the paper's "invariant box") is invariant under the frozen flow and has bounded velocities. Volume preservation then gives ‖h∘X_l‖_{L²_z} ≤ \|B_v\|^{1/2}‖h‖_{L²_x}, uniformly in l.
- **Chain rule:** (∂_vX_l)ᵀ(∇Z_n)∘X_l converges in L²_z for \|l\| ≤ S by (A.3), and Z_n∘X_l → Z∘X_l in L²_loc. The chain rule therefore passes to the limit.
- **Continuity of both sides:** the products converge in L¹_{l,z} on finite strips, so the left side of (2.5) is continuous. The right side is continuous on 𝓗 × 𝓗.
- **Coverage:** D = P_t − P_s is covered.
- **Numerics, s4 (13/13):**
  - Liouville on {E ≤ −d} (Plummer): KS < critical value at T = +0.7, +3.1, −5.3, energy drift 5×10⁻⁷. The negative control on a non-invariant set gives KS 0.448.
  - A C^{1,1} (not C²) radial potential lies in 𝓗, and smooth radial approximants converge in 𝓗 (rate 1.58).

### 2.3 FS-1 / FS-2 wordings and Cor 15: **no finding**

| Item | v2 text | Check |
|---|---|---|
| L77 | "late L²_x force diameter is O(δ^{11/6}) under the weighted test" | = Cor 15 first bound. ‖U(t) − U(s)‖_𝓗 = (4π)^{−1/2}‖F(t) − F(s)‖_{L²_x} (L101, L112) |
| L172 | "All forward estimates assume one common box for the entire future." | = L106–107 (box fixed before the launch error; supp f(t) ⊂ K for all t ≥ 0). STATUS L52 and HANDOFF L7 say the same; confinement is not claimed proved. |
| Cor 15 (unchanged) | ‖F(t) − F(s)‖_∞ ≤ C′δ^{11/15} | The spherical force of a bounded density is Lipschitz (DF eigenvalues m/r³ and 4πρ − 2m/r³). b⁵ ≲ ‖F‖₂² with c = π/(24 Lip³), and (11/6)(2/5) = 11/15 (s4 E3). STATUS row 3 states "spatial L²" and "supremum norm" correctly. |

---

## 3. Diff and regression record (v1 → v2 main.tex)

- `diff` hunks: 58c58, 77c77, 172c172, 223c223, 788–842 → 788–864, 2700 → 2722–2729. 52 lines removed, 81 added, **2741 byte-identical**. See `blind/DIFF_v1_v2_main.tex.diff`.
- No changed line contains `\label`, `\begin{…}`, `\end{…}`, a sectioning command, `\tag`, `\nonumber` or `\notag`. All new displays are unnumbered `\[…\]`, and the only references are to existing labels {sampling, conc, monod}.
- **Results 1–26** (weight, transfer, regular, compare, flux, normal, remove, block, tracegain, tail, cross, thin, intervals, layer, diam, core, family, hidden, test, virial, source, reset, sweep, recentop, modes, poly): numbers identical, v1 = v2.
- **Equations (72):** 1.1–1.3, 2.1–2.11, 3.1–3.4, 4.1–4.10, 5.1–5.21, 6.1, 7.1, 7.2, 7.4 (7.3 is numbered but unlabeled, as in v1), 8.1–8.9, 9.1–9.7, A.1–A.3. Numbers identical, v1 = v2.
- **Signature check:** the ordered (label, number, counter) signature over 98 triples hashes to `ff078e89…541b` from my blind v1 compile, my blind v2 compile and the official rebuild. This is the digest frozen in `guard.py`.
- **Page shifts** (informational; numbers unchanged): 16 labels moved one page, among them velocities 13→14, cross 14→15, diam 19→20, test 23→24, reset 27→28 and foundation 32→33. The STATUS page anchors were updated accordingly (all 10 are exact, b1).

---

## 4. Independent checks

### 4a. Blind (Phase A)

All Phase A scripts were written from main.tex alone. They ran single-threaded under `python3 -B` with TMPDIR inside the audit directory, and were frozen and hashed before unblinding.

| Script | Scope | Result |
|---|---|---|
| s1_inventory (+ s1_compile.sh) | Diff hunks and tokens; 26/72 numbering via compiled aux of copies of v1 and v2; 0 warnings; PDF of copy byte-identical to target `main.pdf` | **17/17** |
| s2_lrg2_local_turn | Exact local turn: T1–T11 (§2.1) | **54/54** |
| s3_lrg2_real_potentials | Plummer and polytrope k = 2: P1–P6 plus P2b (§2.1) | **47/47** |
| s4_es1_fs_scope | Liouville/pullback, 𝓗-density of C^{1,1} radial potential, FS exponents and norms | **13/13** |

- **Total: 131/131.** `run_all_blind.sh` reproduced all 6 logs IDENTICALLY (timing masked).
- **Disclosed test-design failures** (mine; all logs retained):
  - **s1 run1:** display count in "changed" lines.
  - **s2 run1:**
    - arbitrary absolute caps (54 > 50; 238.6 > 200 versus an exact bound of 240);
    - exp(−1/t) underflow.
  - **s3 run1:**
    - a sign error of mine in ∂_jτ;
    - a one-panel quadrature at a near-singular endpoint;
    - a polytrope label with κ ≈ 172 that sat in the support-limited regime (kept as P2b);
    - a crash with zero samples at X = 32.
  - **s3 run2:**
    - finite-difference truncation (now Richardson);
    - an inverted P4 ratio;
    - a P6 rectangle exceeding j_c(E_lo).
  - **s4 run1:**
    - Monte-Carlo tolerance (now a paired 4-SE test);
    - a truncated r-grid tail;
    - an arithmetic slip of mine (π/24 versus π/48).

### 4b. Phase B (unblinded)

| Check | Result |
|---|---|
| **Replay A**: `PYTHON=python3.15 sh verify/reproduce.sh --with-inputs` on `replay/snapA` (target copy plus 17 inputs at their relative paths) | **PASS**, exit 0. "Verified 15 artifacts…" (start and end); "Matched 17 read-only inputs" (twice); "68 exact paired checks"; "42 deterministic adversarial pairs" (both `cmp`-identical); "Pages: 36"; "Final TeX pass clean"; "36 pages, 26 results, 72 equations, 0 final warnings or box issues"; "Byte-identical PDF 64aa66a9…2be0". Snapshot unchanged (33/33); 0 stray `.replay.*`/`.work`. |
| **Rebuild B**: `build.sh` with retained work tree | `cmp` byte-identical. Toolchain is exactly as in build.log: pdfTeX 1.40.29 / TL 2026 / format 2026.3.22, "18 DEC 2026 12:00"; pdfinfo 26.02.0; CreationDate 2026-12-18T12:00Z. Three passes ran. |
| **b1 cross-check** | **60/60**: frozen numbering digest ×3; STATUS page anchors 10/10; main.tex line anchors 21/21 (STATUS and HANDOFF); identities.py#L362–396 anchors; 68 and 42 distinct PASS lines; PACKAGE 15/15 = live = START; milestone evidence (14) = PACKAGE; INPUTS 17 including v1 source, manifest and review (hashes equal my Phase-A pins); overclaim scan |
| **b2 new identities pairs** | **16/16**, see §5 |
| **b3 harness mutations** | **9/9**: control passes. Reintroducing the cubic width in main.tex is rejected by the package hash **and** by the guard needle (even with a matching PDF). A label swap with counts preserved gives "Changed v1 numbering". A tampered v1-review input, a stray `.work`, and a receipt marked filed are all rejected. A cubic phase in the new identities block raises at "linear turn width squared d=1/8" (actual 1/64 = control); the weight-only control passes 68. |
| **b4 interpreter independence** | identities.py and falsify.py byte-identical to the package logs under Python 3.15.0 **and** 3.10.14 (`-I -B -W error`): 68/68 and 42/42 distinct PASS lines |

---

## 5. The six new `identities.py` pairs (L362–396): genuine, with one limitation

These pairs replace v1's `pair("TT star kernel mass in speed", Q(5,2), (Q(2)+3)/2, …)`, which hard-coded the false width exponent 3.

| Pair (× d ∈ {1/8, 1/27}) | What it computes | Verdict |
|---|---|---|
| "linear turn width squared: reject d^3/\|xi\|" | Exact rational moments ∫q(v/d)v^{1−k}dv (dE = v dv), Var(1/v), width² = 1/(ξ²Var), ratio at d/2 versus d = **1/4** | **Genuine.** The exponent is *derived* from the model, not supplied. Independent mpmath moments agree to 10⁻⁴⁰. The curvature identity −½(\|F\|²)″(0) = ξ²Var(1/v) holds on the *actual* (non-linearized) coherence to 4×10⁻²⁰. Mutating the phase derivative to v⁻³ (the v1 mechanism) makes the pair compute 1/64 and **raise** (b2(d), b3 M6). |
| "Schur scale exponent 3/2 at p=0" | (mass ratio)² × width² ratio = (1/2)⁶ | **Genuine.** Under the cubic mutation the value is (1/2)¹⁰, which equals its altered control, so the pair raises. |
| "linear turn frequency scaling" | width²(3ξ)/width²(ξ) = 1/9 | **Algebraically forced** by the ξ² factor for *any* weight (b2(f)). It checks formula consistency and adds no independent evidence. It is not deceptive: AUDIT.md says "This model tests scaling only". |

- **Further limitation (b2(e)):** the pairs test the phase-derivative power, not the dE = v dv measure. Replacing dE by dv still gives 1/4.
- **No finding code:** the full kernel, the Schur norm and the end-to-end (5.4) estimate are independently confirmed by s2 and s3. AUDIT.md says "Agreement of exponents cannot establish any underlying operator estimate", and the receipt says diagnostics supply no proof inputs.

**Conclusion:** 4 of 6 pairs genuinely test the linear d_v/|ξ| width and reject cubic scaling. 2 of 6 are formula-consistency checks. None encodes a fake tautology of the v1 kind.

---

## 6. Scope alignment and Rung 7

| Claim | main.tex | STATUS | HANDOFF | AUDIT / milestone | Status |
|---|---|---|---|---|---|
| Rung 7 open; no unweighted selection; no open set of launches | Abstract L92–94 ("We do not establish that estimate, selection from the unweighted square integral alone, or convergence on an open set of initial data") | L7 "**Rung 7 remains open.**" | L7 contract "undecided" | milestone summary "Rung 7 remains open."; unfiled; review pending | aligned, **no overclaim** |
| LRG-2 repair: linear width O(d/X), lower cutoff d ≳ X⁻¹, slow part below 2/X | L788–864 | changes table row 1 | step 3 (now correct) | AUDIT "Review of the changes", bullet 1 | aligned |
| LRG-2 propagation fixed | — | row 2 | step 3 | identities.py L362–396 (§5) | aligned |
| ES-1: radial 𝓗 data plus density argument | L223, L2722–2729 | row 3 | — | AUDIT bullet 3 | aligned |
| L²_x force diameter δ^{11/6}; sup δ^{11/15} on the force difference | L77; Cor 15 | rows 4 and 3 of results table | — | milestone `patch.work_done` "weighted late field diameter estimate of order delta^(11/6)" | aligned |
| One common future box assumed; confinement not proved | L106–107, L172 | L52 | L7 | milestone `patch.scope_limits` "One common future box is assumed." | aligned |
| 68 / 42 / 17 inputs; 26 / 72 frozen | compiled | row 5 | Replay | AUDIT table | reproduced |
| v1 review does not cover v2 | — | — | — | milestone note; AUDIT "No earlier proof review transfers" | honest |

---

## 7. Blind versus unblinded

| Item | Blind verdict (frozen 02:56:58Z) | After unblinding | Change |
|---|---|---|---|
| LRG-2 | CLOSED | CLOSED. HANDOFF step 3 and identities.py fixed; AUDIT mechanism matches; guard needles enforce the corrected display | none |
| ES-1 | CLOSED | CLOSED; AUDIT bullet 3 matches | none |
| FS-1 / FS-2 / Cor 15 | No finding | No finding; STATUS rows accurate | none |
| 26 / 72 numbering, no regressions | identical | Identical; guard digest reproduced ×3 | none |
| Counts F/SG/LRG/FS/ES | 0/0/0/0/0 open | 0/0/0/0/0 open | none |
| New in Phase B | — | §5 diagnostic-design observation (2 forced pairs; measure not tested). No finding code. | additive only |

No blind verdict was reversed or weakened by unblinded material.

---

## 8. Hygiene and protocol record

- **Writes.** Only inside this audit directory.
  - Replay, rebuild and mutations ran on copies in `replay/` (`snapA`, `snapB`, `mut/`), with TMPDIR inside the audit directory or the copy.
  - The retained rebuild tree was moved to `replay/B_work_retained/`, outside the snapshot package.
- **Target untouched.** See §9.
- **No git command** was run. No registry, handoff or shared file was touched, and no memory file was written. These follow the user's override of the CLAUDE.md handoff rule.
- **Threads.** Every script ran with the OMP, OPENBLAS, VECLIB, MKL and NUMEXPR thread counts set to 1. Python ran with `-B`, and reproduce.sh/build.sh set these themselves. There is no `__pycache__` anywhere under `recurrence/` newer than the audit start.
- **Phase A reading.**
  - Opened: the full v1→v2 diff and v2 L1–260, 640–899, 1500–1545, 400–430, 2415–2434 and 2645–2779. This covers every changed passage in full plus the Lemma 9 context, Cor 15, the uses of (2.5) and Appendix A.3.
  - Not opened before the freeze: STATUS, HANDOFF, milestone, verify/* and PACKAGE.
  - **Disclosure:** in Phase A I ran `cmp` between my blind compile and the target `paper/main.pdf`. This was a binary comparison only; main.pdf is not an embargoed file, and no text was viewed.
- **`/tmp`.**
  - No audit command wrote to `/tmp`. The session scratchpad is empty, with a pre-audit mtime.
  - **Disclosure:** the Claude Code harness keeps task-output files under `/private/tmp/claude-501/<project>/<session>/tasks/`. For this session these are:
    - `bs2rpxss4.output` (29 bytes). The harness created it because I ran s3 run2 in the background; it holds only the text "exit 1 / [exited with code 0]". All other runs were in the foreground.
    - `bjfygcnx0.output` (1310 bytes, 03:03:06Z), a transient capture of a foreground command's output. The harness had already removed it when I checked.
  - Other `claude-501` session directories and `/private/tmp/zeb_def_ipc_17053` belong to concurrent, unrelated processes (`hashes/TMP_HYGIENE_LISTING.txt`).

---

## 9. Start / end hash table (zero mutation)

The target is `recurrence/frontier_c_poisson_feedback_v2/`. Hashes were pinned at 2026-12-19T02:24:21Z, before any file was opened, and re-verified at 03:03:00Z.

| File | SHA-256 (START = END) | |
|---|---|---|
| HANDOFF.md | `ae4b35340f808f50e63c27db1da799791db0812f866e86bdd7e59256e6fa4e51` | SAME |
| PACKAGE.sha256 | `9c3408293ead94ded9a821c31bcf9f2e3dd0cc10e0201aab6b042438cb6c2777` | SAME |
| STATUS.md | `d11633773b4a1371e319f72da9bb6835b6b23204ffa859fc20ff00c782ed4444` | SAME |
| milestone.json | `5ffc2a6b5c6689746a197148d161af1a912bdc6cb2c0e6e224083b1c71493219` | SAME |
| paper/main.pdf | `64aa66a98e3b59556b580fa5dc0f8e3dab2d3ae7b1ed69cbf443f68522c42be0` | SAME |
| paper/main.tex | `c32cfacce6fbb6fba48e19a4af4ec323c032093d5c4205ca31be21a590896788` | SAME |
| verify/AUDIT.md | `c601b6e44f7fffe06f4abcd98fb880ea6448290d204db1bf6574fa2bea9fa82d` | SAME |
| verify/INPUTS.sha256 | `f0b56663e58d7d966dc6304a5782167e497595232f274bbe5507929ded737970` | SAME |
| verify/build.log | `7f1ed5f493b9e97b0537206411dce5bca9e49eee060bf7ce86dc0cb9b302462a` | SAME |
| verify/build.sh | `b6f8dba9cff9cbc6244536ff7055d21167970f69e31d486d4d1e4416a1a31001` | SAME |
| verify/falsify.log | `011205140be929bfa38c976ace3f10be27f45cce16b120be1e45c883ec16edf1` | SAME |
| verify/falsify.py | `9022fc6c4aa91a57f367102521b9841a7146ec79084bfcadbbec96f55642cef2` | SAME |
| verify/guard.py | `325b604749beec620bbe5be25226c901b33406eaad7ffa48b3714bfd8d8a02bf` | SAME |
| verify/identities.log | `1dbda5368c13602dd477f9b5f0f6104988216c8d425f995d99cf5580ee28a265` | SAME |
| verify/identities.py | `7ab5735f99ea8cdd93bcb0d8c302cffe4a02d2fba6ee292605b8681f84906dfe` | SAME |
| verify/reproduce.sh | `1df78751498269d5aa7d0051ba92b3ae5c09491e6ae80a53fbd051e83f7352e6` | SAME |

- **stat:** 16/16 identical (size and mtime). **Tree:** 19/19 identical (16 files, 3 directories). No hidden entries.
- **Inputs:** 17/17 in place at START and END. The Phase-A siblings (v1 main.tex `a90800e8…`, v1 review `98e2664b…`) are unchanged.
- **Blind tree:** identical to the freeze manifest (44 files; manifest SHA-256 `7d8f41cf…cc0b`).
- **Files:** `hashes/START_{SHA256,STAT,TREE}.txt`, `END_{…}.txt`, `PREUNBLIND_SHA256.txt`, `BLIND_FREEZE_SHA256.txt`, `END_VERIFY.txt` and `FINAL_VERIFY.txt`.

---

## 10. UTC timeline (2026-12-19)

| UTC | Event |
|---|---|
| 02:24:21Z | Audit directory created; 16 target hashes, stat and tree pinned before any file was opened |
| 02:24:31Z | **PHASE A (BLIND) begins.** Phase-A siblings pinned; v1 review read; full v1→v2 diff computed |
| 02:28:55Z | All changed passages and their context read (L1–260, 640–899, 1500–1545, 400–430, 2415–2434, 2645–2779) |
| by 02:46:25Z | s1 (with blind compiles), s2 and s4 complete; s3 run2 launched |
| 02:46–02:56Z | s3 final runs (plummer, polytrope, p2b) and `run_all_blind.sh` (all logs IDENTICAL) |
| 02:56:58Z | **PHASE A FROZEN.** 44 blind files hashed (manifest `7d8f41cf…`); `blind/` set to a-w; target re-hashed (= START) |
| 02:57:04Z | **PHASE B (UNBLIND) begins.** STATUS, HANDOFF, milestone, AUDIT, verify/*, PACKAGE and INPUTS opened |
| 02:58:42Z | 17/17 inputs in place; PACKAGE 15/15 = START; snapshot created |
| 02:58:47–49Z | Replay A `reproduce.sh --with-inputs`: PASS |
| 02:59:53Z | Rebuild B byte-identical |
| 03:00–03:02:22Z | b1 (60/60), b2 (16/16), b3 (9/9), b4 (4/4 transcripts) |
| 03:03:00–18Z | END hashes 16/16, stat 16/16, tree 19/19; inputs 17/17; blind tree = freeze; hygiene listing |
| see `TIMELINE_UTC.log` | This review written; final post-write verification in §12 |

---

## 11. Artifacts in this audit directory

- `blind/` (read-only after the freeze):
  - `NOTES_A.md`, `BLIND_VERDICTS.md`, `DIFF_v1_v2_main.tex.diff`;
  - the s1–s4 scripts and logs, with retained failed-run logs;
  - `s3_explore_turn_slopes.log`;
  - `tex_v1/` and `tex_v2/` (blind compiles of copies);
  - `run_all_blind.sh` and `rerun/`.
- `phaseB/`: `b1_crosscheck.*`, `b2_identities_newpairs.*`, `b3_harness_mutations.*`, `b4_*` and `INPUTS_CHECK_INPLACE_START.txt`.
- `replay/`:
  - `snapA/` (replay snapshot) and `snapB/` (rebuild snapshot);
  - `B_work_retained/` and `mut/` (mutation copies m0–m6);
  - `REPLAY_A_reproduce.log`, `REBUILD_B.log` and `SNAPSHOT_{PRE,POST}_SHA256.txt`.
- `hashes/`: see §9, plus `TMP_HYGIENE_LISTING.txt`.
- `tmp/`: TMPDIR and TeX cache for blind compiles.
- `TIMELINE_UTC.log`: append-only.

---

## 12. Final post-write verification

Run at **2026-12-19T03:06:43Z**, after this report was written. Full output: `hashes/FINAL_VERIFY.txt`.

| Check | Result |
|---|---|
| Target SHA-256 | 16/16 == START |
| Target stat (size, mtime) | 16/16 == START |
| Target tree | 19/19 == START |
| Read-only inputs in place | 17/17 |
| `blind/` versus freeze manifest | 44/44 identical |
| Stray `.replay.*`/`.work` in target | 0 |
| `__pycache__` newer than START anywhere under `recurrence/` | 0 |

The SHA-256 of this report is recorded after the fact in `TIMELINE_UTC.log`, because a file cannot contain its own hash.

*End of report.* **Verdict:** LRG-2 CLOSED · ES-1 CLOSED · FS-1/FS-2 wordings correct · F 0 / SG 0 / LRG 0 / FS 0 / ES 0 open · package reproduces byte for byte · Rung 7 remains open.
