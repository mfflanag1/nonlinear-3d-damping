# Handoff and referee guide

Start at [the scope table](STATUS.md) and [the remaining decision](notes/DECISION.md). Use the [source](paper/main.tex) or [PDF](paper/main.pdf). This is an author draft. No independent audit has been performed. The most useful audit would try to disprove Theorems 13 and 15 separately from the one-sided rigidity theorem.

## Short route to the force assertion

1. Read the conventions on pages 1–3. The field norm uses \(r^2\,dr\) and the flat phase norm includes the angular constants. Test the field adjoint against a decaying primitive.
2. In Section 3 use only the stellar instance of the dilation and commutator of Lemma 3. In Sections 4–5 check the free estimates, compact velocity averaging and the uniform density average for the free group. Theorem 15 does not use the terminal argument, weighted vacuum estimate, or exclusion of oscillatory modes.
3. In Section 10 audit the differentiation of the area inverse through the interpolation of potentials and its derivative at the reference in field operator norm. Check the lower-turn majorant and how the circular points are discarded. For Section 11 use the orbit minimum comparator instead of monotonicity of the angular mean.
4. Check (48)–(52) and their uses in Section 12. In particular the cost of a missing interior volume bounds the mass outside. The fixed bracket contains both the derivative of the perturbing acceleration and a multiple of the acceleration itself. Only the terms linear in the perturbation need a cutoff of the stellar power at the vacuum edge.
5. For Theorem 15 redo the normalized compactness contradiction with the extra integrated squared force derivative on the right. A time-independent limiting field suffices, since the zero-frequency inverse bounds it using the free group. In the finite-difference argument test both interval ends and keep the factor of interval length when passing to the variance. Finally check the parity of the translation derivative and the use of an arbitrary template, which need not be radial.

## Additional checks for the stronger phase conclusion

Under S, audit the incoming argument for the linear current in Section 11. First subtract a stationary solution with the correct mean. The forced field on the whole time axis uses a free incoming vector and a retarded multiplier. Differentiation is in frequency after establishing the whole-line identity. No derivative falls on a time cutoff. Average the grid origin in the nonlinear argument to recover one power of the tolerance. Verify the range \(4\gamma/5\le\alpha\le\gamma\) at both endpoints. The launch construction for the amplification statement is separate from the moving-boundary shear.

## One-sided rigidity

* Lemma 3 and Proposition 4 need the time dependence of the two turns and the velocity Hardy bound near the phase origin. The central density slope is an explicit assumption.
* Lemmas 5–9 control boundary values and density observations in a weighted space. Check the compactness at small velocities, dual test density for the zero mean, and the order of limits in the sliding-window proof.
* Sections 6–8 use the power \(3/4\) at the endpoint of the virial estimate. Check the product estimate in Proposition 10, especially near grazing velocities and small radii, then audit the mean term in the advanced equation. A terminal value is obtained first from the solution, with no assumption of a final state.
* For \(k=3/2\) the Hessian of the reference law itself fails the first theorem's bound. In Section 9 verify the two transported powers separately, including the negative weight in reconstructing the physical observation. In Section 13 decide whether the previous linear certificates cover the closed vacuum edge including the circular limit.

## Reproduce

Run `sh verify/reproduce.sh` from this directory on the reference machine. For another compatible machine on a fresh extraction use bash or zsh and Python 3 on the path.

    set -o pipefail
    sed 's|^py=.*|py=python3|' verify/reproduce.sh | sh

The runner verifies the manifest chain twice, compares ten diagnostic logs byte for byte and checks the three-pass PDF build and extracted text. Its scratch output is under the sibling work directory. Earlier manuscripts are hashed and included for the proof reader. Their separate tests are not run here.
