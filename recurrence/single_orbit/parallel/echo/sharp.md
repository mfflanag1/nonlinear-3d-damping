# Sharpness against the original Lane–Emden force

The power $5/2$ in the spherical unit-time absolute work estimate of [work.md](work.md) is optimal for the **specified star itself** in the class with fixed box, bounded phase height, stellar mass and classical regularity. Here is a construction using stationary solutions. The samples lack connected positivity and uniform phase derivative bounds. They do not give recurrence or optimality within a small phase $C^1$ ball.

## Filling an annulus with nearly circular orbits

We detail a positive right inverse for an annular density. The potential $U$ is spherical Newtonian from a bounded nonnegative density. On an annulus $(a,c)$ of bounded length away from zero, put $\ell_0(r)=rM(r)$ where $M$ is enclosed mass. Assume
\[
 C^{-1}\le \ell_0,\ell_0'\le C,\qquad
 s(r)^j |\partial_r^j \ell_0'(r)|\le C,\quad 0\le j\le 12,\qquad
 s(r)=\min(r-a,c-r).
\]
Let $u$ be the desired **radial mass per unit radius**, positive inside, satisfying
\[
 s^j |u^{(j)}|\le Cu\qquad (0\le j\le 10).
\]
Suppose $u=o(s^4)$ at the endpoints. Then a nonnegative $C^1$ steady phase density in this potential has exactly this radial mass and vanishes off the annulus. Its pointwise height at radius $r$ is bounded by $C' u(r)/s(r)^2$, and occupied particles have $|w|\le C's(r)$ in radial velocity. Constants are uniform given the displayed bounds, upper radius bound and positive inner radius bound. This inverse uses an infinite sum only within the annulus.

For an angular momentum square $\ell=\ell_0(y)$, the effective potential $V_\ell(r)=U(r)+\ell/(2r^2)$ has its minimum at $y$. Indeed $V_\ell'=(\ell_0(r)-\ell)/r^3$, of the indicated signs even outside the annulus by monotonicity of $rM(r)$. Write
\[
 V_{\ell_0(y)}(r)-V_{\ell_0(y)}(y)=(r-y)^2 B(r,y)
\]
with $B$ positive above a fixed lower bound on the annulus. On intervals of size comparable to $s(y)$ away from the endpoints by a comparable distance, $B$ has bounded derivatives through order 11 in coordinates scaled by that size. This follows by integrating $V'$ and writing the difference of $\ell_0$ as an integral of $\ell_0'$. Select a nonnegative smooth cutoff $\phi$ supported on $[0,1)$ as a function on the nonnegative half-line, positive on $[0,1/2]$. Set
\[
 N(y)=\int_{\mathbb R^2}\phi(p^2/2+z^2 B(y,y))\,dp\,dz .
\]
It is bounded above and below and has the same local derivative bounds.

