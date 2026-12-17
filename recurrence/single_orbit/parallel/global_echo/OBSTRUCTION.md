# Late echoes at fixed amplitude in a Kepler annulus

This note gives an obstruction to an all-time differentiable damping theorem. The base solutions are **actual nonstationary self-consistent solutions**, with a fixed positive halo mass during the test. Arbitrarily large observation times are used at that same mass. The conclusion concerns sensitivity, not failure of convergence. We use the coordinates, measures, and radial operators of ../periodic/HALO.md. A signed radial acceleration includes its sign throughout.

## Result

Inside any open regular eccentric exterior orbital patch as in HALO, choose integers \(k\ge1,\ p\ge0\). There are smooth nonnegative spherical halos of arbitrarily small positive mass, arbitrarily small in any prescribed finite smooth norm at launch, with the following properties.

* The star is unchanged. The halo stays in a fixed compact exterior box forever and scatters in a nearby static potential, with stretched exponential field convergence.
* At such a launch \(f\) there is **no finite constant** bounding the one-sided force derivative by
\[
 \|\partial_\lambda F[f+\lambda b](t)|_{\lambda=0+}\|_{L^2_x}
           \le C_f(1+t)^p\|b\|_{C^k},\qquad t\ge0.                 \tag{1}
\]
Here \(b\) can be restricted to smooth nonnegative spherical additions on the given patch. Equivalently the same bound fails for actual differences divided by \(\lambda\) with arbitrarily small positive \(\lambda\), on finite intervals of classical separated evolution. The implication from derivative failure to difference failure uses just differentiation on each fixed finite interval.

Thus even arbitrarily large fixed polynomial growth and arbitrarily large **fixed finite** derivative loss do not suffice for local Lipschitz control of the evolution of the force throughout this class. The base launch may depend on the two orders. This does not test continuity without a modulus, Gevrey topology, or decay of a single initial datum. The patch is separated and additions can change mass. There is no external point mass. The star supplies the unit Kepler field on the exterior.

We give details because replacing the base solution by a free winding and passing to a finite-order small-mass approximation would not suffice at fixed mass.

## Preparation of a frequency gap

Fix \(d>k+p+1\). Use a closed band \(J\) of positive frequencies near a regular orbit such that \(jJ,\ 1\le j\le d\), are separated from \(nJ\) for all other positive integers \(n\ne j\). Use nested smaller bands with strict margins. In the static potential \(U\) take the halo mean \(\epsilon H_0(E,L)\) with a compact smooth plateau in \(E\) covering the central smaller frequency band \(J_0\) for all relevant \(L\), and supported within \(J\). In particular
\[
 jJ_0\cap n\,\operatorname{supp}_\omega H_{0,E}=\varnothing
 \quad (1\le j\le d,\ n\in\mathbb Z).
\]
These choices can be made in Kepler energy with margins, since the frequency is strictly monotone and independent of \(L\) there. Use an \(L\)-cutoff times an energy bump. All cutoffs here can be Gevrey of order \(g=10/9\) (use \(\exp(-x^{-9})\) for \(x>0\), extended by zero, and normalized transitions). Choose \(U\) self-consistently from this mean plus the primary. The potential map is a contraction on a small fixed uniform ball on the enlarged annulus by the bounded velocity range, energy Lipschitz constant and factor \(\epsilon\). Use only the exterior component with the fixed orbit margins, zero on a collar of the annular endpoints. The turns and all fixed smooth estimates persist by the radial Poisson ODE. In fact \(U\) is Gevrey \(g\) there, uniformly for small \(\epsilon\), since the density is the fixed-box velocity integral of a Gevrey function of \(r,U,w,L\).

