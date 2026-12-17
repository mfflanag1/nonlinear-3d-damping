# A two-parameter twist test under initial phase C¹ control alone

The estimate in this note extends TWIST.md to all compact interior actions. It uses the gradient of the orbital period, with no assumption on its derivative at fixed angular momentum. There is no spatial restriction on the changing force.

## Statement

Consider the setup of TWIST.md with the same fixed upper period bound, common box, spherical force and initial phase \(C^1\) closeness, deleting the assumption of a stationary exterior. Denote \(h=\rho-\bar\rho\) and \(D=F-\bar F\). On the open occupied regular actions of the star (positive angular momentum, noncircular and strictly below cutoff), let \(K\) be any compact subset. For sufficiently small initial error depending on \(K\),
\[
 \|\mathbf1_{(E_*,j)\in K}(g_t,g-\bar g)\|_{t,x,v}
       \le C_K\|h\|_{t,x}. \tag{1}
\]
This is a relative estimate for arbitrarily small changing densities.

Consequently consider any such sequence with initial phase error tending to zero and nonzero \(A=\|h\|_{t,x}\). Take smooth static action cutoffs \(0\le\phi_i(E_*,j)\le1\) compactly supported on the open regular region and tending pointwise to one there and zero elsewhere. If
\[
 \lim_{i\to\infty}\limsup_{\rm sequence}
 \frac{\left\|\int(1-\phi_i)(g-\bar g)\,dv\right\|_{t,x}}{A}=0, \tag{2}
\]
then the normalized changing densities are strongly precompact on the unit time circle and every limiting period belongs to the closed countable set in FREQUENCIES.md, part 2. Condition (2) concerns only the signed velocity integral, allowing cancellation within the exceptional region. No defining-function norm is imposed. For periods separated from that set, a nonvanishing fraction of changing density must be furnished by the complement of arbitrarily large compact regular action regions, including the initially unoccupied region.

## The exact graph identity

