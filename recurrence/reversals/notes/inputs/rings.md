# A periodic secular motion and arbitrarily long trains in the self-consistent star

This is an iterated limit. Four disjoint orbital populations admit a nonrigid periodic precession in a concentrated secular limit. We approximate it by true classical gravitational Vlasov–Poisson orbits for arbitrarily many cycles. The approximation controls every particle over the observation interval. No single smooth orbit through infinitely many cycles is obtained. In particular neither the singular secular solution nor the sequence of physical launches decides Rung 7.

The physical approximation uses [Forward XIV, Theorem 3 and Proposition 5](../../../../beyond/secular/main.tex), the small-energy bounds it cites and the encounter estimates in [Forward XIII, proof of Theorem 14](../../../../beyond/paper/main.tex). These inputs are provisional. The kernel estimates, ring dynamics and extension of confinement for prepared data are given below. The construction does not require the steady marker inversion or a change of the reference star.

## Result and limits

Fix one isotropic star $G(E)=C(e_0-E)_+^k$, $1<k<7/2$. There are constants $P>0$, $0<\theta<P$, $c>0$ independent of the number of observations, and a continuous $L^2$ slow field profile $\mathcal F(s)$ periodic **modulo rotations** with period $P$. Its phases $0,\theta$ have positive distance modulo rotations. For every finite $N$ and tolerance $\delta>0$ there are families with $\epsilon\downarrow0$ of classical Vlasov–Poisson solutions satisfying
\[
 \sup_{0\le s\le NP}
 \left\|\frac{F_\epsilon(s/\epsilon)-F_*}{\epsilon}
              -\mathcal F(s)\right\|_{L^2_x}<\delta .                \tag{1}
\]
The launches approach the star in phase $C^1$, have exactly its mass, energy, center, momenta, and positive set. Every occupied particle stays in a single fixed phase box through $NP/\epsilon$. The box is independent of $N,\delta$ and the launch amplitude when sufficiently small. Taking $\delta$ below a fixed positive threshold gives on one physical orbit for each such choice at least $N$ alternating gaps of size $c\epsilon$ modulo arbitrary translations and rotations, at phases $mP,mP+\theta,(m+1)P$. The normalization of force, the slow period and the gap coefficient are independent of $N$. In particular the product of the length of this train with the size of each gap is unbounded along a sequence of data. The normalization $\epsilon$ is the scale of the force; no uniform proportionality to phase $C^1$ size or the square root of the convex defect is asserted as $N\to\infty$.

## Secular response and its kernel

Write $p=-G'$, $I=(E,j)$, $j=|x\times v|$, $n=(x\times v)/j$. On regular bound actions the radial probability measure is
\[
 dP_I(r)=\frac{2}{T(I)}
 \frac{\mathbf1_{r_-<r<r_+}\,dr}{\sqrt{2(E-U_*(r))-j^2/r^2}} .
\]
The invariant measure is $d\mu=8\pi^2 jT(I)\,dE\,dj\,d\sigma(n)$ with probability sphere area. For spatial functions $\Pi$ averages first over the great circle perpendicular to $n$ and then over $P_I$. Use the centered even spatial form from Forward XIV,
\[
 \mathcal B(U,V)=\frac1{4\pi}\int\nabla U\cdot\nabla V
       -\int p(1-\Pi)U(1-\Pi)V\,dx\,dv .
\]
This is coercive there by the cited input. An invariant population $q$ produces the potential $W$ solving $\mathcal B(W,V)=-\int q\,\Pi V\,d\mu$. Its secular Hamiltonian is $A=\Pi W$. Write $K(I,n;J,m)$ for the pair kernel of $A$, where $J$ here denotes another pair of actions. Its sign is negative for the direct Newton term.

We need three facts on compact families of **regular** actions bounded away from circular, radial and cutoff degeneracies.

1. Point evaluation of $\Pi V(I,n)$ is bounded on the even homogeneous $H^1$ space and depends continuously on $(I,n)$ in the dual norm. Consequently the response of any bounded-mass measures there is continuous from weak convergence to strong field $L^2$ convergence. The kernel $K$ is continuous, symmetric and rotation invariant, and depends on $n,m$ through $n\cdot m$, evenly.
2. For two such families with their occupied radial intervals separated by a positive gap, the kernel has two continuous bounded angular derivatives jointly, including at parallel directions.
3. For two families scaled towards the center with radial endpoints comparable to $R$ and fixed separated nondegenerate ratios, the response correction beyond the direct Newton term is $O(1)$ uniformly as $R\downarrow0$. The same bound applies if one family is kept fixed away from zero.

