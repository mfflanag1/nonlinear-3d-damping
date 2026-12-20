# Author checks for the nonradial coverage certificate · v2

19 December 2026 in Chicago · [Report](../COVERAGE_REPORT.pdf) · [Proof map](../LEMMA_TO_CODE_MAP.md) · [Status](../STATUS.md)

The [outside report](../../independent_audit_arb_l_ge_1_coverage_20261219/REVIEW_ARB_L_GE_1_COVERAGE.md) reviewed v1. It found two local tooling gaps and six exposition items. The changes and tests below concern v2. Independent scientific review of this edition is pending. **Rung 7 remains OPEN.**

## Offline serial reproduction

Run from the package root with its pinned sibling inputs available.

```sh
sh verify/reproduce.sh --with-inputs
```

This mandatory input check covers 433 files. The original 431 include the manifests of the radial, dipole, quadrupole, high-degree and Release 35 packages. The other two pin the v1 package manifest and the outside review. [INPUTS.sha256](INPUTS.sha256) uses paths relative to this package root. [PACKAGE.sha256](../PACKAGE.sha256) covers every shipped file except itself. The unfiled receipt includes all payload hashes except itself and the enclosing manifest. Both manifest checks run before and after replay. A private directory under the package contains compiler output, caches, table images, ledgers, isolated mutations and generated PDFs. The exit trap removes it.

The replay builds all three C++ scanners, compares their source and executable digests, and checks the 40 recorded executions. To run the native geometry campaign again as well, use

```sh
sh verify/reproduce.sh --with-inputs --fresh-traces
```

This adds 40 serial C++ invocations with one worker apiece. Each fresh native stdout must equal the entire recorded native stdout byte for byte. The wrapper's UTC times are newly observed and checked separately. No command refreshes shipped evidence in place.

The reference platform uses macOS arm64, Apple clang 17, C11, C++17, binary64, FLINT 3.6.0 including Arb with 64-bit words, Python 3.10.14, ReportLab 5.0.0 and pypdf 6.14.2. The replay uses `shasum`, `nm`, `otool` and one-thread XZ. Environment overrides are `CC`, `CXX`, `PYTHON` and `FLINT_PREFIX` (default `/opt/homebrew`). The fingerprints are deliberately specific to this build environment. Other compilers and library versions can change them. No network or prebuilt project binaries are used.

The C verifier sets and checks `flint_set_num_threads(1)`. [Undefined symbols](../results/imports.txt) and [direct libraries](../results/libraries.txt) identify FLINT and libSystem. [Native build records](../results/native/builds.json) contain the separate C++ inspections. The scanners use libc++ and libSystem, including the inherited rounding-mode and floating-exception checks. Both inspections reject unexpected imports. There are zero direct libm function imports or libm library links. No claim is made about implementation details inside a dependency.

## Observed geometry

The 40 serial runs finished successfully on 20 December 2026 UTC between 05:05:00 and 05:17:48, still 19 December in Chicago. The 24 cases in A, B, C, F, G and H account for 7,656 strips and 3,434,892 retained boxes. D, E, I and J contribute the other 5,468 strips and 2,185,384 boxes. The SHA-256 of the trace manifest is `6589b5705aa7a436678ed4f9f8eb27663a99aebc42419f7bdebd69545f7b881f`.

[The capture script](native.py) takes the sides and both panel counts from each pinned 160-bit scan header. It runs each configuration for each star at 160 and 224 bits, using the original Release 35 `geom_dump.cpp` scan with a small observer inserted in a scratch copy. Each edition uses its own unmodified `geometry.h` from the dipole, quadrupole or high-degree source. The high-degree build defines `HD`. The original constructors, energy decisions, scan loop and retained vectors execute natively. Optional witness-cell selection is outside these runs. No solver's historical response computation is claimed as a new run.

The observer checks the actual lower and clipped upper corners of each call and saves the first negative upper energy. [After the join](trace.inc) it checks the axes, strict ordering of squared angular knots, every retained row and cell index, and all four grid edges before compressing the contiguous progressions. No certificate, historical row total or Arb decision is used to supply a row to the scanner.

- [TRACES.sha256](../results/native/TRACES.sha256) pins the build record and 40 logs relative to `results/native/`. Each filename identifies configuration, star code (150 or 200) and precision. The first JSON line records the command arguments, table and binary SHA-256 and UTC start. The last gives UTC end and exit status. These are local timestamps and digests, without an external timestamp authority.
- Between these lines is verbatim native stdout. The header lists star, bits, DA, DB, NT, PN, workers and strips. Each `row` gives the zero-based row index, nominal a edges, b range, retained count, rejected b index, final retained upper energy and rejected upper energy. Grid indices have denominator 4096. A radius stop uses index −1 and zero for the unused energy. The native scan summary closes the data.
- [The C reader](../src/orbits.c) expands each recorded b progression with step DB, clips a at the upper b edge, checks all retained signs and every stop against the source table, and independently certifies the last retained and first omitted corners with Arb. The angular-momentum maximum (C,C) and the radial-action maximum (0,R) must both be present in every group. [The second reader](check_native.py) checks UTC order, build provenance, arguments, all [strip coordinates](../results/strips.tsv), and exact binary64 agreement for 13,124 last retained and 12,792 first negative upper energies.
- Historical per-strip counts for D, E, I and J must match. A, B, C, F, G and H have new direct row evidence for all 24 runs. The earlier ledgers for those configurations still corroborate populations, including each mixed band of B and F's diagonal panels. No group is accepted on an aggregate total.

