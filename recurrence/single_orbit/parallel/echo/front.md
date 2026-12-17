# A moving boundary test for precessing screened tori

This test applies to the interior tori of the main manuscript, or to [the exterior-reserve version](../smooth/MARKER.md). It allows arbitrary extra phase currents and stresses inside the moving regions at launch subject to the velocity condition below. They need not be even, small in derivative or exact functions of the two integrals.

Fix the spherical precursor $U_b$, with isotropic energy law $G_b$. Write $H_t=|v|^2/2+U(t,x)$ for a proposed motion
\[
 U(t,x)=U_b(r)+\sum_i \epsilon_i W_i(n_i(t),x),\qquad
 W_i=R_i^{18}(d_i)_+^{20},\quad
 d_i=E_i-U_b(r)-p_i/(2R_i^2),\quad R_i^2=r^2-(n_i\cdot x)^2 .
\]
Here the $\epsilon_i\ne0$ are fixed, axes are unit vectors, and the closed radial ranges are separated. An unmoving radial energy correction is included in $U_b$. Denote the initial tori by $\mathcal T_i=\{d_i(0)>0\}$. Assume
\[
 f(0)=G_b(H_0)+g,\qquad
 \mathrm{supp}\,g\subset\bigcup_i\overline{\mathcal T_i}\times\mathbb R^3,\qquad
 H_0\le E_g<e_0\quad\hbox{on }\mathrm{supp}\,g,
\]
where $e_0$ is the upper reserve cutoff. The extra law may be signed, but the whole law must be classical and nonnegative. Assume $G_b$ is $C^1$ and strictly decreasing on $(E_g,e_0)$, increasing $E_g$ if needed to lie above all energy correction cutoffs. In the main construction $G_b=G$ there. The support conditions allow the original signed markers and arbitrary odd streaming on the same low-energy particles.

**Claim.** Assume the paths are $C^1$. At a torus with a first nonzero angular jet
\[
 n(t)=n_0+t^q b+o(t^q),\qquad
 n'(t)=q t^{q-1} b+o(t^{q-1}),\quad q\ge1,\quad b\ne0,
\]
the proposed field cannot solve the unforced equation, even on an arbitrarily short positive interval. In particular all analytic precessions must be stationary. For each such moving path the actual density transported in the proposed field produces a discrepancy of fixed sign and size at least $c t^{19+q}$ immediately outside that torus on a layer of width comparable to $t$ and patch area bounded below. Its Newton force differs from the proposed force in spatial $L^2$ by at least $c t^{q+41/2}$. This is a consistency test on the prescribed field, with constants depending on the fixed setup, not a claim about an approximate trajectory of the nonlinear equation.

**Proof.** Work near one smooth point $x_0$ of the initial boundary away from the axis and equator. Write $\nu$ for the outward normal and $\lambda=|\nabla d(0,x_0)|>0$. Write $\dot d_b$ for the derivative of $d$ under the infinitesimal axis change $b$. It is
\[
 \dot d_b=-p(n_0\cdot x_0)(b\cdot x_0)/R_0^4 .
\]
One may choose the point where this is strictly negative. Indeed take radius $r_c$ through the middle of the radial range. The two boundary circles there have nonzero axial coordinate, with free azimuth in the perpendicular plane. The radial range is open there and the angular gradient at the boundary is nonzero. Select the azimuth and hemisphere accordingly. Restrict to a small compact surface patch of positive area on which this sign is strict. Consequently $\partial_t W$ has one strict sign wherever inside the adjacent time-dependent torus near the patch, for small positive times. This follows by differentiating $R^2$ and noting that both the $R^{18}$ and $d_+^{20}$ factors are nondecreasing in $R^2$.

At a boundary point $x_0$, set
\[
 V_g=\sqrt{2(E_g-U_b(|x_0|))_+},\quad
 V_*=\sqrt{2(e_0-U_b(|x_0|))}.
\]
Choose positive $V_g<c_1<c_2<c_3<c_4<V_*$ uniformly on the small patch, allowing $V_g=0$. We may take $c_3,c_4$ so the energies $U_b(|x_0|)+u^2/2$ for $c_3\le u\le c_4$ have $-G_b'$ bounded below by a positive constant, shrinking the patch first. Evaluate the transported density at
\[
 x=x_0+ct\nu,\qquad c\in[c_1,c_2].
\]
The boundary recedes here. This point is outside the torus at time $t$ and farther from all other markers. On any bounded terminal velocity set the backward trajectory satisfies $X_s=x-(t-s)v+O(t^2)$, $V_s=v+O(t)$ for $0\le s\le t$ by bounded acceleration. Only bounded terminal velocities matter, by compact launch support and the cutoff of $G_b$.