Here is a proof. Use spherical harmonics orthonormal for $\sigma$ and Legendre polynomials normalized by $P_l(1)=1$. Great-circle averaging has multiplier $P_l(0)$, zero for odd $l$ and $O((1+l)^{-1/2})$ otherwise. This follows by rotational invariance and evaluation on a zonal polynomial. The inverse of the gradient part of $\mathcal B$ in radial measure $r^2dr$ in degree $l$ has kernel
\[
 G_l(r,t)=\frac{1}{2l+1}\frac{\min(r,t)^l}{\max(r,t)^{l+1}} .
\]
Indeed differentiating the two power solutions gives the unit derivative jump in flux. The direct pair coefficient multiplying $P_l(n\cdot m)$ is
\[
 -(2l+1)P_l(0)^2\iint G_l\,dP_I\,dP_J .
\]
On regular compact action families, $P_I$ gives any interval of length $d$ mass at most $C\sqrt d$ by its simple turns. Therefore these coefficients are $O((1+l)^{-3/2})$ by geometric decay in $l|r-t|$ on a common annulus. This absolutely summable bound gives the dual norm assertion: the diagonal is the squared gradient-dual norm, with sign reversed, and the off-diagonal pairing gives norm continuity by polarization. Equivalently start with finite harmonic sums and pass by this bound, using continuity of the radial measures by the turn substitution. Coercivity now gives the same continuity for the full response. Integrals against weakly converging bounded-mass measures converge in norm because a continuous Hilbert-valued function on a compact domain is uniformly approximable by finite sums of continuous scalar functions times fixed vectors.

For the angular derivative claim, on the stellar ball in radial $L^2(r^2dr)$ the subtracted term of $\mathcal B$ in degree $l$ is an operator $S_l$ of uniformly bounded norm. Its local part multiplies by $\int p\,dv$ (with the fixed area normalization); the nonlocal part has norm $O((1+l)^{-1})$ because the radial averaging is a bounded map in the weighted action norm by Jensen and the full projection has the additional factor $P_l(0)$. The Newton operator $G_l$ on the ball has norm $O(l^{-2})$ for $l\ge2$ by the angular gradient term. Write $u_{I,l}=G_l P_I$. For $l\ge2$,
\[
 \|u_{I,l}\|_{L^2(r^2dr)}\le C l^{-3/2}
\]
by integrating the squared kernel at a single source radius $t$, which gives at most $C t l^{-3}$, then applying Minkowski. For $l=0$ the same uniform boundedness on the stellar ball follows from $G_0(r,t)\le1/r$. The response correction in degree $l$ before the bounded factor $(2l+1)P_l(0)^2$ is, up to sign,
\[
 \langle u_{I,l}, S_l(1-G_l S_l)^{-1}u_{J,l}\rangle .
\]
This follows by solving the equation first on the stellar ball. For large $l$ the inverse is identity plus $O(l^{-2})$. For finitely many smaller degrees it is bounded by compactness of $G_l$ on the ball and coercivity excluding a null solution, extending a potential by its Newton representation. This proves absolute summability of the correction uniformly even as the source radii shrink, yielding fact 3. If the two radial intervals are disjoint with a fixed gap, the local multiplication term paired directly between the two $u$'s is exponentially small by the two radial powers. The nonlocal part and the extra inverse correction thus give a combined $O(l^{-4})$. The direct term is exponentially small as well. Angular derivatives through order two of $P_l(n\cdot m)$ cost $O(l^2)$ uniformly. For instance differentiate the harmonic addition formula using Cauchy–Schwarz, with diagonal squared derivative norms bounded by differentiating the zonal kernel at coincidence ($P_l'(1)=O(l^2)$, $P_l''(1)=O(l^4)$). This proves fact 2.

## The finite Hamiltonian

Choose four regular actions $I_i$ with pairwise separated radial ranges and positive weights $m_i$. Put $L_i=m_i j_i$. For four unit vectors let $S_i=L_i n_i$ and define
\[
 \mathcal K=\sum_{i<k}m_i m_k K(I_i,n_i;I_k,n_k),
 \qquad \dot S_i=\nabla_{n_i}\mathcal K\times n_i.                 \tag{2}
\]
The sign is that of $[\psi,A]_j=n\cdot(\nabla\psi\times\nabla A)/j$ acting on the test $\psi$. The system conserves $\mathcal K$ and $\sum S_i$ by rotational invariance. There is no self-torque in (2). This omission is justified by the packet limit below. We do not use a derivative of the kernel on the diagonal of identical actions.

Take lengths $L_i$ admitting a nondegenerate closed quadrilateral, with no signed sum zero and no two equal. On $\sum S_i=0$ no configuration is collinear. The constraint has rank three since a vector annihilating all tangent variations would have to be parallel to all directions. The rotation action is free. The quotient is a compact smooth surface without boundary. Local frames can be constructed from any two nonparallel vectors. The reduced velocity vanishes exactly at constrained critical points of the invariant Hamiltonian: a critical point has $\nabla_{n_i}\mathcal K$ equal to $L_i\omega$ up to multiples of $n_i$ by Lagrange multipliers, which is precisely a common infinitesimal rotation. Conversely such a rotation gives the multiplier condition. The configurations with a parallel or antiparallel pair form finitely many points on the quotient. Indeed that pair has fixed nonzero resultant, and the other two vectors close a triangle of fixed lengths with it.

One can ensure $\mathcal K$ is nonconstant on a connected patch with fixed lengths. Put the first two radial intervals at $[R,2R]$ and $[3R,4R]$ for small fixed $R$, the others at separated fixed regular annuli admitting bound circular motion. Two prescribed distinct turns fix $E,j$ by the effective potential equalities. For small $R$, $j_1,j_2$ are comparable to $R^2$ and the scaled radial measures converge to the corresponding oscillator measures by the central expansion $U_*=U_*(0)+\alpha r^2+O(r^4)$, $\alpha>0$, and simple-turn substitution. The pair $(1,2)$ contributes a nonconstant function of $n_1\cdot n_2$ of order $R^{-5}$ after the weights $m_i=L_i/j_i$. Indeed after multiplication by $R^5$ its direct part converges to a nonzero multiple of the oscillator-radial Legendre series above, analytic in the dot product by separation and with nonzero degree two coefficient. Its correction is $O(R^{-4})$ before multiplication by $R^5$. All remaining terms are $O(R^{-2})$ or bounded. The dot product can vary on an open interval on a single connected patch: vary the common length $|S_1+S_2|=|S_3+S_4|$ in the interior of the overlap of the two triangle ranges. Thus nonconstancy holds for small fixed $R$.

