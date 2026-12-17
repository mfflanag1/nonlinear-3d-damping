# A barrier to passing from folded estimates to infinite confinement

## Result and scope

For the star in clocks there are radial fields and auxiliary nonnegative
spherical phase densities with the following simultaneous properties.
Write $F_*$ for the stellar field, use $X$ as in clocks, and take a
sufficiently small parameter $\delta>0$.

* The launch is exactly $g^0=G(E_*)+\delta h(E_*,\ell)$, with a fixed
  smooth interior change, unchanged total mass, $\lambda\asymp\delta$
  and $D_{\rm in}=0$. The phase densities are classical, have connected
  support in a common box and are uniformly $O(\delta)$ from $g^0$ in
  phase $L^2$. They preserve every integral of a function of $(g,\ell)$
  vanishing at zero height, the scalar total energy, zero momentum and
  zero spin. The fields obey Poisson and the densities and currents obey
  local mass continuity.
* The fields are uniformly $O(\delta)$ from $F_*$ and agree with a
  static field $\bar F$ outside a finite time interval. For any fixed
  compact interval of positive periods, all origins $a$, all integers
  $m\ge1$ and all phases $s$,
  $$
  \left\|\frac1m\sum_{j=0}^{m-1}
   (F(a+jp+s)-\bar F)\right\|_{X\cap C^1_r}
   \le C\delta/m.
  $$
  This is stronger than the oscillatory folded conclusions in clocks
  on their range of use. In particular it holds also on exceptional
  periods. The primitive of $e^{i\omega t}(F-\bar F)$ on any time
  interval is $O(\delta)$ in the same norm, uniformly over all real
  $\omega$. The field after a fixed initial transition can have
  arbitrarily small primitive bounds even at fixed $\delta$, and
  arbitrarily small $L^q_t(X\cap C^1_r)$ distance to $\bar F$ for any
  prescribed $q>1$.
* A characteristic of the field starting strictly inside the positive
  launch set escapes to infinity. Its gain occurs through successive
  outward crossings of a fixed annulus. The late field error can be
  taken arbitrarily small with no loss of this conclusion.

**The auxiliary densities do not solve the Vlasov equation.** Indeed
their common compact support and the escaping characteristic directly
contradict transport. This is an obstruction to inferring confinement
from the specified invariants, local continuity and even improvements
of the clocks fold estimates. It leaves open arguments using additional
dynamical information from the exact transport equation.

## A family with exact conservation laws

Take two smooth bumps on disjoint radial ranges of regular occupied
actions strictly inside the star, with positive angular momentum.
Such ranges exist by taking nearby noncircular orbits about two small
distinct circular radii. Subtract in the ratio that makes their total
phase integral zero and rescale to give $h$ of $C^1$ norm at most one.
Write $m_0=m_*+\delta m_h$ for the launch cumulative mass. Then $m_h$
is smooth, nonzero, supported on an interior annulus. The potential
difference normalized at the center has derivative $\delta m_h/r^2$,
so the launch scale is comparable to $\delta$.

Use initial variables $s=|x|$, radial velocity $u$ and squared angular
momentum $\ell$, with spherical volume $4\pi^2\,ds\,du\,d\ell$.
Write $d\mu=g^0\,dz$ and $dm_0$ for its radial marginal. Choose a
nontrivial smooth $\beta(s,\ell)$ supported in an interior radial
annulus where the launch equals the star, such that at every $s$
$$
 \int\beta(s,\ell)g^0\,du\,d\ell=0,\qquad
 \int\beta^2\,d\mu=1.
$$
For example multiply $\ell$ minus its conditional mean by a smooth
radial bump, then normalize. A smooth cutoff in $\ell$ equal to one
on the occupied range is harmless. The conditional mean is smooth
there by isotropy and the positive stellar energy margin.

For increasing radial maps $f(t,s)$ equal to $s$ off fixed interior
annuli push the launch forward by
$$
 r=f(t,s),\qquad w=u/f_s+f_t+A(t)\beta(s,\ell),\qquad
 \ell_{\rm new}=\ell .
