# Loss of smoothness at a grazing stellar orbit

This is an obstruction to a smooth forward theory, not to convergence of the force. We use only characteristics and radial Poisson with the normalization of [Slow band, §1](../../../slow_band/paper/main.tex).

## Statement

Write $s=\psi(r)=e_0-U_*(r)$ and $R=\psi^{-1}(0)$, with $f_*=a_*(s-|v|^2/2)_+^k$. Suppose $1<k<7/2$, $k\ne3/2,5/2$. Set
$$
 \alpha=k+5/2,\quad \nu=\alpha+1/2=k+3,\quad N=\lceil\nu\rceil .
$$
Consider smoothness up to the occupied side of the cutoff of the positive root $H=(f/a_*)^{1/k}$. Near a fixed unit direction $n$ allow **any** change
$$
 x=r(y)n,\qquad v=b(y)+A(y)\xi
$$
at the time tested. Here $y\ge0$ is inward depth, $r(0)=R$, $r$ is $C^1$ with $r'(0)<0$, and $b,A$ are continuous to zero with $A(0)$ invertible. These functions can be chosen afresh at each time. We ask whether $H$ from the positive side extends smoothly in $(y,\xi)$ near $(0,-A(0)^{-1}b(0))$. Even a $C^{2N+5}$ extension fails in the examples below.

There are arbitrarily small launches in phase $C^1$, also small in every fixed finite smooth root norm in initial depth $s$ on a collar, with exactly the stellar positivity set, mass, center, linear momentum and zero spin, for which the following hold.

1. The force stays stellar forever and the phase support remains exactly stellar. Every sufficiently small positive time and intervals at arbitrarily large times fail the extension test. A chart-independent scalar observable differentiated $N$ times in stellar depth diverges like a nonzero multiple of $s^{\nu-N}$ for $\nu$ nonintegral and $\log(1/s)$ for $\nu$ integral. Its coefficient grows linearly in the number of completed radial cycles at fixed offset from each surface turn.
2. One can arrange a nonzero initial time derivative of the force instead. The extension still fails at every sufficiently small positive time. For this variant we make no assertion of future confinement beyond the short comparison interval.

These examples have spherical density but allow nonspherical phase laws. The calculation leaves open lower regularity, nonlinear velocity charts, prescribed singular expansions, and exclusively spherical phase data.

## Launch and transport

Choose a fixed unit vector $e$ perpendicular to $n$ and a smooth radial function $\chi$ identically one near $R$, zero near zero, with a compensating interior bump. Launch
$$
 f^0=f_*\big[1+\epsilon\chi(r)(e\times x/r)\cdot v\big].
$$
The bracket is positive on the compact support for sufficiently small $|\epsilon|>0$. On the collar the root is $(s-|v|^2/2)(1+\epsilon(e\times n)\cdot v)^{1/k}$, smooth in the indicated variables. By isotropy the added linear momentum density is a radial multiple of $e\times x/r$, giving zero total. The added spin is a multiple of
$$
 \epsilon e\int_0^R r^3\chi(r)\int |v|^2 f_*(r,v)\,dv\,dr ,
$$
so a single interior bump suffices to annul it. Energy also stays unchanged by oddness.

Under any spherical force the addition transports as $e\cdot(x\times v)$ times a spherical function, hence produces zero density by tangential oddness. For this datum the force therefore stays stellar by direct substitution, and conservation of stellar energy keeps the whole positivity set fixed. At $x=rn$ write $p_t(r,v)$ for the past radius at time zero of the current state $(rn,v)$. Wherever that radius lies in the outer plateau of $\chi$,
$$
 H=(s-|v|^2/2)\left(1+\epsilon\frac r{p_t(r,v)}(e\times n)\cdot v\right)^{1/k}.
$$
In particular
$$
 H(r,0)=s,\qquad |\nabla_v H(r,0)|^2=\frac{\epsilon^2}{k^2}s^2 W_t(s)^2,
 \qquad W_t(s)=\frac{r(s)}{p_t(r(s),0)} ,
