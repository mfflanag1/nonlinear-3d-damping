# Self-audit and falsifiers

17 December 2026 · Author checks only · No external reviewer

The [paper](../paper/main.pdf) gives the proofs. This audit states what the computations exercise, which implications were challenged, and what they leave open. Independent mathematical review is pending. Nothing here asserts novelty or submission readiness.

## Reproduce

Run from the package root.

~~~sh
shasum -a 256 -c PACKAGE.sha256
sh verify/reproduce.sh
~~~

The replay selects a suitable Python 3 or uses the interpreter named in the PYTHON environment variable. The recorded environment was Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3, SymPy 1.14.0, python-flint 0.9.0, Apple Clang 17.0.0 with signed 128-bit integers, TeX Live 2026 and Poppler. A C++17 compiler accepting -ftrapv is needed. There are no network or sibling-directory inputs. All temporary work is inside a disposable directory at the package root. The PDF-only command is sh verify/reproduce.sh --pdf. The optional --save flag replaces the stored evidence, so only use it on a working copy when changing the package.

The default replay checks the manifest when present, rebuilds the manuscript and page images, runs the diagnostics, regenerates the coefficient tables, compiles and runs the integer comparisons and tests both expected failures. It then checks the higher precision tables and the separate floating-point ODE. It requires the recorded **certificate** bytes and the numerical bounds printed in the paper. Differences in PDF and diagnostic bytes across tool versions are reported. The original evidence remains untouched. The manifest covers every delivered file except itself.

## Mathematical audit

