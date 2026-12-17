# Removing inversion symmetry in the anisotropic spinning case

This is an extension of [EVEN.md](EVEN.md), using its notation, comparison normalization and exterior rule. It must be read with that proof. The claim is the same rigidity result **without inversion symmetry**, assuming the stated smoothness of the geometry and potential, and fixing mass center as in Envelope. No prior classification of noncentral spinning ellipsoids is invoked. The proof is a draft for independent checking.

## Additional jets and angular modes

Keep the radial gauge. Even without symmetry $a(0)=0$ since $x\cdot a(x)=0$. The temporal gauge at zero still tends to the reference normalization: for the original determinant-one polynomial its multiplier at $v=0$ is $-2\operatorname{div}u/3-a\cdot u$, by its quadratic coefficient. Add the homogeneous linear term $K_1$ of $K$ to $K_b$. This is a Killing tensor by (1) at zero. Write
$$
 K_b=A+K_1+X^T C X
$$
with $A=K(0)$ and with all three allowed to depend on time until the normalization argument is finished. The radial gauge and all estimates in EVEN.md still apply, using the full table of Envelope for the limits $b_i$. The extra cubic tensor in $R_0$ has $\alpha_3$ a tangential homogeneous quadratic. Its angular types are the degree-one surface gradient and the degree-two rotated gradient only. Indeed homogeneous quadratic vector fields consist of radial and gradient components of degree one, a degree-three solid gradient and a degree-two rotated gradient by the polynomial decomposition in Envelope. Tangency removes the degree-three term and the degree-one radial component. There is no other residual after $\alpha=0$ since the full Killing terms were projected out.

The exterior curl in (3) still has the stated decay. The new leading term of degree $-2$ can only come from the curl of $K_1\nabla(-1/r)$. On the unit sphere the corresponding vector before taking curl is the tangential $n\times B^T n$ up to sign, from $K_1=BX+(BX)^T$. Its gradient part has zero curl after multiplication by $r^{-1}$; its rotated part gives a purely radial degree-two harmonic after taking curl. In particular the exterior $T_1$ term of power $r^{-2}$ is absent. These assertions about the leading terms pass to the limit: the two radial coefficients per scalar degree in the biharmonic expansion are determined by projections on two fixed concentric exterior spheres. They are bounded, and converge whenever the fields converge there. No interchange with the limit at infinity is needed.

For the extra angular types, the table of Envelope gives the new $P_1$ terms of degrees $0,2,4$ and $T_2$ terms of degree two. Before taking curl the additional residual in (3) is $(1-3/(4r))\alpha_3$. Thus:

* The $T_2$ component before taking curl yields a $P_2$ curl with radial powers $r,1$. The exterior permits $r^{-2},r^{-4}$ by Cartesian degrees one and three. As in EVEN.md divergence gives the third derivative of the radial trace, so the four different powers are independent. This excludes the rotated part of $\alpha_3$ and the rotated degree-two part of $b_1$.
* The $P_1$ component before taking curl yields a $T_1$ curl with powers $1,r,r^3$. The constant term arises solely from the surface-gradient part of $\alpha_3$ and is nonzero if that part is present, by $((rv)'-u)/r$. There is no exterior $T_1$ coefficient, as just shown. This proves $\alpha_3=0$ and excludes the curl of both homogeneous $P_1$ terms in $b_1$.

Consequently all conclusions of the spatial curl test still hold. In particular $R,a,a_t=o(M)$ at the required orders, and the only degree-two $P_1$ term of $b_1$ is a gradient.

## Eliminating the potentially hidden translation

The exterior time test requires special care. A dipole in $x\cdot K_1\nabla U_t$ at order $r^{-2}$ might conceal the translation at leading order. We prove its coefficient is $o(M)$. In this section estimates are uniform at arbitrary observation times. Let $\sigma$ be the second largest absolute eigenvalue of $C$, counted with multiplicity. Put $Q_t$ equal to the degree-two exterior coefficient of $U_t$, as a spherical harmonic. The needed estimates are
$$
 |K_1|\le O(M)+o(1)\sigma,\qquad
 \sigma\,|Q_t|=O(M),\qquad |Q_t|=o(1)+O(M). \tag{6}
$$
All norms of these fixed finite-dimensional coefficients are equivalent. Here $|K_1|$ means the norm of its polynomial coefficients; separately $|K_1|=o(1)$ by the initial control argument.

**Meridional estimate.** Choose an eigenvector $e$ of $C$ for its largest absolute eigenvalue, and split off that rank-one component. The associated part of $K_b\nabla U$ is parallel to $e\times x$, so the component of its curl normal to any meridional plane through $e$ vanishes on that plane. On a fixed closed annulus strictly in the unit ball the remaining angular tensor contributes $o(1)\sigma$ to this component, since it annihilates the radial reference gradient. The full curl is $O(M)$ there by (1). The symmetric trace-free constant part $A_0$ of $A$ and $K_1$ thus satisfy
$$
 |\operatorname{proj}_{\phi}\nabla\times[(A_0+K_1)\nabla U_*]|
 \le O(M)+o(1)(\sigma+|A_0|+|K_1|).
$$
Here the projection is onto the azimuthal direction about $e$, and we may restrict to angles bounded away from the axis. In addition the symmetric trace-free part of $B$ defining $K_1$ is $O(M)$ by the exterior curl estimate and its degree $-2$ coefficient just computed. Precisely, the normalized exterior rule bounds the field on two fixed exterior spheres, hence bounds this coefficient by the two-radius argument. The rotated quadratic gradient determines that trace-free part injectively. The remaining $K_1$ is of Runge–Lenz form
$$
 K_1(x)=2(\xi\cdot x)\mathrm{Id}-x\xi^T-\xi x^T .
$$
Write $\nabla U_*=g(r)x$. The constant tensor gives $g'(r)x\times A_0x/r$ and this linear tensor gives $(3g+rg')\xi\times x$ in the curl. The terms have opposite parity; $g'\ne0$ and $3g+rg'=4\pi\rho_*>0$ in the annulus. Meridional projections determine $A_0$ and $\xi$: their vanishing would say that $n^TA_0 n$ and $\xi\cdot n$ are constant in latitude on every meridian. Continuity at the pole makes them constant on the sphere, hence zero. By finite dimensionality and rotation invariance the estimate is uniform in $e$. Absorption gives the first estimate in (6).

