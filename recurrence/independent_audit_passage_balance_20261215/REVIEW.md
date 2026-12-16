# Independent adversarial proof audit: passage_balance ("What a stellar energy record requires")

Date: 2026-12-15 local (2026-12-16 UTC). Auditor and signatory of every verdict below: **Claude Opus 5.5 (Claude Code)**.
The audit ran as one sequential session with no subagents, no network, no git, no registry and no publication.

Target: `recurrence/passage_balance/passage-balance-review.zip`, pinned SHA-256
`fee876e6bc59b9b2e28dcd147a9c6191487bed77a363c39c83161bc18ab0c926`.
It was checked at the start (MATCH, 2026-12-16T01:39:30Z) and at the end (see §1).

Verdict vocabulary, and only this: `holds` | `holds conditional on named input` | `repairable gap` | `major gap` | `false` | `unchecked`.
Line numbers are those of the archived `paper/main.tex` (2539 lines). `[pw]` means the bundled `inputs/passages.tex`.
Printed numbering was confirmed from `paper/main.pdf`:

| Result | Label | Line |
|---|---|---|
| Lemma 1 | cubic | l.163 |
| Lemma 2 | outside | l.206 |
| Lemma 3 | fastcount | l.334 |
| Thm 4 | collapse | l.501 |
| Thm 5 | comb | l.756 |
| Thm 8 | example | l.1102 |
| Lemma 9 | gap | l.1170 |
| Thm 10 | Lp | l.1891 |
| Cor 11 | matched | l.1996 |
| Thm 12 | long | l.2113 |
| Cor 13 | derivtest | l.2389 |

The requested equations sit at these lines: (33) gram l.1411, (38) gd l.1565, (42) impulse l.1713, (43) approx l.1760, (45) signcoef l.1831, (56) av1 l.2237, (57) av2 l.2240.

**Summary.**
* I found nothing `false`, no `major gap` and no `repairable gap` in the requested targets.
* **Self-consistent construction.** Theorem 8 `holds`, with (32), (33), (35)–(38), (41)–(45) and the bootstrap. Its secondary common-phase clause `holds conditional on named input` (20) of Theorem 5, which is outside the requested scope.
* **Coercivity.** Lemma 9 `holds`.
* **Sharp work.** Theorem 10 and Corollary 11 `hold`.
* **Theorem 12, separated by input.** The (56) version (separations N^{5/6}) `holds` and uses only this paper's §§1–4 together with Lemma 3's method. The (57) upgrade (separation N, the (N/p)²-pair count) `holds conditional on named input` [pw, Lemma 5]. That lemma rests on [pw, Lemmas 3–4], and [pw, Lemma 4] is itself a rescaling of [win, Lemma 3], which is not in the archive.
* Corollary 13 `holds` as stated, with the same split: the (57) length is conditional on the same input.
* **Repairs.** None is required for correctness. §6 lists optional clarifications. The strongest surviving scope is in §7.

---

## 1. Integrity, isolation and hygiene

| Item | Result | Evidence |
|---|---|---|
| Archive hash, start | MATCH `fee876e6…0c926`, 2026-12-16T01:39:30Z | `logs/sha_start.log` |
| Archive hash, end | MATCH `fee876e6…0c926`, 2026-12-16T03:22:59Z | `logs/sha_end.log` |
| Working copy | `copy/passage-balance-review.zip`, extracted to `extract/`; the original archive was only hashed | this directory |
| Shipped manifests, start and end | `PACKAGE.sha256` exit 0, `verify/SHA256SUMS` exit 0 (35 OK) at both times | `logs/manifests.log` |
| Read-only extraction | 0 writable files and 0 symlinks, at start and at end | `logs/manifests.log` |
| Shipped reproduction | Disposable copy `repro/recurrence/passage_balance`; its scratch fell in `repro/recurrence/work/passage_balance/check.pzQ4AZM6`, inside this directory. TEXMFVAR, TEXMFCACHE and TMPDIR were under `tmp/`. Final line: `PASS passage balance pins, 9 byte-exact logs, 4 warning-free PDF text matches`, exit 0, 01:56:38Z–01:57:02Z | `logs/repro.log`, `tmp/run_repro.sh` |
| Outside state | Before the reproduction, the real `recurrence/work/passage_balance` had mtime 2026-12-15T19:41:00 and 48 entries, and `~/Library/texlive` was absent. At the end both were identical. No file under `recurrence/passage_balance`, `recurrence/work/passage_balance` or the `recurrence/` top level is newer than `sha_start.log`. | `logs/outside_state_before_repro.log`, `logs/manifests.log` (end block) |
| Writes | Only inside `recurrence/independent_audit_passage_balance_20261215/`. No git, registry, publication or subagent. `recurrence/return_correlation` was not read for this audit. | — |
| Interpreter and environment | `nice -n 10 /Users/maxf/miniforge3/bin/python3 -B -I`, with `PYTHONDONTWRITEBYTECODE=1`, the OPENBLAS/OMP/MKL/VECLIB/NUMEXPR thread counts all set to 1, and TMPDIR under `tmp/` | run lines in the logs; `*.time` files |
| Serial runs, one exception | All runs were serial except one. `pb_bookkeeping.py` (under 1 s, run twice) ran while the first `pb_free_packets.py` run was in progress. That first run was then stopped by me at 02:11:31Z, at 10.9 GB RSS, before completion, and its partial log is kept. The valid `pb_free_packets` run (02:12:06–02:57:40Z, 2733.7 s, max RSS 10.8 GB) overlapped only the start-up steps of the separate return_correlation audit at 02:31–02:54Z: copy, hash, unzip, manifest check and two `pdftotext` extractions, each a few seconds. No other computation overlapped it. Every later run was solo (start and end times are the log timestamps). | `logs/pb_free_packets.run1_stopped.log`, `logs/pb_free_packets.time` |
| Processes | I stopped only my own process (the first free-packets run). | — |

