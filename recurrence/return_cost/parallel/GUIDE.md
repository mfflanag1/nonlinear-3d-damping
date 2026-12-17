# Companion calculations for the return problem

16 December 2026. These are separate Codex research drafts, pending proof review. The main packet is in the parent folder in the project. No branch here decides Rung 7. Shortest route for a specialist interested in recurrence is [the velocity count](wind/hull/local.pdf), sections 1 and 6, with [its proof guide](wind/hull/README.md).

## Velocity folds

The key claim in [wind/hull/local.pdf](wind/hull/local.pdf) concerns a single launch near a sorted interior change of the star, with spherical force and nonzero potential signal. For each late T there are at least cT disjoint velocity intervals with a fixed height change on a positive measure of rays inside a fixed compact annulus. The rays may depend on T. For the sorted comparison itself the squared excess force distance to the star times a local squared velocity derivative norm is at least cT². The conditional trapped oval in Lemma 5 only appears in a contradiction argument. There is no trapping of all matter through the vacuum boundary. See [the earlier counting argument](wind/README.md) for the independent use of winding around a moving label.

## Tests of moving cores

[Edge](edge/README.md) covers a necessary condition for distant excursions between sparse visits and distinct restrictions on circulating, elliptic and line motion. In particular [the trace test](edge/trace.pdf) treats a fixed smooth harmonic core with two frequency conditions. For sufficiently small displacement and radius at arbitrary ratio, then small signed amplitude, a prescribed moving compact defect requires a nonzero launch gradient cost near the last harmonic diameter. It uses a force observation through inverse amplitude. The bound in original units is proportional to the harmonic radius. Do not use it as a uniform exclusion for shrinking cores.

## Tests of a companion

[Binary](binary/README.md) treats a transported angularly localized exterior population with a gap and estimates the cost of its persistence. The comparison allows an independent translation and rotation and a choice of earlier time. Theorems 1 and 8 impose different hypotheses. The accompanying notes on [separated markers](binary/marker/README.md), [collar transits](binary/collar/README.md) and [resonant transits](binary/resonance/README.md) are distinct tests.

## Reproduction

From this directory run `sh verify/reproduce.sh`. The default interpreter is `/Users/maxf/miniforge3/bin/python3`. Set `RETURN_COST_PYTHON` to override it. The runner checks both manifests and all 13 diagnostic outputs, excluding TeX build footers from combined logs. It compiles 14 manuscripts three times in scratch, rejects final warnings and bad boxes and checks extracted text against the shipped PDFs. It uses NumPy, SciPy, SymPy, shasum, pdfLaTeX and Poppler. Version changes can affect exact comparisons.

This runner is self-contained for the extracted archive. Individual project build scripts referenced in local guides have their original paths and can update generated files, so use the top-level runner to check the pin. References in those guides to other study directories require the full project. In particular use the corrected copies of the earlier folds and clocks papers in the main packet, and the unchanged Visits manuscript in the original single-orbit packet. Do not substitute the uncorrected period assertion from the original folds PDF. Analytical inputs from older drafts have not all been checked here.

Two supporting PDFs in wind/inputs make the reading-guide link test portable. They are the corrected folds paper and the original Visits paper. They are checked by hash and are outside the 14 builds. The first trial on an isolated extraction caught that those links still pointed to the live tree.
