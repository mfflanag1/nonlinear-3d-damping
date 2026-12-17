# Fast transiting particles cannot supply a compact density pulse

This argument is independent of the rational resonance condition. It uses monotonicity on compact energy bands of the star, a twist identity and the radial Poisson equation. There is no spectral, analyticity or relative amplitude assumption.

## Theorem

Fix a compact isotropic Lane–Emden star \(f_*=G(E_*)\), \(E_*=|v|^2/2+U_*(x)\), with occupied energies up to \(e_0\), and fix a common compact phase box and \(P_{\max}<\infty\). Let a classical solution have spherical force and simultaneous rotation average \(g\) of period \(0<P\le P_{\max}\). Denote the period average by a bar and write \(D=F-\bar F\), \(h=\rho-\bar\rho\). Assume \(D=0\) outside \(r\le a\). Use rms in time over a period in all space or phase \(L^2\) norms. For each compact energy interval \(K\Subset(U_*(0),e_0)\) there are constants \(C_K,a_K,\delta_K>0\) such that for \(0<a\le a_K\) and initial phase \(C^1\) error at most \(\delta_K\),
\[
 \|\mathbf1_{r\le a,\ E_*\in K}(g_t,g-\bar g)\|_{L^2_{t,x,v}}
 \le C_K a\,\|h\|_{L^2_{t,x}}. \tag{1}
\]
In particular
\[
 \left\|h-\mathbf1_{r\le a}\int_{E_*\notin K}(g-\bar g)\,dv\right\|_{L^2_{t,x}}
 \le C_K a\,\|h\|_{L^2_{t,x}}. \tag{2}
\]
Thus in a shrinking-core sequence approaching the star, essentially the entire changing density must be reproduced by particles outside every fixed compact interior energy band. This is a relative conclusion even for arbitrarily small signals. It permits both very slow particles and particles near or above the cutoff.

## Coordinates and regularity

Simultaneous rotation averaging preserves the transport equation with the same spherical force and density. The bounds in the section on finite times of RESONANCE.md apply with \(P_{\max}\) in place of \(\max I\). Briefly, comparison along characteristics bounds the phase sup error by Gronwall on bounded intervals, since in the common box the spherical force error in \(C^1\) is bounded by the phase sup error. Variational equations and uniform continuity of the stellar gradient give \(C^1\) convergence of \(g\) to the star on these intervals, hence uniformly by periodicity. The mean potential \(U\), normalized to vanish at infinity, is close to \(U_*\) in \(C^2\).

At fixed angular momentum length \(j>0\) use radial variables \((r,u=x\cdot v/r)\), with ordinary area preserved by the radial flow. Consider the static mean energy
\[
 E=|v|^2/2+U(r)=(u^2+j^2/r^2)/2+U(r).
\]
On a fixed slightly larger compact interior energy band, and for all sufficiently small \(j>0\), let \(T(E,j)\) be the static radial period. It and \(T_E\) are bounded above and below by positive constants uniformly. The stellar diameter period increases with strictly positive derivative by the explicit integral in RESONANCE.md. To continue this derivative, start at outer apocentre \((R e_1,(j/R)e_2)\), where \(E=U(R)+j^2/(2R^2)\), with \(R\) and its energy derivative bounded and \(R\) bounded below. The next outer turn is the transverse zero of \(X\cdot V\) near the stellar return, with strictly negative time derivative. Continuity and first derivatives follow from the Cartesian variational equations and the implicit function theorem, including the limit of a diameter. The inner passage is a transverse zero with positive derivative, and there are no other zeros by compactness away from these two. This avoids radial chart singularities at the center.