The label carrying $g$ cannot arrive. Indeed to have started inside the original torus requires $v\cdot\nu\ge c-O(t)$, contradicting its initial energy bound. More generally any trajectory entering the moving torus at any intermediate time also satisfies $v\cdot\nu\ge c-O(t)$ since the boundary recedes. Explicitly use $d(s,X_s)\le d(0,X_s)$ and expand $d(0,X_s)$ to get $(t-s)v\cdot\nu\ge ct-O(t^2)$. Thus the relevant energies at all intermediate times exceed $E_g$ by a uniform margin.

Energy along a trajectory changes by $\partial_s U(s,X_s)$. The transported law minus the prescribed reserve at the terminal point is exactly
\[
 -\epsilon_i\int_0^t G_b'(H_s(X_s,V_s))\,\partial_s W_i(n_i(s),X_s)\,ds .
\]
This has fixed sign over all velocities, including zero contributions. A fixed positive volume of velocities with $v\cdot\nu>c_2$ by a fixed amount and $c_3<|v|<c_4$ stays in the strictly decreasing energy band. On a fixed interval $\delta t<s<2\delta t$ for sufficiently small $\delta>0$ it has $d(s,X_s)\ge c' t$ uniformly. Indeed the inward depth at zero is at least a positive multiple of $t$ and the velocity of the moving surface and the particle are bounded. On that subinterval $|\partial_s W_i|\ge c'' t^{19+q-1}$ by the first nonzero jet. Integration in $s$ and $v$ gives the claimed density discrepancy against the reserve density, which is the proposed Poisson source there. This rules out the path.

For the force estimate take a nonnegative test supported in this normal layer equal to one on a smaller layer. Its gradient has $L^2$ norm $O(t^{-1/2})$, and pairing against the density discrepancy costs at least $c t^{20+q}$ in absolute value. Poisson duality proves the stated exponent. All local constants may depend on the surface speed and on the leading jet.

**Scope.** The test makes no assumption of periodicity or stationarity of the transiting particles after launch. The high-speed launch data and absence of exterior launch errors are essential here. Preloaded changes of the high-energy reserve, or alterations of the proposed potential in the adjacent spherical gaps, are outside the theorem. In particular the shear construction in [exact.md](exact.md) does alter transiting velocities in a gap.

## Removing the first-jet assumption

In fact **all continuous paths of these exact marker profiles with the stated launch are stationary**, including flat starts. We give the regularity argument because it uses no time smoothness of the launch and it only needs analyticity of the potential strictly inside selected marker patches. Axes are read locally up to sign. The argument is for finite families in separate radial collars.

Fix one time $t_0$ and one marker. Near the current axis take two local coordinates $z$ on the sphere. There are two spatial patches strictly inside the torus on which $U(z,x)$ is jointly analytic in position and these coordinates, the other axes being irrelevant there. Choose centers $x_i$ so that the two rows $\partial_z\rho(z,x_i)$ are independent. To verify this, at the circular radius choose a latitude where the angular derivative of the density is nonzero. Such a latitude exists at some interior radius: for example near a regular meridional boundary point the Laplacian of $W$ has leading term $20\cdot19 R^{18}|\nabla d|^2 d^{18}$, so its angular derivative is nonzero immediately inside at a boundary point with nonzero latitude derivative of $d$. Choose two azimuths separated by $\pi/2$ there. The derivatives in the two axis coordinates are multiples of the two independent perpendicular projections of the position vectors. Shrink the patches and time interval so that independence persists for any averages using nonnegative unit-integral tests on the respective patches. In particular the inverses of the resulting two-dimensional moment maps have derivative bounded uniformly. Local signs of the axis can be chosen continuously.

For arbitrary smooth tests $\psi_i$ as above write $B(z)=(\int\psi_i(x)\rho(z,x)\,dx)_{i=1,2}$. This is evaluated from the prescribed density. On the true orbit
\[
 B(z(t))=\left(\int f(t_0,x,v)\psi_i(X(t;t_0,x,v))\,dx\,dv\right)_{i=1,2}.
\]
Only trajectories remaining in the patches enlarged slightly into the analytic interior matter on a uniform short interval, by the local speed bound. If $z(t)$ is $C^j$, the right side is $C^{j+2}$ by the position ODE there. Thus local inversion proves time smoothness inductively from continuity. This also applies one-sided at the launch.