$$
The map has unit Jacobian at each $\ell$. In Cartesian coordinates
keep the direction of $x$ and scale tangential velocity by $s/r$.
The map is the identity near the center. It preserves spherical symmetry
and all the stated Casimirs. The mass enclosed at $f(t,s)$ is $m_0(s)$,
and the conditional mean radial velocity there is $f_t(t,s)$ by
evenness in $u$ and the choice of $\beta$. This proves exact local
continuity. Poisson defines the field as the negative enclosed mass
divided by $r^2$.

By the shell formula for gravitational energy and vanishing of the
kinetic cross terms, the total energy is
$$
 H(f)+\tfrac12\int f_t^2\,dm_0+\tfrac12 A^2,\qquad
 H(f)=\tfrac12\int(u^2/f_s^2+\ell/f^2)\,d\mu
            -\int \frac{m_0(s)}{f(s)}\,dm_0(s).
$$
For an interior displacement $\zeta$,
$$
 H'({\rm id})[\zeta]=
 \int \frac{m_0-m_*}{s^2}\zeta\,dm_0.
$$
In fact integrating the derivative along stellar transport of
$u\zeta(s)$ against the stationary stellar-transport law $g^0$ gives
zero. This cancels the kinetic derivative against the stellar part of
the gravitational derivative.

Set $\zeta=-m_h/s^2$, giving $H'({\rm id})[\zeta]\le-c\delta$.
Choose a smooth nonnegative step $\theta$ equal to zero near $t=0$
and one for $t\ge1$. On $[0,1]$ put
$f=s+\kappa\delta\theta^2\zeta$ with $\kappa>0$ fixed sufficiently
small. Taylor expansion on the fixed annulus gives
$$
 2[H({\rm id})-H(f)]-\int f_t^2\,dm_0
 =\delta^2\theta^2\big[2\kappa\int\zeta^2\,dm_0+O(\kappa^2)\big].
$$
The bracket has a smooth positive extension at $\theta=0$ by the
integral Taylor formula. Set $A$ equal to $\delta\theta$ times its
positive square root. This fixes total energy exactly from the sorted
launch. Denote the terminal map by $\bar f$ and its field by $\bar F$.
The terminal value of $A^2$ has a positive margin of order $\delta^2$.

On later times prescribe $F=\bar F+b(t)B(r)$ with $B$ smooth and
supported in a fixed interior annulus. For sufficiently small $b$ the
mass $\bar m(r)-b(t)r^2B(r)$ is strictly increasing there. Define $f$
by inverting this mass at $m_0(s)$ there and keeping $\bar f$ elsewhere.
Thus $f-\bar f$ and $f_t$ are bounded in fixed spatial smooth norms by
$C|b|$ and $C|b'|$ respectively. Take
$$
 A=\left(2[H({\rm id})-H(f)]-\int f_t^2\,dm_0\right)^{1/2}.
$$
For $\|b\|_{C^1}\ll\delta^2$ this is smooth, matches at the seam when
$b$ vanishes near it, and is $O(\delta)$. All maps on the occupied
box are uniformly $O(\delta)$ from the identity in value. The initial
law is uniformly Lipschitz, which gives the stated $L^2$ bound.
Regularity follows by composition, including at the stellar cutoff
where $k>1$. The prescription can be extended to negative time by
reversal of velocities and time.

## Outward kicks on a diameter

