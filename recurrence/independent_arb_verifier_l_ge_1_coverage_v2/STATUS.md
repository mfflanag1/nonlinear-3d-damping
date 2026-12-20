# Independent nonradial coverage check · v2

19 December 2026, Chicago · Paper 5A and higher degrees · Local and unfiled · Independent review of v2 pending

**40/40 native geometry traces.** Ten nonradial configurations A–J were run on both stars at both export precisions. All 13,124 strips and 5,620,276 retained boxes agree with the independent coverage check. It found zero uncovered regions, missing endpoints, missing radial or circular corners, and positive-frequency slab gaps. **Rung 7 remains OPEN.**

[Four-page report](COVERAGE_REPORT.pdf) · [Report source](COVERAGE_REPORT.md) · [Proof map](LEMMA_TO_CODE_MAP.md) · [Trace hashes](results/native/TRACES.sha256) · [Replay and controls](verify/AUDIT.md) · [Handoff](HANDOFF.md)

| Per input precision | Strips | Retained boxes | Sign stops | Radius stops |
|---|---:|---:|---:|---:|
| k = 3/2 | 2,808 | 999,728 | 2,714 | 94 |
| k = 2 | 3,754 | 1,810,410 | 3,682 | 72 |
| Both | 6,562 | 2,810,138 | 6,396 | 166 |

## What changed

A, B, C, F, G and H now have direct row evidence in all 24 star–precision cases. D, E, I and J were run afresh too. The original C++ geometry headers were compiled with an instrumented copy of the Release 35 scan. Each [log](results/native/) records the UTC interval, invocation, executable hash, table hash and native output. The C verifier reads these rows. **Zero configurations rely on reconstructed rows.** The old ledger totals and the identities between layouts serve as additional checks.

The verifier binds the angular endpoints and the energy-bin conventions to the source. A missing terminal strip reaches the circular-corner detector. The replay rejects 14 planted gaps, all nine probes from the [v1 review](../independent_audit_arb_l_ge_1_coverage_20261219/REVIEW_ARB_L_GE_1_COVERAGE.md) and five source mutations. It checks 173 distinct line ranges, all nine numbered results, the four archived integer assemblies and the report PDF.

## Replay

Run `sh verify/reproduce.sh --with-inputs` from this directory. It rebuilds the C verifier and the three native scan binaries, verifies every archived trace, checks the independent cuts and replays all controls offline. Add `--fresh-traces` to execute all 40 C++ scans again in serial scratch space and compare native output byte for byte.

## Limits

The fresh runs document the geometry of the pinned algorithms. They cannot recover a historical execution. This supplement checks set coverage and the specified integer assemblies. It does not certify the original interior bounds or the response and damping estimates. Release 35's printed scan total exceeds the individual scan headers by 260,000 boxes, all in the first star. The source packages remain unchanged.

The [local receipt](milestone.json) records pending review. No submission or external distribution is authorized by these checks.
