# Verification and self-audit

17 December 2026. This is the author's local check. It has no independent reviewer. The scope covers the spectral proof, the reversed controls, the signed numerical scans and the use of the separate variance identity for radial launches. The latter theorem was read for its hypotheses and conclusion. Its nonlinear proof was not repeated.

## Replay

Run from the package root. The delivered manifest describes the original bytes. The main script uses fresh subdirectories of `work/` and never consumes the stored response tables.

```sh
shasum -a 256 -c PACKAGE.sha256
PYTHON=python WORKERS=9 ./verify/reproduce.sh
python -BO verify/check_sums.py verify/logs
./verify/build_paper.sh
```

The recorded environment was Python 3.10.14, python-flint 0.9.0, Apple clang 17.0.0 on arm64, TeX Live 2026 with newtx and Poppler. The Python dependency is pinned in [requirements.txt](requirements.txt). Use a Clang C++17 compiler with vector extensions, strict IEEE arithmetic, default nearest rounding, binary32 and binary64, gradual underflow, no fast math and contraction disabled. No extra Python optimization features are required. The replay deliberately runs with optimization enabled to disable ordinary Python assertions. Failure paths raise exceptions or terminate unconditionally.

[Full transcript](logs/full-run.log) · [Paper build](logs/paper.log) · [Controls](logs/controls.log) · [Second sum](logs/second-sum.log)

The transcript names a temporary build location. Each new replay gets its own location. The retained numeric output is under [160](logs/160/) and [224](logs/224/). The scan logs sit one level above these. The auxiliary integer checker can also read a fresh replay directory in place of `verify/logs`. It has no third-party dependencies.

## What supplies evidence

| Program | Proof obligation or purpose |
|---|---|
| [profile_arb.py](profile_arb.py) | Taylor tubes, first zero, circular cutoff, sign changes of the curvature expression and paired inverse comparison |
| [period_arb.py](period_arb.py) | Monotone radial periods and the multiplier correction at the principal edge |
| [radial_arb.py](radial_arb.py) | Static rank subtraction, upper edge comparison, shooting counts, Schur complements, positive lower controls |
| [projection.py](projection.py) | First-harmonic radial limit, including its normalization and zero-radius endpoint |
| [tables.py](tables.py) | Dyadic profile jets and sine enclosures exported from Arb with explicit containment checks |
| [arb_pass.py](arb_pass.py) | Required signs, bracketing, overlap bound and both reversed gravitational conclusions |
| [cover.cpp](cover.cpp) | Simultaneous enclosure in both turning radii, the common spatial coordinate, the anchor, the energy cutoff and harmonic groups |
| [total.py](total.py) | Range and row validation, exact integer finite sweep, Arb logarithm for the infinite range and mutated inputs |
| [check_sums.py](check_sums.py) | A second summation using an exact common denominator and looser common tail |
| [controls.py](controls.py) | Rational embedded eigenvector and leakage mutations, symbolic form of the removable virial quotient |
| [scan.py](scan.py) | Multiprecision midpoint Galerkin experiment only |

The profile, period and shooting modules were included and adapted from the earlier local all-degree workspace. The rank subtraction and projection are specific to this proof. The local manuscript derives the prerequisite estimates and the replay recomputes them. There is no dependency on a sibling path, audit disposition, earlier cutoff or saved evaluation. The nonlinear implication alone invokes the existing Track B variance theorem.

## Analytic checks

