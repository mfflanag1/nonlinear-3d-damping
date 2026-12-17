# The same obstruction with a spherical reserve and phase-space holes

Extension of [SECTORS](SECTORS.md) in the same notation, with the same open problem. The comparison force in the annulus may now include static spherical material. No derivative of the transported cloud is used after launch. The estimate tests a fixed spatial and velocity box with radii bounded away from zero. It is local to this annulus and permits an arbitrary live primary outside the tested phase points.

## Result

In the translating nonrotating frame, let the positive set $G_t$ of the transported cloud $g$ stay in
$$
 K=\{a\le |q|\le b,\quad |p|\le B\}.
$$
Keep $\delta$, $\mu$, $\sigma$ as in SECTORS. Let $V(t,r)$ differ from $-\mu/r$ by at most $\eta$ in $C^3([a/2,2b])$ modulo spatial constants, with $C^1$ dependence on time into $C^2$ modulo constants. Replace the term $\mu q/|q|^3$ in $d$ and $e$ by $V_r(t,|q|)q/|q|$ and **add** $\|\partial_t V_r(t)\|_{C^1}$ to both. Thus a static reserve with a small radial force in $C^2$ costs nothing if included in $V$. Time dependence of that reserve is charged.

It suffices that for each $t$, along **every** complete elliptic Kepler phase orbit $\mathcal O$ for mass $\mu$ with $3a/4\le r\le 3b/2$ throughout, some $z\in\mathcal O$ satisfies
$$
 \mathrm{dist}_{\mathbb R^6}(z,G_t)\ge \sigma.                \tag{2}
$$
Circular orbits are included. The angular hole hypothesis implies (2) after decreasing $\sigma$ by a fixed factor, since directions sweep the orbital great circle and radii are bounded below. In (2) no projection onto position is required.

For small enough $\eta,\delta$ depending only on the boxes, $\sigma$ and the compact mass range, all conclusions of SECTORS on mass, height, force, absorption and initial integrated cost remain valid with these replacements. The estimate on the set of *energies* is replaced by the following one. For every interval $I$ of length $S\ge1$ and every time $s\in I$, position $q$ and unit velocity direction $v$, the set of speeds
$$
 \{u\ge0:(q,uv)\in G_s\}
$$
has length at most $C h$, $h=S^{-1}+\int_I d$. This implies the required occupied velocity volume bound by polar integration, and the initial height bound by moving along that ray to a first zero. At zero velocity one can use any ray. All constants allow for the possibility that $G_t$ is empty.

## Frozen central flow through circularity

For $\eta,h$ sufficiently small, all instantaneous labels lie in a fixed compact neighborhood of complete Kepler orbits staying in $K$. Indeed, otherwise along sequences with $\eta,h\to0$ the compact half-ray argument in SECTORS gives a limiting noncollision elliptic Kepler orbit staying in $K$ forever in one direction. By periodicity the full orbit is there. Work in a fixed enlargement so each exact Kepler orbit through a label stays strictly inside $3a/4< r <3b/2$, with energy bounded above by a strictly negative constant, $j=|q\times p|\ge c>0$, $|p|\ge c$. Use a slightly larger compact neighborhood for differentiating. Compactness here and below includes $\mu$.

Freeze $V$ and write $w=q\cdot p/r$, $W(r,j)=V(r)+j^2/(2r^2)$. On the relevant annulus $r^3 V'(r)$ is strictly increasing, with derivative near $\mu$. The minimum radius $r_c(j)$ of $W$ lies near $j^2/\mu$ and $W''(r_c,j)$ has a uniform positive lower bound. Use
$$
 y=(r-r_c)\sqrt{2\int_0^1 (1-t) W''(r_c+t(r-r_c),j)\,dt},\qquad
 \lambda=y_r=\frac{\int_0^1 W''(r_c+t(r-r_c),j)\,dt}
 {\sqrt{2\int_0^1 (1-t) W''(r_c+t(r-r_c),j)\,dt}}.
