# A one-turn resonance tests a whole stellar core

Local proof draft. This proof needs no angular analyticity and uses only the initial phase \(C^1\) bound and common box for regularity of the particles. Its exact exclusion requires a restriction on the temporal spectrum of the **force**. For unrestricted time dependence there is an edge estimate below.

## The result

Fix a compact isotropic Lane–Emden star of the question and common phase box. Let \(T_*(q)\) be the stellar radial period from center to next center at speed \(q\) strictly inside the occupied central velocity ball and away from zero. Choose any closed interval \(I\) inside the open range of these periods. There are constants \(C,\delta,a_0>0\) with the following property.

Suppose a classical solution with spherical force, in the box for all positive times, is initially within \(\delta\) in phase \(C^1\). Its simultaneous rotation average \(g\) is periodic with period \(P\), and for some positive integer \(m\)
\[
 L=mP\in I .
\]
This hypothesis includes every sufficiently short phase period when \(I\) has positive length. The force is stationary outside \(r\le a\le a_0\). Write \(F=-\nabla U\) with \(U(t,a)=0\) and, for \(0\le y\le A=a^2\), set
\[
 G(t,y)=U_t(t,\sqrt y),\qquad M(y)=\sup_t|G(t,y)|,\qquad N(y)=\sup_t|G_t(t,y)|.
\]
Then for each \(0<w<A\)
\[
 M(w)\le C\int_w^A\left(\frac1{\sqrt{y-w}}+\frac1{\sqrt w}\right)(M(y)+N(y))\,dy. \tag{1}
\]
In particular the force is stationary if it has finite temporal Fourier degree. The degree can be arbitrarily large and can grow across a family. More generally a nonzero pulse requires unbounded ratios of time derivative to amplitude on every outer layer of its true support, in the precise forms below. The theorem includes positive or sign-changing profiles at arbitrary amplitudes consistent with the initial hypotheses. No independent smallness of the changing part relative to the initial perturbation occurs.

## Finite-time control

The average \(g\) is transported by the same spherical force and generates it. Periodically extend this solution to all times. On every fixed interval the phase \(C^1\) error remains \(o(1)\), with constants depending on the interval and box. To be precise, the sup error is bounded by Gronwall along characteristics using the bounded stellar gradient and the radial enclosed mass formula, which gives force error in \(C^1\) bounded by the phase sup error. The flow and inverse flow are then close in \(C^1\) by their variational equations and the Lipschitz stellar force derivative. Composing the initial data with inverse flows gives phase gradient convergence by uniform continuity of the stellar gradient, with rate only \(o(1)\) if that gradient is not Lipschitz. Thus only the sup error needs the linear rate. Periodicity with \(P\le\max I\) makes these bounds uniform. Continuity and spherical integration give
\[
 U_r(t,r)=rH(t,r),\qquad
 H=4\pi\int_0^1 u^2\rho(t,ru)\,du .
\]
Here \(H,H_r,H_t\) are bounded and continuous. Also \(U_{rt}=-4\pi J\) where \(J\) is radial current, so \(U_{tt}\) exists continuously by the phase equation.

The stellar radial period has strictly positive speed derivative on the relevant compact speed band. Indeed for radial apocentre \(R\) it equals
\[
 2\int_0^1 \left(2\int_z^1 u\,M_*(Ru)/(Ru)^3\,du\right)^{-1/2}dz,
\]
where \(M_*\) is stellar enclosed mass. The mean density has strictly negative derivative at positive interior radii. Differentiation under the integral costs only the integrable endpoint factor \((1-z)^{-1/2}\), and \(R\) increases with positive derivative in speed.

## Closing one turn

