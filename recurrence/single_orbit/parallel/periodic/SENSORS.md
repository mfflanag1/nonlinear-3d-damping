# Finitely many exterior force observations control a uniformly smooth star

## Result

Take the star, common phase box, spherical force and rotation average \(g(t)=c_*[b_t]_+^k\) of WINDOW.md. Assume \(\|b_t-b_*\|_{C^2}\le\delta\) throughout an interval \(I\). Unlike WINDOW.md, **there is no restriction on where the force changes**. The geometry, orbital division and sorting arguments below are closely related to Forward XI, rigidity/paper/main.tex, especially its sorting lemma. We use no spectral certificate. The additional ingredients are localization of one part of the source, observation outside a ball and time windows with arbitrary numbers of components.

For sufficiently small fixed \(a>0\) there exist finitely many smooth radial tests \(\varphi_i\), compactly supported in \(r>a\), and constants \(C,\delta>0\) such that, writing
\[
 z_i(t)=\int\rho(t)\varphi_i\,dx
        =\frac1{4\pi}\int F(t)\cdot\nabla\varphi_i\,dx ,
\]
one has for every nonzero smooth real \(\chi\) compactly supported in \(I\)
\[
 \|\chi(\rho-\rho_\chi)\|_{t,x}
 +\|\chi(H_1-(H_1)_\chi)\|_{t,x,v}
 \le C\left(\|\chi'\|_t+
       \sum_i\|\chi(z_i-(z_i)_\chi)\|_t\right). \tag{1}
\]
Here \(H_1=[b_t]_+^\ell\), \(\max(k,3/2)<\ell<k+1/2\), \(u_\chi=\int\chi^2u\,dt/\int\chi^2dt\), and all norms are ordinary \(L^2\). In particular:

* A complete trajectory for which these measurements are constant has stationary \(g\) and force.
* On a forward trajectory, convergence of these measurements is necessary and sufficient for convergence of \(g\) in \(C^1\) and of the field to a stationary solution's field in \(L^2\) in the same frame.
* For periodic \(g\) under the stated uniform bounds, the rms temporal fluctuations of the density and of \(H_1\) are bounded by a constant times the sum of rms fluctuations of the measurements, independent of period.

These are conditional statements. Uniform smoothness of the evolving cutoff function is a stronger assumption than initial smoothness. No claim that the test family is minimal or numerically explicit is made.

## Global chart and sorting