**Blind order.**
* I read `paper/main.tex` in full first.
* Before that I opened only `verify/reproduce.sh`. I also scanned `verify/*.py` imports and I/O calls, for isolation only: they write to stdout only and make no network or file calls.
* I made my analytic re-derivations, and wrote the tests in `tests/`, before opening `STATUS.md`, `HANDOFF.md`, `DEPENDENCIES.md`, `notes/CONTRACT.md` and `verify/AUDIT.md`. I opened those afterwards, only to compare scope.
* I did not read `verify/*.py` beyond the isolation scan, and no author script was used as a source for any test.
* For this audit, `recurrence/return_correlation` (the successor) was neither read nor listed, and neither were any other recurrence directories or prior audits. All verdicts above were drafted before the successor was touched. After a later, separate request from the user, the successor's pinned archive was audited on its own in `recurrence/independent_audit_return_correlation_20261215/`. Nothing from it was used here. The only later additions are the §1–§2 tables, the end checks and the note on the (33) constant in §3. All three come from this audit's own logs.

**No numerical evidence enters a verdict as proof.** The tests in §2 are falsification attempts. Each one has negative controls that must fail.

---

## 2. Independent tests (`tests/`, logs in `logs/`)

Every script is the auditor's own; no author script was imported or copied. Each run's log is kept, failed runs included.

| Script | Target | Final result | Key numbers | Failing controls (must fail, and did) |
|---|---|---|---|---|
| `pb_bookkeeping.py` | Exponents of Lemma 3, Thm 8 (32)–(45), Thm 10 ν_p and p=6, (47)–(48), (53)–(57), Thm 12 counts | **49 PASS, 0 FAIL**, under 1 s | Exact rationals. Every Lemma 3 exponent > 1/125. The p=6 boundary B > 2+q/2 holds with equality. | R=d instead of d^{1−η} loses the child exponent. The p>6 shell sum diverges. (56) at p≍1/d diverges. |
| `pb_free_packets.py` | Lane–Emden k=3/2 kernel, (45) sign coefficient, Cor 11, free-packet visits, (C3) variance | **15 PASS, 0 FAIL**, 2733.7 s, 10.8 GB | ξ₁ = 6.896848619. Kernel relative error 2.03e-4. c_d = 4.4e-5, constant in d (relative changes 3e-5…2.2e-3). max\|m\|/d³ = 7.1557e-5 uniform. ‖F‖/d^{5/2} ≈ 2.66e-5. D²/(n d⁶) = 5.07–5.12e-9, independent of n. u₂/d³ ≈ 1.15e-5, u₄/d^{11/4} ≈ 1.50e-5. | Reversed-root kernel (error 0.121). Shifted packets (slope 2.00). Miss ratio 0.003. Even packets grow ×4.00 in n. |
| `pb_gram.py` | (33) gram: ‖Gram‖ ≤ C(1+log 2J′)/R² and its off-diagonal mechanism C/(R²\|j′−l\|) | **5 PASS, 0 FAIL** (v4), 75 s | Normalised norm ≤ 0.80 over R ∈ [0.02, 0.7] and J′ ∈ [4, 1024]. For fixed energy pairs, P = \|G_ab\|R²Δ stays flat over three decades past onset: late/early ratios 0.85–1.20, overall max 7.56. | Energy-independent phase grows by ≈1e4 over 4 decades. Coherent rows grow ×3.3–3.4 from J′=256 to 1024. |
| `pb_lemma9.py` | Lemma 9: q_* ≤ 3/4, K identity, \|p−f_*\|² ≤ 2a_max K_z, Hamiltonian expansion, interior and vacuum-edge cases, k = 1, 2, 3 | **80 PASS, 0 FAIL** (v3), 179 s | Coercivity ratios 0.0005–0.0157 (bound q_* = 0.75). The pointwise ratio max is 0.999999999999998 after a 40-digit recheck of every GL64 point above 1 (≈2000 per case, 0 violations). | A non-area-preserving map breaks (i) by >100×. a_min in place of a_max violates (ii) at 1.5–1.6e5 points. An inverted profile gives K < 0. |
| `pb_lemma9_diag.py` | Diagnosis of the run-1 (ii) failures | **PASS**, exit 0 | Worst ratio: 1.9e280 in closed form, 1.000033 with GL64, 0.999999999997672 at 40 digits | — |
| `pb_pairs.py` | Thm 12 free replacement (pair integral ≲ d²/l); Cor 13 substitution and \|pair\| ≤ C d² R(c) | **12 PASS, 0 FAIL** (v2), 9 s | l·\|I\|/d² ≤ 1.3e-6 for l ∈ [10, 1e4] at d = 0.02 and 0.005. The decomposition matches to relative 6.2e-8. Free c=1/l gives l·R = 3.98. | Even packets: \|I\|/d² = 0.11–0.14 with no decay. Rigid rotation: \|I\|/d = 0.0366 at both d, with no decay. |

