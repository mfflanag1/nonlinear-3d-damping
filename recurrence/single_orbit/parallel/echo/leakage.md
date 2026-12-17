# A hidden precession stream can prescribe outer readings on the slow scale

This result uses the [secular limit of Forward XIV, Theorem 3 and Proposition 5](../../../../beyond/secular/main.tex) as input for the pure Lane–Emden star. Confinement on the full inverse-amplitude observation uses [Forward XIII, Theorem 14](../../../../beyond/paper/main.tex) separately. The arguments below are conditional on those estimates. They produce an actual slow-time departure from the entire family of interior markers, not an orbit with repeated absolute gaps. No assertion of periodicity or all-time confinement is made.

## Result

Let $U_*$ be the pure stellar potential with cutoff $e_0$, radius $R_*$ and phase law $G(E)$, $p=-G'$. Choose a sufficiently central torus with axial vector $e_3$, potential profile
\[
 W_1(x)=R^{18}(E_1-U_*(r)-p_1/(2R^2))_+^{20},
 \qquad R^2=x_1^2+x_2^2 ,
\]
supported on a closed radial interval inside a slightly larger annulus of bound circular orbits, away from zero. Add a radial adjustment $D$ in a disjoint interior annulus and set $W_0=W_1+D$ with $\int\rho_*W_0=0$. Further tori of sufficiently small fixed amplitudes on disjoint annuli with arbitrary axes can be added, with corresponding radial adjustment. In particular the initial shape can have trivial rotational stabilizer. Choose any finite linearly independent smooth radial functions $v_i$ compactly supported outside all these annuli and inside the star. Use the exterior readings
\[
 L_i(U)=\int v_i(r)Y(\hat x)U(x)\,dx,\qquad Y(n)=n_1^2-n_2^2 .
\]
Given any real vector $b_i$, there are classical launches arbitrarily close in phase $C^1$ to the star, with its positivity set, mass, energy, center, momentum and spin and a common initial box, satisfying exactly
\[
 U_{f_\epsilon(0)}=U_*+\epsilon W_0
\]
and
\[
 \lim_{\delta\downarrow0}\limsup_{\epsilon\downarrow0}
 \ \sup_{\delta\le s\le 2\delta}
 \left|\frac{L_i(U_{f_\epsilon(s/\epsilon)}-U_*)}{\epsilon s}-b_i\right|=0 .
 \tag{1}
\]
The order of limits is essential. Moreover for fixed $\epsilon$ the launches for different streams in the construction can use **the same complete even phase part**. A nonzero reading gives order $\epsilon$ distance modulo rigid motions from the initial shape and from every instantaneous tilt of its tori on some fixed interval $\delta\le s\le2\delta$. The common box lasts through these times by the cited confinement input. All these outputs concern fresh data as $\epsilon$ changes.

## The response detects every exterior radial test

Use the notation of Forward XIV on the occupied action space. In particular $\Pi$ denotes fast orbital averaging, $I=(E,j)$ and $n=(x\times v)/j$. For invariant $q$ let $W(q)$ be the stationary response with
\[
 \mathcal B(W(q),V)=-\int q V\,dx\,dv,\quad
 \mathcal B(U,V)=\frac1{4\pi}\int\nabla U\cdot\nabla V\,dx
       -\int p(1-\Pi)U(1-\Pi)V\,dx\,dv .
\]
The form is coercive on the even spatial subspace by the cited input. Define $Z_i$ by $\mathcal B(Z_i,V)=L_i(V)$, so $L_i(W(q))=-\int q\Pi Z_i\,d\mu$ where $\mu$ is the reduced phase measure. By spherical symmetry $Z_i=z_i(r)Y(\hat x)$ and $\Pi Z_i=\zeta_i(I)Y(n)$, where $\zeta_i$ is $P_2(0)=-1/2$ times the radial time average of $z_i$. This follows by first averaging on the circle normal to $n$. The $Z_i$ are $C^1$ on the stellar ball: the response equation has compact $L^2$ source by the bounded velocity support and weighted projection, giving bounded potential by the Newton kernel. Substitution gives bounded source and continuous gradient.

