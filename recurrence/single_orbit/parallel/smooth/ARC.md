# A third derivative test on a moving arc

A harmonic patch could carry a translating correction without requiring the whole halo to be harmonic. Near an exterior circular orbit the tempting patch has potential
$$
 V(R)+\omega^2 z^2/2.
$$
Its density can be arbitrarily small. Indeed $V=K\log R-\omega^2R^2/4$ gives vacuum, and $K=3M/(2R_0)$, $\omega^2=M/R_0^3$ match the first two derivatives of $-M/r$ along $R=R_0,z=0$. A small phase $C^1$ error does not by ordinary elliptic estimates control the third derivative uniformly. The following observation uses transport to test the missing derivative. It rules out this patch, even on arbitrarily thin tubes that move with the particles for a fixed time. No symmetry or smallness of the phase components used to assemble the physical solution is required.

## Statement

Let classical solutions have a common compact phase box on $[0,S]$, $0<S<\infty$, and initial data tending in $C^1$ to the stationary Lane–Emden law. Write $D=U_f-U_*$, using $\Delta U=4\pi\int f\,dv$. Consider any family of maps
$$
 X(t,s):[0,S]\times[0,1]\to\mathbb R^3
$$
with a common $C^2$ bound and $|X_s|\ge c>0$. For each compactly supported $C^1$ weight $a(t,s)$ in the open rectangle, uniformly for weights bounded in that norm, one has
$$
 \sup_{0<\eta<1}\left|
 \int a(t,s)\, (\partial_i\partial_j\partial_k D*\varphi_\eta)(t,X(t,s))\,ds\,dt
 \right|\longrightarrow0.
$$
The convolution is spatial, with a fixed smooth radial nonnegative probability mollifier supported in the ball of radius $\eta$ by scaling. The maps and weights may depend on the solution and on $\eta$. Where the potential has ordinary continuous third derivatives in a spacetime neighborhood of the sampled set the assertion passes to those derivatives. More generally the mollifier can be taken smaller than any positive tube width available separately for each solution. The time and arc lengths in the parametrization cannot collapse.

## Finite-time input

Put $g=f-f_*$, $F=-\nabla U_f$, $F_*=-\nabla U_*$. On the fixed interval,
$$
 \|g\|_{C^1_{x,v}}+\|F-F_*\|_{C^1_x}=o(1)
$$
uniformly in time. For detail, transport of $g$ with source $-(F-F_*)\cdot\nabla_v f_*$ gives uniform convergence by the compact velocity box, the local integrability of $|x|^{-2}$, and Gronwall. Stop first at a fixed bound $\|\nabla g\|_\infty\le1$. Then $\rho_g$ is uniformly Lipschitz and tends uniformly to zero, so its Newton Hessian tends uniformly to zero by splitting at fixed small radius and using cancellation on the inner ball. On this stopped interval flows converge in $C^1$ by the variational equation and uniform continuity of the reference field derivative. Composing the data with inverse flows improves the stopping bound by uniform continuity of the reference phase derivative. This proves the claim without two derivatives of the phase law.

For $h=\partial_{x_k}g$, differentiated transport gives in distributions
$$
 (\partial_t+v\cdot\nabla_x+F\cdot\nabla_v)h
 =A+\operatorname{div}_v B,
$$
$$
 A=-(\partial_{x_k}F)\cdot\nabla_v g
 -(\partial_{x_k}(F-F_*))\cdot\nabla_v f_*,
 \qquad B=-(F-F_*)\partial_{x_k}f_* .
$$
Thus $\|h\|_\infty+\|A\|_\infty+\|B\|_\infty=:\delta=o(1)$. This divergence form keeps the argument valid when $1<k<2$.

## Kernel proof

Let $G_\eta=(-1/|\cdot|)*\varphi_\eta$, $K=\nabla^2 G_\eta$, and $y=x-X(t,s)$. The tested integral equals the integral of $a K_{ij}(y)h(t,x,v)$ in $dt\,ds\,dx\,dv$. For $d=(|y|^2+\eta^2)^{1/2}$ we have $|\nabla G_\eta|\le C d^{-2}$, $|K|\le C d^{-3}$, $\operatorname{tr}K=4\pi\varphi_\eta$. All relevant positions and velocities stay bounded. Only $d$ small needs attention. One can use a smooth fixed cutoff there, since its derivatives contribute bounded errors.