We recall elementary regularity conventions used here. Gevrey \(g\) means bounds \(C^{i+1}(i!)^g\) on derivatives of order \(i\) on compact charts. Composition, implicit regular maps, and bounded-time regular ODE flows preserve these bounds. One proof divides Taylor coefficients of total degree \(i\) by \((i!)^{g-1}\). Products and compositions of increments are then majorized coefficientwise by ordinary analytic majorants since \(m!\prod_{a=1}^m i_a!\le i!\) for positive parts of \(i\). For implicit equations isolate the invertible linear term and majorize the remaining recursion by the analytic implicit equation with absolute coefficients and a bound on the inverse. For flows use the integrated variational recursion for increments about the given trajectory, majorized by the solution of \(y'=C y/(1-Cy)\) with a constant multiple of the parameter increment as initial value (include frozen parameters as variables). Bounded times allow a smaller initial radius. Time derivatives follow also by rescaling time to the unit interval. The bump estimate follows by Cauchy on circles of radius \(c x\) and optimizing \(x^{-i}e^{-c x^{-9}}\). Compact Gevrey Fourier integrals decay as \(C e^{-c|t|^{9/10}}\) by integrating by parts and optimizing the integer order. These arguments work with fixed additional low derivatives.

Use static angle from the inner turn and put
\[
 h_s=H_0+H_1(\omega,L)(e^{i(\theta-\omega s)}+e^{-i(\theta-\omega s)}),
       \qquad f_s^0=\epsilon h_s .
\]
Take nonzero nonnegative Gevrey \(H_1\) supported well within \(J_0\) and where \(H_0>3H_1\) with a positive margin. We can shrink all supports about the selected orbit, before choosing \(\epsilon\). Write \(S(u)\) for static phase transport and \(\mathcal P\) for the halo force. The force of \(f_s^0-\epsilon H_0\) decays with exponent \(9/10\) in every fixed radial smooth norm, by changing \(L\) to \(\omega\) at fixed \(r,w\) as in HALO. The same is true for any single compact Gevrey angular packet with nonzero index.

## A backward bound on arbitrarily long intervals

Here is a detail concerning rough radial inputs. At fixed frequency the two opposite turns cannot both be held fixed when integrating by parts in frequency. A polynomial estimate there is adequate.

Let \(K^-\) have kernel \(\mathcal P S(t-s)[\,\cdot\,\partial_w f_s^0]\), \(0\le t<s\le T\). For \(a=7/10\) or \(8/10\), \(W_a(t)=\exp((1+t)^a)\), we have
\[
 \|W_a K^- b\|_{L^2(dt\,dr)}\le C\epsilon\|W_a b\|_2,             \tag{2}
\]
independent of \(T\). Use HALO (4)–(5), including its full-plane Plancherel and triangular logarithm estimates. Here \(l=0,\pm1,\ n=m-l,\ \sigma=m(t-s)+ls\). For \(|\sigma|\ge C_0(1+|m|)\) the operator Fourier kernel before the factor \(\epsilon s^j\) has the bounds
\[
 C_N|\sigma|^{-N}+
 \frac C{1+|m|}\begin{cases}
 h^4 &\text{input with }w,\\
 h^3 &\text{input with }\theta_w ,
 \end{cases}
\quad h=|\sigma|^{-1/2}+(1+|m|)/|\sigma| .                    \tag{3}
\]
To see this use the two radii \(r,r'\) of HALO. Near opposite turns change \((\omega,L)\) to \(y(r),y(r')\). The determinant is separated from zero by \(r\ne r'\) and \(E_\omega\ne0\), and both partial derivatives of \(\omega\) in these coordinates are bounded away from zero by transversality. The nonconstant pieces at the turns are supported on positive arguments. In variables \(u=\sqrt{y(r)},v=\sqrt{y(r')}\) their integrands are bounded by \(C u v/(1+|m|)\) or \(C u/(1+|m|)\), including Jacobians. For \(m=0\) subtract the constant turning value first. On dyadic pieces \(u\sim U,v\sim V\), after expanding the sines and cosines the amplitude has these same bounds for scaled derivatives. If the larger scale, say \(U\), exceeds a large constant times \(h\), the full oscillatory phase has scaled \(u\)-derivative at least \(c|\sigma|U^2\), with higher scaled derivatives bounded by a multiple of this, since the angles are smooth in \(u,v\). Repeated integration gives arbitrary powers of its reciprocal. Summation gives (3), using absolute values below the threshold.