**Failed runs, diagnoses and redesigns.** Every failed run below was a defect in my test, not in the paper. The changes are commented in the code, and the old logs are kept.
1. **`pb_bookkeeping.run1_testdesign_fail.log` (44 PASS, 2 FAIL).** The p<6 boundedness check and the p>6 divergence control compared raw values at finite u. v2 uses log-space slopes.
2. **`pb_gram.run1_testdesign_fail.log` (2 PASS, 3 FAIL)** used J′ ≤ 256 with arbitrary thresholds.
   * Over [R, 2R] the phase difference of rows j′, l changes by ≈ x²R\|j′−l\|/w³ per unit of index. Below the onset the block is coherent, with norm ≈ (rows)/(4R) ≤ C/R², which is consistent with (33).
   * v2 (`pb_gram.run2_testdesign_fail.log`, 3 PASS, 2 FAIL) extended to J′ = 1024. It saw the normalised norm still rising (×1.2–1.5) and the off-diagonal max C rising (×1.3).
   * v3 computed the onset index separation n_on(E). It reaches 2462 at R = 0.1 near the energy ceiling, so J′ ≤ 1024 is pre-asymptotic for those rows.
   * v3 replaced the band test with a fixed-energy-pair test out to 1000× the onset frequency. Run 3 (`pb_gram.run3_interp_bug.log`) was invalid: I had interpolated x(E) on a descending grid, which gave Δ = 0 and NaN. v4 fixed this and raised the sampling to 10 per decade before any valid data. It passes.
   * The redesign followed the data. I state it here, with the physical reason that I computed and logged.
3. **`pb_lemma9.run1_testdesign_fail.log` (62 PASS, 18 FAIL)**, all in check (ii). This was catastrophic cancellation in my closed form for K_z near E = E_in. The diagnostic gave 0.999999999997672 at 40 digits.
   * Run 2 (`pb_lemma9.run2_testdesign_fail.log`, same 18 FAILs, max 1.000000000998) rechecked only ratios above 1+1e-9 and left float noise in (1, 1+1e-9). v3 rechecks every point above 1, and passes.
   * The bound itself has a two-line proof: with B(v) = ∫_{E_in}^v a_*, B′ ≤ a_max, so K_z = ∫B ≥ B²/(2a_max).
4. **`pb_pairs.run1_testdesign_fail.log` (9 PASS, 2 FAIL).** The rigid-rotation control had a preset magnitude threshold of 0.1, but the measured constant is 0.0366. v2 tests what the control is meant to show instead: no decay in l, \|I\| ∝ d, and a value 8–10 orders of magnitude above the twisted integral.

---

## 3. Self-consistent construction: Theorem 8, Lemma 9 and the free packets

### Theorem 8 (l.1102–1140). Verdict: `holds` (common-phase clause: `holds conditional on named input` (20))

Each step was re-derived from the displayed ingredients.

* **Data (l.1301–1342).**
  * g₀ = A₁ m_d Σ_j ψ((θ+x t_j)/d) has disjoint angular supports and zero angular means.
  * The mask removes the labels with |lPx|_𝕋 ≤ d^{3/4} for 1 ≤ l ≤ n. These labels have measure ≤ C n d^{3/4} = o(1) because T ≤ d^{−1/2}.
  * f_*+εg₀+d^{20}u₀^tr is nonnegative, C¹_c, has the star's mass and has connected support {E ≤ e_p+d^{10}}.
  * An occupied diameter at e_p exists because u₀^tr > 0 there.
