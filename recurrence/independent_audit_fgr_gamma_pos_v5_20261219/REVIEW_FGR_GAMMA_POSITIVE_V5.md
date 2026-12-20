# REVIEW — `recurrence/frontier_c_fgr_gamma_positive_v5/`

**Strict blind hostile cross-model audit (mathematics + native C FLINT/Arb code)**

| | |
|---|---|
| Target | *A velocity integral for stellar radiation. The odd Green function and the uncut radial defect* (Frontier C research draft, 19 pp.) |
| Target producer | Codex, Frontier C (`milestone.json`) |
| Auditor | Claude Opus 5.5 (`claude-opus-5-5`), Claude Code. This is a different model family from the producer. |
| Audit directory | `recurrence/independent_audit_fgr_gamma_pos_v5_20261219/` (the only place anything was written) |
| Audit window (UTC) | 2026-12-19 19:55:30Z → 21:37:12Z (START pin 19:55:48Z, END pin 21:25:29Z, FINAL post-report pin 21:37:07Z) |
| Pinned manuscript | `paper/main.tex` SHA-256 `36427a37…71c81e1`; `paper/main.pdf` SHA-256 `ce89f365…bf2fcfc` |

---

## 0. Verdict

| Severity | F | SG | LRG | FS | ES |
|---|---|---|---|---|---|
| **Final count** | **0** | **0** | **0** | **1** | **2** |

Legend:
- **F**: Fatal.
- **SG**: Serious Gap.
- **LRG**: Locally Repairable Gap.
- **FS**: Factual/Formula Slip. The printed item is wrong, but no conclusion changes.
- **ES**: Editorial Slip.

Observations carry no severity.

1. **The mathematics is correct, given the stated imports.**
   - Theorem 1, Lemmas 2–5 and Corollary 7 are correct as stated, given the imported v3/v4/sign estimates.
   - Those imports are digest-verified, not re-proved.
   - There is one formula slip, FS-1: the weights in eq. (9.1) are swapped. The bound it feeds is symmetric under the swap, so no conclusion changes.
   - There are two editorial slips: ES-1 (a missing forward reference) and ES-2 (an under-explained hint).
2. **The conditional sufficiency Γ(h) > 8·10⁻⁹ that v6 imports is sound as an implication.** It needs both of the following:
   - (i) a field test on the true, uncut field F: either H < 4.64e-5 or (pancond);
   - (ii) I_L > −7.043, which follows, for example, from I_{0,L} > −6.34 via Lemma 5.

   Under these hypotheses, the real part of identity (13.1) exceeds .186. The modulus is below 2.1513e-4. That margin is about 860×.

   **Neither hypothesis is verified in v5.** The paper says so (main.tex:89, 1416–1425), and so do AUDIT.md:3 and the last output line. A consumer such as v6 must carry both hypotheses forward. I did not open v6, so whether it does so is outside this audit.
3. **The native code is clean, single-threaded Arb and reproduces byte-for-byte.**
   - There are zero libm imports, checked with `nm -u` on all 10 binaries plus `otool -L`.
   - `flint_set_num_threads(1)` is called and then checked.
   - The official `sh verify/reproduce.sh --higher --with-inputs` passes with rc 0 at 128 and 192 bits.
   - 13/13 negative controls are rejected at both precisions.
   - All 47 input digests and all 31 package digests match.
   - The cross-precision byte match holds.
   - The TeX log is clean: 0 warnings.
   - My own independent rebuild of the 19-page PDF is byte-identical (`cmp`).
4. **There is no overclaiming.**
   - The unconditional sign of Γ(h) is explicitly OPEN, and so is Rung 7.
   - The Lemma 6 numbers are explicitly labelled as enclosures of *finite sums*, not continuum bounds.
5. **Hygiene.**
   - END = START for all 32 target files: SHA-256, size, mtime, mode and inode.
   - All 47 upstream inputs were re-verified against the originals at END.
   - Zero git commands were run. No registry, handoff or memory writes were made. No heredocs were used.
   - The /tmp disclosure is in §10.

---

## 1. Scope and method

**Phase A (blind), 19:55:52Z–21:02:25Z.**
- Only `paper/main.tex` was opened (1485 lines, read in full).
- Every displayed inequality was checked, either by hand or by single-threaded `python3 -B` scripts.
- The scripts use my own arbitrary-precision Lane–Emden integrator (`blind/scripts/le.py`, `orb.py`).
- Verdicts are in `blind/BLIND_VERDICTS.md`. At 21:02:25Z, `blind/` was hashed into `hashes/BLIND_FREEZE_SHA256.txt` (21 files; manifest digest `0460d98f5109b5ef98e432006da157806e75154bd366dc32ebe66c42502fa14b`) and made read-only (`chmod a-w`).

Blind check scripts:

| script | main.tex lines | PASS | FAIL | FAIL cause |
|---|---|---|---|---|
| chk01_setup | 1–250 | 41 | 0 | – |
| chk02_moduli / chk02b | 250–499 | 63 / 2 | 1 / 0 | auditor sympy bug, redone |
| chk03_band_outer / chk03b | 499–748 | 60 / 6 | 3 / 0 | auditor quadrature bugs, redone |
| chk04_kernel_ray | 748–997 | 50 | 1 | **FS-1** (genuine paper slip) |
| chk05_regular_transfer | 997–1246 | 68 | 0 | – |
| chk06_numerics_sign | 1247–1485 | 44 | 0 | – |

**Phase B (unblinded), 21:02:32Z onward.**
- Read STATUS.md, HANDOFF.md, milestone.json, PACKAGE.sha256 and all 26 files in `verify/` line by line.
- Built a read-only mirror under `replay/recurrence/`: 32 package files plus 47 inputs, at their relative paths.
- Ran the official replay inside the mirror.
- Ran my own compile/control/run driver (`unblinded/scripts/run_apps.sh`).
- Rebuilt the PDF independently (`unblinded/scripts/tex_cmp.sh`).
- Ran an independent numerical check of the g-dependent constants (`unblinded/scripts/chk07_dual_norms.py`).
- Pinned END.

