# A signed sum on one solution

16 December 2026. Consequence of [Drift §8](../drift/main.pdf), separate from the review archives. It inherits the proof obligations of Theorem 8. This identifies an estimate to prove. It supplies no decay for the sum.

Assume the near-star hypotheses of that theorem, including spherical force and common compact support. Take one quiet sequence $s_i$ with limiting field $F_0$ and limiting joint action measure $\mu_0$. No convergence of the action law away from this sequence is required. Use the original launch mass $dm=f(0,z)\,dz$. Follow its characteristics $Z_u(z)=(X_u,V_u)$ and set
$$
 j=|x\times v|,\quad I_u(z)=I_{U(u)}(Z_u(z)),\quad
 e_t(I,j)=E_{U(t)}(I,j^2).
$$
The same $j$ applies at all times. For a late time $t$, take $s_i>t$ and partition $[t,s_i]$ into arbitrary successive windows $[a,b]$. In every window use the **same** energy function frozen at $t$. Define
$$
 S_i(t)=\sum_{[a,b]}\int [e_t(I_b,j)-e_t(I_a,j)]\,dm.
$$
Then for constants independent of $t$,
$$
 c\|F(t)-F_0\|_X^2\ \le\ S(t):=\lim_i S_i(t)
 \le C\|F(t)-F_0\|_X^2 .
$$

Indeed the sum telescopes. Continuity on the common action domain and conservation of the Hamiltonian give
$$
 S(t)=\int E_{U(t)}\,d(\mu_0-\mu_t)
     =\mathcal H_{\mu_0}(U(t))-\mathcal H_{\mu_0}(W_0).
$$
Here $-W_0'=F_0$. The lower estimate is the strict comparison used in Corollary 9. For the upper estimate put $d=\|F(t)-F_0\|_X$. In the same linear interpolation, the initial derivative vanishes by self-consistency. The derivative at parameter $\tau$ is bounded in absolute value by $\tau d^2+d[(1-\gamma/4)\tau d+Cd^{6/5}]$ by the cutoff estimate of §8, with the vanishing initial derivative error understood before passing to the limit in the approximating wells. Integrating proves the other bound. In particular, an upper estimate tending to zero for this one signed sum suffices. A positive limsup instead gives separated force readings against the quiet times, even modulo rigid motions by the shell argument.

## Particle work interpretation

For $h>0$ restrict to $j\ge h$. Each window contribution on this set equals
$$
 \int_a^b\!\!\int_{j\ge h}
 \frac{\Omega_{U(t)}(I_u,j^2)}{\Omega_{U(u)}(I_u,j^2)}
 \left[\partial_u U(u,|X_u|)-
       \Pi_{U(u)}(\partial_u U)(I_u,j^2)\right]\,dm\,du.
$$
Here $\Omega$ is radial frequency at the indicated actions and $\Pi$ is frozen orbital time average. Differentiate the radial integral with respect to the well at fixed phase, as in Drift §6. Its derivative along the instantaneous Hamiltonian vector field is zero. The factor in the numerator is the action derivative of the fixed test. For fixed $h$ on a finite time interval the occupied radial range avoids zero, the energy margin excludes escape, and circular minima are nondegenerate since $(rM)' \ge M>0$ there. The action derivatives on regular levels extend at a circle by shrinking the two-turn integral to its quadratic limit. Equivalently the period tends to the harmonic period, the orbital average tends to the value at the minimum and the phase action is of quadratic order in the departure from the moving circle. Thus the chain rule holds through contacts as well. These finite-interval bounds allow time integration before any cutoff limit.

In fact the work formula is absolutely integrable on every finite window down to $j=0$. For $j>0$ let $r_c$ be the frozen circular radius and $D$ a common outer bound for the frozen orbits, given by the negative margin. For the effective potential $A(r)=U(u,r)+j^2/(2r^2)$, monotonicity of the enclosed mass $M$ and $r_cM(r_c)=j^2$ give
$$
 |A'(r)|=\frac{|rM(r)-j^2|}{r^3}
 \ge \frac{j^2}{D^4}|r-r_c|.
$$
On either side integrate from an interior radius to the turn on that side in absolute radial distance. Writing $y=|r-r_c|$ and $Y$ for its value at that turn gives $2(E-A(r))\ge j^2(Y^2-y^2)/D^4$. Thus the full period is at most $2\pi D^2/j$. The numerator frequency is bounded as in Corollary 9 and $\partial_u U$ is bounded by integrating the radial current over the fixed spatial box. The resulting $C/j$ majorant is integrable in launch mass since $d(j^2)=2j\,dj$. This proves the finite-window identity without an angular cutoff. It does not give absolute integrability over infinite time.

The omitted part of the **whole sum** when cutting off $j<h$ is $O(h^2)$ uniformly in the interval and partition. Telescope first, use the common energy bound and measure the launch region $j<h$ by the volume element $4\pi^2\,dr\,dw\,d(j^2)$ in the original bounded box with bounded height. This argument controls no sum of absolute window errors. The estimate poses a specific cancellation problem for the true time derivative of the potential with a fixed observation test, conditional on a quiet sequence. Resetting that test at each window would change the sum.