The 160-bit tables are archived by Release 35. The four earlier exporters have identical source. The 224-bit images are recovered by [applying 107 pinned byte changes](table-bytes.txt) from the earlier export procedure to the 160-bit images. [The unpacker](tables.py) checks all four full image digests against both the quadrupole and high-degree records. The original dipole run has no separate archived 224-bit table digest. The new invocation records its own. The independent radius-space profile `z = r y` in [profile.c](../src/profile.c) uses no CAP source or integrator.

## Findings and controls

| Finding | Change and evidence |
|---|---|
| LRG-1 | [spec.c](../src/spec.c) guards the actual knot loop, both endpoint assignments, adjacent turning and polar indices, the 256-bin closed intersection in I, the 512-bin floor indices and upper clamp in J, the envelope loop and 32-sector indices. The previous tautological subdivision routine is gone. The C reader checks all 65,537 sine entries of each image in order and verifies both axes. The native runs check the transformed knots. Five source mutations exercise these guards. |
| LRG-2 | If the covered pericentre edge does not pass the lower grid bracket of C, the verifier calls `gap("J-max",...)` before checking populations. Plant 12 and the separately modified trace M2b both exit 1 at index 624. |
| ES-1 | The stop uses only the lower corner. With zero-based row r, J[r] = A[r], B[r] = F[r] = A[2r]. The six 64-by-64 meshes have ceiling(A[2r]/2) cells. [check.py](check.py) verifies these identities on the observed rows for both stars and both precisions. |
| ES-2 | Arb at 128 bits certifies profile cuts and occupancy. Guarded binary64 checks the source sign. Exact signed integer ticks of size 10⁻¹⁵ test frequency seams. FLINT integers test the high-degree endpoint inequalities. |
| ES-3 | Cone and higher-degree seams come from the manuscript constants and the source band loops. Plants 10 and 11 test these constructed unions. The degree-three-and-up theorem already covers the cone. |
| ES-4 | Plants 1–11 keep the original cases. Plant 12 drops B's last strip at 200/224. Plants 13 and 14 remove an F interior box at 150/224 and the end of an H row at 200/160. Every star–precision pair is exercised. |
| ES-5 | A post-extraction gap must exit 1 with the expected detector, index and endpoints. Malformed source evidence exits 2. No crash or unrelated failure counts as a rejection. |
| ES-6 | The input flag is required. The proof map fixes the dipole references and the end of `occupied`, includes the two mixed-band function definitions and follows the new C ranges. The replay checks 173 distinct anchors, 182 code identifier tokens in the same rows and the exact starts of all nine numbered statements. Semantic correspondence still calls for human reading. |

[Planted controls](../results/plants.log) exercise the union after extraction, including a count-preserving duplicate, a length-preserving shift, a single missing point and two missing tails or seams. [The audit probes](mutations.py) run independently of the plant hooks. Their baseline matches both the coverage log and the strips before mutation. Disposable copies bypass the outer hash gates to exercise the detectors themselves. The entire [rejection log](../results/mutations.log) must reproduce.

| Probe | Change | Required result |
|---|---|---|
| M1 | H, 200/224, stop row 200 one box early | 1, orbit suffix |
| M2a, M2b | Delete C's strip starting at 100/128 or B's terminal strip, update counts | 1, strip gap or J-max |
| M4, M5 | Shorten Q trace cell 1636 one tick or omit degree 7 band 10 | 1, frequency gap |
| M6, M8, M9 | Collapse a W interval, change dipole tail 24 to 25, delete Q ledger row 1636 | 2, enclosure, manuscript join or raw ledger error |
| P1 | Shorten the last edge of H row 200 one tick beyond the physical boundary | 1, conservative orbit-suffix rejection |
| Five new source controls | Change an axis, Q bin count or equality, H bin count or clamp | 2, missing guarded source text |

P1 is a deliberate non-hole. For the 200/224 row, the knot enclosures at indices 12800 and 27584 give a W difference exceeding 1/1000. Throughout this interior interval, 0 ≤ y ≤ 1 and 0 ≤ A ≤ 1/3 imply |W'| ≤ 34 in squared radius. A one-tick change in b changes its square by less than 20 × 10⁻¹⁵, leaving the excluded suffix empty. The verifier conservatively refuses the off-grid end.

## Accounting and limitations

The Release 35 printed first-star excess is 260,000 retained boxes. The twenty headers and scan log sum to 999,728 + 1,810,410 = 2,810,138 per precision. Including 2,714 and 3,682 rejected calls instead gives 1,002,442 + 1,814,092 = 2,816,534. The distinction cannot explain the printed total. In the dipole ledgers the mixed counts are 12 and 11, with two overlapping static cells suppressed in each star. Thus the earlier blind estimates 165 + 10 and 80 + 9 give the same totals as 163 + 12 and 78 + 11.

The four archived [integer checks](../results/integers.log) run after the C trials. [The report generator](report.py) uses deterministic ReportLab output and checks page count, text and overflow. There is no TeX compilation in this supplement. The checks leave the interior interval estimates, inactive terms, analytic tail arguments and any nonlinear conclusion outside their scope.
