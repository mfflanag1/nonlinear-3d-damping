# Common quadratic integrals force a rigid periodic field

The aim here is to test a moving bar or torus with a transiting reserve. The most direct reserve is a compact function of a common time-dependent integral quadratic in velocity. The following obstruction permits anisotropy, off-center terms and arbitrary central spin. It does not assume that the distribution itself is a function of the integral. In contrast to an ellipsoidal boundary, the polynomial must be transported **exactly**, not merely have a transported zero set.

## Theorem

Let $U$ be the Newton potential of a periodic compact classical Vlasov–Poisson solution, with period $P>0$, positive mass $M$, center of mass fixed at zero, and $\overline\rho(0)>0$. The bar is period average. Only the field and density need be periodic. Assume the open spatial positivity set $D(t)=\{\rho(t)>0\}$ is connected and smoothly moving, with a common support bound, and $U, U_t$ have continuous spatial derivatives through orders four and two respectively, jointly in spacetime. Suppose a periodic integral
$$
 I(t,x,v)=\tfrac12 v^T K(t,x)v-d(t,x)\cdot v+V(t,x),\qquad K=K^T>0,
$$
with smooth coefficients on $D(t)$, satisfies
$$
 (\partial_t+v\cdot\nabla_x-\nabla U\cdot\nabla_v)I=0
$$
on a nonempty open fiber of velocities at every point of $D(t)$. Here $V$ only needs the differentiability used in the first-order equation. The integral and potential can have any common period.

Then the field is a single shape rotating uniformly, including the stationary case. No perturbative assumption, spherical symmetry, or restriction on the anisotropy of $K$ is used. A nonradial stationary marker cannot be combined into a nonrigid periodic solution under these hypotheses. One application is when a constituent of the solution is itself transported, has a nonflat profile in such an integral, and the nonflat part reaches every occupied spatial point. A constituent that reaches only part of the star need not meet the hypothesis.

## Polynomial identities

Equating coefficients of velocity gives, with $D_xd$ having rows $\nabla d_i$,
$$
 (v\cdot\nabla)(v^T K v)=0,\qquad K_t=D_xd+(D_xd)^T,\qquad
 \nabla V=d_t+K\nabla U,\qquad V_t=-d\cdot\nabla U. \tag{1}
$$
Write $Xw=x\times w$. The first two equations imply
$$
 K=A+BX+(BX)^T+X^T C X,\qquad d\text{ of degree at most two in }x, \tag{2}
$$
with $A,C$ symmetric and $B$ modulo scalar matrices. Initially these matrices can depend on time.

For completeness let $L=v\cdot\partial_x$ and $L^*=x\cdot\partial_v$ on homogeneous polynomials with the factorial monomial inner product. The commutator $[L,L^*]=v\cdot\partial_v-x\cdot\partial_x$. Thus $L$ is injective in bidegree $(a,b)$ when $a>b$, by comparing the two squared norms. It is surjective if its adjoint on the target is injective. Apply this at each center to Taylor polynomials. The degree-three term of $v^TKv$ vanishes by injectivity, so $K$ is polynomial. The linear and quadratic spatial parts in the kernel of $L$ have dimensions $18-10=8$ and $36-30=6$ respectively by surjectivity. The terms in (2) belong to these kernels. The first has only scalar $B$ in its parameter kernel since $x\times v$ ranges over $v^\perp$ for fixed $v$; the second has no kernel since $x\times v$ ranges over all vectors. Also $L^2(d\cdot v)=0$ and $L^2$ is injective in bidegree $(3,1)$. Indeed if $g=Lf$ there has $Lg=0$, its bidegree $(2,2)$ gives $L^*g=0$, hence $g=0$ and $f=0$. This proves (2). Connectedness makes the coefficients global on each time slice, and fixed small interior patches give their smooth periodic dependence on time. We now extend these polynomials to the whole space.

## Continuing the identities through vacuum

