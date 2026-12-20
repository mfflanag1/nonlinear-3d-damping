# Independent blind hostile cross-model audit — Frontier C · Shot 10B

**Target:** `recurrence/frontier_c_alltime_negative_witness/`, "Nonlinear beat clocks in a compact collisionless star" (26 pp.). Produced by Codex, 19 Dec 2026. Audited by Claude (Opus 5.5, Claude Code).
**Audit directory:** `recurrence/independent_audit_frontier_c_shot10b_20261219/`. This is the only place anything was written.
**Window:** 2026-12-19T19:32:46Z → 2026-12-20T01:00Z.

## Verdict

**The paper stands as stated.** There are no fatal errors and no serious gaps. All 15 numbered results and all 43 labeled equations were checked by hand. Six fresh blind numerical suites (T1–T6) passed, including adversarial negative controls. The findings are:

- one local repairable gap (sketch density in the multi-scale Lemmas 3, 7, 8, 9);
- one formal slip (a coercivity bound stated on a space that is too large);
- one editorial slip.

The package replay is fully mechanical-clean:

- 14 + 19 hashes verify;
- both diagnostic logs are byte-identical;
- the final TeX log has 0 warnings;
- the rebuilt 26-page PDF is byte-identical by `cmp`;
- there is no Rung 7 overclaim, and Clauses 6 and 7 are explicitly **Open**.

No blind verdict changed after unblinding.

| F | SG | LRG | FS | ES |
|---|----|-----|----|----|
| **0** | **0** | **1** | **1** | **1** |

Legend, harmonized in Phase B with the sibling report's legend; no recategorization was needed:

- **F**: the result is false, or the proof cannot be repaired along the given lines.
- **SG**: a substantive gap that needs a new idea and could change a statement.
- **LRG**: a standard step written at sketch density, believed correct.
- **FS**: a fixable slip with no effect on any result.
- **ES**: an editorial or scope suggestion.

## Findings

| ID | Cat. | Location | Finding | Effect / repair |
|----|------|----------|---------|-----------------|
| LRG-1 | LRG | Lemmas 3, 7, 8, 9 (lines 348–400, 734–1140) | The multi-scale machinery is written at sketch density. Three analytic sub-bounds are asserted with a sketch: **(a)** the log-kernel density bound behind ‖Uk_l‖₂ ≤ Cl⁻²√log l (Lemma 3); **(b)** ‖1_{J>ρ}J⁻¹∇_nC_*φ‖ ≤ C√log(2/ρ)‖φ‖_H (Lemma 8); **(c)** the C²_n control of the near-identity strain map and of the transported test (8.5) (Lemma 9). Everything checkable was checked and holds: all exponent bookkeeping is exact (T3: δ^{81/200}, δ^{113/200}, v1², v1⁴, Lemma 9 closing powers), and the Lemma 7 symmetric-operator identity ½∂_t(g,Sg) = −Re(g,χBh) + Re(Sg,R) re-derives. | Write out the standard estimates. Nothing found false. AUDIT.md concedes only that "the constants are qualitative". |
| FS-1 | FS | line 285, §3 | "There is γ>0 such that b(V,V) ≥ γ‖V‖²_H" is stated on H = Ḣ¹. Literally it is false on degree 1: the translation mode u0 = U_*′ satisfies (S_1−W)u0 = 0, so b(u0,u0) = 0. The intended restriction to even potentials appears only in the convention two sentences earlier ("Throughout the construction use … even spatial potentials"). AUDIT.md likewise says "simultaneous inversion removes physical translations". | State the bound on the even subspace. No downstream effect: every later use is on even potentials. |
| ES-1 | ES | §10 "Sharpness", line 1466 | "The leading field … has angles λ_iτ by (1.4) and (1.2)", but (1.4) uses ν_iτ = (λ_i − κε²λ_{3−i})τ. Only distinctness of the speeds is used. | Write ν_iτ. |

## Result-by-result verdicts (15 numbered results)

