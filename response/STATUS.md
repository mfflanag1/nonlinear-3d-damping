# The field at the zeros of the free signal

12 December 2026 · Supplement X · New manuscript proof, pending independent review

[New paper](paper/main.pdf) · [Source](paper/main.tex) · [Clarified IX](referee/main.pdf) · [Diff against frozen IX](referee/clarifications.diff) · [Self-audit](verify/AUDIT.md) · [Review guide](HANDOFF.md)

## What the external review covered

The [second independent model review](../independent_audit_quantitative_20261212/REVIEW.md) assessed the pinned VIII revision 2 and IX. It reports no fatal error or substantial remaining gap in the claims checked. It accepted O1–O5 and the proposed quantitative cost bound at manuscript standard. It describes specific limits to its review of upstream work. This is evidence from model review. Human specialist review and priority assessment remain outstanding.

The review predates every file in this directory. The frozen IX and all previous releases remain in place. The [reading copy](referee/main.tex) addresses the exposition comments without changing the claims of IX. The cited [Bohun, Bouchut and Crippa manuscript, Theorem 1.1](https://cvgmt.sns.it/media/doc/paper/2591/vlasov-poisson.pdf#page=2) was checked against its equations on page 1.

## What X adds

Write \(F=\nabla U_f-\nabla U_0\). The IX profile has a prescribed free field \(B h(t)\) with \(h=-G''\) and \(G\) the Fourier transform of \(\exp(-\sigma^p)\). IX showed a positive normalized upper limit in spatial energy norm. Its remainder was large enough to include the entire signal at the zeros of \(h\).

X computes the next term. With \(\Pi\) the projection onto gradients, \(D=\Pi(\rho_0 B)\), \(R=(t/p)^{1/(p-1)}\), and \(W\) as in IX, the expansion is

\[
F(t)=B h(t)-4\pi D G(t)+O_{L^2_x}(W R^{-3}).
\]

The component of \(D\) orthogonal to \(B\) is nonzero because the equilibrium density decreases strictly inside the star. The two scalar signals have different phases. These facts yield a strictly positive explicit \(\liminf R^2\|F\|_2/W\), including the scale of the deepest minima. In particular the perturbed field differs from equilibrium at **every sufficiently late time**. This is a global norm statement. The exact zeros of the free signal have a different limiting amplitude from the lowest nonlinear minima.

The logarithmic decay constant is the same in spatial \(L^2,L^\infty,C^1\). The proof leaves an \(e^{O(t)}\) allowance in the stronger upper bounds. Proposition 2 also treats general admissible compact outgoing profiles with a superexponential free energy bound, including uniqueness in a specified class. An upper bound alone allows the zero signal. Weak phase return requires the corresponding free weak limit.

## Scope

The application uses IX to produce the input for Lebesgue almost every \(1<k<7/2\), every sufficiently large fixed even outgoing degree, and sufficiently large even \(p\). Each choice may use different data. X assumes a signal and proves what the terminal problem does with it. The theorem does not certify a specific stellar index, degree, power or onset time. In particular the restrictions in IX still exclude \(k=3/2,5/2\). Forward asymptotic stability for an open class remains open.

All calculations are local to this new directory. Run `sh verify/reproduce.sh` here for the reproducibility checks.