First $H=\nabla\times(d_t+K\nabla U)$ vanishes in the interior. In vacuum $\Delta^2 H=0$. Indeed $\Delta^2(K\nabla U)_i$ there reduces to $4\sum_{a,b,j}\partial_{ab}K_{ij}\partial_{abj}U$, zero by differentiating the cubic identity in (1) once more in $x$ and contracting the three symmetric indices. The continuous trace of $\Delta H$ on every boundary is zero by the assumed regularity. It decays at infinity since $K$ has degree at most two and $d_t$ at most two. The maximum principle shows $\Delta H=0$ in vacuum too. Consequently $H$ is globally harmonic, hence zero by its interior values. At infinity $\nabla\times(K\nabla U)=O(1/r)$, so the polynomial $\nabla\times d_t$ vanishes identically. We obtain
$$
 \nabla\times(K\nabla U)=0\quad\text{globally},\qquad d_t\text{ a gradient}.
$$
In particular $K_{tt}$ is twice a Hessian. As it obeys the first equation in (1), that Hessian has zero third derivatives of its primitive and is constant in space. Periodicity now fixes the nonconstant coefficients of $K$ in time. The symmetric gradient equation gives
$$
 K=A(t)+K_1(x)+K_2(x),\qquad d=\tfrac12 A'(t)x+W x+c(t),
$$
where $K_j$ is homogeneous of degree $j$, and $W$ is skew and time independent by the gradient condition on $d_t$. Here the kernel of the symmetric gradient consists of affine rigid fields, immediately by differentiating the equation and permuting indices.

Extend $V$ by integrating $d_t+K\nabla U$ on all of space with the additive constant chosen to agree on $D(t)$. This extension is periodic and differentiable in time by local normalization at interior points. On vacuum $\Delta^2 V=0$. Indeed $\operatorname{div}(K\nabla)$ is a linear combination of symmetrized products of translations and infinitesimal rotations by (2), since all these vector fields have zero divergence. It therefore commutes with the Laplacian, and $\operatorname{div}d_t$ is spatially constant. The same vacuum identity holds for $V_t$ and also for $d\cdot\nabla U$, since $d$ is affine. Thus $J=V_t+d\cdot\nabla U$ is biharmonic on vacuum. These assertions are local on the open spacetime vacuum, where the moving boundary permits time differentiation, or follow directly from the formulas with $U_t$. Globally $J$ has three continuous spatial derivatives by $\nabla V_t=d_{tt}+K_t\nabla U+K\nabla U_t$ and the hypotheses. Since $J=0$ in the interior, $\Delta J$ and its normal derivative vanish on the boundary. Green's identity across that boundary makes $\Delta J$ globally harmonic as a distribution. It vanishes inside and hence everywhere. Applying harmonic uniqueness again gives $J=0$ globally.

The mass and center conditions yield $\nabla U_t=O(r^{-4})$ at infinity, by the multipole expansion or Taylor expansion of the Newton kernel against $\rho_t$. Thus
$$
 d_{tt}+K_t\nabla U+K\nabla U_t=-\nabla(d\cdot\nabla U)
$$
implies $d_{tt}=O(r^{-2})$, so this polynomial is zero. Periodicity gives $d_t=0$ and then $K_t=0$ by (1). In particular
$$
 d=W x+c,\qquad K\nabla U_t=-\nabla(d\cdot\nabla U),\qquad d\cdot\nabla\bar U=0. \tag{3}
$$
The last identity uses the periodic scalar $V$. The Euclidean motion generated by $d$ preserves $\bar U$ and hence its mass distribution, so fixes its barycenter. This gives $c=0$. If $W=0$, the field is static by (3) since the polynomial $\det K$ is nonzero on a dense open set. Otherwise set $W x=\omega e_3\times x$, so $\bar U$ is axisymmetric about $e_3$.

## Which tensors are compatible with the mean?

We show that either $K$ is axisymmetric or $\bar U$ is radial and $K=\lambda\mathrm{Id}+X^TCX$. First, the linear term must have the form
$$
 K_1(x)=2(b\cdot x)\mathrm{Id}-x b^T-bx^T. \tag{4}
$$
Indeed $K_2 x=0$, and $\bar U=-M/r+O(r^{-3})$ with differentiated estimates, since the dipole vanishes. The leading term of $K\nabla\bar U$ at infinity is $M K_1 x/r^3$, of order $1/r$ and tangent to spheres. It must be curl free. On the unit sphere it is, up to sign and a constant, $n\times B^T n$ for unit $n$. The skew part of $B$ gives a surface gradient, while the symmetric part gives a rotated surface gradient, of the quadratic $n^TB n/2$. A surface gradient that is divergence free must be zero on the sphere, so the symmetric part is scalar. Skew matrices give precisely (4) by the vector triple product.