* **(32) freecost (l.1349) holds.**
  * g₀ = d∂_θG₁ with ‖G₁‖₂ ≤ C√(dT), and the band norms are ≤ C√(dT) min(1, 1/(dJ′)).
  * The low bands have the sharper bound C d√(J′T). The reason is that ∫|Σ_j e^{ij′x t_j}|² dx is a Dirichlet kernel squared in y = j′xP, which gives ≤ n(x₂−x₁) + 4πn/(j′P) ≤ Cn. The paper's "periodicity and orthogonality" is correct. A termwise bound would lose a log n here.
  * The coefficient ∫β̂(j′x,r) sin(j′θ₊) dr is ≤ √(2J′)‖β̂‖_X, using ∫min(1,J′r)² r^{−2} dr = 2J′.
  * Overlapping ξ-ranges times 1/j′ cancel the mode count.
  * Both series are geometric about 1/d. The weighted bound comes out at Λ^{5/2} d D₀, which is better than the displayed Λ³.
* **(33) gram (l.1411) holds.**
  * Fix ℓ. The rows are r^{−1} sin(ξ τ(r; E_{j′})). Twist gives |E_{j′}−E_l| ≥ c|j′−l|/J′.
  * After splitting the sine into its two exponentials, only equal-sign pairs occur. Their phase derivative is ξ(1/w_{j′}−1/w_l), with modulus ≥ c|j′−l|.
  * It is monotone on ≤ 2 intervals. The reason: d/dr(1/w_{j′}−1/w_l) = −½(w_{j′}^{−3}−w_l^{−3})(w²)′. The first factor has one sign, and (w²)′ = 2r^{−3}(ℓ − r³U′) changes sign once.
  * The van der Corput first-derivative bound with BV amplitude r^{−2} then gives off-diagonal entries ≤ C/(R²|j′−l|).
  * Schur row sums plus the diagonal C/R ≤ C/R² give ‖Gram‖ ≤ C(1+log 2J′)/R².
  * The constant C depends on the chart through w³|x_E|/x². Below the onset separation n_on(E) = 2π|x_E|/(x²|∂_E∫_R^{2R}dr/w|) ≈ 2πw³|x_E|/(R x²), the trivial bound 1/(4R) is what applies, and it is below C/(R²|j′−l|) for this C. `pb_gram.py` v4 measures P = |G_ab|R²|j′−l| at most 7.6 on the tested range E ∈ [U_c+0.25, e₀−0.05] (ℓ = 1e-4), with no growth over three decades of ξ past onset. This is a chart constant, absorbed in the paper's C.
  * Changing E to ξ = j′x(E) (Jacobian 1/(j′|x_E|)) and applying Plancherel gives the 1/√J′.
* **(34)–(37) hold.**
  * The bound ∫r^{−2} dt ≤ CT/d uses r ≥ cd and central residence.
  * The maximal-function potential difference has L²(dr) norm ≤ C/R.
  * (36) follows from the proof of (var) at budget K₀εD₀: T²d²Λ^{2/3} = o(d) since T²d ≤ Λ^{−12}.
  * In (37), shells R ≥ cd give D_R ≤ C d^{3/2}T² R^{−1/2} D(b). This sums to C dT² D(b).
* **(38) gd (l.1565) holds. HANDOFF calls it "the riskiest" step; I re-derived it twice.**
  * The bisection changes only the right half V₁ of each parent.
  * The midpoint distance in stretched coordinates (p₊E, θ) is (40): C p₊^{3/2} d^{−1/2} D_U(b).
  * The direct energy-gradient part has norm √p D(β)/(p₊R) and gets no thin-set factor (correctly).
  * The x_E(t−inf V₁) part costs the angular estimate with (t−inf V₁)β/p₊, whose D is ≤ D(β).
  * For each band, sup_θ costs √J′ (Fourier Cauchy–Schwarz). Restriction to the thin set (39) gains √(CdT), because the endpoint maps preserve μ and the majorant does not depend on θ. With (33) the √J′ cancels.
  * The O(Λ) bands give Λ^{3/2}√(dT) D/R. The high tail |j′| ≥ d^{−8} has ‖Q₁^high‖ ≤ Σ J′^{−3/2}·√log/R ≈ d^{12}/R. The paper's d^{10} is conservative.
  * The level cost after multiplying by R is d^{3/2}[p₊ + Λ^{3/2}p₊^{3/2}√(dT)] D(b)D(β) + C d^{12}√(1+T/d²) D(β), matching l.1673–1677.
  * With p₊ ≤ T ≤ d^{−1/2}Λ^{−6}, each level and shell is ≤ C d D(b)(Λ^{−6}+Λ^{−21/2}). Even the crude count (Λ levels × Λ shells × Λ^{3/2}) stays below the stated Λ⁴. The constant has slack.
  * The 2-D telescoping/maximal-average argument (l.1622–1640) is standard and correct.
* **(41) smallforcing holds:** (32) + (37) + (38) with dT² = o(1).
* **(42) impulse (l.1713) holds.**
  * The first factor √(TR) comes from the shell slab estimate ∫_{r∼R} w² dt ≤ CTR, time Cauchy–Schwarz, and volume preservation with bounded velocity on E(z₀) ≤ e₂.
  * The second uses h_R = min(1, R²/r²): ∫w² h_R dt ≤ CTR dyadically. At radius r the tangential velocity area with ℓ ≤ C₁R² is ≤ C h_R(r), and this cancels 1/h_R.
  * The momentum restriction is legitimate because B_R ≠ 0 forces ℓ ≤ C R², and ℓ is conserved.
