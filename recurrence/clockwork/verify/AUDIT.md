# Author checks for delayed relaxation and orbital clocks

14 December 2026 · No independent review of these two new proofs has occurred. [Scope](../STATUS.md) · [Review order](../HANDOFF.md) · [Inputs](../DEPENDENCIES.md)

## Main decision

The [rate paper](../rate/main.pdf) would rule out a single uniform inverse-square or faster force estimate in the specified phase \(C^1\) class, even with support restricted for the whole future. Its energy comparison concerns a family indexed by amplitude. For any one family member the force actually tends to its limit. Reinterpreting the rate obstruction as recurrent nondecay would invalidate the conclusion.

## Analytic checks on the rate argument

* **Frequency side.** The future kernel on harmonic time dependence \(e^{-i\lambda t}\) gives a lower half-plane boundary value. The density row is derived with both signs of radial velocity. Its measure uses \(2(b-a)E_a E_b\) and an inverse radial speed. After splitting the factor \(b-a\), the change to frequency in each term kills the boundary at the observation radius. The \(a=0\) endpoint survives as an integrable inverse square root. The vacuum derivative is locally \(L^p\) for \(1<p<2\) with \(p(2-k)<1\). The common row majorant is required before taking operator norms. The logarithm difference has gain \(3/2-1/p>1/2\) including the jump. Constants deteriorate near the lower index endpoint.
* **Physical radius.** The row bound integrates in unweighted radius. Temporal inversion first gives representatives at almost every radius. The outgoing Duhamel representation gives continuous phase and hence density representatives. The term \(w\partial_r b\) is integrated along radial legs. The transverse term uses total angular travel. A spatial field \(L^2\) bound by itself would not give a bound along an individual orbit.
* **Terminal law.** The finite terminal law differs from the star in a compact interior region. It matches mass at every terminal time. Its Hamiltonian defect is minus one half the squared free field and vanishes only in the limit. Exact area matching of every positive superlevel is not used. The first variation has zero orbit mean, and the true conserved height integrals differ from the stellar ones by \(O(\varepsilon^2)\) on each fixed smooth test. The normalized mean thus vanishes at any hypothetical comparison failure scale \(d\gg\varepsilon^2\).
* **Vacuum and time integration.** Expansion of the density law at second order takes place in velocity \(L^1\), uniformly in position. The moving cutoff costs \(O(\varepsilon^{k+1})\) there. The current of the squared incoming profile tends to zero by angular averaging and parity. In the differential inequality the growth coefficient integrates to \(O(L^2+1)\) and the rescaled source integrates to \(o(T)\). This yields the strict little-oh needed for the true height error. The source of the residual field is small in spatial \(L^2\) and bounded in supremum. Both bounds matter at the center.
* **All trajectories.** On a unit interval the integral of speed inside a small ball is bounded by its radius via variation of Cartesian coordinates, including near the central equilibrium. The double radial period removes dependence on a singular orientation at a diameter. The actual step comparison differentiates with frozen step lengths and sums the perturbation of the variations of stellar energy and angular momentum. The bound from the earlier part of the argument is \(T\int\|B\|_{C^1}=o_L(1)\).
* **Quantifiers.** Launch at \(-L/\sqrt\varepsilon\), keep \(L\) fixed through every energy, support and derivative limit, then choose a small enough amplitude for each increasing integer \(L\). This preserves a single support box across the family. For two separated subintervals at the focus the scaled force has a positive distance between their values. Translation optimization costs at most a factor two on that lower bound. A triangle inequality then handles arbitrary fitted shapes. The absolute gap tends to zero along the diagonal.

## Analytic checks on orbital clocks

* In [§3](../paper/main.pdf) the inverse is cut off in physical energy, so an actual height falling in the wave range at a distant point never needs an angular chart there. The Poisson derivative cancels the main work in the comparison energy. The dual calculation holds for fixed macroscopic tests. It does not claim a uniform pointwise approximation of the oscillatory slope.
* At the first fold one fixes a reduced profile, lets the comparison interval shrink at fixed reduction, then removes the reduction. The strict inverse constants need not be uniform in the final limit. The focusing theorem starts strictly before the fold.
* The measured clock includes both the energy displacement and the change of potential. The alias in §5 is a scalar filtered observation. Shrinking the prescribed phase tolerance can shrink both signal coefficients. The linear prediction and the true pulse are different objects.
* In §6 the zero-frequency spectral gap extends an exact limiting half-line identity. On a fixed frequency fiber both ends of a nonzero harmonic's radial support are detected by a local Abel integral. Two canceling branches would need the same pair of turns and hence the same harmonic. Three or more harmonics are outside the argument.
* In Theorem 11 the weak invariant mean may be nonzero but has zero field. The estimate propagates the modulated functional itself. At a launch with small gradient, integrate in the phase variables at fixed fractional height. The two limiting endpoint costs are one half the sum and one half the difference of the energy budget and the packet norm squared. At the fold the oriented material integral has lower bound one half the packet norm squared by the one-sided slope inequality, also for negative heights of the signed perturbation.
* In §§7–8 the signed path work uses the difference of the two leg phases. The geometric denominator is differentiated along with the numerator. Parseval is applied after period averaging. The comparison near zero uses the conserved angular momentum and radial moment, without dividing by angular momentum. The bootstrap absorbs the block error for \(\varepsilon H^{5/2}\le1\). Summing absolute block bounds retains a cost growing with time at fixed amplitude.

