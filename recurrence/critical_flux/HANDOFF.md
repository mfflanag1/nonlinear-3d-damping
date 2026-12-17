# Review and reentry

[Paper](paper/main.pdf) · [TeX](paper/main.tex) · [Scope](STATUS.md) · [Companion](inputs/passages.pdf) · [Author checks](verify/AUDIT.md) · [Dependencies](DEPENDENCIES.md)

## The shortest way in

Read §§1 and 12 first. The key dichotomy is between the lower bound (49) and the upper bound (54). Review §§10–11 for the bridge from observed force to (49). For an independent result with fewer dependencies read §§2, 4–6, including the proofs of the chart and kernel estimates. Theorem 6 can be checked without the near prediction lemma. All new proofs are proposals.

## Critical review order

1. **Try to break (40).** The error is absolute before integration in squared angular momentum or summation over frequency cells. Freeze the labels at each anchor, keeping \(\ell\) fixed. A top energy deviation of \(dL^{-H}/(3m)\) costs the same as the angle test at length \(3m\). Check exactly where this extra test is dropped at child levels. Audit Lemma 5 of the [companion](inputs/passages.tex) for the stellar comparison. A uniform bound on the endpoint error for an average label would not justify concentration at selected readings.
2. **Recompute the common-bin count.** Allow arbitrary subsets of readings as a function of cell and momentum. No independence is available. The first moment is controlled before choosing the maximum delay. The normalized short pair cost is \(C L^P(\kappa+1/(ma))\). In moving from the discrete grid to the frequency integral the error is \(m\Delta=aL^{-D}\). Verify that the final losses in (39) are independent of \(T\). Otherwise the cutoff error in (46) could dominate.
3. **Test the planar argument (47).** Allow many disjoint, almost parallel graphs packed into a small interval. Their slopes can sum to an arbitrary value without signs. Derive the estimate on the derivative of each nonnegative gap on the long common domain. Check regularity, graph endpoints at the larger square, the use of one direction across levels and overlap when the boxes are enlarged.
4. **Verify the power in (49).** Work with \(y=(Nx,\sqrt N\,\theta)\). The numerator in the curvature formula scales by \(d^6\). The small-gradient portion needs the bound on third derivatives of the convolution. Test a law with a large flat region. In (54) the height estimate applies to the actual law before splitting off one angular derivative factor. Individual Duhamel terms have no assumed height bound.
5. **Check the two signs and the independent proof.** The force change carries the factor \(-r_i^2/(4\pi^2d^3)\). Work forwards and backwards with a common positive time integral. Recompute the weighted hit pair count in (26), including the radial factor, and the mean cost of the cutoff collars in §9. A bound at a fixed anchor cannot use the small time length of a hit.
6. **Audit assumptions and all limits.** The contradiction sequence in §9 must yield one exponent \(\delta\) for every later dyadic scale, with all bounds fixed. The time norm is compared to a fixed star. The velocity, bending and filtered criteria are independent sufficient alternatives. They have no demonstrated implication from initial smallness here.

## Next mathematical target

For the baseline \(D_I\le C_0 N^{-1}(\log N)^q\), set \(u=d^{-1}L^{C''}\) and use a single anchor per block. Choose the momentum band and smoothing in (49). An exit forces the nonlinear term \(\mathcal B_N\) defined just above (54) to exceed an inverse logarithm on one scale, for **every** permitted choice of anchors. A saving of a fixed power of \(N\) on one partition at each scale would suffice for confinement. This is a condition on angular derivatives of a filtered time integral of the source. It could be much smaller than the time integral of an absolute velocity derivative. Try transferring a velocity derivative onto the propagated test only after resolving the product in temporal frequencies. On the same solution the events also require coherent signed transfer in (18)–(19), giving an alternative to an absolute estimate of the entire remainder.

Equation (52) alone cannot be used for a fixed convolution of the solution. For a smooth inhomogeneous equation \(D H=R\), set \(v=J_2\nabla H\). The omitted terms on the right of (52) are
\[
 2(J_2\nabla R)^\top D^2H\,v + v^\top D^2R\,v.
\]
The free shear has zero Hessian, but a fixed convolution fails to commute even with that transport. For a moving convolution aligned with the shear on one block, trace its transverse width back to both endpoints. A choice adapted separately to each reading does not imply (54). The times for which area in one box has both signs are a possible way to test cancellation at the level of the product. The bare critical force norm gives no estimate on the displayed derivatives of the commutator.

A confinement theorem conditional solely on the force norm would still leave the forward problem. For a negative resolution retain one fixed small datum with a single uniformly confined connected population and a positive unscaled force gap along two sequences going to infinity modulo independent rigid motions. For a positive resolution derive the force control and identify the limiting equilibrium for a specified open class of initial data.

## Reproduction

Run `sh verify/reproduce.sh` in the archive root. Override `CRITICAL_FLUX_PYTHON` to change interpreters. The script checks both manifests before and after, compares ten logs byte for byte and compares extracted text from two three-pass warning-free TeX builds. The scratch directory is fresh within the adjacent work/critical_flux directory. The archive is independent of the local pending receipt. No review service, publication or submission action is run.