Take a regular value in this range avoiding the finitely many exceptional configurations, possible by Sard's theorem for the $C^2$ function on the surface. Each level component is a circle, and the reduced flow traverses it periodically with a finite period $P$. The recovered field, including any fixed radial background from an isotropic invariant signed population, has different shapes at two times of a period. In fact equality up to rotation implies the source measures in the weak equation for $\mathcal B$ agree up to that rotation. After subtracting the radial part, each one's radial support is disjoint and its angular support is the great circle perpendicular to $n_i$. Hence each unoriented axis must agree. On the quotient this identifies at most finitely many points, not the full circle. Fix an initial point and a time $0<\theta<P$ distinguishing it. Lift by (2) for all times. Periodicity modulo rotations follows by rotation equivariance.

## From smooth populations to the four directions

Approximate each point $(I_i,n_i(0))$ by a smooth nonnegative invariant packet $q_i^\lambda$ of widths $\lambda$ in both variables. Use axisymmetric angular bumps about each direction, normalizing the total **vector** spin $\int jn q_i^\lambda\,d\mu=L_i n_i(0)$. The masses converge to $m_i$. Their action supports are disjoint. Add a signed invariant background $q_b^\lambda(I)$ smooth, supported in two more fixed disjoint regular action patches at different energies, chosen to cancel total mass and $\int E q\,d\mu$. Two radial bump coefficients suffice by the different mean energies, and they converge. Their limiting isotropic combination defines the fixed radial contribution to $\mathcal F(s)$ in (1). At every time the field profile is the negative gradient of the response of this limiting contribution plus the four point measures carried by (2).

For fixed $\lambda$ take any slow limit supplied by Forward XIV with initial $q=q_b^\lambda+\sum q_i^\lambda$. It obeys
\[
 \partial_s q+[q,\Pi W(q)]_j=0,\qquad
 [f,g]_j=j^{-1} n\cdot(\nabla_n f\times\nabla_n g).
\]
Each packet stays at its actions with conserved action marginal and nonnegative density by the sphere renormalization in that paper. The isotropic background stays unchanged since its initial variance on each sphere is zero. Its potential is radial by equivariance and contributes no angular motion.

The integrated self-torque of any one packet vanishes exactly. Indeed for its angular generator $X$ of common rotations the response is symmetric, so
$\int q_i^\lambda X\Pi W(q_i^\lambda)\,d\mu=0$. For a derivative-free verification, the pairing of the packet against its own response rotated by an angle $u$ equals the same pairing at $-u$ by symmetry and rotation covariance. Differentiate at zero using the $C^1$ potential bound of Forward XIV at fixed $\lambda$. This proves the identity without gradients of the transported packets or differentiation of coincident singular ring kernels.

Continue to write $q_i^\lambda$ for the transported packets. Set
\[
 B(s)=\sum_i\int j (1-n\cdot n_i(s))q_i^\lambda\,d\mu .
\]
In differentiating this quantity the self-field may be omitted by the preceding identity. Let $b_i(s,I,n)$ be the angular velocity field $(\nabla_n A\times n)/j$ generated by the other packets only, evaluated in the $i$th action patch. For those cross interactions the kernel facts above give
\[
 |b_i(s,I,n)-\dot n_i(s)|
   \le C\big(|n-n_i(s)|+\sqrt{B(s)}+\omega(\lambda)\big),
\]
where $\omega(\lambda)\to0$ includes the action continuity modulus of the angular gradients and the mass normalization errors. Indeed replacing each source angle by its prescribed direction costs at most its first angular moment about that direction, bounded by Cauchy–Schwarz. The constants are independent of the concentration, since the separated annuli were fixed first. Using the angular test $jn$ and tangency, we obtain
\[
 B'=\sum_i\int j q_i^\lambda(n-n_i)\cdot(b_i-\dot n_i)\,d\mu
 \le C(B+\omega(\lambda)^2).
\]
This proves $\sup_{[0,M]}B\to0$ on every fixed finite interval, uniformly for all the possible secular limits with these data. The dual norm continuity in fact 1 implies uniform convergence of all their response fields in spatial $L^2$ to $\mathcal F$. This is a passage from regularized populations to an effective singular motion. No uniqueness of a singular transport equation is required.

## Physical realization