For a smooth signed amplitude $h(y)$ supported on an interior interval with scale $s_0$ comparable to $s(y)$ throughout, use radial phase density
\[
 P_\delta[h]=\frac{h(y)}{4\pi^2\ell_0'(y)\delta^2 N(y)}
 \phi\left(\frac{w^2/2+V_\ell(r)-V_\ell(y)}{\delta^2}\right),
 \qquad \delta\ll s_0.
\]
Extend by zero outside its angular range. It is stationary by the two integrals of motion. It has $|w|+|r-y|\le C\delta$ on its support by the minimum property. Its radial mass per unit radius, using $dx\,dv=4\pi^2\,dr\,dw\,d\ell$ on these functions, is
\[
 T_\delta h(r)=\int_{\mathbb R^2}
 h(r+\delta z)\,
 \frac{\phi(p^2/2+z^2B(r,r+\delta z))}{N(r+\delta z)}\,dp\,dz .
\]
The integrals can be restricted to a fixed compact rectangle. Only points near the amplitude support need to be evaluated.

Use a nonnegative smooth partition of unity $\theta_j$ in $(a,c)$ on intervals with lengths $s_j$ comparable to the distance to the boundary. Enlargements by a small fixed multiple of $s_j$ still have this comparability, bounded overlap, and comparable scales wherever they intersect. Such a partition is obtained from overlapping dyadic dilates of one cutoff on either side and a middle cutoff, normalized by their sum. Derivatives through order 10 are bounded by $C_i s_j^{-i}$. On each enlargement $u$ is comparable to a value $u_j$ by the first derivative bound. Let $\lambda>0$ be a sufficiently small fixed constant and run on each interval
\[
 h_{j,0}=\theta_j u,\qquad \delta_{j,n}=\lambda s_j 2^{-n},\qquad
 h_{j,n+1}=(I-T_{\delta_{j,n}}) h_{j,n}.
\]
Since $\sum_n\delta_{j,n}=2\lambda s_j$, the supports stay within the stated enlargements. Below all derivatives of amplitudes are in coordinates scaled by $s_j$.

We give the convergence estimates to ensure positivity and classical regularity. For $k=10$, $T_\delta$ has norm at most two on a fixed weighted $C^k$ norm equivalent to the ordinary one, uniformly in $j$ and small $\lambda$. Indeed the top derivative in differentiating the integral at order $i$ has multiplier with integral $1+O(\delta/s_j)$ by normalization on the diagonal. The remaining terms are bounded by $C\sum_{l<i}\|h^{(l)}\|_\infty$ in scaled coordinates. Sum with weights $\tau^i$ for a fixed sufficiently small $\tau>0$. Also
\[
 \|(I-T_\delta)h\|_\infty\le C(\delta/s_j)\|h\|_{C^1}
\]
by the same formula. Thus $\|h_{j,n}\|_{C^{10}}\le C 3^n u_j$. By the elementary scaled interpolation inequality
$\|h\|_{C^1}\le C\|h\|_\infty^{9/10}\|h\|_{C^{10}}^{1/10}$
for compactly supported functions on the line (use the order nine Taylor polynomial on a mesh with spacing $(\|h\|_\infty/\|h\|_{C^{10}})^{1/10}$ and differentiate by polynomial interpolation), we obtain
\[
 \|h_{j,n}\|_\infty\le C_0\lambda\,64^{-n} u_j\qquad(n\ge1).
\]
Indeed $n=1$ follows with enlarged $C_0$. In the induction the ratio of the bound for the next iterate to the claimed bound is at most $C\lambda^{9/10} C_0^{-1/10}(192^{1/10}/2)^n$, which is small. Interpolation now gives $\|h_{j,n}\|_{C^1}\le C u_j(3^{1/10}64^{-9/10})^n$ including $n=0$.

Take the sum of the phase densities $P_{\delta_{j,n}}[h_{j,n}]$. For fixed $j$ their supremum series is bounded by $C_\lambda u_j/s_j^2$, and the series of first derivatives by $C_\lambda u_j/s_j^4$. Indeed differentiating the argument of $\phi$ loses at most $C/\delta$ since the energy defect is quadratic transverse to the circle of minimum energy. Equivalently its derivatives in $w,r,y$ are $O(\delta)$ before dividing by $\delta^2$. The derivative of the amplitude costs $C/s_j$ times its scaled norm. The geometric factor $8\cdot3^{1/10}64^{-9/10}$ is less than one. Coordinates are regular on this annulus and $y'(\ell)$ is bounded. Local finite overlap and $u=o(s^4)$ give a $C^1$ extension by zero. The radial mass is $\sum_j\theta_j u=u$ by telescoping.

Finally at each $y$ some $\theta_i(y)$ is bounded below by a fixed positive constant. Every higher correction at that $y$ has comparable spatial scale $s_j\asymp s_i$. For all $n\ge n_0$ with $n_0$ a fixed sufficiently large integer, its support in energy is inside the region where the $i$-th leading cutoff is bounded below. To cover **also the first corrections**, replace $2^{-n}$ throughout the iteration by $L^{-n}$ with one fixed sufficiently large $L\ge2$ and $64^{-n}$ by $L^{-6n}$. Then $L^{-1}\max s_j/s_i$ is below $1/2$ on these overlaps. All estimates above hold with constants depending on $L$ by the same proof, since $(3L^6)^{1/10}/L<1$ and $L^3 3^{1/10}L^{-54/10}<1$. Choose $L$ first and $\lambda$ small last. The sum of absolute higher corrections is then at most $C_L\lambda\,u(y)/(\lambda s_i)^2$ at such points, dominated by the leading term of index $i$. At points not supporting corrections all terms are nonnegative. This proves the inverse assertion.

## Making the inner force coincide up to a thin transition

Let the Lane–Emden radius be $R$, $s_*(r)=e_0-U_*(r)$, and $\rho_*=C_* (s_*)_+^n$ with $n=k+3/2>5/2$. First select a fixed isotropic core in this potential with density $D(s_*)\le\rho_*$ equal to $\rho_*$ near the center and zero on a neighborhood of the surface. For $0<S<s_*(0)$ put
\[
 D(s)=C_*s^n H(1+L^{-1}\log(s/S))\qquad(s>0)
\]
and extend by zero to $s\le0$. Here $H$ is the integral, normalized to total one, from $-\infty$ to its argument of $t^{20}(1-t)^{20}$ on $[0,1]$ extended by zero. For large fixed $L$ this is convex. Indeed the sign of $D''$ is that of
\[
 n(n-1)H+(2n-1)H'/L+H''/L^2.
\]
Where $H''<0$, $H$ is bounded below by $1/2$. The isotropic law
\[
 p(q)=\frac{1}{\sqrt8\pi^2}\int_0^q D''(s)(q-s)^{-1/2}\,ds,\qquad q=s_*-|v|^2/2
\]
is nonnegative and $C^1$, extended by zero for $q\le0$. Direct integration in velocity gives $D(s_*)$, since $\int_s^t(q-s)^{-1/2}(t-q)^{1/2}dq=\pi(t-s)/2$. Write $a$ for the positive radius with $s_*(a)=S$. The residual density $\rho_*-D$ is positive outside $a$ up to $R$ and vanishes to order 21 at $a$ from the right.

For small $b>0$ put $c=R-b$ and $\xi=b^{n/2}=o(b)$. Prescribe the inner assembly density
\[
 \rho_b(r)=\rho_*(r) H((c-r)/\xi)
\]
and let $U_b$ be its Newton potential. On $r\le c-\xi$ the force equals the original one. In particular the isotropic core above, with no change in phase coordinates, is stationary in this potential since it vanishes before reaching the modified region. Fill the residual on $(a,c)$ by the inverse just proved, with $u=4\pi r^2(\rho_b-D(s_*))$.

For clarity the estimates in the inverse are uniform here. Inside the star near its surface $s_*\asymp R-r$ by $U_*'=M_*/r^2$, and $|\partial_r^j\rho_*|\le C_j(R-r)^{n-j}$ up to order 12 by differentiation of the radial Poisson equation. Indeed $|\partial_r^j s_*|\le C_j (R-r)^{1-j}$ follows inductively from $s_*''=-2s_*'/r-4\pi C_*s_*^n$. Derivatives of the taper in its transition are bounded by $C_j H((c-r)/\xi)/(c-r)^j$ up to order 12. At $a$ use the fixed order of vanishing of the residual. Away from both edges the derivative bounds are immediate by positivity on fixed compact subintervals. This proves all weighted derivative bounds for $u$ and $\ell_0'=M_b+4\pi r^3\rho_b$, with $\ell_0'$ bounded below by the fixed mass inside $a$. Also $u/s^2$ is uniformly bounded. In $c-r\le\xi$, use $u\le C b^n((c-r)/\xi)^{21}$ and $\xi^2=b^n$. In $\xi<c-r\le b$, use $u\le C b^n$. Farther inward near the outer edge use $u\le C(c-r)^n$. At either endpoint $u=o(s^4)$ for each fixed $b$, without asserting uniform first derivative bounds for the lift. Thus the prescribed density is realized exactly by a classical equilibrium of bounded phase height.

## Completing the mass and estimating work

The mass removed is $\eta\asymp b^{n+1}$ from the exterior layer. Replace it by a stationary annulus strictly outside $2R$ with fixed outer radius, using the shell insertion in [work.md](work.md) with $\delta=L'\eta$ for sufficiently large fixed $L'$. The core and annular lift are unaffected by the exterior force. Mass, center, momentum and spin are as required. The total phase height and phase support box are bounded uniformly as $b\downarrow0$. The field error relative to the star vanishes inside $c-\xi$, is bounded by $C\eta$ everywhere and equals $\eta/r^2$ in magnitude for $R<r<2R$. Thus $d\asymp\eta$.

On the replacement shell, work over one unit is $O(\eta^{5/2})$ by its mass, force difference and radial speed bound. In $c-\xi<r<c$ the mass is at most $C b^n\xi$, the field difference at most $C b^n\xi$, and the lift has $|w|\le C\xi$. Its work is at most
\[
 C b^{2n}\xi^3=C b^{7n/2}=o(b^{5(n+1)/2})
\]
since $n>5/2$. There are no other occupied points with nonzero work. Hence $E_I\le C d^{5/2}$ against the fixed comparison star. This verifies sharpness in the stated class.
