# Second pass — targeted falsification

Read this after saving FIRST_PASS.md. Test your original objections first. The following are high-risk areas, not an exhaustive list. Cite files relative to the frozen snapshot. Keep a ledger showing how error sizes change at each step.

## 1. Audit the quantitative argument from both ends

In quantitative/paper/main.tex, lines 83–184 and 1170–1344, identify the weakest observation inequality that suffices to sum the frequency charts. Then work forward from its negation. Track the distinction between polynomial factors, exp(polynomial) factors and errors smaller than exp(−σ^A) for every fixed A. In particular check the order of choosing the sequence, the star, polynomial orders, constants and lower cutoffs. A constant allowed to depend on a fixed exponent cannot silently depend on the growing order or the depth. Try to force a repeated loss of a fixed power, a dependence on the reciprocal lower cutoff or an exponential of an exponential.

* **IX §2, lines 185–256.** Re-derive the reflection identity with signs, pole cancellation, lower witness, disk bounds, zero count, exceptional lengths and summability. Look for parameters where a cleared factor or pole invalidates the measure argument. Check whether one full-measure set works for all needed orders. Distinguish roots of an auxiliary comparison from actual counterexamples to the conclusion.
* **IX §3, lines 257–379.** Start from a bounded dual test and justify passage to Lipschitz control. Derive the differentiated Abel error near a one-sided endpoint, including how the middle forcing depends on frequency. Write out a complete repeated path substitution and its radius and error recursion. Check whether every measured interval used is actually available to the dual system, including after reflection. Try to construct a nearly null test concentrated in a chart gap or at an endpoint.
* **IX §4, lines 380–551.** Follow a nontrivial winding from the real overlap. Verify that the time, period, implicit inner turn and second Abel kernel live on consistent sheets for every nested initial segment. Recheck the estimates for divided differences and differentiation at fixed rescaled path coordinate when endpoint moduli become tiny on different sheets. Try to produce a missing boundary term or a factor depending on winding number. Check holomorphy and the uniform bound on the entire logarithmic sector. Verify that three observations of one common test remain small and that subtracting the discrepancy at the cut is justified. Reconstruct the propagation from a real interval to deep complex disks with quantitative harmonic-measure constants.
* **IX §5, lines 552–895.** This is a central stress test. Write one complete finite induction with all norms, errors, parameter derivatives and derivative counts. Distinguish a convergent series for the star from a finite expansion of an unknown test. Check the lower versus upper time limits, possible logarithms, small denominators, artificial extensions near the lower cutoff and separated tails. Derive bounds after substitution of D(u), division and the second Abel derivative. Verify the diagonal depth H₀ can be chosen once for the growing orders. Work out the Vandermonde inverse and the amplification when the common sampling weight is undone. Seek a residual which passes every stated bound but leaves a non-negligible Taylor coefficient.
* **IX §§6–7, lines 896–1169.** Reconstruct the finite coefficient system with explicit index boundaries. Attack normalization consistency across different truncations, contributions from indices outside the rectangle, the parity step, the two distinct pivots and the three-slope quadratic. Check the propagation of errors into the free-parameter Taylor series of J(D,0). Trace the continuation of a moving lower turn past points where analytic representatives agree only on real overlaps. Re-derive the collapsing-chord integral inequality with its moving lower limit, integrability near the cut and order of choosing the two depth scales. Check the final uniform complex detours on signed arcs and both leading residue orders. Try a flat remainder and a test localized below the measurement cutoff.
* **IX §8, lines 1170–1344.** Rebuild the dual inequality on the stated Banach spaces. Account for all localizations and derivative losses, L¹ versus essential supremum, the norm cost of narrow bumps, one-sided support, compactness and exact surjectivity. Check the formula for the moving finite correction using the correct operator order. Challenge every use of strong continuity where operator-norm control could be necessary. Prove or refute the frequency neighborhood lower bound and the total shell cost including partition derivatives, action Jacobians and positivity. Verify that V and VIII actually provide the estimates imported here.

## 2. Treat nonlinear transfer as an independent theorem

