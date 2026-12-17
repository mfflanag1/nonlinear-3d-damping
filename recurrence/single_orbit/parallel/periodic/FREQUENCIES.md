# A compact countable set of limiting frequencies for periodic stars

## Scope

Fix the star and box of HARDY.md. There exists a compact countable set \(\mathcal S\subset(0,\infty)\) of frequencies in turns per unit time, determined by the star, with these properties.

1. Suppose \(g\) is the periodic simultaneous rotation average of a classical solution with spherical force, and \(g(t)=c_*[b_t]_+^k\) with uniform \(C^2\) defining-function error tending to zero along a sequence. No spatial localization of the changing field beyond the common box is imposed. Periods \(P\) need not stay bounded. For nonconstant density normalize its nonzero temporal Fourier coefficients by the rms density fluctuation. Outside any neighborhood of \(\mathcal S\), the total squared norm of the normalized coefficients tends to zero. Frequencies are read as \(|n|/P\).
2. For bounded periods only the initial defining-function error is needed. Every finite limiting period of nonstationary forces must be \(n/\nu\) with \(n\) a positive integer and \(\nu\in\mathcal S\). Thus the possible limiting periods form a closed countable set bounded away from zero. On a common unit-period time coordinate the normalized changing densities are strongly precompact in space-time \(L^2\). Every limit is a finite sum of linearized stellar modes.
3. When \(k>2\) the set \(\mathcal S\) is finite and consists of ordinary radial eigenfrequencies. For smaller indices there can be exceptional frequencies only at harmonics of endpoint or critical values of the radial frequency on the energy edge. Away from this exceptional set the spectrum is locally finite and consists of ordinary radial eigenfrequencies. No assertion of a nonlinear branch at a permitted frequency is made.

Here linearized modes use a transported positive power as phase variable. We distinguish the natural weighted energy space below. The proof reuses the geometry and sorting from SENSORS.md. The edge argument and the odd operator are based on Forward XI, rigidity/paper/main.tex, especially the sections on the norm at the surface and the boundary argument. No computer-assisted input enters the assertions above.

## The transformed mode problem

Put \(b_*=e_0-E_*\), \(p=c_*k[b_*]_+^{k-1}\), \(p_1=\ell[b_*]_+^{\ell-1}\) with \(\max(k,3/2)<\ell<k+1/2\), and \(m_*=p/p_1\) inside the star in phase space, zero elsewhere. Let \(\mathcal D=v\cdot\nabla_x+F_*\cdot\nabla_v\). For \(\nu\ge0\) consider rotation-invariant solutions of
\[
 (2\pi i\nu+\mathcal D)Q=p_1 v\cdot B,
 \qquad \eta=\int m_* Q\,dv,
 \qquad B=-\nabla V,\quad \Delta V=4\pi\eta,\quad V(\infty)=0. \tag{1}
\]
Require \(Q\in L^2_{x,v}\) supported on \(E_*\le e_0\), \(\|\eta\|_2=1\), and zero stellar orbital average of \(Q\). Define \(\mathcal S\) as the positive frequencies admitting such a solution. Orbital averaging vanishes automatically for positive frequencies, since \(v\cdot B=-\mathcal D V\).

There is a uniform bound \(\|Q\|_2\le C\) for these modes. Indeed apply (H6) on the full squared-turn chart of SENSORS.md, multiplying by \(s\) and extending the source by zero outside the occupied band. The differentiated source is controlled as in (2) of SENSORS.md since \(p_1 v\) is the negative velocity gradient of the reference auxiliary law. A coefficient of the source is continuous on almost every parameter ray by the one-dimensional Sobolev estimate, so it vanishes at an interior divisor zero by square integrability of the quotient. There is no zero angular mode. For the compactness arguments, the phase measure and orbital chart are those of the fixed stellar potential.