Normalize the potential $\bar U$ of $\bar F$ at infinity. It agrees
with the stellar potential outside the perturbed region on the exterior
side. Fix $E_i$ strictly between the stellar central potential and
$e_0$, with margins. For small $\delta$ the same margins hold for
$\bar U(0)$ and the launch cutoff. For diameter orbits the radial period
$P(E)$ in the static field is strictly increasing on $[E_i,0)$. To see
this use the squared-turn formula in visits §3 with inner turn zero.
On the changed annuli the potential is a smooth $O(\delta)$ perturbation.
On the central region the force is unchanged and on the exterior the
force is Keplerian. Thus $W''>0$ and $W'''<0$ on every finite box,
where $W(X)=X(\bar U(\sqrt X)-\bar U(0))$. The outer squared turn
increases with $E$ by strict convexity, and the simplex formula for
the second divided difference gives strict period increase. No
uniform margin as $E\uparrow0$ is needed.

Choose an outward section $r=r_0>0$ and a small radial neighborhood
strictly inside $\bar U<E_i$ and inside the star. On this neighborhood
outward radial speeds for $E_i\le E\le0$ are uniformly bounded above
and below. Take a nonnegative spatial bump $B$ equal to one near the
section and ending a short distance beyond it. Choose a smooth time
pulse $\psi$ supported strictly inside $(0,\tau)$ with positive first
lobe of integral one and negative second lobe of integral minus one.
Arrange the first lobe while every orbit starting outward on the
section is still on the plateau and the second after every orbit
has left the support of $B$ but before leaving the neighborhood.
This is possible by first taking the support of $B$ narrow compared to
the neighborhood, then using the uniform speed bounds. The choices
have strict margins under small forcing.

A pulse $b(t)=c\psi(t)$ started at that section changes the static
energy by $c\int w(t)B(r(t))\psi(t)\,dt$, whose derivative in $c$ at
zero is uniformly positive. Smooth dependence on this short passage
and the implicit function theorem give $c=h_1 d(E,h_1)$ for prescribed
small gain $h_1>0$, with $d$ smooth, positive and uniformly bounded.
All operations here are away from the center, surface and turns.

Take an integer $N$ large and put
$$
 h_1=\frac{|E_i|}{N-1/2},\qquad E_j=E_i+jh_1,\qquad
 b_N(t)=h_1\sum_{j=0}^{N-1} d(E_j,h_1)\psi(t-t_j).
$$
Start at $t_0=2$ on the outward section with energy $E_i$.
Following each pulse except the last, wait in the static field until
the next outward crossing of $r_0$ after traversing the center.
This defines disjoint pulse times recursively since $E_{N-1}<0$.
At the end $E_N=h_1/2>0$ and the particle escapes. Integrating the
first section state back to zero through the fixed launch transition
gives an initially occupied state. Indeed on this fixed time interval
the change of stellar energy is $O(\delta)$ by bounded speed and
force difference. The fixed gap below cutoff ensures strict positivity
even under the launch change. A diameter is interpreted via the
regular Cartesian flow.

On compact energy intervals below zero,
$$
 t_{j+1}-t_j=P(E_j)+O(h_1)
$$
uniformly when both energies are in the interval. For instance compare
with energy $E_{j+1}$ from the section. After the pulse the time
shift on the outgoing branch is $O(h_1)$ by the positive speed
margin. The period is $C^1$ on each compact interval by the same
squared-turn formula. Each pulse has size $O(h_1)$ in every fixed
time derivative, so $\|b_N\|_{L^q}\lesssim N^{1/q}h_1$ for $q>1$,
also for those derivatives. Large $N$ at fixed $\delta$ makes the
energy prescription above valid.

## Uniform cancellation on every fixed clock

In fact
$$
 \eta_N=\sup_{\omega\in\mathbb R,\ I\ {\rm interval}}
      \left|\int_I e^{i\omega t} b_N(t)\,dt\right|\longrightarrow0 .
$$
Partial first and last pulses cost $O(h_1)$. Complete pulses contribute
the Fourier transform of $\psi$ times the corresponding contiguous
sum of $h_1d(E_j,h_1)e^{i\omega t_j}$. The sum is absolutely bounded
and the transform vanishes at zero and at infinity. On any potentially
violating subsequence one may therefore assume $\omega\to\omega_*\ne0$
finite. Drop energies above $-\gamma$ at cost $O(\gamma+h_1)$.

For any fixed integer $M$ partition the remaining full index range
into consecutive blocks of $M$ starting at index zero. Any contiguous
subrange loses at most $2M$ boundary terms by restriction to whole
blocks. On a block starting at $j$ one has
$t_{j+l}-t_j=lP(E_j)+o(1)$ uniformly for $0\le l<M$, and the weights
$d(E_{j+l},h_1)$ equal $d(E_j,0)+o(1)$. Bounding by the sum of the
absolute values of **all** whole blocks and passing to a Riemann sum
bounds the limsup by
$$
 \int_{E_i}^{-\gamma}|d(E,0)|
 \frac1M\left|\sum_{l=0}^{M-1} e^{i\omega_* l P(E)}\right|dE
 +C\gamma.
$$
By strict increase of $P$, resonance occurs on a null set. Dominated
convergence as $M\to\infty$, then $\gamma\downarrow0$, proves the
claim. This uses cancellation at each fixed frequency without assuming
uniform twist near escape.

For completeness the unnormalized folded sum
$S(s)=\sum_{j=0}^{m-1}b_N(a+jp+s)$ on $0\le s\le p$ tends uniformly
to zero over all $m,a$ and $p$ in any fixed compact positive interval.
Its Fourier coefficients have magnitude at most $\eta_N/p$. Subtract
the linear function $s(S(p)-S(0))/p$, of size $O(h_1)$ by telescoping.
The corrected sum has matching endpoints, derivative jump $O(h_1)$
and second derivative of $L^1$ norm bounded by $\|b_N''\|_1=O(1)$.
Two integrations by parts bound the nonzero coefficients by $C/n^2$.
The uniform tail bound and the vanishing of each bounded set of
coefficients give the assertion by absolute Fourier convergence.
Equivalently one may obtain a bound proportional to
$(\eta_N+h_1)^{1/2}$ with constants depending on the period interval.

Reversal preserves these bounds up to a fixed factor. Choose $N$ so
large that $\eta_N+h_1\le\delta^2$ and that the energy margin holds.
The fixed transition contributes $O(\delta)$ before division by
$m$, since at most a bounded number of sample times land there.
The temporal primitive bound follows in the same way by integration.
This proves all asserted estimates.

The obstruction is that orbit periods change slowly from one passage
to the next. A sum along that changing sequence can have a fixed
positive work even as the signed sums along every arithmetic
progression vanish for the late forcing. An all-time proof for the
actual star must distinguish these two samplings using information
beyond the estimates and invariants above.

## Stronger version with exact transport of escaping matter

The preceding construction admits an upgrade. It identifies a missing
condition on the **other** particles even if the particles under
investigation are transported exactly. In this version the following
three changes apply.

1. For some $\eta>0$ the genuine Vlasov equation with the actual
   Poisson field holds on the entire open set $\ell<\eta$. A
   positive-mass open subset of this set escapes to infinity. The
   phase support accordingly no longer stays in a common box.
2. Besides the global constraints above, for every smooth function
   $C(g,\ell)$ vanishing at zero height the local identity
   $$
   \partial_t\int C(g,\ell)\,dv+
   \nabla_x\cdot\int v C(g,\ell)\,dv=0
   $$
   holds everywhere, also slice by slice in $\ell$ in the radial
   weak formulation. The phase law is $C^1$ and compactly supported
   at each finite time with uniformly bounded speed.
3. The force comparison with the prescribed field now has an
   arbitrarily small uniform error $O(\eta^{1/3})$ in $X\cap L^\infty_r$.
   Thus the signed fold estimate becomes $C\delta/m+C\eta^{1/3}$ in
   these norms. This suffices for the fold conclusions in clocks
   on all their required windows on fixed radial boxes, and for
   any prescribed finite enlargement of those scales by reducing
   $\eta$. There is no uniform all-frequency primitive estimate
   claimed for the added error over unbounded time intervals.

The full transport equation in the bulk is still missing. Here are
details to ensure that neither the total energy nor the convergence
of the field is imposed on the escaping subpopulation in isolation.

### Closing the field equation

In the preceding construction change the step to $\theta(t)=t$ for
small positive $t$, with $\theta$ increasing to one, positive for
$t>0$. Use even reflection of the main maps in time. Choose a small
open annulus $J$ where $g^0=G(E_*)$, strictly inside the inner edges
of the support of $\zeta$ and of the pulse bump $B$. Choose the latter
with its closure separated from zero. Thus the prescribed maps $f$
are the identity on $J$. Denote the prescribed field by $F_{\rm pr}$.
Let $R_{\rm pr}$ be the initial total energy minus the total energy of
these prescribed maps **without** the shear $A\beta$. The same Taylor
estimate and pulse smallness give
$$
 c\delta^2\min(t^2,1)\le R_{\rm pr}(t)
                  \le C\delta^2\min(t^2,1),\qquad t\ge0 .
$$

For $\ell\ge 2\eta$ use maps
$$
 f_\ell(t,s)=s+\chi(\ell)(f(t,s)-s),\qquad
 w=u/\partial_s f_\ell+\partial_t f_\ell
$$
with $\chi=0$ near $2\eta$, $\chi=1$ for $\ell\ge3\eta$, smooth
between them. They produce a prescribed high angular momentum
density independent of the energy adjustment constructed below.
For $\ell\le 2\eta$ transport the launch by the central force
$$
 F_\ell=F_*+\xi(\ell)(F-F_*),\qquad
 0\le\xi\le1,\qquad
 \xi=1\ \text{on }[0,\eta],\quad
 \xi=0\ \text{near }2\eta .
$$
Here $F$ is the Newton force of the combined actual densities from
both regions. This is a closed problem for the low angular momentum
population alone. In a collar of the seam its density in phase space
remains $g^0$ since $g^0$ is stationary in the stellar field. The
high maps there are the identity. Thus the two phase laws join in
$C^1$. Angular momentum is constant on every low characteristic and
the phase divergence vanishes since the velocity gradient of $\ell$
is perpendicular to the radial direction.

For clarity, local solvability follows by the same radial Lipschitz
field iteration as in visits §2. At fixed $\eta$ the coefficient
$\xi$ is smooth on bounded phase boxes. At the origin the vector
forces are $C^1$ and vanish, so the interpolation is regular in
Cartesian coordinates. One can transport a $C^1$ extension of the
low law and restrict at fixed $\ell$ when evaluating its field.
The angular cutoff region is then fixed in the velocity integration
for each $x$, hence taking the force difference costs the same sup
norm as in the full-ball estimate. The density is continuous through
every radius since the boundary $\ell=2\eta$ has zero velocity
measure, and near zero it is outside each fixed velocity box.
The prescribed high part has bounded density and fixed support.

The low mass is $O(\eta)$ by the launch volume formula. Up to any
finite time of existence write $Q\ge1$ for the running maximum speed.
The low density is $O(Q^3)$ by transport. An integrable majorant of
every interpolated force is
$$
 C\min(r,r^{-2})+C\min(Q^3r,\eta/r^2).
$$
Its integral and the supremum of $r$ times it are
$O(1+\eta^{2/3}Q)$. On an inward leg the increase of squared speed
costs at most twice this integral. At the outer turn starting such a
leg the squared speed is at most $r|F_\ell|$ by radial acceleration.
Speed decreases on outward legs. Applying this first for $\ell>0$
and then by continuity bounds $Q^2\le C(1+\eta^{2/3}Q)$.
This gives global continuation in both directions and a uniform
speed bound. Derivatives in this existence argument need only be
bounded on finite time intervals for fixed $\eta$.

The high population differs from the prescribed one only by removal
or alteration of the part with $\ell\le3\eta$, of mass $O(\eta)$
and bounded density. Together with the low population this gives
$$
 |F-F_{\rm pr}|\le C\min(r,\eta/r^2),\qquad
 \|F-F_{\rm pr}\|_X\le C\eta^{5/6},\quad
 \|F-F_{\rm pr}\|_\infty\le C\eta^{1/3}.
$$
The comparison is independent of the length of time, even if
particles leave the radial box. The phase difference from the
prescribed law without shear has $L^2$ norm $O(\sqrt\eta)$ by height
and mass. These formulas will continue to hold for the **field**
after the adjustment on $J$.

### Energy slack at launch and later

Let $R(t)$ denote the initial total energy minus the energy of the
combined law so far. Uniformly $|R-R_{\rm pr}|\le C\eta$, by the
velocity bound, the small altered mass and bounded potentials
(the field comparison also has radial $L^1$ norm $O(\eta^{2/3})$,
but pairing bounded potentials with the mass error gives $O(\eta)$).
At launch more precision is needed. For small times,
$$
 |R'(t)-R_{\rm pr}'(t)|\le C\eta t .
$$
Indeed the derivative of the high kinetic energy differs from that
of the full prescribed maps by $O(\eta t)$ by differentiating the
kinetic formula. All changed maps have $\partial_t f_\ell=O(t)$,
$\partial_t\partial_s f_\ell=O(t)$ and bounded second time derivative
on their displacement annuli, and have zero mean initial radial
velocity on each slice. The gravitational energy derivative equals
minus the pairing of the force with radial current. For the high
current the difference of these pairings is $O(\eta t)$, since the
current comes from $\partial_t f_\ell$ only, and on its supporting
annuli the force error is $O(\eta)$. Combining the low kinetic and
gravitational derivatives leaves
$$
 \int_{\ell\le 2\eta} w(1-\xi)(F_*-F)\,g\,dz .
$$
Here $g$ can be replaced by $g-g^0$ by evenness. Its sup norm on
the low region is $O(t)$ by the bounded displacement in Cartesian
phase space and the launch Lipschitz bound, independent of
derivatives of $\xi$. The low region in the fixed short-time
phase box has volume $O(\eta)$. This proves the derivative estimate.
The energy is $C^2$ for these short times by the same derivative
formulas, continuity of the force time derivative and $C^1$ transport.

Taking $\eta$ sufficiently small relative to $\delta^2$ therefore
gives the same upper and positive lower bounds for $R$ as for
$R_{\rm pr}$, with adjusted constants, and $R''(0)>0$.

### A density-preserving adjustment across angular momenta

Choose a compact interval of strictly positive angular momenta
above $3\eta$ where the conditional radial mass density of $g^0$
is positive on $\overline J$. Shrink $J$ if needed and fix this
interval independently of small $\eta$. Write
$$
 D_\ell(s)=4\pi^2\int g^0(s,u,\ell)\,du,\qquad
 M_\ell(s)=\int_0^s D_\ell(q)\,dq.
$$
On this rectangle $D_\ell$ is smooth by the explicit stellar velocity
integral and the positive energy margin. Take nonzero
$\phi\in C^\infty_c(J)$ and two linearly independent smooth functions
$a_1,a_2$ supported in the interior of the momentum interval, each of
integral zero. For a small vector $y\in\mathbb R^2$ put
$$
 M_{\ell,y}(r)=M_\ell(r)+\phi(r)\,[a_1(\ell)y_1+a_2(\ell)y_2].
$$
This is strictly increasing on $J$, and unchanged elsewhere.
On $J$ replace the identity high map by
$f_{\ell,y}=M_{\ell,y}^{-1}\circ M_\ell$, using the inverse there,
and as always take $w=u/\partial_s f_{\ell,y}+\partial_t f_{\ell,y}$.
After integrating in $\ell$ the total enclosed mass is exactly
unchanged at every radius. In particular the low transport solved
above is unchanged.

The added energy is exactly
$$
 V(y)+\tfrac12\dot y^\top G_1(y)\dot y ,
$$
where $V$ is the change of the kinetic energy of the time-independent
maps and $G_1$ is the Gram matrix of their two $y$ derivatives in
$L^2(d\mu)$ on the rectangle. The matrix is smooth and uniformly
positive near zero since at zero the derivatives are
$-\phi(s)a_i(\ell)/D_\ell(s)$. The cross term is zero by evenness
in $u$. Also $V(0)=0$ and $V'(0)=0$. Indeed the kinetic derivative
against a slice displacement is minus the derivative of its stellar
potential integral by stationarity in the stellar force. The sum of
the latter derivatives vanishes since the total radial density is
unchanged. Thus $|V(y)|\le C|y|^2$.

Here is a regular choice of $y(t)$ realizing added energy exactly
$R(t)$. Fix a sufficiently small time $t_a>0$. For $0\le t\le t_a$
move on the first coordinate ray from zero with
$$
 \dot y=d\sqrt{\frac{2(R(t)-V(y))}{d^\top G_1(y)d}},\qquad d=(1,0).
$$
There is a solution with $c\delta t^2\le |y|\le C\delta t^2$.
For detail, on $|y|\le K\delta t^2$ the radicand numerator is
bounded above and below by positive multiples of $\delta^2 t^2$
for sufficiently small $t_a$ after choosing $K$ large. The right
side extends continuously by zero and its $y$ derivative is $O(t)$
there. Integration is a contraction on this closed tube of continuous
paths for small $t_a$, with lower bound from the positive speed.
The path is $C^2$ at zero since $R(t)/t^2\to R''(0)/2>0$,
$R'(t)/t\to R''(0)$ and $V'(y)=O(|y|)$ in the derivative formula.

For later times let $d$ be the unit radial direction $y/|y|$
rotated by an angle increasing smoothly from zero at $t_a$ to
$\pi/2$ at $2t_a$, and fixed thereafter. Use the same speed equation.
The radius never decreases and is constant from $2t_a$ onwards.
Until $2t_a$ the speed bound $C(\delta t+|y|)$ gives
$|y|\le C\delta t^2$, keeping $|V(y)|\ll R(t)$ for small $t_a$.
Thereafter $|V(y)|\le C\delta^2 t_a^4$ while $R(t)\ge c\delta^2 t_a^2$.
The equation thus extends globally with bounded speed $O(\delta)$.
Even reflection of $y$ and reversal of velocities give the negative
time solution. This completes the exact energy adjustment.

All high maps preserve $dr\,dw$ at fixed $\ell$. Every function of the
initial height and $\ell$ is even in $u$. Its conditional radial flux
after the map is therefore its radial density times $\partial_t f_\ell$,
which proves the claimed local identities by differentiating the
radial push-forward against a smooth test. Low transport gives the
same identities by the divergence-free force interpolation. The
positive set stays connected. On the low region the transport map
can be precomposed with inverse stellar transport for the same time,
which leaves the launch law unchanged and makes the map the identity
in the seam collar. It then joins continuously to the high maps.
The adjustment changes phase $L^2$ by $O(\delta)$ by its bounded
displacements and the launch Lipschitz bound. All phase and field
bounds used as size inputs in clocks follow as before, with exterior
mass at most $O(\eta)$, which can be taken smaller than $\delta^2$.

### Escape under the actual field

Fix the pulse count first. For the prescribed field the tracked
diameter reaches, at a finite time, a radius beyond the stellar
surface with positive outward radial velocity and strictly positive
Kepler energy $|v|^2/2-M/r$, where $M$ is total mass. This uses the
last gain and the exact exterior Kepler potential. The initial point
is strictly occupied. On this fixed, possibly very long interval,
the uniform field difference and the Lipschitz bound for the prescribed
field imply convergence of the actual diameter to it as $\eta\to0$
by Gronwall. Thus the same strict inequalities hold at that time for
sufficiently small $\eta$. By continuity they hold on a nonempty
open subset of the initial positive set with $\ell<\eta$.

Along these actual characteristics, while moving outward the Kepler
energy has derivative $w(M-m(t,r))/r^2\ge0$ by nonnegative density.
Shrinking the open subset, one has a common positive lower energy
bound and $\ell$ small enough that $\ell/(2r^2)$ is less than half
that bound at the chosen time. This persists on the outward leg,
so the radial speed stays bounded below and escape follows. The
population has positive mass for the chosen parameters. The argument
does not take a limit of null-mass particles as a substitute for this
strictly positive-mass statement.

Finally, the failure of full Vlasov dynamics here is visible even
without the support comparison of the first construction. Just after
launch choose an interior annulus with $m_h\ne0$, disjoint from $J$,
and a momentum slice above $3\eta$ with occupied velocities there.
At time zero genuine transport would give the derivative of mean
radial velocity $(F^0-F_*)(s)=\delta\zeta(s)$, by stellar stationarity
and the initial zero current. The constructed mean has derivative
$2\kappa\delta\zeta(s)$ there. We took $\kappa$ small, so the radial
momentum equation already fails. This illustrates precisely why the
stronger version still cannot decide confinement for solutions of
the full equation.

## Quantitative time and cancellation

The gain $h_1$ per kick yields an outward crossing beyond the star
with positive Kepler energy by time $C h_1^{-3/2}$. The signed fold
sums before normalization and the Fourier primitives of the pulse
train are $O(h_1^{2/5})$, uniformly on the respective domains above.

Indeed $P(E)\asymp |E|^{-3/2}$ and $P'(E)\asymp |E|^{-5/2}$ on
$[E_i,0)$. Near zero subtract the diameter Kepler period
$C_M|E|^{-3/2}$. The exterior travel times agree, and the two integrals
inside the stellar radius have bounded first derivatives since the
energy stays separated from the respective potentials there.
On the remaining compact interval the squared-turn formula gives
the uniform strict derivative by $W'''<0$. The increments for $j<N-1$
have form
$$
 \Delta_j=t_{j+1}-t_j=P(E_{j+1})+D(E_j,h_1),\qquad
 \|D(\cdot,h_1)\|_{C^1}\le C h_1.