At fixed $\lambda$ the initial invariant population $q^\lambda$ is smooth on compact regular patches and $|q^\lambda|\le C_\lambda p$. Its stationary lift in Forward XIV is
\[
 d=q^\lambda-p(1-\Pi)W(q^\lambda),\qquad
 |d|\le C_\lambda p,\qquad \Pi d=q^\lambda .
\]
The bound follows from the bounded potential, and $d$ is invariant under simultaneous inversion. The mass, spin and linear energy $\int E d$ vanish by the projection, and the center and momentum vanish by inversion. Approximate $d$ in $L^2(dx\,dv/p)$ by smooth compact interior functions, symmetrizing by inversion and imposing the exact linear constraints. To see this last step, each finite linear functional is continuous in that norm. The image of the dense smooth subspace under the finite list of functionals is the whole finite dimensional image; subtract fixed preimages times coefficients tending to zero. Equivalently use a finite basis of that image. Take the approximation index tending to infinity sufficiently slowly as $\epsilon\downarrow0$, so the perturbation multiplied by $\epsilon$ tends to zero in $C^1$ and is $o(G)$ in relative sup on the entire occupied set. This is possible by choosing decreasing thresholds separately for each compact approximant.

Start from $f_*+\epsilon d_\epsilon$ with these approximants. Cancel its $O_\lambda(\epsilon^2)$ remaining Hamiltonian error by a term of that order supported compactly inside, having zero density, zero linear and angular momentum and nonzero kinetic integral. One can use a radial spatial bump times the difference of two radial velocity bumps of equal integral and different second moments. This correction does not change the field. All constraints and the positive set are now exact. Taylor expansion with the uniform relative sup bound gives $2\mathcal D(f_\epsilon(0))/\epsilon^2\to\|d\|_{L^2(1/p)}^2$. Thus the prepared limit applies. Inversion keeps the physical center fixed including the local centering in that result.

For each fixed $\lambda$ every sequence of physical amplitudes tending to zero therefore admits a slower subsequence with uniform-in-slow-time convergence of normalized fields to some secular field on $[0,M]$. We just proved that **all** these possible secular fields are uniformly close to $\mathcal F$ for $\lambda$ small enough depending on $M,\delta$. First set $M=NP$, then fix that $\lambda$. Subsequential contradiction gives (1) for all sufficiently small amplitudes of the resulting family.

## Confinement on the entire prepared interval

Here we need more than the $c/\epsilon$ conclusion of Forward XIII since $c$ can depend on $\lambda$. For each fixed preparation and **every fixed $M$** as above, the actual stellar energy of each particle changes by $o(1)$ uniformly through $M/\epsilon$. We give details of how the kernel estimates from that work imply the stronger conclusion under preparation.

Stop at the first occupied crossing of a fixed slightly larger negative stellar sublevel $K_1$, chosen as in Forward XIII. Up to the stop the small-energy bound used in the proof of Forward XIV and inversion symmetry give
\[
 \|g\|_2+\|F_g\|_2\le C_\lambda\epsilon,\qquad g=f-f_*.
\]
As in the proof of Forward XIII, Theorem 14, subsections “The Newton kernel along one trajectory” through “Separated observations”, bounded support therefore gives $\|\rho_g\|_2+\|F_g\|_6\le C_\lambda\epsilon$, $\|F_g\|_\infty\le C_\lambda\epsilon^{2/3}$ and bounded phase and spatial heights. We use specifically their estimate (shell) on each block, which is for the **absolute** local kernel
\[
 |v(t)| R^{-2}\int_{|y-x(t)|\le R}|g(t,y,w)|\,dy\,dw
\]
along one actual target. Its time integral on a block of length at most $L=R^{-1/16}$ is at most $C_\lambda\epsilon L R^\eta$ for a fixed $\eta>0$ and sufficiently small $R$. That proof uses the time horizon only to have the above small-energy and force bounds on the stopped interval, which here hold for the entire interval by the centered estimate. More explicitly the estimate for the transported initial part is a Cauchy–Schwarz estimate with norm $C_\lambda\epsilon$ at the beginning of each block; the source bound uses $C_\lambda\epsilon$ in $L^6$. The remaining geometric estimates are independent of the absolute time of the block.

Use this estimate down to $R=\epsilon^{5/4}$ instead of $\epsilon$. To check the change, the uses of $R\ge\epsilon$ in that proof are the larger-sublevel bootstrap over one block, comparison to stellar motion at scale $S=R^{1/4}$, and the final partial-block bound. We have $L\le\epsilon^{-5/64}$, $\epsilon^{2/3}L=o(1)$ and
\[
 \epsilon^{2/3}(1+L)^2/S\le C\epsilon^{2/3-15/32}=o(1).
\]
These are exactly the first two required bounds. All velocity cutoffs, short-separation estimates and distant encounter counts after that comparison use only $R$ and the constants on the fixed sublevels. The final partial block now costs at most $C_\lambda\epsilon^{1-5/64}R^\eta$. Thus the work against the absolute Newton kernel at distances up to $2r$, with fixed sufficiently small $r$, is bounded uniformly through the stop by
\[
 C_{\lambda,M}r^\eta+o(1).
\]
Indeed sum the geometric shell bounds between $\epsilon^{5/4}$ and $2r$, and use bounded density below that scale at cost $C_\lambda\epsilon^{5/4} M/\epsilon$. This argument uses the encounter proof, not extrapolation of its stated time interval alone.

