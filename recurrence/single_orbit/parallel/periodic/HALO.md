# A forward damping window through the first echoes of a dilute stellar envelope

Local proof draft. This is a finite-time theorem with assumptions only on the launch. There is no central mass singularity. The model uses spherical launches outside a fixed steady primary with a radial gap. The small envelope has a genuine nonlinear self-field. This does not give damping for an open neighborhood in the full phase topology or an all-time theorem.

## Statement

Fix a classical compact spherical steady star with mass one and spatial radius \(R_*\). Outside it the force is Keplerian. Use radial coordinates \((r,w,L)=(|x|,x\cdot v/r,|x\times v|^2)\), the Kepler energy \(E=|v|^2/2-1/r\), and choose a nonempty compact patch of negative energies and positive \(L\) strictly away from circular motion on which both turning radii lie strictly beyond \(R_*\). Leave fixed margins in all these conditions. Take
\[
                    f(0)=f_*+\epsilon h,
\]
where \(h\ge0\) is smooth, spherical, supported on this patch with arbitrary radial phases. For any fixed \(A>0\), integers \(p,q\ge1\), there is a finite \(K\) such that the following holds uniformly on bounded \(C^K\) sets of such \(h\), for sufficiently small \(\epsilon>0\). Put
\[
 T=A\epsilon^{-1}\log^2(1/\epsilon).
\]
The exact solution stays in a common compact phase box through \(T\), with primary unchanged. There exists a static radial comparison force \(F_\epsilon^\sharp\), given by a finite iteration on the launch, with
\[
 \|F(t)-F_\epsilon^\sharp\|_{L^2_x\cap L^\infty_x}
       \le C\epsilon\langle t\rangle^{-p}+C\epsilon^q,
                  \qquad 0\le t\le T . \tag{1}
\]
Here \(\langle t\rangle=1+|t|\). The comparison is the force of a nonnegative static density, with the mass of the launch. Its generating distribution is stationary in a potential whose force differs from its own by \(O(\epsilon^q)\). One may take \(q>p+2\) to absorb the last term on the displayed interval.

There is also a scattering approximation in the last static flow used in the iteration, with a launch-dependent nonnegative profile and an error \(O(\epsilon^2\langle t\rangle^{-p}+\epsilon^q)\) in phase supremum. The halo law is free to vary in a relative open smooth ball on the prescribed support. Its instantaneous current can be nonzero; for example take a positive bump on the outbound portion. The gap prevents a connected positive set in this statement. A finite-time connected extension by small bridging matter is discussed separately.

