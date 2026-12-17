# Can an interior rotor change shape while fast particles pass through?

16 December 2026. Independent notes on [the rotor ansatz](../../notes/ROTOR.md). These arguments apply to prescribed smooth potentials, hence also to the specified part of a self-consistent solution. They require an open set of fast particles carrying the same local velocity polynomial at each point in a ball. They do not classify general Vlasov laws.

## Rigidity of a quadratic transit invariant

Let $U(t,x)$ be smooth on a connected time interval times a ball centered at zero. Assume on a fixed radial collar $a<|x|<b$ in the ball that $U$ has time-independent radial gradient $\nu(r)x$ sufficiently close in $C^1$ there to the stellar gradient. Take the collar strictly inside the original Lane–Emden star. Assume that
$$
 I=\tfrac12 v^T K(t,x)v+B(t,x)\cdot v+C(t,x),\qquad K=K^T,
$$
is a smooth first integral of $\dot x=v$, $\dot v=-\nabla U$ for an open nonempty set of velocities at each $(t,x)$. For example, this holds if on a spacetime region of transiting particles the phase law is a fixed function of $I$ with nonvanishing derivative. The open velocity sets can shrink with the perturbation. A single smooth choice of coefficients on the whole ball is essential.

Then for a constant skew matrix $S$ and a constant $\alpha$ one has
$$
 B=Sx,\qquad Kx=\alpha x,\qquad
 C=\alpha U+c(t),\qquad
 \alpha U_t+c'(t)=(Sx)\cdot\nabla U .
$$
In particular, if $\alpha\ne0$, the field on this ball is carried by a single rigid rotation. Outside the ball a static spherical continuation preserves this assertion. The pure angular case $\alpha=0$ cannot give the nontrivial radial velocity slope of the star at the center.

### Proof

At every $(t,x)$, equate powers of $v$ by polynomial uniqueness on an open set. Writing $DB$ for the Jacobian with components $\partial_jB_i$ gives
$$
 (v\cdot\nabla)K[v,v]=0,\quad
 K_t=-(DB+DB^T),\quad
 \nabla C=K\nabla U-B_t,\quad
 C_t=B\cdot\nabla U .
$$
Here $K[v,v]=v^TKv$. Both $K$ and $B$ are at most quadratic in $x$. For the first assertion fix a base point and take the third homogeneous Taylor term $P(y,v)$ of $K[v,v]$ in the displacement $y$. The equation differentiated twice gives $(v\cdot\partial_y)P=0$. Thus $P(y,v)=P(y-v,v)$, which at $v=y+\epsilon z$ is $O(\epsilon^3)$. The left side has degree at most two in $\epsilon$, hence vanishes identically. For $B$, differentiation in time of the first equation gives $(v\cdot\nabla)^2(B\cdot v)=0$. The third homogeneous term $Q(y,v)$ of $B\cdot v$ therefore satisfies
$$
 Q(y,v)=Q(y-v,v)+(v\cdot\partial_y)Q(y-v,v).
$$
At $v=y+\epsilon z$ the right side is $O(\epsilon^2)$, whereas the left is affine. This proves the degree claims at every base point.

