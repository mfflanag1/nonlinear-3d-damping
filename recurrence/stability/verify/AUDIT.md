# Author checks

14 December 2026 · No independent review of this proof to date.

## Analytic inputs

The compact response kernel and its normalization use [Lemou–Méhats–Raphaël, Proposition 3.6](https://arxiv.org/pdf/1007.4095#page=20). The argument for fixed-time backward evolution uses the attractive classical result stated in [Bohun–Bouchut–Crippa, Theorem 1.1](https://cvgmt.sns.it/media/doc/paper/2591/vlasov-poisson.pdf#page=2). For compactness modulo translation the proof uses [Sánchez–Soler, Theorem 2.1](https://ems.press/content/serial-article-files/16592?nt=1#page=5) as in the adjacent Casimir paper. The external source statements and conventions were compared directly. Their proofs were not independently re-established.

The amplified potential in the proof need not be a gravitational potential of positive density. The expansion is therefore given directly by differentiating fixed sublevel integrals. The error is small relative to the squared field error by local compact support of the weights, their uniform boundedness and integration against a finite measure. Dividing the resulting bound by the squared field error near zero is unnecessary. The static estimate is uniform in time by conservation alone.

## Numerical tests

* [variation](variation.py) constructs phase distributions sorted in perturbed radial potentials on three stars. It evaluates the actual Newton energy and recovered enclosed masses after sorting. It separately computes the response from conditional coarea quadrature. The largest tested relative discrepancy for the second energy variation was 5.5 × 10⁻⁶ and for the squared force derivative 4.4 × 10⁻⁷. Omitting the potential feedback term gives errors of about 23–24%. The smooth test direction here decays exponentially. The proof uses compact tests for its density argument.
* [spectral](spectral.py) uses the angular Newton kernel on four Lane–Emden profiles. The degree-one top vector aligns with translation. Its eigenvalue differs from one by at most 0.00047 at the fine resolution. The next dipole and the leading quadrupole have positive margin. Removing the angular normalization spuriously changes the sign of the quadrupole Hessian. No full spectrum, radial-sector maximum or uniform numerical value of κ is inferred.

The two scripts share the primary solver from the Casimir package. They do not integrate trajectories through a delayed observation or certify a uniform nonlinear estimate. Reproduction checks the input pins, log bytes, warning-free final TeX log and extracted PDF text.
