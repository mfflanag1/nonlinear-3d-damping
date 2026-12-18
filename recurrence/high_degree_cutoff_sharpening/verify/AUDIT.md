# Verification guide

The theorem, formulas and numerical bounds are in [paper/main.pdf](../paper/main.pdf). This guide describes the implementation and checks. It is an internal record. Independent review of these claims is pending.

## Offline replay

From the package root run one of the following commands. Both use only installed tools and local files. The default is the full replay. The driver creates an isolated, uniquely named directory under `work/` and prints its path. It leaves the products there for inspection and never writes to a neighboring study.

```bash
bash verify/reproduce.sh quick
WORKERS=12 bash verify/reproduce.sh full
```

Both modes verify the manifest if present, run the integer tests, exercise the controls, regenerate the figure, check the printed coefficient bounds and build the PDF twice in separate directories. Each copy must match [paper/main.pdf](../paper/main.pdf) byte for byte. The full mode starts from the profile initial data, reruns all interval stages at both precisions and compares each uncompressed numerical artifact to the archived version. Quick mode extracts the archived versions. It omits profile integration, fresh orbit enclosures, the two sampling passes and the Arb construction of the full witnesses. A successful quick replay alone verifies only the arithmetic downstream of the exports and the stated ancillary checks.

Recorded environment was Apple arm64, Python 3.10.14 with python-flint 0.9.0, Apple Clang 17.0.0, pdfTeX from TeX Live 2026, Poppler, Bash and shasum. Use `PYTHON` and `CXX` for compatible local executables. The full replay uses C++17, strict IEEE binary64, round to nearest, no contraction, no fast math, `-DNDEBUG` and warnings as errors. C++ checks are explicit. Python runs with `-BO` and raises on failed tests. A compiler without support for the strict flags or platforms with excess precision or flush-to-zero are outside the recorded environment. Worker counts from 1 to 12 use the same assignment to twelve accumulation arrays. The certificate is sensitive to arithmetic choices. Exact PDF matching also depends on the TeX distribution and fonts.

## Proof chain

| Source | Responsibility |
|---|---|
| [profile_arb.py](profile_arb.py), [period_arb.py](period_arb.py) | Enclose the Lane–Emden solution, its surface and circular centre, prove the period comparison and bound the radial period. |
| [twist_arb.py](twist_arb.py) | Test the six moment formulas for the two inverse-coordinate curvatures on an adaptive cover. |
| [arb_pass.py](arb_pass.py), [tables.py](tables.py) | Check global profile inequalities and export Arb enclosures, testing containment of every ball in its binary64 endpoints. The extra stationary degree-two test in [sturm.py](sturm.py) is a diagnostic inherited with the profile pass. It has no role in the high-degree proof. |
| [geometry.h](geometry.h) | Read binary headers, compute divided differences and enclose \(h,P,U,D_0,T,\kappa,\Omega,p_T,p_K\). The two polar and turning formulas are intersected where available. |
| [curve.h](curve.h) | Strengthen the lower rate bound in class N by controlling the two sides of the circular centre separately. |
| [local.h](local.h) | Differentiate at fixed time angle. Compute the time density and four derivative magnitudes on 32 sectors in squared sine. Include the first pericentre strip using analytic limits. |
| [mesh.h](mesh.h) | Build turning boxes, O suffix majorants and prefix lower drift, N local rates and per-energy running maxima. |
| [bands.cpp](bands.cpp) | Bound the active set, integrate at fixed observation radius, enclose the turning and surface singularities, reduce and round upward. |
| [assemble.py](assemble.py) | Form the weighted coefficients. Propose dyadic multipliers and check both sides of each cell and the exterior in Arb. |
| [check_sums.py](check_sums.py) | Reconstruct the angular weights by integer recurrence. Verify the exported coefficients and witnesses, recompute the summaries and require cross-precision equality. |
| [figure.py](figure.py), [build_paper.sh](build_paper.sh) | Compare the printed upper bounds with both summaries by rational arithmetic and reproduce the two curves and the paper. |

The profile, period and twist routines and some of the geometry and text derive from earlier local studies. The split into two ray inequalities with moving thresholds, per-sector derivative and coarea estimates, degree-three multiplier calculation, band exports and their checks are implemented within this package. No prior ledger, open audit or lower-degree spectral conclusion supplies an input.

## What to inspect