For the remaining force, mollify $F_g$ in space by a fixed smooth radial unit bump of radius $r$. The difference is bounded by a constant times exactly this local absolute Newton kernel by harmonicity outside the mollifier support and the bound $Cr^{-2}$ on the smoothed kernel inside. Along each converging subsequence of the prepared theorem the mollified force divided by $\epsilon$ converges uniformly in space and slow time to a continuous slow family of potential gradients. This uses $L^2$ convergence and the fixed bump. Its work tends uniformly to zero along all stopped trajectories. Indeed approximate the limiting family within arbitrary sup error $\tau$ on $K_1$ by freezing finitely many slow times. The error costs $C M\tau$. Each frozen gradient contributes just $\epsilon$ times a bounded potential difference along each subinterval, including a partial final interval. This proves the assertion for fixed $r$ on the chosen subsequence. Let $r\downarrow0$, then use subsequential contradiction. The stellar energy margin excludes a first hit, giving precisely the asserted common box. No constants in the convergence rates here are required uniform as the packet widths shrink.

## Removing translations

Let $\gamma>0$ be the rotation-only $L^2$ separation of the two limiting phases, positive by compactness and the distinct unoriented axes. Choose $\delta<\gamma/4$. Since the star is rotation invariant, the unshifted rotational gap is at least $\epsilon\gamma/2$ by (1) at each indicated pair. For a bounded translation $y$ of one rotated solution, testing Poisson against cutoff coordinates on a common larger ball bounds $M_*|y|$ by a box constant times the aligned force discrepancy, using exact zero centers and stellar mass $M_*$. Translation by $y$ changes that field by at most $C|y|$ in $L^2$ since $\|\nabla F\|_2=4\pi\|\rho\|_2$ is bounded by the common support and phase height. For translations larger than twice the support radius plus a fixed margin test against a cutoff equal to one on one mass and zero on the translated mass. The resulting force gap coefficient is independent of concentration since all launches can be required to have height at most $\|f_*\|_\infty+1$. This completes the finite-train conclusion.

**Remaining obstruction.** The estimate for the spread of the angular packets permits exponential growth in slow time and is only uniform on each fixed time interval. The physical approximation then takes another small-amplitude limit. The total mass of each perturbing physical component is of order $\epsilon$ and its phase height before scaling grows under concentration. No single admissible datum, uniform accuracy through infinitely many returns or infinite-time support bound follows.

## Refinements and checks of the concentration argument

### Avoiding any regular-value input

There is a local alternative to the level-set argument above. On the quadrilateral surface use $b=|S_1+S_2|$ in an interior interval where both triangles are nondegenerate. Attach them with an arbitrary relative twist $\phi\in\mathbb R/2\pi\mathbb Z$. Explicitly put $S_1+S_2=b e_3$, take $S_1$ with positive first coordinate and zero second coordinate and third coordinate $(b^2+L_1^2-L_2^2)/(2b)$. Take $S_3$ with third coordinate $-(b^2+L_3^2-L_4^2)/(2b)$ and azimuth $\phi$. This gives full smooth cylinder coordinates on the quotient. The parallel exceptional points have only finitely many $b$ values, which can be avoided throughout a smaller closed interval.

In this cylinder $R^5\mathcal K$ actually converges in $C^1$ to the nonconstant function of $b$ used above. Indeed the direct series for the first pair has geometric tails after scaling, with first angular derivatives as well. The correction coefficients bounded by $Cl^{-3}$ uniformly for all source positions allow one angular derivative at cost $Cl$, including coincident directions, by the same diagonal harmonic bound. The remaining direct kernels are uniformly $C^1$ by the radial gaps. Choose a closed cylinder where the limiting $b$ derivative is bounded away from zero and a level strictly between its values on the ends. For small fixed $R$ there is exactly one point on this level at each twist by monotonicity and the intermediate value theorem. This regular closed graph is a full orbit of the reduced flow. It also gives an open range of closed shape orbits for one fixed set of packet locations and weights. No assertion on the period relative to the fast orbital frequencies is needed.

### Quantitative control on the secular interval

On the fixed regular action rectangles the convergence of the packets to the point dynamics satisfies
\[
 B(s)\le C\lambda^2 e^{Cs},\qquad
 \|F_{\rm sec}^\lambda(s)-\mathcal F(s)\|_2\le C\lambda^{1/4}e^{Cs}.
\]
In particular a logarithmically growing interval of slow-time accuracy is available by reducing the packet width. This concerns the secular approximation only. No quantitative amplitude threshold in the physical step is being inferred.

Here are details of the additional kernel estimates. Parameterize $P_I$ by $r=r_-+(r_+-r_-)\sin^2 u$ on $[0,\pi/2]$. On a small compact rectangle of regular actions the substituted density and the radius have uniformly bounded first action derivatives by the two simple turns. Away from the diagonal $r=t$ the single-source kernel has derivative in $t$ bounded by $C(1+l)G_l(r,t)$ for $t$ in the compact source annulus; the bound holds for the weak derivative across the continuous junction. Consequently the radial $L^2$ derivative bounds for $u_{I,l}$ cost a factor $C(1+l)$, valid also in the Lipschitz sense by integrating along action segments. The direct double integral on potentially overlapping intervals has derivative cost $O((1+l)^{-1/2})$ after the bounded angular prefactor, by the same interval-mass bound used above. Its first angular derivative has the same bound. The response correction has derivative cost $O((1+l)^{-2})$. Splitting the sums at inverse coordinate displacement proves uniform $1/2$-Hölder continuity of the negative pair kernel, including near coincidence. Since the negative kernel is the Gram kernel for the response in $\mathcal B$, individual response fields are $1/4$-Hölder in $L^2$ by polarization and coercivity.

