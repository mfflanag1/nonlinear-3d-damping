# The outer reserve rules out slow precession of screened tori

A secular obstruction for actual solutions, without any assumption of matching the moving equilibrium phase law after launch. The incoming restriction concerns only a thin high-energy band. No constraint on the amplitude or phase correlations of the lower-energy population is needed in the first version. The proof uses the dynamics of orbital planes on that high band, as in [Forward XIV](../../../../beyond/secular/main.tex), with a simpler limit here because the proposed force is prescribed.

## Statement

Fix a spherical precursor $U_b$ from the central Plummer preparation in the main paper at zero marker amplitude. Its energy is $H_b=|v|^2/2+U_b(r)$, stellar mass $M$, cutoff $e_0<0$, and stellar radius $R_*$. In a collar of $e_0$ the phase law is $G(E)=C(e_0-E)_+^k$. Fix finitely many nonzero profiles $W_i$ from disjoint trapped tori in the central patch. Consider
\[
 W(s,x)=D(r)+\sum_i b_i W_i(a_i(s),x),\qquad 0\le s\le S ,
\]
where $D$ is a fixed smooth radial adjustment supported in the interior, $b_i\ne0$ are fixed, and the unit axes $a_i$ are $C^1$ and initially pairwise nonparallel even up to sign. The fixed precursor is chosen sufficiently close to the original star as specified below. All parameters except $\epsilon$ are then fixed. This includes the first-order term of the radial energy normalization. Higher order smooth radial terms of order $\epsilon^2$ fit the error allowed below.

Suppose actual nonnegative classical Vlasov–Poisson solutions with a common initial box satisfy on some high-energy band $H_b\ge e_0-\delta$ at launch
\[
 f_\epsilon(0)=G(H_b+\epsilon W(0))+o(\epsilon)
 \quad\text{uniformly},\qquad
 \operatorname{supp} f_\epsilon(0)\subset\{H_b\le e_0+C\epsilon\}.
\]
For $\delta$ we may take any fixed sufficiently small positive number. In particular all low-energy signed markers and streams confined below the band are allowed. No rotational symmetry of the solution is assumed. If
\[
 \int_0^{S/\epsilon}\!
 \|F_\epsilon(t)+\nabla U_b+\epsilon\nabla W(\epsilon t)\|_\infty\,dt
 \le C\epsilon ,                                                     \tag{1}
\]
then **all axes are constant**. In particular a nonconstant collective precession, even a rigid one, is impossible to accuracy $O(\epsilon^2)$ in force over the inverse-amplitude scale in this class. For a fixed nonconstant path the left side divided by $\epsilon$ must actually tend to infinity, since a bounded subsequence would suffice. The proof does not suppose the force error is integrable through infinity.

There is a second version with larger force errors. In slow variables put $B_\epsilon(s)=(F_\epsilon(s/\epsilon)+\nabla U_b)/\epsilon$. Replace (1) by
\[
 B_\epsilon\longrightarrow-\nabla W
 \quad\text{strongly in }L^2([0,S]\times\mathbb R^3),                \tag{2}
\]
and assume a common phase box over the time interval, the same high-band launch condition, and
\[
 u_\epsilon=(f_\epsilon(s/\epsilon)-G(H_b))/\epsilon
 \quad\text{bounded in }L^2(ds\,dx\,dv)\quad
             \text{on }H_b>e_0-\delta,\qquad
 \operatorname{supp} f_\epsilon\subset\{H_b\le e_0+o(1)\}.          \tag{3}
\]
In both statements the high-band launch condition can be relaxed to weak convergence of the angularly projected initial data as in the proof, retaining the $O(\epsilon)$ sup error for the first version. These are trajectory tests, not initial small-data estimates for the unrestricted decision problem.

## Localization and the fast motion

Under (1), every occupied trajectory satisfies
\[
 \frac d{dt}(H_b+\epsilon W(\epsilon t,X_t))
 =\epsilon^2 W_s(\epsilon t,X_t)+V_t\cdot
 (F_\epsilon+\nabla U_b+\epsilon\nabla W)(t,X_t).
\]
Stop at the first hit of a fixed larger negative $H_b$ ceiling. Speeds before that time are bounded, so the full energy change is $O(\epsilon)$ and the stop is impossible. This proves a common box and $H_b\le e_0+O(\epsilon)$ on support. The same argument backward applies to labels with $H_b$ near cutoff at observation, even if unoccupied. Thus $u_\epsilon$ is uniformly bounded in supremum in a smaller collar below and immediately above $e_0$. In (1) the force errors in slow time divided by $\epsilon$ tend to zero in $L^1_s L^\infty_x$. Under (2)–(3) use the stated bounds. A weak subsequential limit $u$ of $u_\epsilon$ in the collar vanishes above cutoff in either case. Uniform bounds in the first version are needed only on a fixed bounded region of phase space.