* **Energy identity (l.1736–1758) holds.**
  * dℋ(p)/dt = ∫p w e dz: self-work cancels via (current), and f_* carries zero radial current.
  * In labels this is ∫[G(E(z₀)) − G(E(t))] Σ_R Ḃ_R dz₀. After integration by parts, both terms are ≤ C∫|wb| dt · sup|B_R|.
  * Hence sup|ℋ(p) − ℋ(f_*)| ≤ C T D(b) Σ_R R D_R(e). Lemma 9 then gives D(b_p)² ≤ C_{K₀} Λ⁴ dT² εD₀ D(b) = O(Λ^{−8}) ε²D₀².
  * The bootstrap closes with K₀ > 2C + 2. Lemma 9's hypothesis |E_in − E| ≤ σ is supplied by ∫‖b‖_∞ dt ≤ C T d^{6/5} = o(1).
* **(43) approx and (44) smalltrace hold.**
  * (44) follows from Lemma 2's exterior argument with R ≍ (D/√T)^{1/3}, which gives the exponent 2/3.
  * Lemma 2's proof treats each error by absolute source density, so it applies to finite sums of transported signed populations (as the paper says).
* **(45) signcoef (l.1831) holds.**
  * The kernel sign was checked analytically: the parabola Dt² − 2Bt + a² − |Y|² opens upward, so the source is inside the test radius outside the roots and K = 1/R(s₋) − 1/R(s₊). On a diameter the root product is −|Y|²/D, which gives (8).
  * ψ(θ/d) w ≥ 0 on both legs.
  * r ≍ d and rw ≍ d on a fixed positive θ/d range, with dz = 4π²d² x^{−1} dE dθ dZ. Hence 0 < c ≤ c_d ≤ C.
  * The mask leaves only the j-th packet within R = dΛ² of the center at t_j, because R = o(d^{3/4}).
* **Path comparison and lower bound (l.1793–1852) hold.**
  * Primitive comparison: C T R T²d²Λ^{2/3} = TdΛ^{−28/3}·d = o(Td²).
  * Exterior: Td²Λ^{−1/2}.
  * D(F_{g⁰}) ≥ cD₀ via (44). Then (actualD) and (actualE) follow.
  * The maximum increases by ≥ c′εTd² ≫ d^{10}.
* **Common-phase clause (statement l.1132–1140, proof l.1853–1872).**
  * Given the Poisson representation (20) `sum` (l.879, proved in Theorem 5, outside the requested scope and not re-derived here), I checked the rest:
    * phase β = π from t_j = (j+½)P;
    * (21), which gives Σ|Z(kω)|² ≤ C_{M,ε}T²d⁵;
    * (22) with H = T;
    * the low tail Td²/√J₁ and the high tail δ₀^{−2}J₁^{−3/2}Td²;
    * the Cauchy–Schwarz count ≥ c_ε/d;
    * the width c_ε/T.
  * Verdict: `holds conditional on named input` (20).

### Lemma 9 (l.1170–1300). Verdict: `holds`

* **(29) linear.**
  * D_*²(rw) = −(4πρ_* + U_*′/r) rw. Re-derived: D_*(rw) = w² + ℓ/r² − rU′, then the Poisson equation rU″ = 4πρr − 2U′.
  * The expansion ∫a|Du|² = ∫a[J₀²|D(u/J₀)|² + (4πρ + U′/r)u²] follows by integration by parts along D.
  * The flux identity, Cauchy–Schwarz and ∫w²a dV = ρ give ‖F_{aDu}‖² ≤ ∫4πρ a u². Duality and density then give (29).
  * q_* ≤ 3/4 because U′/r = (4π/3)ρ̄ ≥ (4π/3)ρ.
* **K identity.** K = ∫K_z with K_z ≥ 0, via the primitive of u a(u) and volume preservation.
* **|p − f_*|² ≤ 2a_max K_z.** This is the first-moment packing bound. It works across the vacuum edge.
* **(30) primitive** (equal ℓ at both ends). Uniform continuity of ΠQ₀ follows from the period formula with continuous roots.
* **a_max = a_*(E) + o(1)** uses k > 1.
* **Hamiltonian expansion.** ℋ(p) − ℋ(f_*) = K − ½‖F_p − F_*‖², checked with the sign convention ⟨F_h, β⟩ = −∫hQ (F = −m/r², Q = U_* for β = F_*). This is equivalent to ∫U_* h = −∫m_* m_h r^{−2} dr, which `pb_lemma9.py` also confirms numerically.
* **Uncovered (standard, accepted):** the density of the tests D_*u in the even zero-mean subspace (l.1226–1232).