**Time estimate.** The vector exterior test
$$
 B_{\rm ext}=K_b\nabla U_t+\nabla(Wx\cdot\nabla U)
$$
is biharmonic by the Killing calculation and decays as $O(r^{-2})$. Its two boundary jets divided by $M$ have convergent subsequences by the same comparison with (4). Its leading coefficient is precisely
$$
 X_n^T C X_n\nabla_S Q_t(n),\qquad X_n w=n\times w.
$$
This has bounded angular degree and is $O(M)$ by the two-radius argument. We justify the lower bound by $c\sigma |Q_t|$ even for nearly rank-one tensors. In coordinates of the largest eigenvector write $C=\operatorname{diag}(c_1,c_2,c_3)$ with $|c_3|$ largest. The meridional component eliminates $c_3$. To see injectivity of this projected test, in spherical coordinates $\theta,\phi$ about $e_3$ it is the negative or positive of
$$
 e_\phi^T C(n\times\nabla_S Q_t) .
$$
Here $e_\phi=(-\sin\phi,\cos\phi,0)$. If both $c_1,c_2$ are nonzero, at fixed azimuth this means $Q_t$ has derivative zero along $C e_\phi\times n$. For the estimate it is convenient to use the following compactness proof instead of requiring injectivity of this projection on all degree-two harmonics.

Normalize $|Q_t|=1$, $\sigma=1$. If the largest eigenvalue remains bounded, pass to a limit. The angular operator on each tangent plane is invertible on a dense set for rank at least two, since its tangent determinant is $n^T\operatorname{cof}(C)n$, a nonzero polynomial on the sphere. Thus a null vector must be constant. If $|c_3|\to\infty$, divide the operator by $c_3$ first. Any limit of the harmonics is axisymmetric since its derivative along $e_3\times n$ vanishes. Return to the unscaled meridional component. For an axisymmetric limit it is $e_\phi^TCe_\phi\,\partial_\theta Q$, and $c_1,c_2$ have a subsequential limit with maximum absolute value one. This cannot vanish identically for a nonzero axisymmetric degree-two harmonic. This proves the uniform lower bound.

Finally $|Q_t|=o(1)+O(M)$ follows from the near-boundary bound on $\nabla U_t$ in EVEN.md and exterior harmonicity. Combining (6) with $|K_1|=o(1)$ gives $|K_1||Q_t|=o(M)$: if $M$ does not tend to zero, use the last estimate and $|K_1|=o(1)$ directly; otherwise use the first two and $|Q_t|=o(1)$.

It follows that the scalar $x\cdot B_{\rm ext}/M$ has no limiting degree-one term of power $r^{-2}$. In fact the only possible source of that power is $K_1\nabla U_t$ from the quadrupole. The scalar test is still biharmonic: the added multiplier $K_1 x$ is quadratic, and the surviving term of its iterated Laplacian is zero by $(K_1 x)\cdot x=0$ as a homogeneous identity, contracting its coefficients with the symmetric third derivative of $U_t$. This scalar is $O(r^{-2})$ before normalization and its Laplacian is $O(r^{-4})$. Thus no exterior degree-one radial term survives after division by $r$ in the limiting comparison with (4).

