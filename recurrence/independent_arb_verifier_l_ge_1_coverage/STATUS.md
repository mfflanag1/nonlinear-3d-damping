# Independent nonradial domain check

19 December 2026 · Local and unfiled · Scientific review pending

**PASS.** Both stellar indices, all ten nonradial orbit configurations, both input precisions and all required positive-frequency sets have a complete closed cover. The certificate contains 13,124 strips spanning 5,620,276 configured boxes. No uncovered region or endpoint was found. All eleven planted defects caused the intended rejection. The four archived integer checks pass.

Start with [the four-page report](COVERAGE_REPORT.pdf) or its [Markdown source](COVERAGE_REPORT.md). The [line index](LEMMA_TO_CODE_MAP.md) covers all nine numbered results in the four papers and both independent verifiers. [Audit instructions](verify/AUDIT.md) explain what is directly recorded and what is reconstructed.

Run `sh verify/reproduce.sh --with-inputs` from this directory. The clean serial replay builds the native C verifier from source, checks the original inputs, compares every stored strip, checks the controls, runs the exact sums and requires an identical report PDF.

Release 35's scan total needs a correction. The twenty individual scans tally 999,728 + 1,810,410 = 2,810,138 boxes at one precision. The printed first-star count is 260,000 too high. This discrepancy leaves the individual scans and separate witness tests unchanged. No upstream file was changed.

This certificate concerns domain coverage. Six configurations archive aggregate counts only. Their exact row geometry is reconstructed from the pinned loops and tables. No historical execution trace can be recovered from totals alone. The individual interval bounds, analytic estimates and nonlinear damping problem remain outside this review.