We use high regular actions $I=(E,j)=(H_b,|x\times v|)$ slightly below $e_0$ and with small $j>0$. The radial turns are simple. For almost every such action the fast motion averages on the full orbit torus. To check the needed twist, the half apsidal advance $I_{\rm aps}(E,j)$ has derivative at zero
\[
 D(E)=\int_0^{r_a}\frac{w(r)^{-1/2}-w_h(r)^{-1/2}}{r^2}\,dr,\quad
 w=2(E-U_b),\quad w_h=w(0)(1-r^2/r_a^2).
\]
Here $r_a$ is the outer radial turn at $j=0$. This is the harmonic subtraction in [symplectic.md](symplectic.md). It is strictly positive for the original star at $E=e_0$. It stays positive for the preparation with sufficiently small central changes: the outer simple turn is unchanged, the near-zero integrand is bounded uniformly by the uniform bounds on $U_b'(r)/r$ from the density bound, and on the remaining region use uniform convergence of the potentials. It is continuous for $E$ near $e_0$. The derivative in $j$ extends continuously there. For details near zero use $u=r\sqrt w$, $dr/r=(1+u^2 b(u,E))du/u$ with $b$ smooth by the regular even central expansion. The half angle term up to a fixed small radius is
\[
 \arccos(j/u_*)+
 j\int_0^{\sqrt{u_*^2-j^2}} b(\sqrt{v^2+j^2},E)\,dv .
\]
At the outer simple turn remove the square root by $r=r_+(E,j)-z^2$, and on the intermediate interval differentiate directly. Thus the apsidal rotation is irrational off a null set by the strictly positive derivative for small $j$. The radial period $T(I)$ is bounded there and continuous up to $(e_0,0)$ by the same substitutions.

Denote the unit angular momentum by $n$. The invariant averaging operator $\Pi$ integrates over the angle in the orbit plane, followed by radial time with the two signs of radial velocity. In particular $\Pi V$ on a spatial test takes the great-circle average normal to $n$ followed by radial time averaging. This follows by returning after one radial period, when the angle in the plane is translated by twice the half advance. Invariance under an irrational rotation implies constancy in that angle by Fourier series. The reduced phase measure is $d\mu=8\pi^2 j T(I)\,dE\,dj\,d\sigma(n)$, where $\sigma$ is probability sphere area, by radial velocity change of variables. In particular $1/j$ is integrable. Work on a small open band of these actions. All orbits reaching a sufficiently thin spatial collar just inside $R_*$ are in this band up to null sets, because $E\ge U_b(r)$ and $j\le r\sqrt{2(e_0-U_b(r))}$ there.

## The necessary secular equation

Use the bracket $\{L,K\}=\nabla_x L\cdot\nabla_v K-\nabla_v L\cdot\nabla_x K$ and the orientation bracket
\[
 [L,K]_j=j^{-1} n\cdot(\nabla_n L\times\nabla_n K).
\]
Passing to the weak limit in the fast equation on the band gives
\[
 \{u,H_b\}+\{G(H_b),W\}=0,\qquad
 u=h+G'(E)W,\qquad h=\Pi h .
\]
Indeed $\epsilon\partial_s u_\epsilon$ tends to zero distributionally and the term from $u_\epsilon B_\epsilon$ is multiplied by $\epsilon$. Products against fixed compact tests are bounded by (1) and the uniform height bound on $u_\epsilon$, or by (2)–(3). Set $q=\Pi u$, $A=\Pi W$, so $h=q-G'(E)A$.