$$
Both integral factors are positive with uniform lower bounds by strict monotonicity of $r^3 V'(r)$ and compactness. The inverse $r=R(y,j)$ is regular, and $\dot y=\lambda w$, $\dot w=-\lambda y$. The circles through the selected $(y,w)$ stay inside the $y$ range of the enlarged annulus for all sufficiently small $\eta$, by the Kepler margin. Denote by brackets the average over $\alpha\in[0,2\pi]$ after replacing $y$ by $y\cos\alpha+w\sin\alpha$ and $r$ by the corresponding $R$. Put
$$
 \omega=\langle1/\lambda\rangle^{-1},\qquad
 \nu=\omega\langle j/(r^2\lambda)\rangle,\qquad \kappa=\nu-\omega .
$$
They are first integrals of the frozen flow $\Phi$. For noncircular labels $2\pi/\omega$ is the radial period and $2\pi\nu/\omega$ the accumulated polar angle. At a circle the same time gives the same rotation. The displayed integral formulas are $C^1$ in phase variables with uniform bounds and converge in $C^1$ to their Kepler versions as $\eta\to0$. Indeed the integrands use only $V''$ before one differentiation, the averages are over a fixed circle, and the implicit derivatives divide by uniformly positive factors. At fixed phase point their time derivatives due to changes in $V$ are bounded by $C\|\partial_t V_r\|_{C^1}$ by the same formulas, using the uniform $C^3$ bound for argument shifts. In Kepler, $\omega=\nu=(-2E)^{3/2}/\mu$ from the angular integral in SECTORS, extended to circles by continuity.

Let $\mathcal R_\beta$ rotate both vectors around $N=(q\times p)/j$. Define
$$
 A_\alpha z=\mathcal R_{-\kappa\alpha/\omega}\Phi_{\alpha/\omega}z .
$$
Then $A$ and $\mathcal R$ commute and are circle actions. The first is periodic since its net rotation after one radial period is $2\pi$. All formulas use complete frozen orbits staying inside the radial domain. On bounded angular ranges the maps have uniform first derivatives in labels and derivatives in the frozen time parameter bounded by $C\|\partial_t V_r\|_{C^1}$ by the flow variational equation. At $V=-\mu/r$ the action $A$ parametrizes the complete Kepler ellipse by normalized time.

## Approximation on a short part of a long interval

Choose a subinterval from $s$ in the longer available direction of length $\ell=\gamma/h$, $0<\gamma<1/2$. Use subscript $t$ for the frozen potential at time $t$. For a true particle $z(t)=(q(t),p(t))$ the curve
$$
 A_{t,-\Theta(t)}\mathcal R_{-\Psi(t)}z(t),\qquad
 (\Theta,\Psi)(t)=\int_s^t (\omega_\tau,\kappa_\tau)(z(\tau))\,d\tau
$$
has derivative bounded by $Cd(t)$. In fact the frozen flow term cancels the two angular derivatives by the action decomposition. The remaining terms come from the acceleration error and the explicit change of the potential. Derivative bounds apply for angles reduced modulo $2\pi$ by periodicity for each frozen potential. Likewise $|\dot\omega|+|\dot\kappa|\le Cd(t)$ on true trajectories. Applying the inverse actions and freezing the rates and maps at $s$ now gives
$$
 \left|z(t)-A_{s,\omega_s(z(s))(t-s)}\mathcal R_{\kappa_s(z(s))(t-s)} z(s)\right|
 \le C(1+\ell)\int_I d\le C(h+\gamma).
$$
The inverse comparison only needs local Lipschitz bounds near two labels within $Ch$ of one another. All rotated points have the same radial range, and the formulas apply on a uniform enlargement. Using Kepler actions instead of the frozen **maps**, keeping the two frozen rates unchanged, adds $o_{\eta\to0}(1)$ uniformly by periodicity and bounded-time continuous dependence. One cannot discard the slow rotation over this window.