Use \(U\) for the potential of \(\rho_\chi\), \(D=F-F_\chi\), \(h=\rho-\rho_\chi\), and the static radial variables of HARDY.md. Extend the chart of squared turns \(x_-=s(1-d), x_+=s(1+d)\) to every energy \(E\le e_0+\eta<0\) with a fixed small buffer \(\eta>0\). All turns lie in a fixed compact interval. Indeed the potential is bounded below by minus total mass over radius, and circular radii and the occupied phase support are bounded. The crucial signs for \(W(x)=x(U(\sqrt x)-U(0))\) are global, since
\[
 W''(r^2)=\tfrac14(4\pi\rho_\chi(r)+M_\chi(r)/r^3).
\]
The stellar expression is positive with strictly negative derivative in squared radius at every finite radius, including zero as shown in HARDY.md. At positive radii the derivative of the mean density is strictly negative even beyond the stellar support. Thus \(W''\) and \(-W'''\) have positive uniform lower bounds and finite upper bounds over the full compact interval by \(C^1\) density closeness away from zero and \(C^2\) closeness near it. Here \(M_\chi\) denotes enclosed mass.

Consequently the full chart has the bounds in the slow-orbit section of HARDY.md. The radial period \(T\) and \(T_s\) are bounded above and below by positive constants, the phase measure is comparable to \(s^2 d\,ds\,dd\,d\theta\), and the fixed-\(d,\theta\) Cartesian derivative costs \(C/\sqrt{s}\). Each fixed-\(d\) ray reaches the larger energy cutoff exactly once since \(E-U(0)\) is a secant slope of \(W\) and its derivative in \(s\) is bounded above and below by positive constants. These statements also hold in the limits of nearly circular and nearly radial motion.

Let \(\Pi\) be static orbital averaging and \(R\) the decreasing rearrangement of \(H_1\) at fixed \(j\) in static energy, common to all times by conservation of radial area. The all-angular-momentum sorting argument of Forward XI gives
\[
 \|H_1(t)-R\|_{x,v}\le C\|(1-\Pi)H_1(t)\|_{x,v}.
\]
For completeness, at fixed \(j>0\) launch from the circular radius \(r_c\), with tangential speed \(j/r_c\) and signed radial velocity \(y\). Energy is \(E_c+y^2/2\). For each static flow duration \(u\in[0,1]\), the value of \(b_t\) at the endpoint as a function of \(y\) differs from \(e_0-E_c-y^2/2\) by a uniformly small \(C^2\) term, by the mean-flow bounds. Choose the sign of \(y\) so that this function decreases away from zero, using its strict concavity. This sign is independent of the magnitude. Average its positive \(\ell\)-power over \(u\), extending by zero above the buffered cutoff. The result is a decreasing function \(V(E,j)\). At fixed \(E,j\), Jensen and integration over both launch signs show \(|V-\Pi H_1|^2\le C\Pi|H_1-\Pi H_1|^2\) by the period bounds. The rearrangement contracts distance to \(V\) by nested superlevels, proving the assertion. The defining functions can be cut off in the vacuum as in HARDY.md. No assertion that the orbital average itself is monotone at the outer cutoff is needed.

Uniformly on the entire spatial box the estimates (H2) and the power conversion (H3) hold. In fact \(b_t(x,\cdot)\) is strictly concave in velocity with Hessian close to minus identity. Along rays from its maximum, value loss is comparable to squared radius and the radial derivative in modulus is comparable to radius. Thus volume in three velocity dimensions has bounded density with respect to the value on the positive part, even when the maximum approaches zero. This gives the same integrability tests as in HARDY.md. In what follows put
\[
 N=\|\chi h\|_2,\quad
 B=\|\chi(H_1-(H_1)_\chi)\|_2,\quad
 L=\|\chi'\|_2,\quad N_o=\|\mathbf1_{r>a}\chi h\|_2.
\]
We have \(N\le C B\) and \(B\le C\|\chi(1-\Pi)H_1\|_2\).

## Leakage estimate

First,
\[
 B\le C(N+L). \tag{2}
\]
Use windowed division from WINDOW.md on the full squared-turn chart, with source \(\chi S+\chi'H_1\), \(S=-D\cdot\nabla_v H_1\). Both sides are multiplied by \(s\) and by a smooth cutoff in energy equal to one on the occupied band, vanishing before the buffered endpoint. At small \(s\), \(|\partial_s S|+|S|/s\le C(|\nabla D|+|D|/r)\) as in HARDY.md. At \(s\) bounded below the bound is \(C(|\nabla D|+|D|(1+|\nabla^2 H_1|))\). Their norms on the chart are controlled by (H2), the divergence-curl identity and the tangential derivatives of the radial field, since all sampled radii are bounded. The term with \(\chi'\) costs \(CL\) by its bounded differentiated coefficient. This proves (2). The vanishing at a resonant divisor applies to the sum of the sources before separating derivative estimates.

Refining the same division gives
\[
 B\le (C\epsilon^{3/4}+C_\epsilon\sqrt a)N+C_{\epsilon,a}N_o+C L . \tag{3}
\]
Indeed the range \(s\le\epsilon\) has velocity volume \(O(\epsilon^{3/2})\) as in (H7). On \(s\ge\epsilon\) split the *already differentiated* source at radius \(a\), creating no boundary derivative. On the inner part the time spent in the core is at most \(C_\epsilon a\) per orbit. Use Cauchy–Schwarz in angle followed by summation of the squared Hardy factors \(1/l^2\), as in (H8). On the exterior use full Parseval. There \(\|\chi(D,\nabla D)\|_{r>a}\le C_a N_o\) on the sampled box. Indeed total mass of \(h\) vanishes and the enclosed mass difference is minus the exterior mass difference. Radial integration from outside and the equation for the divergence give the bound. Choose \(\epsilon\) small, then \(a,\delta\) small and absorb using \(N\le CB\). This proves
\[
                          B+N\le C_a(N_o+L). \tag{4}
\]

## Replacing the exterior density by finite tests

Suppose no finite initial segment of a countable dense family of smooth radial tests supported outside \(a\) has (1) for some constants and some small neighborhood. The family is dense in radial \(L^2\) on the exterior portion of the support box, by restriction. Take counterexamples with neighborhood size going to zero and normalize by \(N\) so that \(L/N\to0\) and each fixed centered measurement multiplied by \(\chi/N\) tends to zero in \(L^2_t\). This is possible by (2), which also bounds
\[
 Q=\chi(H_1-(H_1)_\chi)/N
\]
in full phase-time \(L^2\). The functions are extended by zero in time. They satisfy
\[
 (\partial_t+v\cdot\nabla_x+F_\chi\cdot\nabla_v)Q=R_1,
 \qquad \|R_1\|_2\le C .
\]
In fact the terms are \(\chi'(H_1-(H_1)_\chi)/N\), \(\chi(S-S_\chi)/N\), and \(\chi\int (\chi^2)'H_1dt/(N\int\chi^2dt)\) with a sign immaterial for the bound. Use (H2), (1) of HARDY.md with the bounded sampled box in place of the support estimate, and Cauchy–Schwarz for the endpoint term.

Furthermore
\[
 \chi h/N=\int m_*(x,v)Q\,dv+o_{L^2_{t,x}}(1),\quad
 m_*=c_*\tfrac k\ell\mathbf1_{b_*>0} b_*^{k-\ell}.
\]
Indeed the divided difference converting two times of \(H_1\) to the corresponding difference in \(g\) tends to this multiplier uniformly in the two times and \(x\) in velocity \(L^2\). Take zero on simultaneous vacuum and the derivative on equal positive values. Away from a small stellar cutoff collar this is uniform convergence; within the collar use the uniform velocity sublevel bound and \(2(k-\ell)>-1\). Average in the second time against \(\chi^2\), use the two-time variance identity and the bound on \(Q\).

For clarity, the required velocity averaging is uniform spatial compactness in the integrated time norm. For a smooth compact velocity test, Fourier transform in time and position at frequencies \(\tau,\xi\). On \(|\tau+v\cdot\xi|\le2\sqrt{|\xi|}\) the velocity slab measure is \(O(|\xi|^{-1/2})\) on the fixed velocity box. On the complementary piece with smooth cutoff divide the transport equation by its symbol and integrate the velocity divergence \(-\nabla_v\cdot(F_\chi Q)\) by parts. The squared velocity norm of the differentiated multiplier is \(O(|\xi|^{-1/2})\) for \(|\xi|\ge1\), by integrating \(|\xi|^2|\tau+v\cdot\xi|^{-4}\) outside the slab with the slice factor \(1/|\xi|\); the cutoff derivative obeys the same bound. Thus each such average is bounded in \(L^2_t H_x^{1/4}\). Products with smooth functions of \(x\) are allowed. The multiplier \(m_*\) is approximable uniformly in \(x\) in velocity \(L^2\) by finite smooth products, by first truncating its cutoff singularity. Hence finite-rank spatial projection errors of the normalized density on the bounded exterior region are uniformly small in integrated time norm for sufficiently many basis functions, up to a vanishing error. This follows directly from compact embedding for the smooth products and density of the chosen tests, taking radial projection if needed. Every fixed projected coefficient tends to zero. This contradicts (4), proving (1).

## Long intervals and disconnected windows

On a complete trajectory constant readings imply stationary density and \(H_1\) by testing with dilates equal to one on \([-T,T]\) and letting \(T\to\infty\). For periodic motion use the same dilates and divide by \(\|\chi\|_2\) before passing to the limit.

For a forward solution with convergent readings, the shifted pairs \((\rho,H_1)(t_j+\cdot)\) at any \(t_j\to\infty\) are precompact on bounded time windows in the uniform norm. This follows from the common box, the uniform phase regularity and transport. Each limit is constant in time by passing (1) to the limit for each fixed cutoff and then using dilates. To see that two such limits agree, take two disjoint windows of the same large length centered on subsequence terms from the two sequences. Use in (1) the sum of identical translated cutoffs, with disjoint supports. For each fixed length let centers tend to infinity while separating the supports, extracting the two constant limits. The centered readings disappear since their limits agree. The left side bounds the distance of the two constant limits times a constant times the square root of length, whereas the derivative norm is of inverse square-root order. Let the length tend to infinity. This proves uniqueness of the cluster point. The positive-power relation recovers \(g\), whose gradients have a uniform modulus by the cutoff-function bounds. Spatial phase \(C^1\) convergence follows by compactness, and the limiting pair solves the stationary equation by passing to the limit on fixed shifted intervals. Convergence in the other direction follows by testing.