Use the time-mean potential \(U\), radial angle \(\theta\) and mean energy \(E=|v|^2/2+U\) on compact regular patches, as in TWIST.md. We can use energy directly instead of canonical radial action. Over the strobe duration \(L\in[1,1+P_{\max}]\) equal to an integer multiple of the period, the map at each starting time \(t\) is
\[
 (\theta,E,j)\mapsto (\Theta,E+C,j).
\]
It is \(C^1\)-close to the stellar map \((\theta+L\Omega_*(E,j),E,j)\) by the finite-time estimates in TWIST.md, applied on compact regular patches. In particular \(\Omega_*=1/T_*\) is the radial frequency. The chart and its inverse can be obtained by flowing from outer apocentre and using a local transverse outer return. In these coordinates the law \(g(t)\) is \(C^1\)-close to \(G(E)\) uniformly. Thus each level \(u=g(t)\) on the patch is a graph
\[
 E=K(\theta,u,j)
\]
with bounded first derivatives, \(K_u\) bounded away from zero and \(K\) close in \(C^1\) to \(G^{-1}(u)\). Here \(K\) also denotes the graph function only within this proof. Enlarge the patch slightly first, to ensure all images stay on the same graph. Set \(R=\Theta(\theta,K,j)\) and \(c=C(\theta,K,j)\). Then \(R\) is a circle diffeomorphism with \(R_\theta\to1\), and
\[
 K(R,u,j)=K(\theta,u,j)+c.
\]
Take \(z=u\) or \(j\) as a graph parameter, and write \(s=K_\theta\), \(q=K_z\), with primes denoting evaluation at \(R\). Differentiation gives
\[
 s'R_\theta=s+c_\theta,\qquad s' R_z+q'=q+c_z .
\]
Multiplying the latter by \(s'R_\theta\), integrating in \(\theta\) and changing variables on \(q's'R_\theta\) gives
\[
 \int (s')^2 R_z R_\theta\,d\theta
 =\int [q c_\theta+c_z(s+c_\theta)]\,d\theta .
\]
For a smooth function \(\psi(u,j)\) supported on the patch multiply by \(w=\psi^2\) and integrate in both parameters. Since \(q_\theta=s_z\) distributionally, integration by parts twice yields
\[
 \iiint w (s')^2 R_z R_\theta
 =\iiint [2w s c_z+w_z s c+w c_z c_\theta] . \tag{3}
\]
This uses only first derivatives. For instance smooth the graph in the integrated term involving \(q\), then pass by \(C^1\) convergence. There is no invariant-density Jacobian to differentiate.

At each stellar point at least one of \(\partial_u\Omega_*(G^{-1}(u),j)\), \(\partial_j\Omega_*(G^{-1}(u),j)\) is nonzero. Indeed the derivative with respect to squared-turn scale at fixed eccentricity is strictly negative by the stellar divided-difference proof in SENSORS.md. The coordinate change is regular inside. Choose \(z\) and patch so \(R_z\) has fixed sign and modulus bounded below. Changing variables in the left side and using Cauchy–Schwarz on the right gives
\[
 \|\psi s\|_2\le C\|(c,c_z,c_\theta)\|_2 .
\]
No lower bound on twist at fixed \(j\) was used.

The change of mean energy is \(C=\int_0^L V\cdot D(t+\tau,X)\,d\tau\). Derivatives in all three initial coordinates cost at most a constant times the integral of \(|D|+|\nabla D|\), by bounded finite-time variational matrices and chart derivatives. The graph measure on the patch is uniformly comparable to phase volume for rotation-invariant functions, since \(j,T,|K_u|\) are bounded above and below. Integrating in initial time and using volume preservation, bounded velocities, the common box and Poisson gives a squared bound \(C\|h\|_2^2\). A finite cover controls \(g_\theta=-s g_E\) on the stated region. The equation \(g_t=-\Omega g_\theta-D\cdot\nabla_vg\) and temporal Poincaré at bounded periods give (1).

## Spectral consequence

Use the unit period coordinate. On every compact regular patch the normalized phase fluctuation \(Q=(g-\bar g)/A\) is bounded in \(L^2\) by (1), and
\[
 (\partial_t+v\cdot\nabla_x+\bar F\cdot\nabla_v)Q
 =p v\cdot D/A+o_{L^2}(1)
\]
in physical time, since the velocity gradient converges uniformly to that of the star and \(D\) has mean zero. Multiply by any fixed \(\phi_i\); the commutator is bounded on its compact support by (1). The resulting velocity integral is precompact in space and normalized time by the slab estimate of FREQUENCIES.md. In detail that estimate gives spatial compactness on summing over all temporal modes, and for bounded spatial frequencies the high temporal modes are small after division by the symbol, uniformly since \(P\le P_{\max}\). Thus (2) gives full strong compactness for \(h/A\). The same argument implies disappearance of every fixed nonzero Fourier coefficient if \(P\to0\), impossible for a unit-norm mean-zero compact family.

Take a limiting positive period and a nonzero positive-index Fourier coefficient of the limiting density. The corresponding phase coefficients have a weak limit \(q\) on compact regular actions by diagonal extraction. With \(\nu=n/P_{\rm lim}\), the limiting equation is
\[
 (2\pi i\nu+\mathcal D)q=p v\cdot B
\]
there, where \(B\) is the field of this limiting density coefficient and notation is as in FREQUENCIES.md. Set \(Q_1=p_1 q/p\) on the open occupied region and zero elsewhere. This is locally square integrable on regular actions. It actually belongs to full phase \(L^2\). To see this, apply the full stellar chart and Hardy estimate to each Fourier coefficient of \(s p_1 v\cdot B\) on rays at fixed eccentricity as in the mode bound after (1) in FREQUENCIES.md. Each interior resonance in the occupied band has zero source trace by local square integrability and Fubini on a countable exhaustion. Elsewhere the source vanishes at the energy edge and beyond, and the factor \(s\) kills the central endpoint in the Sobolev trace. The estimate uses only \(\nabla B\in L^2\) and (H2) for the star. The zero angular harmonic vanishes by the equation. Division therefore yields the global square norm and the equation on the full phase space by the direct integral of the transport group. There is no missing boundary component of the density, since \(m_*Q_1=q\) integrates to the limiting coefficient by (2) and uniform integrability of the squared velocity weight. This gives (1) of FREQUENCIES.md after normalizing the coefficient, proving the assertion.

## A second sufficient condition allowing a diffuse exterior population

For the same spectral conclusion one may replace (2) by
\[
                    \|g-\bar g\|_{t,x,v}\le C A.
\]
This need not imply (2) directly, as the fixed velocity box can contain a macroscopic stellar vacuum region. Apply the single-frequency slab argument to the full normalized fluctuation without a phase cutoff. This gives the same strong density compactness. The limiting phase coefficient is now globally square integrable and solves the homogeneous transport equation in the vacuum. There it vanishes. Indeed on negative-energy regular motions the divisor is nonzero almost everywhere for each harmonic by the same stellar squared-turn period gradient at every finite radius, exhausting energies below zero by compact intervals. Nonnegative-energy trajectories leave the common box by the radial effective potential: its derivative has the sign of \(rM_*(r)-j^2\), hence it increases from its minimum to zero for large radius. Homogeneous propagation of the coefficient with constant modulus rules out support on these motions. Null exceptional sets do not contribute. Thus the global density comes from the occupied stellar region, and the preceding Hardy upgrade applies. Consequently away from the candidate periods any such sequence requires an unbounded ratio of phase rms to density rms, in fact a ratio tending to infinity.