$$
The correction is the pulse duration minus the unforced outward
travel time at energy $E_{j+1}$ from the section to the actual pulse
endpoint. This is smooth even through energy zero on the common
short annulus and vanishes at zero gain. Summing the period bounds
uses $\sum_{l\ge0}(l+1/2)^{-3/2}<\infty$. The last outward transit
to a fixed radius beyond the star takes bounded time.

For any contiguous pulse range $\mathcal I$, we show
$$
 (1+|\omega|)^2|\widehat\psi(\omega)|
 \left|h_1\sum_{j\in\mathcal I}d(E_j,h_1)e^{i\omega t_j}\right|
 \le C h_1^{2/5}.
$$
The assertion is automatic at zero. Drop the last pulse and
$|E_{j+1}|<h_1^{2/5}$ at the stated cost. Split the rest into
dyadic ranges $R\le |E_{j+1}|<2R$ from this threshold upwards.
The phase increments $|\omega|\Delta_j$ are increasing, have
spacing at least $c|\omega|h_1R^{-5/2}$ and meet at most
$C(1+|\omega|R^{-3/2})$ intervals of length $2\pi$ in the standard
partition. In each such interval, at most
$C(1+\rho R^{5/2}/(|\omega|h_1))$ indices are within $\rho\le1$ of
its ends. The remaining exponential sum in that interval with
weights $d$ costs $C/\rho$. Write each exponential as its forward
difference divided by $e^{i\omega\Delta_j}-1$. The reciprocal has
sup norm and variation $O(1/\rho)$ on the remaining arc by integrating
the inverse squared sine. The smooth weights have bounded total
variation, so summation by parts applies.