## Detecting the holes on a two-dimensional torus

Partition the initial labels at $s$ into finitely many sets of sufficiently small fixed diameter. In one bin choose a representative $z_0$. Use its Kepler torus map
$$
 B(\alpha,\beta)= A^{\rm Kep}_\alpha\mathcal R_\beta z_0.
$$
Each actual particle from that bin is within $\sigma/3$ of $B(\alpha_i,\beta_i)$ for its own pair of angles
$$
 (\alpha_i,\beta_i)=(t-s)(\omega_i,\kappa_i)
$$
on the chosen subinterval. Here the rates are frozen at $s$ for that particle. This follows by first making the bin diameter and $\gamma$ sufficiently small, then $\eta,h$ sufficiently small. Uniform bounds on first derivatives of $B$ suffice. Each fixed $\beta$ gives a complete Kepler orbit as $\alpha$ varies. A hole on it need not be the same as the hole after changing $\beta$.

Take a finite partition of unity on the slow circle by nonnegative continuous functions $b_l$ with small supports about centers $\beta_l$. Take nonnegative continuous test bumps $a_m$ on the fast circle with positive normalized integrals and similarly small supports, centered on a fine mesh. All these choices are fixed, with supports and mesh small enough that for each time and each $l$ the missing point on the orbit at $\beta_l$ supplies an $m$ with
$$
 a_m(\alpha_i)b_l(\beta_i)=0
$$
for every particle in the bin. Indeed the mesh point nearest a preimage of the missing point works by the uniform Lipschitz bound on $B$. Consider any $J$ particles in the bin. At each time one $l$ has empirical average of $b_l$ at least the inverse number of slow bumps. Consequently for that $l$ and an associated $m$, the empirical mean of
$$
 (a_m(\alpha)-\bar a_m)b_l(\beta)
$$
has absolute value at least a fixed positive constant, where $\bar a_m$ is its fast bump average. Uniformly approximate these finitely many functions by trigonometric polynomials with **no zero fast mode**, for instance by product Fejér sums. There is a fixed finite set $\Lambda$ of integer pairs $(k,l)$ with $k\ne0$ such that at every time
$$
 \sum_{(k,l)\in\Lambda}\left|J^{-1}\sum_i e^{i(k\alpha_i+l\beta_i)}\right|^2\ge c_0>0.
$$
This step permits arbitrary clustering or dispersion in the slow angle.

For a fixed ray $(q,uv)$, every rate combination $k\omega+l\kappa$ in this list has derivative in $u$ bounded away from zero for small $\eta$. Its Kepler derivative is $-3ku\sqrt{-2E}/\mu$. The bin diameter can be decreased further so all intermediate ray speeds between two bin labels stay in the enlarged regular region with the same derivative sign. The finite list was chosen from uniform Lipschitz bounds, independent of this refinement. Pairwise gaps of at least $Hh$ in speed therefore give pairwise gaps of at least $cHh$ in every listed frequency. Integrating the last display over the subinterval and dividing by $\ell$ bounds its left side by
$$
 |\Lambda|\left(J^{-1}+2/(cH\gamma)\right)
$$
as in SECTORS. Choosing $J,H$ large gives a contradiction. Covering the speeds in each bin by fewer than $J$ intervals of radius $Hh$ proves the asserted length bound. This completes the extension.

## Scope check

A full Kepler ellipse of test particles evades (2). A cold localized cluster can obey (2) and need not spread if it occupies only a single frequency, but lacks the height versus velocity width estimate. The lower bound on the speed derivative is obtained for a finite list chosen **after** fixing the hole size. The radial smallness threshold may deteriorate as the holes shrink. The conclusion does not extend by this proof to the harmonic core or to a radially varying potential whose time changes have large integrated cost.