Write $x=(x_1,x_2,z)$, $R^2=x_1^2+x_2^2$, and
$$
 \nabla\bar U=(x_1 p,x_2 p,q),\qquad H=zp-q.
$$
Here $p=\bar U_R/R$, $q=\bar U_z$ and $q_R=R p_z$. Since $\nabla\times(K\nabla\bar U)=0$ and $\bar U$ is axisymmetric, the same identity holds separately for each angular type in $(A,b,C)$ under rotations and reflections fixing $e_3$. This follows by integrating the transformed identity against $\cos(j\theta)$ and taking reflection-even parts; rotating by $\pi/(2j)$ gives the other component. The tensor $X^T C X$ transforms without a reflection sign since there are two cross products.

For angular type two, take $A=a\operatorname{diag}(1,-1,0)$, $C=c\operatorname{diag}(1,-1,0)$, $b=0$. The vector $K\nabla\bar U$ equals
$$
 (x_1 G,-x_2 G,c(x_1^2-x_2^2)H),\qquad G=a p-c z H .
$$
The first two components force $G_R=0$ by equality of mixed derivatives. Decay as $R\to\infty$ gives $G=0$ for every $z$. The third component then has no horizontal variation, so $cH=0$. Any nonzero tensor of this type therefore gives $H=0$, since $p$ is not identically zero.

For angular type one take $A_{13}=A_{31}=a$, $C_{13}=C_{31}=c$ with all other entries zero, and $b=b_1 e_1$. The vector has the form
$$
 (G+x_2^2 B,-x_1 x_2 B,x_1 J),\quad
 G=(a-b_1 z)q,\quad B=cH-b_1 p,\quad J=(a-b_1z)p+2b_1q .
$$
Indeed $X\nabla\bar U=(-x_2 H,x_1H,0)$. A scalar primitive of this mode is $x_1(G+R^2B)$, up to an axisymmetric term, by its angular derivative. Its radial and vertical derivatives give
$$
 G_R+3RB+R^2 B_R=0,\qquad G_z+R^2 B_z=J .
$$
At $R=0$ the second yields
$$
 (a-b_1 z)(q_z-p)=3 b_1 q.
$$
As $z\to+\infty$, $q=M/z^2+O(z^{-4})$, $q_z-p=-3M/z^3+O(z^{-5})$. Comparison at order $z^{-3}$ gives $a=0$. If $b_1\ne0$, this identity gives $q(0,0)=0$ and $p(0,0)=4q_z(0,0)$ by differentiation in $z$. The first equation divided by $R$ at $z=0$, $R\to0$, gives $B(0,0)=0$ and hence $p(0,0)=0$. This contradicts $2p(0,0)+q_z(0,0)=4\pi\bar\rho(0)>0$. Therefore $b_1=0$. The first equation now reads $(R^3 B)_R=0$, so regularity gives $cH=0$ everywhere. A nonzero mode again forces $H=0$.

The condition $H=0$ means $\bar U$ is radial. In that case the same tests apply with **any** axis. They give $b=0$ and $A=\lambda\mathrm{Id}$, with $\lambda>0$ by positivity at the center at some time. This proves the dichotomy.

## Time dependence

In the radial-mean case, $Kx=\lambda x$. Dotting (3) with $x$ gives
$$
 \partial_r(\lambda U_t+\omega\partial_\phi U)=0
$$
globally, where $\phi$ is azimuth. Decay fixes the constant on every ray at zero. Thus $U$ rotates with angular speed $\omega/\lambda$.

In the axisymmetric-tensor case, $A,C$ are each diagonal with equal first two entries and $b$ is axial. Hence $e_\phi$ is a $K$ eigenvector with eigenvalue
$$
 k_\phi=A_{11}+2b_3z+C_{11} z^2+C_{33}R^2 .
$$
The azimuthal component of (3) gives $k_\phi\partial_\phi U_t=-\omega\partial_\phi^2 U$. If any mode with azimuthal number $j\ne0$ is nonzero, expand also in temporal Fourier series. For a nonzero coefficient of $e^{ij\phi+2\pi i n t/P}$,
$$
 (2\pi n/P) k_\phi=-j\omega
