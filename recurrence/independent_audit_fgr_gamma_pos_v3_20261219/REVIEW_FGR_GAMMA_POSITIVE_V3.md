# REVIEW — `frontier_c_fgr_gamma_positive_v3`

**Strict blind hostile cross-model audit: mathematics plus native C FLINT/Arb code**

| Field | Value |
|---|---|
| Target | `recurrence/frontier_c_fgr_gamma_positive_v3/`. Title: "A full-arc forcing estimate for a pure star". 18 pp.; `paper/main.tex` has 1488 lines; 25 files under `PACKAGE.sha256` plus the manifest itself. |
| Role | A load-bearing foundation that v4 and v5 import. |
| Audit directory | `recurrence/independent_audit_fgr_gamma_pos_v3_20261219/`, the only location written. |
| Auditor | Claude Opus 5.5 (`claude-opus-5-5`), cross-model. No earlier review of this package was opened. |
| Window (UTC) | 2026-12-19T18:46:06Z to the AUDIT END entry in §10. |
| Toolchain | Apple clang 17.0.0; FLINT 3.6.0 with Arb (`/opt/homebrew`); pdfTeX 1.40.29 (TeX Live 2026); Poppler; Python 3.10.14 (miniforge) with numpy 2.2.6, scipy 1.15.3, mpmath 1.3.0, sympy 1.14.0. |
| Isolation | `TMPDIR`, `TMP` and `TEMP` point to `audit/tmp`. OMP, OpenBLAS, vecLib, MKL and NumExpr each use one thread. `python3 -B` throughout. Zero git commands and zero registry or handoff writes. Target and all siblings treated as read-only. Commands ran in the foreground with logs redirected into the audit directory. |

---

## 0. Verdict

**Every certified claim of the package holds. There is no fatal, substantial or local gap.**

| F | SG | LRG | FS | ES | (OBS, not defects) |
|:-:|:-:|:-:|:-:|:-:|:-:|
| **0** | **0** | **0** | **2** | **1** | 14 |

**The four headline claims are certified by native Arb balls, replayed at 128 and 192 bits, and confirmed by independent blind computation:**

| Claim | Certificate | Independent check |
|---|---|---|
| b\_\* > .005(b²−a²) on every resonant orbit with G > 0, on 𝗌 | Minimum of the certified chain is .005074 (bucket 0) | True minimum of b\_\*/G is .029137 |
| 10.03 < (C,g\_d)\_X < 10.28 | Native radial pairing (C\_a,g\_d) ∈ [10.1523586, 10.1523668]; the cutoff chain gives (10.0340, 10.2713) | 10.152304 |
| (b\_\*,y\_d)+(C,g\_d) ∈ (8.65, 9.30) | Combination of (fit) and the pullback bound | 8.956892 |
| ‖TW+b\_\*‖\_Y ≤ 1e-4 ⇒ ‖W‖\_X < 16000 | Coercivity coefficient .07580; .07453 is needed | Positive root 15904.98 |

**What is not certified, and is correctly disclosed as open:**
- The two boxed premises of (open): M(B,g\_d) > −7.2 and ‖Pg\_d − T\*y\_d‖\_X < 8e-5.
- Consequently v3 does **not** establish Γ(h) > 0, and Rung 7 remains open.
- Downstream packages (v4/v5) may import the certified bounds above. They may not import Γ > 0.
- My float evidence is consistent with both premises but certifies neither:
  - M(B,g\_d) ≈ −5.95691 by an independent principal-value computation;
  - the exterior part (r > z(0)) of the dual defect is ≈ 8.5e-8.

**Package integrity:**

| Check | Result |
|---|---|
| Target files, START vs END | 26/26 identical in content and stat (size, mtime, ctime, inode, mode) |
| `PACKAGE.sha256` | 25/25 |
| `INPUTS.sha256` | 71/71 |
| Negative controls | 6/6 rejected at the named assertion, at both precisions |
| 128-bit output | Byte-identical to `cap.log` |
| 128-bit vs 192-bit output | Byte-identical |
| Final TeX log | 0 warnings |
| PDF | Byte-identical, 18 pages, confirmed with `cmp` |

---

## 1. Severity legend

| Code | Name | Meaning |
|---|---|---|
| F | Fatal | The result is false, or the proof fails irreparably. |
| SG | Substantial Gap | A new argument or a stronger hypothesis is needed. |
| LRG | Local/Repairable Gap | Standard tools repair it without changing the statement. |
| FS | Formula Slip | A wrong constant, sign or index that changes no result. |
| ES | Editorial/Scope Slip | Wording, metadata, citation or scope only. |
| OBS | Observation | Not a defect; recorded for downstream users and maintainers. |

---

## 2. Final findings

### 2.1 Counted findings

| ID | Sev | Where | Finding | Consequence |
|---|---|---|---|---|
| FS-1 | FS | §4, L416–418 | On 𝗌 the t-cost "3e-14" does not follow from the displayed "it suffices" bounds \|y−Y\_c\| < 5e-15 and \|q−q\_c\| < 2e-15 on s ≤ 16, which give 2·5e-15 + 16·2e-15 = 4.2e-14. It does follow from the stated comparison bounds (k−1)s/40 and (k−1)/10, which give 2.4e-14. `estimate.c` L25 uses 3e-14; the actual thin cost is 4.4e-15 (§6.2). | The effect on (loc) is about 1.6e-14 against a margin of 5.8e-11. **No result changes.** |
| FS-2 | FS | §5, L540–542 | "3e-11 each in derivative". For the second coefficient (K⁰G₁+ℋG₀), the worst-case split of the joint bound \|(ρ−ρ\_c)\_s\|+\|(q−q\_c)\_s\| < 1e-11 gives 3.44e-11, via 6·s·δq\_s·(G₁)\_s. | That coefficient enters E\_s only multiplied by δ ≤ .010. **No consequence.** |
| ES-2 | ES | §2 (real), §11, bibliography | The imported estimates rest on unrefereed local manuscripts, and [second] cites a companion `HANDOFF.md` as the source of the cancellation (real). | Disclosed in §11 ("Independent proof review is pending"). The identity (real) is proved in the text, so nothing mathematical depends on the handoff. |

### 2.2 Withdrawn in Phase B

| ID | Blind finding | Reason for withdrawal |
|---|---|---|
| ES-1 | (seed): the displayed rounded chain (b\_\*,y\_v) > 5.54 minus 1/32 gives only N > 5.50875, and 5.51/5.20 does not give > 1.06. | `trace.c` subtracts 1/32 from the **unrounded** enclosure before rounding, as the paper says. The native enclosures are N ∈ [5.51347, 7.71997] and N/‖D\_g‖ ∈ [1.06211, 1.64152], so both lower bounds are certified. The displayed chain is a rounded summary only. |

### 2.3 Observations (not defects)

**From Phase A (blind)**

| ID | Observation |
|---|---|
| OBS-1 | The tail bound 2e35·1.2^(−1001)/(1−1/1.2) may omit the standard factor 2 in \|a\_n\| ≤ 2Mρ^(−n). Both versions, 6.6e-44 and 1.3e-43, are below 1e-42. |
| OBS-2 | The disk-lemma test omits the factor (1+d₀/(3r)) in \|y^p\|·kernel. The slack in 6h₊² absorbs it (5.67h₊² is needed). |
| OBS-3 | Two bounds need the actual ω and λ, not the imported range .294 < ω < .296. (i) θ′ ≥ 1/(M√L) > .51 needs ω > .29445; the true ω is .2951489. (ii) G−G\_z ≤ 34\|x\| needs λ > .58824; the true value gives 33.88. Both hold on 𝗌, where \|β−β\_t\| < 1e-11. |
| OBS-4 | The §4 domain-continuity paragraph is written for 𝗌. On 𝖻 it needs only u > .232 and the (k−1)s/40 depth change. Independent 𝖻 curves give l ≤ 2.5594 and b ≤ 3.19, so the margins are ample. |
| OBS-5 | "(C\_t,g\_d) … by \eqref{row}" refers to the ‖g\_d‖ < 2.23 entry: 10.151 − 2.23e-5 > 10.15. Correct, but a terse cross-reference. |

