# Removing a shrinking boundary layer from the force test

This is a partial forward estimate in the spherical problem. It singles out a part of the sufficient slow-band cost controlled directly by initial data, without regularity of the transported cutoff, a frequency assumption, or decay on that part. It **does not** close the cost on the complement.

## A unit interval bound for actual trajectories

Write $j=|x\times v|$. On any provisional interval with a uniform density bound the acceleration has magnitude at most $C|x|$. A characteristic with $j>0$ satisfies
$$
 \int_I\frac{dt}{r(t)^2}\le C'/j
$$
on every interval of length at most one. Indeed its polar angle in the conserved plane is strictly increasing with derivative $j/r^2$. Consecutive zeros of any fixed in-plane Cartesian coordinate $u$ are separated by at least $\pi/\sqrt C$ by integration of $u''=-a(t)u$, $0\le a\le C$, against $u$ and the Dirichlet Poincaré inequality. Count crossings of this line, allowing the two partial angles at the ends. No velocity lower bound is required.

For signed spherical initial labels $g$, denote by $F[g](t)$ the force of their passive transport in the **full** solution. Shell integration and the angle bound give, by Tonelli,
$$
 \int_I \|F[g](t)\|_\infty dt
 \le \int |g(x,v)|\int_I r(t;x,v)^{-2}dt\,dx\,dv
 \le C'\int |g(x,v)|j^{-1}dx\,dv .
$$
The estimate also works on intervals far from launch or with labels assigned at any time. It depends only on the density bound during the interval. Radial labels form a null set.

## A data condition

Suppose on the launch positive side $f^0\le A H^k$ with $0<H\le H_{\max}$ and
$$
 \int_{0<H<d,\,j<b}j^{-1}dx\,dv\le C d b
$$
on the compact launch domain, for $0<d\le H_{\max}$, $0<b\le b_{\max}$, with $b_{\max}$ larger than all occupied $j$. This holds uniformly for roots close to stellar in $C^1$ on a common box with the stellar cutoff regular, extended with negative sign outside. In radial coordinates $r,w,v_\perp=|v-wn|$ the weighted measure is $8\pi^2 r\,dr\,dw\,dv_\perp$. For $r$ bounded below use $j=r v_\perp$ and split near the cutoff. If $|w|$ is bounded below, use $H_w$ at fixed $(r,j)$. Otherwise for small $j$ use $H_r$ at fixed $(w,j)$, bounded away from zero by stellar attraction and the small centrifugal term. For $b$ bounded below it suffices to prove the $O(d)$ bound by taking one nonzero derivative of $H$ in $(r,w,v_\perp)$ near the regular level. Near $r=0$ use polar variables $w=p\cos\theta,v_\perp=p\sin\theta$ in the velocity half-plane. On the cutoff collar $p$ and $|H_p|$ are bounded below. The angular length is $O(\min(1,b/r))$, cancelling the apparent loss against $r\,dr$. For $d$ bounded below the crude estimate follows by integrating $v_\perp\le b/r$ on the box. These arguments use finite coordinate patches with derivatives of fixed sign. They also apply to the moving roots in spherical.md.

Consequently the cost per unit interval from labels with $H<d,j<b$ is at most $C d^{k+1}b$. This gain uses no cancellation in the current and includes center crossings. In particular one can use $b=b_{\max}$ for the entire thin energy layer. For the glancing intersection $b=\sqrt d$ the gain is $d^{k+3/2}$.

## A sufficient test on the remaining labels

Use the notation and hypotheses of [Slow band, Theorem 1](../../../slow_band/paper/main.tex) and its small launch supremum and negative margin conditions. Fix $p>1/(k+1)$, $q>1$. On each unit block $I_i=[i,i+1]$, $i\ge1$, define the retained launch labels by
$$
 H\ge d_i=\lambda(1+i)^{-p},\qquad j\ge b_i=\lambda(1+i)^{-q}.
$$
Let $B_i$ be the force of those labels in the actual flow, using the **same** mask throughout the block enlarged by one on each side for the local time average $Q$. Then on every provisional interval $[0,T]$ with uniform density bound,
$$
 \int_1^{T-1}\|QF\|_\infty dt
 \le \sum_{i\ge1}\int_{I_i\cap[1,T-1]}\|QB_i\|_\infty dt
 + C_{p,q}(\lambda^{k+1}+\lambda).
$$
Indeed apply the estimate with $b=b_{\max}$ to the first excluded set and $d=H_{\max}$ to the second, then sum the enlarged blocks using the unit mass of the averaging kernel. The same proof for only the glancing intersection allows $p>1/(k+3/2)$. The weighted measure estimate applies equally to smooth masks between nested thresholds.

Thus for sufficiently small fixed $\lambda$ it suffices to bound the retained sum by a small constant up to each provisional stopping time. The standard continuation in Slow band, Theorem 1 then gives common confinement, force convergence and selection of the equilibrium by limiting particle energies. Uniform density on the provisional interval follows from bounded phase support and launch supremum. No actual bound on the retained sum follows here. The discarded force can affect the retained orbits, so one cannot evolve a truncated launch and use the resulting fields as $B_i$. Even a sharp estimate on the omitted layer leaves intact the interior echo problem.
