# A proposed quantitative inverse and superexponential nonlinear return

12 December 2026 · Supplement IX · Manuscript proof awaiting independent review

[Paper](paper/main.pdf) · [Source](paper/main.tex) · [Audit](verify/AUDIT.md) · [Referee guide](HANDOFF.md)

The independent audit of the original Supplement VIII predates the [revision](../tail_v2/paper/main.pdf) and this paper. It gives no verdict on the quantitative argument.

## Proposed theorem

For Lebesgue almost every \(1<k<7/2\), for the no-point-mass isotropic Lane–Emden star, and in every sufficiently large fixed even outgoing rotation degree, the manuscript constructs compact nonnegative classical data with weak return to the star and

\[
 \|\nabla U_f(t)-\nabla U_0\|_{C^1}\le C\exp(-ct^\beta),\qquad
                 \beta=p/(p-1)>1
\]

for each sufficiently large even integer \(p\), with the data chosen for that \(p\). The outgoing density is visible. The harmonic can have trivial proper rotation stabilizer. Angular degree is specified on the outgoing profile. The nonlinear evolution can mix degrees.

In the normalized variables put \(R=(t/p)^{1/(p-1)}\), \(\theta=\pi/(2(p-1))\) and \(W(t)=R^{3-p/2}\exp(-(p-1)\sin\theta\,R^p)\). Section 9 gives a nonzero finite limsup of the spatial \(L^2\) force perturbation divided by \(W\), with a leading oscillatory term. This excludes eventual equality with the equilibrium force.

## Two separate results to review

1. The quantitative claim is that a regular lift of a central bump costs at most \(\exp(C(1+|\sigma|)^C)\) per unit frequency window. Its proof needs quantitative small divisors, approximate analytic continuation on a sector of the logarithm of distance to the surface, extraction of growing finite coefficient lists, and a functional-analytic construction of moving lifts. Sections 3–7 are the highest-risk part.
2. Given that lift, the free frequency profile can be multiplied by \(\exp(-\sigma^p)\) for sufficiently large even \(p\). A direct terminal-value construction compares the true field with the free one in the exact oscillation envelope. This part bypasses Main Lemma 5, using compact support, classical Cauchy theory and an integrable future bound.

## Limits and place in the program

This would strengthen Rung 6B for selected solutions. The forward problem for an appropriate open class of Cauchy data on Rung 7 remains open. Existence of specially constructed signals is consistent with slow damping obstructions for other perturbations. Conservation laws must be considered when formulating a forward problem with a specified limit.

The exponent, degree and stellar-index restrictions are ineffective. In particular \(k=3/2\) is outside the argument, and the sample powers 4, 6 and 8 test the transform only. No first-in-the-literature claim or numerical certificate is offered. The earlier divergent-integral result by itself did not imply the new rate.