At time \(t\) start at \((b e_1,p e_2)\), where \(0<b\le a\). Choose \(p=p(t,b)\) so that \(X\cdot V=0\) at time \(t+L\), near the next pericentre. Indeed for the star at \(b=0\) the function vanishes at \(p=q=T_*^{-1}(L)\) and its derivative in \(p\) is \(-q^2 T_*'(q)\) by differentiating the crossing identity. Uniform flow convergence gives a unique nearby root and \(|\partial_b p|\le C\), with \(p\) in a fixed small neighborhood of \(q\). The final radius \(b'\) is small and speed \(p'\) near \(q\). Both endpoints are strict radial minima by \(d(X\cdot V)/dt=|V|^2-r^2H\). The trajectory is outside the core except for the initial and terminal legs. Indeed on a fixed small time neighborhood of each endpoint this derivative is uniformly positive, and on the intervening compact interval the reference diameter stays uniformly away from zero.

Conservation of angular momentum gives \(bp=b'p'=j>0\). Periodicity and simultaneous rotation invariance imply
\[
 g(t,b e_1,p e_2)=g(t,b'e_1,p'e_2).
\]
For fixed \(j\), \(g(t,(j/u)e_1,u e_2)\) is strictly decreasing for \(u\) near \(q\) and small \(j\), uniformly by the stellar slope and phase \(C^1\) convergence. Thus \(p=p'\) and \(b=b'\). In particular the total work of \(U_t\) between the turns is zero. The terminal segment is the backwards trajectory from the original turn modulo a rotation and the time shift \(L\). This argument produces the resonant circle directly, without a conjugacy theorem.

## Abel equation and bounds

Set \(z=b^2\). For each sign \(\epsilon=\pm1\), let \(\tau_\epsilon(z,y)>0\) be the elapsed time from the turn to squared radius \(y>z\) in that direction, suppressing the fixed \(t\). Define
\[
 S_\epsilon^2(z,y)=p^2-y\int_0^1
 H(t+\epsilon\tau_\epsilon(z,\xi),\sqrt\xi)\,d\theta,
 \qquad \xi=z+\theta(y-z).
\]
Integrating the radial equation with centrifugal term gives squared radial speed \((1-z/y)S_\epsilon^2\). Thus \(S_\epsilon\) is bounded above and below by positive constants and
\[
 \partial_y\tau_\epsilon=\frac1{2\sqrt{y-z}\,S_\epsilon},\qquad
 \tau_\epsilon\asymp\sqrt{y-z}.
\]
The zero work identity reads
\[
 0=\int_z^A \frac{K(t,z,y)}{\sqrt{y-z}}\,dy,
 \quad K=\sum_{\epsilon=\pm1}\frac{G(t+\epsilon\tau_\epsilon(z,y),y)}{2 S_\epsilon(z,y)} .
 \tag{2}
\]
On the diagonal \(K(t,z,z)=G(t,z)/\sqrt{p^2-zH(t,\sqrt z)}\).

For clarity, differentiate at fixed terminal \(y\) using the Cartesian flow. Along an elapsed time \(s\), the derivative in \(b\) of squared radius equals \(2b+O(s^2)\), since its first time derivative at zero is identically zero and its second time derivative has bounded \(b\)-derivative by the flow bounds. Therefore
\[
 |\partial_z\tau_\epsilon|\le C\left((y-z)^{-1/2}+\sqrt{y-z}/\sqrt z\right).
\]
In the average defining \(S^2\) one differentiates also the evaluation point \(\xi\), costing at most \(C[(\theta(y-z))^{-1/2}+1/\sqrt z]\) by the preceding inequalities and the radial derivative of \(H\). The majorant is integrable in \(\theta\). Together with \(|\partial_z p|\le C/\sqrt z\), this gives
\[
 |\partial_z K|\le C\left((y-z)^{-1/2}+z^{-1/2}\right)(M(y)+N(y)).
\]
Apply a second Abel integral to (2), integrating \(dz/\sqrt{z-w}\) from \(w\) to \(A\). Interchange and put \(z=w+u(y-w)\). This gives zero for the integral from \(w\) to \(A\) in \(y\) of
\[
 \int_0^1 K(t,w+u(y-w),y)\,\frac{du}{\sqrt{u(1-u)}}.
\]
Differentiating in \(w>0\) gives the diagonal term \(-\pi K(t,w,w)\). The remaining derivative has the extra factor \(1-u\), hence is absolutely integrable by the stated majorant. The bound is locally uniform after integration, justifying differentiation by truncation or the fundamental theorem of calculus. Taking suprema yields (1).

## Consequences and limits

Write \(B=\sup\{y:M(y)>0\}\) for a nontrivial pulse and \(m_h,n_h\) for the maxima of \(M,N\) on \([B-h,B]\). For \(0<h<B/2\), (1) implies
\[
 0<m_h\le C\sqrt h\,(m_h+n_h).
\]
Consequently \(n_h/m_h\gtrsim h^{-1/2}\) on all sufficiently small layers. Any finite temporal Fourier sum has \(N(y)\le C_{P,D}M(y)\) by bounding each coefficient by the sup norm, which is impossible. The same argument works if the temporal traces lie in any fixed finite-dimensional subspace of \(C^1\). Integrating (1) from \(0\) to \(A\) also gives \(\int M\le Ca\int(M+N)\).

This argument requires a resonance within the occupied fast band and a phase period for the rotation average. It does not prove that a force period supplies such a phase period. The bound allows arbitrarily high temporal frequencies concentrated near the outer edge and gives no witness for global recurrence.

## An infinite spectrum exclusion and a flatness test

For a fixed candidate suppose the temporal Fourier coefficients of \(G\) satisfy \(\sup_y|G_k(y)|\le D\exp(-d|k|^\beta)\) for positive constants \(D,d,\beta\), allowed to depend on the candidate. Then:

* \(\beta\ge 2\) forces stationarity.
* If \(0<\beta<2\), a nonzero pulse has \(m_h\le C'\exp(-c'h^{-\beta/(2-\beta)})\) for all sufficiently small \(h\). In particular ordinary time analyticity with a uniform strip requires at least exponential flatness in reciprocal edge width.

