# Independent Codex review of Supplement X

12 December 2026. This report was compiled by the coordinating assistant from the messages of a separate Codex referee with a fresh context. The referee read the X paper before receiving the handoff's mathematical questions or consulting the prior self-audit. No external model was used. The coordinator ran the shipped reproduction separately in this copy. This is a model review at manuscript level.

Reviewed manifest digest (SHA-256) is `9526742af084a8298f6ae41d99debd6336d7cac53ae76aebdf53bd6817622982` for the original response/verify/SHA256SUMS. The review concerns [the frozen X paper](paper/main.tex) and its [IX reading copy](referee/main.tex). The later XI and forward drafts have no verdict from this review.

## Blind findings

The referee found no fatal gap conditional on the prescribed signal and classical Cauchy theorem. The first read independently recovered the signs at X lines 206–210, 239 and 454–460, the saddle phase difference at 376–406, the split proving independence at 465–481, and the limiting minimum via actual zeros of the parallel projection at 483–500. The main outstanding question at that checkpoint was whether IX supplied the required input.

## Detailed verdicts

| Claim and lines | Result of the referee's check |
| --- | --- |
| Existence and scattering, 176–314 | Pass. Uniform first and second flow derivatives suffice. The kernel estimate applies Cauchy–Schwarz to both occupied sets. Absorption precedes the infinite terminal time limit. The field and density interpolation exponents close the integral bootstrap. Uniform continuity of the outgoing derivative suffices for the final composition. |
| Uniqueness, 316–345 | Pass in the specified class. Both supports pulled backwards under the first flow stay in a negative sublevel by the interaction-coordinate argument. Remove the terminal term at each fixed earlier time before taking a weighted supremum. |
| Second term, 376–462 | Pass. The change to the common earlier coordinate fixes the tested gradient exactly. The backward variational block is \(-uI+O(u^3)\), the smooth spatial factor costs \(O(u)\), and the transported phase density is uniformly close to the earlier free one. The error from reinsertion is \(O(W R^{-4})\). The \(u^2\) moment costs \(O(W R^{-3})\). Integration twice gives \(-G\), hence the signed term \(-4\pi DG\). |
| Independence and minimum, 465–500 | Pass. The spherical boundary term at \(\rho_0=d\) vanishes. The unbounded exterior has zero limiting flux. Bounded scaled norms force the leading cosine to tend to zero. Projection gives the lower limit and continuity supplies attaining sequences. The statement identifies the scaled liminf. It does not identify exact finite-time minima with projected zeros. |
| Logarithmic rates, 348–372 and 502–516 | Pass. The three lifts use the local Newton kernel in \(L^{4/3}\) and the far mass bound. The cost is \(e^{Ct}\). The limiting constant survives since \(\beta>1\). Local Gram positivity suffices for the lower bound in uniform norms. |

## Tests designed by the referee

- A concentrated gradient test in a free-streaming local model had spatial scale \(u^3\), much smaller than the displacement \(u\). Translating its normalized gradient can incur an order-one error. The unintegrated filamented source paired against the test still yielded the predicted coefficient \(-0.3049641944256834\) within relative \(9\times10^{-16}\) in 16-node Gauss quadrature for \(u=2^{-2},2^{-4},\ldots,2^{-10}\). This tests the change of variables in the proof. It uses a local model.
- A 160-decimal Taylor calculation of \(G\) about zero, with coefficients \(2(-1)^n\Gamma((2n+1)/p)/(p(2n)!)\), checked 18 free nodes at \(p=4,6,8\) with 700 terms and a 550-term comparison. The predicted alternating sign and phase survived. For the positive node subsequence numbered 6, 18, 30 the scaled ratios to the limiting constant were respectively 1.002078, 1.000760, 1.000465 at power 4 and 1.052237, 1.019085, 1.011669 at power 8. No certified numerical error bound or nonlinear evolution was claimed.
- The invariant perturbation \(\eta f_0L_3\) with sufficiently small nonzero \(\eta\) is admissible, invisible and stationary. Adding it to half a mixing IX profile preserves a nonzero exact signal while changing the weak limit. This tests the separate weak-mixing hypothesis.

These diagnostics were run in memory by the referee. Its initial sandbox execution reported that priority could not be lowered. The quantitative values above come from runs with the requested niceness verified. The shipped [reproduction log](reproduction.log) concerns the original two tests and both builds, separately reproduced in this copy.

## IX inputs and a minor finding

IX lines 92–119, 194–204, 259–276 and 1178–1372, VII lines 121–161 and 738–755, VIII revision 2 lines 217, 270–284 and 1134–1201 and V lines 1134–1178 supply the geometry, lift, positivity and normalization as imported. In the spatial convention \(r^2dr=(\sqrt{s}/2)ds\), the input has the required density. Each chart has a regular frequency variable. Fourier decay and summability give the weak limit. The referee checked this assembly and the [classical Cauchy statement](https://cvgmt.sns.it/media/doc/paper/2591/vlasov-poisson.pdf#page=2). The referee did not independently reprove the inverse or certify any specific parameters.

One minor issue was identified in the reading copy, IX lines 839–849. At a finite cutoff a previously estimated low coefficient can change. For instance a constant \(a_0\) on \([a_0,1]\) is \(O(x)\) there. It is enough to use the crude bound on the updated residual, followed by \(1\le (u_{\rm cut}/2)^{-L_{\rm next}} x^{L_{\rm next}}\) above half the cut. The multiplier fits the original budget. This is compatible with the frozen original IX. The [corrected copy](../clarified/main.tex) implements this repair without changing a frozen file.