| # | Result | Blind verdict (frozen 00:51:16Z) | Unblinded | Key evidence |
|---|--------|---------------------|-----------|--------------|
| 1 | **Thm 1** Confinement and a shifted clock | VERIFIED (LRG-1 sub-bounds) | confirmed | ν1−ν2 = (λ1−λ2)(1+κε²). T_δ = c0bδ^{-1-2b}log(1/δ). One box E ≤ e_b < 0. Force error c0ε^{3/4}log. Clock: the unshifted fit misses by a full contrast a = δ^{1+b}, the shifted clock is O(aε²) (T2c, T2f, T3). |
| 2 | Lem 2 Strips and charts | VERIFIED | confirmed | Jacobians, near-centre chart, Pohozaev, H strictly decreasing, Binet monotonicity all re-derived. |
| 3 | Lem 3 Angular regularity | VERIFIED (LRG-1a) | confirmed | Green kernel, ∫t k_l = O(l⁻²), W(k_l) ≤ Cl⁻³, (3.5) by Cauchy–Schwarz. |
| 4 | **Lem 4** Spectral separation | VERIFIED | confirmed by exact.py | T1: 1/16 Gram limit, off-diagonal 9.2645e-4. Eigenvalues 1.0000086 and 0.8999914 (×L0). sup_{l≥4} l‖G_l‖ = 0.625L0 < 0.7L0. Even 4 ≤ l ≤ 2000 have norm < 1.001. Radial overlaps (0.0083, 0.99997) ≠ 0. |
| 5 | **Prop 5** Residual and distributions | VERIFIED | confirmed by exact.py | All orders re-derived. Projection 4/7. GB2 = GB4 = 0. B2 has zero beat average. η_i = −κλ_{3−i}, κ = (4/7)∫u1²u2²J⁻² > 0 (T2b symbolic, T2c numeric). |
| 6 | **Thm 6** Quadratic correction | VERIFIED | confirmed | (6.5) E′ ≤ Cε²E + Cε⁵√E closes to ε^{11/4} iff Cc0 < 1/8. Negative controls fail as predicted (T3). |
| 7 | Lem 7 Signed block estimate | VERIFIED (LRG-1) | confirmed | Exponents exact (T3). Symmetric-operator identity re-derived. |
| 8 | Lem 8 Budget for the transported test | VERIFIED (LRG-1b) | confirmed | Energy–Casimir cost, polarization and completed square re-derived. |
| 9 | Lem 9 Cancellation of first-order strain | VERIFIED (LRG-1c) | confirmed | R0 = C exp(Cε²S) is not compounded per block. Positive powers for small b (T3). |
| 10 | Lem 10 Two-time Newton bound | VERIFIED | confirmed | Dyadic volume sum and ∬(d′+\|t−s\|)⁻¹ re-derived. |
| 11 | **Thm 11** Swept actions | VERIFIED | confirmed by numeric.py | Hand: D_h, corrector parity, ∫Q∂_τb = 0, crossing argument, analytic continuation. T5: s_*, area densities π/2π, s_τ = −s_e⟨W_τ⟩, plateau Q+H = O(y⁻²), and the flat / filament / log-blow-up mechanism. |
| 12 | **Thm 12** All-index band overlap | VERIFIED | confirmed by exact.py + numeric.py | T4a: exact Bernstein identity. T4: actual Lane–Emden polytropes p ∈ [2.51, 4.9], all degrees and fixed m. Negative controls are gapped. |
| 13 | Prop 13 Required nonlinear trace | VERIFIED | confirmed | ξ_{−1,2} = 2αJ with α > 0. Abel inversion. Cubic resonant density. |
| 14 | **Thm 14** Area obstruction | VERIFIED | confirmed by exact.py + numeric.py | Hand: grid, heights, Jordan cases, counting, FTC, Chebyshev, Hölder. T6: area preservation, Jordan step with controls, exponent −(1−1/p′), and the p′ = 1 control. |
| 15 | **Cor 15** Two clusters | VERIFIED | confirmed | Weak convergence plus equal norm gives strong convergence. Action-law version. T6 phase-mixing negative control. |

**Labeled equations.** All 43 are **OK**. They are (1.1)–(1.5), (2.1)–(2.2), (3.1)–(3.5), (4.1), (5.1)–(5.4), (6.1)–(6.5), (7.1)–(7.9), (8.1)–(8.6), (10.1)–(10.3), (11.1)–(11.2) and (12.1). Per-label verdicts are in `blind/BLIND_VERDICTS.md`; the label → number map is in `blind/logs/eqnum_map.log`. Notes:

- (1.4) is conservative: (8.6) gives ε^{11/4} rather than ε^{5/2}.
- (5.2) gives κ > 0.
- (7.8) carries the √log sketch (LRG-1b).
- (10.2) uses the sign convention w = −F_*′ consistently.

## The four pillars

**(a) Theorem 1, Lemmas 4–9, Proposition 5, Theorem 6: VERIFIED** (caveat LRG-1).

- **Gram matrix.** The two quadrupole eigenvalues are separated through the limit (20p_l²/(2l+1))[[1, √.9·16^{-l-1/2}], [·, .9]].
- **Odd correction.** B2 = −(2u1u2/J)z(1−z²)cos(2θ2−2θ1) has zero beat average and GB2 = 0. The ε³ solvability condition forces η_i = −κλ_{3−i}.
- **Toy numerics (T2c).** In a three-label toy of the slow equation Ȧ = [A,GA], three-term extrapolation gives η1 = −0.726942 (prediction −0.726992) and η2 = −0.807743 (prediction −0.807769). The beat coefficient is 0.808011 against κ = 0.807769 > 0.
- **Preparation dependence (negative control).** With B2 omitted, the toy's beat coefficient becomes −12.19. The cubic shift depends on the prepared odd part, which is exactly how the paper scopes the claim.
- **Dephasing clock (T2f, dt = .025).** At ε = .03, .04, .05 the shifted-clock force is F(τ_j) = 0.171, 0.297, 0.446 against 1 for the unshifted fit. The deviation is O(ε²), with constant ≈180–190 in toy units (∝ 1/(λ1−λ2)).
- **Bootstrap (T3).** The (6.5) ODE closes with exponent 2.83–2.90 > 2.75 for Cc0 ≤ 1/8. With Cc0 = 1 the exponent drops to 2.5. An unsharpened ε⁶τ term gives ≈2.0. Direct Gronwall blows up (r_e ~ 1e4–1e175).
- **Exact identities.** These hold exactly: δ²εT_δ = c0bδ^{1−b}log, T_δδε^{11/4} = c0ε^{3/4}log(1/ε), and δ^{-1-2b} = a^{-(1+2b)/(1+b)}.

**(b) Theorem 11: VERIFIED.**

- **Exact checks (T5).** s(e_sep) = s_* to 1e-31. The area densities are π per passing graph and 2π per libration, and the two conventions agree at the saddle. s_τ\|_e = −s_e⟨W_τ⟩_e holds with C, A and β all moving.
- **Plateau.** The smooth plateau is a valid test profile: Q+H = ⟨W²⟩/(4e) + O(e⁻²), with ratio 1.000001 at e = 320. With C ≠ 0 the decay fails, which is why ∫W dφ = 0 is needed.
- **Reduced-dynamics test.** In a reduced Liouville model of the swept pendulum:
  - a profile flat on the swept range stays exactly flat;
  - profiles that differ on the two passing graphs filament (TV 2.86 → 9.56 as ε goes .02 → .005), while the no-sweep control stays at 1.0213;
  - a symmetric non-flat profile converges to G(s), and |Q_y| grows like log(1/d) at the instantaneous separatrix, at 0.3840 per decade exactly as predicted.

  This is the paper's crossing argument. The no-sweep control gives |Q_y| = α0y exactly.

**(c) Theorem 12 and Proposition 13: VERIFIED for every l ≥ 2, every p = k + 3/2 ∈ (5/2, 5), and every fixed magnetic order.**

- **Barrier (T4a).** The barrier identity is exact. Its coefficients (37538, 701577, 637097, 43630, 14102, 108865, 719) equal exact.py's "circle residual" verbatim.
- **Polytropes (T4).** On actual Lane–Emden polytropes:
  - H < B0, H_c < 59/76, P_c/P_* < e^{-5/9}, Q_c < 4/3, and Δ ∈ [π, 2π);
  - the frequency map tends to the corners;
  - there are no gaps in the dipole band above w1, in any even degree, or in any odd degree;
  - the fixed-m frame coefficients are nonzero iff l−j is even.
- **Negative controls.** The homogeneous sphere is gapped in every degree. At p = 1, 1.5, 2 and 2.4 the corner overlap fails *and* the actual even-l bands are gapped; at p = 2.4 the gap is (0.3117, 0.3504)P_*.
- **Proposition 13.** α > 0, and the Abel identity holds.