$$
where from here on $r(s)$ denotes $\psi^{-1}(s)$. These identities only need a neighborhood of $v=0$ at each $s>0$.

## Recovering the scalar reading in an unknown chart

Suppose there is a $C^{2N+5}$ extension $h(y,\xi)$. Its value, gradient and Hessian in velocity at the edge are $0,0,-A(0)^TA(0)$ respectively. For the Hessian, take centered second differences at $-A(y)^{-1}b(y)$ with increments $\sqrt{s}\eta$, divided by $s$ for any sufficiently small fixed direction $\eta$. The bracket tends uniformly to one. First differences give the gradient. Strict concavity then identifies the local positive component with the entire shrinking occupied ellipsoid, since the extension is zero on its boundary.

Let $c(y)$ and $D(y)$ be the centroid and covariance of uniform volume in this ellipsoid. Both extend $C^{N+1}$ to $y=0$. Indeed solve $h_\xi=0$ for the critical point, with critical value $m(y)$. Taylor's integral formula there and the positive square root of the negative averaged Hessian give a $C^{2N+3}$ change with $h=m(y)-|z|^2$. In normalized moments the common factor $m^{3/2}$ cancels. Integrate the inverse map's monomials times its Jacobian on $z=\sqrt m\,u$, $|u|<1$. The resulting functions of $(y,\sqrt m)$ are $C^{2N+2}$ and even in the second variable, with a nonzero denominator at zero. Each differentiation in $m$ costs at most two derivatives by $g'(a)/a=\int_0^1 g''(ta)dt$ for even $g$. This proves the claim.

Now $c=-A^{-1}b$, $s=h(y,c)$ and $D=(2s/5)A^{-1}A^{-T}$ by the ball moment. Hence $s$ is $C^{N+1}$ with nonzero derivative and
$$
 W_t^2=\frac{5 k^2}{2\epsilon^2}\left(\frac{h_\xi(y,c)}s\right)^T
 \frac{D}{s}\left(\frac{h_\xi(y,c)}s\right)
$$
using column gradients. Each quotient is $C^N$ by simple division at a simple zero. Thus $W_t$ would be $C^N$ in $s$, since it has a positive limit.

## The radial travel time

Put $a(s)=-r'(s)$, and let $M(s)$ be enclosed mass at $r(s)$, $M_*=M(0)$. Integrating the stellar velocity law gives density $C s^{\alpha-1}$ with $C>0$. Hence
$$
 a=r^2/M,\qquad M'=-4\pi C s^{\alpha-1}r^2 a .
$$
Write $r_K=(1/R+s/M_*)^{-1}$ and $a_K=r_K^2/M_*$. Then
$$
 M=M_*-B s^\alpha+O_*(s^{\alpha+1}),\qquad
 r=r_K+O_*(s^{\alpha+1}),\qquad
 a=a_K+D s^\alpha+O_*(s^{\alpha+1}),
$$
with $B=4\pi C R^2 a(0)/\alpha$, $D=R^2 B/M_*^2>0$. The star on the remainder permits $j$ ordinary derivatives at cost $s^{-j}$ up to $N$. Indeed iterating $s\partial_s$ in the equations first gives bounded iterates and $O_*(s)$ variations of $r,M$. Integrate the mass equation. The difference $(1/r-1/r_K)'=1/M-1/M_*$ then gives the radius remainder. Algebra gives the last expansion. Bounded iterates through each finite order imply the ordinary estimates by the falling factorial identity.

For fixed small $q>0$ the time from rest at $r(s)$ to $r(q)$ is
$$
 T(s,q)=2^{-1/2}\int_0^{q-s}a(s+u)u^{-1/2}\,du .
$$
At fixed positive $q$ all upper endpoint terms are smooth. Through order $N-1$ derivatives are continuous to $s=0$ by dominated convergence. At order $N$ the sole divergent term is
$$
 \partial_s^N T(s,q)\sim L\,P(s),\quad
 P(s)=\begin{cases}s^{\nu-N}&\nu<N,\\ \log(1/s)&\nu=N,\end{cases}