Since $(1+|\omega|)^2|\widehat\psi(\omega)|\le
C\min(|\omega|,|\omega|^{-1})$, the weighted bound on this range is
$$
 C(h_1R^{-3/2}/\rho+\rho R).
$$
Taking $\rho=h_1^{1/2}R^{-5/4}\le1$ gives $C h_1^{1/2}R^{-1/4}$.
Summing the dyadic ranges proves the assertion. For the Fourier
primitive the incomplete endpoint pulses cost $O(h_1)$ without a
frequency weight. For a finite arithmetic sum, complete pulses
contribute their full periodizations sampled at the initial phase.
Expand those periodizations in Fourier series and use the displayed
estimate at $2\pi n/p$. The factors $(1+|2\pi n/p|)^{-2}$ are summable
uniformly on compact positive period intervals. The two boundary
pulses contribute $O(h_1)$ by bounded sample count.

Choosing $N$ so $h_1\asymp\delta^{5/2}$ therefore suffices for the
$C\delta/m$ estimate in the first version, since the energy margin
only requires $h_1\ll\delta^2$. In the second version one may take
$\eta=\exp(-K h_1^{-3/2})$ with $K$ sufficiently large. The prescribed
force is uniformly Lipschitz, so up to the time above the error in
position and velocity is at most
$C e^{C h_1^{-3/2}}(\eta^{1/3}+\sqrt\eta)$ on an initial ball of
radius $c\sqrt\eta$ about the selected diameter point. For small
fixed $c$ that ball lies in $\ell<\eta$ and has height bounded below.
The error is $o(h_1)$, preserving a positive fraction of the final
Kepler energy $h_1/2$. Thus an escaping mass at least
$\exp(-C\delta^{-15/4})$ is already outward beyond the star by
time $C\delta^{-15/4}$ in the auxiliary dynamics. These are bounds
for the obstruction only, with no claim that actual Vlasov solutions
show such behavior.