| Potential failure | Check or repair | Residual risk |
|---|---|---|
| Conflating phase \(L^2\) and \(L^2(1/w)\) at the edge | Lemma 2.1 uses convex tangents on compact interior sets and exhaustion. Only weak limits are written \(wq\). The actual error can cross the cutoff. The unweighted variant in §4.3 explicitly changes the point-spectrum hypothesis. | No automatic weighted regularity for an unweighted embedded eigenvector. |
| Applying LMR in a prescribed frame | The only specialized stability inputs are [LMR Theorem 1.2 and Proposition 3.6](https://arxiv.org/pdf/1007.4095). Multiply the physical population by \(4\pi\), divide the Hessian by that factor. A cutoff moment supplies a stable translation slice. The contradiction proof uses conserved interior Casimirs to kill the energy projection. | The center can move indefinitely. Weighted phase closeness alone does not control a first moment at arbitrarily large radius. |
| Neglecting escaping mass in the compact Poisson map | Outside the box the mass and kinetic bounds cost \(O(d^2)\). The \(L^1,L^{5/3}\) interpolation weights \(7/12,5/12\) give density \(O(d^{5/3})\) in \(L^{6/5}\). Inside, the negative adjoint of the compact spatial lift is the potential. | The proof does not make the full phase support compact. |
| Missing static solutions or a momentum Jordan chain | Project invariant amplitudes and remove the static field by (12). Restrict the unitary group to zero first moment and momentum. The cutoff slice alone would not suffice. | In the forced problem the invariant pairings need slow compactness or an instantaneous subtraction. |
| Treating RAGE as pointwise in time, or needing uniform dispersive estimates | On finite-rank observations the mean ergodic theorem applies to Hilbert–Schmidt conjugation. Approximation is in operator norm. Trace-class covariance for the limiting invariant law gives the nonlinear formula. | Compact observations permit individual late refocusing. No uniform rate follows. |
| Losing the signed term from a degenerate mode | The joint spectral truncation of the two commuting skew generators gives a real self-adjoint quotient, bounded for each truncation. Differentiate the quadratic pairing at fixed truncation, use invariance, then pass to the limit on the lifted field. There is no inverse at zero in this step. | Does not imply zero squared variance. |
| Losing a boundary term at \(J=0\) | Derive the slow equation in invariant variables. Disintegrate away from zero angular momentum and prove the zero trace by extending to negative time on individual spheres. The omitted set is null. | No general uniqueness claim for nonzero projected data. |
| Incorrect energy accounting in §5 | The initial exterior tag has bounded normalized height and mass. Its free evolution has no nonzero point frequencies, including crossing and pure Kepler orbits. The joint invariant law forces the tag to be static. Pairing it against the zero-mean field preserves its leading price. | The tag argument uses the launch at time zero. It cannot be restarted automatically at an arbitrary late origin. |
| A gap solution with the wrong regularity for a dual test | Extend the radial free multiplier past \(e_0\) before cutting off. Polynomial variation bounds justify two derivatives. The remaining cutoff error is bounded by the exterior price. The exact-tangent family uses a canonical displacement to preserve positivity. | The exact tangent can be rough at the boundary. The separate interior family gives a linear Cartesian \(C^1\) size. |
| Inferring lifetime from an eigenvalue alone | The nonzero demodulated pairing is controlled for a fixed positive slow prefix. The field lower bound follows by compactness and absence of free atoms. Proposition 8.1 additionally requires exclusion at \(2\omega\) and uses a saturating energy budget for exactly tangent data. | No radiation coefficient, long-time periodicity or lifetime on \(\delta^{-2}\) follows. |
| Assuming the cloud sees only the initial star | Stop each expanding velocity label on accumulated force or maximal force gradient. Invert the position map on the still-active set only. \(L^2\) force and \(L^{4/3}\) maximal gradient make both stopped budgets integrable. Use the full conserved budget to bound the opposing current of all other exterior matter. | The complement of the escaping tag need not be wholly bound. A limiting local speed is unproved. |
| Iterating a finite-time bound forever | The last proposition uses the total force modulus only on segments of length \(c/\sqrt{1+|\log\delta|}\). The two-time kernel product changes from \(1/\delta\) to \(1/u\) at separation \(\delta\). This gives the explicit log loss before first exit. | A fixed strictly negative launch can neither be declared globally confined nor declared ejecting from this estimate. |

## Computer-assisted proof and arithmetic trust

[Coefficient generator](tables.py) · [Integer quadrature](gap.cpp) · [Driver](certify.sh) · [Certificate](certificate.log)

The computation is a finite sufficient inequality. It does not diagonalize a discretized linear VP equation. The trial field is \(\exp(-r^2/5)\), and the positive lower sum keeps only the first radial harmonic. The upper period proof covers **all** stellar actions, including the omitted part of the lower sum.

1. In \(y=r^2\) use the exact integral step for \(z=\theta(\sqrt y)\) and its weighted density moment. Both kernels are nonnegative. Bound \(z'''\) globally, use an interval on the second Taylor coefficient of \(z_+^{n_0}\), and include the exponent uncertainty at every point. This treats the vacuum crossing explicitly. The integer tables round the ball endpoints outwards.
2. For \(C=-A[a,b,y]\), the second divided difference with sign reversed, monotonicity follows from the simplex average of \(-A''\). Period upper bounds use the largest possible upper corner in each strip. Concavity gives the slope filter. Near circularity the right derivative drop lower-bounds \(2C\).
3. For the response, the domain consists of full squares passing the binding and width filters. The width, endpoint factors, time fraction, trial drop and energy-weight bounds are one-sided. Each angular drop is nonnegative. The sine argument is rounded down on the increasing half of the sine curve. The beta normalization and turning-point determinant are separately checked symbolically.
4. Signed products use 128-bit integers where needed. At \(Q=10^{10},H=2000\) the largest chord-denominator products are bounded by \((29H)^2Q^2\), below \(4\times10^{29}\). The root test compares \(r^2 c\) with \(Q^3\) after a numerical guess. The adjustment loops establish the integer inequalities. The accumulator has fewer than \(9\cdot40\cdot29\cdot40\) cells, each bounded by \(100Q\). The program runs with assertions and overflow traps enabled. Floating-point square root does not decide rounding.
5. The certificate checks two disjoint exponent ranges and two comparison periods. In units \(10^{-10}\), the norm upper bound is 10509358531. The response lower bounds are 10821800137 and 10815448043. The all-orbit period ceilings in those units are 198895635691 and 200350930317. The right endpoint of the first \(k\) interval is \(1+10^{-10}\). Its left endpoint 1 is used only for coefficient bounds.
6. The [higher precision test](crosscheck.log) repeats the same recurrence at 224 bits and checks intersection of every coefficient interval with the 144-bit version. The alternate ODE solves \(u''=-r(u/r)_+^n\), \(u=r\theta\) in SciPy at both ends of each interval. It agrees at 60,000 positive mesh points per exponent within an added \(3\times10^{-10}\) FP allowance. This second calculation cannot certify an enclosure.

The proof trusts the mathematical enclosure argument, the implementation, Arb arithmetic and the compiler. It is computer-assisted, without formal verification. Repeating the same recurrence is a precision check. Independent interval implementation or external mathematical review remains desirable.

## Falsifiers actually run

| Broken alternative | What failed |
|---|---|
| Test period 19 at the first range | The all-action upper comparison fails, exit 2. |
| Test period 22 at the first range | The retained response falls to 0.7709767310, exit 3. Failure of this one trial cannot exclude a mode. |
| Replace \(A'=u/r+u'\) by \(2u'\) | The separate ODE comparison rejects it at all four exponent endpoints. |
| Drop the Jacobian half, reverse the skew-identity sign or commute a noninvariant test | The [symbolic and matrix tests](controls.log) reject these changes. |
| Require order-one observed power from a coherent shrinking frequency packet | For a rank-one test the packet retains phase but its power scales as \(1/T\). The identity and an atom both retain unit power. |
| Suppress static motion solely from \(o(1)\) residual | The intermediate cosine retains power near one half. |
| Drop a resonant second harmonic by phase averaging | The mixed quadratic product has a nonzero average after demodulation. |
| Set total momentum to zero with only an uncompensated cloud, or let a frozen negative-energy trajectory escape | Momentum fails and the radial test particle turns. The actual VP cloud proof is analytic. |
| Use \(p=3/2\) for the maximal gradient budget | The time exponent becomes \(-1\), so the integral diverges. |

The [FP radial diagnostic](spectral.py) also challenges the assumed transition near 1.24253548 at two resolutions. It subtracts orbit means, sums the static variance directly and adds first-ten-harmonic dynamic corrections. The angular grid and Gaussian basis are finite. It assumes the longest period occurs at the radial edge and omits extremely narrow turning pairs. Its opposite-side tests at \(1.01\) and \(1.5\) fail as intended. The degree 0, 1 and 2 near-radial numbers are free orbit frequency offsets. The feedback error estimate and loss of observable strength follow in §3. These experiments do not test the entire point spectrum.

## Build and scope

[Build record](build.log) · [Replay record](replay.log) · [Manuscript](../paper/main.pdf)

Three pdflatex passes with shell escape disabled. The final pass has no TeX warnings, missing characters, undefined references or overfull or underfull boxes. All 19 pages were rendered with Poppler and visually inspected. The replay checks page generation and text extraction. It does not automate a mathematical review. The packet has no dependency on another Track B result, a reviewer, a registry, a release or an external model.

