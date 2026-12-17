# The inclinations of screened tori can separate Hamiltonian relabeling classes

This is an obstruction in **phase** space. It does not identify shapes from force observations. It applies even though the two distributions have identical phase histograms, energy, mass, momenta, spherical averages and exterior fields.

## Statement

Use the positive-reserve construction in [MARKER.md](../smooth/MARKER.md) with three separated tori in disjoint radial intervals in its Plummer segment. Use the same positive potential amplitudes $\epsilon b_i$, $b_i>0$ fixed, in both examples. In configuration $A$ the three unit axes span a plane. In configuration $B$ they span space. The directions within that plane or in space may otherwise be arbitrary and fixed. There are choices of the reserve cutoff as in that construction such that for all sufficiently small fixed $\eta>0$, for all sufficiently small $\epsilon>0$ depending on $\eta$, the following holds.

No pair of $C^1$ distributions in the respective phase $C^1$ balls of radii $c_\eta\epsilon$ about $f_A,f_B$ are related by a global $C^1$ symplectic diffeomorphism of ordinary $(x,v)$ space. In particular one classical Vlasov–Poisson orbit cannot visit both balls, even allowing independent rigid alignments at the visits. There is no uniform derivative bound required on the relabeling. The result persists under the common scaling to stellar mass.

The proof uses the phase law as an auxiliary autonomous Hamiltonian. On a suitably low positive phase level this flow follows the **mechanical** trajectories because the signed markers have no phase contribution there. Their potential contributions still affect transiting particles. The action of one closed transit records the relative inclinations. We first isolate its period, then show it survives small $C^1$ changes of the distribution, then transport the orbit itself by a symplectic map. We work before the final mass scaling.

## A transiting level and its period

Take a fixed mechanical energy $E=-\kappa$ with $\kappa>0$ sufficiently small. Choose it after fixing the three narrow torus intervals and before choosing the reserve cutoff $u_0\ll\kappa$. In the zero-reserve limiting star it lies above the central cutoff and all the torus cutoff energies by a strict margin. Write $U_0$ for this limiting stellar potential, $R$ for its radius and $M$ for its mass.

At energy $E$ the only closed mechanical orbits with period equal to the full diameter period $P_0$ are the diameters. Here period means a return of position and velocity, allowing multiples. To check this, the Kepler period is $T_K=2\pi M/(2\kappa)^{3/2}$, and
\[
 P_0=4\int_0^{M/\kappa}\frac{dr}{\sqrt{2(E-U_0(r))}}=2T_K+O(1)>2T_K .
\]
Indeed the Kepler integral is elementary by $r=(M/\kappa)\sin^2 u$, and $U_0>-M/r$ inside the stellar ball. The difference there remains bounded for small $\kappa$. Nonradial orbits staying outside the ball have period $T_K$ or its multiples, by the Kepler formula. For completeness their radial polynomial in the time integral has roots $r_\pm$ with sum $M/\kappa$, and $2\int_{r_-}^{r_+}r\,dr/\sqrt{2\kappa(r_+-r)(r-r_-)}=T_K$. Their angle period is $2\pi$ by the elementary equation $(1/r)''+1/r=M/j^2$ in polar angle for angular momentum magnitude $j$. The circular formula follows directly. Circular orbits inside the ball cannot have this energy since $U_0+rU_0'/2\le -M/(2R)$ there, by monotonicity of $U_0+rU_0'/2$.

