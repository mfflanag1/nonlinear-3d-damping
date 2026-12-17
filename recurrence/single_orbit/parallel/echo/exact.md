# Exact force visits on a common energy and Hamiltonian relabeling class

The following result differs from approximation over long windows in [finite.md](finite.md). It gives **exact prescribed shapes at launch**, arbitrary phase $C^1$ smallness near the star, and an immediate dynamical change of force shape. The waiting times for the changing force are short. Nothing here guarantees confinement over the full future.

## Statement

Take three markers as in [symplectic.md](symplectic.md), axes initially spanning a plane, with the first two linearly independent. Write $f_0$ for this equilibrium. Let $f_\theta^{\rm eq}$ denote its companion equilibrium turning the third axis out of the plane by a rotation $\theta$ around a fixed unit vector in the plane perpendicular to that axis. Other markers do not change. Then for all small $\theta$ there are initial data $g_\theta$ with the following simultaneous properties.

* $g_0=f_0$ and $g_\theta\to f_0$ in phase $C^1$. Every $g_\theta$ is obtained from $f_0$ by a Hamiltonian relabeling and has its total energy, mass, all phase histogram constraints, vanishing center, momentum and spin, connected positivity, and evenness in velocity. The relabeling can be chosen compactly supported on phase space.
* $\rho_{g_\theta}=\rho_{f_\theta^{\rm eq}}$ **pointwise**. The third torus is seen at exactly its prescribed tilt, with all other shape features unchanged. Distinct absolute inclinations from the original plane distinguish shapes up to rigid motions. In particular none of these small nonzero tilts is congruent to the original.
* For $\theta\ne0$, classical Vlasov–Poisson from $g_\theta$ changes force shape immediately, despite zero current at launch. Its spatial $L^2$ distance from the launch force modulo translations and rotations is at least $c_\theta t^2$ for sufficiently small $|t|$. The occupied support stays in a common compact box over a short fixed interval.

First choose the equilibrium sufficiently close to the desired Lane–Emden star and normalized to its mass, then the tilt sufficiently small. There is no lower bound on the allowed tilt independent of the marker. The proof works before the final common mass scaling, which conjugates Hamiltonian maps into Hamiltonian maps and rescales the two matching energies equally.

## Exact rotation with radial shear