### Lemma 2 (l.206–262) and Lemma 1 (l.163–196). Verdict: `holds`

* **Lemma 1.**
  * |b| ≤ Cr^{−2/3}‖b‖_X^{2/3}.
  * ∫_{r≤R}|w| dt ≤ CR per unit time: Sturm separation of zeros of the Cartesian components, with monotone derivative in between.
  * Hölder with ∫|w|^{3/2}/r ≤ CHL. The bounds Σ_B V_B³ ≤ CH²d⁴L^{2+2q} and V_I ≲ 1 hold.
* **Lemma 2.** Balancing h = (D/√N)^{1/2}R′^{−3/2} gives N(D/√N)^{3/4}R^{−1/4}. The paper's reference to [pw §2] for the smoothing is consistent with pw l.297–368.

---

## 4. Sharp work: Theorem 10 and Corollary 11

### Theorem 10 (l.1891–1990). Verdict: `holds`

* The shell bound is C N R² min{1, (R^{−ν}u)^{3/4}} with ν_p = 5/2 + 1/p.
* The dyadic sum is ≍ u^{2/ν} iff 2 − 3ν/4 < 0 ⇔ p < 6. It grows logarithmically at p = 6 and by a power for p > 6, as computed in `pb_bookkeeping.py`.
* Low speed:
  * ∫|ẇ| ≤ CN because ℓ/r³ ≥ 0;
  * |ẇ| ≤ C/R pointwise because ℓ/r³ = |V_⊥|²/r;
  * the smoothed term uses |b_δ| ≤ C h^{−1/2}R^{−3/2}U.
* The case (47) pcrit holds.
* The case (48) peaks holds:
  * the interpolation exponent is −5/4 − 1/(2p);
  * the condition 2((p−2)B − 2q) > 5p/2 + 1 near p = 6 is equivalent to B > 2 + q/2, with exact equality at the boundary, checked in rationals;
  * the Chebyshev length is N^{−1/2}L^{2q+2B}.

### Corollary 11 (l.1996–2030). Verdict: `holds`

* The enclosed signed mass of the free packets is ≤ Cd³: one angular arc per ball, and the angular primitive is ≤ Cd. Hence ‖F_g(t)‖_X ≤ Cd^{5/2}.
* The response bound sup‖b_p‖ ≤ CΛ²√(dT) εD₀ = o(εd^{5/2}).
* Hölder on the shells [d/M, 2Md] gives the lower bound.
* u_p ≍ d^{5/2+1/p}, and T u^{2/ν} = Td² shows sharpness for 2 ≤ p < 6.
* `pb_free_packets.py` reproduces the d-independence of max|m|/d³ and ‖F‖/d^{5/2} at the visits, and of u_p/d^{5/2+1/p}.

---

## 5. Correlation across intervals: Theorem 12 and Corollary 13

### Preliminary dependencies

The proofs of Thm 12 and Cor 13 (l.2141–2440) reference: (5) geom, Lemma 1 (var), Lemma 3 (fastcount), §2 (prelim), (13) ball and its straightening (l.560–600), (odd), (corr), (etest), (short), (trueA), and [pw Lemma 5 / §5].

* **Lemma 3 (l.334–436): `holds`.** All exponents were recomputed exactly with η = 1/10⁴, σ = 1/200, R = d^{1−η}, P = d^{−5/8}:

  | Quantity | Value |
  |---|---|
  | area | d^{2/5} |
  | (PL)^{2/3}D^{2/3} | d^{11/12}L^C = o(λ) |
  | PR | d^{3/8−η} ≤ 1 |
  | top cost | d^{1/80−3η/2} = d^{0.01235} |
  | M_U average | p⁴d^{3−σ} |
  | child cost | p^{3/2}d^{1−(σ+η)/2}, summing to d^{0.05995} at P |
  | unit cost | d^{2+η−σ} |
  | strip | d^{1/100} |

  Every exponent exceeds 1/125. With R = d instead of d^{1−η} the printed child exponent is **not** reproduced, so R = d^{1−η} (l.324) is essential and is the one used.
* **(5) geom / the chart (l.280–318): `holds`.** D″ = 2πρ + m/(2r³) > 0 and D‴ < 0 give twist. The chart agrees with [pw Lemma 3].
* **(13) ball and straightening: `holds`.** The position error is CR³, the field error CR³ and the work error CNR⁴.
* **(53) trueA (l.2141): `holds`.** Error budget, using b_± = dL^{±B}:

  | Error | Size |
  |---|---|
  | straightening | Nb₊⁴ = d²L^{4B} |
  | small-radius cut | Nb₋² = L^{−2B} |
  | δ-smoothing | L^{B−S} |
  | low-speed ball | L^{4B−3G/2} |
  | momentum | L^{2B−G} |
  | fast set | d^{1/125−η}L^B |

  All are o(λ) for S, G > 10B + 30 and B > 3q + 60. The stellar part cancels by oddness.
