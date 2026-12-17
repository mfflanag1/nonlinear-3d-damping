# Period correction for the terminal comparison

This addresses §§11 and 13 of the local draft **A stellar force minimum that never recurs** in single_orbit/folds. The correction concerns nonzero area labels $J$. At fixed $\ell$ the angle $\theta$ increases clockwise in the physical $(r,w)$ plane. Along any comparison angle circle traversed once in that direction,
$$
 \oint [w\,dr-(i-J)d\theta]=2\pi J.
$$
Thus the primitive asserted immediately before “On the final shifted oval” in §11 cannot be single valued. Likewise in §13 the difference $w\,dr-(i-j_0)d\theta$ has period $2\pi J$, not zero. In particular the signed physical action without a winding correction does not agree with the tilted step sum on all paths. An endpoint choice of angle lift alone does not resolve the problem across disconnected families of paths.

## A moving inner reference point

Work on one compact twist rectangle, with additional collars. Choose the action tube around $J$ small enough to leave a fixed label $J_-$ strictly below the whole tube on the same twist patch, with margins. Subdivide rectangles if necessary. The free-initial-graph minimization of §3 for this lower label supplies an actual particle $c(t)$ lying strictly inside the inner boundary of the annulus throughout the finite observation interval. This uses only the block estimates for minimizers, with the perturbed initial graph as in §11 for that application. No terminal ordering hypothesis enters. The minimizing trajectory may depend on the interval. Invertibility keeps it disjoint from every actual trajectory starting on the $J$-oval even if some such trajectories leave the chart.

Let $\alpha(z-c)$ denote clockwise argument of $z-c$, $z=(r,w)$. Use its differential or an increment, with both $z$ and $c$ moving when integrating in time. On the annulus choose a single-valued primitive $B$ of $w\,dr-i\,d\theta$. There is a real continuous lift $\beta(z,c)$ of $\alpha(z-c)-\theta(z)$ on the product of the annulus and an interior disk containing all the possible $c$'s. The sole generating period cancels. Set
$$
 C_J(z,c)=B(z)-J\beta(z,c).
$$
Then at fixed $c$,
$$
 d_z C_J=w\,dr-Jd_z\alpha-(i-J)d\theta .
$$

For paths with both endpoints on the annulus replace the tilted action by
$$
 S_J(\theta_0)+\sigma\int_0^T(w\,dr-H_t\,dt-J\,d\alpha(z-c))
     +\sigma C_J(z_0,c_0)-\sigma C_J(z_T,c_T).
$$
Here $H_t$ is the physical radial Hamiltonian with the same time normalization as the step costs, $\sigma$ is the twist sign and $S_J'=\sigma(j_0-J)$. On staying paths substitution gives exactly the tilted action, since the change of $\beta$ equals the angular increment difference. On arbitrary paths with endpoints there it is single valued. The derivative of the angular increment under a variation of the particle is the difference of the two endpoint argument derivatives, by lifting over a small parameter-time rectangle. Thus the differential of the displayed expression around the initial oval is exactly $\sigma(i_T-J)d\theta_T$ when the whole terminal oval is in the annulus. This recovers the required comparison between two staying paths even if all intermediate paths in an arc joining them have left.

## Specific uses

* In §11 use the corrected physical action above. For the separate calculation of a primitive on the shifted oval **keep** the bracket in the original formula, but interpret it as the integral of $w\,dr-(i-J)d\theta$ on the **short vertical segment** from $(r,w)$ to $(r,w+h_T(r))$. This is single valued and periodic in the oval parameter. Local differentiation by closedness gives the same endpoint difference of forms. Its magnitude is $O(h_T^2)$ because the vertical component vanishes at the unshifted point and all segments stay in the regular chart by the shift bound. No global primitive of the uncorrected form is needed there.
* In §13 when the terminal oval stays inside the tube, apply the corrected action before the open-and-closed argument. Subtract the periodic primitive of $\sigma(j_0-J)d\theta$ at the terminal angle, which has no effect on comparisons at equal angle. In the winding-area paragraph integrate over the **corrected cycle** consisting of the closed arc minus $n_0$ copies of the positively oriented launch oval. The cycle has zero winding about the hole, so the integral of the closed form $w\,dr-(i-j_0)d\theta$ vanishes on the cycle by its homology class. Equivalently subtract $Jd\alpha$ from that form first to make it exact. The winding inequality follows with the original subtraction of the interior indicator. No change is needed in the crossing case.

These are local substitutions in the reasoning. They do not change the historical files or independently verify the other hypotheses in those sections.