Indeed for small \(M(y)>0\) trigonometric polynomial Bernstein and the Fourier tail give
\[
 N(y)\le C' M(y)(1+|\log M(y)|)^{1/\beta}.
\]
Truncate at degree \(D_y=\lceil C'(1+|\log M(y)|)^{1/\beta}\rceil\) with sufficiently large constant to make both tails bounded by \(M(y)\). For completeness, multiplying the trigonometric polynomial by the degree-\(D_y\) monomial gives an ordinary polynomial of degree at most \(2D_y\). Its maximum on radius \(1+1/D_y\) is at most \(e^2\) times the unit-circle maximum by the maximum principle applied to the reversed polynomial. Cauchy's inequality in disks of radius \(1/D_y\) and undoing the monomial yields the asserted linear degree factor.

For large integers \(n\), let \(h_n\) be the first width giving \(m_{h_n}=e^{-n}\), so \(h_n\downarrow0\) and \(M(B-h_n)=e^{-n}\). Apply (1) there and split the integration in widths \([h_{j+1},h_j]\), \(j\ge n\). The bound on \(N\) is increasing in small \(M\), and the singular integral on each interval costs at most a constant times the square root of its length. Thus
\[
 1\le C'\sum_{j\ge n}e^{n-j}j^{1/\beta}\sqrt{h_j-h_{j+1}}.
\]
After division by \(n^{1/\beta}\), the weights are bounded by a summable geometric kernel in \(j-n\). Cauchy–Schwarz followed by summation for \(n\ge n_0\) gives \(\sum_{n\ge n_0} n^{-2/\beta}\le C'h_{n_0}\). This diverges for \(\beta\ge2\). Otherwise \(h_n\gtrsim n^{1-2/\beta}\), giving the stated flatness by choosing \(n\) a small constant times \(h^{-\beta/(2-\beta)}\).