**(d) Theorem 14 and Corollary 15: VERIFIED.** The bound is ‖∇f‖_{p′} ≥ c_{p′}(d1²+d2²)^{-(1−1/p′)} for 1 < p′ ≤ ∞, with no hypothesis on intermediate visits. T6 checked:

- **Phase measure.** 8π²j dj dr dv_r by Monte Carlo (1.4767 ± .0048 against 1.4804); a measure without the j weight is rejected.
- **Chart identities.** dI_P/dE = T/2π and the Kepler tail.
- **Area preservation.** The reduced fixed-j map of time-dependent Plummer forcing preserves enclosed area to 6e-8; adding friction contracts it by e^{-γT}.
- **Equal-area / Jordan step.** It survived 1500 random area-preserving maps and 4000 adversarial thin ellipses. Removing the exact central grid value, or widening one gap beyond the source area, removes the contradiction. Both conditions are therefore needed, matching exact.py's "deleting the equal-area probe permits strict nesting".
- **FTC step.** 3912 bad circles with 0 failures.
- **Height-moment check (Corollary 15).** A phase-mixing flow keeps ∫f² and the action law and converges weakly, but ‖f−f̄‖² = ‖f0‖² − ‖f̄‖² = 0.0783 for all t. When the squared-height equality fails, d does not go to 0, so the corollary's hypothesis is necessary. The equilibrium control gives d = 0.
- **Exponent.** The filament family attains the exponent −(1−1/p′) exactly; at p′ = 1 it is 0, so there is no blowup there.

## Phase B — unblinded replay

Everything below was run in the isolated mirror `replay/recurrence/…`: 15 package files plus the 19 inputs at their relative paths, 34 files in all. The originals were only read (`cp -p`, `shasum`, `grep`).

| Check | Result |
|-------|--------|
| Toolchain vs AUDIT.md | Python **3.15.0** (`/opt/homebrew/bin` first on PATH), pdfTeX **1.40.29** (TeX Live 2026), Poppler **26.02.0**. Matches. |
| PACKAGE.sha256 (14) | **14/14 OK** on the originals and the copy. Closed inventory: 15 files, dirs `paper`, `verify`. |
| INPUTS.sha256 (19) | **19/19 OK** on the originals, on the copy, and again at END. The full contract line 3 is present verbatim in both main.tex and STATUS.md. |
| Receipt | `milestone.json` is unfiled, review pending, base_revision 0; its 13 evidence hashes equal the manifest. |
| `sh verify/reproduce.sh --with-inputs` | **exit 0** (00:53:06–00:53:08Z). Output: "Byte-identical PDF. Rendered 26 pages. Checked 15 results, 43 labeled equations. Mechanical checks passed." |
| Standalone `sh verify/reproduce.sh` | exit 0, same checks without inputs. |
| Diagnostics | `exact.py` and `numeric.py` rerun under Python 3.15.0 `-I -B -W error`: stdout byte-identical to `exact.log` and `numeric.log` (copy and original), empty stderr. |
| Final TeX warnings | **0** in the final `main.log` (independent rebuild; pass 1 has the usual 135 first-pass undefined references; passes 2 and 3 have 0). |
| PDF | Independent rebuild via `verify/build.sh`: `cmp` **identical** to the original `paper/main.pdf` (SHA-256 `a1766522…1851`, 510364 bytes). **26 pages**, letter. |
| Stray files | None. No `.replay.*`, `.build`, `.work` or `__pycache__` was left (`.build` was removed after the cmp). The replay root contains exactly the package. |
| Rung 7 | Clauses **6 and 7 are Open** in both the paper's §13 table and STATUS.md. "Rung 7 remains open" appears in main.tex, AUDIT.md and milestone.json, and "**Rung 7 remains OPEN**" in STATUS.md, which adds "There is no all-time negative witness". HANDOFF says "The fixed-launch decision is open". **No overclaim.** The directory name `…alltime_negative_witness` is a lane label only. |

## Blind vs unblinded diff