**From Phase B (unblinded)**

| ID | Observation |
|---|---|
| OBS-6 | **Negative-control design.** All 6 controls are accurately described in `AUDIT.md`. Three caveats: (i) `--flip-c` fires only because the claimed bound 7.73 sits .0100 above the certified upper end 7.71997; the flip moves N by 1/16. Downstream conclusions survive the flip: the mutated N/‖D\_g‖ is still > 1.074 > 1.06. (ii) The four `estimate.c` controls substitute scalars in the implication chain (reg→0, cp→0, co→.05, err→.00011). They exercise the logic, not the native enclosures. (iii) `curve.c`, `virial.c` and `volume.c` have no mutation controls; only the byte match against `cap.log` protects their outputs. |
| OBS-7 | **Manual linkage.** `estimate.c` takes about 60 literals transcribed by hand from the other programs and from the paper, with no automated linkage. I traced every input literal (§5.5). All are consistent or conservative: the H\_t″ error is .000985 vs .0009 in the paper; ‖C\_a‖ is entered as 5.641 vs the cap 5.64; the pullback interval [10.15, 10.155] contains (10.151, 10.154). Two literals are not printed in the paper but are products of printed facts: .0588 = .588 × .1 (λ > .588 times strip M\_Bo > .1), and 3.5 ≥ M on the inner strip (M ≤ 2/λ < 3.39). |
| OBS-8 | **Thin certified margins**, all outward-rounded and therefore valid, but little room for v4/v5 to perturb inputs: ν(arc) [33.89574, 35.67610] vs (33.89, 35.68); the Lemma 3 caps sit .007–.1% above the native values; bucket-0 b\_\*/G chain .005074 vs .005; co .07580 vs .07453 needed; balance .17 vs .169; virial-row radius 5.458e-10 vs 6e-10; max\|g\_d′\| 1.447 vs 1.5. |
| OBS-9 | **M\_Bo clamp.** The clamp M\_Bo ≥ .1 in `trace.c` `partial()` (L50) fires in exactly one a-cell, [2.07421875, 2.076171875]. That cell straddles a\_c = 2.0759125268, and its native lower bound is .06495. The clamp is justified by the imported strip fact .1 < M\_Bo < 1100 (paper L247, disclosed at L1281: "The summation also uses M\_{B\_o} > .1"). My independent M\_Bo on that cell is .22121–.22131. The clamp affects only the upper bound of ν on that one cell. |
| OBS-10 | `AUDIT.md` lists Python 3.15. The replay ran under Python 3.10.14 and reproduced byte for byte; the replay needs only the standard library. |
| OBS-11 | In `estimate.c` `endpoint()`, the variable `lam` holds β = .087112877324 ± 1e-11, not λ. The arithmetic d\_c = −h′/(3β) is correct. |
| OBS-12 | `virial` and `curve` accept and ignore unknown arguments (rc 0); `trace` and `estimate` reject them (rc 2). This is harmless because `replay.py` calls them without arguments. |
| OBS-13 | `curve.c` checks the range caps \|y−.6\| < .401 and \|ρ−.5\| < .501 at 1500 nodes. The peaks are .400000 and .499999, reached at the analytic extremes y(0) = ρ(0) = 1. They are not load-bearing because y, ρ ∈ (0,1] analytically. The near-tight sampled bound sH\_b² < .225 (peak .223707) is made uniform by the paper's second-derivative Taylor argument (L587–596, giving \|rH\_b\| < .48). |
| OBS-14 | **Quadrature remainders.** The code enters the analytic remainders as constants: virial row 1e-18, pullback 1e-6, volume 1e-21 (speed) and 1e-16 (radial). They come from the paper's ellipse envelopes, through the Gauss remainder 4M\_e τ^(−2n)/(1−τ^(−1)). Neither the code nor I recomputed M\_e in Arb. My independent float quadratures agree with the native midpoints (row 1.115e-12 vs 1.087e-12; pullback 10.152304 vs 10.15236), which is consistent with remainders far below budget. |

---

## 3. Result-by-result table

Native enclosures are unrounded 128-bit Arb balls from instrumented bench copies. Those copies differ from `verify/` only by inserted print lines, and their un-instrumented output is byte-identical to `cap.log`. Independent values are blind float computations (Phase A) unless marked B (Phase B).

| # | Result / claim | Paper | Native enclosure (128-bit) | Independent value | Verdict |
|---|---|---|---|---|---|
| **Theorem 1** (`tmain`) | | | | | |
| 1 | b\_\*/G on every resonant orbit with G > 0 (𝗌) | > .005 | Certified chain: .999(.230·51/800 − tol/gap) = .005074, .012825, .006799 in buckets 0/1/2. For ℓ < .006: .15·.24/4.17 = .00863. | min b\_\*/G = .029137. Bucket residuals 8.5e-8, 4.8e-7, 2.2e-6 vs tolerances .00023, .00073, .0165 (B). | ✓ |
| 2 | ‖b\_\*‖\_Y | (1.08, 1.44) | [1.08187, 1.43419] | 1.278680 | ✓ |
| 3 | ν(arc) | (33.89, 35.68) | [33.89574, 35.67610] | 34.776458 | ✓ (tight) |
| 4 | ‖∂\_{p\_r}S₀‖\_w | < 61 | √ of cap 58.18605 → 1.001(58.2+1.54) = 59.80 | 58.185 | ✓ |
| 5 | ‖B‖\_w | < 10.2 | √ of cap 8.98941 → chain 10.029 | 8.98938 | ✓ |
| 6 | ‖C‖\_X | < 6 | Cutoff cap 5.625165 → chain 5.8979 | 5.62513 | ✓ |
| 7 | ‖TW+b\_\*‖ ≤ 1e-4 ⇒ ‖W‖\_X | < 16000 | co = .07580; co·16000² > 1130·16000 + 1e6 | Positive root 15904.98 | ✓ |
| 8 | \|u − u₀\| on 𝗌 | < 2e-10 | e/1.28 = 1.41496e-10 | 3.99e-12 on the k = 1 curve; 4.03e-12 at the analytic circular end (B) | ✓ |
| 9 | \|u − u₀\| on 𝖻 | < .002 | .00193369 | ≤ 4.34e-4 at β ± .000115, k−1 = 1e-4 (B) | ✓ |
| 9a | Strip predictor (auxiliary) | < .010 | .0097645 | ≤ 3.16e-3 at d = .995, 1.005 (B) | ✓ |
| **Theorem 2** (`tdual`) | | | | | |
| 10 | (b\_\*,y\_v)\_Y | (5.54, 7.76) | [5.54472, 7.75122] | 6.742083 | ✓ |
| 11 | ‖y\_v‖\_Y, ‖T\*y\_v‖\_X | (5.13, 5.41), (4.74, 5.24) | [5.13923, 5.40554], [4.74141, 5.23224] | 5.273182, 4.989753 | ✓ |
| 12 | N (virial pair) | (5.51, 7.73) | [5.51347, 7.71997] | 6.710833 | ✓ |
| 13 | ‖D\_g‖\_X (virial pair) | (4.70, 5.20) | [4.70294, 5.19104] | 4.949917 | ✓ |
| 14 | N/‖D\_g‖ | (1.06, 1.65) | [1.06211, 1.64152] | 1.355747 | ✓ |
| 15 | (b\_\*,y\_d)\_Y | (−1.38, −.98) | [−1.37618, −.98869] | −1.195412 (B); scout −1.19542110 | ✓ |
| 16 | ‖y\_d‖\_Y | (.94, .99) | [.94355, .98201] | .962832 (B) | ✓ |
| 17 | ‖Tg\_d‖\_Y | (1.63, 1.91) | [1.63242, 1.90298] | 1.772674 (B) | ✓ |
| 18 | ‖g\_d‖\_X | (2.01, 2.23) | [2.01092, 2.22339] | 2.119826 (B) | ✓ |
| 19 | \|(D\_{g\_d},Ψ)\_X\| | < 6e-10 | [−5.447e-10, 5.469e-10]: 150 Gauss subpanels, 2 omitted (<1e-14 each), tail-layer cost 2e-6 × 1.14e-7 ≈ 2.3e-13 | Row is 1.115e-12 at β\_t. Budget from \|β−β\_t\| < 1e-11 is 4e-11·∫r³\|g\_d′\| = 4.744e-10 (B). | ✓ (≈9% margin) |
| 20 | Radial pullback (C\_a,g\_d) | (10.151, 10.154) | [10.1523586, 10.1523668] | scout 10.15236278 (B) | ✓ |
| 21 | (C,g\_d)\_X | (10.03, 10.28) | cp = [.999,1.001]·([10.15,10.155] ± .106) ⊂ (10.0340, 10.2713) | 10.152304 via the bulk true-mode C (B) | ✓ |
| 22 | (b\_\*,y\_d)+(C,g\_d) (corollary) | (8.65, 9.30) | Combination of #15 and #21 | 8.956892 (B) | ✓ |
| 23 | Implication (open) ⇒ Γ > 8e-9 | Conditional | balance .17 > .169; √(.99²+1.91²) < 2.16; 1e-8/1.185 > 8e-9 | Replayed exactly; true denominator 2.017279 (B) | ✓ (conditional) |
| 24 | Premise M(B,g\_d) > −7.2 | **Unverified (stated)** | none | Float PV −5.9569091 (B). The method reproduces the identity value M(B,Ψ) = −5.24445305 to 2.5e-6. | **OPEN** |
| 25 | Premise ‖Pg\_d−T\*y\_d‖\_X < 8e-5 | **Unverified (stated)** | none | Exterior part r > z(0) only: 8.5e-8 (float); the K representer was validated to 1e-10. The interior part was not computed (B). | **OPEN** |
| **Lemma 3** (`bulklem`) | | | | | |
| 26 | Row w₀, r ≤ r\_e (E, sE\_s, σE\_u, σE, D\_m, B\_m) | 4.94e-6, 6.55e-5, .000452, 1.031e-6, 58.19, 8.99 | 4.9358e-6, 6.54703e-5, .000451818, 1.0303e-6, 58.18605, 8.98941 | D\_m 58.185 and B\_m 8.98938. The E-type error norms are specific to the generator route and were not recomputed. | ✓ |
| 27 | Row w, r ≤ R | 5e-6, 6.6e-5, .00046, 1.1e-6, 58.2, 8.991 | Derived from row 26 using w/w₀ < 1+1e-9 and the tail | Arithmetic replayed | ✓ |
| **Other certified statements** | | | | | |
| 28 | Cutoff-rule caps | .000019, 22.1, 4.38, 11.29, 5.64 | 1.65e-5, 22.0507, 4.36203, 11.26875, 5.625165 | ‖C‖ = 5.62513 | ✓ |
| 29 | Opposite coefficient B₋₁/((1+d)r₁) at the circle | (.24, .30) | Chain in `endpoint()` | .264587 | ✓ |
| 30 | Virial identity (c,Ψ) | −1/2 (exact) | none | −0.5000023 (blind); scout −0.50000982 | ✓ |

