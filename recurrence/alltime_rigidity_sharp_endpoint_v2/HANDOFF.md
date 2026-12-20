# Handoff · Release #31 v2

[Paper](paper/main.pdf) · [Line map](DIFF_V1_TO_V2.md) · [Status](STATUS.md) · [Local checks](verify/AUDIT.md)

The supplied independent review of v1 found one local proof gap and five exposition items. The revisions are complete locally. A new independent verdict is pending.

## Read the revised passages first

1. **Lemma 2, pages 2–3.** The normalized period uses one derivative of the inverse map. Check both integrations by parts at [lines 116–147](paper/main.tex#L116-L147). The \(z\) derivative is taken with \(x=y-z\) fixed before the linear change of variables. The resulting signed coordinate has uniformly positive first-coordinate derivative. The radial substitution uses evenness in \(R\). Continue through the compact \(C^2\) fixed-point argument.
2. **Proposition 9, pages 9–10.** The diagonal secular coefficient vanishes by oddness. For the ordered estimate, each generation pairs disjoint input and output children. The short rectangles gain the square root of their length. The resulting logarithm is compatible with a Dini modulus. The input profile here is freely transported.
3. **Theorem 10, pages 11–14.** In [equation (7.3)](paper/main.tex#L497-L501) the width \(b_e-a\) controls the phase weight all the way to the circle. At \(k=3/2\) the vacuum period comparison uses the exact moment \(319/315\). At \(k=2\) the Abel logarithm supplies integrability. For \(k>2\) the majorant \(x^{k-3}\) suffices. Mode equivalence by itself excludes no eigenfrequency.
4. **Theorem 11 and Proposition 12, pages 14–18.** Keep fixed differences separate from energy deformations. At \(k=2,\ \beta=1\), essential oscillation survives the flow in both directions. For deformed energies, the velocity strip estimate justifies the weak Hessian formula. The response estimate uses Release #30's chart and oscillatory bounds. Verify the upper-turn \(L^{p_0}_b\) bound before choosing \(\sigma-\lambda<\theta/12\).
5. **Lemma 13, pages 19–20.** Freeze the delay cutoff before comparing phases. The compact approximations work on the full closed right half-plane. At an imaginary boundary point take the limit of the damped pairing before deducing cancellation. Causality of the inverse gives the finite-interval bound. The advanced equation then removes the free endpoint on a half-line.

## Limits and next review

The fixed \(C^{1,1}\) difference theorem is unconditional at \(k=3/2,2\). A genuinely moving cutoff still requires \(\Lambda=\varnothing\). The separate occupied-mode exclusion at those indices is computer-assisted. No computed exclusion enters this package. The examples in Proposition 15 have static force and a nonstationary distribution.

For the shell problem, the unresolved step below the threshold is control of a differentiated driven correction beyond the freely transported first iterate. The final chirp on page 23 isolates one loss of the method. It supplies no nonlinear counterexample.

## Reproduction and custody

Run `sh verify/reproduce.sh` from this package root. The [manifest](PACKAGE.sha256) covers every other file, including the [unfiled local proposal](milestone.json). Its lane and base revision are inherited historical values. No live lookup, filing or submission occurred. The original numerical diagnostics remain in v1. The v2 replay uses only exact analytic checks and local build tools.