---

## 2. Findings

### FS-1: eq. (9.1) (`\label{rayder}`, main.tex:846–850, proof of Lemma 3) has its barycentric weights swapped

**What is printed:**

−x_t = 2ωy((B_o−c)/G · M_A/L_a + (c−A)/G · M_{B_o}/U).

**What is correct:**

−x_t = 2ωy((c−A)/G · M_A/L_a + (B_o−c)/G · M_{B_o}/U).

**Derivation:**
- Start from 2dE = L_a dA + U dB_o and dl = B_o L_a dA + A U dB_o, along u = y(1−t), l = 2yct.
- Sanity check: on a radial ray (A = 0, c = 0), only M_{B_o} may appear. The printed form gives M_A instead.

**Numerical check (chk04):**
- On 4 rays, the printed form is off by up to 11.8% against finite differences.
- The corrected form agrees to 1.5e-13.

**Consequence: none.**
- The lemma only uses min(M_A/L_a, M_{B_o}/U) ≥ .15, with weights that sum to 1. That bound is symmetric under the swap.
- So −x_t ≥ .0885y and density .846π√2/.0885 = 42.47 < 43 both stand.
- The code checks only the symmetric bound: `uncut.c:19–22`, slope 6(.295)(.05) = .0885, μ < 43. It is therefore unaffected.

### ES-1: Sec. 6, main.tex:531–533 — no forward reference for |Z_0| ≤ .77 and |I_b| ≤ 3.69

The constant V = .77b + 2.7(b−a) + .00014 requires |Z_0| ≤ .77 and |I_b| ≤ 3.69. Both bounds first appear in Sec. 11 (main.tex:1200), and Sec. 6 does not point there.

With those bounds, 2(.77·1.7 + 3.69/.294)/10.6 = 2.615 ≤ 2.7. The constant is correct.

Phase B confirmation:
- `estimate.c:94` checks this arithmetic with divisor 10.6, valid on |x| ≤ 1e-6 by `estimate.c:45`.
- `variation.c:27–28` checks it with 10.5, valid for |x| ≤ .005 because T > π(.995)/.296 > 10.5.

### ES-2: Sec. 4, hint after eq. (4.2) (`\label{wave}`, main.tex:299–310)

On its own, the hint "π − ψ_1 ≤ π√((B_1−s)/G_0)" gives 16π² if the two angle changes are added. The stated 40 > 4π² = 39.48 also needs an unstated fact: ψ_0 and ψ_1 lie in the same short interval [π − π√(2Δ/G_0), π].

The bound itself is true. I re-derived it, and numerically the ratio is ≤ .041 on 5 orbits.

### Observations (no severity)

| id | phase | observation |
|---|---|---|
| BO-1 | blind | "A projected norm below 6.28e-5 would suffice" (main.tex:1045–1046) holds only via the orthogonal (Pythagorean) combination √(6.28² + 4.77² + .21²)·10⁻⁵ = 7.889e-5 < 7.90e-5. The triangle inequality gives 1.105e-4. The text does not say "orthogonal". |
| BO-2 | blind → **resolved in B** | The C_22 and C_25 Chebyshev lengths fall short of Z(R²) and −Z(0) by 1.04e-6 and 2.8e-11, so arguments exceed 1 by ≤ 3.7e-6. This happens only for r > R − 6.4e-6 and for r < 9.4e-6. In the code this is harmless (see O-4). |
| BO-3 | blind | Several margins are very tight but correct: 6.14992e-6 < 6.15e-6; 7.8927e-5 < 7.90e-5; .02046 < .0205; .275824 < .276; .27650 < .277; 146.55 < 147; 208.82 < 209; 4.0321e10 < 4.04e10; 3.568e-9 < 3.57e-9. |
| O-1 | B | **The paper's Cor 7 balance and the code's differ.** The paper prints 8.65 − 7.2 − 16000(.000079) = .186 (main.tex:1450). `uncut.c:70` checks that chain (> .185). `estimate.c:115–118`, which AUDIT.md:35 calls "the final conditional contradiction", checks a *more conservative* chain instead: err = .00008 ≥ 7.90e-5 + 6.76e-7, where 6.76e-7 = 8e-9 + 2.17e-7 + 4.5e-7 are the strip/variation/tail field costs. That gives a balance of .17 > .169 > 2.16e-4. **Both are valid.** Theorem 1's F keeps every angular order and has no frequency excision (main.tex:81, 703–704), so those field costs only arise when comparing with a truncated calculation. It is a bookkeeping difference, not an error. |
| O-2 | B | `replay.py:67–71` prints "one-byte mutation rejected". The check flips one byte and confirms the SHA-256 changes, which is a tautology once `reference == actual` has passed. It is not one of the 13 controls and tests nothing beyond hash inequality. Cosmetic. |
| O-3 | B | The 13 controls differ in strength (see §5.2). All 13 are genuine: each makes a specific CHECK fail with rc 2 and the expected reason string. But only 7 test a printed numerical margin. 3 are bookkeeping/presence guards, which AUDIT.md:65 discloses. 2 are first-node sensitivity checks on the finite sums. |
| O-4 | B | **Resolves BO-2.** `Hg()` (green.h:78–95) and band.c `Tsum` (band.c:63–70) evaluate Chebyshev series fully in ball arithmetic, with no \|T_j\| ≤ 1 shortcut, so arguments slightly above 1 are enclosed rigorously. The \|T_j\| ≤ 1 rounding charge plus the Markov term Σj²\|c_j\|\|x−x_m\| are used only in `Href()` (green.h:178–188), which first CHECKs \|x\| < 1 (green.h:180). band.c's midpoint-slope bound is guarded at band.c:80 and is valid for all physical arguments x ≥ −1. |
| O-5 | B | `panels.c:27` classifies nodes as "inside" by s < s0 = r_g² (the trial cusp, green.h:111), not by the true pole endpoint z(0). This is harmless: the radial split 3.191086035 is below z(0), no node lies in (z(0), r_g) (width ≈ 1.3e-9), and panels.c:57 CHECKs s > s0 strictly, so a node ball straddling s0 would abort instead of being misclassified. |
| O-6 | B | `variation.c` integrates the weight V_b over the whole band \|x\| ≤ .02, but V_b bounds ⟨\|D_U\|⟩ only for \|x\| ≤ .005 (T > 10.5). **This is consistent.** The paper uses the third weight only up to .005 and 89 × the second weight beyond that (main.tex:1194–1219, 2{.006 log 5000 + 89(.00064) log 4}). |
| O-7 | B | The paper states ‖D_U‖_w < 61/√.999 + .235 < 62 (main.tex:1153). The code checks the weaker 61/√.999 + .47 < 62 (variation.c:22), which also covers ‖D_{P_0}‖_w (main.tex:1244). Consistent. |
| O-8 | B | 7 verify files are byte-identical to v3 and 5 to v4 (`replay.py:61–64`). The 47 imported estimates are digest-bound (`INPUTS.sha256`) and were re-verified against the originals at END. Their *proofs* belong to the v3/v4/sign audits and were not re-proved here. |

