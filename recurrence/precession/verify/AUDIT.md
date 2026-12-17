# Author audit of A nonlinear signal over a full precession interval

14 December 2026 · Proof draft · Independent review pending

Read [the paper](../paper/main.pdf) and [review questions](../HANDOFF.md). The numerical checks isolate specific formulas or model problems. They do not simulate the complete nonlinear six-dimensional evolution or certify the asymptotic inequalities.

## Analytic checks

1. The star used in the comparison is the original steady law. A much lighter bridge makes the initial positive set connected. Total mass and energy are restored by scaling the entire solution. For a matched solution use the force change from its own time zero to avoid confusing the stationary scaling correction with a dynamic response. The phase derivative at the cutoff has only Hölder regularity when k < 2.
2. The true path bound of Lemma 5 is used before the surface penalty in Lemma 6. The near Newton cutoff is b^(3/2). Its spatial L² cost is converted to the chart with loss b^(−1/4). A supremum bound obtained by optimizing the split retains log(2/λ)^(1/6). The time spent in the layer adds a further factor √b. Using a pointwise estimate alone here would not give the desired near-path error throughout the index range.
3. The reference law (17) is formed entirely from freely evolving data. The estimate (20) is derived from (16), the core bootstrap and actual paths. In (21) only the smaller remaining averaged velocity is smoothed. Its first derivative in supremum norm and second in L² can each cost d/η. Multiplication by ζ before integrating gives the needed bound. The first comparison by paths does not rely on the frequency estimate being proved.
4. In (28) only the signed density is pushed forward. The free and first-order potential both change in time. Omitting the explicit derivative would give an incorrect identity. Both endpoints are extended by free streaming since the corrected remainder need not start at zero. In (27) the differentiated input and the final work estimate simultaneously cost the leading order. The energy divisor has a strict margin. Section 9 explains the resulting T^(−1/5) restriction on ζ.
5. The leading interior cancellation in Lemma 9 uses two facts. The radial time weight kills the largest frame frequency of each inverse-power harmonic. The averaged torque differentiates the test in the frame, leaving no frequency zero. In degree four the remaining frequency two pairs with neither degree two alone nor the mixed product of frequencies zero and four. The bounded penetration error at the surface must be integrated against the small density change there.
6. In (33) differentiation of the self-energy cancels the core self-work. To compute work of the comparison current, pair h¹ with the extra current from the periodic primitive in (26). Its divergence is needed to use continuity. The term left after integrating the velocity derivative is of order T⁻² in the physical source. The smallness choices are first c at fixed S and profiles, then b depending on c.
7. In (35) free transport is subtracted before sending b to zero. This matters when ζ is smaller than b. The degree-four sign follows from the negative Newton interaction, positivity of the apocenter test, and the frequency-four product. Alternating signs alone give a shape test of size λζ. The leading quadrupole independently tests the larger size λ.

## Controls and results

| Script and output | Check and failure control |
| --- | --- |
| [ledger](ledger.py) · [log](ledger.log) | Checks 17 affine comparisons on both closed index intervals with exact arithmetic. Either shift of the cutoff exponent fails a saturated comparison. Dropping the current improvement leaves too large a term. |
| [dynorbit](dynorbit.py) · [log](dynorbit.log) | Lane–Emden orbits for k = 1.06, 2, 3.36. The time-domain defect and the eccentricity calculation agree. Fixed angular momentum gives the wrong energy derivative at contact. |
| [framework](framework.py) · [log](framework.log) | At three more indices, integrating along a closed angle tests the precession sign and the derivative of q in velocity. Reversing the sign misses the mean work identity. |
| [moving](moving.py) · [log](moving.log) | A pair of moving smooth sources plus a test force on three actual stellar backgrounds. The normalized energy residual is at most 2.1 × 10⁻⁸. Omitting the time derivative gives at least 0.32 and reversing it at least 0.64. |
| [current](current.py) · [log](current.log) | Velocity integration and a Fourier primitive on a circulating Gaussian in a degenerate harmonic flow. The divergence error is below 9 × 10⁻¹¹. Omitting the fast current leaves errors above 0.23. This checks the continuity mechanism in a model. |
| [freqcut](freqcut.py) · [log](freqcut.log) | The three measured powers for a smooth frequency cutoff are 0.50000, −0.50007, −1.50000. A quadratic contact gives significantly different exponents. |
| [shield](shield.py) · [log](shield.log) | Direct orientation and anomaly integration of the degree-two and degree-four interior kernels gives residuals below 10⁻¹⁴. Incorrect clock and radial power variants fail. Direct integration gives a cap exponent 1.499933 and checks the point-band formula away from scheduled visits. |
| [cycles](cycles.py) · [log](cycles.log) | A k = 2 surface coefficient, directly summed Newton quadrupole, orientation quadrature and two opposite small couplings in the changing averaged field give a centered first variation. Maximum absolute discrepancy from (4) over six visits and four intermediate times is 4.1 × 10⁻¹⁰. Freezing the quadrupole gives 0.00628. The small-coupling derivative belongs to the orbit model. |

## Corrections during development

An early point-band antiderivative omitted the upper-end sine term and used the opposite sign for the remaining endpoint difference. Direct quadrature over 59 times now agrees to about 7 × 10⁻¹⁵. The discarded expression errs by up to 0.792. An intermediate exponent choice balanced the energy divisor but missed the cost of differentiating the input. It was discarded in favor of (5). The logarithmic factor in the near-field supremum has also been retained explicitly. These are author corrections made before packaging.

## Reproduction

Use `sh verify/reproduce.sh` from the packet root in the project. The archive README gives a portable invocation. The harness checks hashes before and after, runs the eight scripts in sequence with numerical threads limited to one and requires identical logs. It rebuilds the manuscript in scratch with three LaTeX passes and compares the extracted PDF text. Reproduction across software versions can require manual comparison. No numerical result is a premise of the proof.