$$
on an open set in $(R,z)$. Hence $n\ne0$ and this polynomial is a constant $\lambda>0$ globally. All nonaxisymmetric modes rotate with the same speed $\omega/\lambda$. The axisymmetric part has zero time-dependent gradient by averaging (3) over rotations and using invertibility on a dense open set. Decay fixes its additive constant. This also handles the case of no nonaxisymmetric modes. The theorem follows.

## Scope and controls

* For $K=\mathrm{Id}$ the formula recovers the ordinary Jacobi integral and its unique rotation speed. Adding a fixed quadratic in angular momentum in the spherical mean case cannot introduce another speed.
* No continuation of the polynomial identity on a single cutoff surface is justified. A cubic velocity polynomial can be divisible by the cutoff quadratic and vanish on that boundary without vanishing throughout an open fiber. In particular this theorem does not fill the remaining anisotropic case of [Envelope](../../../envelope/paper/main.tex).
* A reserve with a third integral available only on a portion of phase space, or a distribution transported by genuinely nonpolynomial invariants, is not ruled out. The screened construction in [MARKER.md](MARKER.md) is stationary, as allowed. A periodic field without a periodic common integral remains possible.

## Removing periodicity of the integral

In fact the theorem needs periodicity only of the density, provided the physical phase support has a common bound, and the quadratic integral exists for the entire forward ray with $K>0$ on the occupied spatial domain and is bounded on the initial occupied phase set. No uniform lower bound on the eigenvalues is necessary.

First, the vector space of smooth exact integrals of the indicated polynomial form on the forward ray, without positivity restrictions, is finite dimensional. Indeed at time zero (2) gives finitely many coefficients for $K,d$, and (1) fixes $V$ up to one constant given those coefficients and the polynomial $d_t$. This finite list determines the solution uniquely. If its difference is zero initially, transport gives zero on all later occupied velocities, and the polynomial identity gives zero everywhere over $D(t)$.

Use the finite-dimensional subspace spanned by $T^n I$, $n\ge0$, where $T$ is the shift by one period. This is well defined by periodicity of the field and spatial domain. Evaluations on $D(0)$ and all velocities separate the space, by the same uniqueness, so finitely many of them define an equivalent norm. At each fixed $x\in D(0)$ and every $n$, the set of positive velocities at $(nP,x)$ has volume at least $\rho(0,x)/\|f(0)\|_\infty>0$ in a common ball. On that set $I(nP,x,v)$ is uniformly bounded by transport along occupied trajectories. This bounds all polynomial coefficients in $v$ at that $x$. Otherwise normalize by the coefficient norm and take a convergent subsequence of unit polynomials. The nonzero limit must vanish on a set of positive measure by uniform convergence and the uniform volume bound, impossible for a polynomial. Thus the orbit of $I$ under $T$ is bounded in the finite-dimensional space. The same holds for every vector in its span.

There are no nonzero stable vectors in this space. If $T^n J\to0$, then on each fixed compact subset of $D(0)$ times the velocity ball convergence is uniform by finite dimensionality. In particular
$$
 \int f(nP,x,v)\min(1,|J(nP,x,v)|)\,dx\,dv\longrightarrow0.
$$
Indeed the complement of such spatial compacts has arbitrarily small mass by periodicity of the density. This integral is constant by transport, hence $J=0$ on the initial positive set and identically by uniqueness. It follows by elementary Jordan form that $T$ is diagonalizable over the complex numbers with all eigenvalues on the unit circle. The Cesàro means of $T^n I$ converge to an invariant integral $I_0$. Its matrix is strictly positive at every interior point: for any fixed nonzero vector the evaluated quadratic forms are positive, bounded finite trigonometric sequences. Their mean cannot be zero, since that would force their mean square to vanish, whereas this square mean is the sum of squared moduli of the distinct-frequency coefficients and the zeroth sample is positive. Apply the theorem to $I_0$.

This argument uses the periodicity of the density to compare the same spatial slices and makes no inference that the actual phase law is periodic.

## Stronger theorem on the entire forward ray

**Periodicity can be dropped altogether.** Keep the smoothness, common phase box, connected moving spatial domain, mass and center assumptions of the theorem, with an exact quadratic integral on the whole forward ray. Neither the solution nor the integral need be periodic. The central positivity assumption on the average is unnecessary. The conclusion is still one field rotating at a single constant speed, possibly zero. The following replaces every use of periodicity above. In particular it also gives a shorter route to the preceding periodic result.

