# Analytic angular traces obstruct compact radial pulsations

Local proof draft. This obstruction concerns a subclass of confined stars. Only velocity **angle** on two nearly radial cones needs to be analytic in the phase law. The argument makes no high-speed extension of that law.

## Statement

Fix a compact isotropic Lane–Emden star and a common compact phase support bound. Write \(g(t,x,v)=\int_{SO(3)} f(t,Qx,Qv)\,dQ\) with probability Haar measure. Assume classical Vlasov–Poisson evolution with spherical force and that \(g\) is periodic of some period \(P>0\). This includes a periodic, possibly nonspherical phase law with spherical force. Then \(g\) obeys the same transport equation and gives the same force, which is periodic. Extend periodically in both directions.

Choose any speed \(q>0\) strictly inside the occupied stellar velocity ball at the center, an arbitrarily narrow open speed interval \(I\) about it and any \(0<\eta<1/2\). There are fixed positive constants \(a,P_0,c,\delta\), with the spatial collar \([2a,3a]\) well inside the star, for which the following holds. Suppose

* the initial phase \(C^1\) distance is less than \(\delta\),
* the force is stationary for \(r\ge ca\),
* on \([0,a]\) the radial force is real analytic in time with values in \(C([0,a])\).

Define the angular test at \((t,r)\) to require that for each \(s\in I\) and each sign, the function
\[
 z\mapsto g(t,r e_1,s(\pm\sqrt{1-z^2}\,e_1+z e_2))
\]
is real analytic for \(0<z<\eta\). No extension through zero, common analytic radius, or analyticity in speed is required.

Then the force is stationary everywhere under either additional condition.

1. The angular test holds at \((t,2a)\) for every time.
2. \(P\le P_0\), and the angular test holds at \((0,r)\) for each \(2a\le r\le 3a\).

In particular finite Fourier forcing in the core suffices for the time assumption. The first case has no period bound. Neither case needs spatial analyticity of the force, a lower bound on the size of the oscillation, or matching additional conserved quantities.

## Trapped tori at the crossing speed

Set \(U(t,a)=0\), \(F=-\nabla U\), using this gauge also for the reference star. By phase sup conservation and the box, \(|U_r(t,r)|\le K r\) for a fixed \(K\) by spherical integration. The initial density is uniformly close to the stellar one. Hence on fixed compact radial intervals the initial potential is close in \(C^2\), by the enclosed mass formula. Use \(d=2a\) as section. At \(d e_1\) the stellar velocity derivative in \(u\) for \(v=u e_1+w e_2\) is strictly negative uniformly near \((q,0)\), and remains so for \(g(0)\) by smallness. We take \(c\) small compared to \(\eta\), then \(a\) sufficiently small, then \(\delta\) sufficiently small.

On the stationary region consider the radial period at energy \(E\) and angular momentum length \(j\), with speed \(s(r)=\sqrt{2(E-U(r))}\). There is a fixed interval of energies about \(q^2/2\), uniform for small \(a\), such that for
\[
 4ca q < j < 5ca q
\]
radial oscillations stay in the stationary region, cross every radius of the collar with \(s(r)\in I\), \(j/(rs(r))<\eta\), and have strictly positive period derivative in \(E\).

Here are the details of the derivative claim. For the star first set the potential to zero at the center. On radial orbits with apocentre \(A\) inside the stellar radius, the radial period is
\[
 2\int_0^1 \left(2\int_z^1 y\,\frac{M(Ay)}{(Ay)^3}\,dy\right)^{-1/2} dz .
\]
Its derivative in \(A\) is strictly positive, since \(M(r)/r^3\) has strictly negative derivative for positive interior radii by strict density decrease. Differentiation costs only the integrable endpoint factor \((1-z)^{-1/2}\) on a compact interval of interior apocentres. Energy increases strictly with \(A\). The derivative persists at small positive \(j\). Indeed with \(x=r^2\) the period is
\[
 \int_{x_-}^{x_+}\frac{dx}{\sqrt{2x(E-U(\sqrt x))-j^2}}.
\]
The stellar potential is smooth in \(x\) near zero, as follows by iterating the radial Poisson equation in the form \(dU(\sqrt x)/dx=2\pi\int_0^1 z^2\rho(\sqrt x z)\,dz\) with smooth density law in the interior potential. The two endpoint roots are simple even at \(j=0\). After affine rescaling to \([0,1]\) factor out \(y(1-y)\) in the radicand. The remaining factor is positive and \(C^1\) in energy through \(j=0\), by divided differences at each end. The gauge change back to radius \(a\) shifts energies by \(O(a^2)\).

