# Exact phase returns force graphs at all times

Consider the sorted launches of visits, with the notation of its Sections 1–5. Suppose that the phase law returns exactly to its launch at some positive time. This also follows from an exact return of the scalar minimum, by the global estimate. The period need have no upper bound. On any compact regular interior band on which the stellar radial frequency has nonzero energy derivative at fixed squared angular momentum, the following holds for small enough launch size.

Use canonical radial angle and action \((\theta,J)\) of the comparison potential \(U^0=U_*+V\), with \(\theta\) in radians, at each fixed \(\ell\). Normalize action by enclosed radial phase area divided by \(2\pi\). For each stellar energy oval on the band let \(J_*\) denote its stellar action. Its image under the true flow at **every** time is a graph \(J=j(t,\theta,J_*,\ell)\) with
\[
 \int_0^{2\pi}(j-J_*)\,d\theta=0,\qquad
 \|j-J_*\|_\infty\le C\sqrt\lambda\log(2/\lambda),
 \qquad \|j_\theta\|_\infty\le C\lambda^{1/4}.
\]
The graphs are strictly ordered with positive action derivative. Consequently the law on a slightly smaller band is strictly decreasing in comparison action at fixed angle. This does not bound the size of the inverse action derivative. The argument is local on a finite cover by rectangles with extra margins. Such rectangles include the transiting family of visits Section 7 after choosing the positive momenta sufficiently small, by the stellar diameter calculation. No assertion at zeros of the fixed-momentum twist is needed.

## Uniform short steps

Use intervals of any length in \([1,2]\). The following estimates hold uniformly at arbitrary starting times on the enlarged compact band. Write \(B=F-F^0\), where \(F^0=F(0)\). By the global bound and the uniform density bound,
\[
 \|B\|_X+\|g-g^0\|_2\le C\lambda,\qquad
 \|B\|_{L^\infty(\text{fixed annulus})}\le C\lambda^{2/3}.
\]
The second statement uses uniform spatial Lipschitz control. The potential difference, up to a time-dependent constant, is bounded by \(C\lambda\) on that annulus by integration and Cauchy–Schwarz. True short trajectories stay on a slightly larger annulus by ordinary force comparison.

For clarity, the time integral of \(|\rho(t,R(t))-\rho^0(R(t))|\) along any such trajectory is \(O(\sqrt\lambda)\). To see this, bound radial velocities within \(\kappa\) of \(\dot R\) by the height bound, at cost \(C\kappa\). For the others split the step into intervals of length at most \(c\kappa\), numbering \(O(1/\kappa)\). Transport each sampled phase point to the left endpoint of its interval. Velocities and accelerations on this enlarged sampling box are bounded. Each earlier label crosses the sampling curve at most once among the selected points of this interval, since the relative velocity at a selected crossing keeps its sign throughout the interval for small fixed \(c\). The absolute Jacobian from \((t,w,\ell)\) to earlier \((r,w,\ell)\) is \(|w-\dot R(t)|\) by preservation of radial phase volume. Hence the squared integral norm of the earlier discrepancy in sampled variables is at most \(C\lambda^2/\kappa^2\) summed over the intervals. Along true trajectories the variation of \(g^0\) on each interval is at most \(C\kappa\) by the initial derivative bound. Cauchy–Schwarz on the bounded sampling domain and \(\kappa=\sqrt\lambda\) prove the claim.

The radial Poisson equation now bounds the trajectory integral of \(|\partial_r B|\) by \(C\sqrt\lambda\). Comparing the variational equations, using uniform Lipschitz control of the comparison force derivative and the chart bounds of visits Section 5, gives short map errors \(O(\lambda^{2/3})\) in values and \(O(\sqrt\lambda)\) in first derivatives, relative to comparison transport.

## Discrete variational problem

