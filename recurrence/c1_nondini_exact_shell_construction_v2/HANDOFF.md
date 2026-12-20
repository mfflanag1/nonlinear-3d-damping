# Reentry for the exact construction question · v2

Read the [v1 finding table](STATUS.md#changes-from-v1) and [the paper](paper/main.pdf) first. The v2 proof revision awaits independent review. The paper uses Birkhoff's theorem as developed in [Herman, Chapter I](https://www.numdam.org/item/AST_1983__103-104__1_0/) and stated in [Arnaud, p. 2](https://arxiv.org/pdf/1104.4929). Both the unrestricted \(C^1\) question and Rung 7 remain open.

## Where to check the revision

[Lemma 3](paper/main.pdf#page=5) closes the radial induction on a fixed \(p,L\) rectangle. Freeze the field while regularizing the first argument of \(W\). Each radial derivative after the first generates a total angular momentum derivative and a compensating derivative at fixed \(s\). The coefficient recursion on [page 6](paper/main.pdf#page=6) accounts for both. To obtain \(Y\) through order \(j\) it takes \(j-1\) derivatives of \(N_Y\) and just \(j-2\) transfers. The integrated-law base case gives the first two orders before any transfer.

The [new diagnostic](verify/transfer.py) uses two independent formulas for the density derivatives in a polynomial model with a moving corner. Its four mutations illustrate where the proof needs the derivative at fixed \(s\), product rule, sign and endpoint vanishing. Uniform estimates for the actual cusp are analytic.

## Preserve the order of choices

Use the basis \(\exp(i(m\psi-nt))\). The periodic graph variable is the radial action of the boundary minus its area divided by \(2\pi\). The test at \((K-1,K)\) is imposed at \(y=K/(K-1)\). Its source comes from the angular \(K\) coefficient near \(y=1\). The difference of these two angular indices is essential.

1. At fixed \(K\), choose the upper frequency strictly between \(K/(K-1)\) and \((K-1)/(K-2)\), with no finite upper constraint at two. Choose it irrational. The upper energy width is then fixed. Section 8 allows the choices \(L_0=1/2,\ \Lambda=[1/4,3/5]\) and a common box.
2. Take a weight with positive primitive increments on every interior interval. Its actual value can vanish at individual resonances. The first moment in (3.3) determines the simple eigenvector and the coupled inverse. The second controls the order \(K\) coefficient. The bump can be common to countably many orders by Baire. No quantitative lower bound follows from this choice.
3. Send \(w\) to zero with \(\kappa\) in (3.7). The fundamental amplitude \(a\) is the projection of the positive time coefficient of the field change onto the first eigenvector after a time translation. The actual field change includes the mean. Its remainder \(b\) has zero projection there. No differentiability in \(a\) is used for an exact candidate.

## Main estimates to reuse

**Section 2.** The determinant comes from two transports of the same law. Extract the quadratic and linear coefficients in \(L^2\) before using Poisson. The \(L\)-independence is local on a product patch. Flux vanishes at a vacuum endpoint of each occupied radial component. An externally supplied density can evade this step. Proposition 2 instead uses preservation of the area of thin strips of distribution values. A hyperbolic point forces unbounded area per unit value near that level.

**Section 6.** In transformed coordinates let \(X(J)=J+v\), where \(J\) is the level area divided by \(2\pi\) and \(X\) is continuous and increasing. The transformed Hamiltonian on this graph is \(f(J)\). The real multiplier \(n/m\) on \(m\ne0\) gives the skew identity (6.5). Apply it to neighboring labels. The two defects of the tangent-line inequality for a strictly concave Hamiltonian have the same sign against \(dX\) and \(dJ\). This yields (6.6), including levels with no bounded inverse derivative. A gap in the label set permits a jump and breaks this argument. The last test in `verify/levels.py` illustrates the sign problem at a jump.

**Sections 6–7.** Write \(P=a^K w^{-2(K-1)}\), \(D=\|b\|+P\) and \(D_*=\|b\|+\kappa P\). The \(w^3\) deletion, weighted estimate and trace at the zero of the comparison frequency \(\nu\) give \(o(D_*)\) errors. Never replace \(\nu\) by \(y\) before extracting the trace. The field projection can be taken back to \(y\) using the half-power continuity of the primitive. The actual solution is allowed every time harmonic. At fixed \(K\), the leading equation forces \(b_K/(\kappa P)\) to converge along subsequences to
\[
 (1-\sigma D_K)^{-1}q^0,\qquad \sigma=\lim\kappa\log(1/w).
\]
Transport requires the \(A_{K-1}^\xi\) trace of this limit to vanish. Lemma 12 detects the nonzero overlap through a logarithm in the **second** derivative at aligned inner turns. The density of slope at the test momentum may be very small. Strict increase through the level is enough.

**Section 10.** For a prescribed modulus divide the second weight moment by \(r_w=\mu(w)\) as well. Replace \(\log(1/w)\) in the tuning by \(J_\mu(w)\), and \(\kappa P\) in the response scale by \(\kappa r_w P\). The crude high-index bound for the basic family loses a logarithm. The reflected estimate (10.2) is needed for this variant.

## Next decisive tests

* **Growing first index.** With the original \(\Delta=\sqrt w\), let \(Y_{\max}=\sup_{L}\Omega_Y(c_Y(L)-\sqrt w,L)\) over the active momenta. When the lower edge is uniformly below the first pair, the first numerator is the least integer \(K\ge2\) with \(1+1/(K-1)<Y_{\max}\). An endpoint equality does not count. The active \(L\)-set for that first pair can be tiny. The fixed-order proof would need uniform estimates of the lower inverses, the nonlinear field terms and a nonvanishing bound on this actual set. One possible test is to keep two neighboring high-order terms in the projected equation and compare both to the endpoint overlap. A fixed-index asymptotic for either one is insufficient.
* **Free weights.** For general limiting moments, solve the integral constraint \(A_{K-1}^\xi((1-D_K/\lambda)^{-1}q^0)=0\) as a function of the whole testing momentum interval, allowing nonnegative \(\gamma\) and varying \(\beta\). If it is solvable, the next requirement is the full finite-\(w\) equation (7.9) with the same weights. Meeting the limiting constraint gives no existence result.
* **Gaps and nonessential levels.** Determine whether the negative contributions of one-sided jumps can be controlled after averaging over angular momentum using mass continuity. The proof of (6.6) needs the exact sign or a bound strong enough to replace it. A direct appeal to rational density does not supply one. A common area velocity cannot repair missing density by adding finitely many populations satisfying Theorem 1, but genuinely momentum-dependent motions remain possible.

Run `sh verify/reproduce.sh --with-inputs` for all checks, including the 19 read-only inputs. Omit the switch to replay the package by itself. The [receipt](milestone.json) is a pending local proposal only. The v2 work used no external model and made no registry changes or submission.