Phase B produced **no** new F, SG, LRG, FS or ES item, and **reversed none** of the blind verdicts.

---

## 3. Result-by-result table

"Imports" means the v3/v4/sign estimates. They were digest-verified, not re-proved.

| # | Result (main.tex) | Claim | Blind verdict | Phase B evidence (program:line → printed line) | **Final** |
|---|---|---|---|---|---|
| 1 | Thm 1 (errors), l.77 | \|I − I_L\| < .000726 | CORRECT given imports (.0007253) | tails.c:17 (tail < .00072); uncut.c:60 (r > 5.342 phase < 5.3e-6) | **CORRECT** given imports |
| 2 | Thm 1 (errors), l.77 | \|M(B,g) − I\| < .156 | CORRECT given imports (.15514) | band.c:182 (.153), modulus.c:57 (.00081), center.c:51 (3.57e-9), estimate.c:103–110 | **CORRECT** given imports |
| 3 | Thm 1 (tail), l.78 | F ∈ H¹(0,L), ‖F′‖₂ < 470, no excision | CORRECT (27+147+209+74+9+2.85 = 468.85) | uncut.c:50; chk07 ‖(rg′)′‖ = 2.8413 < 2.85 | **CORRECT** given imports |
| 4 | Thm 1 (tail), l.79 | ‖F‖_{L²(L,R)} < 2.1e-6 | CORRECT given deferred 3.2e-7 | radial.c:101, tails.c:33; chk07 3.0785e-7 < 3.2e-7, rq = .07685 < .081 | **CORRECT** |
| 5 | Thm 1, l.82–83 | H < 4.64e-5 ⇒ ‖D_g‖_X < 7.90e-5 | CORRECT (7.8927e-5) | uncut.c:71 | **CORRECT** |
| 6 | Thm 1, l.82–83 | (pancond) ⇒ ‖D_g‖_X < 7.90e-5 | CORRECT (7.8324e-5) | uncut.c:71 | **CORRECT** |
| 7 | Thm 1, l.84–85 | + I_L > −7.043 ⇒ I > −7.044, Γ(h) > 8e-9 | CORRECT (conditional) | uncut.c:70; estimate.c:115–121 | **CORRECT (conditional)** |
| 8 | Thm 1, l.85–86 | I_{0,L} > −6.34 suffices | CORRECT given imports | variation.c:50–52 (1.001(6.34+.695) < 7.043) | **CORRECT** given imports |
| 9 | Lemma 2, l.438 | Two Fourier coefficients | CORRECT given imports (9.67e-5 < 1e-4; 1.474e-4 < 2e-4) | sine.c:120 (residual < 1.4e-11, \|f−2c+.258\| < .00514); band.c:179–181 | **CORRECT** given imports |
| 10 | Lemma 3, l.835 | ≤ 1 resonant speed per ray; density < 43; true endpoint ≠ trial cusp | CORRECT; **FS-1** | uncut.c:14–22, 49–50; center.c:26 (z(0) bracket); `--same-break` rejected | **CORRECT; FS-1 stands** |
| 11 | Lemma 4, l.952 | slice variation < 5000√\|x\| | CORRECT (max ratio 4054.8) | uncut.c:49 | **CORRECT** |
| 12 | Lemma 5, l.1093 | \|I_L/α − I_{0,L}\| < .695 | CORRECT given imports (.691306) | variation.c:13–52, 97–99; chk07 | **CORRECT** given imports |
| 13 | Lemma 6, l.1369 | Finite-sum table | NOT CHECKABLE BLIND | panels.c:141–158 at 128 and 192 bits; byte match; own driver | **CONFIRMED as finite-sum enclosures only** |
| 14 | Cor 7, l.1443 | Conditional lower bound | CORRECT (conditional) | uncut.c:70 (> .185); estimate.c:115–121 (O-1) | **CORRECT (conditional)** |
| 15 | Sec 12, l.1300 | "There are 62 panels" | CORRECT (blind simulation gave 62) | green.h:64 `CHECK(nbg==62…)` | **CONFIRMED** |
| 16 | Abstract, l.55–56 | phase ≈ −5.957, gradient norm < 3.21e-7, "enclosures of finite sums" | consistent | √1.03e-13 = 3.2094e-7 (panels.c:156) | **CORRECT, honestly labelled** |
| 17 | Scope | no overclaim | NONE FOUND | see §7 | **NONE FOUND** |

Details for rows 10 and 13:
- **Row 10.** Endpoint z(0) ∈ (3.1910860346, 3.1910860368); trial cusp r_g ∈ (3.19108603695, 3.19108603697) (uncut.c:16–17).
- **Row 13.** Lemma 6 values:
  - Gauss: Q_I ∈ (−5.95704, −5.95703), Q_F ∈ (6.3, 6.5)e-15.
  - Midpoints: (−5.95720, −5.95718), (1, 1.03)e-13.
  - Both rules: √Q_H < 6.1e-6, outer < 5e-15.
  - Spatial reference: Q_0 ∈ (−5.95706, −5.95704).