**Bounded coefficients.** Take a subset of positive phase mass at launch where $|I|$ is bounded by a fixed number. Its transport has the same mass, so lies in a fixed box with phase volume bounded below. By slicing, on spatial sets of volume bounded below the corresponding velocity sections have volume bounded below independently of time. Indeed the total phase volume is bounded below and the velocity and spatial boxes have fixed finite volumes. On those sections the integral remains bounded by the launch bound. The elementary unit-polynomial compactness argument above, first in velocity then in position, bounds all coefficients of the spatial polynomials $K,d$ on the ray. It is not necessary to bound $V$ outside those slices. These estimates replace the periodicity arguments giving constant $K_1,K_2$ from $K_{tt}$ spatially constant, then constant $d$ in time from $d_{tt}=0$, and finally $K_t=0$ from (1). The continuation through vacuum is pointwise in time and needs no periodicity. Thus
$$
 d=W x+c,\qquad K\nabla U_t=-\nabla(d\cdot\nabla U)
$$
globally with constant coefficients.

**Mean without periodicity.** Take any weak-star subsequential limit of the Cesàro averaged densities on $[0,T]$, $T\to\infty$, in the common spatial box. They are uniformly bounded by transport and the velocity box. Its Newton potential $\bar U$ has a continuous first derivative and is $C^{1,\alpha}$ locally for $0<\alpha<1$ by the Newton kernel bound (split the gradient difference at twice the displacement and integrate $r^{-3}$ beyond that distance). The potentials and gradients converge locally uniformly along the subsequence by these estimates. Mass and zero first moment pass to the limit. Time averaging the last displayed equation gives $\nabla(d\cdot\nabla\bar U)=0$ distributionally since gradients at the two endpoints are uniformly bounded on compact sets. Decay gives $d\cdot\nabla\bar U=0$. As before $c=0$, and either the field is stationary or the mean is axisymmetric. Also $\nabla\times(K\nabla\bar U)=0$ distributionally.

**Compatibility at low regularity.** The angular arguments for the mean hold distributionally away from the axis $R=0$. In type two, the equation $G_R=0$ and decay first give $G=0$, and horizontal constancy of the remaining component forces $cH=0$. In type one the coefficient $a=0$ follows as before by testing along the positive axis in the smooth exterior. Here is a replacement for the central positivity argument that also treats the possibly nonsmooth mean.

Suppose $b_1\ne0$. Put $D_0=c/b_1$ for the scalar $c$ in the type-one computation. Write $q_0(z)=q(0,z)$. On $z>0$ take limits in distributions in $z$ as $R\downarrow0$. We have $q\to q_0$ continuously and $R^2 B\to0$ continuously on compact subintervals, since $R p=\bar U_R$ is bounded. The equation $G_z+R^2 B_z=J$ gives
$$
 p(R,\cdot)\to p_0=q_0'+3q_0/z .
$$
Indeed the two sides are continuous in $R>0$ with values in distributions in $z$, so their identity holds on every slice. The equation $-b_1 z p_z+3 B+R B_R=0$ now shows that $RB_R$ has a distributional limit too. That limit is zero since $B$ itself has a limit, by testing against each function of $z$ and integrating a scalar derivative in $\log R$. Hence
$$
 z p_0'+3p_0=3D_0(zp_0-q_0).
$$
Set $P=z^3p_0$, $Q=z^3q_0$. The system becomes
$$
 Q'=P,\qquad P'=3D_0(P-Q/z).
$$
It is classical for $z>0$ by the linear differential equations, and $Q=O(z^3)$ at zero. The integrating factor for $P$ shows that $P$ has a finite limit at zero, necessarily zero since $Q'=P$. Now $|Q(z)|/z\le\sup_{[0,z]}|P|$, so Gronwall gives $P=Q=0$ on the positive axis. This contradicts the exterior monopole $q_0\sim M/z^2$. Thus $b_1=0$. The equation $(R^3 B)_R=0$ again gives $B=0$ since $R^3B\to0$. This finishes the same dichotomy with no condition at the center. In the radial case positivity of $\lambda$ follows by testing $Kx=\lambda x$ at any nonzero occupied spatial point.

