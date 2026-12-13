# Forward VIII · Rigidity of a moving velocity boundary

12 December 2026 · Proposed mathematical results, author checks only · Independent review pending

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Author checks](verify/AUDIT.md) · [Review guide](HANDOFF.md)

The reference solution is a single isotropic compact Lane–Emden star, \(1<k<7/2\), with no point mass. All four results concern the self-gravitating classical system. Only the first requires an ellipsoidal boundary at positive times. No spectral assumption, sign of apsidal derivatives or numerical bound is used.

## Results

**1. Rigidity of the moving boundary.** Theorem 1 and Corollary 2 allow the occupied velocities over each position to be an arbitrary smoothly evolving ellipsoid. The values of the distribution inside that ellipsoid need not be ellipsoidal or isotropic. For initially round fibers the only possible motion of this geometry and its field near the star is rigid rotation with constant speed. Initially centered balls force a static field. A second case allows initially anisotropic fibers with zero skew derivative of the fiber center at the origin throughout. It also gives a static field. The result assumes a regular family through the spatial edge, centered mass, zero total momentum and the stated smallness of the initial distribution and geometry. It does not prove existence of a nonspherical rotating star.

**2. Immediate departure or permanent invisibility.** Theorem 6 starts instead from a smooth perturbation supported strictly inside the stellar phase region, preserving the positivity set. It needs no smallness, symmetry or regularity of the future boundary. Either its free density in the stellar potential is identically zero and the full field remains stellar for all time, or there is a finite first nonzero order \(m\) of that density. A degree-three deviation from an ellipsoid then occurs at order \(m+3\) at a fixed interior position, for every sufficiently small positive time. The delay can be arbitrarily large. Testing all velocity fibers for ellipsoidal shape along a sequence of times decreasing to zero already distinguishes the two alternatives.

**3. Sharp recovery estimate.** Theorem 7 relates the leading angular defect divided by the explicit radial and time factors to the gradient of the source \(h=4\pi\rho_m\). If \(h\) has zero mass and first moment, with the conventions of the paper the lower and upper squared-norm coefficients are \(22/105\) and \(2/5\). The lower coefficient vanishes without a monopole restriction. The estimate treats the observation inside the star only. It is a statement about leading Taylor coefficients, with no uniform Taylor limit asserted at the surface.

**4. Force variation during one fall.** Theorem 8 concerns \(C^1\)-small initial data with the original positivity set. It places no shape condition on later velocity fibers. If the field stays constant from time zero until the reference particle released at the surface first reaches the center, that field must equal the original stellar field. With \(f(0)\ge c_0 f_*\), write \(B\) for the spatial oscillation of the initial potential change on the stellar ball. Over that fixed interval the best uniform errors about any fixed force are at least constant multiples of \(B^{k+7/2}\) in spatial \(L^2\) and \(B^{k+5/2}\) in supremum norm. No optimality is claimed for these powers.

## Where this leaves the forward problem

A small compact interior perturbation that is ever gravitationally visible must change the field during the first fall and leave the ellipsoid class immediately. The general moving-boundary problem at late times remains open. The initial tests give no lower bound at arbitrarily late times, and they do not rule out subsequent convergence to a modulated equilibrium. The [earlier periodic kinetic examples](../core/STATUS.md) live in a different positivity region from the original one. Their field is stationary.

All manuscripts in this directory are self-contained relative to the earlier unpublished forward work. For the related question of transforming a full spherical law, see [Kunze, A second look at the Kurth solution in galactic dynamics](https://arxiv.org/abs/2107.01541). No priority claim is made.