A nonradial orbit entering the ball has $j$ bounded independently of $\kappa$. From $R$ out to its apocenter and back it already takes at least $T_K-O(1)$ uniformly. In the Kepler integral just given the excluded interval $[r_-,R]$ contributes $O(1)$ because $r_+\asymp1/\kappa$ and $r_-\le R$. Therefore at most two radial cycles fit in $P_0$. Neither one nor two can close. Indeed the apsidal advance is strictly between $\pi$ and $2\pi$. For a proof let $z=1/r$ with derivatives in polar angle. Then
\[
 z''+z=M_0(r)/j^2,\qquad
 (z^2)''+4z^2=[4(E-U_0)+2rU_0']/j^2 ,
\]
where $M_0$ denotes enclosed mass. Differentiating, $z'$ satisfies a linear oscillator equation with coefficient at least one and strictly larger on the interior portion. The coefficient for $(z^2)'$ is strictly below four by $3M_0>r M_0'$ for the strictly decreasing stellar density and its exterior. The distance between consecutive zeros, the half advance, lies strictly between $\pi/2$ and $\pi$ by comparison with sines. Explicitly, for $y>0$ between consecutive zeros of $y''+q y=0$ integrate the Wronskian against $\sin(\omega t)$ from the first zero up to the earlier of the second zero and $\pi/\omega$. The derivative of $y'\sin(\omega t)-\omega y\cos(\omega t)$ is $(\omega^2-q)y\sin(\omega t)$, giving the stated strict comparisons.

There is also nonzero linear twist at the diameter. Let $r_a$ be its outer turn and $w(r)=2(E-U_0(r))$, $w_h(r)=w(0)(1-r^2/r_a^2)$. The half advance for small $j$ satisfies
\[
 I(j)=\int_{r_-(j)}^{r_+(j)}
   \frac{j\,dr}{r^2\sqrt{w(r)-j^2/r^2}}
 =\frac{\pi}{2}+j\,D+o(j),\quad
 D=\int_0^{r_a}\frac{w^{-1/2}-w_h^{-1/2}}{r^2}\,dr>0 .
\]
In this formula $r_\pm(j)$ are the actual turns. For the harmonic comparison $I_h=\pi/2$ exactly by the centered oscillator. Away from the endpoints, divide $I-I_h$ by $j$ and pass directly to the limit. At the outer simple turn, each divided integral over a collar of width $\delta$ is $O(\sqrt\delta)$ uniformly for small $j$. Near zero set $u=r\sqrt w$. Then $dr/r=(1+O(u^2))du/u$ and the divided integrand is $(1+O(u^2))du/(u\sqrt{u^2-j^2})$. The error to radius $\delta$ is $O(\delta)$, and the upper $u$ endpoints for $w$ and $w_h$ differ by $O(\delta^3)$, costing $O(\delta)$ in the iterated limit. Positivity follows since $U_0$ is strictly concave as a function of $r^2$, by the strict decrease of $M_0/r^3$. Hence $w<w_h$ inside.

Use the section $x\cdot v=0$ near the central crossings, with coordinates $e=v/|v|$ and $l=x\times v\perp e$ at fixed energy. Indeed $x=e\times l/|v|$, and speed is determined by the energy. For small $l\ne0$ the section starts at a pericenter. After two radial cycles the velocity direction is rotated about $l$ by $4 I(|l|)$, so its displacement is $4D\,l\times e+o(|l|)$. The section is transverse since at the diameter the crossing derivative is $|v|^2>0$. All section maps here are taken near the full diameter period.

This isolation persists for the spherical precursor $U_b$ for sufficiently small $\eta$. Its fields converge in $C^1$ on the fixed compact energy region, so its period $P$ at energy $E$ converges to $P_0$ and its section maps converge in $C^1$. Nearby nonzero $l$ cannot close by the invertible derivative in $l$ just proved, since the displacement vanishes for $l=0$ throughout the spherical family. Any sequence of other periodic loops with $\eta\to0$ and periods tending to $P_0$ has a subsequential limit on that energy level by ordinary finite-time continuity and compactness. The limit would be a diameter, reducing to the preceding section argument. In particular for fixed small $\eta$ every loop at energy $E$ with period $P$ is a diameter, and the linear twist is invertible.

For the reserve take the cutoff described in MARKER.md with a smooth increasing log step whose third derivative is nonnegative sufficiently near its lower endpoint. For example normalize the integral of $\exp(-1/(t(1-t)))$ on $(0,1)$ and extend constantly. For the step $\chi$, $Q'''$ on the transition is $y^2[60\chi+47\chi'/L_0+12\chi''/L_0^2+\chi'''/L_0^3]$ by direct differentiation. This is nonnegative for large $L_0$, using the signs of the derivatives near zero and the positive lower bound for $\chi$ away from there. Thus $F_Q'>0$ in the occupied interior by the Abel integral. The spherical distribution $F_b(H)$ as a function of mechanical energy is strictly decreasing there. Fix
\[
 a=F_b(E)>0,\qquad \gamma=F_b'(E)<0.
\]
For either configuration $X$, a fixed phase value collar of $a$ lies entirely where $f_X=F_b(H_X)$,
\[
 H_X=|v|^2/2+U_b+\epsilon W_X,\qquad W_X=\sum_i b_i W_i .
\]
Indeed $E$ lies strictly above the signed marker cutoffs and their phase contributions are uniformly $O_\eta(\epsilon)$, so their values cannot enter the collar. The collar lies on a common compact set. The Hamiltonian $(f_X-a)/\gamma$ induces exactly the $H_X$ dynamics on its zero level.

