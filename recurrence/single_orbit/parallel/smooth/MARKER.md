# A screened torus and the issue with its positive reserve

Use $\Delta U=4\pi\rho$, $U(\infty)=0$, $E=|v|^2/2+U$, $R=\sqrt{x_1^2+x_2^2}$, $r=|x|$, $L=L_z$. The direction of the $z$-axis is arbitrary. All distributions below are even in $L$. There are three distinct results.

* A nonnegative marker whose own orbits all stay outside a sphere cannot give zero interior force by a two-integral high-$|L|$ construction. This includes two-integral exterior halos close enough to a fixed Kepler field on a fixed box, even without imposing the momentum gap in advance.
* A **signed** exact compact toroidal distribution on high-$|L|$ orbits can alter the potential only on that torus. The construction works with Kepler field in the shell of a finite spherical nucleus, without an actual point mass.
* An exact **nonnegative** version exists with an arbitrarily light isotropic reserve. Its only nonspherical distribution term has all orbits confined to the torus, and the potential change relative to the spherical precursor vanishes off that torus. The reserve itself crosses the inner sphere. Thus this is not an outer marker that can simply be combined with an independently moving bar.

## Positive exterior obstruction

If the marker alone has no density on an open cylinder about the axis, and no density in the inner sphere, its Newton potential is harmonic on a connected open set joining the sphere through the cylinder to infinity. A zero force on the sphere makes the potential constant throughout by unique continuation for harmonic functions. The constant is zero at infinity, impossible for any nonzero nonnegative compact mass. A uniform positive lower bound on $|L|$ and an upper bound on speed give the cylinder. The argument also applies to all the additional mass after subtraction of any exactly spherical nucleus with support inside the sphere.

For a genuine distribution function $f(E,L)$ the gap is forced when all its occupied phase points lie outside $r=b>0$, in a common box $r\le B$, and $U$ is uniformly close on $b/2\le r\le B$ to $-M/r$ plus a constant. Indeed any occupied label has $E\ge -M/b+\mathrm{const}-o(1)$. At the equator $r=b/2$ the effective potential is $-2M/b+\mathrm{const}+2L^2/b^2+o(1)$. For $L^2<M b/4$ the same label occurs inside the forbidden sphere. This argument uses a single-valued function of the two integrals. It does not exclude selections by additional invariants.

## Spherical backgrounds used below

The signed construction can take the vacuum outside the original star directly. In a radial interval $r_1<r<r_2$ containing the intended torus we will more generally use
$$
 U_b=C-\frac A{\sqrt{r^2+a^2}},\qquad
 \rho_b=\eta(C-U_b)^5,\qquad a^2=4\pi\eta A^4/3 .
$$
Here $A>0,\eta\ge0$ and the density formula on this interval is an isotropic response law, identically zero if $\eta=0$. For $y=C-U_b$ the identities are
$$
 U_b'/r=y^3/A^2,\qquad |\nabla U_b|^2=y^4/A^2-a^2 y^6/A^4,
 \qquad \Delta U_b=4\pi\eta y^5 .
$$
The spherical precursor has positive mass inside $r_1$ and nonnegative density everywhere. A finite-radius construction with $\eta>0$ is given below.

Pick $r_c$ strictly in this radial interval, put $p=r_c^3 U_b'(r_c)>0$ and choose $E_0<0$ slightly above $U_b(r_c)+p/(2r_c^2)$. The effective potential $U_b(r)+p/(2r^2)$ decreases then increases because $r^3U_b'=r M_b(r)$ is strictly increasing where the enclosed mass $M_b$ is positive. Consequently
$$
 d=E_0-U_b(r)-p/(2R^2),\qquad \mathcal T=\{d>0\}
$$
defines a compactly enclosed open torus within $r_1<r<r_2$ away from the axis. For the positive background below choose its reserve cutoff above $E_0$ in physical energy. The gap can be fixed as $\eta\to0$.

## Exact signed inversion

Choose the integers $a_0=9$, $m=20$, and set
$$
 W=R^{2a_0}d_+^m,\qquad U=U_b+\epsilon W,\qquad
 \tau=E_0-U-p/(2R^2).