IX §9, lines 1345–1613. First assume the proposed lift estimate. Rebuild the profile using VII’s compatibility condition at zero, real harmonic normalization, all time frequencies and the full phase-space C¹ norm. Check the order of choosing degree and p. An admissible p for the continuum theorem requires a proved cost estimate. A test value of p in scalar quadrature gives no such cutoff.

Next assume only the claimed visible free signal. Independently compute the saddle locations, leading phase, power of t, constant and contribution from all contour portions. Check sign, time and stellar unit normalizations. Re-derive the exact future Duhamel relation for the attractive system. Test the velocity integration by parts, the small-delay factor, support and phase-volume assumptions, and the uniform weighted contraction as the terminal time tends to infinity. Check the positive envelope at zeros of the oscillating signal.

Verify every bootstrap at its initial time, all uniform constants and the order in which bounds are improved. Reconstruct the field interpolation, energy control, C¹ interaction maps, compactness and limits of derivatives, backward extension, weak return and invariant projection. Verify the external Cauchy result's sign and regularity hypotheses if accessible. Track exactly what still uses Main Theorem 1 or Main Lemma 5. Establish or refute the matching nonlinear energy-norm limsup separately from the upper bound. Check the claim about proper rotations independently. Do not extrapolate to an open ball of forward data.

## 3. Revisit the qualitative foundation

Use tail_v2/paper/main.tex. Audit the new arguments on their own merits and compare them with tail/paper/main.tex and the prior report. Grade each item.

* O1, lines 175–389. Check the fixed physical interval, finite family of paths, strict margins, analytic kernels, strip smoothing and actual finite residual correction. Check all necessary hypotheses of V §§2–4 and the fixed tube in VI Proposition 3. Verify that the choices of central disk, surface distance, window width, signed arcs and final inner endpoint have no circular dependence.
* O2, lines 223–307 and 390–509. Establish or refute a common bounded complex continuation for all three levels, including the split forcing and its Abel derivative, uniqueness, complex endpoint estimates and the frequency dependence of the claimed bound. Distinguish exact identities from approximate ones.
* O3, lines 1068–1141. Verify transversality in independent turns on both signed physical arcs and the continuation to zero. Check VI Lemma 6 and the actual presence of both labels.
* O4, lines 1287–1504. Recheck parameter persistence, VII’s degree cutoff and the rank defect at zero, the compact exhaustion and diagonal Hausdorff-dimension argument. Determine precisely which uniformity is required by Corollary 10, formerly Corollary 8.
* O5, lines 641–845. Check differentiated uniform remainders and regular coefficient functions before restricting to a level.
* Lines 1505–1637 and the companion Main Lemma 5. Check the exponent arithmetic and the assumptions behind the estimates. Separate any issue here from the new direct argument in IX.

Independently verify VII’s compact-band synthesis and zero moment, V’s chart realization and the necessary part of the analytic endpoint construction. Do not treat the previous review as a certification of imported results. Check the other steps of VIII where any changed geometry or quantifier could affect them.

## 4. Replication and new experiments

Run these on the writable disposable copy, from its root, after checking the scripts for paths leaving that copy.

```sh
sh tail_v2/verify/reproduce.sh
sh quantitative/verify/reproduce.sh
```

Expect 7 and 5 diagnostic logs, 20 and 19 PDF pages respectively, clean final LaTeX passes and matching extracted PDF text. Record actual results, versions, controls and discrepancies. Keep the supplied logs intact.

Design at least two independent falsification tests, one addressing the quantitative proof and one addressing the field calculation or lift. Prefer tests that could detect an error missed by the supplied scripts. Examples include a genuinely perturbed continued Volterra kernel on winding paths, a high-order synthetic residual with deliberately injected derivative loss, testing the moving correction in a different discretization, or a direct high-precision Fourier integral independent of the shifted-contour calculation. Include negative controls and precision or resolution sweeps. Distinguish small nonzero observations from zero. Do not diagnose nullity from machine-precision singular values. A failed tool or inconclusive experiment should be recorded and must not terminate the remaining mathematical review.

Return to AUDIT_PROMPT.md for the required report and closing checks.