**No differential rotation.** The radial-mean argument uses no periodicity. In the axisymmetric-tensor case, let $u_j(t,R,z)$ denote the azimuthal coefficient of $U$ for $j\ne0$. The equation for the azimuthal component now gives, where $k_\phi\ne0$,
$$
 u_j(t,R,z)=u_j(0,R,z)\exp(-ij\omega t/k_\phi(R,z)).
$$
Where $k_\phi=0$ the coefficient is identically zero by the same equation. If a coefficient is nonzero on an open set, its first spatial derivatives remain uniformly bounded by the fixed mass, density and box bounds. Differentiating the formula forces $\nabla k_\phi=0$ there. The polynomial is therefore constant globally and has positive value at an occupied off-axis point. The axisymmetric part is stationary by (3), as before, so the field is one rigid shape. This is a force statement. The phase distribution may still change in the rotating frame.

## Vacuum matching under a regular velocity cutoff

Here is an alternative to assuming spatial orders four and two for $U,U_t$. It is useful when the same integral defines the actual positive set $\{I<0\}$ on the spatial domain. Suppose at each fixed time, locally uniformly in time, the velocity fibers of the **full** positive set have volume $O(s^{3/2})$ at inward distance $s$ from the smooth spatial surface. This holds for regular ellipsoidal cutoff geometry with bounded inverse velocity metric and a Lipschitz squared radius vanishing at the surface. Then classical $C^1$ transport suffices for the continuation argument. Indeed $\rho=O(s^{5/2})$ because $f=O(s)$ at every velocity, and $\rho_t=O(s^{3/2})$ by integrating $f_t$ over the positive set (the derivative is zero off it by nonnegativity at positive times).

For detail, at each boundary point $p$ the Newton potential has a common expansion to order four on both sides with error $O(|x-p|^{9/2})$, and the gradient has the differentiated expansion through order three with error $O(|x-p|^{7/2})$. The analogous orders for $U_t$ and its gradient are three and two with errors $O(|x-p|^{7/2})$ and $O(|x-p|^{5/2})$. To see this, take coefficients by differentiating the Newton kernel under the integral at $p$, where derivatives through these orders are absolutely integrable. For $h=|x-p|$ split sources at distance $2h$ from $p$. The inner potential and its Taylor polynomial cost $O(h^{2+\gamma})$ using the bound $C|y-p|^\gamma$ on the source with $\gamma=5/2$ or $3/2$. The gradient costs $O(h^{1+\gamma})$. Outside, Taylor's remainder of the appropriate order gives the same bounds by integration in shells. On approaching $p$ along the exterior normal, derivatives through the given orders converge uniformly to the corresponding coefficients since the kernel distance to occupied points is at least a constant times $|y-p|$ along those normals in a fixed collar. Splitting at a small fixed radius proves continuity of these traces. The same argument works for each boundary component of a compact smooth surface.

Use the gradient expansions in $H=\nabla\times(d_t+K\nabla U)$. The exterior jets through order two at $p$ are zero, since the underlying vector before taking curl has the common third-order expansion and has zero curl inside. To justify differentiating the expansion, test in rescaled variables $x=p+h y$ against compact smooth functions on a fixed inward open ball in $y$. Each coefficient of the polynomial curl must vanish there by taking successively the lowest power of $h$ in distributions. The differentiated remainder tends to zero after the required rescaling by the undifferentiated bound. The coefficients then vanish identically as polynomials. Thus $\Delta H$ vanishes at the boundary from outside. After the exterior Dirichlet argument $H$ is harmonic in vacuum with zero Cauchy data and hence is zero there, by Green's identity along exterior parallel surfaces. Globally $U$ has continuous second spatial derivatives by $C^1$ density and the Newton cancellation estimate. Therefore $H=0$ globally and the gradient extension of $V$ is valid.

For the second continuation apply the same argument to
$$
 \nabla J=d_{tt}+K_t\nabla U+K\nabla U_t+\nabla(d\cdot\nabla U).
$$
Exterior jets through order two vanish, using the common expansions for gradients and testing the last spatial derivative in distributions as above. The differentiated extension of $V$ used here is justified by continuous $\nabla U_t$, obtained by the locally integrable Newton gradient against continuous $\rho_t$. Thus $\Delta J$ has zero exterior Cauchy data and vanishes in vacuum by harmonic continuation. So does $J$ itself using its continuous zero value and first derivatives on the surface. This recovers the entire theorem at the stated fiber-volume condition without further smoothness of the phase law.