Elsewhere one may integrate in \(\omega\) at fixed \(L\) away from turns, or at fixed smaller radicand near a turn using \(y_L\ne0\). Near the same turn the larger radicand is the smaller plus \(|r-r'|\) times a smooth strictly positive function, by common simplicity and monotonicity. Its square root has bounded derivatives in this tangential direction of every fixed order, and the inverse square root retains its integrable bound. Thus one integrates the full phase with derivative separated from zero on scale \(|\sigma|\). Constant turning pieces are treated with only the other turn. These arguments use a finite smooth partition, and yield the bounds uniformly in \(r,r'\), hence in operator norm.

For \(l=0\) only the \(w\) input occurs and \(m=0\) is absent. For bounded lag use (5) of HALO summed in \(m\). At lag \(D=|t-s|\) large use (3) through \(|m|\le D^3\), and HALO (5) above. This gives an integrable lag bound \(C(1+D)^{-2}\), also valid forward. For \(l\ne0\) use dyadic \(s\sim S\gg1\). Outside \(s-t\le S^{.4}\) the weight gives stretched exponential smallness against the crude polynomial phase bound. Inside, for \(|m|\le S^{.54}\), \(|\sigma|\gtrsim S\), so (3) summed and multiplied by \(S^{.4}\) and the possible leading \(S\) gives a bounded Schur norm (use \(h\lesssim S^{-.46}\)). For the larger modes use the triangular Plancherel bound on the entire dyadic block, costing at most
\(C\epsilon(S S^{-1.08}+S^{-.81})\log(2+S)\).
The backward weight costs at most one by the exponential Fourier multiplier argument of HALO with reversed order. To avoid cutting the near diagonal for this last estimate, first discard the far region for the **low** modes only, by the same exponential and a polynomial bound on their finite sum. Near blocks have bounded overlap and high-mode bounds sum. Bounded times need only the phase estimate. This proves (2).

## The actual background and its inverse linear evolution

Solve backwards from \(f_T^0\) at any terminal time \(T\), writing the halo \(f=f^0+e\) and \(D=\mathcal P(f-\epsilon H_0)\). Then
\[
 D=\mathcal P(f^0-\epsilon H_0)+K^-D+
          \int_t^T\mathcal P S(t-s)\partial_w(D e)(s)\,ds .
\]
Bootstrap \(\|e(s)\|_\infty\le\epsilon^{3/2}(1+s)^{-10}\) with the fixed support margins. By HALO (8), valid in both directions, the last term costs \(C\epsilon^{3/2}\) on the weighted space by Schur. Hence \(\|W_{.8}D\|_2\le C\epsilon\). The radial derivative is bounded by \(C\epsilon\) from the mass formula. Interpolation on the interval and integration along the exact flow, where the source for \(e\) is \(-D\partial_w f^0\), give
\[
 \|e(t)\|_\infty\le C\epsilon^2 e^{-c(1+t)^{.8}} .
\]
Indeed the integral of \((1+s)\|D(s)\|_\infty\) on \(s\ge t\) is at most \(C\epsilon e^{-c(1+t)^{.8}}\) by one-dimensional interpolation and Hölder. Static energy variation preserves the margins. This closes continuation uniformly.

All fixed derivatives of \(e,D\) satisfy stretched exponential bounds with exponent \(.8\), constants allowed to depend on order, and prefactors \(C_i\epsilon^2,C_i\epsilon\) respectively. For detail, the mass formula gives the next radial derivative of \(D\) from the preceding phase derivatives of \(e\) and the free force. In static interaction variables the flow vector field is the pullback of \((0,D,0)\) by the static flow. Its derivatives to this next order cost polynomial time factors times these decaying bounds. The integrated variational equations give bounded derivatives of the flow between any two such times, differing from identity by a stretched exponential tail times \(C_i\epsilon\) starting at the earlier time. Compose the fixed free profile in these variables and return to physical variables, at polynomial cost. This inductive argument uses the full enlarged regular patch. Compactness on finite intervals now gives a smooth nonnegative halo on the half-line with these bounds, by taking a subsequence \(T\to\infty\). It is nonstationary since its static pullback tends to a nonconstant angular profile and its field tends to the static field. It has nonconstant field as well for small \(\epsilon\) since at time zero the first sine projection of \(H_1\) in HALO has fixed sign and the error is \(O(\epsilon^2)\).

