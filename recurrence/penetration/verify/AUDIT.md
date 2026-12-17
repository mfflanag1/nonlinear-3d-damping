# Author audit · 14 December 2026

The packet contains a conventional proof draft and seven local diagnostics with falsifying controls. Independent mathematical review is pending. The programs do not simulate the full nonlinear Poisson evolution or certify estimates over continuous parameter ranges.

## Proof checks and changes

* The first attempt to pass the occupied frequency argument above cutoff failed at the comparison involving enthalpy. The replacement uses the escape integral for q, a separate comparison for mt at a possible crossing of 7m+3, and minimization of (10) at the positive root with z ≤ 2/5. The signs are strict for penetrating actions. In the exterior Kepler region the second twist is exactly zero. The formula for the loss near grazing requires a fixed positive apocenter buffer.
* In converting from the action to the angle, the defect has power n+5/2 before differentiation and α = n+3/2 afterward. The factor in (11) can be absorbed into the signed root only after the derivative and the separation of turns have been checked.
* A velocity strip at a turning point may have superlinear growth relative to its width. Equation (14) retains the velocity gradient that comes from differentiating along true motion. Initial strip width also depends on phase height. Keeping both effects allows the two different norms of G_h in (19). A triangle bound for each dyadic band separately would introduce a loss depending on σ/δ.
* The long-time average is an average of pairs against positive initial mass. Conditioning in (21) uses a separate exceptional set for each fixed comparison value. The slow part below η times the grazing threshold changes little over a lag, even if it changes over the full enlarged window. This justifies using period repetition for the total reading without assuming any period for the individual channel integrals.
* The earlier proof route for the example took a derivative at zero amplitude for each fixed horizon. It did not justify an explicit amplitude. The final proof works directly with the signed transported correction K. Its velocity derivative source uses the free input with phase derivative bounded by T b^(α−1) = πN/b. With L₀ = N/b, the normalization λ = c₀/(L₀²T²) makes T times the force error from K bounded by a constant times c₀A before multiplication by λ.
* The monopole is static only for the free source. The interior quadrupole cancellation in (24) uses physical time. Since the actual transported core can extend past R, the final bound uses b + I∞ instead of b for the derivative of the potential. Compact support, the rms phase estimate and the near/far split in the Newton integral give I∞ ≤ C_A/(L₀ T^(1/3)). Thus both Nb and N I∞ stay bounded. One first chooses the bootstrap constant, then the fixed small multiplier in λ, then the strip scale.
* The rate obstruction concerns a fixed compact initial class through each finite observation. It does not refute a theorem conditional on confinement for every future time. For k = 2 and b = 1/N the construction has T = πN⁶, δ of order N⁻¹² and a force gap of order N⁻¹⁶. It gives no positive gap after taking a limit of longer trains.

## Computation

| Program | Check and negative control |
|---|---|
| polynomial | Exact differentiation with SymPy gives the period identity, both affine values, constrained polynomial, crossing and circle barriers. Dropping the reciprocal term gives residual −10 in the control. |
| outside | A Lane–Emden integration followed by two-turn quadrature and centered derivatives for 16 penetrating orbits. All have H_E > 0, Δ_j > 0 and negative Jacobian. The largest mixed derivative residual is below 4×10⁻⁶. Replacing the full orbit by a Kepler ellipse fails even at the closest tested angle. |
| edgeangle | Integrates the interior mass deficit from the surface and the eccentricity vector along a Cartesian flight. The moderate-depth angular defect agrees with the full orbit to within 4×10⁻¹¹. At five indices the fitted powers are within 0.001 of k+3. The relative leading-factor error at depth 0.00025 is below 0.0004. A half-power change fails. |
| strips | The model u²−y⁴ gives bare strip volume divided by width increasing from about 10 to 189. With the gradient weight the ratios stay below 8. Nested spatial profiles through 120 scales keep the squared cross-term bound below 3 while the single-band triangle estimate reaches 120. |
| screen | Cartesian orbits versus angular integration at two energies and two indices. The inner kernel at grazing is below 4×10⁻¹³, while replacing the time clock by angular weight gives a discrepancy above 0.03. The apocenter test remains visible. |
| train | Integrates orientations and eccentric anomaly to recover a nonzero quadrupole reading. The sine coefficient is below 3×10⁻¹⁷. Direct band averages in the grazing coordinate at up to 64 cycles retain the chosen lag difference. A band of fixed relative width loses it. This is a free orbit diagnostic. |
| regimes | Rational powers for the admissible time window, bootstrap, gap and count. Enlarging the chosen nonlinear amplitude by a factor b^(−1/10) fails this particular work bound. |

## Failed trials and limits

The first trial at scaled energy −0.82 and proposed pericenter 0.34 did not cross the surface for all indices. The program rejected the bracket. The pericenter was moved to 0.12 so that every chosen orbit crosses. The first independent edge normalization omitted division by n+1 in the missing mass coefficient, producing a ratio 0.280814 at k = 1.06. Integrating the power fixes this factor. The angular exponent and orbit calculation were unchanged. The first screening sweep used depth 0.025 at which one signal was near the numerical floor. The final positive depths are 0.16, 0.08 and 0.05 and the smallest is required to give a signal more than 100 times the grazing residual. These controls have no role as hypotheses.

## Reproduction

Run `sh verify/reproduce.sh` from the packet directory. The runner checks source digests before and after, replays seven programs sequentially under thread limits, compares raw logs, then runs a three-pass pdfLaTeX build with warning and box checks and compares the extracted text to the shipped PDF. The extracted archive README gives the interpreter substitution for another machine. The local milestone is kept outside the archive.
