# Force observations on a single Hamiltonian relabeling class

The [uniform phase obstruction](uniform.md) does not survive replacement by any finite phase $L^p$ norm or by force observations over arbitrarily long finite intervals. This is a statement about a **common symplectic relabeling class with fixed total energy**. It does not put different visits on a single unforced trajectory.

## Result

Fix the two marker equilibria $f_A,f_B$ in the preceding obstruction. There exist compactly supported Hamiltonian diffeomorphisms $\Phi_d$, $d\downarrow0$, such that $f_d(0)=f_A\circ\Phi_d^{-1}$ has exactly the same total energy, mass, phase histogram, vanishing center, momentum and spin, and connected positive set. The classical Vlasov–Poisson solutions with these launches stay in one fixed phase box on $|t|\le c\log(1/d)$. In this interval
\[
 \sup_t \|F_d(t)-F_B\|_\infty+\sup_t\|F_d(t)-F_B\|_2\to0,\qquad
 \sup_t\|f_d(t)-f_B\|_p\to0\quad (1\le p<\infty).
\]
At the same time $\inf_t\|f_d(t)-f_B\|_\infty\ge c_\eta\epsilon$ by the uniform obstruction. The converging force observations, even over their full intervals, are therefore compatible with the exact symplectic constraints transported from $A$. The initial derivatives are uncontrolled. This result concerns these fixed equilibria and neighborhoods, with no assertion that $f_d(0)$ is phase $C^1$ close to the star.

## Rotating the shell interiors

Write $H_b=|v|^2/2+U_b$ for the spherical background energy. The two equilibria have their entire support in $H_b\le -4a<0$ for some $a>0$ by the strict reserve cutoff and the fixed narrow torus locations, taking their amplitudes sufficiently small. One may use any smooth radial energy surrogate $\widetilde H$ within $a/4$ of $H_b$ everywhere, by smoothing $U_b$. Choose a smooth cutoff $D$ equal to one below $-3a$ and zero above $-2a$. In disjoint fixed radial collars containing the three tori choose smooth functions $\chi_{i,d}(r)$ equal to one through each marker's full radial range, zero outside the collar, with two transition bands of width $d$ at its ends. Pick $\omega_i$ so that rotation generated in time one by $\omega_i\cdot(x\times v)$ sends the $i$th axis of $A$ to that of $B$.

Use the time-one map $\Lambda_d$ of
\[
 h_d=D(\widetilde H)\sum_i \chi_{i,d}(r)\omega_i\cdot(x\times v).
\]
It is smooth and compactly supported in $H_b<-a$. At every occupied initial point outside the transition bands it coincides exactly with the appropriate simultaneous spatial and velocity rotation or the identity, since rotations preserve $r,\widetilde H$. It therefore also maps these portions of the distributions exactly to their counterparts at $B$. This last assertion uses the disjoint radial supports of the **phase** corrections, including the changes of the background energy on a torus. The unmatched positive pieces on the two sides each have mass $O(d)$ by the height and box bounds. Hence $u_d=f_A\circ\Lambda_d^{-1}$ has
\[
 \|u_d-f_B\|_1\le C d .
\]
All maps preserve the energy ceiling $H_b<-a$ on the support by being the identity on its complement. The angular Hamiltonian is odd under velocity reversal and even under simultaneous inversion of position and velocity. The former involution is antisymplectic and the latter symplectic. Thus both commute with the generated maps and both parity symmetries of the equilibria are retained.

## Restoring the total energy exactly

For the total energy functional $\mathcal H$ and a fixed smooth compactly supported Hamiltonian $h$ let $f_s=f_B\circ\phi_h^{-s}$. Write $\{u,v\}=u_x\cdot v_v-u_v\cdot v_x$ for the phase bracket, so $\dot f_s=\{h,f_s\}$. At $s=0$ the first energy derivative vanishes by stationarity and
\[
 \frac{d^2}{ds^2}\mathcal H(f_s)\bigg|_{0}
 =-\int\{h,H_B\}\{h,f_B\}\,dx\,dv
      -\frac1{4\pi}\int |F_{\{h,f_B\}}|^2\,dx.
\]
This follows by differentiating the Newton energy and integrating the bracket by parts. Use smooth patches inside the occupied region and $H_b<-a$ throughout.