Let \(\sigma\) be the sign of the action twist. Replace momentum by \(p=\sigma J\) and Hamiltonian by \(\sigma H(\theta,\sigma p,t)\). The comparison Hamiltonian \(h(p)\) is uniformly strictly convex on the local band. Extend it to the line with second derivative bounded above and below by positive constants, matching on a slightly enlarged interval. Set \(p_0=\sigma J_*\). The comparison generating function on a step of length \(d\) is
\[
 G_d^0(x,y)=d h^*((y-x)/d)
\]
where the star here denotes the Legendre transform and \(x,y\) are lifted angles. For endpoint velocities in the smaller comparison range the true short map has a generating function \(G\) with
\[
 p_{\rm start}=-G_x,\qquad p_{\rm end}=G_y,\qquad
 \|G-G_d^0\|_\infty\le C\lambda,\quad
 \|D(G-G_d^0)\|_\infty\le C\lambda^{2/3},\quad
 \|D^2(G-G_d^0)\|_\infty\le C\sqrt\lambda .
\]
Indeed the endpoint map is invertible in starting momentum by the short-step twist. Integrate \(p\dot\theta-H\) with the signed Hamiltonian in the new chart. The derivative formulas and estimates follow by endpoint variation and inversion. For the value estimate the perturbing Hamiltonian is uniformly \(O(\lambda)\) after subtraction of its time constant. The path differs from the straight comparison path in angle, angular velocity and momentum by \(O(\lambda^{2/3})\). The first variation of the unperturbed action at fixed lifted endpoints vanishes, so its change costs \(O(\lambda^{4/3})\). Multiply the difference of generating functions by a fixed smooth cutoff in \((y-x)/d\) to extend it to the whole line, preserving these estimates and simultaneous \(2\pi\)-periodicity. Choose the cutoff one on a fixed neighborhood of all target velocities \(h'(p_0)\). In particular \(G_{xy}\) is strictly negative everywhere.

The initial stellar oval is a graph in the comparison chart by uniform chart convergence. Its signed momentum has mean \(p_0\) by the area normalization (a comparison oval at the same action encloses the same area). Thus it is \(p_0+S'(x)\) for a periodic primitive of uniformly bounded oscillation. For any large multiple of the exact period subdivided into steps as above and any prescribed terminal angle modulo \(2\pi\), minimize
\[
 S(x_0)+\sum_{i=0}^{N-1}\big[G_i(x_i,x_{i+1})-p_0(x_{i+1}-x_i)\big].
\]
A fixed terminal lift suffices by simultaneous periodicity. Quadratic coercivity gives a minimizer. First variations give the initial graph and consecutive matching momenta.

## Uniform confinement by interpolation on subintervals

Write \(v_i=(x_{i+1}-x_i)/d_i\). On every consecutive block of duration \(L\), let \(\bar v\) be its duration-weighted mean. Replace the intermediate angles by constant velocity interpolation retaining both lifts. Uniform convexity of \(h^*\) and the value estimate give
\[
 L^{-1}\sum_{\rm block}d_i|v_i-\bar v|^2\le C\lambda.
\]
On the same block one may instead keep the endpoints modulo \(2\pi\), shifting the whole prefix by an integer turn multiple, with no change to its cost or to \(S\). Choose the velocity nearest \(h'(p_0)\) among these competitors. Its distance is at most \(\pi/L\), so
\[
 |\bar v-h'(p_0)|\le C(\sqrt\lambda+1/L).
\]
For each step take nested consecutive blocks containing it with counts doubling to \(\lceil\lambda^{-1/2}\rceil\), assuming at least this many steps. Adjacent averages differ by \(O(\sqrt\lambda)\) by the first inequality. The second controls the last average. Thus every step velocity is within \(C\sqrt\lambda\log(2/\lambda)\) of the comparison velocity. The derivative estimates give the same bound on momenta. For small launches every step is therefore a genuine true-flow step, with the bound holding also inside steps by short-time comparison.

## Why all trajectories minimize

The exact period map carries the initial oval onto itself by strict sorting in stellar energy at fixed momentum, invertibility and phase return. Its iterates do likewise. Every terminal angle has a unique point on that oval, hence a unique initial point on the oval leading to it. The minimizer just constructed is such a trajectory. Consequently **every** initial point is minimizing for its terminal angle, and confinement holds for the whole oval. This is where exact return matters.

At any interior node the angular derivative with respect to the initial angle cannot vanish. Otherwise the Jacobi sequence of the initial graph variation truncated to zero from that node onward is a null vector for the quadratic form of the second variation. Indeed the linearized stationarity equations including the initial boundary equation hold strictly before the node, and the variation vanishes thereafter. Positive semidefiniteness puts this vector in the kernel of the Hessian. Its row at the node gives \(G_{xy}\) of the preceding step times the preceding variation equal to zero. Backward recurrence contradicts initial angular variation one. By degree one the derivative is positive, since all paths stay on the cylinder. Any observation time and its neighbors can be made interior nodes by translating the observation by periods and taking a sufficiently long multiple, partitioning leftover intervals of length at least one into steps in \([1,2]\). The flow and the moving oval are periodic. This proves the graph claim for all times. Area preservation gives the mean, and the determinant-one change from initial angle and action gives positive derivative in the action label at fixed terminal angle.

## Slope

At a chosen observation take \(n=\lfloor c\lambda^{-1/4}\rfloor\) unit steps in either direction. In signed coordinates each variational matrix equals a shear with off-diagonal \(\pm a_i\), \(0<c_1\le a_i\le C_1\), up to \(O(\sqrt\lambda)\). In variables \((\delta\theta,n\delta p)\) the errors per step are \(O(n\sqrt\lambda)\) and the comparison shear norms at most \(1+C_1/n\). Telescoping products gives total error \(O(n^2\sqrt\lambda)\) for small fixed \(c\). Choose it so the upper-right entries in the scaled products retain opposite signs and magnitudes at least \(c_1/2\), and upper-left entries stay bounded. The initial tangent \((1,n\partial_\theta p)\) has positive projected angular component under both products by the preceding paragraph. This gives the claimed slope estimate.

This argument alone does not exclude exact returns. It gives no minimization principle for near-returns in a spatial norm, where the final angular projection can fail to be injective on a very small set.

# Averaged Riccati compactness

Work in unsigned comparison coordinates on compact strict-twist bands with spare collars. For exact returns define the stellar launch action label \(a(t,\theta,J,\ell)\), which satisfies \(a_J>0\) by the graph result. Write
\[
 H=h(J,\ell)+\lambda W(t,\theta,J,\ell),\quad
 \omega=h_J,\quad m=-a_\theta/a_J,\quad M=m/\lambda,\qquad
 D=\partial_t+H_J\partial_\theta-H_\theta\partial_J .
\]
The material gradient equations give
\[
 Dm=-H_{\theta\theta}-2H_{\theta J}m-H_{JJ}m^2,\qquad
 D\log a_J=H_{\theta J}+H_{JJ}m .
\]
They hold along characteristics for \(C^1\) labels. The graph result gives \(\|m\|_\infty\le C\lambda^{1/4}\).

For the compactness argument take a new static chart generated by the density of \(f^0_{\rm ref}=\Phi(E^0,\ell)\) from visits Section 5. The original comparison force minus this new force is \(O(\lambda)\) in sup norm on compact annuli by the \(L^2\) bound on \(Q^0\) and enclosed mass. Its derivative is \(O(\lambda^{2/3})\) by the density mean-value bound and \(\|V\|_\infty\le C\lambda^{2/3}\) from interpolation on fixed boxes. Uniform second derivative bounds and convergence follow by differentiating the velocity integral once, or using the Abel argument in visits with \(U^0\) in place of \(U_*\). The chart transition thus differs from the identity in \(C^1\) by \(O(\lambda^{2/3})\), with \(C^2\) convergence, by the transverse turn construction. The graph and slope assertions persist with the same bounds. This change removes a potentially noncompact static density term from the normalized forcing.

## Compact source

The new normalized density is the velocity average of \(Q=(g-f^0_{\rm ref})/\lambda\). It is bounded in spatial \(L^2\) at each time. On any time interval of length at least one, its mean squared high spatial frequency tail on a fixed annulus tends uniformly to zero. Indeed,
\[
 (\partial_t+v\cdot\nabla_x)Q
 =-\nabla_v\cdot(FQ)-\Phi_E(E^0,\ell)w(F-F^0)/\lambda .
\]
After smooth space-time localization on unit slabs the right side is bounded in \(L^2\) plus a velocity divergence of bounded \(L^2\) vectors, with bounded velocities. At spatial frequency of length \(K\ge1\), split smoothly at \(|\tau+v\cdot\xi|\lesssim K^{1/2}\). The thin slab costs \(CK^{-1/4}\) times the velocity norm by Cauchy–Schwarz. Off it divide by the symbol and integrate by parts in velocity. The squared velocity integral of the differentiated multiplier costs at most \(C K\int_{K^{1/2}}^\infty s^{-4}ds=O(K^{-1/2})\). Plancherel and bounded-overlap summation prove the assertion.

By enclosed mass and Poisson, \(W\) and all its first and second phase derivatives have the same spatial compactness in mean square and uniform spatial \(L^2\) bounds at each time. Fix its constant on the annulus. Approximate radial densities there by finitely many smooth functions, keeping the enclosed mass at the inner end as one bounded coefficient. Errors pull back boundedly by phase volume and the fixed velocity box. The comparison chart coefficients converge in \(C^2\).

## Integrated Riccati estimate

Take a smooth compact squared action cutoff \(z=z(J,\ell)\) inside one twist sign patch and a smooth compact real cutoff \(\chi(s)\) in slow time \(s=\lambda t\). Integrals include \(ds\,d\theta\,dJ\,d\ell\) unless indicated. Phase volume preservation gives
\[
 \int\chi^2[zH_{JJ}M^2+(2zW_{\theta J}+z_J W_\theta)M]
      =\int 2\chi\chi' z M . \tag{1}
\]
The lone angular second derivative term integrates to zero. The term involving \(\lambda W_{JJ}M^2\) costs at most \(C\|m\|_\infty\|\chi\|_2\|\chi\sqrt z M\|_2\). The signed twist, \(|z_J|\lesssim\sqrt z\), and Cauchy–Schwarz give
\[
 \|\chi\sqrt z M\|_2\le C(\|\chi\|_2+\|\chi'\|_2). \tag{2}
\]
This also works in the old chart, since only uniform phase \(L^2\) bounds on the normalized potential derivatives are needed.

## Cancellation of slope defects

In the new chart, on each fixed bounded slow-time interval the normalized slopes are spatially compact in mean square and their angular means tend to zero in mean square. Here are details of the weak quadratic limits.

Use countably many smooth compact spatial tests dense on each patch and all integer dilations \(\chi_L(s)=\chi(s/L)\) of one cutoff equal to one on \([-1,1]\). For each field take its spatial coefficients multiplied by \(\chi_L\). Along a subsequence extract all pairwise inner products of these scalar functions in \(L^2(ds)\), bounded by (2) and the source estimates. Complete the real span modulo the null space of the resulting Gram matrix to a Hilbert space. For each fixed cutoff the represented coefficients define Hilbert-valued spatial \(L^2\) functions by Bessel's inequality, using smooth orthonormal bases on slightly larger boxes. Denote those of \(\chi_L M,\chi_L W\) by \(N,P\). Pairings through a fixed compact spatial operator converge to the represented pairing by finite rank approximation. The same holds for a bounded multiplier whenever one factor is spatially compact in mean square, by projection onto finite-dimensional spatial subspaces. The represented potential derivatives are derivatives of \(P\) by integration by parts.

Write \(D_*^0=\omega_*\partial_\theta\) for stellar spatial transport. For symmetric smooth finite-rank spatial operators \(K\) localized inside the patch, differentiating the quadratic pairing of \(M\) with \(KM\) in fast time gives
\[
 2\langle D_*^0 N+P_{\theta\theta},KN\rangle=0. \tag{3}
\]
The cutoff derivative contributes \(O(\lambda)\) by (2). In the normalized slope equation the perturbing advection is the divergence of \((W_J,-W_\theta)m\), which is \(o(1)\) in spatial \(L^2\) before differentiation by the sup slope bound. Source errors \(2W_{\theta J}m+H_{JJ}mM\) tend to zero in local space and slow-time \(L^2\) by the same bound and (2). Smooth kernels follow by approximation with one derivative. Pairings include the Hilbert inner product.

Use for \(K\) the angular inverse derivative on finitely many nonzero modes symmetric about zero, times the skew action operator
\[
 A_\epsilon=\tfrac12(z\partial_J C_\epsilon+\partial_J C_\epsilon z)
\]
where \(C_\epsilon\) is convolution in \((J,\ell)\) by a smooth even compact approximate identity. The skew factors commute, making their product symmetric. The commutator \([A_\epsilon,\omega_*]\) is uniformly bounded on \(L^2\) by the first absolute moment of the differentiated kernel times the Lipschitz bound. It tends strongly to multiplication by \(z\partial_J\omega_*\) by testing smooth functions first. In the source term move the action derivative onto \(P_\theta\), which has one action derivative in \(L^2\). Sending the regularizations away in (3) gives
\[
 \int z\partial_J\omega_* |N-\Pi N|^2
   +\langle 2zP_{\theta J}+z_J P_\theta,N\rangle=0, \tag{4}
\]
where \(\Pi\) is angular averaging and the integral here is spatial. The cross term is exactly the limit of that in (1).

Multiply (1) and (4) by the twist sign and subtract. Write
\[
 R_L=\lim\int\chi_L^2 z |\partial_J\omega_*| M^2
       -\int z|\partial_J\omega_*| |N-\Pi N|^2 ,
\]
taking a further diagonal subsequence for the squared norms. This quantity dominates the limiting full weighted squared angular mean by lower semicontinuity on the nonzero modes. The right side of (1) sees only that mean. Cauchy–Schwarz gives
\[
 R_L\le C\|\chi_L'\|_2\sqrt{R_L},\qquad R_L\le C/L.
\]
On every fixed slow-time subinterval send \(L\) to infinity. The angular mean vanishes in mean square on any smaller patch. For spatial compactness project \(\chi_L\sqrt{z|\partial_J\omega_*|}M\) onto an increasing complete spatial basis. At fixed \(L\) the limiting tail as dimension tends to infinity is at most \(R_L\). Restricting in time and multiplying by an interior cutoff divided by the positive weight preserve the approximation. This argument applies to every starting subsequence.

## Recovering inverse action derivatives

On compact subpatches \(\|a-J\|_2\le C\lambda\) at every time. In fact \(g=\Phi(E_*(a,\ell),\ell)\) there, where \(E_*(a,\ell)\) denotes stellar energy in action coordinates, and the derivative of this expression in \(a\) is separated from zero. Use the global estimate and compare stellar and comparison actions at the same phase point. Their difference is \(O(\lambda)\) in \(L^2\) on compact bands. To check this, the potential change is \(O(\lambda)\) in radial \(L^2\) after fixing a constant. For the action at fixed energy interpolate the potentials. Its derivative is minus the orbital time integral of the potential change divided by \(2\pi\). Jensen and phase volume on slightly enlarged bands give the claimed estimate, with the energy argument change controlled directly by bounded periods.

At launch \(\|\log a_J(0)\|_\infty=o(1)\) by chart convergence. Integrate the log equation against a smooth transported weight \(z(a,\ell)\), using phase volume. All such weights stay interior. Over any bounded slow-time interval replacing \(z(a,\ell)\) by \(z(J,\ell)\) in the source costs \(o(1)\) by the displacement bound, (2) and the small sup slope. The \(W_{\theta J}\) term now averages to zero and \(h_{JJ}M\) tends to zero in angular mean by (4) and its consequence. For the endpoint weight replacement the log has bounded spatial \(L^2\) norm uniformly on bounded slow-time intervals by its characteristic equation, volume preservation, (2) and \(\|m\|_\infty=o(1)\). Thus
\[
 \int z\log a_J=o(1),\qquad \int z(a_J-1)=O(\lambda)
\]
uniformly at each such time, where the second bound follows by integration by parts. Since \(x-1-\log x\gtrsim(x-1)^2/(1+x)\), this yields
\[
 \sup_{|t|\le C/\lambda}\|a_J-1\|_{L^1(\text{interior patch})}=o(1). \tag{5}
\]
It transfers to the original chart by the \(C^1\) transition and \(a_\theta=-m a_J\). On a fixed nonzero angular harmonic the terminal pairing with \(Q\) at \(T=c/\lambda\) consequently tends to zero by integration by parts in \(J\) at fixed \(\theta,\ell\): the unnormalized difference and its action derivative are \(o(1)\) in \(L^1\) there, and the twist is separated from zero.

## Shorter windows and packets in the original chart

For \(1\le T\le1/\lambda\) an independent quantitative bound follows directly from (1)–(2) without source compactness. At launch the slope is odd in angle about pericenter by velocity reversal. Integrating the unscaled Riccati equation against a smooth action weight \(y\) gives
\[
 \sup_{0\le t\le T}\left|\int y m(t)\right|\le C\lambda
\]
by (2), Cauchy–Schwarz, and the uniform spatial \(L^2\) bounds on normalized potential derivatives. This holds for uniformly \(C^1\) weights, in particular \(y=z h_{JJ}\), since \(h_J\) is uniformly \(C^{2,1/2}\).

At launch \(\|a_J-1\|_\infty\le C\lambda^{4/7}\). Indeed the uniform third derivative bound on \(V\) and its radial \(L^2\) bound give \(\|V'\|_\infty\le C\lambda^{4/7}\) on fixed interior annuli by interpolation. At fixed comparison angle stellar energy equals comparison energy minus \(V(r)\), so its action derivative differs from the comparison frequency by \(O(\lambda^{4/7})\). At the same energy the frequency difference is bounded by this order via transverse returns and force comparison. The change of energy argument costs at most this much as well. Using the quadratic expansion of the log at launch and the integrated displacement estimate gives \(\int z\log a_J(0)=O(\lambda)\).

Integrate the log equation as above. Replacing the transported weight in the source costs at most \(C\lambda\) by (2), and at endpoints at most \(C\lambda\) by the log norm. The weighted \(h_{JJ}m\) term costs \(C\lambda T\) by the signed mean estimate. The extra \(\lambda W_{JJ}m\) term costs \(C\lambda\) by Cauchy–Schwarz and (2). Consequently for \(Z=a_J(T)>0\) on a smaller patch,
\[
 \int (Z-1-\log Z)\le C\lambda T,\qquad
 \int |Z-1||b_1|\le C\left(\sqrt{\lambda T}\|b_1\|_2+
                      \lambda T\|b_1\|_\infty\right). \tag{6}
\]
The second follows by splitting at \(Z=2\). This localized inequality is useful where the global \(L^1\) bound loses a necessary factor.

For the packet of visits Section 8 let \(v_1=D_h(\mathbf1_E\,\mathrm{sgn}(D_h Z_{\rm profile}))\) and \(P(r')=\int_{-\infty}^{r'}v_1\). The integrated difference kernel has \(L^1\) norm \(O(h)\), so \(\|P\|_2\le Ch\sqrt{|E|}\) and \(\|P\|_\infty\le Ch\). At fixed terminal angle and momentum, use \(x_1=u^0\) in place of action. At each outgoing crossing \(Tx_1+\Theta(x_1,\ell,r')=\theta+2\pi n\),
\[
 S^0(T)q[v_1]=-\psi_1\,\partial_{x_1}(P(r'))/(T+\Theta_{x_1}).
\]
There are no edge terms since \(P\) vanishes on both collars. The derivative of the reciprocal denominator costs \(O(T^{-1})\) by \(r'_{x_1}=O(T)\). The norms of the pulled-back primitive have the same bounds by phase volume. On this small momentum patch below the launch bump, \(g=G(E_*(a,\ell))\); subtract the angle-independent \(G(E_*(J,\ell))\) in the terminal pairing since the packet has zero angle average. The remaining value and its action derivative are bounded in sum by \(C(|a-J|+|a_J-1|)\). Integration by parts, (6), and the displacement bound thus give
\[
 |\langle Q(T),S^0(T)q[v_1]\rangle|
 \le C\frac h{\lambda T}
 \left(\sqrt{\lambda T |E|}+\lambda T+\lambda\sqrt{|E|}\right).
\]
For clarity, the scale and height extraction can use weights \(h^\epsilon\) with \(0<\epsilon<1/20\) in place of global logarithmic losses. The telescoping sum has a scale with \(\|D_h Z_{\rm profile}\|_{L^2(I)}\ge c h^\epsilon\) by summability, and \(h\to0\) by weak convergence. Discard heights below \(h^{2\epsilon}\), and choose a dyadic height \(A\) with \(A^2|E|\ge c h^{3\epsilon}\), since there are \(O(1+|\log h|)\) bins. Also \(A\le Ch^{-1/2}\). Take \(T=h^{1+4\epsilon}/(A\lambda)\), which tends to infinity and is at most \(1/\lambda\) since \(h\gtrsim\lambda^{2/5}\). Dividing the terminal estimate by \(A|E|\), the first term is at most \(C h^{1/4-7\epsilon/2}\), the second at most \(C h^{1/2-3\epsilon}\), and the last is smaller than the first. The level error divided by the same quantity is \(O(h^\epsilon)\), and the tail costs \(O(T^{-1/2}/A)=o(1)\) using \(A\ge h^{2\epsilon}\) and \(h\gtrsim\lambda^{2/5}\). Thus the localized terminal bound suffices for this branch of the exact-return contradiction.
