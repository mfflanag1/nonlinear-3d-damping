# Force selection for a uniformly smooth radial core

This proof extends HARDY.md beyond periodic solutions. References to equation numbers in that note are prefixed H. The assumptions are conditional in time and include an exactly stationary exterior. They are not an open-data theorem for the forward question.

## Statement

Fix the star and common phase box of HARDY.md. Suppose a classical solution has spherical force and simultaneous rotation average \(g\). On an interval of existence \(I\) assume
\[
 g(t)=c_*[b_t]_+^k,\qquad
 \sup_{t\in I}\|b_t-b_*\|_{C^2}\le\delta,
 \qquad F(t,x)\text{ independent of time for }|x|\ge a.
\]
The defining functions are required only on the fixed larger box in HARDY.md. They need no specified time dependence outside the positive set. For small enough fixed \(\delta,a>0\), every nonzero real smooth compactly supported time cutoff \(\chi\) in \(I\) satisfies, with \(\rho_\chi=\int\chi^2\rho\,dt/\int\chi^2dt\),
\[
 \int_I\chi^2\|\rho(t)-\rho_\chi\|_{L^2_x}^2\,dt
 \le C\int_I |\chi'|^2\,dt. \tag{1}
\]
The constant is independent of the length and position of the window.

Thus a complete solution under these assumptions has stationary force. On \([0,\infty)\) there is a limiting density \(\rho_\infty\) and corresponding force \(F_\infty\) of a stationary solution. For \(T\ge1\)
\[
 \int_T^\infty \|\rho(t)-\rho_\infty\|_2^2\,dt\le C/T,
 \qquad
 \sup_{t\ge T}\big(\|\rho(t)-\rho_\infty\|_2+\|F(t)-F_\infty\|_2\big)\le C T^{-1/3}. \tag{2}
\]
No time-frequency hypothesis, lower fluctuation bound or equimeasurability with the reference star is imposed.

## Window and orbital projection

Use the static field \(F_\chi\) of \(\rho_\chi\), with potential \(U\), and write \(D=F-F_\chi\), \(h=\rho-\rho_\chi\). All static estimates of HARDY.md apply uniformly by convex averaging. The positive powers and \(H_1=[b_t]_+^\ell\) are functions of the transported law, so no time regularity of the extensions is needed. Put \(j_0=V_0 a\) with \(V_0\) a common speed bound strictly larger than the occupied speeds. At fixed \(0<j\le j_0\) let \(\Pi\) be angular averaging on static radial orbits.

We first prove that for each \(t\), \(\Pi H_1(t)\) is nonincreasing in static energy at these angular momenta. On a fixed energy band away from the central minimum through slightly above the cutoff, the Cartesian chart derivative at fixed \(j,\theta\) is uniformly bounded by the fast-orbit argument in HARDY.md. The derivative of \(b_t\) there in static energy is \(-1+o(1)\) since \(b_t\) is close to \(e_0-E\) in \(C^2\). Hence the positive power is nonincreasing. Above this band it vanishes. The central low-energy part uses the following detail, to avoid differentiating through a circular turn without cancellation.

