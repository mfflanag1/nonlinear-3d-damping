# No bounded-period compact radial pulse for smooth perturbations of the stellar cutoff function

## Statement and scope

Fix a compact isotropic star \(f_*=c_*[b_*]_+^k\), \(b_*=e_0-U_*(x)-|v|^2/2\), \(1<k<7/2\). Fix a common compact phase support box containing the star in its interior, and \(P_{\max}<\infty\). There exist \(a_0,\delta>0\) with the following property.

Let a classical Vlasov–Poisson solution in this box have spherical force and let its simultaneous rotation average \(g\) have period \(0<P\le P_{\max}\). Suppose
\[
 g(0)=c_*[b]_+^k,\qquad \|b-b_*\|_{C^2}<\delta
\]
on a fixed slightly larger box whose boundary lies strictly in the stellar vacuum. If the force is stationary outside \(r\le a_0\), it is stationary everywhere.

This condition strengthens initial phase \(C^1\) closeness. The positive part is taken after perturbing the defining function. In particular the argument permits noninteger powers and does not require two bounded derivatives of the phase distribution at the cutoff. The period need not meet a particular resonance. Neither the force nor its changing part needs a lower amplitude bound. This is not a theorem about an arbitrary force period or arbitrary initially phase-\(C^1\)-close data.

## Strategy

Use the static potential of the time average as transport operator. At orbital resonances the Fourier coefficients of the source must vanish, so division by a detuning costs a first derivative in a parameter transverse to the resonance. The derivative falls on the force and on the transported law. Poisson controls the former by the changing density. The fast orbits only meet the source on a short angular arc. The slow ones have small velocity volume. To allow the entire stellar exponent range, apply the argument to a slightly higher power of the law and convert back only after integrating in velocity.

All constants below may depend on the star and the fixed bounds. We consider a core radius \(a\le a_0\). Time norms and averages use \(dt/P\) over a period, and angular norms have total mass one. Write \(D=F-\bar F\), \(h=\rho-\bar\rho\), \(\bar F=-\nabla U\) with the potential vanishing at infinity. Then
\[
 \|\nabla D\|_{t,x}=4\pi\|h\|_{t,x},\qquad
 \|D/r\|_{t,x}\le C\|h\|_{t,x},\qquad
 \|D\|_{t,x}\le Ca\|h\|_{t,x}. \tag{1}
\]
Here and below unmarked norms are \(L^2\). The first identity follows by the divergence and curl formulas, the second from the tangential derivatives of a radial vector field, and the last from support.

## The transported defining function