### Brief checklist (items named in the audit request)

| Item | Status | Evidence |
|---|---|---|
| 19 pages | ✔ | `pdfinfo` → 19, in both the replay and my rebuild |
| 128- and 192-bit native Arb | ✔ | official replay; cross-precision byte match |
| Pure Lane–Emden star, 1 < k ≤ 1 + 1e-14, no point mass | ✔ | main.tex:61–62; profile.h η = 1e-14 |
| Exact odd Dirichlet kernel, all frequencies, denominator sin(πx) | ✔ | blind (b): residual 8e-25, synthetic Fourier test; green.h:276–295 (N, −DJ, sin(πD) via `arb_sin_pi`) |
| Full H¹ ‖F′‖₂ < 470 | ✔ | 468.85; uncut.c:50 |
| Singular strip \|x\| ≤ 1e-6, < .155 | ✔ | blind .15442; estimate.c:103–109 (.153 + .00081 + 3.57e-9 + .000421 + .9e-6 < .155) |
| Outer shell 5.342 < r < R: field < 2.1e-6 (phase < 5.3e-6) | ✔ | 3.2e-7 + 1.75e-6; tails.c:33; uncut.c:60; chk07 |
| Explicit spatial input \|I_L/α − I_{0,L}\| < .695 | ✔ | .276 + .277 + .0205 + .0002 + .117 + .000606 < .695 (variation.c:49–50) |
| Conditional sufficiency Γ(h) > 8e-9 | ✔ **conditional only** | Cor 7; 1e-8/1.185 = 8.4388e-9 |

---

## 4. Protocol items (a)–(f): blind result, then Phase B status

- **(a) Strip, angular tail, outer shell.**
  - Strip: .15442 < .155.
  - Angular tail beyond |m| = 512: phase 7.122e-4 < 7.2e-4; field 4.341e-7 < 4.5e-7.
  - Shell: field 3.2e-7 + 1.7362e-6 < 2.1e-6; phase 5.221e-6 < 5.3e-6.
  - Phase B: tails.c:17/33, uncut.c:60, radial.c:101 and chk07 (3.0785e-7) all agree. **Verified.**
- **(b) Odd Dirichlet kernel.**
  - Both frequency signs are summed exactly, with denominator sin(πx) = sin(λb_t).
  - Recovery is from opposite turning points: X_l from A, X_r from B_o.
  - Phase B, `shot()` (green.h:276–294) builds both terms from the two legs:
    - N = L.f sin R.t + R.f sin L.t;
    - −DJ = L.f cos R.t − R.f cos L.t;
    - D = 1 − (L.t + R.t)/π, which is x.
  - The denominator is `divisor()` = sin(πD), via `arb_sin_pi` (green.h:295).
  - The spatial reference `gap_pair()` divides by ω·sin(L.t + R.t) after `CHECK(arb_is_positive(div))` (green.h:257–258). **Verified.**
- **(c) Pole uniqueness, density < 43, endpoint vs cusp.**
  - Uniqueness follows from root-count signs with 0 < d < 1.89; density is 42.47.
  - The true endpoint z(0) differs from the trial cusp r_g by ≥ 1.3e-9.
  - Phase B: uncut.c:16–22, center.c:26 and z.h:25. The `--same-break` and `--shift-pole` controls are rejected. **Verified** (FS-1 does not matter here).
- **(d) PV convergence, H¹, duality, 268 midpoints.**
  - The full PV converges in L²(r²dr).
  - ‖F′‖₂ < 470 with no inner-cut logarithm.
  - ‖F‖ ≤ (L/π)H was re-derived; for 5 random F the ratio is ≤ .43.
  - 268 midpoints: 160 + 108 cells of length ≤ .02, half-cell constant h/π → 7.8324e-5.
  - Phase B: panels.c split and orders (`integrate(20,12,20,20)`, `integrate(0,8,14,16)`); uncut.c:71. **Verified.**
- **(e) Lemma 5.** Identity (11.2) was re-derived; the sum is .691306 < .695. Phase B: variation.c reproduces every summand, and chk07 central values are .00039 < .00064 and .00356 < .006. **Verified** given imports.
- **(f) Corollary 7.**
  - I > −7.043726, M > −7.199726.
  - .186 exact.
  - Modulus 2.1513e-4 < 2.16e-4.
  - 4ω = 1.180596 < 1.185.
  - **Verified as a conditional implication.**

---

## 5. Code audit (Phase B)

### 5.1 Arithmetic and build purity

- **Compilation.** All 10 programs (center, modulus, sine, band, radial, tails, uncut, variation, panels, estimate) compile under `cc -std=c11 -O3 -ftrapv -fno-modules -fno-fast-math -Wall -Wextra -Wno-unused-function -Werror -DBITS={128,192} … -lflint`, with 0 diagnostics in my driver and in the official replay.
- **No libm.** The union of `nm -u` over all binaries contains only:
  - libSystem runtime: `___chkstk_darwin`, `___divti3`, `___udivti3`, `___stack_chk_*`, `___stderrp`, `___stdoutp`, `_exit`, `_fclose`, `_fflush`, `_fopen`, `_fprintf`, `_fscanf`, `_printf`, `_putchar`, `_puts`, `_setbuf`, `_strcmp`;
  - `_arb_*`, `_arf_*`, `_flint_*`, `__arb_vec_*`, `__fmpz_clear_mpz`.

  Undefined-symbol counts per binary: center 44, modulus 36, sine 34, band 51, radial 37, tails 24, uncut 32, variation 57, panels 59, estimate 35. `otool -L panels` shows only `libflint.24.0.dylib` and `libSystem`. The source grep finds no `double`, `float`, `<math.h>` or `arb_set_d`.