---

## 4. Official replay, hashes and PDF

**Isolated mirror:**
- `replay/recurrence/frontier_c_fgr_gamma_positive_v3/` holds the 26 target files (copied with `cp -p`).
- The 71 sibling inputs sit at their relative paths `replay/recurrence/<sibling>/…`, 97 files in total, all `chmod a-w`.
- PACKAGE 25/25 and INPUTS 71/71 OK, both on the originals and on the mirror.
- The `PACKAGE` inventory equals the target's regular files; there are 0 symlinks.

**Official command,** run in the mirror with output redirected to `unblinded/logs/reproduce_higher_with_inputs.log`:

```
sh verify/reproduce.sh --higher --with-inputs
```

Result: **rc = 0, 269 s.**

| Replay check | 128-bit | 192-bit |
|---|---|---|
| Inventory and receipt agree (25 files) before and after | ✓ | ✓ |
| Read-only context (71 files) | ✓ | ✓ |
| `nm -u` whitelist (curve 44 / trace 50 / virial 39 / volume 38 / estimate 36 symbols) | passed | passed |
| `--flip-bare`, `--flip-c`, `--drop-opposite`, `--drop-pullback`, `--weak-coercivity`, `--degrade-residual` | 6/6 rejected | 6/6 rejected |
| Threshold output byte-matches `cap.log`; one-byte mutation rejected | ✓ | ✓ |
| Cross-precision byte match; one-byte mutation rejected | ✓ | |
| 18 pages; final TeX log clean; five synthetic TeX warnings rejected; 3 results; 24 equations | ✓ | |
| PDF byte match; one-byte mutation rejected; SHA-256 `32e34ce1…77ff4` | ✓ | |
| Final banner | "Offline replay complete. Physical Gamma and Rung 7 remain open." | |

**Independent PDF rebuild:**
- `verify/build.sh` into a transient `.dev` inside the mirror: three pdfLaTeX passes with `SOURCE_DATE_EPOCH=1797595200` and `-no-shell-escape`. The `.dev` directory was removed afterwards.
- `cmp` against the target `paper/main.pdf`: **byte-identical**.
- SHA-256 `32e34ce178a49d0cf948e888b5cebf344e6b5770da62c87f479b8b91b1e77ff4`; 18 pages; letter; 465055 bytes.
- Final `main.log`: **0 warnings**. The only regex hit is the `infwarerr` package banner. Pass 1 has the expected undefined-reference warnings, which resolve in passes 2–3.

**Bench build:**
- The five programs were compiled at 128 and 192 bits with the replay's exact flags: `cc -std=c11 -O3 -ftrapv -fno-modules -fno-fast-math -Wall -Wextra -Wno-unused-function -Werror -DBITS=… -lflint`.
- 128-bit run times: estimate 0 s, curve 3 s, trace 4 s, virial 7 s, volume 94 s.
- The concatenated output is byte-identical to `cap.log`.
- After the replay the mirror is pristine: PACKAGE and INPUTS have 0 non-OK entries, and no `.replay.*` or `.dev` remains.

---

## 5. Code-audit findings (`verify/`, read line by line)

### 5.1 Hygiene

- **No floating point anywhere in the certificate.** `grep` finds no `double`, `float`, `*_get_d`, `strtod`, `atof` or `%f/%g/%e` in `verify/*.c` or `*.h`.
  - Every acceptance decision is an Arb comparison: `arb_lt` ×30 and `arb_gt` ×13. These hold only if they hold for the whole ball.
  - Decimal constants enter through `arb_set_str`. Fixed-point code (`orbits.h`) uses 128-bit integer products with floor/ceil direction and is trapped by `-ftrapv`.
- **No libm.** `nm -u` at both precisions shows only FLINT, Arb, arf, fmpz, MPFR and GMP symbols plus the C runtime whitelist in `replay.py`. There is no `sin`, `cos`, `exp`, `log`, `pow` or `sqrt`.
- **One thread.** `start()` in `balls.h` (L58) runs `flint_set_num_threads(1); CHECK(flint_get_num_threads()==1)`.
- **Fail-closed.** `CHECK` prints `Rejected file:line expr` and calls `exit(2)` (balls.h L11).
  - `divide` requires a denominator ball that excludes 0; `root` requires a nonnegative argument.
  - `upper`, `lower` and `rounded` use directed `arf` bounds.
  - The arena is capped at 131072 slots, and the cap is checked.
