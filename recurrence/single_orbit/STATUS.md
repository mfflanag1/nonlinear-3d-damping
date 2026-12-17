# A single star and the cost of returning

16 December 2026 · Rung 7 · Local research drafts · External proof review pending

**Rung 7 remains open.** This packet gives manuscript arguments against exact returns and quantitative restrictions on approximate returns. It also constructs many distinct nonspherical equilibria. No example here makes repeated late force excursions of positive size on one uniformly confined solution. There is no proof of convergence to one equilibrium field on an open set of full three-dimensional data.

## The shortest route to the new results

Read [A stellar force minimum that never recurs](folds/main.pdf), especially Theorems 1, 11 and 14. The companion [How often can a star revisit its initial force?](visits/main.pdf) supplies the all-time energy estimate, linear observation and material testing. Together these are 37 pages. The [proof map](DEPENDENCIES.md), [review questions](HANDOFF.md) and [checks](verify/AUDIT.md) give the rest of the context.

Fix a compact isotropic Lane–Emden star with $1<k<7/2$, without a point mass. In the dynamical estimates the **force is spherical throughout**. The phase law $g$ may be the simultaneous rotation average when that condition holds. Write $E_*$ for stellar energy, $\ell=|x\times v|^2$, $w=x\cdot v/r$, $X=L^2(r^2dr)$ and $F_*$ for the stellar field. Constants can depend on the star. No computer-assisted parameter bound or exclusion of undamped modes is used.

### What a force reading can tell us

Take $g_{\rm in}=G(E_*)+h(E_*,\ell)$ with $h$ small in $C^1$ and supported on fixed compact regular occupied actions strictly away from zero angular momentum, circularity and cutoff. If the density changes at all, set

$$
\Delta(t)=\|F(t)-F_*\|_X^2-\|F(0)-F_*\|_X^2 .
$$

* **Every nonzero time has $\Delta(t)>0$.** An exact second observation of the initial force, even modulo a rigid motion, is impossible. An invisible change of this sorted form is stationary.
* **A near return requires a large phase derivative.** On a fixed compact interior region $D$ in $(r,w,\ell)$, at every sufficiently late time in either direction,
  $$\Delta(t)\|\nabla_{r,w}g(t)\|_{L^2(D)}^2\ge c(g_{\rm in})>0.$$
  Also $\|g(t)-g_{\rm in}\|_{L^\infty(D)}\ge c'(g_{\rm in})/(1+|t|)$. The latter is a **phase** estimate. The product alone allows arbitrarily large derivatives.
* **A force estimate without a derivative on the right.** For each chosen $\alpha>0$, sufficiently small sorted launches satisfy $\Delta(t)\ge c_{\rm in,\alpha}\exp(-\alpha |t|)$ for $|t|\ge1$ by Corollary 15. The launch threshold depends on the rate. This is a lower bound on a possible approach to the minimum. It gives no upper bound on decay to any equilibrium.
* The waiting time in these conclusions is at most $C/\lambda$, where $\lambda$ is the radial $L^2(dr)$ norm on an interior annulus of the initial potential change normalized to vanish at the center. No lower ratio of $\lambda$ to the phase perturbation is assumed. On this scale the entire support is still confined for these launches by the companion confinement estimate.
* In a relatively open spherical class around this comparison, strict action order fails somewhere at every late time. There is a positive integrated derivative defect and a fixed open set of material starts in each time direction. At each late time a particle of this set has a duplicate of its transported height at the same stellar angle and momentum, or has left the specified action range. The duplicate may change. Theorem 14 gives the weighted derivative bound and uniform phase bound for this class. The force product uses sorting.
* With a different compact observation condition, the ordering and phase conclusions include every fixed $C^1$ perturbation direction on regular occupied actions at sufficiently small amplitude unless stationary and invisible. This covers arbitrary radial orbital phases, including an initially invisible change with current. The constants for a fixed direction can depend on that direction.

### A second observable for a moving star

Launch the velocity translate $g_*(x,v-\epsilon b(r)\widehat x)$ with $b=r$ or a fixed smooth nonzero profile compactly supported in $0<r<R_*$. For all sufficiently small nonzero $\epsilon$, the total radial streaming energy

$$
K(t)=\frac12\int_{\mathbb R^3}\frac{(\int w g\,dv)^2}{\rho(t,x)}\,dx
$$

with zero quotient in vacuum attains its global maximum **only at launch**. This rules out a second translate by any radial profile, including a reversal. For $b=r$ the absolute derivative of the square root of the moment of inertia also has its unique maximum there. Equality of a single density snapshot alone would be weaker. These results do not require bounds on future phase derivatives or on future support radii.

### What remains undecided

For each compact twist rectangle, at each label in that rectangle, one can select a particle confined to within $C\sqrt\mu$ in comparison action forever in the forward direction, where $\mu$ is the appropriate perturbation scale. A possibly different choice works backwards. This does not give a positive volume of such particles or control the outermost one. The all-particle estimate below has a finite horizon.

The strict inequalities permit infima at infinity equal to launch values. The phase estimates allow high gradients on increasingly thin sets. A scalar reading can move away from its extremum and then converge. Neither relaxation nor nonconvergence of the force follows. The precise target is in [the campaign contract](notes/CONTRACT.md).

## Other results in the packet

| Draft | Scope and limitation |
|---|---|
| [Visits](visits/main.pdf) · 13 pages | For each fixed small delay $\tau>0$, two near-minima of the scalar at arbitrary times are separated by less than $\tau$ or more than $c_\tau/\|F(0)-F_*\|_\infty$. The tolerance is $c_\tau\lambda^2$. There is also a local $C^{1,\beta}$ lower bound after a near visit. See Corollary 8 for the adjusted observation for nearby launches. |
| [Confinement](clocks/main.pdf) · 6 pages | With an initial negative energy ceiling, common support bounds for **every** particle through $c\varepsilon^{-7/6}(1+\log(1/\varepsilon))^{-5/2}$. Here $\varepsilon=\lambda+\sqrt{D_{\rm in}}$ uses the initial convex comparison cost. No iteration by restarting. |
| [Periods](periods/main.pdf) · 14 pages | A nonconstant spherical force and an exact return of the rotation average require $P\log(2+P)\ge c\log(1/\delta)$ under Theorem 1's central agreement, low momentum smoothness, Hölder and support assumptions. Theorem 8 gives $P\ge\delta^{-c}$ for a varying $C^2$ perturbation on compact regular actions. A force return suffices in the sorted subclass. |
| [Invisible changes in the shape of a star](paper/main.pdf) · 11 pages | In genuine 3D a Hilbert cube of steady shapes, each with trivial proper rotational symmetry, can share the stellar mass and energy, common exterior field, and the same phase histogram and rotation average **as each other**. A subfamily is quantitatively separated under Hamiltonian transport in uniform phase norm. A dynamical snapshot can still match an excluded steady force exactly and then depart quadratically. These are distinct launches. |

All five manuscripts and the underlying checks are local to this packet. The additional exploratory notes in the working directory are separate from the results. No claim of priority, submission or external validation is made.