- **Constants.** Decimal constants enter through `arb_set_str` (`d()`/`dec()`) or exact rationals. `trial.dat` is read as `%ld` integers and divided exactly by 10¹⁶. The `fscanf` formats used are `%ld`, `%45s`, `%d`, and `" %c"` (as an EOF check).
- **Threads.** `balls.h:57–58` `start()` calls `setbuf(stdout,NULL); flint_set_num_threads(1); CHECK(flint_get_num_threads()==1)`. All 10 programs call `start()`.
- **Orbit integration.** `orbits.h` (inherited from v3) uses integer fixed-point arithmetic at 2⁻⁴⁰ with directed rounding (`dn`/`up`, `sqlo`/`sqhi`).
- **Rigour points checked by reading the code:**
  - Clenshaw midpoint rounding is charged per step, plus the Markov term (green.h:178–188).
  - Turning points use Newton plus a ±1e-20 sign bracket (`turn()`).
  - The centered secant for the trace uses h = mid(min(1e-6, u/2, v²/4)); the code defines the finite sum this way (AUDIT.md:41).
  - Richardson slope window (−4, −.15); `solve()` discrepancy < 1e-11.
  - |x| > χ at retained nodes and < χ on the core.
  - Residue subtraction uses the exact log and shift primitive.
  - Disk test (v₊D + 3D²y₊²)/(1 − D/r) < .9y₋ (`profile.h safe()`).
  - Cauchy tail 2^{7−ORD} is added in `value()`.
  - 62 background panels (green.h:64).

### 5.2 Negative controls: 13/13 rejected at 128 bits (own driver) and at 128 and 192 bits (official)

| control | rejected at | assertion | class |
|---|---|---|---|
| `--drop-core` | center.c:32 | phase > 3.56e-9 | bookkeeping (core charge present) |
| `--shift-pole` | z.h:25 | target ∋ u0lim ± 1.99999e-10 | bookkeeping (pole enclosure) |
| `--flip-opposite` | band.c:176 | out > .32 | **threshold** |
| `--flip-bare` | band.c:178 | mid < −.60 | **threshold** |
| `--omit-exterior` | radial.c:94 | h·ext > .185² | presence of exterior mass |
| `--short-tail` | tails.c:15 | vec < 4.5e-7 | **threshold** |
| `--same-break` | uncut.c:17 | b > 3.19108603695 | claimed-result guard (turn ≠ cusp) |
| `--rough-density` | uncut.c:68 | norm² + shell < limit | **threshold** |
| `--overspend-phase` | variation.c:52 | 1.001(target + .695) < 7.043 | **threshold** |
| `--flip-odd` | panels.c:133 | first-node partial ∈ (.00163, .00164) | finite-sum sensitivity |
| `--remove-trace` | panels.c:132 | first-node \|e\| < 1e-6 | finite-sum sensitivity |
| `--weak-coercivity` | estimate.c:35 | co·W² > 1130W + 10⁶ | **threshold** |
| `--degrade-residual` | estimate.c:118 | balance > .169 | **threshold** |

All 13 are genuinely load-bearing in the sense that each one breaks a specific assertion; none is vacuous. Their strength is classified in O-3.

### 5.3 Finite sums vs continuum bounds: honestly separated

The printed output contains the following disclaimers:
- "Integration and differentiation errors excluded."
- "Cubature and mode errors excluded."
- "These transfers are open."
- "Conditional only. The continuum transfers and the physical sign remain open."

The paper says the same: abstract, l.56–58; l.89; l.1416–1425, including "In particular √Q_H does not bound H". AUDIT.md:45 says "The strict comparisons of cap.log are statements about these finite computations … The transfer from its finite sum is open."

### 5.4 Code vs paper constants

- All printed constants match the paper.
- The one structural difference is O-1, the Cor 7 balance chain, where the code is more conservative.
- Further consistency checks are in O-4, O-5, O-6 and O-7.
- The ES-1 constant is checked at estimate.c:94 and variation.c:27.

---

## 6. Replay and reproduction

| Check | Result |
|---|---|
| Mirror `replay/recurrence/…` | 79 files (32 + 47), `cp -p`, 0 symlinks; PACKAGE 31/31 OK, INPUTS 47/47 OK (`unblinded/logs/make_replay.log`) |
| Official `sh verify/reproduce.sh --higher --with-inputs` (in mirror) | **rc 0, 351 s** (21:15:09Z–21:21:00Z), `unblinded/logs/official_reproduce.log` |
| — inventory/receipt | "Inventory and receipt agree (31 files)" before and after |
| — inputs | "Read-only context agrees (47 files)"; 7 files identical to v3, 5 to v4 |
| — native | 20 × "nm -u passed"; 26 × "Rejected" (13 per precision); "128-bit outward thresholds byte match", "192-bit … byte match", "Cross-precision bounds byte match" |
| — TeX/PDF | "Final TeX log clean"; "PDF byte match"; "Five TeX warning controls rejected. 19 pages, seven results, 28 labeled equations"; PDF SHA256 `ce89f365…` |
| — final line | "Offline replay complete. Physical Gamma and Rung 7 remain open." |
| Own driver, 128-bit | Concatenated stdout of the 10 programs is **byte-identical to `verify/cap.log`** (`cmp`); panels normal run 118 s |
| Own TeX rebuild (3 passes, `SOURCE_DATE_EPOCH=1797595200`) | passes rc 0; 19 pp; 0 diagnostics in the final log; `cmp` **IDENTICAL** to target `paper/main.pdf` |
| Toolchain | Apple clang 17.0.0 (clang-1700.3.19.1, arm64), FLINT 3.6.0, Python 3.10.14, pdfTeX 1.40.29 (TeX Live 2026), pdfinfo 26.02.0, Darwin 25.6.0 |

---

## 7. Overclaiming check

No overclaim was found. Every layer of the package says the same thing:
- **Paper:**
  - "These are enclosures of finite sums … The continuum integration errors remain open." (l.56–58)
  - "The hypotheses for the sign have yet to be verified." (l.89)
  - "Independent review is pending." (l.1466)
  - "Rung 7 remains open … No fixed-launch witness is constructed here." (l.1468–1472)
- **STATUS.md:** "The unconditional sign is OPEN … Rung 7 remains OPEN".
- **HANDOFF.md:** the remaining continuum quadratures are open.
- **milestone.json:** `"unfiled": true`, review "pending".
- **AUDIT.md:3:** "The two sufficient conditions in Corollary 7 are open."
- **Last line of cap.log, and the replay's final line:** the same statements.

