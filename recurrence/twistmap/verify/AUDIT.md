# Diameter test, author audit

14 December 2026. The argument is independent of the proposed recurrence witnesses. It concerns the characteristic transport for a specified force on a line. No external dynamical theorem or spectral claim is used.

## Analytical checks

The Lane–Emden estimate uses a first contact in radius. It never changes variables by assuming the homology ratio increases. The surface comparison is an exact derivative even at a turning value of that ratio. The beta integral for the Kepler upper comparison of the binding energy uses the time from zero to the edge twice, giving π times the square root of R³/(2M).

The lab oscillator amplitude has a positive exponential in time. Its change during the inner passage is an excess travel time acting around the displaced center. Entering from the other side gives the same angular law. The angle lift removes exactly 2π of the exterior amplitude increment, and a sign reversal of the incoming velocity contributes another π to the clock time. Opposite entry sections therefore alternate.

In the variational argument the primitive removed from the cost depends on both endpoint angles through a difference. This keeps the equations unchanged. The nonnegative step cost gives a uniform increment bound, allowing a whole angular interval between minima to be traversed with a generating function defined only near the diagonal. Removing a first step of zero limiting size saves a strictly positive diagonal cost. The phase values at different angles are compared only by the telescoping sum. Each strict comparison of incoming values is at one common angle. At a fixed angle the two observation times can differ with action, and their derivative is included in the bounded-time comparison.

An earlier approach compared an incoming trajectory to one asymptotic only in backwards time. It did not yield forward growth without a compactness hypothesis. The delivered proof uses two forward paths and tracks the fixed values over all three phases. No convergence of derivatives in the infinite-time limit is assumed.

## Controlled tests

| Program | Independent calculation | Control |
|---|---|---|
| [cert](cert.py) | Symbolic residual, integral certificate and numerical Lane–Emden integrations over six indices | An index outside the comparison range and a constant Cauchy test |
| [passage](passage.py) | Full physical-time integration of the forced line orbit on a harmonic replacement of a k = 3/2 potential. Compare two orientations and three potential signs with quadrature of the proposed map. | Rotate about the origin during the moving passage |
| [branches](branches.py) | Solve the sparse two-point equations for both branches of an offset rotation followed by a linear twist. Measure the asymptotic slope and the action gap over four delay sizes. | Apply the centered equations to the computed paths |

The exact algebra in cert is also given in the proof. Passage uses a spline of a stellar potential, with a smooth finite join at the center. The test does not impose the time-dependent Poisson equation. The time integrator tolerances were tightened after a first error nearly reached the stated threshold. Branches uses a surrogate twist and a constant delay. Its finite truncation and numerical derivative comparison are diagnostics. It tests the predicted scales even when the centered control would give an entire fixed circle.

The reproduction script checks manifest entries before and after the run, compares raw logs, uses three TeX passes without shell escape, rejects diagnostics and compares extracted PDF text.