On the open set of regular actions crossing the radial interior of the first torus, the functions $\zeta_i$ are linearly independent. Indeed if the radial average for $z=\sum c_i z_i$ vanishes there, by continuity it vanishes for all such regular actions. Circular limits give $z=0$ throughout an open radial interval $(a,b)$ inside the first torus radial range, chosen in the bound circular region. Radial limits $j\downarrow0$ for energies $U_*(a)<E<e_0$ give
\[
 \int_0^{r_a(E)}z(r)(E-U_*(r))^{-1/2}\,dr=0 .
\]
The limits follow by the two-turn substitutions or by bounding the near-center radial time by $O(\delta)$ on $r\le\delta$ at fixed $E>U_*(0)$. For $U_*(a)<E<U_*(b)$ the integral truncates at $a$. Its analytic continuation to $E>U_*(a)$ is zero, so expansion at large $E$ gives all moments of $z(r)dr$ against powers of $U_*$ on $[0,a]$ zero. Strict monotonicity and polynomial density give $z=0$ there. Ordinary Abel inversion starting at $U_*(a)$ then gives $z=0$ up to $R_*$ (integrate against $(y-E)^{-1/2}$ and interchange). The defining weak equation on the stellar ball now forces $\sum c_i v_i=0$, as claimed.

Put $A_0=\Pi W_0$. For the single torus this is a radial-action constant plus a zonal function of $n_3$, strictly increasing in $n_3^2$ for the indicated crossing actions. Indeed for each radius the cylindrical square in the orbit plane is
\[
 r^2\big[1-(1-n_3^2)\cos^2\phi\big].
\]
The profile is nondecreasing in this square and strictly increasing on the positive region, and a positive interval of sampled radii intersects the equatorial interior. Hence the sphere bracket
$[Y,A_0]_j=j^{-1}n\cdot(\nabla Y\times\nabla A_0)$
is nonzero and has azimuthal order two, odd under $n\mapsto -n$. It follows that
\[
 \mathcal L_i(q_o)=-\int q_o[\Pi Z_i,A_0]_j\,d\mu
\]
are independent on smooth velocity-odd invariant functions $q_o$ of azimuthal order two supported on compact subsets of these regular crossing actions. Indeed any vanishing linear combination forces $\sum c_i\zeta_i=0$ on every such action by testing local bumps. One can choose a finite list giving an invertible matrix. The rank persists on the same list for sufficiently small fixed extra tori by continuity. Choose a combination giving $\mathcal L_i(q_o)=b_i$. These streams have zero total spin by azimuthal orthogonality and zero total linear momentum by simultaneous inversion. They have zero spatial density, being odd in velocity.

## Preparing the exact field and even law

We need an invariant even phase correction $g(I,n)$ with velocity integral
\[
 R(x)=\Delta W_0/(4\pi)+W_0\int p\,dv .
\]
This is a signed problem. The radial inverse in [sharp.md](sharp.md) gives it on each prescribed annulus without a positivity argument. We include the details of the angular and regularity requirements.

Invert great-circle averaging $\mathcal F$ in the angular variable on the even function $4\pi r^2 R(r e)$ to obtain a signed amplitude $u(r,n)$. On degree $l$ even divide by $P_l(0)$, whose inverse grows as $O((1+l)^{1/2})$ by the central binomial formula. The amplitude has ten bounded continuous radial derivatives with one angular derivative. Indeed $R$ has 17 derivatives on the interior radial patches, extended across the torus edge by the positive-part power. Four sphere derivatives suffice after ten radial derivatives: degree-$l$ blocks in $L^2$ decay as $O(l^{-4})$ by two spherical Laplacians, and evaluation with one angular derivative costs $O(l^{3/2})$ by differentiating the addition formula. The inverted series thus converges absolutely in the required norms.