* **(54) etest: `holds`.** Everything lives at scale d, so tangency singularities cost only log powers. D‴ < 0 keeps the twist uniform down to the L^{−G} margin.
* **(55) short: `holds`, given an averaged bad-volume bound.**
  * Good labels cost L^{C−D₁}.
  * The level cost is C L^C (ud)^{−1/2}((u/N)ΣM_U)^{1/2}, from the free count ‖Q_U‖ ≲ √(ud) and Cauchy–Schwarz over blocks.
  * The terminal cost is ≲ d².

### (56) versus (57), separated

* **(56) av1 (l.2237): `holds`, self-contained.**
  * Lemma 3's squared error integral L^C u³ d^{−1} D_U², with Chebyshev at (dL^{−D₁})², gives M_U ≲ u³d^{−3}D_U².
  * With (u/N)ΣD_U² ≲ u d⁶ this is (u/N)ΣM_U ≲ u⁴d³.
  * The level series costs u^{3/2}d, summing to p^{3/2}d = L^{−3D/2} at p ≍ d^{−2/3}L^{−D}.
  * Separations N p d = N^{5/6}.
* **(57) av2 (l.2240): the derivation from its input `holds`. The input is [pw, Lemma 5] (max1).**
  * Markov on the angle error u·sup|E − E₀| at threshold dL^{−D₁} gives M_U ≲ u d^{−3/2} g_U(1 + √u g_U/d²).
  * With (u/N)Σg_U ≤ (u d⁶)^{1/2} and (u/N)Σg_U² ≲ u d⁶ this is (ud)^{3/2} + (ud)^{5/2}.
  * The series costs (pd)^{1/4} = L^{−D/4} at p ≍ d^{−1}L^{−D}.
  * Necessity check: (56) alone at p ≍ d^{−1} would cost p^{3/2}d = d^{−1/2}, which diverges. So (57) is genuinely needed for the N-separation version, and only for it.
* **Transfer of hypotheses into [pw].** pw's ≲_P and "negligible" conventions are declared only inside the contradiction proof of pw Prop. 3 (pw l.266–274). I grepped pw §§3–5 (l.370–850): the only use of the smallness hypotheses ((small), (potential), 𝔅) is pw l.419. That line says D − D_* is negligible in Lemma 3 (twist). With U_* itself as the frozen potential this discrepancy is exactly zero, as main.tex l.2268–2271 states.
* **Remaining pw inputs** are all available here:
  * the speed bound;
  * r ≥ c d√η on the band (zone);
  * spatial Lipschitz bounds;
  * D_I ≤ L d² (here C₀d²L^q, absorbed into L-powers, as l.2271 says);
  * label sets staying in the band on intervals of length ≤ 1/d (l.2228 ensures p ≤ d^{−1}).
* **What I did not re-derive.**
  * pw Lemma 4's kernel bound and Schur summation (pw l.600–622);
  * pw Lemma 5's bootstrap remainder (rem) and the level sums (pw l.700–812).
  * Their source [win, Lemma 3] is not in the archive.

  Verdict: (57) `holds conditional on named input` [pw, Lemma 5], with [pw, Lemmas 3–4] behind it. This matches the authors' own DEPENDENCIES.md ("not independently recertified here").

### Theorem 12 (l.2113–2133). Verdicts

* **(56) version, p ≍ d^{−2/3}L^{−D}, separations ≥ N^{5/6} up to logs: `holds`.**
  * Signed lower bound: Cauchy–Schwarz against f(N) with ‖·‖ ≤ L^C gives d²‖Σ T_U∘Φ‖² ≥ L^{−C₀′}.
  * Near-diagonal part: C L^C d²(N/p)(1 + NdL^{−K})pd = C L^C(d + L^{−K}), because Nd² = 1 and ‖T_U‖² ≲ pd.
  * Therefore (52) longbound holds.
* **(57) version, p ≍ d^{−1}L^{−D}, separations ≥ N up to logs, at least (N/p)²L^{−C} pairs with C_UV ≥ (pd)²L^{−C}: `holds conditional on named input` [pw, Lemma 5].**
  * The pair count is my own re-derivation.
  * Take τ = L^{−K}(pd)²/2 and |C_UV| ≤ L^C pd. The count ≥ (L^{−K}N/2)/(L^C pd) = (N/p)²·pd·L^{−K−C}. With pd = L^{−D} this is (N/p)²L^{−C′}, as stated.
* **Free replacement (Φ → Ψ): `holds` for either p.**
  * A_j = ∂_θP_j with |P_j| + |∂_xP_j| ≲ d. Integration by parts in x gives ≲ d²/l per sample pair.
  * The sum over pairs is d²(N/p)²p²d²/(NpdL^{−K}) = (d/p)L^K, which is power-small. The paper's "N²d⁴ = 1" accounting agrees.

### Corollary 13 (l.2389–2422). Verdict: `holds`