Select a radial collar containing the third torus but disjoint from the other two, in the exterior reserve. Choose a smooth cutoff $\chi$ equal to one across the third torus, zero outside the collar, with both transitions in strictly spherical regions of positive reserve density. For the unit rotation vector $\omega$ let $L_\omega=\omega\cdot(x\times v)$. Use the Hamiltonian $\chi(r)L_\omega$ for time $\theta$. With $n=x/r$ the map is
\[
 (x,v)\longmapsto
 \left(Qx,Q[v-\theta\chi'(r)L_\omega n]\right),
 \qquad Q=\exp(\theta\chi(r)[\omega]_\times).
\]
Indeed $r$ and $L_\omega$ are conserved and subtracting the rotation leaves precisely the displayed radial drift in velocity. The Hamiltonian can be cut off smoothly beyond a common speed bound without altering any occupied trajectory. At each radius position is rotated without changing spatial volume. At fixed position the velocity map has determinant one since $L_\omega$ is a tangential functional. Hence the resulting density is exactly that of $f_\theta^{\rm eq}$. The potential energy equals that of $f_0$, by disjoint radial shells and the rotation invariance of shell integrals of the field energy. The kinetic excess is exactly
\[
 C_+\theta^2=\frac{\theta^2}{2}\int \chi'(r)^2 L_\omega^2 f_0\,dx\,dv>0
\]
for nonzero tilt. The linear term vanishes by radial velocity symmetry in the transition regions.

## A fixed-density negative energy direction

We construct a small Hamiltonian relabeling of $f_0$ supported spatially **within the first marker**, with unchanged spatial density and strictly negative quadratic kinetic change. The direction uses velocity oscillation, followed by an exact density correction. It is independent of the third marker motion.

Write $H=|v|^2/2+U_0$ for the full equilibrium energy here. There is an open interior phase patch above the first torus where $df_0,dH$ are linearly independent, as explained by the angular variation in [finite.md](finite.md). It can be chosen inside a small spatial cube $D$ whose closure is disjoint from its inverted copy, inside the torus and away from any density cutoff. The patch lies strictly inside the smooth part of the signed correction, with $v\ne0$. All powers of the correction are smooth there by local termwise differentiation on the interior. For a smooth bump $\beta$ in the patch choose a linear phase coordinate $\lambda$ with nonzero velocity component such that
\[
 \{\lambda,H\}\{\lambda,f_0\}>0
\]
throughout the patch, using nondegeneracy of the symplectic form. Use $h_N=N^{-1}\beta\sin(N\lambda)$, with its velocity-reversed copy of opposite sign and spatial-velocity inverted copies of equal sign, arranging all four supports disjoint. Write $\{u,w\}=\nabla_xu\cdot\nabla_v w-\nabla_vu\cdot\nabla_xw$. The leading product of the two brackets for $h_N$ averages with factor $1/2$ and is strictly positive in the integral. It stays so after sufficiently small $C^1$ corrections.

Impose
\[
 \int f_0(x,v)\nabla_v h(x,v)\,dv=0\qquad\text{for every }x .
\]
For $h_N$ the left side tends to zero in every fixed spatial derivative by repeated velocity integration by parts on the smooth patches. To correct it on $D$, choose three smooth odd velocity bumps $b_j(v)$ supported on pairs of opposite small velocity balls where only the isotropic reserve is active. One can choose three linearly independent small velocity centers with low angular momentum and with $F_b'(H)<0$. The columns $\int f_0\nabla_v b_j\,dv=-\int b_j\nabla_v f_0\,dv$ form an invertible matrix for sufficiently localized bumps and small enough $D$, by $\nabla_v f_0=F_b'(H)v$ there. Solve the three linear equations pointwise for coefficients multiplying the bumps. The coefficients are smooth, supported compactly inside $D$ and small in $C^1$ for large $N$. Extend the correction by simultaneous inversion to the other cube. This gives an odd-in-velocity, inversion-even generator $h$ supported only on smooth phase patches and satisfying both the moment constraint and
\[
 \int\{h,H\}\{h,f_0\}\,dx\,dv>0 .
\]
Fix such a generator once.

Let $u_s=f_0\circ\phi_h^{-s}$, so $\partial_s u_s=\{h,u_s\}$. Its density change $b_s=\rho_{u_s}-\rho_0$ is smooth, compactly supported in the two cubes, of integral zero on each separately and $O(s^2)$ in every fixed smooth norm, since $\int\{h,f_0\}\,dv=-\nabla_x\cdot\int f_0\nabla_v h\,dv=0$. The density $\rho_0$ is smooth and strictly positive there by the explicit potential, regardless of limited phase regularity elsewhere. By stationarity and the total energy second derivative formula in [finite.md](finite.md), since this first density variation vanishes,
\[
 \mathcal H(u_s)=\mathcal H(f_0)-C_- s^2+o(s^2),\qquad
 C_-=\tfrac12\int\{h,H\}\{h,f_0\}>0 .
\]

Correct the density by a spatial diffeomorphism. On $D$ solve $\operatorname{div}Y_s=b_s$ with compact support and $O(s^2)$ bounds on all fixed derivatives. Explicitly let $B_1(x_2,x_3)=\int b_s\,dx_1$, $B_2(x_3)=\int B_1\,dx_2$ and take unit-integral smooth bumps $\varphi_i$ interior to each coordinate interval. Integrate $b_s-\varphi_1 B_1$ in coordinate one from the lower endpoint for the first component, $\varphi_1(B_1-\varphi_2 B_2)$ in coordinate two for the second, and $\varphi_1\varphi_2 B_2$ in coordinate three for the third. Each integrand has zero integral in the integration coordinate. Extend $Y_s$ oddly to the inverted cube. For $0\le\tau\le1$ flow by
\[
 Z_{s,\tau}=Y_s/[\rho_0+(1-\tau)b_s]
\]
on the cubes, zero elsewhere. The continuity equation transports $\rho_0+b_s$ exactly to $\rho_0$. Lift this motion canonically with Hamiltonian $v\cdot Z_{s,\tau}(x)$, cut off beyond the occupied speed bound. The position motion is precisely the constructed spatial flow and the velocity motion its inverse-transpose differential. Write $v_s$ for the resulting phase law. It is even in velocity and inversion symmetric, with density $\rho_0$.

This correction costs $o(s^2)$ in total energy. Indeed its generator is $O(s^2)$ in $C^1$ on the common box, and the first-variation formula along the lift is $-\int\{v\cdot Z_{s,\tau},H_{\rm current}\}f_{\rm current}$. Replacing the current law and field by $f_0$ and its field costs $o(s^2)$ uniformly by sup convergence and fixed support. The replaced expression vanishes by stationarity. Thus $\mathcal H(v_s)=\mathcal H(f_0)-C_-s^2+o(s^2)$, now entirely through kinetic energy.

## Matching and detecting motion

Apply the third torus rotation and the first torus correction together. Their spatial supports are disjoint, so the changes of kinetic energy add exactly, and the potential energy is unchanged. By continuity there is $s=O(|\theta|)$ canceling the positive change exactly. This proves the first two claims by transport and parity. In particular these relabelings tend to the identity in $C^1$ on the common box, and the initial laws tend to $f_0$ in $C^1$. The radial exterior fixes the center for any congruence. The disjoint radii determine the three unoriented axes and hence the inclination of the third from the plane of the other two.

For the third claim choose a smooth radial spatial test $\psi(r)$ supported on a slightly larger spherical transition interval disjoint from the tori, with $\psi''=1$ on the support of one transition of $\chi'$ and no intersection with the other. This can be arranged by taking the cutoff transitions compactly inside their spherical collars. Differentiate $\int\psi\rho$ twice along the physical flow at launch. Its first derivative vanishes by velocity parity. The second derivative equals the integral of $v^T D^2\psi\,v+\nabla\psi\cdot F$ against the initial law. Subtract the stationary comparator $f_\theta^{\rm eq}$. Density and force cancel and tangential speeds are unchanged in the collar. The radial square has acquired the positive contribution
\[
 \theta^2\int_{\rm transition}\chi'(r)^2 L_\omega^2 f_0\,dx\,dv
\]
with zero linear term by velocity symmetry. Thus the radial measurement changes by a positive multiple of $t^2+o(t^2)$ for fixed nonzero tilt.

To pass to the rigid distance, both densities have mass $M$, zero center and common bounded support through short times. Their $L^2$ field discrepancy after a translation $y$ of bounded size controls $M|y|$ by testing the density difference against the coordinates cut off outside a common larger ball and using Poisson. It then controls the unaligned radial test difference by the same duality and its translation Lipschitz bound. Rotations preserve that test. For translations larger than twice the support radius plus a fixed margin, a cutoff equal to one on the actual support and zero on the moved support gives a fixed positive bound by mass. This proves the quadratic rigid force gap. Uniform short-time support follows directly from bounded height and the speed bootstrap on the Newton field.

## Interior inclination, fibers, and reversal

The same proof starts at any fixed interior inclination $\theta_0$ with three pairwise nonorthogonal axes. Rotate the third alone by $\theta-\theta_0$ with the unchanged first-marker energy adjustment. Any radial background adjustment and common normalization from the main construction are harmless since they are unchanged along the inclination family. The correcting phase generator is supported compactly inside the positive region. Consequently its flow leaves that open positive set invariant as a set. The cotangent lift maps each velocity fiber linearly onto another fiber, as does the radial shear, and the cutoff at high velocities has no effect on the occupied set. In particular the connected velocity fibers persist. Negative kinetic curvature was used only in the first marker, so the construction can instead rotate any finite collection of other tori independently through small angles, replacing $C_+\theta^2$ by the sum of the disjoint collar costs. On a small positive interval of inclinations the total family can therefore have trivial proper rotation stabilizer throughout.

For the unforced flow, evenness at launch and uniqueness imply $f(-t,x,v)=f(t,x,-v)$. The quadratic gap at the central observation is flanked by two *exactly equal* force observations at $-t,t$ on the same orbit. Shifting to $-t$ as launch gives a short excursion with equal force endpoints and preserves the required phase closeness by continuity as $t\downarrow0$. It does not provide a second velocity-reversal symmetry time, nor a repeatable return.

## Direct use with the interior preparation in the main manuscript

Replace the exterior reserve by the prepared isotropic $G_b$ on the central Plummer patch, using the three trapped torus corrections of the main manuscript. Choose the transitions strictly in the spherical gaps within that patch. There the velocity law is isotropic and strictly positive at low speed. For the moment-correcting bumps use velocities with **energy above all correction cutoffs**, strictly between $E_d$ and $e_0$ (instead of the low velocities used above). At these speeds the law equals $G$ with $G'<0$. The angularly varying patch above the first torus exists as before because the background response $\eta(C-U)^5$ is strictly decreasing in $U$, and integrating a compact one-sign potential change against the Laplacian requires the extra distribution to be nonzero. The first-marker interior phase patches used in the oscillatory construction can be taken away from all thresholds; the finite smooth radial preparation and its Abel inversion are smooth on the interior of the relevant energy range. No differentiation through the global energy boundary is required in that construction. The correction cylinder for the spatial lift need only have smooth strictly positive **density**, here supplied by the local Plummer and torus potential formula. Thus the statements apply with the stellar mass and total energy exactly and with all marker and shear effects localized in the same prescribed central ball at the initial observation.