Both strict signs occur even with $h$ odd in velocity and even under simultaneous inversion. For the negative sign take an open patch of a marker where $dH_B$ and $df_B$ are linearly independent. Such a patch exists. Indeed the signed correction $g(H_B,L)$ cannot be identically zero on accessible states, as then the compact one-sign potential correction there would have solely the isotropic response density of strict opposite sign in potential-depth convention, contradicting zero total mass change on that shell. Equivalently, integrating $\Delta W$ on the torus gives zero whereas the isotropic change is strictly negative for positive amplitude. At some fixed energy and position a velocity with nonzero correction can be joined along its speed sphere to a velocity with $L=0$ and zero correction. An interior regular point along that variation has nonzero angular derivative. Shrink the patch so the signed powers and series are smooth away from their cutoffs. By nondegeneracy of the symplectic form some linear phase coordinate $\lambda$ has $\{\lambda,H_B\}\{\lambda,f_B\}>0$ throughout the smaller patch. Taking $h=\chi\sin(N\lambda)/N$ for a nonzero smooth bump there gives strictly negative second derivative for large $N$ since the leading product averages with factor $1/2$ and the field term is nonpositive.

For the positive sign take a core patch where $f_B$ is a strictly decreasing function of $H_B$, and choose a linear phase coordinate $\lambda$ with nonzero velocity component and $\{\lambda,H_B\}\ne0$. The first integral with its minus sign is now strictly positive in the limit. The spatial densities of $\{h,f_B\}$ tend to zero in $L^2$ by velocity oscillation and bounded support. So do their fields, for example by the $L^2$ bound for convolution with the locally integrable kernel in a fixed ball, and the $L^1$ density bound in the exterior. For both choices replicate the bump on the four symmetry images of a generic point with disjoint small neighborhoods and the signs prescribing the stated parities. Bracket products are invariant under these replications and the same velocity cancellation holds for the positive choice. This yields two fixed generators $h_+,h_-$ with nonzero quadratic coefficients of opposite signs.

On a fixed height and support class $\mathcal H$ is Lipschitz in phase $L^1$ by bounded velocities and bounded Newton potentials. Composition with either fixed short flow preserves the $L^1$ difference between $u_d$ and $f_B$. Thus at times $s=C_0\sqrt d$ for these two flows the energies of the transported $u_d$ straddle $\mathcal H(f_B)=\mathcal H(f_A)$ for a sufficiently large fixed $C_0$ and small $d$. Use continuity along one of the flows to get equality at some $s_d\le C_0\sqrt d$. The composite map is $\Phi_d$. Parity implies zero center, momentum and spin. A diffeomorphism preserves connected positivity, and Liouville volume gives exact phase histograms. In particular
\[
 f_d(0)-f_B=b_d+c_d,\qquad
 \|b_d\|_1\le C d,\quad \|b_d\|_\infty\le C,\quad
 \|c_d\|_\infty\le C\sqrt d,
\]
by transporting $u_d-f_B$ and estimating the remaining transport of $f_B$ by its bounded first derivatives. All occupied points initially lie in a fixed negative $H_B$ ceiling by the spherical ceiling and small marker amplitudes.

## Genuine long observations

Stop at the first hit of a larger fixed negative $H_B$ ceiling. Up to this time all particles stay in a fixed box. On it subtract the stationary equation for $f_B$ from the actual equation for $f_d$. Transport gives the initial difference carried by the true flow plus the source integral of $-(F_d-F_B)\cdot\nabla_v f_B$. For the term $b_d$ its transported height and mass bounds are unchanged. If separating $b_d,c_d$ introduces support outside the stopped flow box, use a slightly larger fixed launch support and stop also its images at the same enlarged ceiling, choosing the common initial negative ceiling for both. This is legitimate since all three initial functions are supported there. Transported $b_d$ generates a force of sup norm at most $Cd^{1/3}$ by splitting the Newton integral at radius $d^{1/3}$. The transported $c_d$ and the remaining term cost their phase sup norms times a box constant. Indeed the latter is supported in the union of the actual and stationary boxes and the two transported initial supports by subtraction. Writing $Y(t)=\|F_d(t)-F_B\|_\infty$ gives for positive times
\[
 Y(t)\le C d^{1/3}+C\int_0^t Y(s)\,ds.
\]
Hence $Y(t)\le Cd^{1/3}e^{Ct}$, and the same estimate holds backward. The total change of $H_B$ on every stopped label is at most $C\int Y$, so the stop cannot occur for $|t|\le c\log(1/d)$ and small fixed $c$. This also gives the asserted $L^p$ phase convergence by interpolation of the transported $b_d$ bounds and the small sup norm of the remaining terms on the fixed box. Force $L^2$ convergence follows by the same box estimate and the uniform inverse-square spatial tail.

At no point are the maps $\Lambda_d,\Phi_d$ asserted to be self-consistent Vlasov time maps. They construct launches. All motion in the final intervals is self-consistent and unforced.

## A continuous path on the exact constrained relabeling class

In fact the launches above can be joined to $f_A$ by a continuous path of launches with all these constraints at every parameter and with uniformly long force observations following the corresponding inclination targets. This statement concerns connectedness in launch space. A single physical evolution following this path is not obtained.