## Extra temporal modes

As before the limit satisfies $2L^2(b_0\cdot v)=-(\nabla c_0\cdot v)|v|^2$ with $c_0$ given by (2). In the new degree-one polar angular family the homogeneous quartic is absent. Indeed for a constant vector $e$, setting $s=|x|^2$, $z=e\cdot x$, $h=x\cdot v$, $k=e\cdot v$, this term is $b_0\cdot v=2szh-s^2 k$. Then $c_0=-8sz$ and $2L^2(b_0\cdot v)=24zh|v|^2$, not $(16zh+8sk)|v|^2$. Odd and even angular families are tested separately. Any homogeneous quadratic $P_1$ term has the form
$$
 b_0^{[2]}=r^2 u+(v_0\cdot x)x
$$
with constant vectors $u,v_0$ at the time sampled. Its radial vector coefficient is $A=u+v_0$ and its tangential coefficient is $u$ (the basis is the gradient on the sphere of $u\cdot n$). The cofactor contribution is $-4 A\cdot x$. Denote the translation component by $p$.

The degree-one radial terms of (4), suppressing contraction with $n$, are
$$
 -2p r^{-3}+4A+p''+A''r^2 .
$$
As before these are time-distribution identities; the vanished quartic contributes no distributional acceleration. There is no exterior matching power by (6), so the three jets force $p=0$, $A=0$. The curl restriction on $b_1$ gives $v_0'=2u'$, hence $u'=0$. In the vector test the remaining surface-gradient part is $u/r$, since the quadratic tangential coefficient contributes $(2-1)u/r$ when the radial part is zero. Its only possible exterior power is $r^{-3}$ (Cartesian degrees zero and two), forcing $u=0$.

The remaining $T_2$ degree-two coefficient is constant in the limit by the spatial curl test. Its contribution to (4) is the same coefficient times $r^{-1}$, and the only exterior power is $r^{-3}$. Thus this term is zero as well. No even modes of EVEN.md are changed. In particular the radial degree-zero and degree-two calculation there still applies. These distributional comparisons are legitimate by eliminating the finite-dimensional exterior jet space via linear functionals before taking time limits, as in that note.

Therefore $b/M$ and $d_t/M$ tend to zero uniformly, including up to both endpoints. For arbitrary observation times the only possible remaining limit in the two-jet vector comparison is $b_2$. To avoid a hidden acceleration, note the following sharper fact for the new quartic term. The full affine-in-$v$ identity $2J^2D=((a_t-\nabla c)\cdot v)P$ at the limit eliminated the quartic of $b_0$, not directly that of $b_2$. However for $b_2$ alone the radial $P_1$ terms have powers $1,r^2,r^4$ and there is no exterior radial coefficient. The three jets exclude all three. The remaining purely tangential $P_1$ term is a multiple of $r^2$ and cannot match $r^{-3}$. The $T_2$ term is also a multiple of $r^2$ and cannot match $r^{-3}$. Together with the argument for the other modes in EVEN.md this gives $b_2=0$, the required contradiction.

## Local rigidity with a linear Killing term

We have obtained $K=A+K_1+X^TCX$, $d=W x$ with all coefficients fixed, and an exact integral. The continuation through vacuum of QUADRATIC.md gives (5) in EVEN.md. The curl of $K\nabla U$ vanishes globally, so its leading exterior term reduces $K_1$ to the Runge–Lenz form with parameter $\xi$ by the same argument as in (6).

If $\xi=0$, the entire local rigidity argument of EVEN.md applies without any symmetry assumption on $U$ or $f$. Suppose $\xi\ne0$. For arbitrary fixed time, if there is a first nonzero exterior time derivative multipole $\dot H_l/r^{2l+1}$, its index is at least two. In the radial contraction of (5) the term $(K_1x)\cdot\nabla U_t$ at power $r^{-l}$ then has spherical coefficient
$$
 l(\xi\cdot n)\dot H_l(n)-\xi\cdot\nabla\dot H_l(n).
$$
The other left-hand terms at that power vanish by minimality and $K_2 x=0$. The right side has only degree $l-1$. The degree $l+1$ part displayed cannot vanish by the irreducible quadratic argument of EVEN.md. Thus $U_t$ vanishes throughout the far exterior. The exterior is axisymmetric about $W$ if $W\ne0$; if $W=0$ the force is already static by (5).