The average \(g\) solves the same transport equation and generates the same force. On \([0,P_{\max}]\) its phase \(C^1\) distance to the star goes to zero with \(\delta\). Indeed the sup difference obeys Gronwall along characteristics since the spherical enclosed mass formula controls force \(C^1\) error by the phase sup error on the common box. The variational equations then give \(C^1\) flow convergence, and the stellar gradient is uniformly continuous. Hence the density converges in \(C^1\), giving convergence of the force also in spatial \(C^2\). To see the last point write \(F=-xH(r)\), \(H(r)=4\pi\int_0^1 u^2\rho(ru)du\). The density gradient controls \(H'\) and \(rH''=4\pi\rho'-4H'\), with Cartesian continuity at zero. Thus the inverse flow converges in \(C^2\) by the second variational equation.

Extend \(b\) as a small \(C^2\) perturbation of \(b_*\) by cutting off their difference in the fixed vacuum collar. It may be taken rotation invariant by averaging after extension, since on the positive set it is uniquely determined and outside it is nonpositive. Transport it by the true characteristics to obtain \(b_t\) on one period. On fixed compact sets it is \(C^2\)-close to \(b_*\), by invariance of the latter under its own flow. Its positive part is periodic and \(g=c_*[b_t]_+^k\). All occupied energies of the mean field satisfy \(E=U+|v|^2/2\le e_0+o(1)\). Also \(\bar\rho\) is \(C^2\)-close to the stellar density near the center. Indeed at small \(r\) the cutoff in velocity occurs in a fixed shell of positive speeds with radial velocity-space derivative \(\partial_{|v|} b_t\) strictly negative there. In differentiating the density twice in \(x\), the worst factor is \(b_t^{k-2}\) on the positive side. Its integral in a shell \(0<b_t<d\) is \(O(d^{k-1})\) uniformly by the speed substitution, and away from this shell all derivatives converge. This argument via smoothing the positive power or distributional derivatives gives continuity as well.

Choose
\[
 \max(k,3/2)<\ell<k+1/2,\qquad H_1=[b_t]_+^\ell.
\]
This periodic transported law is a function of \(g\) and is invariant under simultaneous rotations. For \(r\le a_0\) we have uniformly
\[
 \int |\nabla_{x,v}^2 H_1|^2\,dv\le C,\qquad
 |\nabla_{x,v}H_1|\le C.
 \tag{2}
\]
The shell estimate now uses \(2\ell-4>-1\). In a fixed small central phase ball the Hessian is bounded pointwise and \(|\nabla H_1|\le C(|x|+|v|)\) because the gradient vanishes at the origin by rotational invariance.

There is also the conversion
\[
 \|h\|_{t,x}\le C\|\mathbf1_{r\le a}(H_1-\bar H_1)\|_{t,x,v}. \tag{3}
\]
Indeed \(h=0\) outside. For two times, use the inequality for nonnegative \(u,v\)
\[
 |u^k-v^k|\le |u^\ell-v^\ell|\max(u,v)^{k-\ell}
\]
with zero weight when both vanish. This follows by scaling the maximum to one. With \(u,v\) the two positive parts the squared weight integrates uniformly in velocity by \(2(k-\ell)>-1\), using the shell bound separately at the two times. Cauchy–Schwarz in velocity and the two-time variance identity prove (3).

## Static orbits and the divisor estimate

The equation is
\[
 (\partial_t+v\cdot\nabla_x+\bar F\cdot\nabla_v)H_1=S,
 \qquad S=-D\cdot\nabla_vH_1 . \tag{4}
\]
At fixed angular momentum length \(j>0\) the radial trajectory is periodic with angular coordinate \(\theta\) equal to elapsed orbital time from outer apocentre divided by the radial period \(T\), taken modulo one. Only rotation-invariant functions enter. In the regions described below we use orbital speed \(\Omega=1/T\) in turns per unit time. The measure is
\[
 dx\,dv=8\pi^2 j\,dj\,dr\,du
       =8\pi^2 T j\,dj\,dE\,d\theta,
 \qquad u=x\cdot v/r .
\]
Here the equality means integration of invariant functions and follows from radial energy and elapsed time having Jacobian one. For temporal and angular Fourier indices \((n,l)\), equation (4) gives
\[
 2\pi i(n/P+l\Omega)\widehat H_{1,nl}=\widehat S_{nl}. \tag{5}
\]
For \(n\ne0,l=0\) this costs at most \(P_{\max}/(2\pi)\), and (1)–(2) give \(\|S\|\le Ca\|h\|\).

Here is the scalar estimate used for \(l\ne0\). Suppose \(\Omega\) has derivative of fixed sign and modulus at least \(c>0\) on a finite parameter interval and a source coefficient \(f\) vanishes at both endpoints and wherever the divisor vanishes. Then
\[
 \left\|\frac{f}{n/P+l\Omega}\right\|_2\le\frac{2}{c|l|}\|f'\|_2. \tag{6}
\]
In fact the modulus of the divisor dominates \(c|l|\) times distance to the zero, or to the nearer endpoint in frequency if no zero exists. The one-sided Hardy inequality follows by integrating \(|f|^2/x^2\) by parts from the vanishing endpoint and using Cauchy–Schwarz. Apply it on both sides when needed. Interior vanishing is automatic in (5) because the left coefficient is continuous. All parameter cutoffs used below are static orbital invariants, hence multiply both sides of (5) without a commutator.

## Slow orbits including nearly circular motion

Write \(x_0=r^2\) in this paragraph only and put \(W(x_0)=x_0(U(\sqrt{x_0})-U(0))\). Near zero \(W''\) is uniformly positive and \(W'''\) uniformly negative with bounded modulus. Indeed write \(A(x_0)=dU(\sqrt{x_0})/dx_0=2\pi\int_0^1 u^2\bar\rho(u\sqrt{x_0})du\). Then \(W''=2A+x_0A'\), \(W'''=3A'+x_0A''\). The first derivative \(A'\) extends continuously to zero and \(x_0 A''\to0\) there by the radial \(C^2\) density bounds and \(\bar\rho'(0)=0\). Both are uniformly close to their stellar versions. The star has \(\rho_*''(0)<0\), from its positive central enthalpy and \(U_*''(0)>0\). No four-derivative bound on the distribution is involved.

Let the squared turns be \(x_-=s(1-d),x_+=s(1+d)\), \(0<d<1\). Set \(e=E-U(0)\), \(J=j^2/2\). The line \(e x_0-J\) is the secant of \(W\) through the two turns. Consequently \(e\asymp s\), \(J\asymp x_-x_+\), and the absolute Jacobian of \((e,J)\) against \((s,d)\) is comparable to \(s^2d\). Indeed against \((x_-,x_+)\) it is
\[
 (e-W'(x_-))(W'(x_+)-e)/(x_+-x_-),
\]
and the change from \((s,d)\) has determinant \(2s\). Factoring the radial-period radicand gives
\[
 T=\int_0^1\frac{dy}{\sqrt{2y(1-y)W[x_-,x_-+y(x_+-x_-),x_+]}} ,
\]
where brackets denote a second divided difference. This follows by integrating \(dx_0/\sqrt{2(e x_0-W(x_0)-J)}\) between turns. The divided difference is the integral of \(W''\) evaluated at convex combinations of the three arguments over the unit two-simplex, by two applications of the fundamental theorem of calculus. Differentiation in \(s\) averages \(W'''\) times the same combinations of \(1-d,1-d+2dy,1+d\), which are nonnegative with average bounded below. Hence \(T_s\) and \(T\) are bounded above and below by positive constants uniformly through both eccentricity limits.

At fixed \(d,\theta\) the Cartesian representatives have \(|\partial_s(X,V)|\le C/\sqrt s\). Start at the outer turn with radius \(\sqrt{x_+}\) and speed \(\sqrt{2J/x_+}\). The bound there follows from
\[
 J=x_-x_+\frac{U(\sqrt{x_+})-U(\sqrt{x_-})}{x_+-x_-}
\]
and bounded \(A,A'\) with \(A\) bounded below. Propagate for time \(\theta T\) by the variational equation. Throughout this chart \(|x|+|v|\le C\sqrt s\). Thus
\[
 |\partial_s S|+|S|/s\le C(|\nabla D|+|D|/r)
\]
by the central gradient and Hessian estimates, using \(r\le C\sqrt s\). Fix a small \(\epsilon>0\) and multiply (5) by \(s\chi(s/\epsilon)\) with \(\chi=1\) up to one and zero past two, smoothly. Apply (6) in \(s\) at fixed \(d\), then sum by Parseval and integrate in \(d\) with weight \(d\). The factor \(s\) supplies the required Jacobian in squared norm, kills the endpoint at zero and costs only \(|S|/s\) upon differentiation in this norm. We obtain
\[
 \|\mathbf1_{s\le\epsilon}(H_1-\bar H_1)\|_2
 \le C(\epsilon^{3/4}+a)\|h\|_2 . \tag{7}
\]
Indeed in the differentiated source estimate the allowed velocities satisfy \(|v|\le C\sqrt\epsilon\), giving volume at most \(C\epsilon^{3/2}\) at each position. The constants here are uniform for all sufficiently small \(\epsilon\). The \(l=0\) part was estimated separately. Null sets of exactly radial and circular trajectories do not affect the estimates.

## Fast orbits including the cutoff

With \(\epsilon\) now fixed the remaining occupied orbits reaching \(r\le a\) have \(e\ge c\epsilon\), \(E\le e_0+o(1)\) and \(j\le V_0 a\) for a fixed velocity bound. Indeed sufficiently small relative energy forces both turns into the preceding central chart with \(s\le\epsilon\), by the increasing potential and \(e\asymp s\). Take a smooth energy cutoff equal to one on this remaining band and supported on \(e\ge c\epsilon/2\), \(E<e_0+\eta<0\) for small fixed \(\eta\).

Throughout the larger band \(T_E\) is strictly positive, uniformly for sufficiently small \(a,\delta\) depending on \(\epsilon\). For the stellar diameter with outer radius \(R\), the period is
\[
 2\int_0^1 \left(2\int_z^1 u\,M_*(Ru)/(Ru)^3\,du\right)^{-1/2} dz.
\]
The mean density has strictly negative derivative at every positive radius, including beyond the surface, so differentiation gives a strictly positive derivative in \(R\) and hence energy. On the compact interval differentiation costs only \((1-z)^{-1/2}\). Start the nearby static Cartesian orbit at its outer apocentre \((R e_1,(j/R)e_2)\), where \(E=U(R)+j^2/(2R^2)\). The apocentre and return time depend continuously with one energy derivative by the implicit function theorem at the transverse outer zero of \(X\cdot V\) and Cartesian flow convergence. There is one inner zero, also transverse with opposite sign, by closeness to the diameter. Consequently \(T,|\Omega_E|\) have positive lower and finite upper bounds, and the Cartesian chart derivatives at fixed \(\theta,j\) with respect to energy are bounded, with constants depending on \(\epsilon\). This avoids estimates singular at the near-diameter inner turn.

Write \(S_c\) for the source multiplied by the energy cutoff. Differentiation in \(E\) gives
\[
 |\partial_E S_c|\le C_\epsilon\left(|\nabla D|+|D|(1+|\nabla_{x,v}^2 H_1|)\right).
\]
This holds weakly with square-integrable right side by (1)–(2), by the chart change of variables or smooth approximation of the positive power. At each \(E,j\) the differentiated source is supported on a set of angles of length at most \(C_\epsilon a\). Indeed the speed is bounded below in the core and the derivative of \(X\cdot V\) there is bounded below by a positive constant, while \(|X\cdot V|\le C a\). For each fixed orbital index \(l\), angular Cauchy–Schwarz and temporal Parseval therefore give
\[
 \sum_n|\partial_E\widehat S_{c,nl}|^2
 \le C_\epsilon a\int |\partial_E S_c|^2\,dt/P\,d\theta .
\]
Apply (6) for each \(l\ne0\), then integrate in \(j\) with weight \(j\) and sum. Since \(\sum_{l\ne0} l^{-2}<\infty\), this retains the small angular factor. Using (1)–(2) and the separate zero angular mode bound yields
\[
 \|\mathbf1_{\rm remaining}(H_1-\bar H_1)\|_2
 \le C_\epsilon \sqrt a\,\|h\|_2 . \tag{8}
\]
Here the remaining set can be taken to be the part of the indicated energy and momentum band in the core. The cutoff is applied to the static orbit parameters, not to time-dependent particle labels.

Combining (3), (7) and (8) gives \(\|h\|_2\le (C\epsilon^{3/4}+C_\epsilon\sqrt a)\|h\|_2\). Choose \(\epsilon\) small first, then \(a_0,\delta\) small enough for the estimates and absorption. This proves the assertion by (1) and continuity.

## Checks on the hypotheses

* The slow chart differentiates at fixed eccentricity parameter. At fixed angular momentum the derivative at a circular turn can instead be singular.
* The positive-power substitution needs both \(2\ell-4>-1\) and \(2(k-\ell)>-1\). Their compatible open interval closes at \(k=1\).
* For an exactly harmonic central mean the divided difference is constant. The derivative in (6) then vanishes, illustrating the role of the curvature hypothesis from the stronger initial topology.
* The source support in angle is used before summing the nonzero Fourier indices. A direct Parseval estimate without the divisor would lose this factor.

## Localization and a force-only consequence

The defining-function and phase-period hypotheses may both be localized to \(j<j_0\) for any fixed \(j_0>0\), provided one keeps global initial phase \(C^1\) closeness and assumes the force itself periodic with the same period. Constants may depend on \(j_0\). Angular momentum is preserved. At sufficiently small fixed radii every velocity in the support box, plus a fixed collar around the stellar velocity cutoff, lies in this region. Thus the density curvature and conversion estimates still hold. In (4)–(8) one uses only static orbits there. For the slow chart take \(2\epsilon\) small enough to ensure \(j<j_0\) on the whole cutoff. In the fast chart \(j\le V_0a\) already. Composition of the defining function with the flow is needed only on compact subsets of \(j<j_0\). The full force is controlled over the period by the global initial bound. Exterior stationarity ensures that no density variation outside the localized region is needed in (3).

There is also a force-only corollary for the original global defining-function condition. Suppose the initial rotation average has the form
\[
                   g(0)=\Phi(|v|^2/2+V(|x|))
\]
with \(\Phi\) strictly decreasing on the occupied range and zero above the cutoff, in addition to the smooth defining-function hypothesis. For example take \(\Phi(H)=c_*[e_0-H]_+^k\) and \(V\) close to \(U_*\) in \(C^2\). A period of the spherical force then gives a period of \(g\). Indeed the spatial densities agree at the endpoints by Poisson, and the kinetic energies agree by energy conservation for the averaged solution. Consequently the integrals against \(|v|^2/2+V(|x|)\) agree as well. The transported endpoint laws have identical superlevel volumes, and each positive superlevel initially is the lowest sublevel of this test energy of its volume. The energy levels have zero phase volume by integration in velocity. Thus each such initial set minimizes the test-energy integral uniquely up to null sets, by subtracting its boundary energy in the comparison. Layer integration gives equality for almost every threshold, whence identical laws by continuity and periodicity by uniqueness. The argument applies to one common strictly decreasing law, and does not infer phase return from general density return.
