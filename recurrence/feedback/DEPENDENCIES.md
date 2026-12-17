# Inputs and conventions

This paper uses two external analytic results. Its orbital, force, transport and work estimates are written out in the manuscript.

* [Bohun, Bouchut and Crippa, Theorem 1.1](https://cvgmt.sns.it/media/doc/paper/2591/vlasov-poisson.pdf#page=2) state classical existence and uniqueness for nonnegative compact C¹ initial data, citing Pfaffelmoser. In (1.1)–(1.6) set the background to zero, take the attractive sign and multiply our phase density by 4π. Compactness at each time by itself would not give the uniform bound in Theorem 1.
* [Lemou, Méhats and Raphaël, Proposition 3.6 and (3.29)](https://arxiv.org/pdf/1007.4095#page=20) supply the coercivity at the original star in §§3 and 12. Use phase density 4π times ours. The polytropic energy law is strictly decreasing below a negative cutoff and C¹ for the indicated indices. Simultaneous inversion symmetry gives even potentials, which kill the translation terms. The nonlinear rearrangement step is proved in §3.
* [Sridhar and Touma](https://arxiv.org/abs/1509.02397) give context for averaging near a massive central object. The present setting uses the exterior of a compact distributed star.

## Local provenance

The proof includes its mathematical inputs from both local companion manuscripts. Their hashes below identify the sources used for comparison. The archive builds independently of them.

* *Work along grazing orbits of a compact star* supplies the earlier grazing coordinate, the two-time impulse proof, frequency comparison and stellar invariant argument.
* *A nonlinear signal over a full precession interval* supplies the first response, angular cancellation, force decomposition, averaged profile, current correction and exterior visit estimates. The present changes include the slow transport map and frequency balance, both interior mechanisms, projection and local target test, and a separate family acting at first order.

```
544f2f52dfb5db182c12ea1300bac7f562f9bbdbd7aeae184ad026dbfafd2aa5  ../detuning/paper/main.tex
f2e16e3c87dfcb7e708746c55d2bc89828898c83547cdbfb3a745e3cfb2e9844  ../detuning/paper/main.pdf
557edd88adfe9f82ee9dd2865a3d49137974bb733dad04818467868b7492c075  ../precession/paper/main.tex
1de44eb40e85122226f0839dd5be80d9f2a45ff1ea0a54a4d304949c00256bd6  ../precession/paper/main.pdf
```

Seven diagnostics are retained from the earlier packet and rerun here. The exponent ledger has been replaced. Five more programs check the new change of variables, the two drives, stellar response and direct tide. The diagnostics are separate from the proof. No claim of independent verification or priority is made.
