# Forward VI · Author audit

Author checks only. No external referee assessment or formal verification is represented. Six reproducible diagnostics with controls are included. None supplies a premise of a theorem.

## Mathematical checkpoints

* The core patch changes the central curvature of the density by order one, while changing the potential by \(O(r^4)\) on a ball of radius \(r\). Smallness in spatial \(C^2\) of the density would contradict the construction. The kinetic \(C^1\) norm permits the change.
* The density correction uses crossing orbits inside a fixed interior energy cutoff. Such an orbit spends part of its time near the outer branch of \(2r^2(E_c-U)\). The two velocity integrals there cancel. The law is allowed to change in phase space away from the core. There is no claim of a perturbation with spatially compact support solely inside that core at every velocity.
* In a harmonic field the mixed curl commutes with transport. Integrating one such derivative over velocities kills the density. Two derivatives have a nonzero local scalar second moment, with zero spatial integral. The odd current vanishes at time zero. The pressure pairing cannot be removed by choosing axes. A simultaneous rotation of spatial and velocity axes is the frame convention.
* The sharp weighted criterion is an equivalence for the existence of arbitrarily small nonmixing examples in the stated static class and norm. Each list of scales is finite. No infinite sum of shrinking harmonic regions is needed. The endpoint with divergent inverse-square sum is on the oscillatory side.
* In the upper proof the short orbit traces have a four-dimensional gain in the squared kernel. Using only fixed-time velocity integration loses one of these dimensions. Strict period monotonicity is used only after proving the required density regularity. The conclusion is for the rotational projection.
* For the time-tested fixed-boundary theorem, the singular positive power of velocity energy is in neither the critical integer nor the critical fractional Sobolev space. The coefficient need not be differentiated in space for this argument.
* For the moving-region estimate, smoothing the field at length \(h\) and time testing over \(h\) costs \(d_1/h\) or \(d_w/h^2\). Self-consistent mass bounds give the spatial derivative and time derivative of the force in \(L^2\). Transport of the weights gives an \(O(h)\) error in the weighted norm. The signed field virial identity takes one more square root for the whole-space bound. No lower bound on the density at the surface is assumed.

## Diagnostics

| Script | Independent quantity checked | Limit of the check |
| --- | --- | --- |
| [branches.py](branches.py) | Cartesian speed and pitch quadrature of the inverted powers for four numerical stars. Relative inner errors below \(5\,10^{-15}\), outer cancellation below \(1.2\,10^{-14}\). A wrong factorial changes the result by about 89%. | Local polynomial approximation on the harmonic branch and its outer partner. Does not validate all high derivatives of a transition. |
| [energy.py](energy.py) | Gradient energy root versus mass and potential-density integrals on new quadrature nodes. Eight nested patches, corrected interaction errors below \(1.2\,10^{-10}\) relative to the uncompensated change. | Finite central series and finite smoothness cutoffs. |
| [moments.py](moments.py) | Differentiate initial seeds algebraically, then pull them back along Cartesian trajectories before numerical velocity integration. Peak density error below \(1.4\,10^{-14}\), nonzero current and stress. The broken commutator produces density above 0.24. | Polynomial test seed with a finite smooth edge in oscillator units. |
| [trace.py](trace.py) | Gaussian pair determinant, time-averaged versus frozen scaling and finite nested costs. | Harmonic model only. Finite weight sums cannot certify an infinite-series threshold. |
| [edge.py](edge.py) | Fourier band energy at the limiting regularity of the time-tested source on a velocity line, versus an additional half power. | Finite bands only. |
| [virial.py](virial.py) | Direct spatial energy of the field difference of two displaced balls versus the signed moment and the exact interaction. Keeping only the source balls retains 21 to 29 percent. | Checks the field identity, not convergence of an evolving boundary. |

Run `sh verify/reproduce.sh` from core. It verifies the manifest, reruns the scripts with a single BLAS thread and byte-compares logs. It rebuilds the manuscript three times in a fresh scratch directory, checks for warnings and compares extracted text with the shipped PDF. Local TeX and numerical library versions may affect exact output on a different machine.