- **Driver.**
  - `reproduce.sh` sets `LC_ALL=C` and `TZ=UTC`, uses one thread, and sets `TMPDIR`, `HOME` and `XDG_CACHE_HOME` to `$PWD`. It then runs `exec python3 -I -B -W error verify/replay.py`.
  - `replay.py` checks the exact inventory, the absence of symlinks, the digests, and that the milestone evidence equals PACKAGE minus `milestone.json` with status unfiled and review pending.
  - It checks that the inputs resolve outside the package and inside `recurrence/`, and that `trial.dat` is identical to `frontier_c_fgr_gamma_positive`'s copy.
  - It compiles with `-Werror` and runs the `nm -u` whitelist. It requires rc = 2 and the named reason for each control. It byte-matches outputs and checks the TeX log (with synthetic warning controls), the labels, page anchors including "Rung 7 remains open" on p.18, and the PDF bytes.

### 5.2 Per file

| File | Lines | Verified behaviour | Findings |
|---|---|---|---|
| `balls.h` | 61 | Arena, CHECK, directed bounds, `start()` threads; Y₀/Q₀ rational profile comparison (Shot 4, Lemma 2). Identical to the copies in `gamma_positive` and `v2`. | none |
| `profile.h` | 84 | Taylor panels of order 114 with remainder 2^(7−114); disk test `safe()`; rigorous Gauss nodes via `arb_hypgeom_legendre_p_ui_root`; β = 87112877324/10¹² exactly; k-range inflation `eta = 1e-14`. | none |
| `arc.h` | 71 | Stable Chebyshev evaluation with midpoint Taylor and Markov bounds; `local()` circular derivatives with p = 5/2 ± δ. Identical to `v2`'s. | none |
| `boundary.h` | 43 | `jets()` and `surface()` for the cutoff/pressure formula of §7. | none |
| `orbits.h` | 168 | 2^(−40) fixed point; `dn`/`up` directed products; `quo` floor division; `isqrt` verified; directed `rsqrt`; `pole()` uses two monotone bisections on a 1/65536 grid. Identical to `fgr_sign_certificate`'s. | none |
| `curve.c` | 272 | Node-sampled and box caps: profile 512 nodes; cylinder 240×80; comparison 1500; occupation 16000 boxes; circle 121 boxes. Uniformity comes from κ(n,N) and the Taylor/Bernstein arguments in the paper. All peaks are below their caps; the instrumented table is in `unblinded/bench/logs/curve_print.out`. | OBS-13 |
| `trace.c` | 221 | 512 a-cells, each with its pole interval `[b.l,b.h]` and an orbit flight of 256 angle steps.<br>**Mass:** w/w₀ ∈ [1−1e-9, 1+1e-9]. Cells whose right end c exceeds 2.0759125255 (the lower end of the a\_c interval) are hulled with 0.<br>**b\_\* box:** [.999,1.001]·([.230,.248]·y ± err), with err .00023/.00073/.0165 by b.h−a (≤.1, ≤.6, >.6). Near-circular cells (ℓ < .006) use hull(0, upper+G/10).<br>**First radial cell:** k ∈ [0,.001] from θ ≤ 2πr/√G.<br>`dnorm` uses p = r²(q−4β)/16; `field()` uses midpoint Chebyshev plus a Σi²\|c\_i\| slope bound; `Ltilde` ℓ ∈ [0,2.66] when G > .1.<br>Controls `--flip-bare` (L210) and `--flip-c` (L211). | OBS-9, OBS-6(i) |
| `virial.c` | 96 | **Row:** Σ over 150 Gauss subpanels of s²·vel·(q−4(β±1e-11)) with q ± 1e-15; 2 omitted intervals (< 1e-14), costed h·5000 (row) and h·2e8 (pullback).<br>**Tail:** layer [5.355275458, +2e-9] with \|vel\| < .01 and cost 2e-6 × the actual interval bound (1.14e-7), plus 1e-18.<br>**Checks:** count = 150, omitted = 2, \|sum\| < 6e-10; pull + 1e-6 ∈ (10.151, 10.154).<br>This resolves the blind Phase-B item 2: the layer cost is ~2.3e-13, and the frequency error is absorbed pointwise. | OBS-14 |
| `volume.c` | 134 | 62 panels × 110 nodes; speed rule with NX = 300; interval Cholesky of the moment matrices; 11 caps. Native √ values: 4.9358e-6, 6.54703e-5, .000451818, 1.0303e-6, 58.18605, 8.98941, 1.65e-5, 22.0507, 4.36203, 11.26875, 5.625165. | OBS-8 |
| `estimate.c` | 171 | Pure rational implications: `transfer`, `endpoint`, `volume`, `cutoff`, `energy`, and the final balance. Four controls. | OBS-6(ii), OBS-7, OBS-11 |
| `replay.py`, `reproduce.sh`, `build.sh` | 165 / 10 / 24 | As described in §5.1. `build.sh` accepts only `$PWD/.dev` or `$PWD/.replay.????????`. | OBS-10 |
| `scout.py` | 236 | Exploratory float only, stdout only, not part of the certificate. The smallest configuration (88 50 116 84 48) reproduced the paper's §10 numbers in 2 s. | none |
| `dual.dat`, `models.dat`, `trial.dat` | 36 / 14 / 1537 | Parsed independently by `pb_dual.py`. `dual.dat` holds 36 integers /1e15. The knot s₀ = 10.1830300953 = z(0)², and z(0) = 3.1910860370 is the largest resonant radius. `trial.dat` is identical to `frontier_c_fgr_gamma_positive`'s. | none |

### 5.3 k-range uniformity (𝗌: 0 < k−1 ≤ 1e-14; 𝖻: 0 < k−1 ≤ 1e-4)

**𝗌 (thin range).** Profiles are computed at k = 1 and inflated by the comparison bounds:
- y ± (k−1)s/40, q ± (k−1)/10, ρ ± 1e-14 and p·y^(p−1) ± 3e-14 in `profile.h`;
- q ± 1e-15 and β ± 1e-11 in `virial.c`;
- w/w₀ ∈ [1−1e-9, 1+1e-9] in `trace.c`;
- `pole()` sees the k-dependence of the arc only through β ± 1e-11.

Independent check (`pb_wide.py`, B):
- Profile differences scale linearly in k−1, at ≤ .548 of the y budget and ≤ .331 of the q budget.
- At k−1 = 1e-14: Δ(q+ρ), Δt and Δm are 1.4e-15, 4.4e-15 and 5.1e-14, against the paper's 2e-14, 3e-14 and 2e-13.
- w/w₀ − 1 ≤ 3.3e-15, against the paper's 1e-9.

