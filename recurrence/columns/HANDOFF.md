# Review and reentry

[Paper](paper/main.pdf) · [LaTeX](paper/main.tex) · [Claim boundaries](STATUS.md) · [Inputs](DEPENDENCIES.md) · [Author checks](verify/AUDIT.md) · [Previous paper](inputs/slow_band/main.pdf)

## Recommended adversarial review

Try to break the claims below separately. An error in the positive endpoint theorem would not by itself invalidate the counterexample.

1. **Theorem 1 and Corollary 7, pp. 1–11.** The negated hypothesis is (U), equation (32) in the earlier paper. Check that one input and one injection suffice, with all provisional bounds satisfied. The launch uses a complementary pair of unequal-amplitude polynomials. Verify the pointwise polynomial bound independently of the number of terms. Only the endpoint approximation in Lemma 2 may pay a parameter-dependent derivative constant. Recheck the sign of the launch, the field normalization, and the lower bound for the two angular coefficients in Lemma 4.
2. **Main risk in the lower bound, pp. 5–10.** At fixed train length extract the translated weak limit from actual solutions. Check the incoming pairing against the translated polynomial, then density for a single fixed adjoint vector. No bound on an incoming inverse at low frequencies is assumed. Recompute the translation sign in the high-frequency comparison. The unshifted whole-line force need not be square integrable. Check the order of frequency localization, selection of the annulus, removal of free transport, and integration by parts using the material height. The bounded derivative remainder in Lemma 6 needs oscillatory cancellation in velocity even though the true force can have modes.
3. **Proposition 8 and Corollary 9, pp. 11–12.** Check the exact signed endpoint identity with the moving energy weight and the global speed bound for unoccupied probes. For the restart, compare inverse derivative matrices at a common launch point. Comparing the gradients at two displaced arguments of the long phase would be unsafe. The shift can be as large as twice the logarithm of the logarithm of the large time.
4. **Theorem 10 and Corollary 12, pp. 12–17.** Read independently of the echo argument. Compare the frozen weights in phase \(L^1\) at an arbitrary restart. Keep the exterior convex penalty and the factor \(1+x^{k-2}\) where \(x\) is stellar energy depth. Test the velocity derivative at a circular orbit, the cutoff on escaping labels, and the bounded density for the frequency map at the radial vacuum corner. The latter needs an additional logarithmic angular factor for the full input supremum. Check that the Hilbert-valued primitive gives a bound with this supremum **inside** the time integral.
5. **Lemma 11, pp. 13–14.** Check both differential inequalities from the central limit, the finite part of the radial action derivative and the sign of its Abel integral. The divergent term is independent of energy. The derivative is taken only after integrating between energies. The proof makes no claim about positive angular momenta far from the edge.
6. **Appendices A and B, pp. 18–20.** Verify the contradiction using the conserved convex integral minus the field contribution, including possible escaping particles. Check the loss of a fractional derivative at a moving outer turn and the sum over angular harmonics. These supply the background without an external certificate.

## Quantifiers to preserve

* The star, terminal annulus, input for the counterexample and both temporal multipliers are chosen before the length of the train. For each length the launch is a different datum. The large delay tends to infinity first, and the length only afterwards. Uniformity in the index or a computable onset time is not claimed.
* The failure is compatible with arbitrarily small physical signals. In the example the actual force difference costs \(O(\varepsilon)\) in spatial energy norm. The current and its signed history integrated in output time cost \(O(\varepsilon T)\to0\).
* At fixed nonzero launch size the root mean square estimate still permits a nonzero residual. The proof neither controls the support for all future time nor constructs a nondecaying macroscopic force.

## Next experiment

Use the cancellation in equation (33) of this paper at several delays on the **same** solution. A specific test is to estimate the discrepancy of the signed long history from its unit-time average, dyadic block by dyadic block, without replacing the history by a supremum over columns. Test explicitly the term transported from the earlier endpoint. Treat the launch signal of equation (31) in the previous paper separately. Any claimed positive conclusion needs a summable estimate for the field in a norm controlling work on trajectories, including passages near the center and the moving free surface.

For the negative route keep the original requirement of an absolute force separation at two infinite sequences of times for a single permanently confined solution per tolerance. Neither a sequence of test fields nor the different-data examples in this packet can substitute for that witness. The short-time confinement estimate obtained by velocity averaging alone in an exploratory calculation did not improve the earlier orbital-time horizon and is not included here.

## Reproduce

Run the following from a disposable copy of the directory containing the paper.

    sh verify/reproduce.sh

The runner checks pins, ten diagnostics, warnings and extracted text. The attached earlier paper is pinned as context and is not rebuilt. No change to other manuscripts, audit reports or the project registry is needed.