---

## 8. Blind-vs-unblinded diff

| Blind item (frozen 21:02:25Z) | Phase B evidence | Change |
|---|---|---|
| FS-1 (eq. (9.1) weights) | Code uses only the symmetric bound (uncut.c:19–22) | none; stands |
| ES-1 (Sec 6 V constant, no forward reference) | estimate.c:94, variation.c:27–28 check the same arithmetic | none; stands |
| ES-2 ((4.2) hint) | analytic; not code-related | none; stands |
| BO-1 (orthogonal combination wording) | — | none |
| BO-2 (Chebyshev overshoot ≤ 3.7e-6; "check no \|T_j\| ≤ 1 charge there") | Hg/Tsum use full ball evaluation; Href guards \|x\| < 1 | **resolved (O-4)** |
| Deferred 1: g-constants, (6.2) slices (−.82,−.60), (.32,.45), .0041, 700 | band.c:176–181 replayed; chk07 central values −.7111 and .3838 (all f, f−2c envelopes inside); .0041 and 700 replayed (band.c:179), not independently recomputed | confirmed |
| Deferred 1: (7.1) norms; shell 3.2e-7 | radial.c:99–101 replayed; chk07 2.1198, .18670, 2.4765, 2.8413, 1.7870, 3.0785e-7 | confirmed |
| Deferred 2: variation.c 2nd/3rd components (.00064, .006) | variation.c:97 replayed; chk07 x=0 central .00039, .00356 | confirmed |
| Deferred 3: Lemma 6 table at 128/192 bits | official byte match; own driver == cap.log | confirmed (finite sums) |
| Deferred 4: Sec 12 code rules (Clenshaw, slope window, discrepancy, \|x\| > 1e-6, splits, orders) | green.h, panels.c read line by line | confirmed |
| Sec 12 "62 panels" (blind simulation) | green.h:64 `CHECK(nbg==62)` | **prediction confirmed** |
| Deferred 5: imports | 47/47 digests at replay and again at END | digest-bound; not re-proved |
| Deferred 6: reproduce.sh (2 precisions, 13 mutations, 47 digests, PDF) | official replay rc 0 | confirmed |
| Severity counts F0/SG0/LRG0/FS1/ES2 | — | **unchanged** |

---

## 9. Independent numerical cross-checks (`unblinded/scripts/chk07_dual_norms.py`, 13 PASS / 0 FAIL)

Method:
- Uses my own mpmath (22 digits) Lane–Emden profile and H_g, rebuilt from `dual.dat` (Chebyshev 22 + 3 × 3 edge terms).
- These are non-rigorous quadratures. They independently corroborate the Arb enclosures; they do not replace them.

| quantity | paper/code claim | auditor value |
|---|---|---|
| ‖g‖_X | (2.119, 2.121) | 2.119825646 |
| ‖rg′‖_{L²(z(0),R)} | (.185, .189) | .186696635 |
| ∫₀^{5.342}(sH_g)² dr (panels norms[0]) | (4.4936, 4.4937) | 4.493660771 |
| ‖rg′‖_{L²(5.342,R)} | < 3.2e-7 | 3.07849e-7 |
| ∫₀^R \|g′\| | < 2.5 | 2.476539679 |
| ‖(rg′)′‖_{L²(0,R)} | < 2.85 | 2.841297347 |
| ‖D²g‖_{L²(w)} | < 1.80 | 1.787033235 |
| r q on [5.335, R) | < .081 | .076845698 |
| first phase numerator f·J, x = 0, f ∈ (.230,.248) (main.tex:512) | (−.82, −.60) | [−.7379, −.6843] |
| regular opposite slice (f−2c)J/2, \|f−2c+.258\| < .00514 | (.32, .45) | [.3749, .3928] |
| ∫γ e\|g₁\| (x = 0) | < .00064 | .000390 |
| ∫γ e\|g₁\|V_b (x = 0) | < .006 | .003559 |
| ∫γ da (x = 0) (blind chk03b) | < 12 | 11.0697 |
| ∫γ e da, x ∈ {0, ±.02} (blind chk05) | < .00172 | .0012572 / .0012463 / .0012663 |

---

## 10. Constraint compliance and hygiene

- **Git:** zero git commands were run.
- **Registry, handoff, memory and scratchpad:** none written. The CLAUDE.md research-handoff instruction was overridden as the request required.
- **Target and siblings:** read-only throughout.
  - END = START for 32/32 target files: SHA-256, size, mtime, mode and inode.
  - The target directory stats are also identical.
  - The 47 upstream inputs were re-verified against the **original** sibling files at END (47/47 OK).
  - One incident: during Phase B, a read-only `grep` left the shell's working directory inside the target's `verify/`. Nothing was written there, and the END pin proves it. Every later command used absolute paths and `cd` into the audit directory first.
- **Concurrent sibling activity (not mine).** The sibling-tree stat diff shows 1658 added, 135 removed and 22 modified files under other directories, written by concurrent processes during the window. The affected directories were:
  - `frontier_c_fgr_gamma_positive_v6`/`v7`
  - `alltime_rigidity_sub_beta3_v3`
  - several `frontier_c_*`
  - `pure_star_nonlinear_fgr_damping`
  - four other `independent_audit_*`

  **None** of these files is in the target or among the 47 inputs. My audit directory is pruned from the listing. Details are in `hashes/SIBLING_TREE_DIFF_SUMMARY.txt`.
