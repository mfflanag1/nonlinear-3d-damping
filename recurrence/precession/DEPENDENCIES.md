# Inputs and conventions

This paper uses two external analytic results. Its orbital, force, transport and work estimates are written out in the manuscript.

* [Bohun, Bouchut and Crippa, Theorem 1.1](https://cvgmt.sns.it/media/doc/paper/2591/vlasov-poisson.pdf#page=2) state classical existence and uniqueness for nonnegative compact C¹ initial data, citing Pfaffelmoser. In (1.1)–(1.6) set the background to zero, take the attractive sign and multiply our phase density by 4π. Compactness at each time by itself would not give the uniform bound in Theorem 1.
* [Lemou, Méhats and Raphaël, Proposition 3.6 and (3.29)](https://arxiv.org/pdf/1007.4095#page=20) supply the coercivity at the original star in §3. Use phase density 4π times ours. The polytropic energy law is strictly decreasing below a negative cutoff and C¹ for the indicated indices. Simultaneous inversion symmetry gives even potentials, which kill the translation terms. The nonlinear rearrangement step is proved in §3.
* [Sridhar and Touma](https://arxiv.org/abs/1509.02397) give context for averaging near a massive central object. The present setting uses the exterior of a compact distributed star.

## Local provenance

The companion *Work along grazing orbits of a compact star* developed the signed grazing coordinate, true-path impulse comparison, frequency estimate and initially stationary preparation. The present proof adapts its geometry and coercivity argument, and changes the velocities, work and current estimates for the longer observation. The companion is referenced for context and comparison. The package runs without it.

```
544f2f52dfb5db182c12ea1300bac7f562f9bbdbd7aeae184ad026dbfafd2aa5  ../detuning/paper/main.tex
f2e16e3c87dfcb7e708746c55d2bc89828898c83547cdbfb3a745e3cfb2e9844  ../detuning/paper/main.pdf
```

The checks dynorbit, framework and freqcut are retained from the companion. The angular ensemble test extends its one-band radial calculation to a changing quadrupole over the entire interval. No diagnostic is a numerical assumption of the theorem. No assertion of priority or of independent verification is made.