For a smooth invariant test $\psi(I,n)$ compact in the regular band, the background pairing against the perturbing force cancels exactly:
\[
 \int G(H_b)\{\psi,V(x)\}\,dx\,dv
   =\int V(x)\{G(H_b),\psi\}\,dx\,dv=0 .
\]
The same cancellation holds with $G'(E)$ in place of $G$ for these tests. After division by the slow factor, the equation for $q$ is
\[
 \frac{d}{ds}\int q\psi\,d\mu
   =\int u\{\psi,W\}\,dx\,dv
   =\int q[\psi,A]_j\,d\mu,\qquad q(0)=G'(E)A(0).                 \tag{4}
\]
For the first equality use strong force convergence against the weak phase limit as specified above, with the initial term from the launch. In the second, the $G'W$ contribution vanishes by testing with $W^2/2$. The average of $\{\psi,W\}$ equals $\{\psi,\Pi W\}$ because the Hamiltonian flow of the compact invariant $\psi$ commutes with that of $H_b$ and preserves volume. Equivalently use almost everywhere time averages and continuity of averaging as an $L^2$ projection, then differentiate the commutation on smooth tests. On invariants this bracket is exactly the displayed orientation bracket by the angular momentum brackets and centrality of $E,j$. The omitted $G'A$ term integrates to zero by sphere area preservation. Formula (4) requires only the indicated weak projected initial value.

On compact subbands this is linear transport in the given $A(s)$, with smooth coefficients on each sphere. The weak equation has the unique solution along its area-preserving characteristics, by testing with backward-transported smooth functions and exhaustion. Thus
\[
 \partial_s h+[h,A]_j=-G'(E)\partial_s A,\qquad
 |h(s,I,n)|\le C |G'(E)|\int_0^s|\mathbf a'(\tau)|\,d\tau,          \tag{5}
\]
where $\mathbf a$ denotes all axes. This bound has no $1/j$ loss. In particular (4) need not use uniqueness of the full nonlinear secular equation.

## What a thin surface collar detects

Choose $V$ smooth and supported in the outer spatial collar described above. In that collar $W=0$, so Poisson and force convergence give $\int u V\,dx\,dv=0$ distributionally in slow time. No low-energy action can contribute at this radius. The possible layer above cutoff disappears weakly by the phase bound and support condition. Consequently
\[
 \int h\,\Pi V\,d\mu=0 .
\]
Differentiating with (5) yields
\[
 \left|\int G'(E)\partial_s A\,\Pi V\,d\mu\right|
   \le C_V\int_0^s|\mathbf a'(\tau)|\,d\tau .                     \tag{6}
\]
The differentiated integral is justified by band exhaustion: rotation of the spatial functions under $\Pi$ bounds their angular derivatives uniformly, and $1/j$ is integrable against $|G'|\,d\mu$. Thus the error from the transported mismatch is controlled even on nearly radial transits.

We show that finitely many such $V$ recover every angular tangent at the initial configuration from the left hand side, before taking absolute values. Define
\[
 L(V,\mathbf a)=\int G'(E) A(\mathbf a)\,\Pi V\,d\mu .
\]
At fixed $x=r e$ its spatial density as a functional of $V$ is $\int G'(H_b) A(I,n)\,dv$ on occupied velocities. For $r\uparrow R_*$ divide by $\int G'(H_b)\,dv\ne0$. The result and its first axis derivatives converge uniformly in $e$ to
\[
 \mathcal F^2 B_{\mathbf a}(e),\qquad
 B_{\mathbf a}(e)=
 \frac{\displaystyle\int_0^{R_*}
 W(\mathbf a,re)\,[2(e_0-U_b(r))]^{-1/2}\,dr}
 {\displaystyle\int_0^{R_*}[2(e_0-U_b(r))]^{-1/2}\,dr},
\]
where $\mathcal F$ is probability great-circle averaging. Indeed all the contributing actions tend to $(e_0,0)$ and the first great-circle average is in $\Pi W$. Radial time averaging tends uniformly to the displayed expression by the turn substitutions (the marker supports avoid both endpoints). At fixed $x$ the direction $n$ is uniformly distributed on the circle perpendicular to $e$ under the velocity weight, supplying the second average. The constant radial contribution has zero angular derivative.

Each torus contributes a nonzero even zonal function $B_i(a_i\cdot e)$ vanishing on an open neighborhood of both poles. Indeed directions near the axis avoid the torus, and the equatorial line crosses its positive interval. Thus its Legendre expansion has infinitely many nonzero coefficients of even degree. Great-circle averaging multiplies degree $l$ by $P_l(0)$, nonzero for every even $l$, by rotational symmetry and evaluating the zonal polynomial on its axis. If a tangent $(v_i\perp a_i)$ annihilates every $L(V,\cdot)$ derivative, then at every even degree
\[
 \sum_i c_{il}\,\partial_{v_i} P_l(a_i\cdot e)=0 ,
\]
where $\partial_{v_i}$ differentiates the axis and each sequence $c_{il}$ is nonzero at unbounded degrees.