- **/tmp.** Everything under my control avoided /tmp:
  - `TMPDIR` pointed into the audit directory, and `tmp/` stayed empty.
  - The replay set TMPDIR/HOME inside the mirror.
  - No heredocs or process substitution were used, and all scripts were written with the Write tool.
  - No background runs were used.

  The top-level `/tmp` and `/private/tmp` listings before (21:11Z) and after (21:25Z) differ only in the directory's own mtime. `find /private/tmp -maxdepth 3 -newer <before-snapshot>` returns only `/private/tmp` itself, so no persistent entry was created.

  **Disclosure:** at 21:32Z the `/private/tmp` mtime advanced across one of my plain `stat` calls. This is consistent with the Claude Code Bash wrapper, or other concurrent sessions, creating and removing a transient entry there. Neither is something the commands I issued do, and I could not disable it from inside the session. So I report "no persistent /tmp writes by audit commands", not a literal zero touches of /tmp. There was no /tmp snapshot before Phase A; Phase A ran only `python3 -B` with TMPDIR in the audit directory.

---

## 11. UTC timeline (from `TIMELINE_UTC.txt`, sorted; times from log stamps where noted)

| UTC (2026-12-19) | event |
|---|---|
| 19:55:30Z | audit directory created; TMPDIR set inside it |
| 19:55:48Z | **START pin**: 32 target files, 38,980 sibling stats |
| 19:55:52Z | Phase A begins (only `paper/main.tex` opened) |
| 20:16:11Z | chunks 1–2: chk01 41/0; chk02 63/1 (auditor bug) → chk02b 2/0 |
| 20:31:41Z | chunk 3: chk03 60/3 (auditor bugs) → chk03b 6/0 |
| 20:41:03Z | chunk 4: chk04 50/1 → **FS-1** |
| 21:01:13Z | chunks 5–6: chk05 68/0, chk06 44/0 |
| 21:02:25Z | **BLIND FREEZE**: 21 files hashed, manifest `0460d98f…`, `chmod a-w` |
| 21:02:32Z | Phase B begins |
| 21:11:57Z | replay mirror built: 79 files, all digests OK (log mtime) |
| 21:12:21Z–21:15:00Z | own 128-bit driver: 10 compiles clean, 13/13 controls, panels 118 s (log stamps) |
| 21:15:09Z–21:21:00Z | **official replay** `--higher --with-inputs`: rc 0, 351 s |
| ~21:21:56Z | own TeX rebuild + `cmp`: IDENTICAL (log mtime) |
| 21:23:31Z–21:24:13Z | chk07: 13/0 |
| ~21:25Z | /tmp after-listing |
| 21:25:29Z | **END pin**: 32/32 identical; 47/47 inputs re-verified |
| 21:26:41Z | report drafting begins |
| 21:37:07Z | **FINAL pin** after the report (`hashes/FINAL_*`): SHA256, FILELIST, STAT and DIRSTAT byte-identical to START; `shasum -c START_SHA256.txt` 32/32 OK; audit `tmp/` empty |
| 21:37:12Z | report finalized; audit closed |

---

## 12. START/END hash table (`hashes/HASH_TABLE.md`; generated from `START_*`/`END_*`)