For clarity write $y$ for circular guiding radius, $\ell=j^2=\ell_0(y)=y^3U_*'(y)$ and $V_\ell(r)=U_*(r)+\ell/(2r^2)$. Use the compact annular construction of [sharp.md](sharp.md) with this fixed potential and angular degree as a passive parameter. The elementary packet
\[
 \frac{h(y,n)}{4\pi^2 \ell_0'(y)\delta^2 N(y)}
 \phi\big((E-V_\ell(y))/\delta^2\big)
\]
is invariant and supported on $|r-y|+|w|\le C\delta$ for radial velocity $w$. Its spatial density times $4\pi r^2$ is $\mathcal F T_\delta h$, where $T_\delta$ and $N$ are precisely the normalized integral and factor in the annular construction. The reason is that at fixed position the velocity azimuth averages $n$ on the perpendicular circle. Since all amplitude supports are compactly inside a larger annular interval we need just one initial term $h_0=u$. Iterate $h_{m+1}=(1-T_{\delta_m})h_m$, $\delta_m=\lambda2^{-m}$, for small fixed $\lambda$. By the bounds in that proof each packet series converges in $C^1$ and gives the exact amplitude by telescoping. Explicitly, $C^{10}$ growth at most $C3^m$, sup decay at most $C64^{-m}$, and interpolation give the summable derivative bound $C(8\cdot3^{1/10}64^{-9/10})^m$. The same estimates work on one angular derivative. Supports stay in a fixed compact set of occupied labels since the circular energies lie strictly below cutoff. Even at the circular labels themselves all expressions use smooth functions of $E,\ell,n$, with $j$ away from zero. This gives $g$ as required.

Set
\[
 d=g+q_o-p W_0,\qquad q_0=\Pi d=g+q_o-p A_0 .
\]
Then $d$ is stationary for the linearization, with $U_d=W_0$ and $d=S(q_0)$ by the response formula. In particular $|q_0|\le Cp$. The linear variation of total energy is zero by $\int\rho_*W_0=0$. Indeed testing the stationary linearization against $x\cdot v$ gives $2\delta K+\delta P=0$ by the symmetrized Newton virial identity, where $\delta P=\int\rho_*W_0$. Integration by parts is valid in the distribution sense since $d+pW_0$ is compact invariant. Thus $\delta K+\delta P=0$.

For actual launches replace $p$ in $d$ by $p_\epsilon=p\chi((e_0-E)/\sqrt\epsilon)$ with a smooth cutoff zero below one and one above two. Correct the resulting density error in this direction by adding
\[
 -W_0(x)\left(\int(p-p_\epsilon)\,dv\right)\beta(v)
\]
with a radial unit bump at sufficiently small velocities supported well inside the occupied region above the spatial patches. The correction tends to zero smoothly to first order since the removed velocity integral is a smooth energy convolution on these interior patches and $O(\epsilon^{k/2})$ along with its spatial derivative. Finally add a multiple of a fixed smooth compact interior even test of zero density but nonzero kinetic integral (two radial velocity bumps times a radial spatial bump). For $f_\epsilon(0)=f_*+\epsilon d_\epsilon$ choose that multiple to set the total energy exactly. It is $o(1)$ by the zero first variation and the fixed field change. All changes except $q_o$ are independent of the stream. The test functions and corrections preserve simultaneous inversion. The total mass follows from compact support of $W_0$ and Poisson. The other moments follow by parity and zero spin of the chosen stream.

The directions converge to $d$ in $L^2(dx\,dv/p)$ by domination. The phase perturbation tends to zero in $C^1$, since the cutoff derivative terms in $\epsilon p_\epsilon$ cost at most $C\epsilon(1+\epsilon^{(k-2)/2})$. On the occupied set the perturbation is uniformly $o(f_*)$ by the cutoff and compact support of the other corrections. Thus the positivity region is the original one. The convex defect is $(\epsilon^2/2)(\|d\|_{L^2(1/p)}^2+o(1))$ by Taylor expansion with the uniformly small relative error. These are exactly the preparation hypotheses. The center is fixed for the physical flow by inversion symmetry, so the local translation used in Forward XIV is zero.

## Interpreting the slope

Along every slow subsequence supplied by Forward XIV the normalized field converges uniformly in slow time to $-\nabla W(q(s))$ in spatial $L^2$. Its readings are continuous in this norm by Poisson duality. The secular equation and response symmetry give
\[
 \frac d{ds} L_i(W(q(s)))\bigg|_{s=0}
 =-\int q_0[\Pi Z_i,\Pi W_0]_j\,d\mu
 =\mathcal L_i(q_o)=b_i ,
\]
since the bracket is odd in $n$. The derivative here is the same to first order uniformly over all permitted limits. To verify this detail, for any sequence of these limiting curves and times $s_j\to0$, the values $q_j(s_j)$ converge weakly to $q_0$ by the bounded secular derivative on compact action tests and conservation of the common norm. Equality of norms gives strong convergence. The common bound $|q_j|\le C p$ follows from transport on compact action subbands (or the renormalization in Forward XIV), with a constant fixed by the initial law. The spatial potentials then converge in $C^1$ by the uniform bounded-density argument of that proof. In the derivative integral separate $j=|x\times v|$ near zero by integrability of $p/j$; on the remaining set use strong convergence. Thus the derivatives approach their initial values uniformly. Integration and subsequence extraction at each fixed $\delta$ prove (1).

For a nonzero $b_i$ equation (1) bounds the force distance below by a positive multiple of $\epsilon$ on a fixed sufficiently small slow interval. Indeed the readings of any origin-centered rotation of any of the tilted profiles vanish in the tested collars, and all force differences control readings by the $L^2$ duality above. For bounded translations, the aligned force distance controls the translation length by testing Poisson against cutoff coordinates and using zero centers in a common box. The translation error of the smooth tested potential integral is then controlled by the same distance. For large translations a cutoff around the occupied ball separates the fixed masses. All orientations of the prescribed interior profiles give the same comparison conclusion. This argument controls the physical field over the cited finite confinement window only.