$$
Extend $W$ by zero near the axis. For sufficiently small $|\epsilon|$, $\{\tau>0\}=\mathcal T$. In this region $d=\tau H(\epsilon R^{2a_0}\tau^{m-1})$ where $H=1+zH^m$ is the analytic branch through one. The source needed in addition to the spherical distribution functions evaluated at the **new** energy is zero off $\mathcal T$, and on it equals
$$
 D=\epsilon\Delta W/(4\pi)+\eta[y^5-(y-\epsilon W)^5].
$$
Here and below the concentrated inner nucleus has energy cutoff strictly below $U$ on $\mathcal T$. Both $y$ and $y-\epsilon W$ lie in the fifth-power regime.

The following calculation verifies that this source has the required velocity representation. With $h=a_0$,
$$
\begin{aligned}
 \Delta W={}&4h^2 R^{2h-2} d^m
 +4hm R^{2h-2}d^{m-1}[-R^2 U_b'/r+p/R^2]\\
 &+m R^{2h} d^{m-1}[-\Delta U_b-2p/R^4]\\
 &+m(m-1)R^{2h} d^{m-2}
 [|\nabla U_b|^2-2p U_b'/(r R^2)+p^2/R^6].
\end{aligned}
$$
Replace $y$ by $C-E_0+d+p/(2R^2)$ and use the three polynomial identities. Before inverting $d$, every term in $D$ is a constant times $\epsilon^i R^{2n} d^b$ with $1\le i\le5$, $n\ge3$, $b-n\ge9$. In fact the Laplacian costs at most six powers of $R^2$, and $b\ge m-2$ there. In the reserve difference the terms with power $i$ have $n\le i h$, $n\ge ih-(5-i)$, $b\ge im$. Substitution of $d=\tau H$ gives a finite sum of series with terms
$$
 c_j\epsilon^{i+j}R^{2N}\tau_+^B,\qquad
 N=n+jh,\quad B=b+j(m-1),\quad |c_j|\le C_0^{j+1}.
$$
The bound follows by a fixed small circle of analyticity of $H^b$, for the finitely many $b$. In particular $B-N\ge9+10j$.

For each such term put $\gamma=B-N-3/2$. Its distribution is
$$
 c_j\epsilon^{i+j}
 \frac{\gamma+1}{2\pi\,2^{N+1/2}\mathrm B(N+1/2,\gamma+2)}
 |L|(L^2-p)_+^{N-1/2}(E_0-E)_+^\gamma .
$$
Indeed integrate the two meridional velocities first, giving $2\pi (E_0-U-L^2/(2R^2))_+^{\gamma+1}/(\gamma+1)$. Both signs of $L$ together give $d(L^2)/R$ after including $|L|$. The remaining beta integral with $L^2-p$ from zero to $2R^2\tau$ gives exactly the displayed density term. This checks the half powers and the axis factor.

The distributions converge absolutely in $C^1$ on any fixed bounded label box for small enough $|\epsilon|$. For example the beta denominator is bounded below exponentially in $j$ by integration on $[1/3,2/3]$. The differentiated powers cost at most an additional linear factor on enlarging the exponential bound. One can multiply by a common smooth compact label cutoff equal to one on every accessible label with $E\le E_0$, $L^2\ge p$ in the perturbed potential, since these lie over the fixed torus closure with uniformly bounded velocities. Outside this box the formal series is unnecessary. This gives a signed $C^1$ distribution $g(E,L)$ of norm $O(|\epsilon|)$ on phase space. All constants are uniform in sufficiently small $\eta$ in the backgrounds below.

Every orbit carrying $g$ stays in $\mathcal T$ by conservation of $E,L$ and the strict thresholds. The total distribution is stationary by the same conservation laws. The Poisson equation holds everywhere by the source calculation and the cutoff powers, with no surface term. The potential decays at infinity and is the Newton potential by uniqueness. In the vacuum version ($\eta=0$), the added mass is zero by integration of $\Delta W$, and the signed contribution must change sign. $W$ is not radial and its axis is detectable up to orientation from its equatorial torus. For example the plane of maximal cylindrical radius on the sphere $r=r_c$ is its equator, with $W$ strictly increasing in $R$ on the positive portion of that sphere.

## A compact positive reserve with transiting particles

Here is a direct matching argument to realize the local Plummer formula without infinite support. Fix $r_1<r_c<r_2$ strictly outside the original star. Denote the original mass by $M$, stellar cutoff by $e_*$ and original relative depth by $\psi_*=e_*-U_*$. Fix $u_0>0$ much smaller than both $M/r_2$ and $M/(2r_c)$. Choose a smooth convex nonnegative $Q$ with
$$
 Q(y)=0\quad(y\le u_-),\qquad Q(y)=y^5\quad(y\ge u_0),\qquad
 Q''(y)>0\quad (y>u_-)
$$
for some $0<u_-<u_0$. For example take $Q(y)=y^5\chi(1+\log(y/u_0)/L_0)$ for $y>0$, with $\chi$ a smooth nondecreasing step from zero to one on $[0,1]$, strictly increasing inside, convex on the first half. For $L_0$ large, $20\chi+9\chi'/L_0+\chi''/L_0^2$ is positive on the transition since $\chi$ is bounded below on the second half. This gives $u_-=u_0e^{-L_0}$. The lower cutoff may be very small but is fixed independently of amplitudes.

In relative energy $e=C-E$ use the reserve law
$$
 F_Q(e)=\frac1{\sqrt8\pi^2}\int_{-\infty}^e Q''(v)(e-v)^{-1/2}\,dv .
$$
This is smooth and strictly positive above $u_-$. Velocity integration at relative potential $y$ gives $4\pi\sqrt2\int_{-\infty}^y F_Q(e)\sqrt{y-e}\,de=Q(y)$ by the beta integral $\mathrm B(1/2,3/2)=\pi/2$. Thus the reserve $\eta F_Q(C-E)$ has precisely the required response.

Let $D_*(u)=c_* u_+^{k+3/2}$ be the stellar density as a function of relative depth. Solve the radial problem up to $r_1$,
$$
 y''+2y'/r=-4\pi[D_*(y-\xi)+\eta Q(y)],\quad
 y(0)=\xi+\psi_*(0),\quad y'(0)=0.
$$
At $\eta=0$ this is $y=\xi+\psi_*$. Initial-value dependence through $r_1$ is $C^1$ in the parameters, including at the center by the integral equation with the double integration $\int_0^r s^{-2}\int_0^s t^2(\cdot)dt\,ds$, a contraction locally with its differentiated equations. Match the values of $y$ and $-r_1^2 y'$ at $r_1$ to those of $A/(r^2+a^2)^{1/2}$ with $a^2=4\pi\eta A^4/3$. At $\eta=0$ take $\xi=-e_*$ and $A=M$. The Jacobian of the two differences with respect to $(\xi,A)$ is
$$
 \begin{pmatrix}1&-1/r_1\\0&-1\end{pmatrix}.
$$
The implicit function theorem gives the match for small $\eta>0$. The inner stellar component is zero outside $r_1$ by strict separation and monotonicity. Continuing the radial problem therefore gives the exact Plummer segment through $r_2$ by uniqueness, since $y>u_0$ there. By continuous dependence out to the fixed radius $2M/u_-$ the solution falls below $u_-$ there for small $\eta$, as at $\eta=0$ its value is $u_-/2$. Beyond this point the potential is vacuum. Set $C=y(\infty)$ and $U_b=C-y$ so $C\to0$ and $U_b(\infty)=0$. The spherical precursor is generated by
$$
 f_b(E)=a_*(C-\xi-E)_+^k+\eta F_Q(C-E).
$$
There is no physical central mass point. All supports lie in a common compact box. The precursor converges to the stellar distribution in phase $C^1$ as $\eta\to0$ by parameter dependence and $k>1$. The first term has cutoff below $U_b$ throughout the torus. By taking the effective energy window small and $u_0$ as specified, every marker label has $C-E\ge C-E_0>u_0$. The same separation holds throughout the torus for $C-U$. In particular the response used in the signed inversion is exact.

Now take
$$
 f(x,v)=f_b(E)+g(E,L)
$$
in the perturbed potential. The minimum of $F_Q$ on the compact range of accessible marker energies is bounded below uniformly in small $\eta$. Hence $0<|\epsilon|\le c\eta$ with a sufficiently small fixed $c$ makes $f$ nonnegative and strictly positive throughout the positive set of the reserve. Elsewhere the signed correction vanishes. The positivity set consists of velocity balls with $C-E>u_-$ over the original reserve ball, so it is connected and its spatial projection is unchanged. Evenness gives zero momentum and spin, and reflection symmetry fixes the center. The total mass is that of the precursor, independently of $\epsilon$, by compact support of $W$. If needed one can scale both solutions to stellar mass by $f(x,v)\mapsto\lambda^{-1} f(x,v/\lambda)$, $U\mapsto\lambda^2 U$ with $\lambda^2=M/M_b(\infty)\to1$. Radius and exact equality off the torus are preserved. The reserve is $O(\eta)$ in phase $C^1$ and the full distribution approaches the given star in that norm.

**Limit of the construction.** The reserve has open sets of velocities through every inner point and contains particles traveling between the outer layer and the core. The only term protected by the angular barrier is $g$. The difference in total field from the precursor is exactly zero in the core, but changing the flow there can change the reserve and hence the torus equilibrium. No independent superposition with a moving core follows.

## A confocal separation obstruction, including nonconfocal shell boundaries

A natural third integral for exterior particles would be provided by prolate spheroidal separation, with a focus at the center of the Kepler nucleus. The following excludes dispensing with continuation of the separation formula across vacuum by using nonconfocal free surfaces.

Let $a_f>0$ be half the focal distance, $x=(r+r')/(2a_f)>1$, $u=(r-r')/(2a_f)$, $-1<u<1$, with $r'$ distance to the second focus. Put $D=x^2-u^2$. The Kepler potential is of separated form since $1/r=(x-u)/(a_f D)$. Suppose the additional Newton potential $V$ is constant $C$ in an inner vacuum region connected to the protected ball. Suppose on a shell
$$
 x_i(u)<x<x_o(u),\qquad -1<u<1,
$$
it is $(F(x)+G(u))/D$, with regular coefficients through the boundaries. Assume the graphs are continuous, $x_i>1$, and the inner surface adjoins this constant region. The outer surface adjoins vacuum connected to infinity. The new density is $C^1$ across the boundaries, as for compact classical phase laws. These assumptions are on the total added source, not on any decomposition into populations. The formula is only needed in the shell. It suffices that $F,G$ have three derivatives through the regular boundary points, or equivalently one can take the angular derivative below on interior lines and use continuity of the physical density gradient.

At each inner boundary point continuity of $V$ and $\partial_u V$ gives $G'(u)=-2Cu$. Consequently after absorbing a constant we have
$$
 V=C+F(x)/D.
$$
The prolate Laplacian is $[\partial_x((x^2-1)\partial_x)+\partial_u((1-u^2)\partial_u)]/(a_f^2D)$ on axisymmetric functions. Writing $A=x^2-1$, it gives
$$
 a_f^2 D^3\Delta V=(A F''+2xF')D-4xA F'+2(x^2+u^2-2)F .
$$
At the outer surface the right hand side and its partial derivative in $u$ at fixed $x$ vanish by the vacuum and $C^1$ matching. For $u\ne0$ this affine polynomial in $u^2$ therefore has both coefficients zero, yielding $A F''+2xF'=2F$, $x F'=F$, and hence $F''=0$ there. At zero use continuity. Since the image of $x_o(u)$ is an interval, $F(x)/x$ is a single constant $K$ there, including the case of a singleton. Thus the **value and full first derivatives** match the explicit harmonic function
$$
 V_\mathrm{out}=C+K x/D=C+\frac{K a_f}2(1/r+1/r')
$$
at the outer surface. This equality extends into the adjoining vacuum. For example on any smooth open boundary patch extend the harmonic difference by zero across it, use the vanishing Cauchy data in Green's identity, and apply harmonic uniqueness. Even with merely continuous graphs, either $x_o$ is constant or some boundary patch has its $x$ values strictly inside the interval where $F(x)=Kx$. In the latter case $V$ already agrees with the harmonic function on the inner side of that patch and $\Delta V=0$ in a whole neighborhood, by continuity and the exterior vacuum.

By continuation through the connected vacuum to infinity, avoiding the two foci, $C=0$. This contradicts the strictly negative interior potential of any nonzero nonnegative finite added mass. Adding high-$|L|$ tori farther out cannot help if the adjoining vacuum still reaches infinity through an axial channel. The argument also shows why changing only the near-boundary regularity of the separated distribution does not help at the specified phase $C^1$ regularity. It does not address a transition zone with occupied particles where separation itself fails, a third integral of different form, or a non-Kepler potential in the protected cavity.
