# Central spin with anisotropic ellipsoids and inversion symmetry

This extension of [Envelope](../../../envelope/paper/main.tex) tests a nonrigid periodic construction. The entire positivity boundary may deform through velocity ellipsoids with central spin. No exact polynomial integral is assumed. The argument concerns a common global geometry. A bar or torus whose non-ellipsoidal edges affect the full positive set is outside this theorem.

## Proposition

On a fixed interval of positive length assume the hypotheses and small initial distance of Envelope, Theorem 1, except for its two alternative restrictions on initial balls or central spin. Instead assume invariance under simultaneous inversion $(x,v)\mapsto(-x,-v)$. To simplify the trace argument take all coefficients of the ellipsoid smooth through the moving closure, and $U,U_t$ continuous with continuous spatial derivatives through orders four and three respectively. Only finite orders enter. The local conclusion for sufficiently small launches is as follows. The ellipsoid polynomial can be rescaled to an exact quadratic integral over the interval. On a forward ray with common compact phase support, imposing the same smallness on every unit restart gives uniform rotation of the force. The whole-ray implication is discussed separately below. The local conclusion used in the proof is only the exact integral.

Throughout, the spatial domain is a smooth radial graph near the unit ball and the stellar normalization is $U_e=-1/r$, $e_0=-1$. The domains converge in $C^1$, the geometry converges in the norms of Envelope's estimate (close), and $F=-\nabla U$ converges in spatial $C^3$ on the domains. These facts follow from the section *Uniform control from the initial geometry* of Envelope, before either restriction on spin or initial shape is used.

## Relative equation and normalization

Use a defining polynomial
$$
 I=\tfrac12 v^TKv-d\cdot v+V,\qquad K=K^T>0.
$$
The material zero surface implies $\mathcal D I=(a\cdot v+c)I$ by polynomial division for the transport operator $\mathcal D=\partial_t+v\cdot\nabla_x-\nabla U\cdot\nabla_v$. Multiplication by a positive scalar function adds its spatial and temporal logarithmic derivatives to $a,c$. Fix $a\cdot x=0$ by radial integration of the original $a$, then $c(t,0)=0$ by a temporal constant of integration, with launch scale tending to one relative to the unit-determinant representative. Inversion makes $K,V,c$ even, $a,d$ odd. With $L=v\cdot\partial_x$, $P=v^TKv$, $D=d\cdot v$, $J=L-a\cdot v$, we have
$$
 JP=0,\qquad P_t=2JD+cP,\qquad
 \nabla V=d_t+K\nabla U+aV-cd,\qquad V_t=-d\cdot\nabla U+cV. \tag{1}
$$
In particular
$$
 2J^2 D=((a_t-\nabla c)\cdot v)P,\qquad
 x^T K(t,x)x=x^TK(t,0)x,
$$
and, for $x\ne0$,
$$
 c=\frac{2 x\cdot[D_xd(t,0)-D_xd(t,x)]x}{x^TK(t,0)x}. \tag{2}
$$
These follow by time differentiation of $JP=0$ and evaluation along radial rays. The gauge is smooth and small relative to the unit representative by the formula $a$ linear in spatial derivatives of the metric, Envelope's control of the center velocity $u$, and the formula $c_{\mathrm{original}}(t,0)=-2\operatorname{div}u(t,0)/3$ for the multiplier at $v=0,x=0$ (where $u=0$). In particular $K\to\mathrm{Id}$, $d,d_t\to0$ in spatial $C^4$ and $V\to U_*-e_0$ through order three. To check $d_t$, use $d=Ku$ and the original metric time equation from Envelope, then differentiate the radial gauge.

Let $K_b$ be the constant term of $K$ plus the orthogonal projection of its degree-two Taylor term onto quadratic Killing tensors $X^T C X$ with $Xv=x\times v$ and $C$ constant symmetric (coefficient inner product). Write $R=K-K_b$, $W=\operatorname{skew} D_xd(t,0)$, and $b=d-Wx$. Use a normalization
$$
 M=\sup_t(\|R\|_{C^4}+\|b\|_{C^4}+\|d_t\|_{C^4}+\|d_{tt}\|_{C^4}).
$$
We show $M=0$ for sufficiently small data. This is stronger than simply removing the relative cofactor on the interval. In particular $K_t=0$, $d=Wx$ with constant $W$, and $a=c=0$ if $M=0$. Assume for contradiction a sequence with $M>0$.

## Bounds for passing to the limit