The angular tests on the far exterior now force $A$ scalar. For type two the identical calculation applies. In type one the comparison along the positive axis at infinity first eliminates the off-axis coefficient of $A$. If there is a nonzero transverse component of $\xi$, the axis equation obtained there is given by $(a-b_1z)(q_z-p)=3 b_1 q$, that is, **$z(q_z-p)=-3q$**. Since $2p+q_z=0$ on the vacuum axis, this gives $q_z=-2q/z$. Hence the positive-axis potential is precisely the monopole there by decay. Axisymmetric exterior harmonics are determined by their values on this ray, so the whole far exterior is radial. If instead $\xi$ is axial, the type-one computation with $b_1=0$ applies. In either case any nonaxisymmetric component of $A,C$ or $\xi$ forces a radial exterior, and hence a scalar $A$ by its curl equation. The remaining possibility is that $K$ is axisymmetric. In that case the finite-interval meridional shear argument of EVEN.md already proves rigidity, with $k=A_{11}+2\xi_3 z+C_{11}z^2+C_{33}R^2$. A moving field forces constant $k$, impossible for $\xi\ne0$. Thus it suffices to finish the scalar $A=\lambda\mathrm{Id}$ case.

Write $g=\nabla U(t,0)$ and $H=\nabla^2 U(t,0)$. The constant term of $\nabla\times(K\nabla U)=0$ gives $3\xi\times g=0$. The constant term of the second equation in (5) gives $\lambda g_t=Wg$. Since $\xi\ne0$, $g$ stays on a fixed line and is constant. The linear coefficient of the curl equation is
$$
 4\xi\times Hx+x\times H\xi+3 C(x\times g)=0. \tag{7}
$$
Indeed the two curls of $K_1 Hx$ and $X^T C X g$ give respectively the first two terms and the third. The linear coefficient of (5) gives $\lambda H_t=W H-H W$, since $g_t=0$. Because $H$ is close to a strictly positive scalar matrix, the first two terms of (7) cannot vanish identically for $\xi\ne0$. Hence $g\ne0$, $Wg=0$ and $\xi$ is axial. Average (7) over the rotations of $H$ about this axis. This is permitted even on a short interval since $H(t)$ is exactly a constant-speed conjugation, so (7) is a trigonometric polynomial identity. The averaged $H$ has equal transverse entries. Thus $C$ acts by a scalar on the full plane perpendicular to $g$ by (7), and is axisymmetric by symmetry. This returns to the already settled meridional case. Consequently $\xi\ne0$ always implies stationarity, completing the local proof.

All global restart arguments of EVEN.md now apply. In particular in the stationary case $V$ is fixed, and in the moving case $K_1=0$ and $A$ is scalar as needed there. Thus there is no remaining restriction on spin, alignment of the anisotropy, inversion symmetry, or period, under the regularity and initial conditions stated here and in EVEN.md.

## Regularity audit

The stronger trace and geometry smoothness assumed for convenience at the start of EVEN.md can be replaced by the regularity of Envelope (the paragraph immediately following its ellipsoid definition).

* For the radial gauge, even though the original cofactor uses one spatial derivative, there is no loss at the orders needed here. The spatial system for the determinant-one metric in Envelope's jet lemma solves for **all** fifth derivatives as smooth functions of the jet through order four near identity, by the same left inverse. Thus it bootstraps higher spatial orders on the interior and gives continuous extensions of the jets to the closure by the differentiated formulas. Ten spatial derivatives of the given metric and its time derivatives already suffice for all terms involving up to two time derivatives of the gauge. The order ten asserted for $R$ without time derivatives can now use the radial quotient formula; alternatively, order nine suffices since the projected equation for the eighth derivative of $b$ only uses the seventh derivative of $a$.
* The interior orders of $U,U_t$ used in the two tests follow from (1). The first spatial gradient formula gives three derivatives on $\nabla U$ using $V$ through order four. Its time derivative gives two derivatives on $\nabla U_t$ using $V_t$ through order three. All are continuous to the moving closure from within. Only boundedness in the individual solution is needed for the highest time derivatives before normalization.
* At the boundary the velocity volume is $O(s^{3/2})$ in inward distance $s$, since $q$ vanishes on the regular edge and the prescribed determinant is one. The last section of QUADRATIC.md gives common Taylor expansions in position through orders four and three respectively for $U,U_t$, with continuous exterior jet limits. The interior derivatives just obtained agree with these expansions by uniqueness of Taylor polynomials on an inward cone. In particular joint trace continuity follows by the same split of the differentiated Newton kernel in a uniform moving collar for each individual solution. This suffices for the jet comparisons, including the product estimate for $R\nabla U_t$.
* The use of the earlier paper is confined to its finite-type symbols, the polynomial table and its smallness argument prior to the spin split. The earlier theorem did not assume an exact integral. Neither does this extension.

These arguments do not assert that a general initial perturbation retains an ellipsoidal positivity set. Even a very small perturbation well inside a fixed initial boundary can leave that geometric class immediately.