| Item | Blind (frozen) | Unblinded package | Agreement |
|------|----------------|-------------------|-----------|
| Defects | 0/0/1/1/1 (LRG-1, FS-1, ES-1) | STATUS, HANDOFF and AUDIT list none. AUDIT concedes "constants are qualitative" (Lemmas 8–9). | Blind-only findings. None is contradicted. |
| κ, shifts | 3-label toy: κ = 0.807769; η matches −κλ_{3−i} to 5e-5 | exact.py 2-label: κ = 208/4375, shifts (−936/21875, −208/4375) = (−κλ2, −κλ1). Residual zero through order 4, nonzero at order 5. | Same structure. Independent models. |
| Clock | Dynamical: F(τ_j) = O(ε²), the unshifted fit misses fully | Formula-level: \|cos(πj(1+shift))\| < 1e-3 at j = round(1/(2κε²)) | Consistent. Blind adds dynamics. |
| Bootstrap | ε^{3/4}log, Cc0 < 1/8. Unsharpened and Gronwall controls fail. | "time-integrated error has exponent 3/4. Dropping the odd layer leaves 0" | Consistent. |
| Gram / tail | l ≤ 2000, sup 0.625 | 41 even-degree checks (l ≤ 84), bound 5/8 | Consistent. |
| Barrier | Exact identity, a_3 perturbation fails | Identical coefficients, numerator 58 rejected | Identical. |
| H_c, P_c/P_* | p = 3: 0.43202 / 0.33872. p = 4: 0.04718 / 0.11204 | 0.4320250 / 0.3387224 and 0.0471804 / 0.1120379 | 5-digit agreement. |
| Threshold | p* ≈ 2.49378 (H_c = 7/9). Margin at p = 2.51: 0.0063P_* | Margin 4−3√(1+H) = 0.00525 at p = 2.5. H = 0.8 rejected as loose. | Consistent. p* is blind-only (R4). |
| Separatrix action slope | ln10/(2π) = 0.3665 per decade | Increments 0.3726, 0.3675, 0.3666, 0.3665 | Identical asymptotics. |
| Arc grid | Exact central value and spacing are necessary | "Deleting the equal-area probe permits strict nesting" | Identical. |
| Gradient exponent | −(1−1/p′) attained; p′ = 1 gives 0 | Trough: L² derivative ∝ w^{-1/2}, sqrt(err)·norm constant | Consistent (p′ = 2). |
| Cor 15 norm equality | Phase-mixing control: deficit 0.0783 ⇒ d ↛ 0 | AUDIT: "Equality of squared heights is needed for weak visits" | Consistent. Blind adds a numerical control. |
| Rung 7 | Clauses 6–7 Open (main.tex) | Same in all documents | Identical. |

No blind verdict was revised. The legend needed no remapping.

## Remarks (not findings)

- **R1.** Theorem 1 states Cδε^{5/2} while (8.6) gives Cδε^{11/4}. This is conservative.
- **R2.** The cubic shift requires the prepared zero-beat-average B2. HANDOFF says the clock for Release 44's exact launch was not recalculated, which is consistent.
- **R3.** "For small δ" is honest but extremely asymptotic:
  - clock-inside-S needs log(1/ε) ≥ P0/(2κc0), ≈ 194 at c0 = .1 in toy units;
  - the energy-drift bound peaks near δ ~ 1e-114 for b = .01;
  - the O(ε²) clock constant is large.

  STATUS says the admissible b is existential, which is consistent.
- **R4.** Theorem 12's corner condition is near-sharp. The threshold is p* ≈ 2.49378, just below the contract's 5/2. For p ≤ 2.4 the true bands are gapped. The theorem's range is correct.
- **R5.** In Theorem 14, the first-gap grid condition is redundant given the exact central value. The I0/3 and I0/2 spacings are deliberate slack.
- **R6.** The application to Shot 7 v2 needs only that one member of each pair has nonzero action slope on the patch. Shot 7 v2's STATUS notes its harmonic member is flat on the rectangle, so the roles must be chosen accordingly. Theorem 14 itself does not depend on Shot 7's existence argument; AUDIT.md says the same.

## UTC timeline

