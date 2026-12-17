# Resonant harmonics of a changing force in one compact core

This is a separate extension of the one-turn argument in RESONANCE.md. The estimate uses only initial phase \(C^1\) convergence, not temporal spectral decay. It normalizes by the changing force itself, independently of the size of the stationary perturbation.

## Statement

Use the same star, common box, spherical force and periodic simultaneous rotation average as in RESONANCE.md. Consider a sequence with initial phase distance tending to zero. Let \(P\) denote the phase-average period, \(a\) the core radius outside which the force is stationary, and \(D(t,r)\) the radial force minus its time mean. Write
\[
 d(s,R)=\frac{D(Ps,aR)}{\|D(P\cdot,a\cdot)\|_{L^2(ds\,R^2dR)}},\quad (s,R)\in(\mathbb R/\mathbb Z)\times(0,1)
\]
when the denominator is nonzero. This denominator is exactly the physical rms changing-force norm divided by \(\sqrt{4\pi a^3}\). Suppose \(a\to0\), and \(P\to P_*>0\) finite. For each fixed positive integer \(n\) such that
\[
                    mP_*/n\in\operatorname{range} T_* \tag{1}
\]
for some positive integer \(m\) at an interior occupied central speed, the \(n\)-th temporal Fourier coefficient of \(d\) tends weakly to zero in \(L^2(R^2dR)\). Thus any weak limit has only finitely many possible temporal harmonics. If some multiple of \(P_*\) is inside the stellar radial period band, the whole normalized changing field tends weakly to zero.

There is a second regime. If \(P\to0\) and \(a/P\) is bounded, the whole normalized changing field likewise tends weakly to zero. The force may have arbitrarily fine radial and temporal structure in either statement. In the regimes of full weak disappearance, a strongly precompact family of normalized changing profiles cannot exist since every profile has norm one.

## Construction of the closed turns

For the first regime take \(k=n\), \(L=mP\), \(T=L/k\). For the second take \(k=1\), choose \(m\) so \(T=L=mP\) converges to a fixed interior stellar radial period. In both cases \(T\to T_*(q)\) for a fixed occupied central speed \(q>0\).

