# Author verification record

16 December 2026, New York. No independent audit of this draft has been performed. The analytic steps, source code and interval-to-continuum transfer are open for review.

## Dependency map

* Theorem 1 uses the response form, the two-circle estimate in [the supplied chains source](../notes/inputs/chains.tex), elementary central asymptotics and Lemmas 2–6 of the new paper. The optional tuned time unit uses the spin equation and simple eigenvalues. Neither the physical averaging theorems nor convergence of the formal detuning series is used.
* The finite inequalities for Lemmas 5 and 6 are computer assisted. The table and the four decimal files are the numerical proof inputs. The calculations need neither the shooting optimizer nor its correctness. Arithmetic trusts Python, the installed python-flint/FLINT ball and polynomial operations and the checked implementation. No interval integration of a discrete stellar mesh is claimed.
* Theorem 7 and Proposition 8 are analytic. The former is conditional on a smooth exact shot and a smooth family of rational circles. The latter applies on the smooth action rectangle without exactness of the background. The stellar multiplier bound is common to the proofs. No empirical Fourier floor is used.
* Section 8 is a separate finite-radius experiment with projection and discretization errors. Its radius, degree cutoff and action nodes are not certified examples of the limiting choices in Theorem 1.

## Reproduction

Run `sh verify/reproduce.sh` from the packet root. The script sets the prescribed thread limits and bytecode options, uses nice priority 10, compares nine logs bytewise, verifies the available manifests and rebuilds the 14-page paper three times with shell escape disabled. The third pass must contain no warnings, underfull or overfull boxes, missing characters or unresolved references. It compares layout-preserving extracted text. The PDF was also rendered page by page and inspected. A build timestamp may change the binary. Exact floating logs depend on library versions and platform. See [the recorded environment](../REPRODUCTION.log).

Run `sh notes/sphere.sh` for the separate [direct angular check](../notes/crosscheck.py). It compares its own log. The optional generator is discovery code. To rerun it on an extraction, set SAVE to a new scratch directory, set NEG to 0 or 1 and run verify/generate.py with the same environment as the reproduction script. The four shipped witness files are authoritative. Never regenerate into their directories during an audit.

## Arithmetic ledger

| Check | Observed result | What can invalidate the inference |
|---|---|---|
| [Exact tables and controls](controls.log) | All common coefficients identical as strings, no duplicate modes, only first (6,6) changes. Reflected evolution error 3.85×10⁻¹⁶, tangent error 1.66×10⁻¹⁰. | Check the sign convention for the coordinate bracket, conjugate pairs, action weights and lift. Wrong target and transposed tangent give 0.087 and 0.969. |
| [First endpoint](check-244.log) and [second endpoint](check-neg-244.log) | Both initial errors below 10⁻¹⁶. Both space-time residuals below 10⁻¹⁴ on each patch. Strain bound below 0.77. Largest path error estimate below 1.86×10⁻⁶ radians. | Verify strain for degree two using the trace-free part of the Hessian. Verify path joins, reflection order, real Taylor remainder and endpoint conversion to longitude. |
| [Full interval](bridge-244.log) | Minimum affine terminal defect about 1.3262759884×10⁻⁴. RMS nonlinear cross terms below 2×10⁻⁷ and 2×10⁻¹². Weighted error below 5.23×10⁻⁵. | The value labeled true uniform margin in the log is the arithmetic margin after subtracting twice the transport error. The final projected inequality additionally spends less than 10⁻⁶ for the weak patch comparison. The claim uses only 2×10⁻⁵. |
| [Direct angular check](../notes/crosscheck.log) | SciPy values on 117 azimuths, 58 latitude nodes and 48 times recover both cross terms and the minimizing parameter 0.0043446814. | Sign reversal raises the residual to 0.33 on the first patch. Half field gives 0.083. This is author-written floating validation and cannot replace interval bounds. |
| [Multiprecision](precision.log) | Two finest time integrations agree well below 10⁻¹¹ in both coordinates. | Binary radial data are frozen. Time truncation and midpoint restarts make this a convergence test. |
| [Stellar probes and fits](compare.log) | Angular cutoffs 20 and 24 agree within 10⁻⁶ on the recorded test vector. The direct test changes materially when the radial grid is doubled. | There is no continuum error bar for this finite-radius dataset. Repetition of the directly evolved eight-step map is not continuation after the first eight steps. |

The two checks at [172](check-172.log) and [244](check-244.log) bits, their [negative](check-neg-172.log) [endpoint](check-neg-244.log) counterparts and the [two](bridge-172.log) [interpolation](bridge-244.log) checks use identical decimal witnesses. Changing precision is a stability check on enclosures. It is not independent validation of the algorithm. The interval code checks inequalities before printing rounded summaries.

## Adversarial checkpoints

1. **Normalization and stability.** Check the central matrix in (6), especially 8 and 1/4. The ratio of angular momenta tends to four. Verify cancellation of the dipole on each diagonal block and the factor 1/2 from the even–odd product. The full-field error is estimated on the normalized patch average carried by a fiducial trajectory field. It is not an L² approximation of every individual patch population.
2. **Fine angular and action changes.** Try rapidly varying launches with fixed averages. Lemma 4 relies on convergence in angular kernel L¹ up to equal radii, the Osgood modulus and the positive averaging kernel. Transported high harmonics cannot be thrown away by projection. Each velocity must be controlled uniformly for all first-patch actions. The input cutoff N₀ and patch sizes are existential. The output degree 28 is explicit.
3. **Residual unprojected.** Inspect the zero index shift of 14 in the convolution, nonnegative-order storage, both signs of the bracket and the 57×47 exact rule. Inspect the cross-term sign in the affine interpolation identity. Check the squared lower bound with interval arithmetic, distinct from maximal upper bounds.
4. **Inverse obstruction.** Verify that launch terms telescope on the paired orbit and that one can choose the reversed orbit disjointly. In (17) at a turning point the integration by parts must be in the opposite turning variable, keeping the physical integration radius fixed. The countable exhaustion concerns finite-order angular Gevrey inputs. The nonlinear contradiction assumes a common finite action derivative order for all angular norms. It has no conclusion for a right side with hidden compatibility.
5. **Near closure.** Use the actual initial and final chain points. Equation (18) controls changes of the background field on frozen paths and includes the quadratic term. On closed chains the left side vanishes automatically. The estimate for the dual norm does not give a nonzero lower bound on the residual.

## False starts retained in the record

* A pilot variational calculation used inconsistent scaling of the dipole variables. The corrected equations use the same normalization for the initial tangent, propagated velocity and output. The centered directional checks in the two production fits differ from the 14-step variational RK4 by about 1.2×10⁻⁶. The small singular values near 8×10⁻⁷ make the pilot unsuitable for inverse estimates. The nonlinear equations are re-evaluated after every step.
* Comparing angular cutoffs 8 and 12 initially failed for the direct map. That discrepancy is now a required negative control. The finer comparison uses 20 and 24. Paired convergence alone cannot resolve the direct map.
* The first supplementary real-sphere check used a fixed-width integer in the factorial ratio and then reversed the sign in the upper-degree derivative recurrence. It identified the opposite sign as the small residual. The revised calculation checks the dipole derivative against √3 and compares independently with the lower-degree formula. The proof code uses polynomial differentiation throughout.

The [opening pins](../notes/BASELINE.log) and source copies record the preexisting work. The packet is local and awaiting review. The archive manifest covers the source, checks, primary logs, supplementary controls, inputs, notes and manuscript. The receipt and archive digest are separate to avoid a self-referential hash.