The estimate implies compactness of the densities and boundedness of the frequencies. Here and below, the following elementary velocity averaging observation also applies to approximate mode equations on any fixed phase box. If
\[
 (2\pi i\nu+v\cdot\nabla_x)Q=R+\nabla_v\cdot Z,
 \qquad \|(Q,R,Z)\|_2\le C,
\]
then each fixed smooth velocity average is bounded in \(H^{1/4}_x\) by the slab proof in SENSORS.md at that single time frequency. For bounded spatial frequencies the average tends to zero as \(\nu\to\infty\), by dividing by the symbol and integrating by parts, with \(|v|\) bounded. Thus the averages are spatially precompact and vanish for diverging frequencies. The same conclusions hold with multiplier \(m_*\) by its uniform-in-position approximation in velocity \(L^2\) by smooth products. In (1) put the static force term in velocity divergence form. Since \(\eta\) has unit norm, frequencies cannot diverge. Along a convergent sequence of frequencies the weak phase limit and strong density limit solve (1), retaining zero orbital average.

## Zero is excluded

At \(\nu=0\) equation (1) gives \(Q=-p_1(V-\Pi_*V)\), where \(\Pi_*\) is orbital averaging. Choose odd \(Y\) with \(\mathcal D Y=V-\Pi_*V\) using the periodic primitive. It belongs to the graph domain in \(L^2(p\,dx\,dv)\) by bounded radial periods. For odd radial functions the elementary estimate is
\[
 \int p|\mathcal D Y|^2\ge
 \int p(4\pi\rho_*+U_*'/r)|Y|^2 .
\]
Indeed put \(w=x\cdot v/r\); \(\mathcal D^2(rw)=-(4\pi\rho_*+U_*'/r)rw\). Expand the square after factoring out \(rw\) and integrate by parts. One can first use finite sine series in radial angle on compact regular actions, where division at the two simple turns is removable, then approximate in graph norm by action cutoff and Fourier truncation. The factor \(p\) is invariant. By radial integration \(\eta=-\operatorname{div}\int pvY\,dv\) gives \(B=4\pi\int pvY\,dv\). Since \(\int p w^2dv=\rho_*\), this yields
\[
 \|B\|_2^2/(4\pi)\le 4\pi\int p\rho_*|Y|^2
 <\int p|V-\Pi_*V|^2=\|B\|_2^2/(4\pi).
\]
The strict inequality uses nontrivial density and positivity of \(U_*'/r\); the final identity uses Poisson. Thus \(\mathcal S\) is compact away from zero.

## Natural weighted norm and local finiteness

Write \(q=m_*Q\). The natural norm is \(\int |q|^2/p\) over occupied phase space. Away from the energy edge it is bounded by the phase estimate. For orbital harmonic \(l\ne0\)
\[
 (\nu+l\Omega)q_l=-l\Omega p V_l .
\]
The potential is bounded on the box by the density norm (local integrability of the squared Newton kernel). Only finitely many indices can have small divisors, since \(\Omega\) is bounded below. The nonsingular tail is uniformly bounded in the natural norm by angular Parseval.

Near the edge use depth \(x=e_0-E_*\) and eccentricity parameter \(d\) of SENSORS.md. The measure in actions is comparable to \(d\,dd\,dx\), and \(\partial_x\Omega\) is bounded above and below by positive constants. These follow from the global period and energy derivatives in \(s\) at fixed \(d\). For the problematic harmonics set \(\mu=-\nu/l\). On rays with a root strictly inside the occupied region close to the edge, \(V_l\) vanishes there for almost every such ray by the original phase norm. This assertion and division are justified since \(V_l\) has a square-integrable depth derivative in the edge collar with measure \(d\,dd\,dx\), by the bounded Cartesian chart derivative there and \(\|\nabla V\|_{L^2}\le C\). Apply one-sided Hardy on both sides of that root to control the unweighted quotient, hence also the integral weighted by \(p\). Use a collar twice as wide for the root test; on rays with root deeper still, the narrower collar has a uniformly separated denominator.

On the other rays \(\Omega_e(d)=\Omega(0,d)\ge\mu\); the remaining integral is bounded by a constant times
\[
 \int_{\Omega_e\ge\mu}\int_0^\epsilon
 \frac{x^{k-1}}{(x+\Omega_e(d)-\mu)^2}\,dx\,d\,dd .
\]
For \(k>2\) it is uniformly finite even at contact. For all \(k>1\) it is locally uniformly finite when \(\mu\) avoids endpoint and critical values of \(\Omega_e\). Indeed then all contacts are in finitely many interior intervals with derivative bounded away from zero. Change variables there to the edge frequency and integrate in it first, leaving at worst \(C\int_0^\epsilon x^{k-2}dx\). The function \(\Omega_e\) is analytic on \(0<d<1\), from the analytic interior stellar radial equation, the secant formula and the divided-difference integral. Both turns are strictly interior. Its critical values including endpoints are a compact countable set (for a constant function just one value), by analyticity and continuity up to the ends. Only finitely many harmonics meet the bounded frequency range of interest.

At every frequency where the natural norm bound holds, \(q\) solves the ordinary linearized equation and its odd part \(q_o\) satisfies
\[
 -\mathcal D^2 q_o-4\pi p w\int w q_o\,dv=(2\pi\nu)^2 q_o.
\]
Indeed \(2\pi i\nu B=4\pi\int vq_o\,dv\) by continuity, and eliminating the even part gives the displayed equation. The transport group is unitary on the weighted space; the velocity integral operator here is bounded symmetric by \(\int p w^2dv=\rho_*\). The equation and transport domain follow harmonic by harmonic from (1), giving orthogonality at distinct frequencies. On any compact region with uniform natural norm bounds there can be only finitely many distinct frequencies. Otherwise the bounded orthogonal odd parts tend weakly to zero, whereas the normalized densities converge strongly along a subsequence, so the current identity gives a nonzero weak limit of the fields, a contradiction. This proves the stated countability and finiteness properties. At exceptional edges we make no general upgrade to the natural norm.

## Passing from periodic solutions

Set \(A=\|\rho-\bar\rho\|_{t,x}>0\), using period rms, and
\[
 Q=(H_1-\bar H_1)/A,\qquad
 \eta=(\rho-\bar\rho)/A,\qquad B=(F-\bar F)/A .
\]
Estimate (2) of SENSORS.md on expanding time windows gives \(\|Q\|_2\le C\), independent of period. When periods are bounded the initial defining-function condition gives the uniform bound over one period as in HARDY.md, repeating the extensions. In the common normalized period coordinate, the velocity conversion from SENSORS.md gives \(\eta=\int m_*Q\,dv+o_{L^2}(1)\). The centered transport equation reads
\[
 (\partial_t+v\cdot\nabla_x+\bar F\cdot\nabla_v)Q
 =p_1 v\cdot B+o_{L^2}(1).
\]
Here \(t\) denotes physical time; the estimate follows by uniform convergence of \(\nabla_v H_1\) and \(\bar B=0\).

To exclude a zero-frequency limit we also need \(\|\Pi_* Q\|_2\) weakly small in an appropriate sense. For each smooth test \(\psi(H_{1,*},j)\), \(H_{1,*}=[b_*]_+^\ell\), the time function \(\int\psi(H_{1,*},j) Q\,dx\,dv\) tends to zero in period rms. Indeed the integral of the primitive in the first argument, vanishing at zero, evaluated at \(H_1,j\) is conserved. Subtract at two times and use the small error in the linear Taylor multiplier times the phase difference. Average in the second time and use \(\|Q\|_2\le C\). A countable dense list of such tests detects all invariant orbital averages in the stellar occupied set by strict monotonicity of the power.

If the normalized squared density mass outside a neighborhood of \(\mathcal S\) is bounded below, choose one positive index there, dividing all its Fourier coefficients by that density coefficient's spatial norm. It may be chosen with bounded phase norm and the two equation errors and all fixed test errors tending to zero. To see this, sample indices proportionally to squared density norm on the indicated set. The expected squared phase ratio is bounded, while expected squared error ratios tend to zero by Parseval, for any fixed finite test list. Use a slowly increasing list and Markov's inequality. Negative indices are conjugates. The single-frequency compactness argument after (1) applies to these normalized coefficients, since the bounded mean-force term is still a velocity divergence. Passing to a subsequence yields (1), with phase support from the shrinking energy collar, zero orbital average by the tests, and a frequency outside the prescribed open neighborhood. This is impossible.

For bounded periods only finitely many Fourier indices occur in a bounded neighborhood of the compact frequency set. Each coefficient of nonvanishing size is precompact by the same argument and yields (1) after normalization. The other indices have negligible squared sum by concentration. This proves all the claimed bounded-period assertions. An empty frequency set excludes the sequence altogether.

## Strengthening for bounded periods

In the bounded-period regime, along a convergent subsequence the normalized changing auxiliary laws \(Q\) also converge strongly in phase-time \(L^2\), together with their time derivatives. The normalized densities converge strongly with one time derivative, so the convergence holds uniformly in the unit time variable in spatial \(L^2\).

Here are the details. Use a common rectangular orbital chart by replacing \(s\) with its ratio \(y=s/s_{\max}(d)\) to the scale at the fixed buffered energy. All bounds on the derivative and the Jacobian persist with uniform constants. The chart maps and their scale derivatives converge on compact regular patches by the explicit turn formulas and finite-time flow convergence. The density convergence already proved implies strong field convergence for \(B\) in spatial \(H^1\) in integrated time by Poisson and the common box. Consider the normalized centered source of the transport equation in mean coordinates,
\[
 Z=-B\cdot\nabla_v H_1+\overline{B\cdot\nabla_v H_1}.
\]
The quantities \(y Z\) and \(\partial_y(y Z)\) converge strongly in the product measure of \(dy\), \(d\,dd\), angle and normalized time. Indeed the differentiated-source bounds of SENSORS.md first allow replacement of \(B\) by a fixed smooth radial approximation of its limit, at arbitrarily small uniform cost. The transported defining functions converge in \(C^2\) throughout a bounded period, so their positive \(\ell\)-powers converge with two derivatives in phase \(L^2\), uniformly in time, by the uniform shell estimate with exponent \(2\ell-4>-1\). Away from \(y=0\), bounded chart derivatives and measure equivalence allow smooth approximation of these limiting derivatives before composing with the varying charts. Near zero the central phase gradient bound and the extra \(y\) factor give a uniformly vanishing integral by the small velocity volume estimate in (H7). This proves the asserted convergence.

For each pair of Fourier indices with orbital index \(l\ne0\), the one-dimensional division operators on these sources converge strongly. At fixed \(d\), let \(z\) be the zero of the divisor \(A(y)=n/P+l\Omega(y,d)\), or the closest endpoint in frequency when no root exists. The relevant source coefficient \(f\) of \(yZ\) vanishes at \(z\). Then
\[
 \frac{f(y)}{A(y)}=\frac{y-z}{A(y)}
           \int_0^1 f'(z+u(y-z))\,du.
\]
The prefactor is bounded by \(C/|l|\), and both the chosen point and prefactor converge almost everywhere as the charts converge. The integral operator has \(L^2\) norm at most \(\int_0^1u^{-1/2}du=2\), so convergence follows by approximation by continuous derivatives. The estimate holds after multiplication by \(|l|\), hence the full Fourier tails cost only tails of the strongly convergent differentiated source by Parseval. The zero orbital modes are divided by \(n/P\) directly for \(n\ne0\); all temporal means are removed. This proves strong convergence of \(y Q\) and its angular derivative in the chart, and (4) of HARDY.md gives the same for the time derivative. Returning to physical phase variables preserves strong convergence by approximating by smooth functions supported on regular compact actions, using the uniformly equivalent Jacobians and local inverse-chart convergence. Temporal rescaling is harmless as the periods converge to a strictly positive limit.

Finally \(\partial_t\rho/A\) is the velocity integral of \(\partial_t Q\) times the positive-power conversion derivative, converging to \(m_*\) uniformly in position and time in velocity \(L^2\). The same shell argument used for (3) of HARDY.md proves this convergence. This gives the asserted density derivative bound and convergence. The one-dimensional Sobolev inequality in time implies the uniform conclusion.
