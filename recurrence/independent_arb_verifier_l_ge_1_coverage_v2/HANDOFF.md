# Reviewing the nonradial certificate · v2

Start with the [report](COVERAGE_REPORT.pdf), [proof map](LEMMA_TO_CODE_MAP.md) and [author audit](verify/AUDIT.md). The remit is the orbit and positive-frequency coverage used by the nonradial mode arguments for the two pure Lane–Emden stars. The degree-zero calculation is included only in the reference map and exact-sum replay.

## Following one strip

1. Open [B, k = 2, 224 bits](results/native/B_200_224.log). This is the dipole signed-moment mesh, one of the six configurations previously documented by totals. The first record gives the native command and input identity. The native header gives two side lengths 64 and 32, 512 turn panels, 32 polar panels, one worker and 313 strips.
2. Row 312 begins at 19968/4096 in both coordinates. Its nominal right pericentre edge is 20032/4096. The last b edge is 20000/4096. Clipping by a ≤ b leaves the cell containing (C,C). The first negative upper energy occurs at that b edge. Compare the same key in [strips.tsv](results/strips.tsv) and the independent interval for C on page 2.
3. [Plant 12](results/plants.log) removes that strip after extraction. [M2b](results/mutations.log) deletes it from a private trace and adjusts the counts. Both trigger `J-max` at index 624 with exit 1, before the aggregate checks.
4. To follow a radius stop, see [A, k = 3/2, 160 bits](results/native/A_150_160.log), row 0. Its 883 cells reach 28256/4096, strictly beyond R. No negative-energy call is needed there.

## Evidence and scope

- [Trace catalog](results/native/TRACES.sha256) and [build fingerprints](results/native/builds.json) bind the 40 fresh runs to the pinned Release 35 driver, unmodified geometry headers and the four table images. The extra observer checks contiguous indices and clipped corners in the native execution. All 5,620,276 retained boxes were visited. No historical per-row records are inferred.
- [Coverage log](results/coverage.log) and [integer log](results/integers.log) separate the Arb profile comparison, the exact frequency joins and the high-degree integer checks. The auxiliary high-frequency cone overlaps the theorem for all degrees from three. Removing a constructed seam tests the union logic.
- The [v1 audit](../independent_audit_arb_l_ge_1_coverage_20261219/REVIEW_ARB_L_GE_1_COVERAGE.md) applies to its original target. The [v2 author checks](verify/AUDIT.md) describe how its two tooling findings and six exposition items were addressed. A specialist review of v2 is pending.

Use `sh verify/reproduce.sh --with-inputs` for the full offline certificate replay. For a new capture add `--fresh-traces`. New timestamps are checked separately from deterministic native stdout. Keep the distinction between coverage, the underlying spectral estimates and nonlinear convergence. Global damping and **Rung 7 remain OPEN**. The [receipt](milestone.json) stays local and unfiled.