All constants below are uniform on the fixed interval. We record the details because the unnormalized spin and the quadratic Killing part can be much larger than $M$.

1. $\|R\|_{C^{10}}\le C M$ and $\|a\|_{C^9}\le CM$. For the first assertion compare the determinant-one forms of $K,K_b$. Both solve Envelope's spatial cubic constraint. The proof of its jet lemma applies to the difference: differentiate the equation and determinant four and five times respectively and subtract. The leading linear map on fifth derivatives has a uniformly bounded left inverse near identity. The difference of coefficients multiplies bounded derivatives of the comparison, so is controlled by the low-order difference. Iterate the same fifth-order system to order ten. Recover radial gauge by multiplying the determinant-one metric $A$ by $(x^T K(0)x)/(x^T A(x)x)$. This conversion is bounded at each common derivative order for the difference of these two smooth representatives. Indeed Taylor subtract through order $m-1$ at zero for the smooth scalar quotient difference; its Taylor coefficients are bounded by the corresponding input jets, by homogeneous division by the nondegenerate quadratic denominator, or evaluating along unit rays. After clearing denominators, the remainder and its derivatives of order $j\le m$ are $O(M |x|^{m+4-j})$ since the product of the two denominators has order four. Ordinary quotient differentiation gives the claim. Away from zero it is immediate. The same division on $JP=0$ in velocity proves the estimate on $a$ because $LP_b=0$.
2. $b,d_t,d_{tt}$ have bounds $CM$ in $C^8,C^6,C^5$ respectively, and their limits upon division by $M$ at arbitrary times belong to the polynomial space $\mathcal K$ of Envelope, Lemma 3 (the null space of $L^2(v\cdot b)$ modulo $|v|^2$). To verify this, project $J^2 D$ off multiples of $P$ as a cubic in $v$. This is a linear second-order system for $d$, with coefficients depending smoothly on $K,a,\nabla a$. At identity its third prolongation is injective on fifth derivatives by Envelope's homogeneous degree-five calculation. Thus the same jet estimate bounds order $m$ by order four plus derivatives of any source through $m-2$. For $b$, the omitted $Wx$ solves the flat $L^2$ equation exactly, and every term of $J^2(Wx\cdot v)$ contains $a$ or its derivative, giving $o(M)$ through order six. This gives the first bound. Now (2) gives $c=O(M)$ through order seven, by the same homogeneous quotient estimate, and $P_t=2JD+cP$ gives $K_t=O(M)$ through order seven. These derivatives also tend to zero since $b=o(1)$ through order eight by the original spatial bounds and the radial gauge. Differentiating the cubic gives $a_t=O(M)$ through order six, also $o(1)$. The differentiated projected second-order equation therefore has source $o(M)$ through order four since $d=o(1)$ there through order six. This gives the bound for $d_t$. In addition $d_t=o(1)$ through order six: apply the same fifth-order estimate with its original $o(1)$ low jets and source $o(1)$. Differentiating (2) and the two polynomial equations now bounds $c_t,K_{tt},a_{tt}$ through orders five, five, four by $CM$. Therefore the twice differentiated projected equation has source $o(M)$ through order three. This proves the last bound. In every case the projected flat operator on the normalized fields tends to zero on compact interior sets. The smoothness and cone bounds allow subsequences converging through order four up to the limiting surface as in Envelope's compactness argument.
3. In the time derivative of the third equation of (1), the term $R\nabla U_t$ is $o(M)$ through spatial order two. Indeed (1) itself differentiated gives $K\nabla U_t=O(M)+o(1)$ in this norm, using the preceding estimates and $V_t$ from (1), with $d=o(1)$ through order three. The tensor $R$ is both $O(M)$ and $o(1)$ in this norm.

## An exterior test

We repeatedly use this elementary limiting rule. Let scalar exterior biharmonic functions $H$ be $O(r^{-2})$ with $\Delta H=O(r^{-4})$ at infinity, with no uniform constant required there. Suppose the spatial jets through order two on the approaching surfaces converge uniformly to the jets of a smooth candidate at the sphere. Then those limiting jets agree with a biharmonic function on $r>1$ of the stated decay. The rule applies componentwise.