Let \(V(t,s)\) be its linearized phase propagator, for perturbations supported on slightly enlarged regular orbits. With nested margins all needed backward images remain within the original open patch at time zero, by the energy variation bound. For each fixed integer \(b\ge1\),
\[
 \|V(0,s)z\|_{C^b}\le C_b(1+s)^{C_b} W_{.7}(s)\|z\|_{C^b}.      \tag{4}
\]
Here is a verification. Write \(v=V(\cdot,s)z,\ B=\mathcal P v\). In the backward static representation of \(B\) one gets the terminal free term, \(K^- B\), and terms from \(B\partial_w e\) and \(D\partial_w v\). The true-flow estimate is
\[
 \|v(u)\|_2\le\|z\|_2+C\epsilon\int_u^s(1+\tau)\|B(\tau)\|_2d\tau .
\]
After weighting, the integral is bounded by \(C(1+u)^C\|W_{.7}B\|_2\), since the weighted ratio has polynomially bounded moments based at \(u\) (split at \(2u+2\)). Thus HALO (8) and the decaying \(D,e\) estimates bound the extra terms in weighted space-time by \(C W_{.7}(s)(1+s)^C\|z\|_2+C\epsilon^2\|W_{.7}B\|_2\). Absorption gives the same polynomial times terminal weight bound on \(\sup_u\|v(u)\|_2\). The enclosed mass formula bounds \(B\) in sup by this phase norm. Integrating the true-flow equation gives the sup bound on \(v\) and then each derivative inductively since \(B\) gains one radial derivative and the exact flow derivatives are polynomial as above. This proves (4). Finite-interval linearization used here follows also by subtracting the two transport equations along perturbed characteristics, applying the mass formula and Gronwall first to the difference in \(C^1\), then to the difference quotient minus the linearized solution in sup. For fixed smooth data the support margins persist for sufficiently small variations on each finite interval.

## The stationary response on the open gaps

Use Fourier convention \(B(t)=\int e^{-i\nu t}\widetilde B(\nu)d\nu\). Define
\[
 K_0 B(t)=-\epsilon\int_{-\infty}^t
       \mathcal P S(t-s)[B(s,r) w H_{0,E}]\,ds .
\]
It is a causal convolution with \(L^1\) operator norm \(O(\epsilon)\) on radial \(L^2\) by the \(l=0\) proof above. Its multiplier on any of the compact gaps \(\pm jJ_0\) is also given by solving the periodic angular equation
\[
 (\omega\partial_\theta-i\nu) Z=-\epsilon B(r)w H_{0,E}
\]
on that action support and projecting \(Z\). Indeed insert Abel damping in the convolution, then remove it. Along each orbit the inverse is integration over the preceding revolution with factor
\[
 \frac{e^{i\nu u/\omega}}{\omega(1-e^{2\pi i\nu/\omega})},
 \qquad 0<u<2\pi ,
\]
where \(u\) is the angular lag. The gap keeps the denominator uniformly separated from zero. We denote the multiplier by \(M(\nu)\).

