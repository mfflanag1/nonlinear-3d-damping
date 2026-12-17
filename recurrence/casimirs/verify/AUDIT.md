# Author audit of the constrained construction

14 December 2026. The separate external report about the central force concerns other work. Independent proof review here is pending.

## Source comparisons

* [Sánchez and Soler](https://ems.press/content/serial-article-files/16592?nt=1) use the same gravitational energy in (1.6). Their (1.10) fixes the mass and L^(1+1/μ) norm separately, with μ = k here. Theorem 2.1 covers compactness modulo translations. Theorems 3.1 and 4.1 reduce and identify density minimizers. Strict convexity at the minimizing density fixes the velocity profile. Section 2 checks which two scaling factors select the given star.
* [Lemou, Méhats and Raphaël](https://arxiv.org/pdf/1007.4095#page=20) use a phase density larger by 4π. The hypotheses are in Theorem 1.2, the energy projection is (3.8), and Proposition 3.6 gives the full translation kernel. In Lemma 2 the linearized total mass vanishes, so subtracting the boundary constant and extending by zero is legitimate. Radial potentials remove all three translation derivatives.

I checked the statements and normalizations. I did not reprove the external theorems. The exact periodic examples also require the local harmonic inverse, exterior extension, reserve, and frame calculation in the accompanying periodic paper.

## Analytic checks

The first derivative of the phase-volume inverse carries a minus sign. It produces a shell projection, so the field response drops out of the linear energy and moment rows. The residual for mass involves the slope at D/2. The value there was imposed using the relative potential constant. The bridge vanishes on high levels and starts while the primary fills the deleted velocities. A final amplitude dilation would destroy the matched distribution.

For Theorem 4, the capping argument uses an arbitrary c below the absolute value of the negative cutoff energy, held fixed until the last limit. The cap is necessary since subtraction at infinity may give infinite occupied volume there. The integral of the truncated quadratic gives a uniform tail bound on the decreasing functions. The shifted energy row on the constructive side uses the primitive cancellation to gain a full order beyond a phase L¹ estimate. Powers greater than one do not see an order-one scaled contribution from the very dilute exterior. At p = 1 + 1/k the rank argument fails as required by rigidity.

## Computation

All numerical comparisons use finite meshes in stellar depth units. The [solver](primary.py) starts with a fresh integration of the Lane–Emden equation. It implements the quantile inverse by quadrature in potential and reconstructs Newton energy by cumulative radial mass. The normalizations allow stellar mass different from one.

| Program | What was tested | Control or limitation |
|---|---|---|
| [quantile](quantile.py) | Perturb the potential and compare the inverse with direct radial superlevel volumes. Check its derivative against coarea on four stars. | Holding the law fixed loses at least 0.002 in relative volume. Largest inverse error 3.6 × 10⁻⁹. |
| [response](response.py) | Re-solve the nonlinear radial equation on either side of three law variations. Compare mass, Newton energy and two power derivatives with direct unperturbed quadrature. | Replacing the square row by the distinguished power collapses the smallest singular value. No uniform conditioning in k is claimed. |
| [match](match.py) | Solve for stellar mass, energy and the square integral in the presence of a surrogate remote shell on two stars. At the smallest tested mass fractions the excess ratios were 1.000288 and 1.000047. | One linear step misses the tolerance. At the first three scales the k = 1.5 ratio still differed by 0.00465, beyond the original 0.003 target. Two finer scales were added without relaxing that target. This test uses a model shell and no nonlinear time integration. |
| [sharp](sharp.py) | Minimize on the entire monotone step-function cone for the additional square moment. On refinement from 38 to 152 cells the errors decreased by factors near 16. | Unconstrained least squares goes negative near the endpoint. The comparison covers a single extra power. |
| [cost](cost.py) | Integrate the stellar volume derivative in radius, select a low fill by its exact mass and compute the linear energy release for a shrinking edge. | Concentrating the whole mass at the upper binding energy violates the height cap and misses the predicted coefficient by a large factor. |

The logs beside each program are pinned byte for byte. Reproduction checks the manuscript against its extracted text after three TeX passes. Diagnostics test the formulas separately. They do not constitute a numerical existence or sharpness proof.
