# Spherical data and a uniform short-time obstruction

This note is independent of the odd launch in [edge.md](edge.md). It uses the radial Poisson expansion derived there. Use the same $R,s=\psi(r),a_*,\alpha,k$ and $\beta=\alpha+1=k+7/2$, with $\alpha$ nonintegral. Thus $4.5<\beta<7$. We give a spherical launch, with moving cutoff and genuine self-gravity, for which no uniformly smooth family of scalar depth charts and affine velocity coordinates exists up to arbitrarily short positive times. The charts do not have to depend differentiably, or even continuously, on time. This is an unboundedness result as time decreases to zero. It does not assert lack of smoothness on any one fixed later slice.

## A scalar test

Consider the root $H=(f/a_*)^{1/k}$ on the positive set, on a fixed ray $x=rn$. At each $r$ near the surface where the local maximum in velocity is positive, denote its value by $m$, its location by $b$, and put $B=(-H_{vv}(r,b))^{-1/2}$. These exist on the short interval below. On the unit sphere with probability area measure, let $P_5$ be orthogonal projection to real spherical harmonics of degree five. Define
$$
 I(t,m)=m^{-5}\left\|P_5\left[\omega\mapsto H(t,r,b+\sqrt m B\omega)\right]\right\|_2^2.
$$
For small $m>0$ the samples are inside the positive set by Taylor expansion, with leading value $m/2$. The definition uses $r$ with the stated maximum value. It is intrinsic under both scalar changes of depth and general invertible affine changes of velocity depending on depth. Indeed, applying the affine map to a normalized Hessian frame gives another normalized frame, hence the two frames differ on the right by an orthogonal matrix. Both the projection and the norm respect this symmetry.

Here is the specific regularity consequence used below. Suppose in any such charts the roots have $C^{2M+5}$ extensions with a common bound on a common neighborhood of the grazing maximum. Require uniform nondegeneracy of the negative velocity Hessian and a uniform positive inward derivative of the maximum in the depth coordinate. The boundary maximum is zero. These assumptions give
$$
 \sup_t\|I(t,\cdot)\|_{C^M([0,m_0])}<\infty
$$
for a common $m_0>0$. Indeed solve for the maximum and use its value as depth coordinate. In those coordinates evaluate the root at $b+z B\omega$ with independent signed parameter $z$. The resulting function has $2M+3$ bounded derivatives, which alone is two short for direct division by $z^5$. For the division use Taylor in velocity to order four with integral remainder. All terms below order five are killed by $P_5$. The quotient by $z^5$ is an integral of fifth velocity derivatives against five copies of $B\omega$ and smooth weights. This has $2M$ bounded derivatives in $(m,z)$ because the frames and centers already have $2M+3$. The squared norm of the quotient is even in $z$. Substitution $z=\sqrt m$ gives $M$ bounded derivatives as in the moment calculation in edge.md. No estimate on any time derivative was used. The proof only needs the chart around the true maximum, and the uniform nondegeneracy and domain sizes rule out collapsing charts.

## Launch

Write $w=n\cdot v$ and $z=|v-wn|^2$. Near the outer surface and small velocities prescribe
$$
 H_0=s-|v|^2/2+\epsilon z^2,\qquad f^0=a_*[H_0]_+^k .
$$
Use a smooth radial collar cutoff and a smooth compact even velocity cutoff multiplying $z^2$, both identically one in the indicated region. Off this collar retain the original law except for a compensating smooth spherical mass adjustment in a compact interior positive region. Such an adjustment costs $O(|\epsilon|)$ since the positive power is Lipschitz on bounded sets. It can be made even in velocity. The function remains positive on that compact interior region. For small $|\epsilon|>0$ the velocity correction to the root has Hessian bounded by $1/2$ in norm and vanishes to fourth order at zero. Thus the positivity set in each nonempty fiber is connected and contains zero, with spatial projection exactly the open original ball. The phase support is uniformly bounded. This gives a connected nonnegative classical launch with fixed mass, zero center, momentum and spin. Its phase $C^1$ error tends to zero by continuity of the derivative of the cutoff power, while the root change on the collar is smooth and linearly small in every fixed finite order in stellar depth. An optional second interior correction proportional to $(x\cdot v)$ times a smooth even spherical bump ensures a nonzero initial time derivative of the force without changing the argument.