We need that \((1-M(\nu))^{-1}\) preserves jointly Gevrey \(g\) radial and frequency amplitudes supported in those gaps. We give the kernel details to ensure there is no loss of Gevrey order on inversion. Before radial integration in the force formula, the density kernel mapping \(B(r')\) to the output at \(r\) has the form
\[
 \epsilon\int_{y,y'>0}\frac{dE\,dL}{\sqrt y}
            \sum_{\pm,\pm} C_{\pm,\pm}(r,r',E,L,\nu).
\]
Here \(y=y(r),y'=y(r')\). The output velocity measure gives \(1/\sqrt y\); the input \(w\) cancels the time-of-flight singularity since \(w\,d\theta=\omega\,dr'\) on either leg. The coefficients consist of the smooth weights, the preceding angular inverse factor and signed leg factors. The branch of the lag between points on the same leg is determined by the sign of \(r-r'\); on different legs it is fixed. All angle factors are Gevrey in regular coordinates and in square-root coordinates at simple turns (use the transverse flow at \(w=0\)).

At fixed \(z=r'-r\ne0\) this kernel has uniform \(r,\nu\) derivative bounds
\[
              \epsilon C^{i+1}(i!)^g                                      \tag{5}
\]
of every total order \(i\). Indeed use Gevrey cutoffs near the simple turns. Away from turns use fixed actions. At just one turn use its radicand and \(L\), fixing the radicand in differentiation. Near opposite turns use both radicands as coordinates as in (3). Near the same turn fix the smaller radicand and \(L\); the larger equals the smaller plus \(|z|c\) with \(c\) uniformly positive Gevrey in the differentiated variables, by the integral divided difference. Factoring out the square root of the smaller plus \(|z|\) shows uniform Gevrey bounds for the remaining positive square-root factor and its inverse. The output singularity retains at most an integrable inverse square root of the smaller variable. The sign of \(z\) fixes the smaller member on each such chart. Fixed compact integration ranges are available by extension of the cutoffs. This proves (5) on both sides with no differentiation across \(z=0\).

Consequently in the norm \(\sup_i\|D^i B\|_\infty/(A^i(i!)^g)\), with \(A\) sufficiently large, \(M\) has norm \(O(\epsilon)\) uniformly in larger \(A\). Use \(r'=r+z\), differentiate the product, and sum the geometric series from (5) with \(C/A<1/2\); the binomial factorial ratio is at most one. The kernel is supported strictly inside the enlarged radial interval in both variables, so one can use a fixed Gevrey cutoff on the input before extending by zero. The radial primitive and smooth radial multipliers preserve the estimate, including derivatives in \(\nu\) alone. A finite union of compact gap neighborhoods suffices. Invert by the geometric series. In particular the inverse differs from identity by \(O(\epsilon)\) also in ordinary uniform norm. This is the reason for using a mean with a plateau.

## Packets with errors small enough for backward transport

Here all constants can depend on the now fixed small \(\epsilon>0\). Let \(S_0\to\infty\) be the packet time, \(u_j=dS_0/j\), \(T=(d+1)S_0\). Choose a nonnegative Gevrey bump \(q(\omega,L)\) supported where \(H_1>0\), positive on a smaller open patch. Put
\[
 q^0_s=q(\omega,L)\left(e^{id(\theta-\omega(s-S_0))}+
                                 e^{-id(\theta-\omega(s-S_0))}\right).
\]
There is a finite sum \(X\) of radial packets centered at the \(u_j\), with coefficients polynomial in \(S_0\), satisfying
\[
 \left\| X-\mathcal P q^0_t+
 \int_0^t\mathcal P S(t-s)[X(s)\partial_w f^0_s]\,ds
 \right\|_{L^\infty([0,T]\times I)}
                   \le C e^{-c S_0^{.9}}.                              \tag{6}
\]
Every packet has a joint Gevrey Fourier amplitude supported in \(\pm jJ_0\) in its centered variable. The degree at \(u_j\) is at most \(d-j\), and at \(u_1\) the coefficient of \(S_0^{d-1}\) is nonzero as a time profile.

Here is the construction. Begin with \(\mathcal P q^0\), whose centered amplitude has the asserted regularity by the fixed \(r,w,\omega\) projection. At each descending \(j\), apply the inverse stationary multiplier to the entire incoming packet. Include the result in \(X\). The stationary convolution from time zero differs from the full one by an exponentially small error on \([0,T]\), since the omitted input is a Gevrey Fourier tail (the crude phase bound suffices). Transfer the remaining response with sign minus to the next center as follows.

For \(l=\pm1\), each term of \(\partial_w f_s^0\) is an action-angle Gevrey factor times \(e^{-il\omega s}s^b,\ b=0,1\). Multiplication by \(s\) acts on the centered packet by \(u_j\) and a frequency derivative, preserving Gevrey order. For a positive band packet with centered Fourier amplitude \(B(\nu,r)\), the retarded angular integral after insertion of the Fourier representation uses
\[
              \omega\partial_\theta-i(\nu+l\omega).
\]
Omitting the initial tail again costs \(C e^{-cS_0^{.9}}\). Separate the single angular coefficient \(m=j+l\). On the complement the periodic inverse is uniformly Gevrey on the support, in the following precise sense. Use the angular lag formula above with \(\nu+l\omega\) in place of \(\nu\), and subtract the kernel
\[
          \frac{e^{imu}}{2\pi i(m\omega-\nu-l\omega)} .
\]
The pole cancels, the other poles stay separated, and the difference extends analytically for \(u\in[0,2\pi]\) on this compact parameter set. Integrate in the lag against the smooth angle amplitude with \(B(\nu,R(\theta-u))\). The resulting Gevrey factor is multiplied by \(e^{-i\nu(t-u_j)-il\omega t}\). This calculation follows by Abel regularization as for the stationary response, subtracting the same Fourier coefficient before taking the limit. After velocity projection in \(r,w,\omega\), integration in \(\nu,\omega\) gives \(C e^{-c S_0^{.9}}\) since \(\max(|t-u_j|,t)\ge u_j/2\). The conjugate handles the negative band.

For the separated coefficient use the original time integral. After projection its kernel before the \(s\)-integration, for a centered packet amplitude \(B\) including the polynomial factors, has phase
\[
       -m\omega t+j\omega s-\nu(s-u_j).
\]
The amplitude is jointly Gevrey: integrate in initial angle at fixed actions, then project at fixed \(r,w,\omega\). Thus its bound after integration in \(\omega,\nu\) is
\(C e^{-c(|mt-js|^{.9}+|s-u_j|^{.9})}\), allowing polynomial prefactors. For \(m=j+1\) the causal half \(s\le t\) is negligible, since near \(s=u_j\) one has \(mt-js\ge s\). For \(m=0\) it is negligible on the whole line. For \(m=j-1>0\) the omitted half \(s>t\) is negligible by the same argument with reversed sign. Integrate this last term over the entire line, evaluating at \(\nu=j\omega\) by Fourier inversion. It gives a Gevrey packet with phase \(-m\omega(t-u_{j-1})\). This proves (6) and the degree bounds by finite descent. All sup errors here admit the same stretched exponential estimate with changed constants in any fixed radial derivative order, either directly or by interpolation with polynomial higher bounds from the static phase formula.

At top degree each descent takes just the \(s\)-term and \(l=-1\). Apart from nonzero scalar constants of fixed sign, the positive-frequency transfer pairs the incoming radial field at \(j\omega\) with \(\sin(j\vartheta)\) on each orbit and outputs \(\sin((j-1)\vartheta)/r^2\) integrated against positive weights times \(H_1\). This follows by the two-leg formulas for \(P_m,Q_j\) in HALO and the factor \(i\omega_E\) of fixed imaginary sign. Initially the corresponding radial factor is \(\sin(d\vartheta)/r^2\) integrated against \(q\) and positive weights. At \(\epsilon=0\) after stripping the explicit \(\epsilon^{d-1}\), the stationary inverses are identity. At equal actions each overlap is the positive integral of \(\sin^2(j\vartheta)/r^2\). Continuity preserves strict positivity for all pairs on a sufficiently small fixed patch for this finite list of \(j\)'s. The last sine is positive inside the turns. At a frequency through the open bump the resulting amplitude is nonzero. Uniform convergence of the inverses to identity and chart convergence give nonvanishing for sufficiently small fixed \(\epsilon\). Thus on a fixed translated bounded time interval about \(u_1\) there is some reading with
\[
                        \|X(t)\|_{L^2(I)}\ge c_\epsilon S_0^{d-1}.       \tag{7}
\]

## From the packet to the derivative at a single launch

Let \(q_s^*\) be passive transport in the actual background with value \(q^0_{S_0}\) at \(S_0\). Define
\[
 Y(t)=-\int_0^t S(t-s)[X(s)\partial_w f_s^0]\,ds,\qquad
 z_t=q_t^*+Y(t).
\]
All terms have polynomial bounds in \(S_0\) in each fixed smooth norm up to \(T\). Moreover \(\|z_0\|_{C^k}\le C S_0^k\), since the flow from zero to \(S_0\) is a bounded smooth interaction map followed by static shear. We claim
\[
 \int_0^T (1+s)^A W_{.7}(s)
       \|\mathcal P(q_s^*-q_s^0)\|_{C^k(I)}\,ds=O_N(S_0^{-N})             \tag{8}
\]
for all fixed \(A,N,k\). Write the true flow from zero as \(\Phi_s A_s\), with static \(\Phi_s\). The interaction estimates above give
\(\|A_{S_0}A_s^{-1}-\mathrm{Id}\|_{C^i}\le C_i\epsilon e^{-c_i(1+\min(s,S_0))^{.8}}\).
Hence \(q_s^*=q_{S_0}^0\circ\Phi_{S_0}A_{S_0}A_s^{-1}\Phi_{-s}\) differs from \(q_s^0\) by this stretched exponential times a polynomial in \(S_0\). This proves the needed bound on \(S_0^{1/2}\le s\le T\). On earlier times, at fixed \(r,w\), the large phase divided by \(\pm d S_0\) is the static frequency composed with \(A_{S_0}A_s^{-1}\Phi_{-s}\). Its \(L\)-derivative is separated from zero since its difference from the unmodified derivative is at most \(C\epsilon(1+s)^C e^{-c(1+s)^{.8}}\). Every higher derivative is uniformly bounded by the same reasoning, with order-dependent constants. Amplitude derivatives grow at most as fixed powers of \(1+s\) for each fixed order. To avoid paying the weight on that entire half interval, split further at \(s=(\log S_0)^{4/3}\). Below this cutoff \(W_{.7}=S_0^{o(1)}\), and arbitrarily many integrations in \(L\) gain arbitrary powers of \(S_0\) against fixed log losses, including after \(k\) radial derivatives. Above the cutoff the preceding stretched exponential difference estimate pays every polynomial loss since \((4/3)\cdot .8>1\). This proves (8).

Let \(\mathcal T_f\) denote true phase streaming including \(\partial_t\). The defect in the linearized equation is precisely
\[
 R_s=\mathcal T_f z_s+(\mathcal P z_s)\partial_w f_s
     =(\mathcal P z_s-X)\partial_w f_s
         +X\partial_w e_s+D\partial_w Y(s).
\]
By (6),(8) the first term has weighted integral as in (8) smaller than every inverse power. The last two have that property too: before \(S_0/2\), \(X,Y\) are stretched exponentially small with exponent \(.9\) by their packet formulas and polynomial static estimates, and later \(e,D\) have exponent \(.8\). Therefore (4) implies
\[
              \int_0^T\|V(0,s)R_s\|_{C^k}\,ds=O_N(S_0^{-N}).
\]
All these phase functions at zero are supported inside one fixed compact subpatch: the free and true supports start with strict margins, all static trajectories preserve their actions, true trajectories incur only \(O(\epsilon)\) changes in static energy, and linearized sources along the true flow add only the support of the background. The primary sees no perturbing force by shell symmetry.

If (1) held it would bound the linearized force on **signed** smooth inputs there as well, by adding and subtracting their sup norm times a fixed nonnegative cutoff equal to one on the subpatch. On each finite interval variation of constants gives
\[
 z_t=V(t,0)\left(z_0+\int_0^t V(0,s)R_s\,ds\right).
\]
Thus \(\|\mathcal P z_t\|_{L^2(I)}\le C(1+t)^p(S_0^k+1)\), since on this annulus physical force \(L^2\) dominates radial \(L^2(I)\). But at the times of (7), (6) and the late part of the proof of (8) give \(\mathcal P z_t=X(t)+o(1)\). This contradicts \(d-1>p+k\).

The argument uses the putative forward bound only after pulling the defect to time zero. A direct Gronwall comparison from the launch would amplify the merely superpolynomial early passive errors and would not prove the result. The differentiated perturbations here can be taken arbitrarily small for each finite reading, with no common lower bound on their size. No assertion of a macroscopic echo for a single fixed solution follows.