Let $T=X_s/|X_s|$, $W=v-X_t$, $u=|W-(W\cdot T)T|$. Apply a smooth cutoff $\chi(u/\sqrt d)$ zero below one and one above two. On its complement the velocity volume is $O(d)$, so the absolute estimate costs at most $C\delta\int d^{-2}dx=O(\delta)$. On the cutoff region use the orthonormal basis
$$
 T,\quad E=(W-(W\cdot T)T)/u,\quad N=T\times E .
$$
For a symmetric matrix $K$,
$$
 K_{ij}=N_iN_j\operatorname{tr}K
 +\sum_l c_l (K X_s)_l+\sum_l b_l(KW)_l .
$$
Indeed eliminate $K_{NN}$ by its trace and replace each remaining column in direction $E$ by $(KW-(W\cdot T)KT)/u$. The coefficients are bounded by $C(1+1/u)$ and their first $s,t,v$ derivatives by $C(1+1/u^2)$, using the uniform geometric bounds. The trace term is $O(\delta)$ directly.

For the other columns use
$$
 KX_s=-\partial_s\nabla G_\eta(y),\qquad
 KW=(\partial_t+v\cdot\nabla_x+F\cdot\nabla_v)\nabla G_\eta(y).
$$
Integrate by parts. The weight kills boundary terms, and $h$ does not depend on $s$ at fixed $t,x,v$. On differentiating $h$ in transport, use the displayed source equation and integrate the divergence once in velocity. The potential kernel itself is independent of velocity in this last operation. These operations are justified for each $\eta>0$ using compact velocity and spatial cutoffs equal to one around the phase supports, and approximation of the test functions in $C^1$.

For explicit bounds, on $u\ge\sqrt d$ the velocity integrals of $1+1/u^2$ are $O(1+|\log d|)$ because the transverse plane is two-dimensional. Derivatives of $\chi$ are supported where $\sqrt d\le u\le2\sqrt d$, of velocity volume $O(d)$. They are bounded by $C(d^{-1/2}+d^{-1})$ under the indicated differentiations since $u$ and $d$ have bounded first derivatives there. Including the coefficient $O(d^{-1/2})$, their velocity integral is $O(d^{-1/2})$. The total is bounded in absolute value by
$$
 C\delta\int_{|y|\le C} d^{-2}(1+|\log d|+d^{-1/2})\,dy\le C'\delta.
$$
This is uniform in $\eta$, as required.

## Consequences for motion of a torus

On any circle in a fixed exterior equatorial annulus $r>R_*$,
$$
 \partial_R \partial_{zz}U_*=-3M/R^4.
$$
An exact local vertical oscillator, or even additive separation in $R,z$, would give zero there. Parametrize an arc with bounded speed, acceleration and mixed derivatives on a fixed time interval, using the radial unit vector in the weight and a fixed nonnegative compact interior bump of positive integral. The test excludes such separation on an open neighborhood of the moving arc if it stays uniformly close to an equatorial exterior circle. Axisymmetry of the full solution is unnecessary. The same argument applies to an interior equatorial annulus bounded away from the center, since $\partial_R(U_*'/R)=(4\pi/R)(\rho_*-\bar\rho_*)<0$ there by strict decrease. Here $\bar\rho_*$ denotes the mean interior density.

For example, in a translation construction the needed force condition for a stationary background $U_b$ might be
$$
 \nabla U_b(x+c(t)e_z)-\nabla U_b(x)=-c''(t)e_z
$$
throughout the common patch for a nonconstant continuum of displacements. Differentiating where $c'\ne0$ gives a constant mixed column of the Hessian on translated patches, hence the vanishing radial derivative tested above. The test applies where **the full potential** coincides with that background or has the same vanishing derivative, such as the overlap used to transport signed repairs. It is not a bound on an arbitrary unobserved summand.

The estimate also precludes a stationary axisymmetric $C^1$-small force construction with a fixed third-derivative defect on a whole shrinking meridional patch away from the axis. In that case sample the orbit of rotations of one point in the patch, rotating the tensor directions in the weights. In contrast, a point on the symmetry axis gives no regular arc of rotations. Shrinking the entire patch toward the center, shrinking the time window, sending the arc speed or curvature to infinity, or testing only a single path all lie outside the conclusion.