To prove the rule, $\Delta H$ is bounded by the boundary supremum by the maximum principle. Its harmonic expansion outside radius two lacks degrees zero through two by its decay, so it is uniformly $O(r^{-4})$ beyond radius four by spherical harmonic expansion. The harmonic functions $\Delta H$ converge on compact exterior sets, after taking a subsequence, to the harmonic extension of the limiting trace. For trace identification approximate that trace by finite harmonics whose decaying extensions are defined on both sides of the approaching surfaces, and use the maximum principle. Next subtract from $H$ the Newton solution of the Poisson equation with right side $\Delta H$ extended by zero inside. These potentials converge locally in $C^1$ by dominated convergence and local kernel integrability, and are uniformly $O(r^{-1})$ at infinity. The harmonic differences converge by the same Dirichlet argument, so $H$ has a limit with the correct boundary values. Outside radius two its spherical coefficients have only terms $r^{-l-1}$ and $r^{1-l}$ for degree $l$, by the radial biharmonic equation and decay, and powers slower than $r^{-2}$ are absent. These exclusions persist in the limit on each annulus, hence throughout $r>1$. For normal derivatives, extend the functions by zero inside and integrate by parts against a compact test. Convergence of $H$, $\Delta H$ and boundary values and first derivatives gives the claimed matching of normal derivatives by Green's identity. The limiting exterior function is smooth to the sphere in the applications because both its Dirichlet and Laplacian traces are finite harmonic sums. Its Laplacian and the lower jets determine the remaining second derivatives. This proves the rule.

## Spatial curl test

Choose arbitrary observation times. Write $R_0,\alpha,b_0,b_1,b_2$ for subsequential spatial limits after dividing $R,a,b,d_t,d_{tt}$ by $M$. The tensor $R_0$ is a flat conformal Killing tensor in radial gauge:
$$
 L(v^T R_0 v)=(\alpha\cdot v)|v|^2,\qquad R_0[x,x]=0.
$$
It has no constant part or quadratic Killing projection. Only two types remain:
* a quadratic tensor with $\alpha$ a linear infinitesimal rotation;
* a quartic tensor with $\alpha$ cubic and tangent, of angular gradient type two.

Here is a verification. The trace-free part is a polynomial of degree at most four by the null-cone proof in Envelope's jet lemma. The trace part in radial gauge is homogeneous degree by degree and polynomial by smoothness at zero. For a homogeneous term of degree $j\ge2$, comparison of coefficients linear in $w$ at $v=x+w$, differentiating $x^T R_0 x=0$ in position as well, gives
$$
 2(j-1)R_0 x=r^2\alpha .
$$
At degree two $\alpha$ is linear with $x\cdot\alpha=0$. At degree four the trace-free solution space has dimension at most five: on the complex null parametrization $v=(1,\lambda,\lambda^2)$ in the coordinates of Envelope's lemma, the invariant quartic in $x_2-\lambda x_1,x_3-\lambda x_2$ must have constant coefficients, since any positive top coefficient degree would force degree above four in $\lambda$. Five independent representatives in radial gauge are
$$
 (r^2 v-2(x\cdot v)x)^T A(r^2 v-2(x\cdot v)x)
 -r^2(x^TAx)|v|^2,
$$
where $A$ runs over trace-free constant symmetric matrices. Direct differentiation gives $\alpha=-6r^2 A x+6x(x^T A x)$, as claimed.

Consider the vector $\nabla\times(K_b\nabla U)/M$ on the exterior. It is biharmonic there by the vacuum calculation of [QUADRATIC.md](QUADRATIC.md), and is $O(r^{-2})$ with Laplacian $O(r^{-4})$ since the degree-two angular tensor annihilates the monopole and the dipole is zero. The spatial curl of (1) and the trace regularity prescribe exterior jets up to order two by those of the negative of
$$
 \nabla\times\left[b_1+\sum_{j=2,4}\left(1-\frac{2j-3}{(2j-2)r}\right)\alpha_j\right]. \tag{3}
$$
Indeed $R_{0,j}\nabla U_e=\alpha_j/((2j-2)r)$ and $V_e=1-1/r$. The product $cd$ costs $o(M)$. The exterior comparison uses only the Newton derivatives through order four at the actual surface, which agree with interior derivatives there. Thus the limiting jets of (3) admit a decaying exterior match by the rule above.

Use $P_l,T_l$ for the radial and surface-gradient pair, and the rotated surface gradient, respectively. By the polynomial table of Envelope the odd fields $b_i$ contain only
$$
 P_0:r,r^3;\qquad P_2:r(2,1),r^3(2,-1);\qquad T_1:r,r^3.
