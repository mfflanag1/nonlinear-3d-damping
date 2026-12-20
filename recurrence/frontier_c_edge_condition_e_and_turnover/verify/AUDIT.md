# Author checks · 18A

## Offline replay

Run `sh verify/reproduce.sh --with-inputs --higher` from the package root. No package installation, network, shared index write or external review is part of the replay. The wrapper uses a temporary tree here, redirects home and tool caches, and runs every stage serially. The default rechecks the 128-bit enclosure, exact start samples, rational identities and both PDF builds. The input flag adds the predecessor pins and the complete sampled wave regeneration. The higher flag adds a 192-bit native build, its controls and a byte comparison.

The native checker targets 64-bit macOS, a C compiler with signed 128-bit products and arithmetic right shift, Homebrew FLINT with Arb in `/opt/homebrew`, and the system nm and otool. Python 3.15 drove the verification. The separate sampled diagnostic used Python 3.10.14, NumPy 2.2.6 and SciPy 1.15.3 in the local miniforge environment. `WAVE_PYTHON` can select a matching interpreter. It also uses a locally compiled complex FFT kernel. The TeX stage uses pdfLaTeX, Latin Modern, the AMS packages, mathrsfs, mathtools, microtype, geometry, fancyhdr, booktabs, enumitem, xcolor, PGFPlots 1.18 compatibility and hyperref. Poppler provides pdfinfo, pdftotext and pdftoppm. Binary64 fingerprints and PDF bytes can depend on the numerical libraries, fonts and compiler versions.

## What is enclosed

- [native/check.py](../native/check.py) compiles [edge.c](../native/edge.c) at each selected precision with signed overflow traps and without fast math. The code sets `flint_set_num_threads(1)` and checks the result before and after the enclosure. No platform transcendental calls occur in the certificate. The undefined symbol allowlist is checked against `nm -u`. The `otool -L` allowlist admits only FLINT and libSystem. The checks concern the executable's direct imports. They make no claim about transitive internals of these libraries or the separate wave diagnostic.
- [edge.log](../native/edge.log) records genuine outward enclosures. Arb tables for the orbit comparison and angular endpoints are converted to dyadic intervals of unit \(2^{-40}\). Directed integer division, multiplication and square roots then bound each entire angular panel. Exact FLINT integer Bernstein tests enclose the profile residual. The two radial integrals, excess ratio, tail bounds and negative pivots have output rounded outward in units of \(2^{-24}\). The displayed mass bound uses the same grid. The precision comparison is on these enclosures, slacks and counts. Internal Arb midpoint and radius objects can differ.
- The corner uses 1,097 rectangles and the bulk 1,039. The edge multiplier uses both height and angular momentum. There are 1,362 interior radial cells. Each uses 99 ordinary bins and a final integrated cap. Elimination keeps all three moment columns and their tail penalties. At threshold 0.94 the negative pivots are nodes 307 and 770 and moments 0 and 1. The collocation-free interpolation bound includes the squared mass cost \(20/(9\cdot256^2)\).
- The transfer proof uses analytic bounds with a common rank-one subtraction. Only the direct spectral proof, including the dilation and clock inequalities, is a native enclosure. [identities.py](../diagnostics/identities.py) checks 24 frequency-strip separations, reverse scattering signs, exact simplex moments, the triangular-test integrals, conditional tolerance arithmetic and 23,409 commutators independently of the C routines.

## Failure tests

| Alteration | Required detection |
|---|---|
| Divide the profile tolerance by ten | An exact Bernstein sign check rejects it. This is a failure of that proof test. |
| Replace the angular momentum coefficient .002 by .005 | An upper enclosure contradicts it on the occupied squared turns \((2,20.75)\). |
| Replace the finite element threshold .94 by .82 | The bordered form has five negative pivots. The one-exception argument fails for the majorant. |
| Remove the field square or use the uncorrected dilation at .100 | Disjoint velocity-square enclosures or a negative excess. |
| Drop the moving middle node or the off-diagonal mass term | Independent rational divided differences and Simpson integration disagree. |
| Inject a direct sine import or an extra math library into a test transcript | The corresponding binary audit rejects the altered record. |
| Change conjugation, omit the outgoing jump, delete a simplex derivative, count free data twice or divide the commutator constant by four | Exact fixtures disagree or violate the proposed bound. |

## What the wave computation tests

[wave/replay.sh](../wave/replay.sh) regenerates [reference.log](../wave/reference.log) and the entire plotted [work.dat](../wave/work.dat). It checks the first row against the 16B principal table, compares the FFT step with an independent dense Fourier transform, and balances crossing work against stored norm and both cumulative exits. Removing overtones, changing the outgoing sign, reversing the kick or feedback sign, setting the twist to zero, erasing exits and setting all omitted feedback to zero are detected by the specified tests. A refined cutoff of 24 includes 63 rays and 103 branch entries with all their coupled label arrays. It also probes rows 26 through 32 at even indices.

Only the dyadic **prescriptions** and their rational start checks enter the rigorous rejection in Proposition 11. [start.py](../wave/start.py) tests the polynomial inequalities and rejects interchanged or copied time samples. The small positive measure and twist estimates there use the narrower field-independent assumptions from 16B Section 2. Trial generation reproduces the exact [start.dat](../wave/start.dat) from the first two principal tables. None of the floating stellar solves, quadratures, omitted feedback probes, refinement comparisons or detuning exits bounds the continuum error. Proposition 10 gives a separate analytic construction on a short implicit interval.

## Archive checks

The 48 pins in [INPUTS.sha256](INPUTS.sha256) cover the contract, standing research manuscripts, guide documents, numerical inputs and reference code. They identify versions and do not certify their mathematical conclusions. The verifier demands verbatim line 3 of the campaign contract in both guides and the manuscript. The closed local manifest includes the pending unfiled receipt. Every local file except that receipt and the manifest itself is evidence-bound. Both inventories are checked again at the end.

Two clean three-pass builds must stabilize their auxiliary files and produce the archived PDF bytes and [build record](build.log). The final TeX logs must have zero warnings, bad boxes and missing characters. Labels and citations are checked. All pages are rasterized and checked for ink, readable extraction and clear trim margins. Selected pages including the plot were visually inspected. Internal checks are complete only for the specified tests. Independent proof and enclosure review remains pending.
