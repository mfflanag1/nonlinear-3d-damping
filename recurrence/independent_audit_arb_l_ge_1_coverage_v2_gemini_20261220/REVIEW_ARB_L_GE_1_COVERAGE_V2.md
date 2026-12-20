# Strict Blind Hostile Cross-Model Audit: Nonradial Domain-Coverage Verifier (v2)

- **Target:** `recurrence/independent_arb_verifier_l_ge_1_coverage_v2/` (76 files, strictly read-only throughout)
- **Auditor:** Gemini (3rd independent model family; cross-model hostile audit of Codex v2 package, complementing Claude Opus 5.5's v1 audit)
- **Audit Date (UTC):** 2026-12-20 (`06:05:27Z` – `06:40:08Z`)
- **Audit Directory:** `recurrence/independent_audit_arb_l_ge_1_coverage_v2_gemini_20261220/`

---

## Executive Verdict

**PASS — ZERO Fatal, ZERO Substantial Gap, ZERO Locally Repairable Gap, ZERO Formula/Sign Slip.**

All **40/40** native C++ geometry traces (10 nonradial configurations `A`–`J` × 2 Lane–Emden stars $k \in \{3/2, 2\}$ × 2 export precisions $\{160, 224\}$) are authentic direct C++ executions with **ZERO reconstructed rows**, covering **13,124 strips** and **5,620,276 retained boxes** with **0 uncovered orbit regions**, **0 missing `(0,R)` or `(C,C)` extreme corners**, and **0 positive-frequency slab gaps or open junctions** across $\ell = 1$, $\ell = 2$, $\ell = 3..10$, and $\ell \ge 11$.

**Both v1 C tooling LRGs** from `independent_audit_arb_l_ge_1_coverage_20261219/REVIEW_ARB_L_GE_1_COVERAGE.md` (**LRG-1**: angular endpoints & energy-bin source binding; **LRG-2**: missing terminal strip routed to the circular-corner `gap("J-max")` detector with exit 1) are **genuinely closed** and independently stress-tested by both the package's **28/28** mutation controls (`14` plants + `9` audit probes + `5` source mutations) and **8** additional auditor hostile mutations (`H1`–`H8`).

In isolated Phase B replay, **both** `sh verify/reproduce.sh --with-inputs` (`rc=0`, real `23.12 s`) **and** the full live trace regeneration `sh verify/reproduce.sh --with-inputs --fresh-traces` (`rc=0`, real `908.37 s`, user `899.61 s`, single-threaded) passed cleanly, regenerating all **40/40** native C++ scans from scratch with **100% byte-for-byte stdout equality**, rejecting all **28/28** controls, passing all **4/4** CAP integer assemblies, and producing a **byte-identical** 4-page `COVERAGE_REPORT.pdf` (`13,525` bytes). Release 35's `+260,000` printed first-star scan discrepancy (`1,259,728` / `3,070,138` vs true header sum `999,728` / `2,810,138`) is independently verified and honestly disclosed. **Rung 7 remains OPEN**, as truthfully stated across `COVERAGE_REPORT.md`, `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md`, and `milestone.json`.

### Severity Tally (Blind vs. Final)

| Severity | Blind (Phase A, frozen `06:23:32Z`) | Final (after unblinding & `--fresh-traces` replay) | Change |
|---|---:|---:|---|
| **F** (Fatal) | **0** | **0** | unchanged |
| **SG** (Substantial Gap) | **0** | **0** | unchanged |
| **LRG** (Locally Repairable Gap) | **0** | **0** | unchanged (both v1 LRGs closed) |
| **FS** (Formula/Sign Slip) | **0** | **0** | unchanged |
| **ES** (Exposition/Scope) | **7** | **7** | unchanged (`ES-3` & `ES-5` context noted in `verify/AUDIT.md`) |

The blind verdict record `blind/BLIND_VERDICTS.md` (SHA-256 `f0ae0c260a74265d6ef070aa2dfee06824b5af57dbf9d57e16e8348d72efe032`) and 23 supporting blind Phase A reports, scripts, and logs were hash-frozen in `hashes/BLIND_FREEZE_SHA256.txt` (`52ba20c645285d3d876c8d271bf682941b0a8b496d1a4cd88ed7ec03b6d08d41`) at `2026-12-20T06:23:32Z`, strictly before reading `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md`, `milestone.json`, `PACKAGE.sha256`, or `verify/INPUTS.sha256` and strictly before executing `reproduce.sh`. All 24 frozen blind files re-verified `OK` (`0` mismatches) after replay.

---

## 1. Master Verification Table

| Audit Dimension | Requirement / Claim | Independent Verification Method | Result |
|---|---|---|---|
| **C Arb verifier linkage & threading** | 0 direct `libm` imports (`nm -u`, `otool -L`); `flint_set_num_threads(1)` enforced | Fresh compile of `src/*.c` (`-std=c11 -Wall -Wextra -Werror -O2 -fno-fast-math -ffp-contract=off`); `nm -u` (79 syms: 43 FLINT/Arb + 36 libc), `otool -L` (`libflint.24.0.dylib` + `libSystem.B.dylib`), byte-identical to `results/{imports,libraries}.txt`; `src/main.c:88-89` | **PASS** |
| **Native C++ scan linkage & builds** | 3 unmodified `geometry.h` headers (`dip`, `quad`, `hd`); 0 math imports | Live recompilation of `observed.cpp` (`+28/-0` pure-observer diff from R35 `geom_dump.cpp`); 3/3 executable SHA-256, `nm -u` (74 syms each), `otool -L` match `builds.json` bit-for-bit; `c++filt` on all 42 `__Z` syms confirms 0 math imports (`sqrt` lowers to ARM64 `fsqrt`) | **PASS** (see `ES-4`) |
| **v1 LRG-1 closure** | Angular endpoints & energy-bin conventions bound to source | Line-by-line audit of `src/spec.c:142-149,177-186`, `src/orbits.c:41-49,135`, `verify/trace.inc:3-5`; 5/5 package source mutations (`axis`, `Q-count`, `Q-edge`, `H-count`, `H-clamp`) + auditor mutations `H7`, `H8` rejected (exit 2) | **CLOSED / PASS** |
| **v1 LRG-2 closure** | Missing terminal strip containing `C` reaches `gap("J-max")` (exit 1) | Line-by-line audit of `src/orbits.c:205` (`edge <= p->circle*STEP` before count `check()`); verified by plant 12, probe `M2b` (`B_200_224`), plus auditor mutations `H2` (`B_150_160`, odd `circle=467`, `da=2`) and `H3` (`A_150_160`, `da=1`) -> all exit 1 `J-max` | **CLOSED / PASS** |
| **40/40 Native traces & `TRACES.sha256`** | Authentic C++ logs, ZERO reconstructed rows; 13,124 strips / 5,620,276 boxes; 0 holes/corners/seams | Full independent parse of all 40 `.log` files + `TRACES.sha256` (41/41 SHA-256 OK); bit-exact binary64 replay of all 13,124 `last_hh`, 12,792 `stop_hh`, and 5,620,276 interior boxes; 13,124/13,124 `strips.tsv` match; 52/52 upstream CAP ledger cross-checks; **40/40 live fresh-trace replay byte-identical** | **PASS** (see `ES-1`, `ES-2`, `ES-3`) |
| **Independent Lane–Emden ODE & $b_*(a_0)$ cut** | Certified $C$, $R$, knot margins $> 2^{-45}$, continuous $h=0$ coverage | Independent 50-digit `mpmath.odefun` integration: $k=3/2 \Rightarrow C=3.649586936354988774\dots, R=6.896848619376960375\dots$ (`467, 882`); $k=2 \Rightarrow C=4.878460469911270297\dots, R=9.535805344244850444\dots$ (`624, 1220`); min retained margin `7.585e-6`, min stop margin `1.815e-7` (`>6\times 10^6` above $2^{-45}$), min continuous $b_*(a_0)$ margin `1.223e-6` | **PASS** |
| **Frequency coverage ($\ell \ge 1$)** | Zero slab gaps, zero missing endpoints, exact joins to TeX tails | Independent exact `fractions.Fraction` unions directly from raw ledgers: D `947` (`k=3/2`) & `921` (`k=2`) on `[0,24]` (0 gaps/overlaps); Q `2,596` on `[0,64]` (0 gaps/overlaps); H `424` bands + uniform + `1,784,192` FLINT `fmpz` radial endpoint checks/prec | **PASS** |
| **`LEMMA_TO_CODE_MAP.md`** | 173/173 line ranges match actual source files | Automated + manual extraction of all 173 ranges across 101 files: **173/173** files exist & in-bounds, **9/9** numbered theorem environments exact, **14/14** `V/src/*.c` refs clean, **6/6** prose refs & **5/5** native refs accurate; **40/173** inherited upstream `R/D/Q/H/O` boundary/prose nits documented | **PASS w/ ES-5** |
| **Mutation controls (28 package + 8 auditor)** | 14 plants + 9 probes + 5 source mutations rejected | Replayed via `reproduce.sh` (14/14 exit 1 matching `plants.log`, 9/9 + 5/5 matching `mutations.log`) + 8 extra auditor hostile tests (`H1`–`H8`) | **PASS** |
| **Release 35 `+260,000` discrepancy** | Honest disclosure & exact audit | Parsed all 20 `scan/*.scan.txt` headers & `scan_run.log`: `999,728 + 1,810,410 = 2,810,138` retained boxes (`2,816,534` `Geom` calls with 6,396 sign stops) vs `VERIFICATION_REPORT.md:241,337` (`1,259,728` / `3,070,138`, excess `+260,000`); accurately disclosed in `COVERAGE_REPORT.md`, `STATUS.md`, `AUDIT.md`, `milestone.json` | **PASS** |
| **Isolated replay (`--with-inputs` & `--fresh-traces`)** | Clean serial offline replay + byte-identical PDF | Isolated `replay/` copy: `--with-inputs` `rc=0` (`23.12 s`); `--with-inputs --fresh-traces` `rc=0` (`908.37 s`, 40/40 fresh traces byte-identical to archived stdout); `COVERAGE_REPORT.pdf` (`13,525` bytes, 4 pages) byte-identical to original target; 0 leftovers | **PASS** |
| **Target immutability (START vs. END)** | 76/76 target files untouched; zero git; zero `/tmp` | `START_SHA256.txt == END_SHA256.txt` (`a7a5621f...cc2`), `START_STAT.txt == END_STAT.txt` (`fad43f6d...c64`), `PACKAGE.sha256` 75/75 OK, `INPUTS.sha256` 433/433 OK at END | **PASS** |

---

## 2. Config-by-Config Native Coverage Summary (40/40 Authentic Traces)

Every row below was independently parsed from `results/native/{A..J}_{150,200}_{160,224}.log`, matched row-by-row against `results/strips.tsv` (13,124/13,124), verified against independent 50-digit `mpmath` ODE integration and bit-exact binary64 `energy_upper`, cross-checked against all 52 upstream CAP ledgers, and regenerated live byte-for-byte via `--fresh-traces`:

| Cfg | Pkg | CAP Calculation | Sides (`/4096`) | `NT, PN` | `k=3/2` Strips / Boxes | `k=2` Strips / Boxes | Stops `k=3/2`; `k=2` (`h<0`, `R`) | v1 Status -> v2 Native | 160-bit | 224-bit |
|---|---|---|---|---|---:|---:|---|---|---|---|
| **A** | `dip` | Dipole first static, kinetic | 32×32 | 512, 32 | 468 / 221,827 | 625 / 401,878 | 453,15; 613,12 | Reconstructed -> **Native** | PASS | PASS |
| **B** | `dip` | Dipole signed moment | 64×32 | 512, 32 | 234 / 111,135 | 313 / 201,242 | 226,8; 307,6 | Reconstructed -> **Native** | PASS | PASS |
| **C** | `dip` | Dipole second static, far | 64×64 | 512, 32 | 234 / 55,634 | 313 / 100,695 | 226,8; 307,6 | Reconstructed -> **Native** | PASS | PASS |
| **D** | `dip` | Dipole tail | 64×64 | 128, 32 | 234 / 55,634 | 313 / 100,695 | 226,8; 307,6 | Ledger -> **Native** | PASS | PASS |
| **E** | `quad` | Quadrupole tail, cone | 64×64 | 128, 32 | 234 / 55,634 | 313 / 100,695 | 226,8; 307,6 | Ledger -> **Native** | PASS | PASS |
| **F** | `quad` | Quadrupole ordinary | 64×32 | 256, 32 | 234 / 111,135 | 313 / 201,242 | 226,8; 307,6 | Reconstructed -> **Native** | PASS | PASS |
| **G** | `quad` | Quadrupole far | 64×64 | 256, 32 | 234 / 55,634 | 313 / 100,695 | 226,8; 307,6 | Reconstructed -> **Native** | PASS | PASS |
| **H** | `quad` | Quadrupole slow | 64×64 | 256, 128 | 234 / 55,634 | 313 / 100,695 | 226,8; 307,6 | Reconstructed -> **Native** | PASS | PASS |
| **I** | `quad` | Large-degree constants | 64×64 | 128, 64 | 234 / 55,634 | 313 / 100,695 | 226,8; 307,6 | Ledger -> **Native** | PASS | PASS |
| **J** | `hd` | All degrees $\ell \ge 3$ | 32×32 | 256, 256 | 468 / 221,827 | 625 / 401,878 | 453,15; 613,12 | Ledger -> **Native** | PASS | PASS |
| **Σ (1 prec)** | — | 10 configurations | — | — | **2,808 / 999,728** | **3,754 / 1,810,410** | **2,714,94; 3,682,72** | **20/20 Native** | PASS | PASS |
| **Σ (2 precs)** | — | **40 native traces** | — | — | **5,616 / 1,999,456** | **7,508 / 3,620,820** | **12,792 sign; 332 radius** | **40/40 Native (0 recon.)** | **13,124 strips / 5,620,276 boxes** | |

- **Newly native 6 configs (`A, B, C, F, G, H`, 24 runs):** `7,656` strips / `3,434,892` boxes; **4 previously ledgered configs (`D, E, I, J`, 16 runs):** `5,468` strips / `2,185,384` boxes.
- **Why `*_160.log` and `*_224.log` have identical row bodies and byte sizes:** Bit-level decoding of all 107 byte patches in `verify/table-bytes.txt` (`70` for star 150, `37` for star 200) proved that `160/*.bin` and `224/*.bin` differ **strictly** in `header.bits` (4 bytes/star) and near-origin `tab[1..62].H` / `tab[2].m`, with **zero** byte differences in `tab.w`, `tab.d`, `header.{R, C, pi, coef}`, or `trig[0..65536]`. Because strip counts `N`, radius stops `R.h*4096`, and `Geom::h.h = hi(-bot.m.l * 0.5)` depend strictly on `R.h`, `C.h`, `tab.w`, and `tab.d`, all 20 `(cfg, star)` pairs mathematically must produce bit-identical row geometry and hex floats (differing only in equal-length metadata fields: `160` vs `224`, 64-char table SHA-256, and 32-char microsecond UTC timestamps).

---

## 3. Phase A Audit Details (C/C++ Code, Closure of Both v1 LRGs, Extra Hostile Mutants)

### 3.1 Line-by-Line Audit of `src/*.c` & Mathematical Verification
Every line of all 7 C files (`src/coverage.h`, `main.c`, `spec.c`, `orbits.c`, `profile.c`, `spectra.c`, `high.c`) was audited:
- **`src/profile.c`:** Re-derived the complex-disk Banach contraction on $|r| \le 1/2$ (displacement $\le (5/4)^4/24 \approx 0.1017 < 1/4$, Lipschitz $\le 4(5/4)^3/24 \approx 0.3255 < 1$), Cauchy remainder $(5/4)\sum_{j\ge 33}(2j+1)16^{-j} \approx 2^{-125.6} < 2^{-123}$ on $r \le 1/8$, Miller recurrence for $y^p$, bootstrap tube positivity argument preventing first-zero crossing on $[r, r+h]$, degree-24/23 Taylor Horner evaluation with shared degree-25 tube Lagrange remainder, two-step concave/lower-slope $R$ bracket, and 45-step monotone bisection of $W' = -(y + v)$ for $C$. Zero bugs.
- **`src/high.c`:** Verified 64-bit signed overflow bounds on every arithmetic step (`999 * mass * U32 <= 999 * 2^52 < 2^62 < 2^63-1` for $\ell \le 10$; weighted sums $< 2^{62}$; slope differences $|s + j(v-u)| < 2^{55}$), exact algebraic equivalence with `HIGH/verify/check_sums.py`, and exact FLINT `fmpz` radial endpoint inequalities across all 1,784,192 endpoint checks per precision.
- **`src/spectra.c` & `src/main.c`:** Verified exact `10^-15` `int64_t` comparison lattice, open/closed endpoint tracking in `spectrum()` (catching single missing points like plant 8), exact matching of all raw D/Q ledgers and `cells*.tsv`, and strict single-threaded `flint_set_num_threads(1)` enforcement.
- **`src/orbits.c` & `src/spec.c`:** Verified closure of BOTH v1 C tooling LRGs:
  - **v1 LRG-1 (CLOSED):** Removed the tautological `panels(n)` check; added full 65,537-entry sine-table monotonicity & `[0, 1]` axis enclosure check (`orbits.c:41-49`), divisibility `65536%nt==0 && nt%pn==0` (`orbits.c:135`), native runtime knot/axis check (`trace.inc:3-5`), and lexical guards in `spec.c:142-149,177-186` covering `knots()` and both turning/polar panel loops in all 3 `geometry.h` headers plus the 256 closed energy bins in `Q/verify/degree.cpp` and 512 clamped floor-indexed bins + envelope loop in `H/verify/mesh.h`.
  - **v1 LRG-2 (CLOSED):** `orbits.c:205` now routes any missing terminal strip (`edge <= p->circle*STEP`) directly to `gap("J-max", p->circle, edge, (p->circle+1)*STEP)` with exit 1 BEFORE aggregate `check()`.

### 3.2 Auditor's Extra Hostile Mutation Controls (`H1`–`H8`, Beyond Package's 28 Controls)
Executed on a disposable mirror inside `tmp/hostile_mut/` using our independently compiled `coverage` binary:

| ID | Hostile Mutation | Component Tested | Exit | Observed Result |
|---|---|---|---:|---|
| `H1` | Drop strip `0` (containing `(0,R)`) from `A_150_160.log` | C verifier | `1` | `REJECT 0 strip-gap index=1 left=0 right=7812500000000 unit=1e-15` |
| `H2` | Drop terminal strip `233` from `B_150_160.log` (odd `circle=467`, `da=2`) | C verifier (v1 LRG-2) | `1` | `REJECT 0 J-max index=467 left=3640625000000000 right=3656250000000000 unit=1e-15` |
| `H3` | Drop terminal strip `467` from `A_150_160.log` (`da=1`) | C verifier (v1 LRG-2) | `1` | `REJECT 0 J-max index=467 left=3648437500000000 right=3656250000000000 unit=1e-15` |
| `H4` | Perturb `last_hh` by `+1 ULP` in `A_150_160.log` row 10 (+ forged `TRACES.sha256`) | C verifier vs. `check_native.py` | `0` / `1` | C verifier ignores exact float (`rc=0`); `check_native.py` rejects `('A_150_160.log', 10, 'last h.h')` (`ES-3`) |
| `H5` | Perturb `stop_hh` by `-1 ULP` in `A_150_160.log` row 20 (+ forged `TRACES.sha256`) | C verifier vs. `check_native.py` | `0` / `1` | C verifier ignores exact float (`rc=0`); `check_native.py` rejects `('A_150_160.log', 20, 'rejected h.h')` (`ES-3`) |
| `H6` | Change `h<0` stop to fake `R` stop (`-1`, `0x0p+0`) on `A_150_160.log` row 20 | C verifier | `2` | `ERROR src/orbits.c line 197: native stop vs table` |
| `H7` | Mutate polar panel loop in `H/verify/geometry.h` (`(z+1)*(NT/PN)+0`) | C verifier (v1 LRG-1) | `2` | `missing I t=ts[z*(NT/PN)],u=ts[(z+1)*(NT/PN)];` |
| `H8` | Mutate lower axis `i==0?I(0)` -> `i==0?I(0.01)` in `Q/verify/geometry.h` | C verifier (v1 LRG-1) | `2` | `missing ts.push_back(i==0?I(0):i==NT?I(1):unit(t*t));` |

---

## 4. Exposition & Scope Findings (`ES-1` through `ES-7`, Non-Blocking)

None of the seven findings below affects mathematical soundness, set coverage, or replay integrity (`F = SG = LRG = FS = 0`):

1. **`ES-1` — Native trace driver vs. 11 upstream CAP binaries:** All 40 traces instrument Release 35's `geom_dump.cpp` linked against the 3 unmodified `geometry.h` headers rather than instrumenting the 11 upstream CAP solver executables directly. Honestly disclosed (`COVERAGE_REPORT.md:25,61`, `STATUS.md:17`, `AUDIT.md:33`, `LEMMA_TO_CODE_MAP.md:86`), and full loop/header/compiler-flag/ledger-total equivalence across all 11 solvers was verified line-by-line.
2. **`ES-2` — 160-bit vs. 224-bit table identity on `w, d, R, C, pi, coef, trig`:** All 107 byte patches in `verify/table-bytes.txt` affect strictly `header.bits` and near-origin `tab[1..62].H` / `tab[2].m`, never `w`, `d`, `R`, `C`, `pi`, `coef`, or `trig`. The 20 224-bit scans genuinely execute `Geom` and verify all `need`/`meet` checks on the tighter near-origin `H`/`m` values, while evaluating bit-identical `h.h` cuts to the 20 160-bit scans (so the 40-trace totals `13,124` strips / `5,620,276` boxes double the single-precision totals `6,562` / `2,810,138`).
3. **`ES-3` — C-vs.-Python split for exact binary64 hex-float verification:** `COVERAGE_REPORT.md:31` writes *"The verifier compares all 13,124 final upper energy bounds and 12,792 first negative bounds with the pinned binary64 arithmetic."* Hostile tests `H4`/`H5` show that the C binary (`src/orbits.c`) verifies sign/range plus independent `keep(i,j)` and Arb `occupied()`, while exact bit-for-bit equality (`== energy_upper(...)`) runs in Python `verify/check_native.py` (unconditionally run by `reproduce.sh`, and explicitly separated in `verify/AUDIT.md:38`).
4. **`ES-4` — C++ symbol audit script looseness (`verify/native.py`, `verify/check_native.py`):** While the C verifier's `verify/imports.py` is 100% airtight (strict allowlist, zero wildcards, zero `libm`), `verify/native.py:71` checks `libm.` in `otool -L` (vacuous on macOS, where `libm` is re-exported inside `libSystem.B.dylib`) and `verify/check_native.py:60` accepts any `__Z*` mangled symbol without demangling. Independent `c++filt` demangling of all 42 `__Z` symbols across `dip`, `quad`, and `hd` confirms 0 math imports.
5. **`ES-5` — Inherited upstream `R/D/Q/H/O` boundary/prose nits in `LEMMA_TO_CODE_MAP.md` & `verify/check.py` blind spots:** All **173/173** files exist and satisfy `[1, total_lines]`, all **9/9** numbered theorem environments start on their exact `\begin{...}` lines, and all **14/14** `V/src/*.c` references are boundary- and semantically-clean. However, line-by-line audit of all 173 extracted snippets (`blind/subagent_lemma_map.md`) identified **40/173** inherited upstream `R/D/Q/H/O` refs with end-line truncations (8 B1: e.g., `#001 R/main.tex:333-347` ending on `\begin{center}`, `#025 D/main.tex:97-133` dropping `\end{equation}`, `#138 O/src/cover.c:38-191` cutting off 7 cleanup lines of `process_row`, `#156 O/VERIFICATION_REPORT.md:327-337` dropping row 338 `Phase 2 P-R1`), spillovers/mis-splits (11 B2: e.g., `#060 R/check_sums.py:28-82` starting 6 lines early in `get()`, `#013 D/main.tex:130-141`), or prose/attribution imprecisions (23 S: e.g., `#057 R/cover.cpp:377-433` missing token `solve_row` passed via row-wide matching in `check.py`, `#084 D/check_sums.py:33-37` prose *"floor times 2^36 plus one"* for `floor((v/den)*2^36)+1`, `#053` `0.50525` attribution, `#101/#102` Q tail attributions). Also `V/src/coverage.h` and `V/verify/*` (including `mutations.py` and the bottom "Native records behind page 3" prose) sit outside the `V/` line-range table. (As `verify/AUDIT.md:54` notes, semantic correspondence remains human-checked; tightening `check.py` and trimming these upstream map lines is a clean optional hygiene pass.)
6. **`ES-6` — Default `reproduce.sh --with-inputs` vs. `--fresh-traces`:** The default command quoted in `COVERAGE_REPORT.md:116` recompiles all 3 native C++ binaries bit-identically and authenticates all 40 archived traces, but requires `--fresh-traces` (~15 min serial) to regenerate all 40 traces live (as verified here in Phase B).
7. **`ES-7` — Minor exposition/cosmetic notes:** Constructed seams for the redundant cone (`spectra.c:194-196`) and H band covers (`high.c:100`) rest on lexical source guards; `verify/report.py:29` hardcodes `19 DECEMBER 2026` in the PDF footer (matching Chicago CST creation time `2026-12-19 23:14 CST`, whereas UTC trace timestamps are `2026-12-20T05:05Z–05:17Z`).

---

## 5. Phase B: Unblinded Check & Full Isolated Replay (Including `--fresh-traces`)

- **Unblinded consistency:** `STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md`, `milestone.json` (`unfiled: true`, `review.status: "pending"`, 74 payload hashes), `PACKAGE.sha256` (75 entries), and `verify/INPUTS.sha256` (433 entries) are 100% consistent with our blind Phase A findings, with honest disclosure of scope limits, Release 35's `+260,000` discrepancy, and Rung 7 remaining OPEN.
- **Isolated replay tree:** Target (`independent_arb_verifier_l_ge_1_coverage_v2/`) and all 7 sibling input paths referenced in `verify/INPUTS.sha256` were copied via `cp -Rp` into `replay/`.
- **Toolchain observed:** macOS `26.6.2` (`25G83`) `arm64`, `Apple clang version 17.0.0 (clang-1700.3.19.1)`, FLINT `libflint.24.0.dylib`, Python `3.10.14`, ReportLab `5.0.0`, pypdf `6.14.2`, `xz 5.2.6`.
- **Replay 1 (`sh verify/reproduce.sh --with-inputs`):** `rc = 0`, `real 23.12 s` (`user 19.31 s`, `sys 2.40 s`), all 13 `PASS` lines (`logs/replay_with_inputs.log`).
- **Replay 2 (`sh verify/reproduce.sh --with-inputs --fresh-traces`):** `rc = 0`, `real 908.37 s` (`user 899.61 s`, `sys 4.71 s`), single-threaded serial execution (`2026-12-20T06:24:45.818197Z` to `06:39:29.359288Z`). Every single one of the **40/40** freshly executed C++ native scans matched its archived `results/native/*.log` stdout **100% byte-for-byte** (`PASS fresh 40/40 timestamped native traces, 13124 strips, 5620276 boxes`, `logs/replay_fresh_traces.log`).
- **Independent PDF check:** Regenerated PDF via `python3 -IB -W error verify/report.py` (`0` warnings) matched the **original read-only target** `COVERAGE_REPORT.pdf` (`13,525` bytes, 4 pages) byte-for-byte (`cmp` exit 0).
- **Zero leftovers:** `find replay/independent_arb_verifier_l_ge_1_coverage_v2 \( -name '.replay.*' -o -name '__pycache__' -o -name '*.pyc' \)` returned empty.

---

## 6. UTC Timeline (2026-12-20)

| UTC Timestamp | Event |
|---|---|
| `2026-12-20T06:05:27Z` | Audit initialized; START SHA-256 and stat pinned for all 76 target files (`hashes/START_SHA256.txt`, `hashes/START_STAT.txt`) |
| `06:05:27Z` – `06:23:00Z` | Phase A (strictly blind): line-by-line C/C++ audit (`src/*.c`, `verify/*`, 3× `geometry.h`, `geom_dump.cpp`, `degree.cpp`, `mesh.h`, `check_sums.py`); fresh C compile + `nm -u`/`otool -L`; 50-digit `mpmath` ODE & $b_*(a_0)$ recheck; exact `Fraction` spectra; Release 35 `260,000` tally; `table-bytes.txt` decode; 8 extra hostile mutants (`H1`–`H8`); parallel subagent audits of all 40 native traces (plus 8 live spot-runs & `c++filt`) and all 173 `LEMMA_TO_CODE_MAP.md` citations |
| **`2026-12-20T06:23:32Z`** | **BLIND FREEZE:** `blind/BLIND_VERDICTS.md` + 23 blind Phase A artifacts hash-pinned to `hashes/BLIND_FREEZE_SHA256.txt` (`52ba20c6...8d41`) BEFORE unblinding |
| `06:23:32Z` – `06:24:04Z` | Phase B unblinding (`STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md`, `milestone.json`, `PACKAGE.sha256`, `verify/INPUTS.sha256`) and isolated `replay/` tree copy |
| `06:24:04Z` – `06:24:27Z` | Isolated replay 1: `sh verify/reproduce.sh --with-inputs` -> `rc = 0` (`real 23.12 s`) |
| `06:24:40Z` – `06:39:49Z` | Isolated replay 2: `sh verify/reproduce.sh --with-inputs --fresh-traces` -> `rc = 0` (`real 908.37 s`, 40/40 live native scans byte-identical) |
| `06:39:49Z` – `06:40:08Z` | Independent PDF `cmp` vs. original target, zero-leftover check, `BLIND_FREEZE_SHA256.txt` 24/24 recheck, original `PACKAGE.sha256` (75/75) & `INPUTS.sha256` (433/433) recheck, and END SHA-256/stat pin (`hashes/END_SHA256.txt`, `hashes/END_STAT.txt`) |

---

## 7. Hash Invariance Proof (START == END, 76/76 Target Files)

- **Manifest-level identity:**
  - `START_SHA256.txt` == `END_SHA256.txt`: **`a7a5621f4b3ccc288b662c2efe4d0e27b7c5563d10fef40096365bd9367c2cc2`** (`diff -u` empty, 76/76 files)
  - `START_STAT.txt` == `END_STAT.txt`: **`fad43f6d7fd8e2bbbb07e9aea7ca1dcbde6ace38375b6d7b1efed76bd7fbac64`** (`diff -u` empty, 76/76 size, mode, `mtime_ns` identical)
  - Original target `PACKAGE.sha256`: **75/75 OK** at END; `verify/INPUTS.sha256`: **433/433 OK** at END.
  - `BLIND_FREEZE_SHA256.txt`: **24/24 OK** at END (`52ba20c645285d3d876c8d271bf682941b0a8b496d1a4cd88ed7ec03b6d08d41`).

| File (under `independent_arb_verifier_l_ge_1_coverage_v2/`) | Bytes | Mode | START SHA-256 | END SHA-256 & Stat |
|---|---:|---|---|---|
| `COVERAGE_REPORT.md` | 10830 | `0o644` | `673bd26c8fa450465451c8c23f1851cd803e5cdf2df1471f77891b604fc3241d` | identical |
| `COVERAGE_REPORT.pdf` | 13525 | `0o644` | `c290c379dc1f2c5fb08487e8d202c6cf18e19d39360745dd715c4c75084471f2` | identical |
| `HANDOFF.md` | 2910 | `0o644` | `805c7a419ce32bef723f3c13d5e9abefb58f43afc7d20016f2d720c444b47bd8` | identical |
| `LEMMA_TO_CODE_MAP.md` | 14182 | `0o644` | `3f314248376ef3dbf20f8972048a23b2eb29b4ae9304dbbf1a65b38e206cb71f` | identical |
| `PACKAGE.sha256` | 6739 | `0o644` | `63e2af38f69821cf16daf9ec11bae70b993fc7d9de107f6251b67624c8e3a069` | identical |
| `STATUS.md` | 2863 | `0o644` | `a4244ffb86120b6409a7995f4ada63e4ceb9948afed56e6b7a620bbe0f028def` | identical |
| `milestone.json` | 23182 | `0o644` | `f26d84744ecd1cb048dea796395f3d4fc6b20b2334fc548d58de8b7bf0f47831` | identical |
| `results/coverage.log` | 4681 | `0o644` | `0ac0135ebb2b0aba32509e6a1a5f4a765e54240f88651d73085e80937696d412` | identical |
| `results/imports.txt` | 899 | `0o644` | `d9ac3b75b7c956137b54b7cad4f475724cc024eb2b064ce9bb5aa5277657a86f` | identical |
| `results/integers.log` | 9522 | `0o644` | `31378c20608a2fea7cc7177afb29a0336487714a8bdd8cf6ecf2730e19ea6c2c` | identical |
| `results/libraries.txt` | 188 | `0o644` | `ab1e0a06708fe91bd62a4964a909184fe85f5922dc6fae71153b1aab72453e04` | identical |
| `results/mutations.log` | 1269 | `0o644` | `7d12e8b5e63fe4bc4cb005a0d42b97f94ca4e240ba41eda4875a8c44af55beb9` | identical |
| `results/native/A_150_160.log` .. `J_200_224.log` (40 files) | 19976–53483 | `0o644` | pinned individually in `hashes/START_SHA256.txt` & `TRACES.sha256` (`6589b570...881f`) | 40/40 identical |
| `results/native/TRACES.sha256` | 3278 | `0o644` | `6589b5705aa7a436678ed4f9f8eb27663a99aebc42419f7bdebd69545f7b881f` | identical |
| `results/native/builds.json` | 10631 | `0o644` | `3b8ddf125d46374633624475be5e884526044616cd3cfc858836af12717e54c0` | identical |
| `results/plants.log` | 1198 | `0o644` | `ffc6b9daff6f7076717b22cb481084a684f868327735fc8b22ff4a385ebf00e0` | identical |
| `results/strips.tsv` | 638458 | `0o644` | `01642c3c3120ab823daa77732c60134dd5e1bb956688817f35b21ab5ccddc756` | identical |
| `results/tables.log` | 308 | `0o644` | `d07ea0d1c02077e68aca0afd9abb149696b8335a866ab2250278543d8936fc42` | identical |
| `src/coverage.h` | 1805 | `0o644` | `a08e9db63fa6b8865b3a796b906cf4dfaa617d21ca6f70b262c3dad49d2fbda0` | identical |
| `src/high.c` | 5302 | `0o644` | `cd82abc153f012eef18e4c9206b800c1730ce9199f0bc253aa55f4924fec9c4f` | identical |
| `src/main.c` | 3676 | `0o644` | `f605bce136d79a13385b4838ffa0549dadb8b60a02edddd7a2cc01083dc751d4` | identical |
| `src/orbits.c` | 10044 | `0o644` | `de39995caa58d48493c91334af747f92b105be4a0c78ab308450c8f50e59ba82` | identical |
| `src/profile.c` | 7432 | `0o644` | `d252a0f716a6e8e957aeeda350fa45b65801a1a52bcb0730a7d603c96c9986c8` | identical |
| `src/spec.c` | 11445 | `0o644` | `8350ca9f8bbe49ab81ee99a68ca9541a88459b51035a8a1a2e8e4c5413a66d53` | identical |
| `src/spectra.c` | 7970 | `0o644` | `df5aa8eae3dc8caef73e46e6acfe99e7505ddc465be2dff725e54bd4a1ebd534` | identical |
| `verify/AUDIT.md` | 11454 | `0o644` | `d47d375cf62f2c0173c61ef7ba455da68e37f95fc74c71dddb70cdcc9b11fa70` | identical |
| `verify/INPUTS.sha256` | 53822 | `0o644` | `a1f7c55524307923803f7be621dcfedc74959dc2705efd6abc6d1fe2c59185be` | identical |
| `verify/check.py` | 5944 | `0o644` | `fb08ae98e0cba741f576196eeeb498d29c41bd8e5e2498ba023d351504fe3007` | identical |
| `verify/check_native.py` | 5561 | `0o644` | `1e092b8566421ba44db90a07198f38c83b3821b464b356016a3f3321c184a004` | identical |
| `verify/imports.py` | 1180 | `0o644` | `b234da163e161f56c3dedbb5405cab9913febd7d235634aba4f4a86d0fde9e9b` | identical |
| `verify/mutations.py` | 6597 | `0o644` | `b8fef9b26c277389adbbb678e5b999667f0b1673d4d66a25c2be998647dbb4a0` | identical |
| `verify/native.py` | 4627 | `0o644` | `8458cb6a7fa4153dde20ffa43015f461b280d2a9f33a5e6654cc3cf7c5cb0a0b` | identical |
| `verify/report.py` | 3818 | `0o644` | `71f28365ef322a910c00f9005c2cfe17e4e083826d34c483489b1b19682766df` | identical |
| `verify/reproduce.sh` | 3418 | `0o755` | `12317b10905dfccb1acc7684c33d0b41e9135ad24b1bb111d388e12831c29710` | identical |
| `verify/table-bytes.txt` | 1708 | `0o644` | `5b6bbc2c0154ec19bed6a9bea1312c4420df4e16dccfb53cf55af4a3a3513761` | identical |
| `verify/tables.py` | 1490 | `0o644` | `35ec422096eccab2410694d5b8c199d3a2dc727e6fd6ab8d0be68ac230a5160a` | identical |
| `verify/trace.inc` | 1280 | `0o644` | `720a6b2bd238715d02232d06b7cdbbbbb58ef1df10596af7c4a41bef73ef4141` | identical |

Full per-file SHA-256 and `lstat` records for all 76 files (including every individual `results/native/*.log` entry) are preserved in `hashes/START_SHA256.txt`, `hashes/END_SHA256.txt`, `hashes/START_STAT.txt`, and `hashes/END_STAT.txt`.

---

## 8. Isolation & Protocol Compliance

- **Zero git commands:** No `git` command was invoked by the coordinator or any subagent.
- **Zero registry/handoff/shared-state edits:** All outputs reside strictly inside `recurrence/independent_audit_arb_l_ge_1_coverage_v2_gemini_20261220/`.
- **Zero `/tmp` usage & zero shell here-docs:** `TMPDIR` was explicitly set inside the audit directory's `tmp/` on every run; all scripts were written via `write_file`; all logs were captured via redirection.
- **Strict read-only target & siblings:** Confirmed by 76/76 START==END SHA-256 and `lstat` invariance and 433/433 `INPUTS.sha256` verification at END.
- **Strict blind discipline:** All 6 blinded files (`STATUS.md`, `HANDOFF.md`, `verify/AUDIT.md`, `milestone.json`, `PACKAGE.sha256`, `verify/INPUTS.sha256`) were untouched prior to `BLIND_FREEZE_SHA256.txt` (`2026-12-20T06:23:32Z`).