On the separated cross rectangles the direct term and its action derivatives are exponentially small in $l$. The same applies to the correction pairing with the local multiplier alone since one of the two single-source kernels is separated at every field radius, also after an action derivative. The remaining correction costs $O(l^{-4})$ and hence $O(l^{-3})$ with one action derivative. Another angular derivative still leaves a summable bound. Thus the cross gradients are jointly Lipschitz on these rectangles and $\omega(\lambda)=O(\lambda)$ in the spread estimate. The mass corrections are $O(\lambda)$ by the support sizes and spin normalization. Gronwall gives the claimed $B$ bound. Integrating the $1/4$-Hölder response bound and using Hölder's inequality on each packet gives the field estimate.

### An exact singular interpretation

The particle system is also a solution of a symmetrized angular transport equation on the measure consisting of the four atoms and a smooth invariant radial background. For a smooth test $\psi(I,n)$, the angular pair integrand away from coincidences is
\[
 \tfrac12 \partial_c K(I,J,c)
 \left(\frac{\nabla_n\psi(I,n)}{j}
       -\frac{\nabla_m\psi(J,m)}{j'}\right)\cdot(m\times n),
 \qquad c=n\cdot m .
\]
This is just the sum of the two tested velocities divided by two. For two distinct labels of the singular solution with an atom involved, the angular derivative exists by the separated radial supports. For equal actions the expression has a zero limit as $m\to n$ on that sphere. To check this last point without relying on termwise angular differentiation of the diagonal series, differentiate the direct **great-circle pair integral** at a nonzero inclination $\theta$ between the two planes. Put the line of intersection along the first coordinate. Points of radii $r,t$ have relative squared distance
\[
 D=(r-t)^2+2rt[1-\cos(u-v)+(1-\cos\theta)\sin u\sin v].
\]
Equivalently their dot product of unit directions is $\cos^2(\theta/2)\cos(u-v)+\sin^2(\theta/2)\cos(u+v)$. For small $\theta>0$ this gives
$D\ge c[(r-t)^2+\mathrm{dist}(u-v,2\pi\mathbb Z)^2+\theta^2\mathrm{dist}(u+v,2\pi\mathbb Z)^2]$.
The derivative of $D^{-1/2}$ is bounded by
\[
 C\theta\big(\mathrm{dist}(u+v,2\pi\mathbb Z)^2+
                    \mathrm{dist}(u-v,2\pi\mathbb Z)^2\big)D^{-3/2}.
\]
Integrate first in the two torus coordinates $u-v,u+v$ (the covering preserves probability area). The term with squared difference is $O(\theta(1+|\log\theta|))$ by first integrating the difference variable then the integrable logarithm of the sum variable. For the term with squared sum, writing $z$ for that sum variable, the difference integral costs at most $C\theta z^2/((r-t)^2+\theta^2 z^2)$. For fixed $t$, integration in $P_I(r)$ costs at most $C\theta z^2(\theta|z|)^{-3/2}$ by the interval-mass estimate and dyadic decomposition. This is $O(\theta^{-1/2})$ after integration in $z$. These bounds justify differentiation locally away from inclination zero, by dominated convergence on each compact interior inclination interval. The direct kernel used here equals the Newton pairing by averaging its spherical harmonic expansion, first for unequal radii where the expansion is geometric, then integrating via the absolute coefficient bound. The correction has bounded first angular derivatives by the uniform $O(l^{-3})$ estimate. Hence $|\partial_\theta K|\le C\theta^{-1/2}$ for identical actions and small positive $\theta$. Multiplication by the $O(\theta)$ difference of the test gradients gives the zero diagonal value claimed. Only this same-action diagonal limit is needed. For the radial background alone use its ordinary smooth response and zero angular transport.

With this convention the atomic part obeys the weak equation for every time by (2); the background paired against any smooth angular velocity from separated sources has zero integral by area preservation, and contributes no angular velocity of its own. In addition this self convention follows dynamically in distributions of time from the smooth packets: subtract the cross torque terms, which converge by the separated estimates, from the derivative of the test pairing, which converges distributionally by weak convergence of the packet measures. This shows the tested self contributions tend to zero, without taking any joint limit in $I,n$ of the coincident kernel derivatives. It does not assign a classical three-dimensional density to the singular population.

### Diagonal launch accuracy

Given any function $b(\epsilon)\to\infty$, one may take a sequence of the physical approximants with $N\to\infty$, normalized field errors tending to zero, and $\|f_\epsilon(0)-f_*\|_{C^1}\le \epsilon b(\epsilon)$. For fixed packets first choose the smooth approximation ladder sufficiently slowly that its $C^1$ norm is at most $b(\epsilon)/2$, in addition to the preceding requirements. Then use (1) for successively longer trains, selecting amplitudes after fixing each set of packets. This lets the phase tolerance multiplier grow arbitrarily slowly, while true convergence in phase $C^1$ is imposed separately. It does not yield a uniform linear estimate along all preparations or keep a gap positive as amplitudes tend to zero.

### A periodic profile in a fixed inertial frame

The radii and the regular level may moreover be chosen for an **exactly periodic** limiting field before any quotient. The shape can still complete a smaller period modulo rotations. Use the closed-cylinder construction above for the Hamiltonian $R^5\mathcal K$, with a fixed scaled regular value. Choose the initial twist zero on each level graph. Let $R$ decrease continuously to zero, keeping all four spin lengths fixed. These Hamiltonians converge in $C^1$ on the rotation-invariant cylinder to a smooth function $H_0(b)$, where $b=|S_1+S_2|$. The graphs and initial points converge by the monotone implicit equation. The reduced period in scaled time is continuous for $R>0$ and tends to $2\pi/|H_0'(b_0)|$ with $H_0(b_0)$ the chosen level. Indeed the quotient velocity in the twist coordinate tends uniformly to a constant of that absolute value on the varying levels: at $R=0$ the first pair rotates around its fixed resultant at angular speed $H_0'(b_0)$ and the second pair stays fixed. Integrate the reciprocal of this nowhere vanishing twist speed for one cycle. Continuity for positive $R$ follows from the same kernel estimates on compact ranges of separated radii. The corresponding lifted trajectories converge over bounded scaled times by uniform vector-field convergence and Gronwall against the smooth limiting field.

At the end of the reduced period, the lifted configuration is its initial configuration times a unique common rotation $Q_R$, since no two chosen frame vectors are parallel. This rotation depends continuously on $R$ and tends to the identity by the limiting one-turn rotation just computed. If $Q_R$ is always the identity we are done. Otherwise its ordinary rotation angle has image containing an interval starting at zero, and hence some positive rational multiple of $2\pi$. Choose that fixed $R$. Equivariance then gives an exactly periodic lifted solution after finitely many reduced periods. Returning to unscaled secular time multiplies the periods by $R^5$. Use this full period as $P$ in (1), retaining any distinguishing phase of the shorter reduced cycle. Thus one may require approximate force returns at $mP$ without rigid alignments, and separate intervening readings even after independent alignments.

### An exact first reversal and approximate later reversals in phase space

The inertial-frame approximation can simultaneously be made for the full phase distribution in the dual bounded-Lipschitz norm, using the same small parameter and time horizon. For a signed measure this norm tests against functions of sup norm and Lipschitz constant at most one. There is one fixed closed periodic signed phase profile $\mathcal D(s)$ such that for any fixed $N,\delta$ the launches above can satisfy
\[
 \sup_{0\le s\le NP}
 \|(f_\epsilon(s/\epsilon)-f_*)/\epsilon-\mathcal D(s)\|_{\rm BL^*}
       <\delta .                                                       \tag{3}
\]
Here $\mathcal D=\bar q-p(1-\Pi)W(q)$, where $q$ is the singular invariant population with its isotropic correction, and the lift $\bar q$ pairs each phase test $\psi$ with $\int\Pi\psi\,dq$. On compact regular actions this orbital average of a continuous test means uniform angle in the orbit plane and radial time with the two velocity signs, even on exceptional closed-orbit actions. This definition is continuous by the turn substitution and local frames. The second term is an ordinary integrable phase function by bounded velocities and local $L^2$ control of $W$.

To prove (3), first fix the packet widths. In the proof of Proposition 5 of Forward XIV, every weak phase limit at slow times approaching $s$ is exactly the stationary lift of the corresponding $q^\lambda(s)$, by coercivity. Since the phase $L^2$ norms are bounded for each fixed preparation and supports are confined on the entire observation window, this implies uniform-in-slow-time convergence along the secular subsequence in the dual bounded-Lipschitz norm. Indeed the test ball is precompact uniformly on the common box, and failure of the assertion would permit a convergent subsequence of times and a uniformly convergent subsequence of tests. Next shrink the packet widths. The lifted invariant measures converge uniformly over the prescribed slow interval by the spread estimate, action compactness, and continuity of the orbital averages. Their total variations are bounded. The response terms converge in phase $L^1$ by strong spatial gradient convergence, the homogeneous Sobolev inequality on the stellar ball and contraction of the orbital average. This gives (3) by the same order of limits as for (1).

Choose the coplanar initial point with twist zero. Let $Q$ denote rotation by $\pi$ about the common normal, and $\mathcal R(x,v)=(Qx,-Qv)$. The angular momenta transform by $n\mapsto-Qn$, fixing each initial direction individually. The axisymmetric packets and radial background are invariant under this map. The response and stationary lift commute with it by uniqueness of the even potential, the averaging formulas and velocity reversal. The launch approximants can be symmetrized under this involution as well as simultaneous inversion, since the two commute and all constraints are preserved under averaging. More explicitly first impose the zero linear constraints, then average, using a radial kinetic correction in the final step. Thus $f_\epsilon(0)=f_\epsilon(0)\circ\mathcal R$ exactly, giving the physical reversal by uniqueness. If a particular $Q$ of this form is desired, rotate the construction once at the outset.

At every $mP$, $m=1,\ldots,N$, the limiting phase measure is again its initial value and invariant under **the same** $\mathcal R$. Consequently
\[
 \|f_\epsilon(mP/\epsilon)-f_\epsilon(0)\|_{\rm BL^*}
       \le 2\delta\epsilon,\qquad
 \|f_\epsilon(mP/\epsilon)-f_\epsilon(mP/\epsilon)\circ\mathcal R\|_{\rm BL^*}
       \le 2\delta\epsilon .
\]
The physical field returns are likewise within $2\delta\epsilon$ in ordinary spatial $L^2$ without alignment. In between there are fixed multiples of $\epsilon$ visible even modulo independent alignments. These are not exact second phase equalities. In particular a thin rearrangement can be small in this test norm and large in the phase norms needed for a nonlinear shadowing or implicit-function argument.

### A cost of approximating the singular field

The normalized singular field cannot itself occur in this limit with uniformly bounded normalized phase $L^2$ error. More quantitatively, on a fixed phase box, if $u$ is a signed phase law with $\|u\|_2\le H$ and $\|\nabla U_u+\mathcal F(s)\|_2\le\delta$, then
\[
 \delta\ge c/(1+H)
\]
for a fixed constant depending on the chosen profiles and the box, uniformly in the phase of the ring motion. Indeed one atomic component of $\bar q$ has positive mass on a plane annulus, away from both turning edges. Choose a nonnegative spatial test there of order one on the plane and width $h$ normal to it. Other atomic components are absent by disjoint radial intervals. Contributions of the isotropic background and the stationary response correction cost $O(\sqrt h)$ by their bounded density $L^2$ norms. The test has spatial $L^2$ norm $O(\sqrt h)$ and gradient norm $O(h^{-1/2})$. Comparing Poisson sources gives $c_0\le C(1+H)\sqrt h+C\delta/\sqrt h$. Take $\sqrt h$ a small multiple of $(1+H)^{-1}$. This explains the quantifier order of (1) even when testing at launch. It precludes identifying the singular profile with a bounded phase perturbation merely from force compactness.

### Uniqueness at each fixed packet width

In fact the regular secular limit is unique for these preparations, before concentrating the packets. A sufficient class is a fixed isotropic invariant background plus a bounded perturbation supported on a fixed compact set of regular actions. Assume the background is bounded, with finite energy-space norm, and that the limit curves satisfy the bounded transport conclusions of Forward XIV. Their action marginals need not have a sign. This gives full small-amplitude convergence for the prepared families at each fixed width. The argument gives no width-independent stability.

Write $W=W_{\rm dir}+\mathcal P W$, where $W_{\rm dir}$ is the direct Newton potential of the lifted invariant population and $\mathcal P W$ is the Newton potential of $-p(1-\Pi)W$. On even continuous potentials restricted to the closed stellar ball the operator $\mathcal P$ is compact: bounded inputs give uniformly bounded compact densities and hence uniformly equicontinuous potentials. Any null vector of $1-\mathcal P$ extends by this Newton representation to finite gradient norm and gives zero against $\mathcal B$, hence is zero by coercivity. Thus
\[
 \|W\|_{C^0(B_*)}\le C\|W_{\rm dir}\|_{C^0(B_*)}.
\]
Otherwise normalize a violating sequence to one and take a convergent subsequence through compactness. The same estimate holds for differences. The responses have a common bounded density and the spatial gradients have modulus at most $C\omega(r)$ with $\omega(r)=r\log(e/r)$ for $0<r\le1$, by integrating the Newton force kernel on a double-radius ball and its first derivative on the complement. Angular velocities are angular derivatives of the averaged response divided by $j$. On the compact action set they have the same angular modulus, since rotating a plane moves every averaged position by a bounded multiple of the rotation angle. Indeed differentiating under a rotation inserts the torque $x\times\nabla W$.

The angular transport on each such sphere is therefore given by a unique characteristic flow, with a common modulus for fixed widths. For an explicit justification, smooth the velocity in angular coordinates (or by averaging its rotated copies) preserving the divergence-free property. The smooth flows preserve area, are equicontinuous in time and have the common Osgood spatial modulus. On each action the ODE limit exists and is unique by the divergence of $\int_{0+}dr/\omega(r)$. Their transports of a given bounded initial density therefore converge weakly to the pushforward under this flow, which solves the linear equation. The renormalization proof in Forward XIV applied to the difference for this **fixed** velocity gives equality with the original transport. The isotropic background remains unchanged and can be subtracted.

Compare two candidate solutions by moving the same initial signed perturbing measure. Let $D(s)$ be the supremum of the distance of corresponding angular characteristic positions on the compact action set. In the direct lift, each orbit is uniform on its plane azimuth and on radial time, with both radial velocity signs. Matched planes can be matched by rotations of size at most $C D(s)$ while keeping those phase variables fixed. Thus the two direct spatial measures can be coupled with displacement $C D(s)$, separately for the positive and negative parts of the initial perturbation. The lifted absolute distributions have uniformly bounded densities, since the angular flows preserve area and the phase velocity support is bounded. Splitting the potential and force integrals at distance $2C D(s)$, the near parts cost $O(D^2)$ and $O(D)$ respectively, and the differences of the far kernels cost $O(D)$ and $O(\omega(D))$ by radial integration. The common isotropic contribution cancels. The preceding inverse estimate therefore bounds the full potential difference by $CD$. The polarization force difference also costs only $CD$ by the compact height bound on $-p(1-\Pi)(W_1-W_2)$. It follows that the sup difference of both angular velocity fields costs $C\omega(D)$, including $1/j$ on the compact action set. Combining with the spatial modulus at matched angles yields
\[
 D(s)\le C\int_0^s\omega(D(u))\,du
\]
until a first small positive threshold. Osgood gives $D=0$, hence equality throughout. For the point-law limit the required density and velocity-modulus bounds are no longer uniform. This is why the separate self-torque argument above remains necessary.