$$
Here the entries for $P_2$ are radial and surface-gradient coefficients. The rotation at degree one is absent from $b_0$. In (3), the $T_1$ vector before taking curl gives a $P_1$ curl with radial powers $1,r^2,r^{-1}$. The radial coefficient of the curl of $f(r) n\times\nabla_S Y_l$ is $-l(l+1)f(r)/r$. The only exterior $P_1$ power allowed is $r^{-3}$: its Cartesian scalar degrees are zero and two, and the slower biharmonic powers are forbidden. Three matched derivatives in addition to the value of the radial coefficient follow from the two-jet match, since for a divergence-free pair $(u,v)$ one has $(r^2u)'=l(l+1)rv$ on both sides. The exterior limit is divergence free by distributional convergence. The four distinct powers have independent jets of orders zero through three at one by Vandermonde. Thus $\alpha_2=0$ and the rotated terms of $b_1$ vanish.

The remaining $T_2$ curl has powers $r^2,r$ from the $P_2$ terms. Indeed the coefficient of the rotated gradient from a pair $(u,v)$ is $((rv)'-u)/r$. The only allowed exterior power is $r^{-3}$ since the Cartesian scalar degree is two. Matching the two-jets excludes all three powers, hence $\alpha_4=0$ and the degree-three $P_2$ term of $b_1$ vanishes. The Cartesian degree assertions follow from $nY_l$, $\nabla_S Y_l$ decomposing into scalar degrees $l\pm1$ and $n\times\nabla_S Y_l$ into scalar degree $l$. Projection onto these vector types commutes with rotations and so preserves the indicated radial-power restrictions.

Now $\alpha=0$ implies $R_0=0$ by the quadratic Killing classification and the chosen projection. Since times were arbitrary, $R,a=o(M)$ uniformly through the spatial orders needed below by interpolation. Also $a_t=o(M)$ through order two, by time interpolation using $a_{tt}=O(M)$. For interpolation one can first work on fixed compact interior subballs with one-sided time differences at the endpoints, then take the limit to the surface by the uniform higher spatial bounds.

## Temporal test

Use the first two equations of (1) again. Since $a_t=o(M)$, the limit $b_0$ satisfies
$$
 2 L^2(b_0\cdot v)=-(\nabla c_0\cdot v)|v|^2
$$
where $c_0$ is the normalized limit of $c$ from (2). In particular the cubic $T_1$ term is absent: its scalar $c_0$ is zero by (2), and $L^2$ has no cubic kernel. Equivalently compare rotated components of the vector coefficient after division by $|v|^2$. Equivariance including reflection separates this type. Write the remaining radial component as $A r+B r^3$ separately in degrees zero and two. These coefficients specify all of $b_0$. Equation (2) gives $c_0=-6 B r^2$ with the same scalar angular factor suppressed.

Differentiate the third equation of (1) and use the fourth equation. Now the exterior scalar
$$
 \frac{x\cdot[K_b\nabla U_t+\nabla(Wx\cdot\nabla U)]}{M}
$$
is biharmonic and decays at least as $r^{-2}$ with Laplacian $O(r^{-4})$. Indeed $x$ kills the angular quadratic part, $x\cdot K(t,0)\nabla U_t$ is biharmonic by a single affine multiplier on a harmonic function, and the other term is harmonic by rotation and dilation. The mass and dipole terms do not contribute. Its two-jets match those of the negative of the radial component below multiplied by $r$:
$$
 b_2+(D b_0+(D b_0)^T+c_0\mathrm{Id})\nabla U_e
       +\nabla(b_0\cdot\nabla U_e)-V_e\nabla c_0-c_0\nabla U_e . \tag{4}
$$
Here $D b_0$ denotes the spatial Jacobian. The estimates above dispose of the remaining terms through two derivatives; the exterior Newton jets used are continuous by hypothesis. The scalar exterior admissibility rule divided by $r$ permits no degree zero and only $r^{-4}$ in degree two.

For clarity about time limits, extract a subsequence of the functions $b/M$ and $d_t/M$ converging uniformly in time on compact interior subballs through spatial order four. This follows from the derivative bounds and Arzelà–Ascoli. Their time derivatives converge distributionally on the open interval. In these limits the coefficients $A,B$ are $C^1$ with bounded distributional second derivatives. Their second derivatives are precisely the radial coefficients of $d_{tt}/M$ in the time-distribution limit. Indeed subtracting $W x$ affects no radial term. One may define all coefficients by fixed linear readings on an interior ball extracting the polynomial from the finite-dimensional table, such as its Taylor terms there. Thus all linear relations on the limit triples valid at arbitrary sequences of observation times hold with residual tending uniformly to zero for these readings, and pass to distributions. In particular the type-two coefficient $B$ has $B'=0$ by the spatial curl test on $b_1$.

The radial component of (4) has the form
$$
 A r^{-2}-5B+(12B+A'')r+B''r^3 .
$$
Indeed a radial term $f$ gives $3f'/r^2-2f/r^3$ before adding $-V_e\partial_r c_0$ and the acceleration. In degree zero the value, first and second derivatives vanish at one. Thus $B''=-A$, $A''=5A-12B$ and $A=B$. This forces $A=B=0$ in distributions, hence everywhere. In degree two $B''=0$. Adding a multiple $C r^{-4}$ for the exterior term gives
$$
 6A+20C=0,\qquad -2A+12B+A''-4C=0,\qquad
 A+7B+A''+C=0 .
$$
These imply $C=-3A/10$ and $3A/2=5B$, so $A$ is constant too. Substitution gives $A=B=0$. The unknown $C$ is eliminated algebraically and requires no separate compactness.

Consequently $b/M$ tends to zero, as does $d_t/M$ since its rotated part was already eliminated. At arbitrary observation times (4) now forces the radial terms of $b_2$ to vanish by the three jet conditions with $A=B=0$. Its cubic and linear rotated parts vanish by interpolation of the corresponding coefficients of $d_t/M$ only if a further time derivative is available. There is a simpler direct test. Use the **vector** exterior function before contraction with $x$,
$$
 [K_b\nabla U_t+\nabla(Wx\cdot\nabla U)]/M.
$$
It is biharmonic by the same Killing calculation as for (3) and obeys the same decay. Its matching jets are now those of $-b_2$. The scalar Cartesian components of a $T_1$ mode admit only $r^{-2}$ in the exterior. Its two interior powers $r,r^3$ cannot match through order two unless both vanish. Thus $b_2=0$ as well. This contradicts the supremum definition of $M$, proving the local proposition.

## Consequences and limitations

On overlapping unit intervals satisfying the smallness assumption, the radial and temporal gauge choices agree up to a positive constant, since a residual gauge is constant on radial segments and has zero temporal logarithmic derivative at zero. Hence the exact integrals can be glued on the forward ray. [QUADRATIC.md](QUADRATIC.md) gives rigid rotation of the field. In particular for periodic phase solutions of bounded period the local smallness at the initial slice suffices: apply the fixed-interval statement once through the period and extend the integral by matching gauges on overlaps (take the fixed interval longer than the period by one). The same reasoning works for periodic geometry if it is the geometry, not necessarily the full phase law, that repeats. For general all-future confined solutions the argument as given does not establish the required uniform geometric restart assumption from a small launch alone. There is no inference for arbitrary velocity surfaces. No step constructs a nonrigid solution.

## Upgrade to local rigidity and global restart from one launch

The restart restriction in the preceding paragraph can be removed. Here is the additional argument.

On the fixed interval we have proved
$$
 K=A+X^T C X,\quad d=W x,
$$
with constant coefficients. Here $A$ now denotes the constant term of the rescaled metric, not the determinant-one metric. The vacuum continuation of [QUADRATIC.md](QUADRATIC.md) applies at each time, without any use of periodicity since these coefficients are already constant. Thus
$$
 \nabla\times(K\nabla U)=0,\qquad K\nabla U_t=-\nabla((Wx)\cdot\nabla U) \tag{5}
$$
globally. If $W=0$, the field is stationary. Otherwise write $(Wx)\cdot\nabla=\omega\partial_\phi$ in coordinates about its axis. If $A=\lambda\mathrm{Id}$, dot (5) with $x$ and use decay at infinity as in QUADRATIC.md. The field rotates with speed $\omega/\lambda$.

Suppose $A$ is not scalar. The exterior harmonic expansion of $U$ is a sum of $H_l(x)/r^{2l+1}$ for homogeneous harmonic polynomials $H_l$ of degree $l$. Apply $x\cdot$ to the second relation of (5). For a fixed power $r^{-l-1}$ the right side has only angular degree $l$, whereas the left has angular polynomial on the unit sphere
$$
 (A n)\cdot\nabla \dot H_l(n) -(2l+1)(n^T A n)\dot H_l(n).
$$
The highest angular degree $l+2$ in the product cannot vanish unless $\dot H_l=0$. Indeed vanishing would make the homogeneous product divisible by $r^2$ by harmonic decomposition. This irreducible quadratic divides neither the nonscalar quadratic nor a nonzero harmonic. Hence $U_t=0$ in the far exterior and $U$ there is axisymmetric about $W$.

Apply the two angular tests in QUADRATIC.md to this far exterior potential, with $b=0$ in (4) of that note. The same arguments apply on $r>R_0$ with $R_0$ fixed above all supports. For type two, $G_R=0$ and decay at fixed $z$ again give $G=0$ and $cH=0$. For type one the comparison at infinity on the positive axis gives $a=0$, and $(R^3 cH)_R=0$ implies $cH=0$ by letting $R\to\infty$ at fixed $z$. Indeed $H=zp-q=O(r^{-4})$ there by cancellation of the monopole and absence of a dipole. Thus any nonaxisymmetric tensor component would force radiality of the exterior potential. For a radial exterior potential its monopole and the identity $\nabla\times(K\nabla U)=0$ require $A$ scalar, since $X^T C X$ annihilates its gradient and $x\times A x$ cannot vanish identically for nonscalar $A$. We conclude that both $A,C$ are axisymmetric.

In this case the azimuthal eigenvalue is $k=A_{11}+C_{11}z^2+C_{33}R^2$. Let $K_m$ be the symmetric meridional two-by-two block in the orthonormal frame $(e_R,e_z)$. For any nonzero azimuthal frequency $j$, on the open set where its potential coefficient is nonzero the azimuthal equation gives
$$
 u_j(t,R,z)=f_j(R,z)\exp(-ij\omega t/k(R,z)),
$$
with a shift of time origin allowed. In particular $k\ne0$ there. The meridional equation in (5) then gives
$$
 (K_m-k\mathrm{Id})\nabla_{R,z} u_j
 =u_j\nabla_{R,z} k .
$$
Indeed $K_m\nabla(u_j/k)=\nabla u_j$ and $K_m\nabla k$ appears on expanding; before simplification the right side is $u_j K_m\nabla k/k$. Comparing the coefficients linear in $t$ after removing the exponential gives $(K_m-k\mathrm{Id})\nabla k=0$, which justifies the displayed simplification. Taking the scalar product with $\nabla k$ now forces $\nabla k=0$ by symmetry. Thus any nonaxisymmetric mode would make $k$ constant as a polynomial, so $C=0$, which again contradicts a nonscalar $A$ by the exterior monopole at leading order. All modes are therefore axisymmetric, and (5) gives stationarity. We have shown that on the original fixed interval every moving field has scalar $A$ and the exact speed $\omega/\lambda$.

To continue assume the regularity and inversion symmetry on the whole forward ray. Choose the fixed local interval to have length one. In the stationary case (5) gives $(Wx)\cdot\nabla U=0$ by decay, so $V_t=0$. In the moving case $V_t=\lambda U_t$ on $D(t)$. In fact $V=\lambda U+\mathrm{const}$ there by radial integration from zero, since $Kx=\lambda x$, and the constant is fixed in time. Thus the defining metric and linear velocity coefficient are fixed and the scalar coefficient is either fixed or directly a rotated scalar. The determinant-one geometry stays uniformly small in the initial norms. To spell this out, the spatial domain is the support interior of the rotated density. The polynomial gives center $K^{-1}d$ and squared-radius numerator $d^T K^{-1}d-2V$, normalized by the scalar factor $(\det K)^{-1/3}$. The fixed polynomial terms stay uniformly close to their stellar counterparts on a common ball. The rotated scalar is close on the rotated domain by radiality of the reference. These estimates use the original coefficients and an isometry only. For the phase supremum use conservation of $E$ in the stationary case and $E-(\omega/\lambda)L_z$ in the moving case. More directly, the initial law is uniformly close on its positive set to $a_*[-I]_+^k$, with the above normalization and $I$ negative on that set. The error is unchanged there by transport, and both vanish elsewhere on the spatial domain. This controls the phase supremum against the star also across the edge by the uniform geometry and the shrinking error of the domain. No long-time phase derivative bound is needed.

Consequently at overlapping half-unit restarts the same smallness threshold is available if the original distance was sufficiently small. The exact defining polynomials at successive restarts agree on overlaps up to one positive **constant**: proportionality follows from their common velocity ellipsoid, and the transport identity on open fibers makes the logarithmic time and space derivatives of the ratio zero. After gluing, $K,d$ are the original fixed polynomials, so the preceding bounds have no cumulative loss. If $A$ is nonscalar the field remains static, and if it is scalar the same rigid rotation equation holds even on stationary portions. This proves the forward-ray assertion from initial smallness alone.