For the specified momenta the inner turning radius is \(j/\sqrt{2(E-U(0))}\,(1+o(1))\) for the star, hence lies strictly between \(ca\) and \(2a\) for the chosen narrow energy interval. The outer turn stays in a compact interior neighborhood well beyond \(3a\). After fixing \(a,c\), both turns stay simple and strictly exterior to the core for the perturbed static potential. The same factored period integral gives continuity of its energy derivative under \(C^2\) perturbations on this fixed region. In detail, near either rescaled endpoint divide first by the vanishing linear factor using the integral of the first derivative along the segment from the endpoint. One parameter derivative then uses only the second spatial derivative and first derivatives of the roots. Away from the endpoints continuity is immediate. Compactness on closed subranges, or starting with slightly wider intervals, gives the asserted patch. The speed and angle bounds follow directly by shrinking the energy interval and choosing \(c,a\) small.

## From trapped to crossing data

The radial period divided by \(P\) is irrational on a dense subset of the patch. Simultaneous rotation invariance reduces motion at given \(j\) to the radial phase plane. Thus on each irrational radial circle transport and periodicity make \(g\) constant all along that circle and at all times, by density of period iterates. By continuity this holds throughout the patch.

At each fixed energy in the indicated interval, the two radial signs give traces analytic in \(j\) on \(0<j<\eta r s(r)\) whenever the angular test holds. On the patch they agree at all tested times, radii and signs. The one-variable identity theorem applied at fixed energy extends equality to the common smaller momenta. In case 1 this gives a time-independent common section law \(H(E,j)\) for both signs at \(d\). In case 2 it gives a common initial law \(H(E,j)\) throughout the collar for both signs. In each case the law is strictly decreasing in \(E\) at fixed \(0<j<4ca q\), as seen from its initial outgoing trace at \(d\) and the derivative bound there. We can narrow the fixed energy interval and decrease \(c,a,\delta\) in the order above to ensure these uniform bounds.

## Prescribing the turn

Start a test characteristic at time \(t\) at its pericentre \(0<b<ca\) with tangential speed \(p=1/\lambda\), hence \(j=bp\). For each sign \(\epsilon=\pm1\) let the crossing time of radius \(r\) be \(t+\epsilon\lambda s_\epsilon(r)\), where
\[
 s_\epsilon(r)=\int_b^r
 \left[1-b^2/y^2-2\lambda^2\int_b^y U_r(t+\epsilon\lambda s_\epsilon(z),z)\,dz\right]^{-1/2}dy .
\]
This is radial energy integration on each monotone side. The last term in brackets has modulus at most \(K\lambda^2 y^2(1-b^2/y^2)\) on real paths. Thus for \(0<\lambda<2/q\) and \(r\le d\) both crossings exist, with no second turn and with \(s_\epsilon(r)=(1+O(K\lambda^2 d^2))\sqrt{r^2-b^2}\). The initial radial acceleration is strictly positive by the same bound.

For each fixed \(b\) these solutions depend real analytically on \((t,\lambda)\), including across \(\lambda=0\). To see this use the integral equation on continuous functions. Factor out \(1-b^2/y^2\) from the bracket. The remaining normalized inner integral is bounded by \(d^2/2\) times the sup of \(|U_r(z)/z|\) along the evaluation path, finite also in a small complex neighborhood for fixed \(b>0\). Local analytic extension in time is uniform by periodicity, and the static part needs none. The remaining bracket is bounded away from zero near a real solution. Thus the integral operator is analytic by convergent power series and the integrable weight \((1-b^2/y^2)^{-1/2}\). Its function derivative is Volterra, bounded at \(r\) by a constant times the integral of the running sup of the variation against that weight. Its powers have factorial decay by ordered integration. The analytic implicit function theorem applies to identity minus this operator. This argument avoids differentiating the force in radius to arbitrary order.

For \(p\) near \(q\) the two section speeds satisfy \(|v|^2=p^2+O(Kd^2)\). Thus the energies lie inside the fixed interval and the momenta are below \(4ca q\). In case 1 transport and strict monotonicity therefore give equal energies at the two crossings.