We need one extra flow derivative compared with the one-turn argument. The phase sup and gradient convergence on all fixed intervals from RESONANCE.md imply small density and spatial density gradient errors. Consequently the spherical force converges in spatial \(C^2\). Indeed for \(F=-xH(r)\), the enclosed mass representation bounds \(H'\) by the density gradient, and \(rH''=4\pi\rho'-4H'\) for \(r>0\), with the corresponding continuous Cartesian derivatives at zero. Also \(F_t\to0\) uniformly by the radial current identity. Thus on bounded intervals the Cartesian flow converges in \(C^2\) in both endpoint times and initial coordinates. For spatial derivatives use the two variational equations. Endpoint time derivatives follow by differentiating the flow identities \(\partial_{t_2}\Phi=X(t_2,\Phi)\), \(\partial_{t_1}\Phi=-D\Phi\,X(t_1,z)\), where \(X\) is the phase vector field. No second phase derivatives are used. Periodicity keeps these estimates uniform in the launch time.

Launch at \((be_1,p e_2)\) at time \(t\), \(0<b\le 3a\), choosing \(p\) by setting \(X_{\rm pos}\cdot V=0\) at elapsed time \(L\). For the limiting stellar diameter the speed derivative of this endpoint condition is \(-q^2 kT_*'(q)\ne0\). The implicit function argument of RESONANCE.md gives a \(C^2\) root and the same strict monotonicity at fixed angular momentum gives identical endpoint radius and speed. There are exactly \(k\) pericentre passages counted cyclically. Near each reference center passage the derivative of position dotted with velocity is strictly positive, while away from those neighborhoods the trajectory stays outside the shrinking core. For \(i=0,\dots,k-1\) denote the turn times, speeds and radii by \(t_i,p_i,b_i\). They satisfy
\[
 t_i=t+iT+o(1),\quad p_i=q+o(1),\quad b_i=b\,p/p_i .
\]
The time and speed assertions hold with their first two time derivatives of the errors, uniformly in \(b\), by flow convergence and the implicit equation at each turn. All derivatives of order at most two in \((t,b)\) are bounded. In the scaled variables \(B=b/a\), \(B_i=b_i/a\), the map
\[
 (t,B)\longmapsto(t_i,B_i)
\]
is \(C^2\)-close to \((t+iT,B)\), since each scaled spatial derivative of a speed or turn time gains a factor \(a\). Time here is physical. The maps commute with adding \(P\) to time by periodicity. On the lift they are identity plus translation plus a uniformly small Lipschitz perturbation, so they are injective with inverses close in \(C^2\) on compact interior substrips, by contraction. The angular momentum formula is essential for the scaled radius estimate.

## Testing radial work

Over the closed turns the change of kinetic energy is zero. The stationary mean force does zero net work. Thus the sum of the radial works of \(D\) on each outgoing leg minus its integral in increasing radius on the incoming leg vanishes, pairing the last incoming leg with the first turn by periodicity. For each test \(\phi\in C_c^\infty(0,1)\) multiply this equality by \(e^{-i\omega t}\phi(B)\), \(\omega=2\pi n/P\), integrate in \(dt\,dB/P\) over one period, and divide by \(a\) times the normalization denominator of \(d\).

Change variables separately for the paired legs at turn \(i\) to \((u,Z)=(t_i,B_i)\). For large indices the new weights are supported on a fixed compact subinterval of \((0,1)\) in \(Z\), and the work integrals now range from \(R=Z\) to \(R=1\). The weight including inverse Jacobian is
\[
 W_i(u,Z)=e^{-i\omega u}\big(\phi(Z)+e_i(u,Z)\big),\qquad
 \sup(|e_i|+|\partial_u e_i|)=o(1).
\]
In the first regime this uses bounded \(\omega\) and \(e^{i\omega iT}=1\) by the resonance choice. In the second there is only the original turn with exactly zero error.

At fixed \(u,Z,R\) the times sampled in the normalized force are \(u\pm\tau_\pm\). The radial speed formula in RESONANCE.md implies, with \(\ell=\sqrt{R^2-Z^2}\),
\[
 \tau_\pm=a\ell\,(q^{-1}+o(1)),\qquad
 |\partial_u\tau_\pm|=o(a\ell).
\]
Indeed the turn speed in these coordinates has time derivative \(o(1)\). In the integral formula for \(\tau\), differentiating \(S^2\) at fixed radii costs at most \(o(1)+Ca^2(1+\sup|\partial_u\tau|)\), which yields the estimate by absorption. Differentiability up to the turn with bounded derivative follows also by factoring elapsed time squared out of the squared-radius increment, using the bounded first derivatives of the radial acceleration of squared radius.

For fixed \(Z,R\) change the time variable once more to \(v=u\pm\tau_\pm\) in the corresponding term. These are increasing circle diffeomorphisms. Their inverse times are \(v\mp a\ell/q+o(a\ell)\) and inverse Jacobians \(1+o(a\ell)\). Hence the difference of the two transformed weights is
\[
 e^{-i\omega v}\,2i\phi(Z)\sin(\omega a\ell/q)+o(\omega a\ell).
\]
For the first regime the error in the two evaluations of \(e_i\) cancels to this order by its small time derivative. For the second regime there is no such error and \(\omega a\) stays bounded at fixed \(n\). Terms with zero crossing length follow by continuity. All estimates are uniform on the supported variables. In particular no translation estimate on the unknown normalized force has been made.

Divide the integrated work by \(2ik\omega a\) and take a subsequential weak limit \(h(R)\) of the Fourier coefficient in question, with \(\omega a\to\lambda\) finite. The errors vanish by Cauchy–Schwarz away from \(R=0\). For arbitrary \(\phi\) we obtain
\[
 \int_0^1\phi(Z)\int_Z^1 h(R)\,
 \frac{\sin((\lambda/q)\sqrt{R^2-Z^2})}{\lambda}\,dR\,dZ=0,
\]
with the continuous convention at zero.

On any interval in squared radius away from zero, substitution \(x=Z^2,y=R^2\) gives a right-sided convolution against \((y-x)^{1/2}B(y-x)\) with smooth \(B(0)=1/q\), acting on \(h(\sqrt y)/(2\sqrt y)\). Differentiate once, then convolve against \((y-x)^{-1/2}\). The resulting kernel is smooth with nonzero diagonal by the beta integral, as seen by scaling the intermediate interval to unit length. A second derivative gives a homogeneous Volterra equation of the second kind, whose only integrable solution is zero by backwards Gronwall. These operations are valid distributionally or by Fubini with integrable kernels. This proves weak disappearance of the indicated harmonics. The remaining conclusions follow by temporal Fourier density, the zero mean, and the fact that the grid \(mP_*/n\) meets the open period band for all sufficiently large \(n\).

## Boundary

Weak disappearance allows concentration and increasingly rapid oscillation. For long limiting periods, a finite set of low harmonics may not meet (1). The proof uses exact phase periodicity of the rotation average, a stationary exterior and bounded periods. No claim is made for all force-periodic solutions.