Write $B=B_0+B_1+B_2$ in homogeneous degrees. On the collar differentiate the gradient equation in time and use the scalar equation to get
$$
 B_{tt}+\nu(DB\,x+2DB^Tx+B)+\frac{\nu'}r x(B\cdot x)=0 .
$$
The operator in parentheses on a homogeneous component of degree $d$ is
$(d-1)B_d+2\nabla(B_d\cdot x)$. On $x=rn$, $|n|=1$, its radial component is $(3d+1)r^d B_d(n)\cdot n$.

The radial functions $1,r^2,\nu,r^2\nu$ are independent on this collar. To see this first for the star, use analyticity on $0<r<R$ of the positive Lane–Emden interior. A dependence would make $\nu$ a ratio of polynomials of degree at most one in $r^2$. Cancel common factors. Its finite limit at $R$ excludes a remaining denominator zero there. Then $3\nu+r\nu'=4\pi\rho_*$ has numerator of degree at most two in $r^2$ over the squared denominator. It cannot vanish to order greater than two at $R$, whereas $\rho_*\asymp (R-r)^{k+3/2}$ there, with $k>1$. The contradiction proves independence. It persists under small changes by a nonsingular four-point evaluation matrix. Also $4\nu+r\nu'$ and $7\nu+r\nu'$ are nonconstant on the collar, by strict decrease of the stellar density and of $\nu_*$, again stable by two-point evaluation. Finally $\nu'\not\equiv0$ and $(r^3\nu)'\not\equiv0$ there.

Take the even part of the vector equation in $x$ and project onto the plane perpendicular to $n$. The equation combines $1,r^2,\nu,r^2\nu$, so each coefficient vanishes. In particular $(B_0)_T=0$ for every $n$, forcing $B_0=0$, and the tangential projection of $B_2+2\nabla(B_2\cdot x)$ vanishes. The radial equation now has coefficient $7\nu+r\nu'$ on $B_2(n)\cdot n$ after division by $r^2$, so $B_2\cdot x=0$. The tangential equation gives $B_2=0$. The odd radial equation similarly gives $B_1\cdot x=0$ using $4\nu+r\nu'$, hence $B_1=S(t)x$ with $S$ skew. These are polynomial identities on the ball. It follows that $K_t=0$.

Write $K=K_0+K_1+K_2$ in homogeneous degrees. Taking $v=x$ in the first transport equation gives $x^TK_d(x)x=0$ for $d>0$. Also $K_2(x)x=0$, since $K_2(x)[v,v]=K_2(x-v)[v,v]$ has no linear term at $v=x$. On the collar the radial equation for $C$ therefore integrates to
$$
 C=U_0(r)n^TK_0 n+c_0(t,n),\qquad U_0'(r)=r\nu(r).
$$
The tangential component of the gradient equation, multiplied by $r$, becomes
$$
 2U_0(K_0 n)_T+\nabla_{S^2}c_0
   =r^2\nu(K_0 n)_T+r^3\nu K_1(n)n-r^2 S'(t)n .
$$
Differentiate in $r$ and separate parity in $n$. The even part gives $K_1(n)n=0$. The odd part gives $r^2\nu'(K_0 n)_T=2r S'(t)n$. At each eigenvector of $K_0$ the left side is zero, so $S'=0$. Consequently $K_0=\alpha\,\mathrm{Id}$. Thus $Kx=\alpha x$ on the whole ball. Contracting $\nabla C=K\nabla U$ with $x$ and using continuity at zero gives $C=\alpha U+c(t)$. The last equation now proves the claim. In particular $U(t,x)-U(t,0)$ equals its value at a reference time evaluated at the rotated point $\exp((t-t_0)S/\alpha)x$.

### The skew derivative cannot be canceled by the tensor

In fact $K_1=0$. The condition $K_1(x)x=0$ makes its coefficient tensor skew in its last two slots and the symmetry of $K$ makes it symmetric in the first two. Interchanging these indices successively gives the tensor equal to its negative. At a launch with $f=H(I)$ on a fixed sphere of central velocities $|v|=v_0>0$ strictly inside the star and in its neighborhood, one therefore has
$$
 \nabla_v f(0,v)=H'(I)\alpha v,\qquad
 \nabla_x f(0,v)=H'(I)(\alpha\nabla U(0)+S^T v).
$$
The argument $I$ is the same on the whole sphere. If these launches converge in phase $C^1$ to the star, then $H'(I)\alpha$ tends to the nonzero stellar energy derivative there. Subtracting the spatial derivatives at $v$ and $-v$ forces $S/\alpha\to0$. Thus a fixed nonzero pattern frequency is incompatible with this ansatz even when a different full quadratic tensor is allowed at every tolerance.

This statement concerns the actual phase law on the indicated central velocities. Additional populations with large derivatives there, a general time-dependent phase law, or a first integral available only on a disconnected collection of spatial regions are outside it.

## A self-consistent rigidity statement without any spherical collar

Here the phase hypothesis is stronger. The shape and time dependence of the force are arbitrary. Fix a phase box containing the stellar support in its interior. Consider a classical VP solution with zero linear and angular momentum. Suppose on a time neighborhood of launch the support is in this box, the positive spatial region is connected, and the entire law has the form
$$
 f(t,x,v)=H(I(t,x,v)),\qquad I=\tfrac12 v^T K(t,x)v+B(t,x)\cdot v+C(t,x).
$$
The equality is required for every velocity at each occupied position. Use one $C^1$ profile $H$ independent of time and position. The coefficients are smooth on the open occupied spatial region in spacetime, with $K$ symmetric positive definite. It suffices that at every occupied position a nonempty open velocity set has $H'(I)\ne0$, automatic for a nonzero compact velocity fiber of this form. Thus the polynomial transport equations above hold there. Coefficients and the profile may vary between solutions.

**Claim.** There is a threshold depending on the star and box such that every such solution with $f(0)$ closer than the threshold to the star in Cartesian phase $C^1$ is stationary. There is no hypothesis of smallness of its future derivatives. Multiple independently adjusted populations are outside this claim.

### Proof

First prove that $B=0$ at every instant satisfying the assumptions and sufficiently close in phase $C^1$. Otherwise take a sequence of instants with distance to the star tending to zero and $B\ne0$. By connectedness and the local polynomial argument, $K,B$ at each instant are polynomials in $x$ of degree at most two on the entire occupied spatial domain. Use their polynomial extensions when taking coefficient norms. Their time derivatives near any fixed compact interior ball about zero are the derivatives of those polynomials, as follows by evaluation at finitely many fixed interpolation points. In particular $B_2(x)\cdot x=0$ for the homogeneous quadratic part, by $(v\cdot\nabla)^2(B\cdot v)=0$. The same holds for its time derivatives.

Rescale each integral by a positive constant, fixed throughout its time neighborhood, to make the joint coefficient norm of $K,B$ equal to one. This merely rescales the argument of $H$. Pass to a coefficient limit. On the open occupied stellar region, $\nabla_v f$ tends to $G'(E_*)v$, whereas $\nabla_v f$ is always parallel to $K v+B$. Thus at fixed interior $x$ the limiting affine function of $v$ is parallel to $v$ for every $v$ in an open ball. Its constant part is zero and its linear part scalar. Polynomial continuation extends this to all $x$. The first transport equation makes the scalar constant, and positivity and normalization make it strictly positive. By another time-independent normalization we can suppose $K\to\mathrm{Id}$ and $B\to0$ in coefficients.

Let $\beta>0$ be the coefficient norm of $B$ after this normalization, and pass to a subsequence with $B/\beta\to b$, of norm one. Velocity reflection about $-K^{-1}B$ gives the exact current $J=-\rho K^{-1}B$ at occupied points. Consequently $J/\beta\to-\rho_* b$ in spatial $L^2$ and $L^1$ by the common box and uniform convergence of density. In particular
$$
 \int \rho_* b\,dx=0,\qquad \int \rho_* x\times b\,dx=0 .
$$
By Poisson and continuity,
$$
 \nabla U_t/\beta=-4\pi\nabla\Delta^{-1}\operatorname{div}(J/\beta)
       \longrightarrow \nabla W,\qquad
 \Delta W=\operatorname{div}(4\pi\rho_* b).
$$
Here the convergence is in $L^2$ by the bounded Fourier multiplier. Likewise $\nabla^2 U\to\nabla^2 U_*$ in $L^2$, and $\nabla U\to\nabla U_*$ locally uniformly by the Newton integral.

The differentiated gradient equation gives
$$
 B_{tt}=K\nabla U_t-(DB+DB^T)\nabla U-\nabla(B\cdot\nabla U).
$$
After division by $\beta$ the right side converges in $L^2$ on interior compact balls. A limit $P$ of the polynomials $B_{tt}/\beta$ therefore exists in coefficients, since the space has finite dimension. No time derivative bound has been imposed. With $\nu(r)=U_*'(r)/r$ we have on the whole open stellar ball
$$
 \nabla W=P+\nu(Db\,x+2Db^Tx+b)+\frac{\nu'}r (b\cdot x)x ,
 \qquad P_2(x)\cdot x=0 .
$$
The identity may first be taken distributionally. Its right side is smooth inside the star.

The even vector part is a gradient. Its contribution from $P_0$ and $b_0$ is already $\nabla(P_0\cdot x+\nu b_0\cdot x)$. Thus $P_2+\nu b_2$ is both a gradient and tangent to every centered sphere by $b_2\cdot x=0$. Its primitive is constant on rays, hence constant by continuity at zero. Since $\nu$ is nonconstant and $P_2,b_2$ are homogeneous, $b_2=0$.

Write $b_1=T x$, $n=x/r$. Taking the divergence of the odd vector part and using $4\pi\rho_*=3\nu+r\nu'$ yields
$$
 0=\operatorname{div}P_1+(\nu-r\nu')\operatorname{tr}T
                  +4r\nu' n^TT n .
$$
Indeed the vector terms from $b_1$ are $2\nu(T+T^T)x+(\nu'/r)(x^TTx)x$. The anisotropic part forces the symmetric part of $T$ to be $\lambda\mathrm{Id}$. The remaining relation reads $\operatorname{div}P_1+\lambda(3\nu+r\nu')=0$. The stellar density is nonconstant, so $\lambda=0$. We have $b=b_0+Sx$ for a skew matrix $S$. Vanishing total current and spin force both parts to vanish, since the stellar mass and inertia tensor are strictly positive. This contradicts the coefficient norm one.

Finally take an initial error strictly below the resulting threshold. Phase $C^1$ continuity keeps the solution inside it on a short time interval. Then $B=0$ throughout this interval, and $K_t=C_t=0$ on occupied points. Hence $f_t=0$ there, and also at zero values by nonnegativity on an open time interval. The launch is a steady solution, which persists by classical uniqueness.

The proof only uses convergence and normalization at single instants and the stated law on an arbitrarily short open time interval around them. It excludes a slow rigid rotor in this single-population class just as it excludes a shape change. A compensating spin carried separately by independent populations invalidates the current formula, so this argument does not exclude the proposed rotor.
