# Repeated work by the same particles

Consider a global classical 3D gravitational Vlasov–Poisson solution, $F=-\nabla U$, $\Delta U=4\pi\rho$, with nonnegative phase density of height bounded by $H$, mass $M>0$, and every occupied label confined to $|x|\le R, |v|\le V$. Let $\mu=f(0,z)\,dz$. For actual trajectories and any fixed Newton field $K=-\nabla U_K$ of a bounded, compactly supported, nonnegative density of mass $M$, set
\[
 e_K(t)=\tfrac12|V_t|^2+U_K(X_t),\quad
 a_K(t)=\dot e_K(t)=V_t\cdot(F_t-K)(X_t),\quad
 W_K(t,h)=e_K(t+h)-e_K(t).
\]
These are functions of launch labels. Use the ordinary unaligned diameter
\[
 g=\lim_{T\to\infty}\sup_{s,t\ge T}\|F_t-F_s\|_2 .
\]
A positive gap after allowing fresh rigid motions gives a lower bound for $g$. The converse need not hold.

## Quantitative obstruction

If $g>0$, one uniform and $L^2$ cluster field $K$ at infinity and one sequence $t_n\to\infty$ satisfy
\[
 \int(\pm W_K(t_n,h))_+\,d\mu \ge c h g^3,\qquad 0<h<c_0g^3
\]
for both signs simultaneously. Constants depend only on $R,V,H,M$. Fix $h\asymp g^3$ in this range. A set of launch label pairs of product mass at least $cg^{26/5}$ each has
\[
 W_K(t_n,h)(z)\ge c g^6,\qquad W_K(t_n,h)(z')\le -c g^6
\]
on infinitely many common intervals. The subsequence can depend on the pair. The intervals can be chosen disjoint.

For each sign,
\[
 \max_{b\in\{1,-\sqrt2\}}\limsup_{t\to\infty}
 \int(\pm W_K(t,b))_+\,d\mu \ge c g^9.
\]
Thus for each sign one fixed lag witnesses events of signed size at least $cg^9$ infinitely often on a fixed positive mass of launch labels. Lags and times may differ between signs here.

### Proof

Densities and currents are uniformly bounded in $L^1\cap L^\infty$. The fields are uniformly bounded, locally equicontinuous by translation continuity of the locally integrable Newton kernel and have uniform $O(|x|^{-2})$ tails. Thus they are precompact uniformly and in $L^2$, and every cluster point is the Newton field of a density with the same bounds and mass by weak-* extraction. Poisson and continuity give
\[
 \|\nabla F_t\|_2=4\pi\|\rho_t\|_2,\qquad \partial_t F_t=4\pi P j_t,
\]
where $P$ projects orthogonally onto gradients by spatial Fourier transform. For a comparison snapshot or cluster field $K$,
\[
 \|a_K(t+u)-a_K(t)\|_{L^1(\mu)}\le C |u|.
\]
Indeed differentiate along labels. The acceleration term is bounded by the field bounds. Integrating the terms with $\partial_tF$ and $\nabla(F-K)$ costs only their spatial $L^2$ norms times $C\|\rho_t\|_2$, by transport. This estimate extends to arbitrary comparison $K$ as above with constants depending on its density, by mollification.

For $D=F_t-F_s$, $\partial_t\|D\|_2^2=8\pi\int a_{F_s}(t)\,d\mu$ with the analogous formula after exchanging times. Both partial derivatives are uniformly Lipschitz in their respective variables. Choose pairs $s_n,t_n\to\infty$ with $\|D_n\|_2\to g$. Both partials tend to zero. Otherwise a fixed small change of one time in the direction of increase beats the limiting supremum by a fixed amount.

The Maxwell stress $\mathrm{div}(D\otimes D-|D|^2 I/2)=-4\pi D(\rho_t-\rho_s)$ yields
\[
 \int x\cdot D (\rho_t-\rho_s)\,dx=-\|D\|_2^2/(8\pi)
\]
by integration against $x$ and the tail bound. For either endpoint $i=t,s$ and every unit vector $u$, mass in a velocity slab $|u\cdot v|\le b$ at $x$ is at most $2\pi H V^2 b$. Taking $b=\rho_i(x)/(4\pi HV^2)$ gives $\int |u\cdot v|f_i(x,v)\,dv\ge c\rho_i(x)^2$. Consequently
\[
 \|D\|_2^4
 \le C\int_{B_R}|D|\,dx\int |D|(\rho_t^2+\rho_s^2)\,dx
 \le C\|D\|_2\big(\|a_{F_s}(t)\|_{L^1(\mu)}
                        +\|a_{F_t}(s)\|_{L^1(\mu)}\big).
\]
After swapping endpoints if necessary and extracting $F_{s_n}\to K$, both signs of $a_K(t_n)$ have positive-part integral $\ge c g^3$. The time Lipschitz estimate costs at most $Ch^2$ on replacing $W_K$ by $h a_K$. This proves the first bound.

Averaging $F_t-K$ on a ball of radius $r$ preserves contributions of exterior sources by harmonicity. Interior sources contribute $O(r)$ to both value and average. Optimizing $Cr+C r^{-3/2}\|F_t-K\|_2$ gives $\|F_t-K\|_\infty\le C\|F_t-K\|_2^{2/5}$. For late $t$, $\|F_t-K\|_2\le 2g$, so $|W_K(t,h)|\le C h g^{2/5}$. Each signed event above threshold $c h g^3$ has mass at least $c g^{13/5}$ for small enough $c$. Thin the sequence to disjoint intervals, take products and apply reverse Fatou to indicators on the finite product label space.

For the lags, write $p_m+q_m\sqrt2=(3+2\sqrt2)^m$. Choose the least $m\ge1$ making $h=p_m-q_m\sqrt2=(3+2\sqrt2)^{-m}<c_0 g^3$, reducing $c_0$ in advance so $c_0g^3<1$. Then $h\asymp g^3$ and $p_m+q_m\le Cg^{-3}$. Telescope along $p_m$ forward units followed by $q_m$ backward steps of length $\sqrt2$. All intermediate times are at least the starting time. Subadditivity of each signed positive part and pigeonholing this fixed finite list prove the lag bounds. A threshold argument using uniform boundedness and reverse Fatou gives the fixed labels.

### Sharpness at the instantaneous two-snapshot step

The cubic power in the Maxwell and slab estimate is optimal for bounded-height compact data. Use a common smooth spherical core of mass $M-\eta$ inside radius one. At one endpoint add a spherical mass $\eta$ in $2<r<3$, at the other in $4<r<5$. Each packet has the form $C_i b_i(r)\psi(v_r/\eta)\chi(|v_\perp|^2)$ with fixed smooth compact nonnegative factors, $\psi$ even, constants normalizing mass. Heights and supports are uniformly bounded. The difference field vanishes on the core and has $L^2$ norm comparable to $\eta$ by the shell formula. Either packet contributes at most $C\eta^3$ to absolute work, and signed work is zero. This tests the instantaneous inequality only. The snapshots need not lie on one orbit or satisfy common energy, connectedness or uniform derivative bounds.

## Every fixed reference

For any $K$ as in the setting, the following are equivalent.

1. $F_t\to K$ in $L^2$.
2. For $b=1,-\sqrt2$, the positive parts of $W_K(t,b)$ tend to zero in launch measure.
3. For $b=1,-\sqrt2$, the negative parts of $W_K(t,b)$ tend to zero in launch measure.

Convergence implies both tests by integrating $\int |a_K|\,d\mu\le V\|\rho_t\|_2\|F_t-K\|_2$. Conversely the tested parts converge in $L^1$ by uniform bounds. The same telescoping gives vanishing for the corresponding part at each fixed $h=(3+2\sqrt2)^{-m}$. Divide by $h$ and use the $O(h^2)$ error above, then send $m\to\infty$. The tested part of $a_K$ tends to zero in $L^1$. Take $t_n$ realizing the limsup of $\|F_t-K\|_2^2$. Its time derivative again tends to zero, so the opposite part vanishes too along this sequence. The slab estimate gives
\[
 \int |F_{t_n}-K|\rho_{t_n}^2\,dx\to0 .
\]
Extract a uniform field limit $F_\infty$ with weak-* density $\rho_\infty$. On $\{|F_\infty-K|>1/j\}$ the densities tend to zero in $L^2$ for each $j$. Thus $F_\infty-K=0$ almost everywhere where $\rho_\infty>0$. Its gradient vanishes almost everywhere there by Sobolev locality applied componentwise (along almost every coordinate line use absolute continuity and differentiation on the zero set). Taking divergence gives $\rho_\infty=\rho_K$ almost everywhere on this set. Nonnegativity and equal masses imply equality almost everywhere globally. Thus the limsup was zero.

## A stronger finite-time estimate for spherical echoes

Assume only that the actual forces on $I=[T,T+1]$ and the fixed comparison field $K$ are spherical around the origin, with the same bounds as above. Constants may now depend on the comparison. Let
\[
 d=\max_{t\in I}\|F_t-K\|_2,\qquad
 E_I=\int_I\int |a_K(t)|\,d\mu\,dt .
\]
Then
\[
 E_I\ge c d^{3}.
\]
If the comparison density has a positive lower bound on any ball centered at zero, in particular for the star, then
\[
 E_I\ge c d^{5/2}.
\]
These estimates do not require any initial phase derivative bound, angular symmetry of the phase law, or restriction to interior orbits. The improvement for the star over the instantaneous cubic power uses actual motion. The result concerns absolute work and a fixed reference on the interval. It is independent of the two-lag argument.

### Proof by radial acceleration

Write $M_t(r)$ for the actual enclosed mass, $m=M_t-M_K$ for its difference, $w=v\cdot x/r$, $\ell=|x\times v|^2$ and $\sigma=\ell-rM_t(r)$. Let $j$ be the spherical average of radial current and $\rho$ the actual spherical density. Take $R$ large enough to contain both spatial supports. Then
\[
 \partial_t m=-4\pi r^2 j,\quad m'=4\pi r^2(\rho-\rho_K),\quad
 E_I=\int_I\int r^{-2}|m|\,|w| f\,dx\,dv\,dt .
\]
The actual material derivative $L$ satisfies
\[
 Lw=\sigma/r^3,\qquad |L\sigma|+|Lm|\le C(|w|+|j|).
\]
These identities hold away from $r=0$. Occupied trajectories with $\ell>0$ never hit zero and the rest are null. In particular all the following integrations can first be done on $\ell\ge\eta>0$ and then extended by dominated convergence for the errors and monotone convergence for the positive term. Also
\[
 \int_I\int |m|(|w|+|j|)f\,dx\,dv\,dt\le C E_I
\]
by the uniform density bound and the definition of $j$.

Fix $0<L_0\le1$, $B(m)=\min(m^2,L_0^2)$, and a nonnegative smooth time cutoff $\zeta$ supported inside $I$, equal to one on the middle half, with bounded derivative. Put
\[
 S=\int_I\int \zeta B(m) f\,dx\,dv\,dt .
\]
We claim that if $\|m(t)\|_\infty\ge L_0$ on a subset of the middle half of length at least $1/4$, then $E_I\ge c L_0^{5/2}$.

Indeed at each such time
\[
 \int B(m) f\,dx\,dv=\int B(m)M_t'\,dr\ge L_0^3/3
\]
by integrating $B(m)m'\le B(m)M_t'$ from zero up to a positive peak or from a negative trough to $R$. Thus $S\ge L_0^3/12$. For $a,b>0$ choose $\chi$ smooth odd supported on $[-2,2]$, equal to the identity on $[-1,1]$, and put $\psi(s)=s/(1+s^2)$. Integrate the material derivative of
\[
 \zeta r^3 B(m)\chi(w/a)\psi(\sigma/b)
\]
against $f$. The time integral vanishes by transport. The term from $\chi$ is nonnegative on $|w|\le a$ and dominates $b/(2a)$ times the portion of $S$ where $|w|\le a$, $|\sigma|\ge b$. Everywhere its integrand in absolute value is bounded by $C b/a$ times the integrand of $S$ since $|s\psi(s)|\le1$. In particular the possibly adverse part on $|w|>a$ costs $C b/a$ times the portion of $S$ there.

The term from $r^3$ costs $C L_0 E_I$, and the one from $\psi$ costs $C L_0 E_I/b$ since $B\le L_0|m|$ and $\psi'$ is bounded. Crucially, the part of the $B$ derivative containing the actual density and current costs only $Ca E_I$. To see this, put $P(t,x)=\int |w| f\,dv$. Then $\rho^2\le CP$ by the velocity slab estimate. On $|w|\le2a$,
\[
 \int f\,dv\ \text{restricted to this slab}\le C a,\qquad
 \rho\int_{|w|\le2a}|w|f\,dv\le 2a\rho^2\le Ca P .
\]
The current contribution is bounded using the first estimate and the spherical average of $P$ to dominate $|j|$. For the other contribution use the exact $Lm=4\pi r^2[-j+w(\rho-\rho_K)]$. The displayed estimates handle $\rho$, but the fixed density $\rho_K$ may be large. Here the decay of $\psi$ supplies a second small factor. At fixed $r>0$, integrating in $w,\ell$ gives
\[
 \int_{|w|\le2a}|w|\,|\psi(\sigma/b)| f\,dv
 \le C r^{-2}a^2 b\log(2+1/b)
\]
since the allowed $\ell$ lie in a bounded interval. The two factors $r^2$ and $r^3$ already present leave a bounded multiplier. For each time, integrating the derivative of a primitive of $|m|\mathbf 1_{|m|\le L_0}$ from $0$ to $R$ gives
\[
 \int_{|m|\le L_0}|m|\rho_K\,dx=\int_{|m|\le L_0}|m|\rho\,dx.
\]
Here the primitive is a function of $m$, with derivative $|m|\mathbf1_{|m|\le L_0}$. By Cauchy–Schwarz and $\rho^2\le CP$, the time integral is at most $C\sqrt{L_0 E_I}$. Hence the comparison contribution costs $C a^2 b\log(2+1/b)\sqrt{L_0 E_I}$.

Take $\zeta$ to be a square so $|\zeta'|\le C\sqrt{\zeta}$. The term from the time cutoff costs only $C\sqrt S L_0\sqrt{ab}$ by Cauchy–Schwarz since
\[
 \int_I\int \chi(w/a)^2\psi(\sigma/b)^2 f\,dx\,dv\,dt\le C ab
\]
by radial phase volume and square integrability of $\psi$. The Lipschitz chain rule suffices at the corners of $B$. The remaining portion with $|w|>a$ costs $C L_0 E_I/a$. For $|w|\le a$, $|\sigma|<b$, its cost is $C L_0^2 ab$, since $dx\,dv$ in spherical variables integrated in directions equals $4\pi^2\,dr\,dw\,d\ell$ and the height is bounded. Consequently
\[
 S\le C\big[L_0^2ab+(L_0/a)E_I+(a/b)(\sqrt S L_0\sqrt{ab}+(a+L_0+L_0/b)E_I+
 a^2 b\log(2+1/b)\sqrt{L_0 E_I})\big].
\]
Take $a=\epsilon \sqrt{L_0}$ and $b=\sqrt{L_0}$ with fixed sufficiently small $\epsilon$. Unless $E_I\ge L_0^{5/2}$ already, the logarithmic term inside parentheses is bounded by $C\epsilon^2 L_0^{13/4}\log(2+L_0^{-1/2})\le C'\epsilon^2 L_0^3$. The time cutoff costs at most $C\sqrt{\epsilon} S$ since $S\ge L_0^3/12$. Absorbing these and the first term gives $S\le C_\epsilon\sqrt{L_0}E_I$. The claim follows.

The derivative formula for the field norm squared gives oscillation at most $8\pi E_I$. We may assume $d>0$ and $E_I\ll d^2$ since $d$ has a uniform upper bound. Then $\int_0^R m^2/r^2\,dr\ge c d^2$ at every time. Using $|m|\le C r^3$ gives
\[
 d^2\le C\|m(t)\|_\infty^{5/3}.
\]
Take $L_0=c d^{6/5}$ in the claim. This proves the first bound.

Now let $\rho_K\ge c_*>0$ on $[0,2r_0]$. Put $A(t)=\int_0^R |m|\rho^2\,dr$, so $\int_I A\le C E_I$ by the velocity slab estimate. At any time with $A$ small we have $\|m\|_\infty\le C A^{1/3}$ by integrating $|m|^{1/2}m'$ from zero to a positive peak or from a negative trough to $R$ and applying Cauchy–Schwarz. Thus the mass in $[r_0,2r_0]$ is bounded below. On $[0,2r_0]$, $m'\le C\rho^2$ because a positive derivative requires $\rho\ge c_*$. For $r\le r_0$ and $m(r)>0$, integration of $|m|m'$ gives $m(r)^2\le C A$. If $m(r)=-h<0$, either $m$ reaches $-h/2$ before $2r_0$ and the same integration gives $h^2\le C A$, or it stays below $-h/2$ on the fixed annulus and $A\ge c h$ by its mass lower bound. Using also $|m|\le C r^3$ gives
\[
 \int_0^{r_0}m^2/r^2\,dr\le C A^{5/6}.
\]
Unless $E_I\ge c d^{5/2}$ already, $A\le c' d^{5/2}$ on a subset of the middle half of length at least $1/4$, with $c'$ as small as needed. There the inner integral is at most $C(c')^{5/6}d^{25/12}\le c d^2/2$ by boundedness of $d$. The outer integral forces $\|m\|_\infty\ge c d$. This gives the improved claim with $L_0=c d$.

### Consequences on one radial orbit

Let $D=\limsup_{t\to\infty}\|F_t-K\|_2$ and $\beta=5/2$ in the positive-core case, $3$ otherwise. The two-lag lower bound holds for **this** reference with right side $cD^{3\beta}$. Indeed assume $D>0$ and apply the interval result to $[t_n-1,t_n]$ ending at a sequence realizing $D$. The signed integral of $a_K$ there is bounded below by $-o(1)$ by the derivative formula for the squared field distance. Hence the integral of the positive part exceeds $cD^\beta$ for large $n$. Use $[t_n,t_n+1]$ for the negative part. Select one time in the appropriate interval realizing the corresponding lower bound and apply the preceding time Lipschitz estimate and telescoping with $h\asymp D^\beta$. In particular for the stellar field the cost in either sign at the two prescribed lags is at least $c D^{15/2}$.

Even for just one lag test in each sign, the two signs need not have a common observation time. In contrast, near the unaligned force diameter the earlier simultaneous statement does hold for the selected cluster comparison on short intervals. Neither statement assumes that stellar energy is an invariant of the perturbed flow.

## Selection and its limitation

If the qualitative lag criterion holds, a stationary weak phase law generating $K$ exists. Indeed take a weak-* limit of phase Cesàro averages on the common box. It is bounded, nonnegative and of the same mass. The spatial density has Newton field $K$ by linearity and field convergence. Testing transport against any compact smooth phase observable, the time endpoint term divided by duration tends to zero. Replacing $F_t$ by $K$ costs at most the Cesàro mean of $C\|F_t-K\|_2$. Thus the limit satisfies stationary transport. This identifies an equilibrium in the weak sense only and need not identify one phase limit.

For instance a diagonal delay construction in which for **both** lags $1,-\sqrt2$ the gain relative to one reference is $o(1)$ outside exceptional launch sets of mass $o(1)$ as the starting time tends to infinity must converge in force. There is no summability requirement on the exceptional masses. Even disjoint active sets are not assumed. This rules out such a construction when energy changes remain confined to negligible launch packets. Small incoming packets could still cause repeated exchanges of the existing population. The finite-delay estimates do not give either uniform smallness or repeated nonvanishing of this label work. No all-time confinement or open-neighborhood hypothesis is derived here.

## Sharp unit-time examples for a fixed comparison with positive core

The power $5/2$ is optimal over the stated class of comparisons with positive core, even with **one fixed comparison field** and classical actual solutions. The [separate construction](sharp.md) proves optimality for the Lane–Emden comparison itself. These examples lack connected positivity and arbitrarily small phase derivative. Both fields in each example are stationary. A moving label nevertheless does work relative to the other force.

Here is a shell insertion allowing exact static equilibria. Start from a bounded spherical steady core of mass $m_0>0$ supported strictly inside radius $A$. On $A<r<B$ choose $A<C<D<B$ and a smooth cutoff $0\le u\le1$ supported in $(C,D)$, positive on some subinterval. For a small parameter $\delta>0$, put
\[
 q(r,w,\ell)=\tfrac12 w^2+\frac{\ell}{2r^2}-\frac{m_0}{r}
               +\frac{m_0^2}{2\ell}
 =\tfrac12w^2+\frac{(\ell-m_0r)^2}{2\ell r^2}.
\]
Use a smooth nonnegative cutoff $v$ equal to one on $[0,1/2]$, supported in $(-1,1)$. For amplitude $\lambda\ge0$ insert the phase density
\[
 p=\lambda u(\ell/m_0)v\big((q+P(r))/\delta\big),\qquad
 J'=4\pi^2\int p\,dw\,d\ell,\qquad P'=J/r^2,\qquad J(A)=P(A)=0 .
\]
Set $p=0$ outside the annulus or off the angular support. The smooth ODE has a unique solution to $B$ since $P,J\ge0$ and the active velocity domain is bounded. The density vanishes near the endpoints by the square identity and $\delta$ small. It is stationary because $q+P$ differs from the total particle energy by a function of $\ell$ and a constant on the annulus. The force on the old population is unchanged. Neither population needs to cross the other.

For fixed annulus data and $m_0$ in a positive compact interval the added mass is continuous in $\lambda$ and lies between $c\lambda\delta$ and $C\lambda\delta$ for $0\le\lambda\le\lambda_0$ with $\lambda_0>0$ independent of small $\delta$. Indeed $q\le\delta$ gives widths $O(\sqrt\delta)$ in $w,\ell-m_0r$, so $P\le C\lambda\delta$. Take $\lambda_0$ small enough that $P\le\delta/4$, then integrate on a fixed radial interval with $u$ bounded below and $q\le\delta/4$. Thus any sufficiently small mass $\eta$ can be inserted with $\delta=L\eta$ for a fixed sufficiently large $L$, by continuity.

For the fixed comparison begin with a classical spherical polytrope of radius less than one. Insert shells successively in disjoint increasing open intervals in $(1,2)$ accumulating only at two. At step $i$ take $\delta_i$ small enough for the endpoint gaps and choose strictly positive $\lambda_i$ so small that the added mass and phase $C^1$ norm are each at most $2^{-i}$. This is possible for fixed $\delta_i$ by the formula and the ODE. Velocities stay uniformly bounded by the angular intervals, masses and the square identity. The sum converges in phase $C^1$ on a common box and its field converges uniformly. Passing to the stationary equation gives a bounded stationary comparison $K$ with positive core.

Keep the core and the first $n$ shells. Replace the omitted tail of mass $\eta_n>0$ by one new shell of that mass on $(3,4)$ with $\delta=L\eta_n$. This yields classical stationary solutions of the same mass as the comparison, in a common box with uniformly bounded phase height. The fields agree throughout the retained region, differ by $\eta_n/r^2$ in magnitude on $(2,3)$, and differ by at most $C\eta_n$ everywhere. Thus $d\asymp\eta_n$. The replacement particles have $|w|\le C\sqrt{\eta_n}$, and are the only occupied particles contributing to work. This gives $E_I\le C\eta_n^{5/2}$ as required. The independent lower estimate proves comparability. These examples test transfer relative to a fixed field, without producing a recurrent force gap on the actual orbit.