**𝖻 (wide range).** It is used only for the pole predictor (#9), through `estimate.c` `transfer()` with costs (.000127, .00026, .0014) and β ± .000115.
- Independent values at k−1 = 1e-4: 1.42e-5, 4.38e-5 and 5.07e-4.
- \|u−u₀\| ≤ 4.34e-4 < .002.

### 5.4 Uniform bounds from sampling, and quadrature

**κ factors.** κ(n,N) = (1−½(nπ/(2N))²)^(−1) is computed in `transfer()`: κ(180,512) < 1.19; (100,19) product < 1.38; (70,19) < 1.22; (36,9) < 1.05; degree 9 < 1.017. κ(1000,1500) < 2.23 is used in the paper's comparison step.

**Degree bookkeeping, spot-checked:**

| Quantity | Actual degree | Claimed |
|---|---|---|
| A₀ residual | ≤ (59,18) | (70,19) |
| Small-domain residual | ≤ (95,18) | (100,19) |
| Profile | ≤ 176 | 180 |

**Quadrature.** The Gauss remainders are analytic (OBS-14). Gauss nodes and weights are rigorous Arb Legendre roots.

### 5.5 `estimate.c` literal linkage (every input traced)

| Literals | Meaning | Source | Auditor check |
|---|---|---|---|
| 1.5e-11, .0173, .00836 | A₀ residual and coefficient caps | `curve.c` caps | Peaks 1.39983e-11, .0172043, .00835084 |
| 2e-14/3e-14/2e-13; .000127/.00026/.0014 | Thin/wide differences of ρ+q, t, m | Paper §4 | §5.3 (FS-1 concerns the display only) |
| 1e-11, .000115 | β ranges | Imported (L233) | Blind Galerkin β = .087112877323 |
| 3.56, 1.31, .032, 1.28, .349 | (loc) sensitivities | Paper (loc) | Blind replay 1.41496e-10, .00193369, .0097645 |
| 1.98, 11/3 | \|1−e^(−iω𝒯)\| > 1.98, 𝒯 < 11 on the strip | Imported strip facts (L245–247) | Blind ≥ 1.99902, ≤ 10.857 |
| .916, 107, 151e-9, .14468 | Generator error ε, ‖D(g−g\_t)‖ < 107ε, unit ‖H‖ | L466–473 | ‖H‖ ∈ (.14466, .14470) |
| err .00008/.00009/.00067; rad 2.18/2.68/3.465; speed .058/.347/1.25; tol .00023/.00073/.0165; gap .024/.40/2.1 | Bucket constants for b\_\*/G | Paper §9 and `trace.c` err | Max b 2.1254/2.3495/3.1911; max\|p\_r\| .0294/.1682/1.2091; analytic G ≥ .0249/.405/2.131; residuals 8.5e-8/4.8e-7/2.2e-6 |
| .230, .248, 51/800 | f range; y\_v/G lower bound | `trace.c` box; paper | f ∈ [.23310, .24716]; y\_v/G ∈ [.12263, .12500] |
| .050339/.050411, .14466/.14470, −.0324 ± .000985, −.88 ± .03 | H′(a\_c), ‖H‖, H\_t″, Φ‴ | L706–709; `curve.c` circle caps | h′(a\_c) = .34819365 ∈ [.34789, .34848]; h″ = −.22407707 ∈ [−.2308, −.2171]; Φ‴ ∈ [−.88836, −.87470]; circle peaks .00010986 < .0009 and .00838877 < .02 |
| 5e-6, .000066, .00011, 1.1e-6, .00046, 58.2, 8.991 | Lemma 3, row w | `volume.c` row w₀ plus paper | §3 #26–27 |
| .000019, 4.38, 11.29, 5.641 | Cutoff caps | `volume.c` | 1.65e-5, 4.36203, 11.26875, 5.625165 |
| [10.15, 10.155] | Radial pullback | `virial.c` (10.151, 10.154), L1005 | [10.1523586, 10.1523668] |
| .0987, .08712 | Ω² minimum; β upper bound | Imported | Blind Ω² min .100263 |
| 13.1, 17, 6.23, 4220, 31, 6.3, 7.28 | \|Dj\|, \|j\_t\|, \|Z\|, \|Dj\_t\|, ‖r²‖ | L1020–1067 | Blind chain replay |
| .609, .281, .5925, .695 | Coercivity slabs | L1095–1118, [sign] | Blind chain |
| .846, 3.5, .0588, .8, 3.3, .003, .60, 1100 | m\_s ≤ 6G\_z, m\_\* ≥ 3e-8 G\_z | L1083–1087 plus strip facts | 16πw₀ = .84405; strip M\_Bo ∈ [.16271, .22200]; m\_\*/G\_z ∈ [.16614, .25774]; chain 5.595 < 6. `m_s` is a strip density (L252–256, L1121–1168), so M\_Bo > .1 applies (OBS-7). |
| 10.03, 7.2, 1.38, .00008, 16000, .99, 1.91, 1.185 | Final balance | #15–17, #21, (open) | balance .17 > .169; 2.15133 < 2.16; 2λ < 1.185 |

### 5.6 Negative controls (both precisions; bench matrix in `unblinded/bench/logs/controls.txt`)

| Control | Mutation | Rejected at (128 and 192) | Mutated value | Load-bearing? |
|---|---|---|---|---|
| `--flip-bare` | Reverse b\_\* in both signed pairings | `trace.c:210 arb_gt(s,"5.54")` | s ∈ [−7.751, −5.545] | **Yes**, robust (sign error caught with margin ≈ 11) |
| `--flip-c` | Reverse the real source in the virial row | `trace.c:211 arb_lt(z,"7.73")` | z ∈ [5.576, 7.782] | Yes for the stated upper bound, but threshold-tuned (.0100); OBS-6(i) |
| `--drop-opposite` | Delete B₋₁ from the circular limit | `estimate.c:82 arb_gt(reg,".24")` | reg = 0 (true value .2646) | Yes (logic-level) |
| `--drop-pullback` | Delete (C,g\_d) | `estimate.c:122 arb_gt(cp,"10.03")` | cp = 0 | Yes (logic-level) |
| `--weak-coercivity` | co → .05 | `estimate.c:145` co·16000² > 1130·16000 + 1e6 | .05 < .07453 needed | Yes (logic-level) |
| `--degrade-residual` | Dual tolerance .00008 → .00011 | `estimate.c:161 arb_gt(balance,".169")` | balance 1.45 − 1.76 = −.31 | Yes (logic-level) |
| `--bogus` (auditor) | Unknown flag | `trace.c:133`, `estimate.c:157` | none | Correctly rejected |
| `--x` (auditor) | Unknown flag to `virial`, `curve` | not rejected (rc 0) | none | OBS-12 |

In the clean run, each named assertion is the same assertion that certifies the corresponding claim.

---

## 6. Independent numerics (Phase B)

All scripts are in `unblinded/scripts/` and all logs in `unblinded/logs/`. These are float computations and are evidence, not certificates.

**6.1 `pb_dual.py`: fitted dual, bucket constants, pole predictor.**
- Parses `dual.dat` and `models.dat` independently and imports the frozen blind modules.
- g\_d: ‖g\_d‖ = 2.11982565; max\|g\_d′\| = 1.447346; g\_d′/r at r\_e = 4.973e-8, which matches the native tail midpoint.
- Virial row: 1.1151e-12 at β\_t (native midpoint 1.087e-12). d(row)/dβ = −11.696.
- (C,g\_d) with the blind true-mode C: 10.152304. Partial sums at J = 8/16/24/32 differ by 1e-7 between J = 24 and J = 32.
- Arc at GL64 = GL96: (b\_\*,y\_d) = −1.19541215; ‖y\_d‖ = .96283175; ‖Tg\_d‖ = 1.77267351; denominator 2.01727944; (b\_\*,y\_v) = 6.74208324.
- All bucket checks pass.
- u₀ against the blind u(l) curves: 3.99e-12 (k = 1); 4.14e-4 (k = 1 at β ± .000115); 3.94e-4/4.34e-4 (k = 1+1e-4 at β ± .000115); 3.16e-3/3.12e-3 (d = .995/1.005); 4.03e-12 at the analytic circular endpoint.

**6.2 `pb_wide.py`: k-range costs.** Results are in §5.3. w₀ = .0167917725 = 15/(64π²√2).

**6.3 `pb_pv.py`: independent principal value M(B,Z).**
- Method: in the d-variable, with pole subtraction and a logarithmic term for a < a\_c; plain Gauss–Legendre in B for a\_c² < A < s\*.

| Grid | M(B,Ψ) | M(B,g\_d) |
|---|---|---|
| (8,6,6,6,256) | −5.2421885 | −5.9465408 |
| (16,12,12,12,512) | −5.2444553 | −5.9569066 |
| (24,16,16,16,512) | −5.2444556 | −5.9569091 |

- The Ψ column validates the method against the blind virial-identity value −5.24445305.
- M(B,g\_d) agrees with the package scout's −5.95694158 to 3e-5. It lies 1.24 above the premise threshold −7.2.
- **This is not a certificate.** The premise remains open, as the paper says.

**6.4 `pb_exterior.py`: tail of the dual defect outside z(0).**
- §11 of the paper states that this piece must be controlled ("There T\*y\_d vanishes and Pg\_d can still have a tail").
- I built the spatial representer ρ(KV)′ = κ\_V/ρ. In the exterior there is no principal value, because every orbit reaching r > z(0) has d > 1.
- Validation: it reproduces r(KΨ)′ = r²ρ\_LE, equivalently r(PΨ)′ = r²(q−λ²), to ≤ 6e-10 at 8 radii.
- Exterior defect ‖rD\_{g\_d}′‖ on (z(0), r\_e): **8.46e-8** with NR = 24 (8.74e-8 with NR = 16).
- max\|E\| = 3.76e-7, at the corner near z(0). Grading exponents 3 and 4 converge it; the ungraded run was under-resolved there.
- This is about 1000× below 8e-5 but **covers only the exterior part of one premise**. The interior part (r < z(0), principal value) was not computed.

**6.5 Package scout.** `scout.py 88 50 116 84 48` reproduced in 2 s:

| Quantity | Value |
|---|---|
| Virial | −5.244489 + 4.744479 = −0.50000982 |
| Weight | 34.7764581 |
| M(B,g\_d) | −5.95694098 |
| (C,g\_d) | 10.15236278 |
| Bare | −1.19542111 |
| Fitted-pair N = (b\_\*,y\_d) + M(B,g\_d) + (C,g\_d) | 3.0000007 |
| Denominator | 2.01727929 |

All agree with my independent values.

---

## 7. Overclaiming check: **clean**

Every artefact keeps Γ > 0 conditional and Rung 7 open:

| Artefact | Wording |
|---|---|
| Abstract | "Two estimates needed for the test remain open. Strict positivity … remains open." |
| Theorem 2 | "Both hypotheses in the box remain unverified." |
| §11 | "Rung 7 remains open … No decision of the nonlinear problem follows." |
| `cap.log` / `estimate.c` | "Conditional only: … Neither premise certified." |
| `replay.py` | "Physical Gamma and Rung 7 remain open." The p.18 anchor "Rung 7 remains open" is enforced. |
| `AUDIT.md` | "It does not measure the missing full norm or supply the missing signed principal value." |
| `STATUS.md`, `HANDOFF.md`, `milestone.json` | Unfiled, review pending, open items listed. |

The certified statements carry their k-ranges (𝗌, or 𝖻 for the predictor only). The paper says explicitly that the full-arc lift (Theorem 6 and Proposition 7 of [cross]) means (fullarc) and (c,Ψ) = −1/2 alone cannot decide the sign. That is self-consistent.

---

## 8. Blind vs unblinded diff

| Item | Blind verdict (frozen 20:07:03Z) | Unblinded verdict | Change |
|---|---|---|---|
| (a) Dual identity and sign conventions | VERIFIED; (c,Ψ) = −0.5000023 | VERIFIED; `estimate.c` L159–164 encode the same chain | none |
| (b) Full-arc bare forcing | VERIFIED (b\_\*/G ≥ .029137) | VERIFIED; native enclosures #1–3; bucket constants checked | none |
| (c) First variation and weak pullback | VERIFIED; (C,g\_d) deferred (needs `dual.dat`) | VERIFIED: native [10.1523586, 10.1523668]; independent 10.152304 | deferred → ✓ |
| (d) Small-radiation bound | Arithmetic VERIFIED | VERIFIED (`energy()`) | none |
| (e) Pole predictor | Arithmetic VERIFIED; numeric check deferred | VERIFIED: 3.99e-12 / 4.34e-4 / 3.16e-3 | deferred → ✓ |
| (f) Virial test and slips | VERIFIED; 125/129 chains exact | VERIFIED with unrounded enclosures; 127/129 consistent (2 FS) | ES-1 resolved |
| Phase-B item 2 (row layer and frequency) | Open question (crude bound 5.5e-9) | Resolved: actual tail 1.14e-7 → 2.3e-13; frequency 4.744e-10 pointwise; radius 5.458e-10 | no finding |
| FS-1, FS-2 | FS | FS (kept) | none |
| ES-1 | ES | **Withdrawn** | ES 2 → 1 |
| ES-2 | ES | ES (kept) | none |
| OBS-1…5 | OBS | OBS (kept) | none |
| OBS-6…14 | none | New (code and package level) | +9 OBS |
| **Counts** | F0 SG0 LRG0 FS2 ES2 | **F0 SG0 LRG0 FS2 ES1** | |

The blind freeze (`hashes/BLIND_FREEZE_SHA256.txt`, 29 files, SHA-256 `901501f5…618f9`) was re-verified at 29/29 during Phase B, at END and at the final re-check. Nothing under `blind/` changed after the freeze.

---

## 9. Isolation and integrity

**Target.**
- START (18:46:11Z) and END (20:54:11Z) pins agree exactly: SHA-256 26/26, stat 26/26 (size, mtime, ctime, inode, mode), directories 3/3, symlinks 0/0.
- Pin-file digests: `START_SHA256.txt` = `END_SHA256.txt` = `18d815da…b967`; `START_STAT.txt` = `END_STAT.txt` = `9e8fb444…82c8`.
- The final re-check after all reads is recorded in §10 and in `hashes/FINAL_RECHECK.txt`.

**Imported inputs.**
- 71/71 match at END.
- Their four source packages show 0 changed entries in the tree comparison: `frontier_c_fgr_and_crossing_v2` (14), `frontier_c_fgr_gamma_positive` (18), `frontier_c_fgr_gamma_positive_v2` (17), `frontier_c_fgr_sign_certificate` (22).

**Sibling tree.** The END stat of `recurrence/` (excluding this audit) differs from the 38348-entry START snapshot:
- 135 START-only lines, including 70 deleted paths (6 in `frontier_c_alltime_negative_witness`, 64 in `frontier_c_fgr_gamma_positive_v5`);
- 2603 END-only lines;
- changes span 21 directories (`unblinded/logs/recurrence_tree_concurrent_dirs.txt`). All are other packages (v5/v6/v7, `alltime_rigidity_sub_beta3_v3`, …) or other independent audits dated 20261219;
- ctimes span 18:47:52Z–20:53:42Z, written concurrently by other sessions.

**None of these changes comes from this audit:**
- every audit write was redirected into the audit directory;
- the replay and PDF rebuild ran inside the mirror;
- no changed entry belongs to the target or to the input packages.

The raw diff is in `unblinded/logs/recurrence_tree_only_{START,END}.txt`.

**/tmp.**
- No regular file was created by any audit command.
- Two Unix sockets, `/private/tmp/zeb_def_ipc_<pid>`, created at 19:00Z and 20:01Z, belong to an unrelated process that is no longer running.
- The agent harness's own `/private/tmp/claude-501` session directory was excluded from the check.

**Other constraints.** Zero git commands. Zero registry or handoff updates; the CLAUDE.md handoff instruction was overridden as the user required. Nothing was written outside `independent_audit_fgr_gamma_pos_v3_20261219/`.

---

## 10. UTC timeline

| UTC | Event |
|---|---|
| 2026-12-19T18:46:06Z | AUDIT START: created audit dir skeleton + env.sh (TMPDIR=/Users/maxf/projects/astrophysics-open-problems/theory-stretch/landau-damping/nonlinear_3d_damping/recurrence/independent_audit_fgr_gamma_pos_v3_20261219/tmp) |
| 2026-12-19T18:46:11Z | Pinned START SHA-256 + stat of target (26 files) |
| 2026-12-19T18:46:23Z | Pinned START stat snapshot of whole recurrence/ tree excluding audit dir (sibling read-only check) |
| 2026-12-19T18:46:40Z | PHASE A (BLIND) START: opening paper/main.tex only |
| 2026-12-19T19:23:34Z | Phase A: finished full read of main.tex (1488 lines); notes in blind/READING_NOTES.md; starting blind scripts |
| 2026-12-19T20:07:03Z | PHASE A blind scripts done (identities 50/50, profile, arc, Galerkin mode beta=.087112877323, time-domain b_*/dS/B/C, pressure formula, global, chains 125/129, u(l) curves) |
| 2026-12-19T20:07:03Z | BLIND FREEZE: wrote blind/BLIND_VERDICTS.md; hashed 29 blind files into hashes/BLIND_FREEZE_SHA256.txt; blind/ made read-only |
| 2026-12-19T20:07:08Z | PHASE B (UNBLINDED) START: target re-verified against START hashes |
| 2026-12-19T20:17:02Z | Phase B: read STATUS/HANDOFF/milestone/AUDIT.md and all verify sources (reproduce.sh, build.sh, replay.py, balls.h, profile.h, arc.h, boundary.h, orbits.h, curve.c, trace.c, virial.c, volume.c, estimate.c, cap.log, PACKAGE.sha256, INPUTS.sha256, dual.dat) |
| 2026-12-19T20:17:10Z | Phase B: built isolated replay/ mirror (26 target files + 71 sibling inputs, files read-only) and unblinded/bench copy; PACKAGE 25/25 and INPUTS 71/71 OK against originals and copies |
| 2026-12-19T20:19:54Z | Phase B: START official replay: (cd replay/recurrence/frontier_c_fgr_gamma_positive_v3 && sh verify/reproduce.sh --higher --with-inputs) > unblinded/logs/reproduce_higher_with_inputs.log 2>&1 |
| 2026-12-19T20:24:23Z | Phase B: END official replay rc=0 wall=269s |
| 2026-12-19T20:24:47Z | Phase B: independent PDF rebuild via verify/build.sh into transient .dev (removed); cmp vs target main.pdf done |
| 2026-12-19T20:32:41Z | Phase B: instrumented bench copies printed unrounded enclosures; pb_dual.py independent numerics: (C,g_d)=10.152304, (b*,y_d)=-1.195412, den=2.017279, virial row 1.1e-12, u0 thin err 4e-12 / wide 4.3e-4 / strip 3.2e-3; blind freeze re-verified |
| 2026-12-19T20:37:59Z | Phase B: controls matrix (6/6 rc=2 at named assertions, 128+192), cap margins (curve/volume instrumented), k-range costs pb_wide.py (wide costs 1.4e-5/4.4e-5/5.1e-4 vs .000127/.00026/.0014) |
| 2026-12-19T20:53:46Z | Phase B (optional float): pb_pv.py independent PV M(B,Psi)=-5.2444556 (identity -5.24445305), M(B,g_d)=-5.9569091 (scout -5.95694158); pb_exterior.py r(K Psi)'=r^2 rho_LE validated to 1e-10, exterior defect norm 8.5e-8 (r>z(0)); scout.py smallest config reproduced |
| 2026-12-19T20:54:11Z | END pins: target SHA256/STAT/SYMLINKS/DIRS and recurrence-tree STAT compared to START |
| 2026-12-19T21:01:13Z | Phase B: M_Bo>=.1 clamp in trace.c partial() fires in one a-cell [2.07421875,2.076171875] (native lower .06495); justified by imported strip fact (.1<M_Bo<1100, L247) and independent M_Bo=.2212-.2213; estimate.c literal linkage traced in full to cap.log/instrumented enclosures/paper/imported list; curve.c near-tight caps checked (Taylor argument L587-596) |
| 2026-12-19T21:10:01Z | FINAL re-check after all reads: target SHA-256 vs START: IDENTICAL (26 files);target stat vs START: IDENTICAL (size, mtime, ctime, inode, mode);INPUTS.sha256 OK: 71/71;PACKAGE.sha256 OK: 25/25;blind freeze OK: 29/29; |
| 2026-12-19T21:10:01Z | REVIEW_FGR_GAMMA_POSITIVE_V3.md composed (body + generated hash/timeline tables); counts F0 SG0 LRG0 FS2 ES1 (+14 OBS); AUDIT END |

---

## 11. START/END hash table (target, 26 files)

**26/26 identical** (SHA-256 and full stat line: size, mtime, ctime, inode, mode).

| Pin file | SHA-256 |
|---|---|
| `hashes/START_SHA256.txt` | `18d815da4fbc250995676956dd2bfcb8f325b11964b15202eeb30f05e345b967` |
| `hashes/END_SHA256.txt` | `18d815da4fbc250995676956dd2bfcb8f325b11964b15202eeb30f05e345b967` |
| `hashes/START_STAT.txt` | `9e8fb4442a4d47b92f472dd81824445ce5737abba981f45f37e23653fb0682c8` |
| `hashes/END_STAT.txt` | `9e8fb4442a4d47b92f472dd81824445ce5737abba981f45f37e23653fb0682c8` |
| `hashes/START_DIRS.txt` | `7a0b76bb608a902f7a0f4f61c5855677e75f534c39dbaab2990a728beda7e4c1` |
| `hashes/END_DIRS.txt` | `7a0b76bb608a902f7a0f4f61c5855677e75f534c39dbaab2990a728beda7e4c1` |
| `hashes/START_SYMLINKS.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `hashes/END_SYMLINKS.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `hashes/START_RECURRENCE_TREE_STAT.txt` | `6f312a6a638e22aed7b576eb66c86ed740e00dd6560a817eeff9bfba20d888f2` |
| `hashes/END_RECURRENCE_TREE_STAT.txt` | `8a604d76d2d255b132ff9a6a35886a3dd3f01eee594be5b8b884f5e5dbc23c50` |
| `hashes/BLIND_FREEZE_SHA256.txt` | `901501f5ea69202773052e2aaea96ecd58ddbe8bc3110662cb19a8d769d618f9` |

**Final re-check after all reads** (`hashes/FINAL_RECHECK.txt`):

```
time_utc=2026-12-19T21:10:01Z
target SHA-256 vs START: IDENTICAL (26 files)
target stat vs START: IDENTICAL (size, mtime, ctime, inode, mode)
INPUTS.sha256 OK: 71/71
PACKAGE.sha256 OK: 25/25
blind freeze OK: 29/29
replay mirror: PACKAGE non-OK 0, INPUTS non-OK 0
```

| # | File | START SHA-256 | END SHA-256 | Size | mtime (UTC) | inode | START = END |
|---|---|---|---|---|---|---|---|
| 1 | `HANDOFF.md` | `4a3bd8219d67821d3792a046ca8667f9b7add9cf47b83a7d98b2af9c22dc9d92` | `4a3bd8219d67821d3792a046ca8667f9b7add9cf47b83a7d98b2af9c22dc9d92` | 5264 | 2026-12-19T05:11:21Z | 218023352 | identical |
| 2 | `milestone.json` | `25e08d3f84b166b2e5fe42c7677f361c4115ae40f58f395330514f43a144541f` | `25e08d3f84b166b2e5fe42c7677f361c4115ae40f58f395330514f43a144541f` | 8343 | 2026-12-19T05:12:19Z | 218023434 | identical |
| 3 | `PACKAGE.sha256` | `3847e580b5436f2cd7dfc16fd9f038514ffb7f59dbaffbc951df8e2a868c8296` | `3847e580b5436f2cd7dfc16fd9f038514ffb7f59dbaffbc951df8e2a868c8296` | 2047 | 2026-12-19T05:12:19Z | 218023436 | identical |
| 4 | `paper/main.pdf` | `32e34ce178a49d0cf948e888b5cebf344e6b5770da62c87f479b8b91b1e77ff4` | `32e34ce178a49d0cf948e888b5cebf344e6b5770da62c87f479b8b91b1e77ff4` | 465055 | 2026-12-19T05:10:11Z | 218023248 | identical |
| 5 | `paper/main.tex` | `4427e52f52722c7877b06c00962406c0c6e5d747eaea615b7e84b0e0431f671d` | `4427e52f52722c7877b06c00962406c0c6e5d747eaea615b7e84b0e0431f671d` | 62722 | 2026-12-19T05:10:09Z | 218019834 | identical |
| 6 | `STATUS.md` | `a516331d10b334f9798615806ad7ce429c28fef0b94056b84a98a93f5743d5dd` | `a516331d10b334f9798615806ad7ce429c28fef0b94056b84a98a93f5743d5dd` | 3350 | 2026-12-19T05:11:21Z | 218023350 | identical |
| 7 | `verify/arc.h` | `dac6c51d2acb44dc4a97057cd8d9c36681c4f914547150a7a43b79d93e443391` | `dac6c51d2acb44dc4a97057cd8d9c36681c4f914547150a7a43b79d93e443391` | 3281 | 2026-12-19T04:34:49Z | 218017367 | identical |
| 8 | `verify/AUDIT.md` | `2bb46e1a24a8b67e4f251a8c21d35415ae82e6b321b38b7874c679b28986112c` | `2bb46e1a24a8b67e4f251a8c21d35415ae82e6b321b38b7874c679b28986112c` | 7479 | 2026-12-19T05:11:59Z | 218023401 | identical |
| 9 | `verify/balls.h` | `92cefe0ab3238f0fe6021c30fb7b1f41bc392f0355695051e4559c5b7187f837` | `92cefe0ab3238f0fe6021c30fb7b1f41bc392f0355695051e4559c5b7187f837` | 2852 | 2026-12-19T04:31:05Z | 218016393 | identical |
| 10 | `verify/boundary.h` | `d116ae99a9c95bae0c7ba1fda69ee0152fd5f98de8c48177a06a3837113ac478` | `d116ae99a9c95bae0c7ba1fda69ee0152fd5f98de8c48177a06a3837113ac478` | 2010 | 2026-12-19T05:06:28Z | 218022587 | identical |
| 11 | `verify/build.sh` | `6e4eb8f06a4763c9f2cf50e2a673c37b5f49bef7b57723f36b138709db1d3f59` | `6e4eb8f06a4763c9f2cf50e2a673c37b5f49bef7b57723f36b138709db1d3f59` | 1036 | 2026-12-19T04:31:05Z | 218016394 | identical |
| 12 | `verify/cap.log` | `ebd38d91d946f51d1f7b49424d3cc7f6e84585631c14cc9fc6e6a31e06c91b66` | `ebd38d91d946f51d1f7b49424d3cc7f6e84585631c14cc9fc6e6a31e06c91b66` | 1048 | 2026-12-19T05:06:34Z | 218019580 | identical |
| 13 | `verify/curve.c` | `95af3fbbb689742b6988419be86d64fa1707170b9cd4b1b4d058af2512234205` | `95af3fbbb689742b6988419be86d64fa1707170b9cd4b1b4d058af2512234205` | 11672 | 2026-12-19T04:54:35Z | 218016651 | identical |
| 14 | `verify/dual.dat` | `0d03aa58423bdb23632b602365742416a4131b600201d42cc1d8745c94ac6274` | `0d03aa58423bdb23632b602365742416a4131b600201d42cc1d8745c94ac6274` | 495 | 2026-12-19T04:42:10Z | 218018713 | identical |
| 15 | `verify/estimate.c` | `180bda6230b6278db8a60b3b5e520ee2c5c0bb1bc4ea35c844aadeb1e04a45a6` | `180bda6230b6278db8a60b3b5e520ee2c5c0bb1bc4ea35c844aadeb1e04a45a6` | 9177 | 2026-12-19T05:06:28Z | 218019285 | identical |
| 16 | `verify/INPUTS.sha256` | `144f5d4524d2211985e26093d235745ea416fa4ce7ddc5a8d59264022e200486` | `144f5d4524d2211985e26093d235745ea416fa4ce7ddc5a8d59264022e200486` | 8332 | 2026-12-19T04:48:32Z | 218019791 | identical |
| 17 | `verify/models.dat` | `e7e09b025bb38b52c943572646a93ee3b8a59393f1abb9cd0d7ecd5302160de3` | `e7e09b025bb38b52c943572646a93ee3b8a59393f1abb9cd0d7ecd5302160de3` | 10630 | 2026-12-19T04:31:05Z | 218016271 | identical |
| 18 | `verify/orbits.h` | `d9ca840311f5606431f3c888ebf0fef52c2ec219dcd1667afff949b22234a219` | `d9ca840311f5606431f3c888ebf0fef52c2ec219dcd1667afff949b22234a219` | 6657 | 2026-12-19T04:34:49Z | 218017368 | identical |
| 19 | `verify/profile.h` | `138642e0689808d792e0d17bda136b3c89fe825937bd45ee0b308c17d0b55f4a` | `138642e0689808d792e0d17bda136b3c89fe825937bd45ee0b308c17d0b55f4a` | 3209 | 2026-12-19T05:04:09Z | 218016392 | identical |
| 20 | `verify/replay.py` | `bc049af783dec3973828f4fad0a3569cba9adc6e3ad9c6ecf292ff483c802c39` | `bc049af783dec3973828f4fad0a3569cba9adc6e3ad9c6ecf292ff483c802c39` | 8049 | 2026-12-19T05:10:09Z | 218019792 | identical |
| 21 | `verify/reproduce.sh` | `e61c4070bee73e4bb7d63bb4ccf3e43b67329ebc38e526c862dc64af564a7e15` | `e61c4070bee73e4bb7d63bb4ccf3e43b67329ebc38e526c862dc64af564a7e15` | 550 | 2026-12-19T04:31:05Z | 218016395 | identical |
| 22 | `verify/scout.py` | `8e934dd90dc213b4f70bf63827f3b86b854a0f140225414f2e8d3bbf7bb822ce` | `8e934dd90dc213b4f70bf63827f3b86b854a0f140225414f2e8d3bbf7bb822ce` | 9271 | 2026-12-19T05:08:14Z | 218014223 | identical |
| 23 | `verify/trace.c` | `0790344d049ac83899e1af481718f190f0849b7061cb8f624afc9200e9cb6463` | `0790344d049ac83899e1af481718f190f0849b7061cb8f624afc9200e9cb6463` | 9635 | 2026-12-19T05:04:49Z | 218017506 | identical |
| 24 | `verify/trial.dat` | `90dc8a9fb1c169b95a5c829bf052d553283c679e5cdad264a238a98425347568` | `90dc8a9fb1c169b95a5c829bf052d553283c679e5cdad264a238a98425347568` | 23280 | 2026-12-19T04:23:43Z | 218014222 | identical |
| 25 | `verify/virial.c` | `dc5b483d63be4e86d781cdeec17de9906bd0af1bfd27318f5ad08838b016bd20` | `dc5b483d63be4e86d781cdeec17de9906bd0af1bfd27318f5ad08838b016bd20` | 4079 | 2026-12-19T05:06:28Z | 218019545 | identical |
| 26 | `verify/volume.c` | `43e027eb7661ceeee492ee13c06c647040f68038f8bfca1ca8d8d9632c5b1ff7` | `43e027eb7661ceeee492ee13c06c647040f68038f8bfca1ca8d8d9632c5b1ff7` | 6565 | 2026-12-19T05:06:28Z | 218017982 | identical |

---

## 12. Audit artefacts (all inside this directory)

| Path | Content |
|---|---|
| `env.sh` | Isolation environment; `tl` timeline helper |
| `TIMELINE_UTC.log` | UTC timeline |
| `hashes/` | START/END SHA-256, stat, directories, symlinks, recurrence-tree stat; `BLIND_FREEZE_SHA256.txt`; `FINAL_RECHECK.txt`; `REVIEW_SHA256.txt` |
| `blind/` (read-only, frozen) | `READING_NOTES.md`, `BLIND_VERDICTS.md`, 13 scripts, 14 logs and data files |
| `replay/` | Isolated read-only mirror: target plus 71 inputs |
| `unblinded/logs/` | Official replay log and rc, PDF build log, original hash checks, `pb_*` logs, tree diffs |
| `unblinded/bench/` | Copies of `verify/` sources, instrumented copies (`*_print.c`, `trace_clamp.c`), builds, logs (`nm_u_*`, outputs, `controls.txt`, `*_print.out`, `trace_clamp.out`) |
| `unblinded/scripts/` | `make_instrumented.py`, `pb_dual.py`, `pb_wide.py`, `pb_pv.py`, `pb_exterior.py`, `compose_review.py` |
| `unblinded/pdf/` | Rebuilt PDF (`cmp`-identical), final log, pass transcripts, `pdfinfo` |
| `tmp/` | Scratch (`TMPDIR`) |