Use the variables \(s,d,J,e,W\) from the slow chart of HARDY.md. On a fixed sufficiently small central region write
\[
 H_1=(e_0-E)^\ell+K,
 \qquad \|K\|_{C^2}\le\eta=o(1).
\]
Here \(K\) depends on time but all estimates are uniform. Its gradient vanishes at phase zero, so on each orbit \(|\nabla K|\le C\eta\sqrt s\). We show \(|\partial_e\Pi K|_J\le C\eta\). At \(d\ge1/2\) the derivative of \(x_+\) in \(e\) at fixed \(J\) is \(x_+/(W'(x_+)-e)=O(1)\) since the denominator is comparable to \(sd\). The same holds for the inner root in absolute value. Differentiating the period integral in the squared turns costs a bounded factor since \(W'''\) is bounded. The outer launch has energy derivative \(O(1/\sqrt s)\), so the Cartesian flow gives the claim.

At \(0<d\le1/2\), let \(A(s,d)=\Pi K\). Then
\[
 |A_s|\le C\eta,\qquad |A_d|\le C\eta s d. \tag{3}
\]
The first bound follows from the fixed-\(d\) chart estimate in HARDY.md. To see the second, extend to signed \(d\) by swapping the two launches. The average is even by invariance under simultaneous rotations. At fixed \(s\) the starting point at \(x_+\) and its first two \(d\)-derivatives have size \(O(\sqrt s)\). Indeed the secant formula gives
\[
 J=x_-x_+\int_0^1 A_0(x_-+u(x_+-x_-))\,du,
 \quad A_0(x)=dU(\sqrt x)/dx,
\]
where \(A_0,A_0',x A_0''\) are bounded and \(A_0\) is bounded below, as in the slow chart. The same first and second derivative bounds hold for the flow at fixed elapsed time over a bounded interval. Thus \(K\) along that flow has its first two \(d\)-derivatives bounded by \(C\eta s\). Also \(T_d=O(s)\) from the divided difference formula. Differentiate the elapsed-time average once. The integral of the fixed-time derivative divided by \(T\) is Lipschitz in \(d\) with constant \(C\eta s\), using only the first derivative of \(T\). The other term is \((T_d/T)(K_{\rm end}-A)\), of size \(O(\eta s^2 |d|)\) by comparison with the circular orbit at \(d=0\), where \(K\) is constant around the orbit. Evenness makes the first term zero at zero. This proves (3). Finally \(J_s=O(s)\), \(J_d=O(s^2 d)\) by the formula for \(J\), evenness and the first two derivative bounds. Inverting the Jacobian comparable to \(s^2 d\) now gives \(|\partial_e A|_J\le C\eta\). The strictly negative derivative of \((e_0-E)^\ell\) on this central band proves monotonicity. The central and fast bands overlap for a fixed small choice of the dividing energy, with \(a,\delta\) then sufficiently small.

## Removing the zero angular harmonic

At each fixed \(j\), positive superlevel areas of \(H_1\) in the \((r,u)\) plane are time independent by radial transport and area preservation. Let \(R_j\) be the common decreasing rearrangement in static energy for this area measure. This means that a superlevel of fixed area is placed in the lowest-energy set of that area. Such sets exist since there are no energy atoms and the areas tend to infinity as energy rises to zero in the exterior Kepler region. The unoccupied part above zero contributes nothing. The nonnegative function \(\Pi H_1(t)\) is already decreasing. Hence
\[
 \|H_1(t)-R_j\|_{r,u}\le 2\|(1-\Pi)H_1(t)\|_{r,u}.
\]
Indeed rearrangement contracts the \(L^2\) distance to a decreasing function, by layer integration of the cross term, because centered sublevels maximize intersections of given areas. Apply this to the distance from \(H_1(t)\) to \(\Pi H_1(t)\) and use the triangle inequality. We only need \(j\le j_0\); angular averages vanish on all unused higher energies. Equation (H3) with the weighted time variance, and the minimizing property of the time mean in squared norm, give
\[
 \|\chi h\|_{t,x}\le C\|\mathbf1_{j\le j_0}\chi(1-\Pi)H_1\|_{t,x,v}. \tag{4}
\]
The time measure now is ordinary \(dt\). This step uses the velocity cutoff conversion before enlarging the phase region from the core to all radii.

## Windowed division

Apply the static equation to \(\chi H_1\) extended by zero in time. The source is \(\chi S+\chi'H_1\), with \(S=-D\cdot\nabla_v H_1\). Use a Fourier transform in time with kernel \(e^{-2\pi i\nu t}\), and Fourier series in radial angle. At each frequency \(\nu\) and each nonzero orbital index \(l\) the divisor \(\nu+l\Omega\) satisfies the same estimate (H6). The transformed **sum** of sources vanishes at its resonances by the equation. Apply Hardy to the sum before separating derivative bounds. Compact time support ensures continuity of the coefficients. Plancherel replaces temporal Parseval.

The terms from \(\chi S\) have exactly the estimates of (H7)–(H8), with the zero orbital modes removed. In the slow chart one may integrate over the whole slow chart including \(j>j_0\) before restricting the result. The terms from \(\chi'H_1\) cost at most \(C_\epsilon\|\chi'\|_2\). In detail, in the slow chart \(\partial_s(s\chi_{\rm slow} H_1)\) is bounded uniformly by the central gradient estimate and \(|\partial_s(X,V)|\le C/\sqrt s\), where \(\chi_{\rm slow}\) denotes the parameter cutoff. In the fast chart the energy derivative of the cutoff times \(H_1\) is bounded by \(C_\epsilon\) on a bounded parameter region. Use full angular Parseval on these terms with \(1/|l|\le1\), without any short-arc gain. The result is
\[
 \|\mathbf1_{j\le j_0}\chi(1-\Pi)H_1\|_2
 \le (C\epsilon^{3/4}+C_\epsilon\sqrt a)\|\chi h\|_2+C_\epsilon\|\chi'\|_2 .
\]
For this bound the fast chart covers the whole indicated small-\(j\) band above the slow chart up to the high energy cutoff, including points outside the core. The angular support gain concerns the differentiated source \(\chi S\), not the region where the solution is estimated. Combine with (4), choose \(\epsilon\) first, then \(a,\delta\), and absorb to prove (1).

## Selection and identification

On the whole line apply (1) with \(\chi=1\) on \([-T,T]\) supported on \([-2T,2T]\) with derivative cost \(O(1/T)\). The variance on any fixed interval vanishes as \(T\to\infty\), proving stationarity. On the half-line choose dilates equal to one on \([T,4T]\) and supported in \([T/2,5T]\). The averages on adjacent dyadic intervals differ in \(L^2_x\) by \(O(1/T)\) by (1) and Cauchy–Schwarz. Summation gives a limiting density along the dyadic windows, with \(O(1/T)\) error of their averages. The integrated squared deviation from that limit on each such interval is \(O(1/T)\); summing the tail and comparison with neighboring dyadic scales gives the first assertion of (2). The density is uniformly Lipschitz in time in \(L^2_x\) by the phase equation, compact support and the uniform first derivative bound. A value of size \(b\) persists at half-size for forward time at least a constant times \(b\). This proves the pointwise bound of (2), also for the force by (H1) and passage to the limit.

Finally average \(g\) over \([T,2T]\). Compact support, uniform phase gradient bounds and the common modulus of continuity of the gradients from the smooth defining functions give a \(C^1\)-convergent subsequence by Arzelà–Ascoli. Its density is \(\rho_\infty\). In the time-averaged equation the endpoint difference divided by \(T\) tends to zero and the varying force may be replaced by \(F_\infty\) in distributions by (2). The limiting nonnegative distribution is therefore stationary for its own force. This identifies a limiting equilibrium field without claiming uniqueness of the phase distribution.