## Recovering a periodic orbit under $C^1$ perturbation

Let $q(t)e$ be a diameter of the spherical precursor, departing the center with positive speed along $e$. Set
\[
 J_X(e)=\int_0^P W_X(q(t)e)\,dt.
\]
For each torus this integral is maximized precisely on the equator perpendicular to its axis $n_i$. Indeed the factor $R_i^2=r^2(1-(n_i\cdot e)^2)$ is then largest, and the profile $R_i^{18}(E_{0i}-U_b-p_i/(2R_i^2))_+^{20}$ has strictly positive derivative in $R_i^2$ on its interior. The diameter crosses an open radial interval there. The second variation at an equatorial direction is a negative multiple of $(n_i\cdot \delta e)^2$. In configuration $A$ take $e_*$ normal to the common plane. Then $J_A$ has a nondegenerate maximum at $e_*$ since the axes span the tangent plane. Compactness and the absence of a common perpendicular give
\[
 J_A(e_*)>\max_e J_B(e).
\]

Let $\epsilon\downarrow0$, with $\eta$ fixed, and let $g_A$ be any smooth phase functions with $\|g_A-f_A\|_{C^1}=o(\epsilon)$. Use $G_A=(g_A-a)/\gamma$. For their zero-energy section the speed in coordinates $(e,l)$ is still uniquely determined near the spherical speed, by a uniform implicit derivative bound. Along the zero level
\[
 H_A=E+o(\epsilon),\qquad X_{G_A}=X_{H_A}+o(\epsilon)
\]
uniformly, by the collar and $\gamma\ne0$. Here $X$ denotes Hamiltonian vector field. The section map near $P$ therefore exists and differs by $O(\epsilon)$ in value from the spherical map by finite-time Gronwall against the spherical flow and transversality. Its time also differs by $O(\epsilon)$ from the spherical section time at the same coordinates. No derivative estimate for the perturbed map is needed.

Choose a local chart $u$ for $e$ near $e_*$ and project $l$ onto $e_*^\perp$ as coordinates $p$. Denote the return by $(u',p')$. Consider
\[
 (u,p)\longmapsto (u'-u,\ (p'-p)/\epsilon).
\]
This continuous map converges uniformly on a small closed coordinate ball to the map with first component the spherical direction displacement and second component the projection of
\[
 -\int x(t)\times \nabla W_A(x(t))\,dt
\]
over the corresponding spherical transit from the section back to the section near $P$. This follows by integration of the exact angular momentum derivative, since $X_{G_A}$ differs from the mechanical vector field on its level by $o(\epsilon)$. At $p=0$ the unprojected torque integral equals $-e\times\nabla_{S^2}J_A(e)$, by differentiating under rotations. Thus the limiting map vanishes at $(u_*,0)$ with invertible derivative. Its first component is identically zero at $p=0$ and has invertible $p$ derivative by the twist. Its second component has invertible $u$ derivative there by the Hessian just computed.

Consequently there is a zero tending to $(u_*,0)$. For example subtract from the identity the map multiplied by the inverse limiting derivative. On a small ball about the zero this takes the ball into itself by differentiability of the limit and uniform convergence, and Brouwer gives a fixed point. Isolation gives convergence on a sufficiently small fixed ball. At such a zero $|p|=O(\epsilon)$ by the first component and twist. This supplies a periodic trajectory of $G_A$ with period $P+O(\epsilon)$ on the prescribed zero level.