## Diagnostics and controls

All are deterministic local probes. The independent computations in a test use different formulas, grids or dynamics. They are author diagnostics, without interval arithmetic or a proof of the continuum conclusions. They do not evolve the full nonlinear self-consistent star through the diagonal sequence.

| Program in this directory | Tested quantity and control |
|---|---|
| rows.py | Direct velocity quadrature versus two-turn density for one primitive with a complex multiplier. Worst relative discrepancy below \(3\cdot10^{-6}\). Dropping a square root fails. |
| twoperiod.py | Cartesian variational flow versus differentiated apsidal rotation with a time correction. Includes a diameter, low angular momentum and a near circle. Omitting the time correction fails. |
| modulate.py | Differentiate the field through Poisson and the two kinetic equations. The direct relative error is below \(5\cdot10^{-7}\). Dropping the nonlinear current fails. |
| vacuum.py | Integrated velocity moments through a translated cutoff and boost. Omitting the quadratic boost cost leaves a nonvanishing error. |
| clocks.py | Differentiate frequencies via action and potential quadrature. Deleting either contribution fails. |
| measured.py | Compute the launch potential from enclosed mass of a wound perturbation with dilation. Phase discrepancies at delay 400 are below \(5\cdot10^{-5}\). Fixed potential and unwound controls fail. |
| aliases.py | Dilation transfer from harmonic four to five and timing of a model measurement. Averaging out angular dependence or shifting the timing removes it. These are sample harmonics, with no spectral certification of the filter. |
| folding.py | Solve the inverse equation and finite-difference its transport. Reverse speed and unperturbed energy controls fail. The slope changes sign after the predicted fold. |
| duality.py | Invert the height law to integrate the primal cost. Compare its conjugate with shifted energy and test the weak average. A phase-locked test violates the averaged value. |
| visibility.py | Separate real flight and angular quadrature grids for first harmonic reconstruction. Dropping the cosine changes the recovered amplitudes. |
| doublet.py | Force cancellation at seven inner sensors for two equal temporal frequencies, then integrate real orbits on a fresh mesh. Inner residuals are below \(2\cdot10^{-14}\) while outer responses exceed 0.11. This illustrates the two endpoints, without proving band multiplicities. |
| price.py | One component of the launch gradient computed by finite differences. An unshifted prediction misses the limiting term. |
| penalty.py | Direct inverse height cost at a fixed energy and the material overlap. The washed-out and wound launches differ. Taking the material test far past the fold loses its lower bound. |
| pathwork.py | Direct flight work versus the two signed legs. Adding the legs fails. |
| residue.py | Direct multiple returns versus one-return derivative. Fixing the denominator gives relative errors above 0.7. |
| slope.py | Frequency derivative at fixed radius and radial velocity. Holding energy fixed instead changes the result. |
| hist.py | Action area, energy Hessian and angular mixing. Removing the turn Jacobian fails. |
| periods.py | Quadrature and ODE return across the surface and on diameters. The harmonic trap and exterior Kepler controls distinguish the cases. |
| fold.py | Finite projection of the frequency response. Sign, endpoint, frequency shift and atomic controls. |
| work.py | Signed particle work with resonant, canceling and shifted forcing on reference and driven paths. |

## Calibration and limitations

The first coarse outer-turn grid in the density comparison underresolved the extended star at \(k=3.23\). The final grid resolves the range logarithmically and uses the one-sided divided difference at near-coincident samples. An early direct subtraction there gave a zero denominator. The two-arm outer sensor initially lay near a small response and was moved farther into the outer-only region. The first modulated energy test had weak sensitivity to dropping the current at low index. The final test increases the contrast between the two prescribed profiles. A development version of the fold overlap diagnostic divided by an extra amplitude. Its implausible value above 2000 exposed the error. The shipped dimensionless ratio is about 0.91 with both an upper and lower check. No computed constant enters the analytic proofs.

The [runner](reproduce.sh) checks all three internal manifests before and after, compares every log byte for byte, performs three passes on each manuscript in scratch, rejects build warnings and compares extracted PDF text. Rounding and library differences can affect byte comparisons. The [review guide](../HANDOFF.md) identifies the highest-risk steps for a fresh independent assessment.