We show uniformly on a smaller time interval that for $m\ge1$
\[
 |z^{(m)}(t)|\le C m!\,(C\log(m+2))^m . \tag{1}
\]
For each $m$ choose tests $\psi_{i,m}$ supported in the given patches with
\[
 \|D^l \psi_{i,m}\|_\infty\le C (C\log(m+2))^l l!,\quad 0\le l\le m .
\]
Indeed convolve a fixed nonnegative smooth unit bump with $m$ nonnegative unit mollifiers of radii $c/[j\log(m+2)]$, $1\le j\le m$. The sum of radii is small for small $c$. Differentiate the first $l$ mollifiers once each. The maps $B_m$ have uniform analytic inverse bounds near the current values: the integrands are holomorphic on a fixed complex neighborhood with bounded derivatives and the real two-row inverses are uniformly bounded. This gives a fixed inverse radius by contraction against the linear part.

For clarity use a new base time $t_0$ anywhere in this smaller interval. Work on a complex time disk $|\tau|\le c_1/\log(m+2)$ with sufficiently small $c_1$. For each starting position $x$ in the enlarged patches replace each test by its degree $m$ Taylor polynomial $P_{i,x}$ at $x$, zero off its patch when all its derivatives there vanish. On $|y-x|\le c_2/\log(m+2)$ these polynomials have uniformly bounded values and gradient at most $C\log(m+2)$ by the derivative estimates and a geometric series. Given any holomorphic candidate $Z(\tau)$ close to $z(t_0)$ in a fixed sup ball, solve
\[
 X_Z(\tau)=x+v\tau-\int_0^\tau(\tau-s)\nabla_x U(Z(s),X_Z(s))\,ds
\]
for labels in the enlarged patches and the local bounded velocity box. Integrate on straight segments. Uniform holomorphic bounds there give a contraction and displacement at most $C|\tau|$, and
\[
 \|X_Z-X_{\widetilde Z}\|_\infty
 \le C(c_1/\log(m+2))^2 \|Z-\widetilde Z\|_\infty .
\]
Choose $c_1$ small enough to remain in the polynomial balls. The map
\[
 Z\longmapsto B_m^{-1}\!\left(
       \int f(t_0,x,v)P_{i,x}(X_Z(\tau))\,dx\,dv
                        \right)_{i=1,2}
\]
with the vector inside the inverse maps the fixed ball into itself by the initial identity and the gradient bound. It is a contraction by the preceding estimate since only one factor $\log(m+2)$ is lost. The integrals use only the enlarged patches and the velocity box, so their analytic bounds need no control of derivatives of $f$. The holomorphic fixed point has the true axis derivatives through order $m$ at zero. Indeed the test polynomials have exactly the requisite jets at each starting position. The position derivative of order $l$ needs axis derivatives at most $l-2$, so the moment identity determines each subsequent derivative uniquely by invertibility of $DB_m$. Cauchy's estimate on the disk gives (1).

Here is an elementary uniqueness argument for the derivative bounds to avoid requiring analyticity. If a scalar component $u$ of the axis difference from its initial value is flat, normalize by a constant and enlarge $A$ so that
\[
 |u^{(j)}|\le M_j,\quad M_0=1,\quad M_j=\prod_{i=1}^j A i\log(i+2).
\]
This follows from (1) since $\log(i+2)\ge (i/j)\log(j+2)$ by concavity and $j!\ge(j/e)^j$. Put $B(t)=\max_{j\ge0}|u^{(j)}(t)|/(e^j M_j)$, continuous by the uniform geometric tail. For integer $q\ge1$, Taylor's formula up to derivative $q$ gives
\[
 B(t+h)\le \max(B(t),e^{-q})\exp(e|h| M_q/M_{q-1}).
\]
For $j<q$ divide the expansion for $u^{(j)}$ by $e^j M_j$ and use monotonicity of the ratios, bounding the last Taylor remainder by $M_q$. For $j\ge q$ the geometric bound suffices. To increase from zero to any positive value, the first hitting times of successive levels $e^{-q},e^{-q+1}$ must be spaced by at least $1/(e A q\log(q+2))$. This series diverges. Thus a flat component vanishes identically on the local interval.

Apply this to a putative nonconstant start. Either a first nonzero jet exists and the front test contradicts Poisson, or all jets vanish and the path stays fixed locally. At any later endpoint of a constant interval all derivatives vanish by smoothness and the same argument continues it. This proves stationarity for the prescribed paths under the launch condition. No assumption about analytic dependence on time or differentiability of the phase density beyond classical transport is needed.
