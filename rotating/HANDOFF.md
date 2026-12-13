# Forward III — independent review guide

The direct proof in [the paper](paper/main.pdf) has no dependence on the proposed covariance lemma or the scattering-side papers. The only earlier results needed from outside are classical existence and the generalized Antonov inequality cited in the text.

## Try to break these steps

1. Recompute the phase measure, the two plane averages and the Poisson sign. Check positivity of the top eigenvalue uniformly in the negative weight by using the two disjoint radial annuli. The construction never chooses eigenvectors continuously in that weight.
2. Reproduce the angular momentum integral. Distinguish the signed coefficient from the actual nonnegative phase density. Check the simultaneous inversion symmetry and the finite correction by interior moment tests.
3. Recompute the compact primitive using an eccentric orbit with no choice of a global longitude chart. Check the zero harmonic, the two nonzero harmonics, and differentiability of the extension through the edge of the active actions.
4. Scrutinize Lemma 3 at \(X=\epsilon^{\nu/2}\) and at very large physical times. The tangent Casimir estimate uses only conserved quantities, comparison to the stationary rotating-frame reference and the initial interior correction. Check strong convergence of the normalized fields despite an unbounded physical support over time.
5. Re-derive the two rotation signs in the modulated energy identity independently. In particular, \(F-\{a,V\}=-\omega\{a-V,J\}\) is needed only on the occupied set. Inspect the complementary exterior error and the sign of the primitive correction.
6. Check that the claimed interval follows by continuity with a fixed small positive coefficient of the logarithm. There is no uniform assertion in \(k\) or \(\omega\).

## Hard next issue

At higher orders, products introduce additional orbital harmonics. Before attempting an all-time rotating solution, determine whether the projected forcing has a resonant component on interior actions or on the radial edge. Even a better approximate profile alone leaves the exponential growth factor in the present energy estimate. Extending the time interval will require control of that factor or a different stability argument.

For numerical and build reproduction run `sh verify/reproduce.sh` in a disposable copy. The manifest covers source, PDF, reports, scripts and reference logs. Scratch and LaTeX auxiliary files are excluded.
