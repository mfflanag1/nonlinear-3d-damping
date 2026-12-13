# Forward VI · Review and continuation

Read [the source](paper/main.tex) independently of earlier unpublished claims. Run `sh verify/reproduce.sh` from this directory. Scratch builds remain under work. The main proof does not use the numerical tests.

## Where to press hardest

1. Check the nested replacement of the potential. The bump enforcing the field energy is disjoint from every inner change. Its coefficient is chosen once before forming the partial sums. The virial normalization is for kinetic energy with factor one half.
2. Verify both branches of the inverse. A single power in energy generally spoils the density near the second endpoint. The cancellation uses two powers. Check the differentiation at zero and the smooth vanishing before extending by zero. The recovered coefficients can have large constants and need only be small at sufficiently small scales.
3. Audit Lemma 4 as a bound on increments in physical phase coordinates. Inspect separately the change of energy law, the composition with squared angular momentum and the volume bound on the low angular momentum tube. Constants must be independent of the number of scales.
4. Differentiate the transported seeds. A wrong sign in the sine term, dropping one mixed derivative, or replacing the radial second-moment test with the total kinetic energy would invalidate the detection argument. The free-boundary and positivity sets must remain unchanged throughout each individual oscillation.
5. Inspect the order of limits in Lemma 6 and the subsequent trace proof. The velocity cutoff is fixed before summing frequency blocks. The raw formulation at low index needs the velocity slab bound, including at the critical velocity near zero.
6. Separate Theorem 3 from an assertion about a single smooth initial slice. Even an arbitrarily smooth interior perturbation can create an immediate cutoff mismatch. The statement only constrains perturbations regular in the indicated time-integrated sense.
7. For Theorem 7 verify the use of transported indicators including in the change of individual weights. Control of a difference of two phase regions at one time alone would not justify the conclusion. Check the all-space virial identity for a signed source and the exterior contribution.

## Next mathematical target

Work with moving material regions. The indicator solves its own transport equation with the same force. The unit-window estimate uses no convergence of the values of the distribution inside. A possible next objective is to prove weak convergence of that indicator from initial data, or to construct a persistent oscillation in a tested indicator moment together with a force oscillation. An oscillating indicator alone would not disprove all force convergence. A fixed support closure throughout time cannot produce such a force example.