For large $l$ the tangent functions from the different axes are linearly independent, including both tangent directions per axis. Indeed their Gram matrix times $2l+1$ is the mixed derivative of $P_l(a\cdot b)$ by the spherical harmonic addition identity. Its diagonal two-by-two blocks in orthonormal tangent frames equal $P_l'(1) I=l(l+1)I/2$. At distinct nonparallel axes the entries are $O(l^{3/2})$. To see this use
\[
 P_l(\cos\theta)=\frac1\pi\int_0^\pi
       (\cos\theta+i\sin\theta\cos u)^l\,du .
\]
This identity follows by summing the generating series via the elementary integral of $(a+b\cos u)^{-1}$. Away from zero and $\pi$, differentiating at most twice costs $O(l^2)$ and the remaining powers have integral $O(l^{-1/2})$ by the squared modulus $1-\sin^2\theta\sin^2u$. The diagonal dominates for fixed finitely many axes. Taking arbitrarily large nonzero degrees for each index gives $v_i=0$ for all $i$.

By finite dimensionality there are finitely many tests $V$ with jointly injective derivative. This persists with uniform lower bound in a neighborhood of the initial configuration. Applying (6) there gives
\[
 |\mathbf a'(s)|\le C\int_0^s|\mathbf a'(\tau)|\,d\tau.
\]
Gronwall and continuation prove the assertion. In particular no stiffness or rigidity of the low-energy orbit families has been assumed.

## Limits

This is a constraint from weak high-energy phase limits and the actual force in a collar, not a reconstruction of the full phase law from the force. Nonzero initial projected high-energy streams, leading field changes outside the tori, fast force oscillations preventing (2), and unbounded normalized phase mismatch can evade it. The time scale and field accuracy matter. No conclusion about every classical solution from small phase $C^1$ data follows.

## A force-only version after preparation at a decreasing spherical law

For the exterior-reserve precursor in [MARKER.md](../smooth/MARKER.md), choose the increasing log step as in [symplectic.md](symplectic.md) so that its phase law $G_b$ is strictly decreasing below the reserve cutoff and globally Lipschitz on the accessible energy range. Use that cutoff and its radius in place of $e_0,R_*$. The density decreases strictly, hence the same apsidal twist argument applies. The proof above uses only positivity and continuity of $-G_b'$ in the interior of the high band: normalization of each surface average cancels its possibly very small magnitude.

In this case (2) on a common box suffices after the stated high-band launch and an $O(\epsilon^2)$ bound on the initial convex defect
\[
 \mathcal D(f)=\int(C(f)-C(f_b)+(H_b-e_0)(f-f_b))\,dx\,dv,
 \quad C'(y)= e_0-G_b^{-1}(y),\qquad C'(0)=0 .
\]
Extend the inverse linearly above peak if necessary. Indeed uniform convexity follows from the Lipschitz bound of $G_b$. Energy and Casimirs give
\[
 \mathcal D(f(t))=\mathcal D(f(0))
   +(\|F_f(t)-F_b\|_2^2-\|F_f(0)-F_b\|_2^2)/(8\pi).
\]
Integrating in slow time, (2) bounds $\int\mathcal D$ by $C\epsilon^2$. This gives the phase $L^2$ estimate in (3), and also $\int (H_b-e_0)_+ f\,dx\,dv\,ds=O(\epsilon^2)$. Thus every weak $u$ vanishes above cutoff by first testing a fixed positive distance outside and then exhausting. This is the only use of the support threshold in (3). The convex assumption holds, for example, for the exact stationary markers at launch plus arbitrary $O(\epsilon)$ changes on compact interior patches of strict slope. On a shifted isotropic law $G_b(H_b+\epsilon W)$ the pointwise convex defect costs $O(\epsilon^2)$ by Lipschitz continuity of $G_b$ and the energy shift, including the cutoff layer.

In fact a common box is unnecessary in this last argument. The angular tests have compact phase support. For the spatial tests the discarded high velocity tail beyond any fixed velocity containing a fixed enlargement of the stellar sublevel costs $O(\epsilon)$ in normalized phase $L^1$ by the same penalty estimate. The same conclusion applies directly at a pure stellar background for any prescribed family of localized toroidal potential profiles of the displayed form, whether or not these profiles come from exact steady laws. This is relevant on inverse-amplitude intervals where a candidate limit is a finite-dimensional family of shapes.