1. **Units and sign.** In the variables \(h,\lambda=L^2\) the radial phase measure is \(4\pi^2 T\) times angular probability. Pairing signs doubles it. With the normalized beta moment, the coefficient is \(M=p/(2\sqrt2\,\mathrm B(k,3/2))\). The attractive sign gives positive response below the gap edge. Equation (10) has unit upper bound because \(\rho(0)=1\).
2. **Trace scope.** A positive-energy interior level with a simple transverse derivative forces a zero by the squared phase norm. A slice ending at \(h=0\) uses a weight bound even when equality holds there. No trace is required at the isolated minimum. The additional radial condition for \(k=3/2\) uses a limit of interior curves strictly above the edge.
3. **Moving endpoint.** At fixed pericentre, the physical time to a common radius decreases as the outer endpoint increases. The total period increases. The angle ordering converts an absolute difference into the difference of two expectations. The derivative estimate compares the two integrals at the same turning parameter. Its small factor cancels a single pole of the form. It does not establish the squared phase condition in the reverse direction.
4. **Signed spectrum.** The two upper bounds use the positive terms, or the static bound plus positive excess. The latter subtracts exactly the static part on retained terms before estimating. Negative contributions cannot increase the top. A compressed root must still pass the full field equation.
5. **Static proof.** For the extra column, \((rq)'/r=r(3y^\gamma-\gamma r^2Ay^{\gamma-1})\). Its independent diagonal moment is \(\int q^2/0.285\). The sign after elimination subtracts the normalized rank from the majorant. The certificate adds it back with the trace cosine when available. At the edge the mixed virial column uses the signed velocity moment. The shooting test prevents hidden double sign changes in a step.
6. **High frequency.** The first strictly positive term has \(n\le x+1\). For \(\omega\ge10\), an interior anchor satisfies \(T_z/T_b\le1+2/(10\sqrt3)<9/8\). The remaining series is bounded by the integral of a convex decreasing function starting at \(x+1/2\). The three constants have finite integrals even at the diagonal and the central corner.

## Cover and arithmetic checks

- Each action rectangle uses the full Jacobian with its factor \(a\) removed. This is the manuscript's \(J=2b(B-X)LU\). The factor \(a\) is placed inside the spatial norm. The common coordinate \(\sqrt{r^2-a^2}\) allows subtraction at the same physical radius on each fixed slice.
- The squared-radius variable in the Taylor interpolation of \(W\) is bracketed by verified grid endpoints. Second differences are bounded using decreasing \(H\). Third differences with their sign reversed are bounded using decreasing \(-H'\). For the derivative along the moving middle node the lower coefficient of \(t\) on the angular cell multiplies a lower partial derivative evaluated at the larger nodes.
- Every retained anchor is tested against all earlier apocentre cells and its own cell. At a zero or uncertain denominator only the analytic estimate is used. The surface choice is available whenever the bin could meet a nonresonant slice. The row width is common to all choices. Taking a maximum over anchors before adding different pericentre rows is valid because the inner bounds after division by the width are uniform in the same pericentre.
- The \(b=0\) corner uses \(J/B\le2bLU\). At a partial surface cell, the \(k=3/2\) estimate integrates the inverse square root over the active length by a lower bound on \(-h_b\). Each harmonic group uses its endpoint only in the increasing numerator bound. Its actual \(n^2\) is retained in the final denominator.
- Enclosures of the radial integrals are rounded as specified in §5.3. The profile and sine tables originate in Arb. The action calculation uses fixed IEEE precision at both settings. A preliminary non-strict compiler run tripped the floating exception guard in the central orbit calculation. It was discarded. The strict build produced the delivered rows and completed the replay without a flagged operation. The eight-lane sum sees at most 512 terms per lane, including both spatial loops. Padding exceeds the accumulation loss. A static upper bound is never inferred from numerical eigenvalues.
- For the first star the maximum finite numerator is 4145494023 at \(j=436\). For the second it is 4171172567 at \(j=330\). The denominator is \(2^{32}\). The profile precision rerun gave identical group rows. A fresh end-to-end replay also matched both original output files at each precision. The integer checker expands each harmonic over its contiguous block of frequency cells, uses a common denominator and charges \(1/500\) for all omitted harmonics. It verifies 10,067 cells and independently bounds the high range by 0.90 using \(\log(1+40/w_0)<6\). Both sums use the same analytic inequalities and orbit data.
- Each table header contains the index times 100, precision, frequency grid denominator, number of bins, number of detailed harmonics, three steps in units of \(1/4096\), angular count, row and box counts, then three integer ceilings for \(\mathcal G,\mathcal H,\mathcal U\). Each following line starts with an inclusive harmonic group endpoint, followed by 592 pairs of direct and excess ceilings. Divide ceilings by \(2^{32}\). The harmonic factor \(1/n^2\) is applied later.

## Negative controls

| Deliberate false conclusion or mutation | Observed rejection |
|---|---|
| No gap mode at \(k=1.01\) | Static upper 0.96 and edge trial above 1.015 force a crossing |
| No gap mode at \(k=3/2,\alpha=1.35\) | Scaled static upper 0.81675 and edge trial above 1.017 force a crossing |
| Reject all embedded frequencies | Misses the exact toy mode at \(5/4\) |
| Allow a pole perturbation | Nonzero trace on the proposed line |
| Accept the projected toy root with \(c=7/4\) | Second row of the full field equation fails |
| Wrong sign or coupling | Projected eigenvalue differs from one |
| Discard the virial test or add \(0.01r^2\) | The true quotient is regular and the shifted trace fails |
| Accept the virial field as a mode | Interior residual has incompatible central and surface values |
| Drop one group, double the response or enlarge the high-frequency constant | Structural, finite-ceiling and high-tail guards fail respectively |

## Limits

The local work has no outside proof audit. Increasing profile precision tests sensitivity to enclosures. The integer reimplementation tests aggregation. Neither verifies the mathematical reduction independently or removes the reliance on the C++ floating-point model. The Galerkin experiment uses truncated harmonics, interpolation, incomplete constraints and midpoint linear algebra. No experimental value enters a proof bound. The PDF was built in three passes with the final log checked for warnings, missing glyphs and box problems. All 14 rendered pages were inspected.