For orientation, Chaturvedi and Luk, [arXiv:2409.14626v2, Theorem 1.4](https://arxiv.org/pdf/2409.14626#page=4), treat a spherical self-gravitating gas about an external Kepler center and give long-time decay estimates for potential derivatives through \(\epsilon^{-1}\log^{-2}(1/\epsilon)\) with derivative bounds. The argument here is independent. The main point is an estimate with growth \(\exp(C\sqrt{\epsilon t})\) for the error of an arbitrarily accurate approximate solution. That estimate allows any fixed constant in the positive-log-squared window above. We do not compare the number of derivatives needed.

## Static coordinates on a regular patch

We work only on a fixed enlargement of the halo patch. Fields and inputs in radial estimates use \(dr\) on a fixed compact interval \(I\subset(R_*,\infty)\) containing the enlarged radial range in its interior. For static forces close to Kepler in sufficiently high finite smooth norms, use radial angle \(\theta\) from pericentre, in radians, and frequency \(\omega=2\pi/\text{period}\). The angular speed is positive. We use both \((E,L)\) in the static potential and \((\omega,L)\) as actions, since the Kepler frequency is \((-2E)^{3/2}\). The measure for invariant functions is a smooth bounded positive multiple of \(d\theta\,d\omega\,dL\). Indeed the radial measure is \(4\pi^2 dr\,dw\,dL\), and energy and elapsed orbital time have unit Jacobian. All chart derivatives of any fixed required order are bounded using sufficiently many derivatives of the static force. This follows by starting at the simple inner turn, following the radial ODE for bounded time, and using the next transverse inner zero of \(w\) to find the period. Local inverse charts follow from the Jacobian and compactness. For comparison of static fields the same construction gives Lipschitz differences in any fixed finite lower norm. All fields close to Kepler here are close on the enlarged annulus; no behavior of an artificial Kepler force at zero is used.

Write \(R(\theta,\omega,L)\) for the radius. On the outward leg set
\[
 y(r,\omega,L)=2(E(\omega,L)-U(r))-L/r^2,
 \qquad \vartheta(r,\omega,L)=\theta\in(0,\pi)
\]
when \(y>0\), so \(w=\sqrt y\) and \(\vartheta_r=\omega/\sqrt y\). The two turns are simple uniformly. At fixed \(\omega,r\), \(y_L\) is strictly negative bounded away from zero since \(E_L|_\omega=0\) in Kepler. Close to either turn \(\vartheta\) or \(\pi-\vartheta\) is \(\sqrt y\) times a smooth factor, by the transverse flow. At fixed \(r,w\), \(L\mapsto\omega\) has derivative bounded away from zero by the same condition. All estimates below can be made on finitely many slightly larger coordinate rectangles in \((\omega,L)\) by a partition, with smooth amplitudes vanishing at their edges.

## A launch parametrix

Let \(\mathcal P\) be the signed radial self-force of a spherical phase law, using the enclosed mass formula. It maps compactly supported phase \(L^2\) into radial \(L^2(I)\) and phase sup into spatial force sup and \(L^2_x\). On distributions of equal mass the force difference vanishes outside \(I\) when supported on the halo annulus.

For input radial acceleration \(P(t,r)=P_\infty(r)+P_d(t,r)\) in addition to Kepler, transport \(h\) by this prescribed field from time zero, obtaining \(H[P]\). Start \(P_0=0\), iterate
\[
                  P_{i+1}=\mathcal P(\epsilon H[P_i]).
\]
The iteration is on the whole half-line. For each fixed number of steps, any fixed number of spatial derivatives and any fixed polynomial decay weight, the iterates split as above with their static parts bounded and their decaying parts bounded with that weight, both \(O(\epsilon)\). The difference \(P_{i+1}-P_i\) is \(O(\epsilon^{i+1})\) in these same split norms. Only finitely many derivatives of the launch are needed for each assertion. Moreover in the static coordinates of the Kepler field plus \(P_{i,\infty}\),
\[
 \epsilon H[P_i](s)=\epsilon H_i(\theta-\omega s,\omega,L)+B_i(s),
 \qquad \|B_i(s)\|_{C^1}\le C_i\epsilon^2\langle s\rangle^{-p-4}. \tag{2}
\]
The profiles \(H_i\) are nonnegative and supported in the enlarged patch. Their bounds in any fixed finite norm can be taken independent of the step number for sufficiently small \(\epsilon\) depending on that number, since they tend to the Kepler profile of \(h\).

Here are the norm details of this finite induction. For a static radial flow \(\Phi_s\) on a regular enlarged patch, all derivatives through order \(b\) of \(\Phi_{\pm s}\) cost at most \(C_b\langle s\rangle^{b+1}\) by the angle formula, also for a single difference divided by the difference of static inputs in sufficiently high smooth norm (increase the power to \(b+2\) for that difference). Pull back by \(\Phi_s\). The equation in initial coordinates is transport by
\[
 (D\Phi_s)^{-1}(0,P_d(s,R_s),0)
\]
in radial variables, evaluated along \(\Phi_s\). By the chain rule its \(C^b\) norm is bounded by a fixed polynomial in \(\langle s\rangle\) times \(\|P_d(s)\|_{C^b}\); for differences of two such vector fields use one more derivative and add the static difference times the decaying bound. The polynomial degree depends only on \(b\). Choose the input decay weight larger than this degree plus the desired output weight plus two. The pulled-back flow, with a harmless cutoff outside the enlarged patch, stays close to identity. Its derivatives, inverse and differences are bounded by integrating the variational equations inductively and applying Gronwall with integrable coefficients. They have limits at infinity with tails bounded by the integrals of the same polynomial majorants, including the tails of differences (subtract the two integrated ODEs). Smallness leaves all support strictly inside the region of the cutoff. This proves (2) and the corresponding Lipschitz statement for the profiles, with fast decay in every required lower norm for the remainders and differences, by choosing sufficiently many input weights and derivatives.

For the force of the free part of (2), use angular Fourier series. The mean gives the static force. In the velocity integral for density at fixed \(r\), use \(dw\,dL\) with smooth factor \(\pi/r^2\), changing \(L\) to \(\omega\) at fixed \(r,w\). The nonzero modes have factors \(e^{-im\omega s}\) with smooth compact amplitudes. Integrating by parts in \(\omega\) gives any fixed inverse power, including after a fixed number of radial derivatives, at finite loss of derivatives. The same estimates for differences follow by using the common \((r,w,\omega)\) variables, extending amplitudes by zero with support margins. Smooth angle exponentials across the turn are given by the phase chart. Angular derivatives of the profile pay all Fourier sums. The radial mass formula completes the Lipschitz mapping estimate from sufficiently high split norms to any prescribed finite lower ones. Applying it repeatedly, with the prefactor \(\epsilon\), proves the asserted difference bound. One works backwards through a finite list of required norms; there is no uniform-in-order convergence claim.

## Linear response to a winding profile

Let \(S(u)\) be static transport on the enlarged halo patch for a field as above. Write \(H_s=H(\theta-\omega s,\omega,L)\) for a smooth profile uniformly bounded with sufficiently many derivatives. Consider the radial force operator
\[
 (\mathcal K b)(t)=\epsilon \int_0^t
            \mathcal P S(t-s)\,[b(s,r)\partial_w H_s] ds .
\]
All supports of phase amplitudes stay in the enlarged patch. We prove, for \(W(t)=\exp[-B\sqrt{\epsilon t}]\) on \([0,T]\), that
\[
 \|W\mathcal K b\|_{L^2(dt\,dr)}
 \le (C/B^2+o(1))\|W b\|_{L^2(dt\,dr)}, \tag{3}
\]
as \(\epsilon\to0\) at fixed \(A,B\ge1\). Here \(C\) depends only on fixed geometry and a finite low profile bound. We may enlarge \(A\) to at least one. This is an estimate for the actual causal operator.

Expand the profile in angular modes \(l\). The derivative has two types of terms, with common factor \(e^{il(\theta-\omega s)}\).

* The leading term is \(-il s\,\omega_E w H_l\).
* The others are \(w\omega_E\partial_\omega H_l+il\theta_w H_l\), with \(\theta_w\) at fixed \(r,L\).

Expand the product with the input in angular index \(m\) before transporting. Put \(n=m-l\). Up to fixed normalizations, the kernel for each pair has form
\[
 \epsilon s^j\int e^{-im\omega t+in\omega s}\,A_{ml}(\omega)\,d\omega, \tag{4}
\]
where \(j=1\) for the leading term, \(j=0\) otherwise. The operator \(A_{ml}\) maps \(L^2(I)\) to itself. It integrates over \(L\) the product of smooth action amplitudes, the output factor
\[
 P_m(r,\omega,L)=\frac1{2\pi}\int_{R(\theta)\le r}e^{im\theta}d\theta
\]
times a bounded radial factor, and the input functional
\[
 Q_n b=\frac1{2\pi}\int e^{-in\theta} w(\theta)b(R(\theta))\,d\theta
\]
for the leading term. For the others the input weight can also be \(\theta_w\). All smooth action amplitudes and their first few derivatives are bounded by \(C_l=C\langle l\rangle^{-12}\), increasing the required finite profile norm as needed. The signs of \(\mathcal P\) and fixed factors do not affect the estimates.

On the allowed interval, \(P_m=\sin(m\vartheta)/(\pi m)\) for \(m\ne0\), extended by zero, and \(P_0=\vartheta/\pi\) extended by zero and one at the respective ends. The kernel of \(Q_n\) in \(dr\) is a constant times \(\omega\sin(n\vartheta)\) on this interval and zero elsewhere, by pairing the two legs. In particular it vanishes for \(n=0\). The alternative input functional with \(\theta_w\) has absolute kernel bounded by \(C\mathbf1_{y>0}/\sqrt y\); it is uniformly bounded from \(L^2_r\) to \(L^2_L\) at fixed \(\omega\) by the Schur test since the turns are simple and \(y_L\) is separated from zero.

### Two angular estimates

First the integral transform with kernel \(\mathbf1_{y>0}\sin(m\vartheta)\) in \((r,L)\) has \(L^2\) operator norm \(O(|m|^{-1/2})\), for fixed \(\omega\) and \(m\ne0\). To prove it take either exponential and partition smoothly into \(y\asymp d\) for dyadic \(d\) up to a fixed bound. On such a piece the mixed derivative is
\[
 \partial_L\partial_r\vartheta=-\omega y_L/(2y^{3/2})\asymp d^{-3/2}.
\]
In the product with its adjoint at \(L,L'\), wherever both cutoffs are active the same comparisons hold between them by monotonicity. The phase difference has radial derivative comparable in modulus to \(|L-L'| d^{-3/2}\) and its next two derivatives cost at most additional factors \(C/d\) each. The radial overlap has length \(O(d)\) by simplicity near the turns (the middle piece costs a fixed constant), and cutoff derivatives have sizes \(O(d^{-i})\). Two integrations by parts or the trivial bound give kernel
\[
 C d(1+|m||L-L'|/\sqrt d)^{-2}.
\]
The Schur test and square root give \(C d^{3/4}/\sqrt{|m|}\), summable over the pieces. This proves, in the leading case and the other case respectively,
\[
 \sup_\omega\|A_{ml}\|_{2\to2}\le
 C_l\langle m\rangle^{-3/2}\langle n\rangle^{-1/2},
 \qquad
 \sup_\omega\|A_{ml}\|_{2\to2}\le C_l\langle m\rangle^{-3/2}. \tag{5}
\]
Smooth compact action factors go between the two operators. The zero indices are covered by the elementary bounds above.

Second, in the leading case the operator Fourier transform in \(\omega\) satisfies
\[
 \left\|\int e^{-i\sigma\omega}A_{ml}(\omega)d\omega\right\|_{2\to2}
 \le C_l\langle m\rangle\langle n\rangle\,\langle\sigma\rangle^{-2}. \tag{6}
\]
Here only two integrations by parts are needed, with a redistribution at the two turning factors. Details follow. In the leading kernel use a tensor product in \((r,r')\) of \(P_m(r)\) and the sine kernel \(Q_n(r')\), times smooth coefficients in the two actions. Each first action derivative is bounded by a constant times
\[
 b(r)=1+\mathbf1_{y(r)>0}/\sqrt{y(r)}
\]
for \(P_m\), and by \(C\langle n\rangle b(r')\) for \(Q_n\). If both derivatives hit the same factor, use \(Z=\partial_\omega-(y_\omega/y_L)\partial_L\) at its fixed radius, so \(Zy=0\). Close to a turn \(Z\vartheta=O(\sqrt y)\) and \(Z\partial_\omega\vartheta=O(1/\sqrt y)\). Thus \(Z\partial_\omega P_m\) is controlled by \(C\langle m\rangle b(r)\), and \(Z\partial_\omega Q_n\) by \(C\langle n\rangle^2 b(r')\). Write the remaining term in \(\partial_\omega^2\) as \((y_\omega/y_L)\partial_L\partial_\omega\) and integrate in \(L\) by parts onto the other factor, the smooth amplitude or the bounded coefficient. In the latter estimates \(\langle n\rangle^2\le C\langle l\rangle\langle m\rangle\langle n\rangle\); take one more degree of profile decay to keep \(C_l\) as specified.

These manipulations hold distributionally. One justification is to use \(y\) as a normal variable in each turning chart and mollify the square-root profiles in that variable, retaining all smooth tangential variables. Equivalently smooth in a small positive \(y\)-layer by cutting each continuous factor to its turning value below \(y=\gamma\), unchanged for \(y>2\gamma\), with cutoff derivatives \(O(\gamma^{-i})\). The first derivative and tangentially differentiated first derivative estimates remain true uniformly because the deviations from the turning value and their tangential derivatives are \(O(\sqrt y)\) with the indicated mode factors. The resulting products are bounded after the integrations by a constant times \(b(r)b(r')\). This has bounded Schur integrals after integration in the two actions: integrate first in \(r'\) by turn simplicity and then in \(L\) by \(|y_L|\ge c\), or reverse \(r,r'\). Thus (6) follows by passage to the limit in the bilinear forms, including the coincident-turn region. For the estimates below the weaker factor \(C_l\langle m\rangle^2\) in (6) suffices.

### Time-operator bounds

For \(mn\ne0\) the full-plane operator in (4) without \(\epsilon s^j\) has norm at most
\[
 C\sup_\omega\|A_{ml}(\omega)\|/\sqrt{|mn|}
\]
by first Fourier transforming in \(s\), evaluating at \(n\omega\), multiplying and using Plancherel in \(t\). Write this last upper bound using (5) as \(H_{ml}\); in particular in the leading case \(H_{ml}\le C_l'\langle m\rangle^{-3}\) with \(C_l'\lesssim\langle l\rangle^{-10}\). The corresponding other bound is \(C_l'\langle m\rangle^{-5/2}\). Restricting to any intervals in \([0,T]\) and then cutting to \(s<t\) costs at most an extra \(C\log(2+T|mn|)\). Indeed decompose the square into a left input half and right output half, then repeat on each diagonal square. At each depth the rectangles have disjoint inputs and disjoint outputs. Stop when the side is at most \(1/\sqrt{|mn|}\) and use the integral kernel bound \(C\sup_\omega\|A_{ml}\|\) on the last triangles. This proves the stated logarithmic estimate.

On any already causal operator, multiplication of its kernel by \(e^{-\phi(t)+\phi(s)}\) costs at most one in norm for nondecreasing real \(\phi\). Indeed it agrees there with \(e^{-|\phi(t)-\phi(s)|}\), an average of unitary phase conjugations by the Fourier representation of \(e^{-|x|}\) with a probability density. In particular we may use the causal logarithmic estimate unchanged after weighting.

All terms with \(j=0\) and nonzero indices therefore cost at most \(C\epsilon\log(2+T)\) after summation. When exactly one index is zero, a single Plancherel estimate in the nonzero variable and Cauchy–Schwarz in the other give \(C_l\epsilon\sqrt T\) up to fixed factors. These kernels depend on only one time variable, so the causal restriction in this bound follows by applying the one-variable estimate at each fixed value of the other with the appropriate truncated input or output. If both vanish the input is a constant times \(w b(R)\) of zero angular mean. In the leading term \(n=0\) gives zero and \(m=0,n\ne0\) costs \(C_l'\epsilon\sqrt T\) by (6), since \(s\langle ls\rangle^{-2}\in L^2_s\). The leading \(l=0\) term is absent.

It remains to control the leading term with all indices nonzero. Use \(M=\epsilon^{-1/8}\). The contribution of \(|m|>M\) by the logarithmic bound is at most \(C\epsilon T M^{-2}\log(2+TM)=o(1)\). We can omit \(s<1\) at cost \(C\epsilon\sqrt T\) by the direct phase \(L^2\) transport bound, treating that input restriction on the original leading operator before the high-mode split.

Divide the remaining input into dyadic blocks \(S\le s<2S\). For \(t\ge4S\) causality is automatic. The full-plane estimate and time weight give a bound for the block after summing modes of at most
\[
 C\epsilon S\exp(-cB\sqrt{\epsilon S}).
\]
These bounds sum over all blocks to \(C/B^2\), by splitting at \(B^2\epsilon S=1\). For the output \(S\le t<4S\) the blocks have bounded overlap, so it suffices to estimate each block uniformly. Factor the weight there into \(e^{-b(t-s)}\) and a nondecreasing-weight ratio of norm cost one, with \(b=B\sqrt{\epsilon/S}/4\) by the derivative of \(B\sqrt{\epsilon t}\).

Set \(\Delta=t-s\), \(\sigma=m\Delta+ls\). If \(l/m>0\), the entire causal region satisfies \(|\sigma|\ge S+|m|\Delta\). If \(l/m<0\), take \(d_0=S/(4|m|)\). For \(\Delta<d_0\), including negative lags, \(|\sigma|\ge c(S+|m||\Delta|)\). To handle this second case replace the weighted causal kernel on the whole block by the unrestricted kernel times
\[
          e^{-b d_0}g_0(b(\Delta-d_0)),
\]
where \(g_0\) is smooth, zero below \(-1\), and equals \(e^{-x}\) for \(x\ge0\). The replacement agrees for \(\Delta\ge d_0\). Its norm is at most \(C e^{-b d_0}\epsilon S H_{ml}\) by the full-plane estimate and the integrable Fourier transform of \(g_0\). The error has bounded multiplier on \(\Delta<d_0\). In both sign cases (6) and Schur in the time variables bound the separated part by
\[
 C_l'\epsilon S |m|^2\int_{\mathbb R}(S+|m||\Delta|)^{-2}d\Delta
 \le C_l'\epsilon |m| .
\]
The sum costs \(O(\epsilon M^2)=o(1)\). The unrestricted replacements cost at most
\[
 C\epsilon S\sum_{m\ge1}m^{-3}\exp(-cB\sqrt{\epsilon S}/m)
 \le \frac{C\epsilon S}{(1+B\sqrt{\epsilon S})^2}\le C/B^2 .
\]
After recombining the causal pieces we can restore the nondecreasing-weight ratio, as justified above. This proves (3). The Fourier expansions can first be used with finite angular sums and smooth inputs, and passed to the limit by the stated summable bounds and the usual angular \(L^2\) expansions for finite times.

## Stability of the approximate solution

Fix the low profile bound for (3) larger than the Kepler launch bound by one. Take \(B\) so \(C/B^2<1/8\). Choose the number \(N\) of iterations sufficiently large depending on \(p,q,A,B\), and then \(\epsilon\) sufficiently small. The earlier finite-induction observation is important here: in low norms the profile bound, static chart margins and decay estimate \(\|P_{N,d}(s)\|_\infty\le C\epsilon\langle s\rangle^{-6}\) can all be fixed independently of \(N\) by taking \(\epsilon\) small after fixing \(N\).

Write \(f_a=\epsilon H[P_N]\), \(e=f_{\rm halo}-f_a\), and
\[
 D=\mathcal P f_{\rm halo}-P_N=\mathcal P e+R_N,
 \qquad R_N=P_{N+1}-P_N.
\]
All time estimates below are valid on every initial subinterval of \([0,T]\). Bootstrap that the true halo stays in a fixed enlarged patch, strictly inside the region where the static chart and all its full orbits are defined, and \(\|e\|_\infty\le\epsilon^5\). The launch patch leaves room for both margins. While this holds the primary is unchanged by shell symmetry and the halo sees only the Kepler field of that mass and its own field. The true transport equation for \(e\) has source \(-D\partial_w f_a\), zero initial value. Since the velocity and spatial ranges are bounded and \(\|\partial_w f_a(s)\|_\infty\le C\epsilon\langle s\rangle\), volume preservation gives
\[
 \|e(s)\|_2\le C\epsilon\int_0^s\langle u\rangle\|D(u)\|_{L^2(I)}du .
 \tag{7}
\]

Alternatively use static transport \(S\) under the field at infinity of the last input. The sources in its Duhamel formula are
\[
 -D\partial_w f_a,\qquad
 -P_{N,d}\partial_w e,\qquad
 -D\partial_w e .
\]
Apply \(\mathcal P\). In the first source the main term costs at most \((C/B^2+o(1))\|WD\|_2\) by (2)–(3), and the rapidly decaying remainder costs at most \(C_N\epsilon^2\sqrt T\|WD\|_2\), by static volume preservation and Cauchy–Schwarz in time. For either other source use
\[
 \|\mathcal P S(t-s)\partial_w b\|_{L^2(I)}
       \le C\langle t-s\rangle\|b\|_{L^2_{x,v}} . \tag{8}
\]
Indeed, dualizing against a radial field test gives the integral of a radial primitive evaluated at the later radius, whose derivative in launch velocity costs at most \(C\langle t-s\rangle\) by the static chart. After integrating by parts the test evaluated at the later radius has phase \(L^2\) norm bounded by its radial norm on the fixed full patch, by volume preservation and bounded velocities. This argument uses only the support of \(b\), and the two fields multiplying \(e\) commute with \(\partial_w\).

The second source after (8), (7) and monotonicity of the weight costs at most
\[
 C\epsilon^2\langle T\rangle^{3/2}\|WD\|_2
       \int_0^\infty\langle s\rangle^{-6+3/2}ds ,
\]
since \(W(s)\|e(s)\|_2\le C\epsilon\langle s\rangle^{3/2}\|WD\|_2\). The third costs at most \(C\epsilon^5\langle T\rangle^2\|WD\|_2\) by time convolution and the bootstrap. Both tend to zero. Thus
\[
 \|WD\|_2\le 2\|W R_N\|_2\le C_N\sqrt T\epsilon^{N+1},
 \qquad
 \|D\|_2\le C_N\sqrt T\epsilon^{N+1-B\sqrt A}.
\]
The exponent after removing the weight permits an arbitrarily high fixed power by the choice of \(N\).

For completeness the uniform bounds and support follow without derivatives of the force error. The field difference is uniformly bounded in radial first derivative on the bootstrap by the radial mass formula, the bounded velocities and phase sup bounds. The one-dimensional interpolation inequality therefore makes \(\int_0^T\|D\|_\infty dt\) arbitrarily small to a fixed polynomial order by increasing \(N\). Indeed pointwise in time the sup is bounded by \(C(\|D\|_{L^2(I)}^{2/3}+\|D\|_{L^2(I)})\). Integration along the true characteristics then gives \(\|e\|_\infty\le C\epsilon\langle T\rangle\int_0^T\|D\|_\infty dt\), improving the bootstrap and giving any desired fixed power. The energy of the last static potential on each halo trajectory changes by at most a constant times \(\int_0^T(\|D\|_\infty+\|P_{N,d}\|_\infty)dt=O(\epsilon)\), while \(L\) is constant. The fixed margins keep all particles inside a smaller patch. Smooth continuation on this finite interval follows from the radial mass formula giving bounded first force derivatives and the variational equation, away from the center for the halo. Initially separated components remain so by this argument; the full solution obtained by adjoining the primary obeys the unmodified Poisson equation everywhere.

Take \(F_\epsilon^\sharp=F_*+P_{N+1,\infty}\). The mean in the transported free profile produces this force. The law \(f_*+\epsilon\langle H_N\rangle_\theta\) is steady in the field \(F_*+P_{N,\infty}\), and the two static fields differ by \(O(\epsilon^{N+1})\). The static mean has the exact halo mass by volume preservation and decay of the remainder in (2). The true force difference from the comparison is \(\mathcal P e+P_{N+1,d}\), giving (1). This proves the launch theorem.

## Replacing the comparison by an exact equilibrium

In fact one can take in (1) the field of an exact equilibrium of the same mass. Use radial action
\[
                 I_U(E,L)=\frac1\pi\int_{r_-}^{r_+}
                          \sqrt{2(E-U(r))-L/r^2}\,dr .
\]
The derivative in energy is the period divided by \(2\pi\); the coordinates \((\theta,I_U,L)\) therefore give phase volume \(4\pi^2 d\theta\,dI_U\,dL\). Write the final angular mean in the last static coordinates as \(M(I,L)\), extending by zero off a compact regular action patch. The norm of \(M\) in \(C^1\) is bounded independently of small \(\epsilon\). Replace the halo mean by \(\epsilon M(I_U,L)\) in a nearby static potential \(U\), with no change of mass. This law is defined inside a fixed larger band and zero outside, using the regular patch with margins. In particular it vanishes on every orbit reaching the primary.

More explicitly take a small closed ball of radial potentials around the last static potential on the enlarged interval, in \(C^1\). For nearby potentials the two allowed turns in the enlarged band remain unique and simple, with the radial radicand uniformly positive away from the turn neighborhoods. The map from the potential to the phase law on this band is Lipschitz from \(C^1\) to \(C^0\) with constant \(C\epsilon\). Indeed differentiate the action integral along the segment of potentials and include the energy variation at the tested phase point. The derivatives of the endpoints contribute zero and the reciprocal square root integrates uniformly. The same estimate holds across the unused collar by extension. Mapping this law to its Newton potential and adding the unchanged primary is thus a strict contraction for small \(\epsilon\). It maps the ball into itself since its value at the last input differs from that input by \(O(\epsilon^{N+1})\) in \(C^1\). Potentials here are normalized at infinity, which is consistent with the iteration by radial integration of the static forces. The fixed point differs by \(O(\epsilon^{N+1})\), generates its own force, and has a classical phase law by regularity of the mass formula and the action integral on the regular band. The primary remains stationary since the halo force vanishes there. Off the enlarged interval both halo fields agree by the mass and radial support. This proves the claimed replacement globally in both field norms.

## Connected launches without a point mass

Assume the primary is the compact isotropic star of the question. Choose a fixed negative energy ceiling \(e_b\) above the occupied stellar energies and the enlarged halo launch energies, with a little room and still strictly negative. The connected set \(E_*=|v|^2/2+U_*(r)<e_b\) has compact closure. Add a smooth spherical law \(b_\epsilon\) positive throughout this set, zero off it and satisfying
\[
                \|b_\epsilon\|_{C^1}\le\exp(-T^4).
\]
Such laws exist by smooth bumps in an exhaustion of the open set and rotation averaging. Then (1) holds for the resulting connected solution on the same interval with the same error orders. The bridge is not assumed to follow static orbits.

Here is a direct estimate. Compare to the unbridged solution on a provisional enlarged common box. Its force error from the last static force is integrable in time with integral \(O(\epsilon)\) by (2) and the stability estimates. Its spatial force derivative is uniformly bounded by the radial mass formula since the phase sup norm and speeds are bounded. The characteristic variational equation bounds the gradient of its phase law by \(C e^{C T}\). A sharper bound useful for the explicit bridge above is \(C(1+T)\). The steady primary has bounded gradient. For the halo, relative to the last static flow the perturbing acceleration is \(P_{N,d}+D\), whose first spatial derivative is bounded by \(C\epsilon\langle t\rangle^{-6}+C_q\epsilon^q\) for any desired fixed \(q\) by the iteration and the radial mass formula applied to \(e\). Increase \(N\) if needed. In the pulled-back radial variables its first variation is integrably bounded by the static polynomial derivative estimates in the parametrix step (one can take a higher fixed decay weight for \(P_{N,d}\)). Hence the pulled-back phase gradient is bounded. The static chart gives at most linear growth after pushing forward. Conversion from radial to Cartesian phase derivatives on the compact annulus is bounded.

For the sup difference of the two solutions one can now compare along the bridged characteristics. The force difference on the provisional box is bounded by a constant times that sup difference. Gronwall thus gives \(\exp(-T^4+C(1+T)^2)\), negligible to every required order. The last static energy on **every** bridged trajectory has derivative bounded by its speed times the deviation from the last static force. This deviation has time integral \(O(\epsilon)\) including the new error, uniformly on the provisional box. All initial points have an energy margin independent of \(\epsilon\); since the static potential converges uniformly to the primary potential, a fixed, sufficiently large provisional box therefore improves itself. This proves the bound through \(T\). The positive set stays connected by the flow, the spatial center, momentum and spin are zero, and the support bound is independent of the smallness. The velocity fibers are connected initially only as far as asserted here. In the exact comparison equilibrium one may adjust mass by the negligible bridge mass via a small steady rescaling.

If desired match the original stellar mass and energy exactly at launch. For a solution \(f\) let
\[
 f_{b,c}(t,x,v)=b^2c\, f((b/c)t,bx,cv).
\]
Direct substitution gives the Vlasov–Poisson equation with mass multiplied by \(b^{-1}c^{-2}\) and total energy by \(b^{-1}c^{-4}\). Since the stellar energy is negative and the deviations are \(O(\epsilon)\), the two positive factors solving the matching equations are \(1+O(\epsilon)\). Apply the same transformation to the comparison equilibrium. The time factor is harmless by starting the construction with a larger fixed \(A\). The scaled launches converge in phase \(C^1\) and retain a common compact phase box through the stated interval.

These are finite windows, however large the fixed multiplier. The bridge size depends on the chosen horizon. Neither permanent confinement nor convergence for any of these fixed launches is implied.