$$
$$
 L=2^{-1/2}D\prod_{j=0}^{N-1}(\alpha-j)
 \begin{cases}
 \displaystyle\int_0^\infty (1+x)^{\alpha-N}x^{-1/2}\,dx &\nu<N,\\
 1 &\nu=N.
 \end{cases}
$$
Indeed substitute $u=sx$ in the leading derivative. The logarithmic case follows by subtracting $1/x$ at infinity. The remainder is integrable since $\alpha+1-N>-1/2$. The bounds hold locally uniformly for $q>0$, and derivatives involving a $q$ derivative are smooth. The product never vanishes at the stated indices. The center time $T_c(s)$ has the same singular coefficient, because its difference from $T(s,q)$ is the smooth integral of $[2(\psi(r)-s)]^{-1/2}$ over $0\le r\le r(q)$.

Fix $t=2m T_c(0)+\tau$, $m=0,1,\ldots$, with $\tau>0$ small enough to remain in the outer plateau on the inward leg. Passage through zero on the physical diameter and reflection in radius give
$$
 2mT_c(s)+T(s,q(s))=t,\qquad p_t(r(s),0)=r(q(s)).
$$
For each fixed $m,\tau$ this holds for all sufficiently small $s>0$ by continuity. With $q_0=q(0)>0$, $T_q(0,q_0)>0$, implicit differentiation gives bounded derivatives through $N-1$ and
$$
 q^{(N)}(s)\sim-\frac{(2m+1)L}{T_q(0,q_0)} P(s).
$$
Since $r^{(N)}(s)=O(1+s^{\alpha+1-N})=o(P(s))$, it follows that
$$
 W_t^{(N)}(s)\sim
 \frac{R r'(q_0)}{r(q_0)^2}\frac{(2m+1)L}{T_q(0,q_0)}P(s).
$$
This contradicts the recovered regularity. The asymptotic is for each fixed observation time, with no uniform size of the layer in $m$ claimed.

## A visible variant

Add $\delta (x\cdot v)g(x,v)$ to the launch, with $g$ smooth, nonnegative, spherical, even in $v$, nonzero and supported strictly inside the occupied set away from the outer collar. This preserves the stated normalizations for small amplitudes and gives nonzero radial current somewhere at zero. Solve first for the spherical part and transport the original odd addition in its field. Its density remains zero. The radial continuity equation yields $\partial_t F=4\pi\int w f\,dv$, so the force changes.

For clarity, the exact exterior comparison on a short interval uses equal total mass. Let $D(t)$ be the supremum of the absolute difference of the spherical part from $f_*$ on $r\ge r_0+Vt$ with $r_0$ above the support of $g$ and below $R$. Take $V$ bigger than the common velocity bound on a short existence interval enlarged by the bound on acceleration times the interval length. Integration of the radial field from infinity gives $|F-F_*|\le C D(t)$ there by equal mass and the common finite phase box. A backward trajectory ending in the union of the two supports in the indicated region stays in the comparison region by the speed bound. Integrating the difference equation along it with source $-(F-F_*)\partial_w f_*$ gives $D(t)\le C\int_0^t D(u)du$, hence zero. For all sufficiently short times the past trajectories tested near $(Rn,0)$ stay in this collar. Therefore the entire $m=0$ calculation applies unchanged.

## Checks and implications

* If $\chi(r)=r$ near the surface the transported factor becomes exactly $r$, independent of past radius. The travel-time singularity cancels. This choice already lacks smooth initial depth dependence since $r(s)$ contains a nonintegral power at $\alpha+1$.
* If $\alpha$ is integral the mass system is analytic near the edge. The differentiated coefficient above vanishes and the travel-time calculation gives smooth dependence there.
* The endpoint divergence itself is integrable in depth since $\nu-N>-1$. In particular it does not preclude a finite-order weighted theory. The exact offending phase component has identically zero density in **any** spherical field. It contributes nothing to the current test of Slow band. Thus even unbounded growth of these coefficients cannot supply a lower bound on the force discrepancy. The comparison with the visible launch is local in time. No step proves the needed late-time bound on the spherical part.