## Its action cannot transfer

For either $X=A,B$, consider any closed trajectories on the zero level of $(g_X-a)/\gamma$ for $\|g_X-f_X\|_{C^1}=o(\epsilon)$ with periods tending to $P$. They need not come from a unique flow. Along these trajectories the collar and the same approximation to $X_{H_X}$ hold. By compactness and isolation their limits up to subsequences are diameters. Start at a central section crossing nearby. Then $l=O(\epsilon)$ by the spherical twist and the $O(\epsilon)$ error in direction over the return. To see this without uniqueness of the perturbed flow, the given loop itself is $O(\epsilon)$ close to the spherical orbit with matching section coordinates on a fixed bounded time interval, and the closing time differs from that orbit's return time by $O(\epsilon)$ by transversality. Therefore the period is $P+O(\epsilon)$ and the loop, after linear reparametrization to $[0,P]$, is $O(\epsilon)$ close in $C^1$ to the diameter of its initial direction $e$. All estimates use just bounded time.

The abbreviated action satisfies
\[
 \mathcal A=\oint v\cdot dx
   =\mathcal A_b-\epsilon J_X(e)+o(\epsilon),
\]
where $\mathcal A_b$ is the common spherical diameter action. Indeed the first variation of $\oint v\cdot dx$ at the spherical loop in a periodic displacement $(\delta x,\delta v)$ is $\int_0^P (v_b\cdot\delta v+\nabla U_b\cdot\delta x)\,dt$ by integration by parts. The integrand is the linear variation of the spherical Hamiltonian. The quadratic remainder costs $O(\epsilon^2)$, and the spherical Hamiltonian on the new loop is $E-\epsilon W_X+o(\epsilon)$. This argument is insensitive to the linear reparametrization.

Suppose now pairs $g_A,g_B$ within $o(\epsilon)$ of the two targets satisfy $g_B\circ\Phi=g_A$ for $C^1$ symplectic diffeomorphisms $\Phi$, possibly with unbounded derivatives as $\epsilon\to0$. One may first smooth $g_A$ with arbitrarily small $C^1$ error, then define $g_B$ by transport of this smoothed function. The errors can be made $o(\epsilon)$ on both sides for each map. For clarity, use compactly supported smoothing changes on a fixed collar of the level of $f_A$, leaving the original function outside a slightly larger collar. This suffices for smoothness near every point of the relevant level and the image of the changed compact region is compact for each map. The derivative of the inverse there is bounded for each individual map.

Transport the periodic orbit from $A$ to $B$ by $\Phi$. The Hamiltonian chain rule gives a closed trajectory on the corresponding zero level with the same period. Its action is unchanged since the symplectic area of a spanning disk is unchanged. This also holds for $C^1$ maps by the ordinary integral formula on a parametrized disk, or by $C^1$ approximation on the disk for Stokes' identity. The two expansions of the action imply $J_A(e_*)\le\max J_B$ in the limit, a contradiction. If there were no constants $c_\eta,\epsilon_0(\eta)>0$ as stated, choosing the relative errors below $1/n$ and amplitudes below $1/n$ would give just such a sequence.

Classical Vlasov transport uses the time-dependent mechanical Hamiltonian flow, which is symplectic. Rigid motions lifted to positions and velocities are symplectic too. Under the common mass adjustment $f\mapsto\lambda^{-1} f(x,v/\lambda)$ conjugate the map by the fixed velocity dilation, which rescales the symplectic form by a constant and thus preserves symplecticity of the conjugated map. The $C^1$ norms are equivalent under this fixed change.

## Scope

The signed torus profiles are protected by angular barriers and the transit level is supplied by the isotropic reserve. The latter is essential for the obstruction. The estimate separates two entire phase neighborhoods on a common Casimir leaf in the sense of identical target histograms. It gives no lower bound on phase distance from a force observation alone. Thus a proof based on a connected continuum of Casimir-matched steady states cannot assume the individual steady phases are reachable along one exact orbit, even approximately in phase $C^1$. The statement does not exclude return to the two force shapes with different fine phase laws.