1. **Frequency signs.** In [bands.cpp](bands.cpp), `offers` uses the first potentially contributing member of each increasing O sequence. All later positive frequencies are larger on that orbit. For N every possible positive index is inspected. In a finite tail all N frequencies must lie below or at the starting frequency. The large sentinel disables capping by the band. A zero derivative price requires that even the upper excess cannot exceed the lower threshold. No interpolation across bands occurs.
2. **Directions.** The O derivative is along increasing \(\log b\) at fixed \(a\), the N derivative along increasing \(-\log a\) at fixed \(h\). The N coefficient uses the local reciprocal rate. Only the price threshold needs the running envelope. The actual binding-energy bin stays fixed along a ray. Its cumulative maximum is bounded above in the starting box by maximizing over all intersecting bins. The raw reciprocal is a lower bound on that envelope.
3. **Endpoint singularities.** In [bands.cpp](bands.cpp), `off` is the upper squared turning gap. The N factors carrying \(1/a\) use an arcsine integral on the first strip. The O surface term uses the beta integral for \(q=1/2\). The unoccupied part contributes zero. For \(B=0\) at a corner the current term in the O maximum is bounded only after multiplying by the turning gap.
4. **Radius.** Each fine cell has width \(1/512\). The four-cell maximum has width \(1/128\), including the zero extension of the final partial group. The two grids have 883 and 1221 groups. There are 468 and 625 pericentre strips with 221827 and 401878 nonempty or possibly occupied boxes. Each angular cover uses 256 panels in each angle and every intersecting sector. There are 512 binding-energy bins.
5. **Arithmetic.** Elementary interval bounds are widened by \(2^{-51}|x|+2^{-280}\). See Appendix B for the separate accumulation proof. The only unpadded final expressions sum nonnegative products. Each path has fewer than five million operations before the \(1+2^{-27}\) guard and \(2^{-200}\) absolute allowance. A fixed reduction order makes the result independent of worker scheduling. Review the positivity and the rejection of invalid operations, division by zero and overflow.
6. **Integer test.** Each interval carries two upward ceilings in units \(2^{-32}\). The combined integer weights sum to \(4^\ell\). For each finite band and cell the denominator of \(e,Q,z\) is \(d=1000\cdot4^\ell\cdot2^{32}\). The integer checker forms \(P=de\), \(S=dQ\), \(t=dz_k\) and \(\delta=d(z_{i+1}-z_i)\). It requires \(P>0\) and \(P(S-t-k\delta)>t^2\) at \(k=i,i+1\). Concavity covers the interior. The outer endpoint includes the harmonic continuation. The minimum reported polynomial gap divides that integer difference by \(d^2\). Only the radial witnesses are proposed in ordinary floating point. Acceptance at both precisions and integer verification are mandatory.

## Ledger format and results

The [160-bit](ledger/160) and [224-bit](ledger/224) directories each contain six files. `150` and `200` encode \(100k\). All text fields are integers separated by whitespace. XZ compression is lossless. [archive.py](archive.py) compares uncompressed bytes, and [logs/archive.log](logs/archive.log) lists their SHA-256 digests.

- `radial*.txt.xz` starts with the star, precision, turning step in units of \(1/4096\), angular panels, energy bins, sectors and strip count. The next line gives box counts by strip. Fourteen blocks follow. Each header gives mode, absolute order, number of frequency bands, fine radial points and group size. The lines are indexed from zero, each followed by alternating radial and angular ceilings for every group. Mode 11 and order \(-1\) encode the uniform bound at second moment 66. Mode 3 uses absolute orders 1 and 3. Mode 4 supplies all orders 0 through 10 for the seven degrees 4 through 10.
- `slopes*.txt.xz` contains 424 lines, each with degree, band and one signed integer for every radial node. These are values of \(2^{32}z_i\). The piecewise linear function is continuous through the joins.
- `summary*.txt` lists degree, number of bands, maximal radial and angular ceilings after weighting and least multiplier in the same units. The uniform row uses a dummy last value of \(2^{32}\).

The [full run](logs/full.log), [exact verification](logs/integers.log) and [controls](logs/controls.log) summarize the replay. Logs by precision include the input checks, box counts, each order block, maximum coefficients, probes and direct comparisons. After validation of each precision field, the two numerical exports agree byte for byte. For every precision the integer check covers 892,096 radial intervals and 1,784,192 endpoint inequalities in the finite part. Uniform degree checks are additional.

## Independent samples and failures by design

[probe.cpp](probe.cpp) exports binary64 endpoints in hexadecimal. [spot.py](spot.py) uses fresh profile evaluations without the binary tables, reconstructs the chord at sampled interior actions and integrates the angle in polar coordinates with adaptive monotone enclosures. Each precision checks two orbits per box on 18 and 22 boxes. The checks include \(h,P,U,D_0,T,\kappa,\Omega,p_T,p_K\), the two ratio estimates, the first radial moment and the largest time weight. The undivided ratio is supplementary here. The older lower-apocentre factor fails the intended panel majorant in 15 and 19 sampled boxes. The divided expression remains tested only for a strictly positive lower apocentre.

[rate_probe.cpp](rate_probe.cpp) and [derivatives.py](derivatives.py) check eight boxes per star at four interior angles apiece. The independent calculation uses differentiated direct chords and the quotient rule on the full and partial time integrals. It bounds the fixed-time radial and angular derivatives in both directions without the binary interpolation tables, complementary primitives or the global derivative caps. Both sample tests share the Lane–Emden solver. They check containment at selected points and cannot prove full box containment.

[controls.py](controls.py) verifies two exact embedded examples with rational arithmetic and six deliberately false variants. The production coefficients in degree 3 must violate the simpler pointwise angular test. Temporary copies of the actual exports then exercise 12 rejection paths per star, including a missing tail, altered angular grid, excessive radial and angular coefficients, incompatible polynomial data and the outer condition. Both Arb and the integer checker reject a finite derivative overrun. A restored copy must pass. Failures are required for specific reasons and no production input is edited.

A separate [optimized-input check](ndebug.sh) exercises the actual compiled executables. After a full replay, pass its printed directory as the sole argument to this script using Bash. It requires rejection of four swapped precision inputs, the other star's table and a zero worker count. See the [six results](logs/ndebug.log) and the [environment and input hashes](logs/environment.log). The absolute replay paths in logs identify transient builds. Those binaries and scratch files can be regenerated.

## Integrity and scope

The package manifest covers all sealed files except itself and transient `work/` products. The paper build regenerates the plot, uses a fixed source epoch and a source-dependent PDF identifier, runs three TeX passes, and rejects final warnings, missing characters, underfull or overfull boxes and errors. The two PDF files are compared directly. No submission, registry update or external review is implied by these checks.