Define \(I_E=T(E,j)\) with any fixed additive convention, and \(\theta\in\mathbb R/\mathbb Z\) as elapsed static time from apocentre divided by \(T\). The radial area element is \(d\theta\,dI\), since the determinant in elapsed time and energy is \(u u_E+(U'-j^2/r^3)r_E=1\). Static angular speed is \(\Omega=1/T\), with \(\Omega_I=-T_E/T^3\) bounded strictly below zero in sign. The Cartesian representatives obtained by flowing the apocentre have uniformly bounded \(\theta,I\) derivatives by finite-time flow estimates. Only simultaneous-rotation invariant quantities are evaluated on these representatives.

Choose an integer multiple \(L\) of \(P\) with \(1\le L\le1+P_{\max}\). From any starting time \(t\), let the true flow over \(L\) act in the mean chart by
\[
 S:(\theta,I)\mapsto(\Theta,I+C).
\]
This map preserves area. It is uniformly \(C^1\)-close to \((\theta+L\Omega,I)\). To check the output angle without any uniform inverse of polar coordinates near a center crossing, choose the nearby static outer turn of the output point by flowing it in the mean field for a bounded signed time. Its hitting time is a smooth local function with uniformly bounded first derivative by the transverse outer-turn equation just used. Subtract this time divided by the output period modulo one. This gives the output angle and \(C^1\) convergence by the flow estimates on finitely many local branches. In particular
\[
 b=\Theta_I\le -c_K<0,\quad |b|\le C_K,\qquad d=1+C_I\to1 .
\]

## Integrated slope identity

Fix \(t,j\) and write \(f(\theta,I)=g(t,x,v)\) in the chart. On the chosen band \(f_I\) is negative and bounded away from zero by the stellar slope and chart bounds. Put \(s=-f_\theta/f_I\). Choose a smooth function \(\psi\) of the phase value equal to one on the values for \(E_*\in K\), supported in the values for a slightly wider interior band where the chart estimates hold. This is possible by uniform closeness and strict stellar monotonicity. In particular the entire selected set at this \(j\) is inside the chart and is invariant since \(f\circ S=f\). Write \(w=\psi(f)^2\) and \(s'=s\circ S\). Invariance of the level tangent gives
\[
 s'(\Theta_\theta+b s)=C_\theta+d s .
\]
Subtract \(s'-s\) after rearranging and integrate against \(w\,d\theta\,dI\). Its integral vanishes by area and weight invariance, leaving
\[
 \int w b s s'=\int w\,[C_\theta+C_I s-(\Theta_\theta-1)s'].
\]
By the determinant identity \(\Theta_\theta=(1+b C_\theta)/d\), hence \(|\Theta_\theta-1|\le C_K |\nabla C|\). Integration by parts in the periodic angle yields
\[
 \int w C_\theta=2\int \psi(f)\psi'(f) f_I s C.
\]
Also \(|s'-s|\le C_K(|\nabla C|+|s s'|)\) from the tangent equation and bounded slopes. Since \(\|s\|_\infty=o(1)\) and \(\|\psi(f)s'\|_2=\|\psi(f)s\|_2\), replacing \(s'\) by \(s\) on the left costs at most
\[
 C_K\|\psi(f)s\|_2\|\nabla C\|_2+o(1)\|\psi(f)s\|_2^2.
\]
Absorption by the signed twist proves
\[
 \|\psi(f)s\|_2\le C_K\|(C,\nabla C)\|_2 . \tag{3}
\]
The right side may be taken over the enlarged chart band. This argument differentiates the phase law only once.

## A transit estimate with two small factors

For a true characteristic with initial coordinates \((\theta,I)\), let \(Y=E(t+L)-E(t)\) be the change in mean energy. Then
\[
 Y=\int_0^L V(\tau)\cdot D(t+\tau,X(\tau))\,d\tau .
\]
Uniform Cartesian variational bounds, the chart representatives and bounded \(T,T_E\) in \(C=I(E+Y,j)-I(E,j)\) give
\[
 |C|+|\nabla C|\le C_K \int_0^L (|D|+|\nabla_xD|)(t+\tau,X(\tau))\,d\tau .
\]
Every trajectory in the chart spends at most \(C_K a\) time inside \(r\le a\) over this interval. Indeed in a fixed small central ball speed stays uniformly positive, by energy closeness over bounded time. There the derivative of \(X\cdot V\) is strictly positive, and its absolute value in the small core is at most \(C_K a\). Between two distinct visits the particle must leave the fixed central ball, which takes a fixed positive time by bounded speed. Cauchy–Schwarz therefore gives an \(O(a)\) factor for the squared bound. Integrate in starting time, area and \(8\pi^2 j\,dj\) for \(0<j\le V_0a\), where \(V_0\) bounds all occupied velocities. The measure is the Cartesian phase volume on rotation-invariant functions. Volume preservation, bounded velocities on the chart over the interval and time periodicity yield
\[
 \int \|(C,\nabla C)\|_{L^2_{\theta,I}}^2\,8\pi^2 j\,dj\,dt/P
 \le C_K a\|(D,\nabla_xD)\|_{L^2_{t,x}}^2
 \le C_K a\,\|h\|_{L^2_{t,x}}^2 .
\]
Here \(\|\nabla D\|_2=4\pi\|h\|_2\) by the curl-free Poisson identity and \(\|D\|_2\le Ca\|\nabla D\|_2\) by compact support.

For the second factor one must not simply restrict an arbitrary angle function to a short arc. Instead propagate the static transport derivative
\[
 B=\mathcal L_0g=\Omega f_\theta,\qquad
 \mathcal L_0=v\cdot\nabla_x+\bar F\cdot\nabla_v .
\]
The full-band bound furnished by (3) is \(\|B\|_2\le C_K\sqrt a\|h\|_2\) on the selected band at \(j\le V_0a\). Along true characteristics the derivative of \(B\) is
\[
 [D\cdot\nabla_v,\mathcal L_0]g
 =D\cdot\nabla_x g-(v\cdot\nabla_x D)\cdot\nabla_v g .
\]
This holds for \(C^1\) laws directly by the inverse-transpose variational equation for the transported gradient. In particular no time derivative of \(D\) appears.

For an endpoint in the target core and energy band, the previous unit interval stays in a slightly wider fixed band, for which we apply all preceding estimates. Bound the squared endpoint value by twice the squared earlier value plus twice the squared integrated source, then average over backward lags in \([0,1]\). On integrating endpoints over the core and time, the earlier-value term gains \(C_K a\) by volume preservation and the transit-time estimate for the forward image of each earlier point. For the source term Cauchy–Schwarz on the trajectory gains \(C_K a\) since it vanishes outside the core. Exchanging the lag of the source with endpoint integration and changing to the earlier point gives a further factor \(C_K a\) for its time spent with forward image in the core. Explicitly, with \(Q\) the endpoint set, \(Z_{s,t}\) the flow from time \(t\) to \(s\), and \(W\) the absolute commutator, this term is bounded by
\[
 C_K a\int_{\text{wider band}} W(t,z)^2
 \left(\int_0^1\mathbf1_Q(Z_{t+u,t}z)\,du\right) dz\,dt/P
 \le C_K a^2\|h\|_2^2 .
\]
All time integrals outside the lag integrals are over one period. Hence \(\|\mathbf1_Q B\|_2\le C_K a\|h\|_2\). Since \(g_t=-B-D\cdot\nabla_vg\) and \(\|D\|_2\le Ca\|h\|_2\), the same estimate holds for \(g_t\). Integration in time with bounded period proves (1), and Cauchy–Schwarz in velocity proves (2).

## What this leaves

No fast passing band can carry a fixed fraction of the density variation as the core shrinks. This is a restriction on the rotation average, sufficient for the density. The argument does not give a uniform estimate at vanishing central speeds or in the high-energy region where the stellar gradient vanishes. A signal generated by one of those populations could still be arbitrarily small compared with the phase distance. There is no proof of general rigidity or of recurrence here.