The same split applies: for the (57) length the verdict is `holds conditional on named input` [pw, Lemma 5].

* **The substitution.** A_j(X,Θ) = (1 − cΘ_x)A_j + c∂_x[P_j(X,Θ)] − c(∂_XP_j)X_x is an identity by the chain rule: ∂_x[P_j(X,Θ)] = (∂_XP_j)X_x + A_jΘ_x.
* **Integration by parts.** It has no boundary terms. P_j vanishes off the angular arc |Θ| ≲ dL^B, strictly inside the dL^{B′} edge of O_ij. The ζ₀ cutoffs keep P_j, A_i ≡ 0 near the chart margins.
* **The bound.** The measure is μ = d^{−2}dYdV = 4π²W dx dθ dZ, so |pair_ij| ≤ L^C d² R_ij(c). Then (1/N²)Σ inf_c R_ij ≥ L^{−C} follows from (52) and d⁴ = N^{−2}.
* **Free case.** With c = 1/l the first term is 0 and X_x = 1. Since |O| ≲ dL^C, R ≲ L^C/l and the average is ≲ L^C/(Npd), which is power-small.

---

## 6. Exact uncovered lines and suggested (non-mandatory) repairs

**Uncovered by this audit (`unchecked` as steps, outside the requested scope or external):**
1. main.tex l.867–893: the Poisson representation (20) `sum` and its smoothing/straightening costs inside Theorem 5. The Theorem 8 common-phase clause (l.1132–1140, l.1853–1872) depends on it.
2. main.tex l.501–725: Theorem 4 as a theorem, and l.756–1092: Theorems 5 and 7 and Corollary 6 as theorems. Only the pieces reused by Theorems 8 and 12 were checked: (7)–(8), (13), the straightening, and (21)–(22).
3. [pw] l.527–644 (Lemma 4: kernel bound and Schur sum, pw l.600–622) and l.660–843 (Lemma 5: bootstrap (rem), level sums, pw l.700–812). These are the input behind (57). [win, Lemma 3] is not in the archive.
4. Classical existence and uniqueness [pf] (Pfaffelmoser 1992), used at l.1342. This is an external named input.
5. main.tex l.1226–1232: density of the D_*u tests. It is standard, and I accepted it.

**Suggested clarifications (none affects a verdict):**
* (a) l.1690–1694: the level and shell count yields Λ^{7/2}, and with T ≤ d^{−1/2}Λ^{−6} actually o(dD(b)). Λ⁴ is correct but loose.
* (b) l.1379–1386: state the Dirichlet-kernel calculation ∫|D_n(j′xP)|²dx ≤ n(x₂−x₁) + 4πn/(j′P). A termwise estimate would give n log n.
* (c) l.2241–2271: state [pw, Lemma 5] (max1) as a standalone imported lemma, with the hypotheses actually used (band, speed bound, r ≥ cd√η, frozen potential U_*, D_I ≤ L^C d²). Note explicitly that pw l.419 is the only use of pw's smallness assumptions and that it vanishes for U_*. This would let a reader certify the transfer without reading pw §2.
* (d) The common-phase clause of Thm 8 would be self-contained if (20) were restated for a fixed clock with H = T.

---

## 7. Strongest surviving scope

Unconditionally on the archive contents, apart from classical existence [pf] and the standard facts noted:
* **The finite-interval picture is sound.** For spherical Lane–Emden stars with 1 < k < 7/2, every occupied particle on a window satisfies |E(t₂) − E(t₁)| ≤ C_p T u_p^{2/ν_p} for 1 ≤ p < 6 (Thm 10, with the two-term form and both confinement criteria (47), (48)).
* **The exponent is attained by actual self-gravitating solutions.** On every duration T = nP ≤ d^{−1/2}Λ^{−6}, the gain is ≍ εTd² with u_p ≍ d^{5/2+1/p} (Thm 8 main assertions, Lemma 9, Cor 11).
* **A first crossing under (1) forces a positive signed correlation of the inward and outward tests.** It holds across separations ≥ N^{5/6} up to logarithms (Thm 12, (56) version), and its derivative test (Cor 13) is at that length. The free (stellar) version of the same sum is power-small.

Conditional on [pw, Lemma 5] (and, behind it, [pw, Lemma 4] / [win, Lemma 3]):
* the separation upgrade to N up to logs;
* the (N/p)²L^{−C} pairs with C_UV ≥ (pd)²L^{−C};
* Cor 13 at that length.

Not established, as the paper itself states: permanent confinement from (1) alone, cancellation in (52) on the true map, and any bound on the older (54) of [cf].

---

## 8. Signature

All verdicts above: **Claude Opus 5.5 (Claude Code)**, independent audit of `passage-balance-review.zip`
(SHA-256 `fee876e6bc59b9b2e28dcd147a9c6191487bed77a363c39c83161bc18ab0c926`, start and end MATCH).
