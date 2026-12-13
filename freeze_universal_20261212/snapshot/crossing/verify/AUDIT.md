# Internal proof and reproduction audit

12 December 2026

## Scope

Theorem 1 removes all bounded orbit tests at every frequency in a linearly growing interval for the even degrees. This is stronger on that interval than ruling out a persistent analytic family. Theorem 8 concerns only changes of the dimension of families of local identities. It does not classify the full kernel at an isolated frequency. The proof uses supplement V, especially its polygon independence calculation, its parametrix on zero-extended Sobolev spaces and its analytic test argument. These are manuscript dependencies. They have not received independent review here.

## Quantifier and support checks

* Fix the star and a central upper turn bound \(B\) first. The continuous period polygons can be built using only positive interior vertices. The connector at the origin has finite period slope and amplitude. Compactness and rounding provide a uniform number of steps, uniform turn separation on each step and fixed geometric neighborhoods, even at the initial point zero.
* The small lower turn cutoff is chosen **after** the order-bound constant. Its choice is independent of the degree because \(2h/\sigma\) is bounded. This ordering would fail if the order constant depended on the lower cutoff. The norm used to prove that constant is the norm on the extended interval including zero.
* The period construction uses longitudinal index zero. This requires even rotation degree. No conclusion for odd degree follows from it.
* Only the test is extended. Physical graph amplitudes remain on the original annulus and vanish at chart boundaries with enough derivatives. A formal analytic continuation of a kernel to negative squared radius is used in the outer-event argument only.
* At any fixed degree the window is bounded. No sum over angular degrees eliminates a temporal spectral gap at a fixed projected degree.

## Matched inversion

The two endpoint kernels have square-root times with generally different coefficients. The hyperbolic cosine uses the phase of the starting endpoint with its first argument equal to the variable of the second integration. Reversing the arguments would spoil the cancellation. The angular average is half the integral over one full circle. On the deformed contour the argument \(u\) stays in a fixed complex neighborhood and the factor multiplying the inverse circle variable is a difference evaluated at \(x,z\). This produces the linear separation in the exponent. Cauchy differentiating costs one frequency power on the matched term and two on the other. Only the matched term is inverted.

Volterra iteration adds lengths on the straight integration simplex. The other endpoint is transferred to the next disk. The prefactor in the disk estimate tends to the true absolute endpoint weight as the radius decreases. Replacing it by an unspecified constant on every edge would invalidate the contraction. In the path estimate the multipliers are contracted before the infinitely many shrinking disks are summed. The inverse on germs gives the continuation from the last image backwards along each path. Bounds on the intermediate disks need not be propagated from a fixed initial radius. The three-circles step uses finitely many disks depending on the star and \(B\), not on frequency.

## Signed crossing and event checks

The planar trajectory starts at apocenter, so the full time integral equals the outgoing chord integral times \((-1)^{p+h}\). The sign is identical on the two physical branches. At the crossing the complex zero of \(Z_-\) moves into the lower half-plane for positive signed momentum. The physical integral then equals the upper detour. The lower minus upper integrals give the positively oriented residue. The apocenter changes with momentum but contributes no change to the first transverse derivative \(1/u\), by angular momentum conservation.

The initial numerical comparison for \(h=2,d=0\) failed because I substituted 3 for the binomial coefficient \(\binom{2}{1}=2\) in the reference value. The correct coefficient for the lower minus upper integral is \(8\pi/u^2\). I corrected that reference without changing the integrator, the sampled momenta or the error gate. The cubic coefficient retains its negative sign. In the branch check a preliminary bracket at the double central turn evaluated an unused ratio as zero divided by zero. The bracket now starts strictly above zero. The final verification treats all Python warnings as errors.

For a paired event the proof needs the divisibility condition while one label is not imposed. The period level supplying the jet test has radial turn between \(B/3\) and \(B/2\). Its period is separated from both endpoint periods when \(A/B\) and \(B\) are small. Thus the omitted label is not used in proving the transfer. For an outer event the graph can exceed its starting radial turn. The continuation past that turn by a fixed distance is needed and is included explicitly.

## Computational checks

| Check | What is compared |
|---|---|
| [contour.py](contour.py) · [log](contour.log) | Direct angular integration and two deformed circles for nonconstant phase and amplitude. The final scaled examples run to frequency 100000. |
| [residue.py](residue.py) · [log](residue.log) | Direct complex-time planar motion above and below the crossing. Linear and cubic jumps and the removable case. |
| [signs.py](signs.py) · [log](signs.log) | Full Cartesian period and two-turn integral using time and angle in a different coordinate. Both angular orientations and both reflection signs. |
| [branches.py](branches.py) · [log](branches.log) | Three label pairs, two endpoint events each, with 80 sampled radii on each graph. |

The stellar checks use the normalized cubic Lane–Emden series truncated at degree 35 in squared radius in [star_cubic.py](star_cubic.py). They are floating-point diagnostics on central orbits. They do not certify a cutoff, a rank or the uniform analytic estimates. The matched integral uses synthetic nonconstant phase functions to check the kernel lemma separately.

All four numerical logs reproduced byte for byte with Python 3.10.14, NumPy 2.2.6, SciPy 1.15.3 and SymPy 1.14.0. The final build had 11 pages and no warnings or box diagnostics. The independent compilation gave identical extracted text. The page overview was inspected. No external model or remote machine was used.