In case 2 choose \(n=\lceil 5a/(qP)\rceil\), \(P_0=a/(10q)\). For \(t\) near \(nP/2\) and \(p\) near \(q\), the transit times from the turn to \(d\) are within \(0.1a/q\) of \(2a/q\), by making \(a,c\) and the relative speed neighborhood small. At times zero and \(nP\) the two endpoints therefore lie strictly between \(2a\) and \(3a\), since the radial speeds remain near \(q\) on the intervening static legs. Periodicity, transport and the common law \(H\) give equal energies there, hence also at the two sections. This step uses a phase period.

## Recovery

In both cases the energy difference divided by \(\lambda\) is
\[
 \sum_{\epsilon=\pm1}\int_b^d U_t(t+\epsilon\lambda s_\epsilon(r),r)\,s_\epsilon'(r)\,dr.
\]
It vanishes on an open rectangle of times and speeds. The same analytic argument with the integrable weight shows this expression is real analytic on the connected parameter domain. At zero inverse speed we obtain for all \(t\)
\[
 0=2\int_b^d U_t(t,r)\,r\,dr/\sqrt{r^2-b^2}.
\]
For \(b\ge ca\) the identity already holds by stationarity and the gauge. Set \(x=b^2,y=r^2\), integrate again against \((x-z)^{-1/2}\) on \([z,d^2]\), and interchange integrals. The inner integral equals \(\pi\), giving \(\pi\int_z^{d^2}U_t(t,\sqrt y)\,dy=0\). Thus \(U_t=0\) and the force is stationary.

The essential remaining escape is a nonanalytic crossing trace, for instance one that changes smoothly only at velocities reaching the core. The proof also leaves nonanalytic forcing, nonspherical motion, and time dependence extending throughout the star open.

## Removing phase and field periodicity

Here is an independent version for forward solutions, using the same fixed constants. Keep the spherical force, stationary exterior, common box, initial smallness and analytic time assumption on positive times. Suppose that on the section \(d\)

* the angular test holds for \(0\le t\le 5a/q\),
* along some sequence \(t_n\to\infty\), the outgoing section traces of \(g(t_n)\) are equicontinuous in energy at fixed \(j\) on the trapped patch above. Equicontinuity on each compact subinterval at each fixed \(j\) suffices.

Then the force is stationary. No periodicity of any observable is needed. For example the second condition follows from bounded velocity gradients there along that sequence. Thus a nonstationary analytic-in-time compact radial pulse meeting the early angular test forces the sup of the velocity gradient on this fixed exterior patch to tend to infinity.

To prove the assertion, fix \(j\) and put phase zero at the outgoing section, measuring radial phase in turns. Denote the initial law in the trapped chart by \(A(E,\theta)\), continuous and periodic in \(\theta\). At the section the later law equals \(A(E,-t_n/T(E,j))\), with \(T\) the trapped period. For any interior \(E_0\) and any two phases, strict positive period derivative gives energies tending to \(E_0\) realizing those phases at time \(t_n\), since the phase derivative in energy is locally bounded below by a positive multiple of \(t_n\). Equicontinuity implies equality of the two initial values at \(E_0\). This proves constancy on every trapped radial circle. The angular identity then gives the common law at the section throughout the early interval. Use turns with \(t\) near \(5a/(2q)\) and speeds near \(q\), so both crossings are in the early interval. The analytic continuation in inverse speed is valid down to zero for these times because the entire transit stays at positive time for all intervening higher speeds by the transit bound. Abel inversion gives stationarity on this open time interval. Time analyticity of the field extends it to the full positive axis, and continuity includes zero.

## Checks on sharp distinctions

* The high-speed limit uses the work as an analytic function at **fixed turning radius**. Keeping angular momentum fixed instead would collapse the turning radius to zero and would not give the Abel family.
* For a check of factors take a test time derivative \(U_t=(L^2-r^2)_+^2\). For \(0<b<L<d\) the limiting work divided by inverse speed is \(16(L^2-b^2)^{5/2}/15\), by integrating \((L^2-b^2-y)^2y^{-1/2}\) in \(y=r^2-b^2\). Thus a pulse of one sign cannot disappear in the limit. Sign changes require the second Abel integration in the proof.
* A smooth cutoff in angle supported below \(j=ca q\) on the section can have arbitrary small \(C^1\) norm and vanish on the trapped patch. For example multiply a smooth nonzero bump in \(j/(ca q)\) supported in \((1/4,1/2)\) by a small scalar and a speed cutoff. This tests only the continuation step, and supplies no self-consistent evolution. It illustrates why the proof cannot silently substitute smoothness for the angular test.