Scale each $\omega_i$ by $\theta\in[0,1]$, denote the corresponding equilibrium by $f_\theta$, and use $u_{d,\theta}$ for the preliminary rotation of $f_A$. All estimates up to the correction are uniform. The strict negative generator can be rotated with its selected torus because its patches lie inside the chosen torus collar and rotate rigidly there. The strict positive generator stays in the unchanged core. The signed second derivatives stay uniformly strict by invariance of their integrals under the rotations. The targets $f_\theta$ vary continuously in $C^1$.

Use consecutively the negative generator for time $a'$ and the positive one for time $b'$, denoting the transported total energy minus the common target by $G_\theta(a',b')$ for launch $f_\theta$, and by $G_{d,\theta}$ for launch $u_{d,\theta}$. The uniform expansions at zero are
\[
 G_\theta(a',z a')=(a')^2 [A_\theta+2B_\theta z+C_\theta z^2+o(1)],\qquad
 \partial_{b'}G_\theta(a',z a')=a'[2B_\theta+2C_\theta z+o(1)] .
\]
Here $A_\theta<0<C_\theta$ uniformly, $z$ ranges on fixed compact sets, and the coefficients are continuous. The expansions are uniform since the two transports vary smooth patches where the targets are smooth, with supports strictly inside these patches for short times. In addition
\[
 |G_{d,\theta}-G_\theta|+
 |\partial_{b'}G_{d,\theta}-\partial_{b'}G_\theta|\le C d.
\]
For the derivative use the last generator $h_+$ and the first variation $-\int \{h_+,H_u\}u$ at the transported law $u$. The term with the changed field costs $O(d)$ since the spatial $L^1$ norm of the force change in a fixed ball is bounded by the mass norm of the density change times the integral of the Newton kernel on a larger ball. The other terms have bounded coefficients and the phase $L^1$ error is unchanged. This estimate avoids differentiating the steep shell rotations.

The quadratic has a simple positive root $z_\theta$ continuous and bounded away from zero, with uniformly positive derivative there. Fix a small common neighborhood radius about those roots. At $a'=K\sqrt d$ with $K$ fixed sufficiently large the rescaled functions $G_{d,\theta}(a',z a')/(a')^2$ have opposite signs at the ends and strictly positive derivative throughout that neighborhood. Their unique roots vary continuously in $\theta$. First join the original $f_A$ to this corrected launch at $\theta=0$ by increasing $a'$ from zero with $b'=za'$ chosen by the same root prescription for $G_0$, which equals $G_{d,0}$. Then vary $\theta$ to one. Continuity holds in phase $C^1$ for each fixed $d$ by smooth dependence of the relabeling maps. At all points the correction time is $O(\sqrt d)$, so all compactness and observation estimates above apply uniformly on the path. The neighborhood estimates in phase $L^p$ are uniform for each finite $p$, while continuity in $C^1$ for a fixed $d$ says nothing about smallness in that norm as $d$ decreases.

## An infinite chain with arbitrarily small jumps

One consequence is a chain with launch $f_A$ and infinitely many alternating late force observations on the common constrained class. It requires jumps. Fix any $1\le p<\infty$, any $q>1$ and any jump budget $\tau>0$. All jumps are exact symplectic relabelings and preserve total energy, mass, phase histogram, center and momenta. Between jumps the evolution is classical Vlasov–Poisson, and the sum of the $q$th powers of the phase $L^p$ jumps is below $\tau$. Times between jumps can tend to infinity, with one common compact support bound. The force shapes at the ends of the long visits approach those of $A$ and $B$ alternately. Their rigid distance is positive by the distinct inclinations.

Indeed traverse $[0,1]$ then $[1,0]$ repeatedly in equal parameter steps of size $1/N_j$ on leg $j$. Use a fresh launch from the construction at each step, all in the same exact relabeling class of $f_A$. Choose $d$ on each leg sufficiently small that for a physical flight of length $j$ the phase $L^p$ and force errors to the corresponding target are both below $1/N_j$, including the endpoints. At $\theta=0$ one can use $f_A$ itself. At transitions between legs repeat the common endpoint. The target map is Lipschitz in phase $L^p$ by bounded support and the $C^1$ phase profiles under rotations. Thus within-leg jumps cost at most $C N_j^{1-q}$ in the stated sum, and the transitions between legs are bounded by the same summable majorant after adjusting $C$. Take $N_j$ increasing sufficiently fast. The two endpoint force shapes are separated even with fresh rigid motions since the common radial exterior fixes the center, and restriction to each disjoint torus shell determines its unoriented axis. Compactness of rotations, and decorrelation of translations escaping to infinity in $L^2$, make the distance strictly positive.

The chain explains a limitation of topological or compactness arguments. Its jump sum in the first power is not controlled. Moving the first nontrivial steps farther out while refining the chain need not leave any fixed-time effect in the limit. In particular no shadowing claim in force or phase follows from these estimates.