| UTC | Event |
|-----|-------|
| 2026-12-19T19:32:46Z | First audit command: audit directory and environment (TMPDIR/TMPPREFIX inside the audit dir, single-threaded). |
| 19:33:01Z | START pinned: SHA-256, stat and dirstat of 15 files and 3 directories; /private/tmp snapshot (no `zsh*`). |
| 19:33Z–20:14Z | Phase A blind read of `paper/main.tex` only, in 8 chunks of ~250 lines, with notes appended after each chunk. |
| 20:14:21Z | T1 Lemma 4 Gram: ALL PASS. |
| 20:21Z–20:59:21Z | T2a–T2f κ, cubic shift and clock. T2c ALL PASS at 20:37:23Z; T2f ALL PASS at 20:59:21Z. Harness runs archived. |
| 21:01:48Z | T3 bootstrap and exponents: ALL PASS. |
| 21:05:33Z | T4a barrier identity: ALL PASS. |
| 21:07:57Z–21:14:27Z | T4 Lane–Emden bands, runs 1–3, with a near-circular quadrature fix: ALL PASS. |
| 23:53:30Z–00:12:28Z | T5 swept actions, runs 1–3: ALL PASS. |
| 00:45:06Z–00:46:34Z | T6 visits and L^p′, runs 1–2: ALL PASS. |
| 00:48:23Z | Equation-number map (43 labels). |
| 00:50:09Z / 00:51:08Z | Final BLIND_NOTES.md append / BLIND_VERDICTS.md written. |
| **00:51:16Z** | **BLIND FREEZE.** 50 files of `blind/` hashed into `hashes/BLIND_FREEZE_SHA256.txt` (the file's own SHA-256 is `81345c61a7ec454a86183a9fc148d6eb2a9b6ea5a8c71b0d3396393578738a8c`). |
| 00:51:20Z | Phase B starts: STATUS, HANDOFF, milestone, AUDIT, verify/*, PACKAGE and INPUTS read. |
| ~00:52Z | 14 + 19 hashes verified on the originals; replay mirror built (34 files). |
| 00:53:06Z–00:53:08Z | `sh verify/reproduce.sh --with-inputs`: PASS. |
| 00:53:34Z / 00:53:46Z | Independent rebuild (cmp identical, 0 warnings, 26 pages) / diagnostics rerun and standalone replay: PASS. |
| ~00:54Z–00:56Z | Rung 7 and Clause 6–7 audit; legend harmonization; Shot 7 v2 STATUS checked in the replay copy. |
| 00:56:33Z | END pinned: identical to START; 19 inputs re-verified; /private/tmp has no `zsh*`. |
| ~00:57Z–01:00:05Z | This report written. A final re-hash at 01:00:11Z still matches END = START. |

## Start / end hash table (all 15 target files; START 2026-12-19T19:33:01Z, END 2026-12-20T00:56:33Z)

| File | SHA-256 (START = END) | Status | Size (B) | mtime (UTC) |
|------|------------------------|--------|----------|-------------|
| `HANDOFF.md` | `d47a52aecd7b346dcecad8c05f337e35f3da4b1919130c0696f0c3f57599d4ab` | identical | 4932 | 2026-12-19T18:56:19Z |
| `PACKAGE.sha256` | `bb231f9d9e657a01539407db406fe222794dfb5153be5292e97fadde4a226927` | identical | 1150 | 2026-12-19T18:58:51Z |
| `STATUS.md` | `2ac6495bd4a6f59abf4ede806b9e7d5398dd2b0a5e029ceb4abe789cff0fe721` | identical | 6598 | 2026-12-19T18:55:46Z |
| `milestone.json` | `0782bba6e32da64225cbde0b4fc56d2ca78d779bc7624a4848b9fc8e3360984c` | identical | 5662 | 2026-12-19T18:58:51Z |
| `paper/main.pdf` | `a17665229e1627a66227229c0ae6c891d92488d530ae6af323d500f217101851` | identical | 510364 | 2026-12-19T18:54:41Z |
| `paper/main.tex` | `4cd51d70d6a85fab1e96603c6245d4091101209e52c059c1d0297f9f4a14aaae` | identical | 95301 | 2026-12-19T18:53:23Z |
| `verify/AUDIT.md` | `11fd820cbbdf9396114be68d21700e0ec49beb3f08170cc6fc115623b482c68c` | identical | 10795 | 2026-12-19T18:58:51Z |
| `verify/INPUTS.sha256` | `063a1041f4cc99501b8737b3ae1e4bd2949c975800fe046d4e4e95961c866920` | identical | 2084 | 2026-12-19T18:53:42Z |
| `verify/build.sh` | `b1055a6cb29e14ead63c90ca5d5f16683159e81b86ffea68472494da327bced2` | identical | 938 | 2026-12-19T18:48:59Z |
| `verify/exact.log` | `2c9081c2f456a250a6c373c118f8975610450d92a589aed6a127963df806bff7` | identical | 817 | 2026-12-19T18:56:36Z |
| `verify/exact.py` | `0471ee082671285dc977e58a02bf3fd43d0e79f39de90b876fc594b8551411d6` | identical | 7788 | 2026-12-19T18:56:36Z |
| `verify/numeric.log` | `e14aa78e00e53220ec492fbfa6c1594f0e196776c73e44a6d716027cba7f2b40` | identical | 1707 | 2026-12-19T18:54:41Z |
| `verify/numeric.py` | `f7258ff275b34451d9fce2d1fc7264b053b2f25f30b67d70195c13454d297beb` | identical | 4533 | 2026-12-19T18:51:28Z |
| `verify/replay.py` | `fde82b3531e77e3082de6ffaac1e47cbfd141675e5a5c77e7e7ad7bb2f83394a` | identical | 6583 | 2026-12-19T18:54:49Z |
| `verify/reproduce.sh` | `b3430d608321043e7029fc9333826693c96ee2a6507a26274c378d96d2e7edb8` | identical | 456 | 2026-12-19T18:54:40Z |

START vs END matched on all 15 hashes, all 15 stat rows and all 3 directory rows. The stat rows cover size, nanosecond mtime, mode and inode; the directory rows cover mtime and mode. The full rows are in `hashes/START_*.txt` and `hashes/END_*.txt`. None of the 9 input directories, nor the target, has any path modified since START.

## Protocol compliance

**Read-only and git**

- **Zero git commands.**
- No shared registry, handoff, receipt or memory was updated. The CLAUDE.md handoff instruction was overridden as requested.
- The target and all sibling directories were read-only throughout. Concurrent sessions changed 1786 unrelated paths elsewhere in the tree; none is in the target or its inputs, and none was written by this audit.

**Temporary files and scripts**

- Nothing was written to /tmp. TMPDIR and TMPPREFIX pointed into `tmp/`, which ended empty.
- No here-docs were used. All scripts were created with the Write tool.
- One `diff <(…)` process substitution was used at END; it uses /dev/fd, and no `/tmp/zsh*` exists.
- Five `zeb_def_ipc_*` sockets appeared in /private/tmp at roughly hourly marks from an outside process. This audit creates no sockets.

**Blind discipline and runs**

- During Phase A only `paper/main.tex` was opened, read in ~250-line chunks, with notes appended after each chunk.
- The Phase B legend grep of the sibling report incidentally printed one non-legend table row of that report. It concerns a different paper and was not used.
- All scripts ran serially in the foreground under `python3 -B` with OMP/OPENBLAS/VECLIB/MKL/NUMEXPR threads set to 1, and every run was logged.
- Superseded harness runs are archived, not deleted (`*_runN_*`). The harness failures were mine, and each fix is described in `blind/BLIND_NOTES.md`:
  - T2: RK4 amplitude damping; tolerance;
  - T3: vacuous sweep;
  - T4: quadrature at turning points;
  - T5: reference precision, a mislocated slope hypothesis, a control energy;
  - T6: polygon chord, boundary-cell tolerance.

## Artifact index

| Path | Contents |
|------|----------|
| `blind/BLIND_NOTES.md` | Chunk notes 1–8, cross-cutting issues, numerical results, reassessment |
| `blind/BLIND_VERDICTS.md` | Frozen blind verdicts: 15 results, 43 equations |
| `blind/scripts/`, `blind/logs/` | T1–T6, `toyslow.py`, `t4lib.py`, `eqnum_map.py`, debug scripts and archived runs |
| `hashes/` | START/END SHA-256, stat and dirstat; BLIND_FREEZE SHA-256 and timestamp; /tmp snapshots; phase timestamps |
| `unblinded/` | Replay logs (with inputs, standalone), independent build log, rebuilt final TeX log, pdfinfo, text, diagnostic reruns, hash-check transcripts |
| `replay/recurrence/` | Isolated mirror: package plus 19 inputs at their relative paths |
