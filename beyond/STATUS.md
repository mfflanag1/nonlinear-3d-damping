# Forward XIII and XIV

13 December 2026 · Manuscript proofs and author checks · Independent mathematical review pending

## Start with [Secular evolution of orbital planes](secular/main.pdf)

The proposed answer to the **uniform-rate** part of Rung 7 is negative at every compact pure isotropic Lane–Emden star with 1 < k < 7/2 and no point mass. The fixed-amplitude convergence question stays open.

Take a real smooth perturbation direction supported strictly inside the occupied phase region. Vary the initial state along the ray f★ + εd. Impose zero variations of mass, first position and velocity moments and total angular momentum. There is a nonempty relatively open set of such directions in the weighted kinetic norm on which the following holds.

* Over 0 ≤ t ≤ M/ε the root mean square force error against any single spatial L² profile is at least cε. The profile may depend on ε. Translations and rotations can be chosen anew at every time. The set and constant may depend on the prescribed M > 0. The smallness threshold may depend on the direction.
* For each such fixed direction, on a late interval [a/ε, M/ε] with a > 0 the integral of t³ times that squared distance is bounded below by b/ε². Hence even a bound C(d)t⁻¹⁻δ with a fixed starting threshold independent of amplitude fails. This includes the requested powers 2 and 5/2 in force L².
* With translations alone, or for the error of the original linear prediction in the original frame, the lower bound holds on an open dense set in the smooth test function topology. The argument does not give density for the version allowing rotations.
* One can arrange particle confinement throughout the witnessing interval using Forward XIII, Theorem 14. The main lower bound itself uses no confinement estimate after the initial time.

The mechanism is a nonlinear transport equation for the distribution of orbital planes on slow time s = εt. Its potential includes the stationary response of the background. Opposite frequencies cancel in the averaged torque, including embedded atoms, by commuting the test flow with free transport. A quadrupole and a velocity-odd octupole induce a change in a rotation-invariant cubic moment. The prepared limit, conservation and approximation by smooth data turn that change into the open-set obstruction.

Theorem 3 derives the equation along subsequences on each fixed bounded slow interval. Proposition 5 upgrades field convergence for prepared data. There is no spectral premise, point mass, numerical premise or global apsidal derivative hypothesis in this result. The appendix gives the stability inputs using the published generalized Antonov inequality. See the [source](secular/main.tex).

## Companion [Beyond inverse amplitude in a gravitating star](paper/main.pdf)

| Result | Scope |
| --- | --- |
| Theorem 1 | Spherical confinement up to order ε⁻¹(ε log(2/ε))⁻¹ᐟ¹² for every pure index with any fixed negative initial margin. Uses the analytic estimates in Forward XII. |
| Theorems 2–3 | Quantitative force and particle bounds under (R) or (G). Phase through the longer scale requires a simple radial gap pair and separation from sums of exceptional frequencies for the pure law. |
| Proposition 12 and Theorem 13 | Exact dilation calibration. Failure of the phase prediction at bounded multiples of inverse amplitude in spherical symmetry requires a coupled pair of genuine eigenvectors. |
| Theorem 14 | Full three-dimensional confinement through c/ε from the occupied sublevel or a sufficiently small fixed enlargement. Uses polynomial frequency sublevel bounds and a repeated encounter estimate. No spectral exclusion. |
| Theorems 17–18 | Gap-mode obstructions to unshifted linear prediction. Theorem 17 gives lower bounds on intermediate intervals. Theorem 18 uses a separate dilation proof. |

There is no certificate here of the separation condition for any pure gap star. The conditional phase conclusions must be kept separate from the all-index claims. See the [source](paper/main.tex).

## Limits of the answer

The estimates do not yield nondecay as t tends to infinity for one fixed nonzero ε. They do not rule out an amplitude-dependent delay or an evolving family of profiles. Neither uniqueness of the slow equation nor global particle localization at fixed amplitude is claimed. The work does not establish a forward damping theorem for the remaining classes or a priority claim.

[Checks and risks](verify/AUDIT.md) · [Handoff](HANDOFF.md) · [SHA-256 manifest](verify/SHA256SUMS)
