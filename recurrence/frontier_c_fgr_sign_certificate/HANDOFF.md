# Reentry for the forced sign

[Status](STATUS.md) · [Paper](paper/main.pdf) · [Verification notes](verify/AUDIT.md)

The remaining question is whether the physical quadratic source has a nonzero dressed trace. Both a real coercive equation and a finite Schur inequality are now available. The former may need considerably fewer trial directions.

## One real equation

The paper uses actual turn radii \(a,b\). In [Shot 6](../frontier_c_harmonic_core_witness/paper/main.tex) these coordinates are squared. The first coefficient is measured from pericentre, the boundary is upper, and the correction and its source have opposite signs.

1. Enclose the real unit gap field \(h_0\), \(\omega\) and the characteristic generator \(S_0\). For the phase source one needs the derivative \(\partial_{p_r} S_0\). The fixed-period double-root identity in Shot 6, equation labeled `double6`, avoids differentiating the period directly. A trial Rayleigh quotient alone cannot provide this derivative.
2. Construct the fields \(B,b_*,C,c\) from Section 3. Keep \(B_1,B_{-1}\) separate. The map \(F\) in (6.2) uses three unweighted trace averages, the coefficient \(\alpha\) clipped to \([0,2]\), and a strip shrinking with the distance to the circular orbit.
3. Choose a trial \(V\), a nonzero trace test \(y\) and a trial dual field \(g\). Enclose \(R=SV-c+Fb_*\), \(E=T^*y-S^*g\) and \(L=(TV+b_*,y)-(R,g)\). Then \(|L|>10\|R\|\|E\|\) suffices. This uses the actual continuum residual norms. There is no need for a numerical bound on \(\|F\|\) to prove strict positivity by this test.
4. On a successful test, invoke Shot 6, Theorem 9 only with its common-box, energy, continued-mode and trace hypotheses. The result excludes sufficiently small exact tunings in that class. A proof of evolving nonlinear damping would require further estimates.

A separate option is the exact spatial lift in [Shot 4](../frontier_c_fgr_and_crossing/paper/main.tex). For such a lift the two projected residuals in Section 7 have prefactor \(25/3\). Arbitrary changes to the source after imposing the trace can invalidate the test.

## Schur route

Use the unsplit space, subtract on \(m=1\) only with the cutoff specified in Section 8, and include the linear hats on \([0,11/2]\). With an extra trial vector \(\widehat c\), \(\|Q_N c^\#\|\le\|c^\#-\widehat c\|\). Account for that error in \(B_N\). The simplified threshold (8.3) uses the exact source in the retained space. It is a conditional design estimate. It does not supply an enclosure of that source or of the augmented Gram matrix.

The mesh bound already proves \(D_N<1\) at 351 hats. A fine uniform mesh makes the product \(A_NB_N\) small at high cost. Improving those two cross terms, for example by keeping separate low-dimensional estimates for the pole and trace averages, may be preferable to assembling millions of columns.

## Verification points

* The 128-bit Arb calculation is logically distinct from the analytic operator inequalities. The positive cover counts the entire first-harmonic excess and the velocity majorant handles every other angular direction.
* The full-space correction uses paired harmonics and a two-sided integral. The Schur estimate uses only the unpaired positive pole. The respective factors in the strip estimates differ by two.
* The pointwise angular bound for omitted vectors is \(\pi\sqrt h/(2\sqrt b)\). It simplifies on the strip because \(b\ge1\). The weighted covariance argument in Section 8 handles small pericentres.
* The workspace receipt is evidence only. The historical lane identifier and base revision in that file require reconciliation before any registry use.