For short times near the outer ray, use the transported signed root, extending $\psi$ across the edge by the same potential. It is $C^2$ with bounded second derivatives on a compact spacetime collar. Indeed the classical $C^1$ density gives bounded continuous radial force derivatives through order two there by Poisson, and a continuous time derivative through the radial current. Differentiating the characteristic equations twice then gives the assertion using the initial $C^2$ signed root. In addition $H(t)-H_0=O(t)$ through two spatial and velocity derivatives on this collar, since the flow differs from the identity by $O(t)$ in $C^2$ there and $H_0$ has bounded third derivatives. The maximum is unique near zero, with $b=O(t)$, $B=\mathrm{Id}+O(t)$ and $m=s+O(t)$ with nonzero radial derivative. The signed extension agrees with the actual root wherever positive. All constants here can depend on the fixed launch.

## The term that cannot be removed

Conservation of squared angular momentum gives $(\partial_t+v\cdot\nabla_x+F\partial_w)z=-2wz/r$. Consequently, at fixed physical $(x,v)$ on the indicated collar,
$$
 H(t)=H_0+t\left[(U_*'(r)+F(0,r))w+4\epsilon w z^2/r\right]+O(t^2).
$$
Here $F$ is signed radial acceleration. In particular the unknown self-consistent acceleration contributes only degree one. Upon evaluation in the moving frame of the scalar test, the entire initial polynomial and the degree-one term are killed. In the degree-five term every use of the offset $b$ also disappears, leaving precisely the homogeneous polynomial evaluated at $\sqrt m B\omega$. Set
$$
 C_5=16\epsilon^2\left\|P_5[(n\cdot\omega)(1-(n\cdot\omega)^2)^2]\right\|_2^2>0 .
$$
The nonzero coefficient follows from the degree-five Legendre term. As long as $t m^{-5/2}\le1$, with $t$ small and $m>0$ small, we therefore have
$$
 I(t,m)=C_5 t^2/r(m)^2+O(t^3m^{-5/2}),\qquad r(m)=\psi^{-1}(m).
$$
Indeed the projected amplitude after division by $m^{5/2}$ has errors $O(t^2 m^{-5/2})$ and $O(t^2)$, the latter from both the frame and the change from physical radius to $r(m)$. Squaring gives the stated bound. No claim about differentiating this error is needed.

The expansion in edge.md yields
$$
 \frac1{r(m)^2}=(1/R+m/M_*)^2+\frac{2D}{\beta R^3}m^\beta+O(m^{\beta+1}),
 \qquad D>0 .
$$
Take $M=27$, step $h>0$, and $t=h^{39/4}$. Apply the forward difference $\Delta_h^M$ at $m=h$. The polynomial vanishes. The value $\Delta_1^M x^\beta|_{x=1}$ is nonzero, since it is the integral over the $M$-cube of the $M$th derivative at $1+\sum u_i$, of constant nonzero sign. As $39/4-5/2>\beta$, the error is little-oh of $t^2 h^\beta$. Thus
$$
 |\Delta_h^M I(t,h)|\ge c_\epsilon h^{39/2+\beta}.
$$
This exceeds any fixed multiple of $h^M$ as $h\downarrow0$. The claimed uniform chart bounds with $2M+5=59$ derivatives are impossible even on a sequence $t\downarrow0$. Quantitatively, when the derivative exists on the sampled interval its supremum is at least $c_\epsilon h^{\beta-15/2}$. The orders here are sufficient. A second launch below reduces them.

## Limits and controls

If $\epsilon=0$, or the quartic is purely isotropic in velocity, the degree-five reading in the argument vanishes. At half-integral $k$ the radial power is integral and the finite difference does not detect a singularity. A purely stationary equilibrium in stellar depth gives zero reading. These distinguish the test from a generic loss caused by taking a positive power. The obstruction permits weighted boundary derivatives, lower orders, non-affine velocity coordinates and convergence in weak field norms. It does not prove that the slow-band continuation hypotheses fail.

## Sharpening to 22 derivatives

A different launch avoids the square of the small time factor. Add $\eta w z^2$ to the initial root with the same cutoffs as the quartic. Fix both $\epsilon$ and $\eta$ small and nonzero and adjust the interior mass as before. The Hessian bound, positivity and symmetry conditions are unchanged. The radial current is now nonzero already in the collar by comparing opposite nonzero radial velocities at positive $z$. Two changes give a stronger contradiction.

First, in the test for $m\in[h,18h]$ use the same frame offset length $\sqrt h$ for all samples and divide the squared norm by $h^5$. Call the resulting quantity $I_h(t,m)$. These samples still lie inside by the same Taylor argument. Holding the offset fixed costs no depth derivatives. The velocity Taylor remainder argument now gives uniform bounds on $\partial_m^{17} I_h$ given $C^{22}$ chart bounds and the same nondegeneracy.

Second, $B=\mathrm{Id}+O(t^2)$ at the velocity maximum, uniformly in the collar. Here are details to justify this strengthened estimate without any derivative of the power at vacuum. On a backward flight of length $t$ from $(x,v)$, the position and velocity at zero are
$$
 X=x-tv+O(t^2),\qquad V=v+t a_t(x)+O(t^2),\quad
 a_t(x)=-t^{-1}\int_0^t F_{\rm vec}(u,x)\,du
$$
in two velocity derivatives, where $F_{\rm vec}$ is the physical acceleration vector. For the zeroth order use the spatial Lipschitz bound. The position derivative in velocity is $O(t)$ and the second one is $O(t^2)$ by the integral equations and bounded spatial acceleration derivatives through order two. These also give the stated velocity bounds. Evaluating the launch at $(X,V)$ gives the first-order expansion in two velocity derivatives with remainder $O(t^2)$, since the kinetic term is quadratic, $\psi$ has bounded third derivatives, and both velocity polynomials have smooth spatial coefficients. For the potential term specifically, its second velocity derivative is $O(t^2)$ by the bounds on $X$. The first-order force contribution uses the temporal average in place of the instantaneous initial acceleration. Thus the first-order terms have degrees one, three, four, five and six, with no quadratic term. At $b=O(t)$ their Hessians are $O(t)$ before multiplication by $t$, and the initial Hessian differs from $-\mathrm{Id}$ by $O(t^2)$ there. This proves the frame estimate.

The new initial degree-five term projects to $\eta P_5[(n\cdot\omega)(1-(n\cdot\omega)^2)^2]$ after division by $h^{5/2}$, up to $O(t^2)$. Its first time derivative at fixed velocity has only even-degree terms, since the transport operator reverses velocity parity. At the offset $b$ the only possible degree-five contribution comes from the sextic and is $O(t)$ before multiplying by $t$. The original quartic gives the previous nonzero geometric derivative. Put $c_5=C_5/(16\epsilon^2)>0$. Uniformly on the step interval this gives
$$
 I_h(t,m)=c_5\eta^2+8 c_5\epsilon\eta\,t/r(m)+O(t^2 h^{-5/2})
$$
when $t h^{-5/2}\le1$. Since $1/r(m)=1/R+m/M_*+D m^\beta/(\beta R^2)+O(m^{\beta+1})$, use $t=h^{39/4}$ again and take the order-17 difference. Its absolute value is bounded below by $c h^{39/4+\beta}$, as the rising step integral has nonzero sign and $39/4-5/2>\beta$. This contradicts the uniform $O(h^{17})$ bound, now following from only 22 derivatives.