| # | file | SHA-256 (START = END) | size (B) | mtime (UTC) | mode | START = END |
|---|---|---|---|---|---|---|
| 1 | `HANDOFF.md` | `635df7257186e17ae196aca91df27ab248362f4e2c08b39fd17a1cb79bf2fcfc` | 5172 | 2026-12-19T18:48:55Z | 100644 | IDENTICAL |
| 2 | `PACKAGE.sha256` | `49658501f3cd871add370d548263b6df2b708b5b7bf604e21e25a6416346a7dd` | 2540 | 2026-12-19T18:49:44Z | 100644 | IDENTICAL |
| 3 | `STATUS.md` | `09edfb628ce8a47293436ba1710b8009f38f8de73f38a9ee1d58ce7a30a3884d` | 4317 | 2026-12-19T18:48:55Z | 100644 | IDENTICAL |
| 4 | `milestone.json` | `dac3fa20a0e30e1da034ffc8b7ef6cac720d26e80ba66d656d9a226981ad4061` | 11939 | 2026-12-19T18:49:44Z | 100644 | IDENTICAL |
| 5 | `paper/main.pdf` | `ce89f365b64d8ddfe88cfcef108c9fe05c1851d8e6e9d28c528e5c67e5b6ab1f` | 497573 | 2026-12-19T18:47:54Z | 100644 | IDENTICAL |
| 6 | `paper/main.tex` | `36427a377b597a011747774662f39f7c97c8c7f2555fceb1c4e738b2371c81e1` | 64469 | 2026-12-19T18:47:52Z | 100644 | IDENTICAL |
| 7 | `verify/AUDIT.md` | `a2128000220d1be9df9e51e6a5d1d8674c20f7798d397398dfef70f57aa500bd` | 8109 | 2026-12-19T18:49:22Z | 100644 | IDENTICAL |
| 8 | `verify/INPUTS.sha256` | `c88af79f7dabbe5699e05e42e186d8b65490f472a70cfafc9e95f77fc5eefdbf` | 5537 | 2026-12-19T18:33:15Z | 100644 | IDENTICAL |
| 9 | `verify/balls.h` | `92cefe0ab3238f0fe6021c30fb7b1f41bc392f0355695051e4559c5b7187f837` | 2852 | 2026-12-19T17:56:50Z | 100644 | IDENTICAL |
| 10 | `verify/band.c` | `d1800a1f48678c13e39da64b3bdb99de984b0b09b84ea4a554d218583e6b7815` | 8420 | 2026-12-19T17:56:50Z | 100644 | IDENTICAL |
| 11 | `verify/boundary.h` | `d116ae99a9c95bae0c7ba1fda69ee0152fd5f98de8c48177a06a3837113ac478` | 2010 | 2026-12-19T18:15:46Z | 100644 | IDENTICAL |
| 12 | `verify/build.sh` | `6e4eb8f06a4763c9f2cf50e2a673c37b5f49bef7b57723f36b138709db1d3f59` | 1036 | 2026-12-19T17:56:50Z | 100755 | IDENTICAL |
| 13 | `verify/cap.log` | `c91ac5275aa75ae6b757b6533a57d6104c9cd17f52f6ccbab3e7f935c79b4411` | 1979 | 2026-12-19T18:47:52Z | 100644 | IDENTICAL |
| 14 | `verify/center.c` | `3b4431030ea9956718855571c27ae3f96e280b679a4d237a205091e46d83f163` | 2820 | 2026-12-19T18:23:43Z | 100644 | IDENTICAL |
| 15 | `verify/dual.dat` | `0d03aa58423bdb23632b602365742416a4131b600201d42cc1d8745c94ac6274` | 495 | 2026-12-19T17:56:50Z | 100644 | IDENTICAL |
| 16 | `verify/estimate.c` | `97ddd97e6e2c94219da62b7490e2299d946e6f45abf118333f14be69fbb2f57a` | 7407 | 2026-12-19T18:26:02Z | 100644 | IDENTICAL |
| 17 | `verify/green.h` | `ff20dca310d7ddae9a197249a8997b4cb9b5538f1cd7e02fa5a3ba1eb842a6f6` | 13028 | 2026-12-19T18:47:52Z | 100644 | IDENTICAL |
| 18 | `verify/models.dat` | `e7e09b025bb38b52c943572646a93ee3b8a59393f1abb9cd0d7ecd5302160de3` | 10630 | 2026-12-19T17:56:50Z | 100644 | IDENTICAL |
| 19 | `verify/modulus.c` | `9ffac0c402cb14ffadc8acda45caf2781992645c6b772bd248485053565f1293` | 3027 | 2026-12-19T17:56:50Z | 100644 | IDENTICAL |
| 20 | `verify/opposite.dat` | `7c7fa6631f8ba11db9e1f44891e698cfec39bd5e4fd7f20fd021bffa9a2f1248` | 1943 | 2026-12-19T17:56:50Z | 100644 | IDENTICAL |
| 21 | `verify/orbits.h` | `d9ca840311f5606431f3c888ebf0fef52c2ec219dcd1667afff949b22234a219` | 6657 | 2026-12-19T17:56:50Z | 100644 | IDENTICAL |
| 22 | `verify/panels.c` | `46a80b1f2a5cfea35b95ae3acecfe7d2751d1260a181270f64494ee17c0f6bcf` | 7793 | 2026-12-19T18:47:52Z | 100644 | IDENTICAL |
| 23 | `verify/profile.h` | `138642e0689808d792e0d17bda136b3c89fe825937bd45ee0b308c17d0b55f4a` | 3209 | 2026-12-19T17:59:25Z | 100644 | IDENTICAL |
| 24 | `verify/radial.c` | `4cfaacfb711822785b5331aeede82c5e4ddb0b0564af9ad9c17cace23e6f7bc6` | 4849 | 2026-12-19T17:56:50Z | 100644 | IDENTICAL |
| 25 | `verify/replay.py` | `fccee14332e384eb9af27641b5c52ab0ef79504ab10cc1346423510920529d4a` | 9706 | 2026-12-19T18:47:52Z | 100644 | IDENTICAL |
| 26 | `verify/reproduce.sh` | `e61c4070bee73e4bb7d63bb4ccf3e43b67329ebc38e526c862dc64af564a7e15` | 550 | 2026-12-19T17:56:50Z | 100755 | IDENTICAL |
| 27 | `verify/sine.c` | `91be0b264549d56f4ffabf6904adc4384d58166b0fab74355b44a084bd0a4682` | 5228 | 2026-12-19T17:56:50Z | 100644 | IDENTICAL |
| 28 | `verify/tails.c` | `4b99131affc6c9a3e82e4a5428c6c48bfb37c0c7bb584a0fc68b555e10fb3fc2` | 1739 | 2026-12-19T18:26:02Z | 100644 | IDENTICAL |
| 29 | `verify/trial.dat` | `90dc8a9fb1c169b95a5c829bf052d553283c679e5cdad264a238a98425347568` | 23280 | 2026-12-19T17:59:25Z | 100644 | IDENTICAL |
| 30 | `verify/uncut.c` | `9ab7a351af816473fe17efc3c9e78f25b11fba99db841b28d7d30c767b961301` | 4131 | 2026-12-19T18:31:15Z | 100644 | IDENTICAL |
| 31 | `verify/variation.c` | `17a930a8b04f35e6754eca84ba276cfed9e681fe55345d56e0172c67bcc2d5bb` | 5477 | 2026-12-19T18:47:52Z | 100644 | IDENTICAL |
| 32 | `verify/z.h` | `003ed792c42909e712f960a1d1a967a20b7e3b00467e19f460b5afc68cf2864f` | 1051 | 2026-12-19T18:23:43Z | 100644 | IDENTICAL |

Raw pins:
- `hashes/START_{SHA256,STAT,FILELIST,DIRSTAT,SIBLING_TREE_STAT,TIMESTAMP_UTC}.txt`
- `hashes/END_*.txt`

`diff` START vs END: SHA256, FILELIST, STAT and DIRSTAT are all identical.

A further post-report pin, `hashes/FINAL_*` taken at 21:37:07Z, is also byte-identical to START in all four.

---

## 13. Audit artefacts (all inside this directory)

- `blind/`: frozen Phase A material.
  - `BLIND_VERDICTS.md`, `BLIND_NOTES.md`
  - `scripts/`, `logs/`, `run.sh`
- `hashes/`
  - pin script and START/END pins
  - `BLIND_FREEZE_SHA256.txt` and `BLIND_FREEZE_MANIFEST_DIGEST.txt`
  - `HASH_TABLE.md`, `SIBLING_TREE_DIFF*.txt`
- `replay/recurrence/`: read-only mirror (79 files).
- `unblinded/scripts/`
  - `make_replay.sh`, `run_apps.sh`, `tex_cmp.sh`
  - `chk07_dual_norms.py`, `sibling_diff_summary.py`, `hash_table.py`
- `unblinded/logs/`
  - `official_reproduce.log`, `driver128_*.log`, `cc128_*`, `nm128_*`, `ctl128_*`, `run128_*`
  - `tex_cmp.log`, `chk07_dual_norms.log`, `toolchain.txt`, `tmp_listing_{before,after}.txt`
- `unblinded/build128/`, `unblinded/texbuild/`: my own build outputs.
- `TIMELINE_UTC.txt`: append-only.
