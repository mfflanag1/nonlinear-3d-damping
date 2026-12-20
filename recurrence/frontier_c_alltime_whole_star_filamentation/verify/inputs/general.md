# C3 · Two time directions and a change of reference equilibrium

Working proof. All earlier project theorems used below are provisional. The open implication in [contract line 3](../angle_time/notes/CONTRACT.md#L3) is from an open launch set to actual selection of an equilibrium with one common future box. A negative answer needs arbitrarily small data sharing the box, each with a positive absolute fitted force gap between two sequences tending to infinity on that orbit. Part I rules out one proposed type of witness on larger launch classes. Part II tests the remaining infinite square cost branch. Neither proves the force alternative.

Use isolated spherical classical VP, \(U=U_f\), \(\Delta U_f=4\pi\int f\,dv\), potentials zero at infinity, \(O g=U_g\), \(\|Z\|=\|rZ'\|_{L^2(dr)}\), \((Og,Z)=-\int g Z\,dz\), \(\mathscr E(f)=\int |v|^2 f/2-\|U_f\|^2/2\) with phase measure \(dz\) understood. Put \(f_*=\varphi(E_*)=a_*(e_c-E_*)_+^k\), \(E_V=|v|^2/2+V(r)\), \(p=-\varphi'(E_*)\), \(j=|x\times v|\), \(w=x\cdot v/r\). Radial phase measure is \(8\pi^2 j\,dr\,dw\,dj\). The [previous C3 proof](../work_c3_global_filamentation_and_history/PROOF.md) is abbreviated C3. Use [24A](../frontier_c_qualitative_cpos_mourre_dichotomy/paper/main.tex#L168) for its static gap and elementary flow identities. (R) means no nonzero real eigenfrequency of the radial stellar linearization in the occupied \(L^2(p^{-1}dz)\) generator domain. See the provisional [two benchmark exclusions](../radial_embedded_exclusion/paper/main.tex#L65).

## I. Filamentation with an orbital mean

### 1. Launch classes and estimate

Fix the future box first. Take any spherical, equal-mass \(f_0=f_*+h_0\) with \(h_0\) supported on **any one fixed compact regular occupied stellar patch** as in 24A, bounded away from \(j=0\), the circular orbits and the cutoff. Take \(\delta=\|h_0\|_{C^1_{x,v}}\) small. No orbital mean condition is imposed unless stated. Raw means \(\Pi_* h_0=0\), with \(\Pi_Q\) the radial orbit average in \(Q\) and a star subscript indicating \(Q=U_*\). These data have connected positivity. Fix (R).

* For \(k=2\) the result covers the whole relative ball except stationary data. It also holds for \(k\) in a neighborhood of 2 with (R), for the fixed box, as specified below.
* For \(k=3/2\) it covers all raw data, and **all** nonstationary data on any such patch whose stellar turns avoid the radius of the cutoff circle. On arbitrary patches it also covers nonstationary data with \(\delta^4\le d\), where \(d\) is defined below. A further sufficient condition in place of the latter inequality is given in §5. The raw case has no lower bound relating the size to \(\delta\).

* A separate whole-star class at **both benchmarks** and near 2 consists of nonstationary small spherical canonical deformations of the entire star in the box, with no patch, mean or relative size restriction (§7).

Sort the heights at each \(j\) in area \(dr\,dw/(2\pi)\) and call the decreasing profile \(B(y,j)\). Define the fixed equilibrium
\[
 b=B(I_V(E_V,j),j),\qquad V=O b,\qquad
 d^2=\mathscr E(f_0)-\mathscr E(b).
 \tag{1}
\]
Here \(2\pi I_V\) is area below the energy on the radial plane. Use infinite action at nonnegative energy and zero height beyond the sorted support. This equilibrium is calculated from the launch. In general it differs from \(\Pi_{P_0}f_0\). We use it to remove the stationary part of the commutator. There is no prediction that the force tends to \(V\).

Put \(a=7/4\) near 2, \(a=9/8\) at \(3/2\), and
\[
 \nu=2+\frac{2(a+1-k)}{k+3}=\frac{2(a+4)}{k+3}.
\]
For \(k\) near 2 restrict to \(1.95\le k\le2.05\) and the geometric neighborhood of §2. There are fixed \(c,C>0\) and a launch threshold such that
\[
 K(s)^2+K(t)^2\ge c\,d^\nu(t-s)-C,\qquad
 K(t)=1+\|\nabla_{x,v}f(t)\|_\infty .                         \tag{2}
\]
This holds for every \(0\le s\le t\) if the future stays in the box. It holds through any prefix in the box with fixed forward slack, and with a change of \(c,C\) up to first exit (§6). For nonstationary data \(d>0\). On raw data \(d\asymp\eta=(\int h_0^2/p)^{1/2}\). The exponents on \(d\) in the eventual lower bound for \(K(t)/\sqrt t\) are \(23/20\) and \(41/36\), respectively.

### 2. Stellar geometry including the exterior at \(3/2\)

Use the C3 §§1,5 conventions. In any radial well under consideration write \(H(I,j)\) for inverse energy, \(\omega=H_I\), \(b_1=-\omega_I,\ v_1=-\omega_j\) at fixed complementary action, \(L=I\omega-H\). A subscript star denotes stellar values. Set \(m(j)=I_*(e_c,j)\), \(d_c(j)=-m'(j)\) for \(0\le j\le j_*\). Write \(d^a(E,j)=\Delta(E,j)/(2\pi)\) for apsidal fraction. Use a compact negative energy ceiling with slack, enlarged for the box as in [24A §5](../frontier_c_qualitative_cpos_mourre_dichotomy/paper/main.tex#L595). The stellar bounds needed, with \(x\) an action, are
\[
 \begin{split}
 b_{1*},v_{1*}&\asymp1,\qquad 1/2\le d_c\le1,\\
 d_c b_{1*}(x)-v_{1*}(x)&\ge c j \quad(0\le x\le m),\\
 \int_m^I (d_c x b_{1*}-m v_{1*})\,dx
    &\ge c[(I-m)^2+jm(I-m)]\quad(I>m).
 \end{split}                                                   \tag{3}
\]
The first line uses [stellar twist](../square/stellar_twist/paper/main.tex#L352) and C3 (3),(6). The [paired comparison](../radial_embedded_exclusion/paper/main.tex#L229) gives \(-T_{j^2}\ge c>0\) at fixed energy over the occupied triangle for both benchmarks. Indeed each noncollapsed pairing is strict, also at \(j=0\). At a circle the derivative is strictly negative by \(S>0\) at its center in the notation below, via the fourth-order limit of \(Z/t^4\). This includes the central limit. Continuity follows by the simple-turn substitution and the smooth interior circular expansion. Hence \(d^a_E=-T_j/(2\pi)\ge0\) and \(v_{1*}=b_{1*}d^a+\omega_*^2 T_j/(2\pi)\) give the second line.

For the exterior, C3 (5) at 2 and the argument below at \(3/2\) give
\(T_j\le \lambda_0 j(E-e_c) T_E\) with \(\lambda_0=2/9,2/7\) respectively, in central Lane–Emden units. The integral on the left of (3) equals
\[
 \frac{\omega_*(I,j)}{2\pi}\int_{e_c}^{H_*(I,j)}
     [d_c(u-e_c) T_E(u,j)-m T_j(u,j)]\,du .
\]
This follows by integrating the action derivatives and using \(I_E=T/(2\pi)\). Since \(m\le j_*-j,\ d_c\ge1/2\) and \(j_*^2<9,7\), respectively, the quadratic term has a strict margin. In a fixed strip above the cutoff \(-T_{j^2}\ge c\) by continuity. This adds the linear term for short intervals, while the quadratic term pays it on longer ones.

These strict margins persist near 2 on a fixed enlarged compact band. For detail, the regular central integral equation for the enthalpy and its ball average gives continuous dependence on \(k\) near zero by contraction on a small radius, also for the Taylor coefficients and their remainders by differentiation in squared radius. Away from zero use the ODE with \(y_+^{k+3/2}\), which depends continuously through two spatial derivatives. The surface is a simple zero. Hence the squared-radius profile \(2sU_*(\sqrt s)\) varies continuously in \(C^4\), smoothly on compact interior radii. On separated turns the simplex formula gives continuity of the two period derivatives, and at occupied circles use the even smooth circular expansion uniformly inside the star. The first line follows on the whole larger triangle also from the strict energy derivative integral and turn derivatives. Near the cutoff use the strict strip. Away from it use compactness and continuity of the exterior integral. No uniform spectral exclusion in \(k\) is inferred.

**Additional exterior check at \(k=3/2\).** Use precisely the change of slope and the identities in [C3 §5](../work_c3_global_filamentation_and_history/PROOF.md#L258), which are differentiation identities independent of the index. In this paragraph \(s=r^2,\ e=E-e_c,\ Y=e_c-U_*,\ W=-2sY,\ H=W''=(A+Y_+^3)/2,\ A=U_*'/r,\ S=5H'^2-3HH''\). Write \(R_*,M\) for radius and mass, \(e(r)=W'(r^2)/2\), \(e(\sqrt c)=e\), \(V_1=W(s)-W(c)-2e(s-c)\), \(t=V_1'\). With \(G=(t^2-2V_1 H)/t^3,\ G_\lambda=(1+\lambda s)G+2\lambda V_1/t^2\), the comparison sufficient for \(T_j\le j\lambda T_E\) is that the right value of \(G_\lambda\) exceed the left at each equal \(V_1>0\). Indeed in \(\xi=\operatorname{sgn}(t)\sqrt{V_1}\), \(2G_\lambda=\partial_\xi((1+\lambda s)\partial_\xi s)\). Differentiate the paired period with factor \(1+\lambda s\) in \(j^2\) holding \(\lambda\) fixed. The \(s\)-weighted period has \(j^2\) derivative \(-T_E/2\) by the two derivatives of the integral of \(\sqrt{2es-W-j^2}\) between the turns.

The prior profile enclosure plus [check.py](check.py) gives \(S>0\) through \(4.8\) in radius, then a single change to negative before the surface. Vacuum has \(S=0\). For \(0\le e\le .01\) one has \(\sqrt c<3.8\), and \(G((M/(M/R_*-e))^2)>G(c)=-H'(c)/(3H(c)^2)\). Since \((t^4G'/H^{5/3})'=2V_1tS/(3H^{8/3})\), the left side of the well has increasing \(G\) and the right at most one turn down. This proves the unweighted pairing.

For \(e\ge .01\) use \(\lambda=2e/7\). On the right branch C3's integrating factor for \(t^4G_\lambda'\) applies because \((350+s)S>9HH'\) where \(S<0\) by the check, and \(\lambda\ge1/350\). On the left \(G_\lambda'=(1+\lambda s)G'+3\lambda G\) is positive through centers of radius \(4.8\), covering \(e\le .08\). For larger \(e\), set \(p_0=W'(s)\), \(g(p_0)=H(s)^{1/3}\), \(B_1=\lambda/[H(s)(1+\lambda s)]\), \(h=2e-p_0\). It suffices that for \(0<u\le h\)
\[
 \frac1u\int_0^u -g'(p_0+v)\,dv\ \ge\ \frac{-g'(p_0)}{1+B_1u}.
\]
Indeed integrate \(g^{-3}\) with weight \(h-u\) as in C3 (20) to obtain \(G'/G\ge-3\lambda/(1+\lambda s)\).

Here \(-g'\) increases then decreases to \((2/M)^{2/3}/2\), as \(g''/(-g')=S/(3H^2H')\). For \(r\le3.6\) its value is below this limit. For \(r\ge3.6\), \(H(1+\lambda s)\) decreases by the log derivative calculation of C3 with \(3sA/Y>3\) in the interior. On \(3.6\le r\le4.3\), \(B_1>.60\). The integrand divided by \(-g'(p_0)\) is at least 1 for the first .055 of slope advance, then at least .90 throughout, by the values at \(4.3,4.8\) and in vacuum. For \(u\ge .055\), \((.90+.0055/u)(1+.60u)>1\) by the arithmetic-geometric mean. Beyond \(4.3\), \(h<1/2,\ g''/(-g')\le1.56\), and \(1+B_1/2>\exp(.39)\). Jensen's inequality and convexity of the exponential give the result on this last range. This proves (3) on the full band at the second benchmark.


### 3. Static construction and the size measured from it

The initial graph argument of [24A Lemma 1](../frontier_c_qualitative_cpos_mourre_dichotomy/paper/main.tex#L192) needs no zero mean for the graph or its \(C^1\) bounds. Thus \(B\) differs from \(B_*=\varphi(H_*)\) by \(O(\delta)\) in \(C^1\) only on an enlarged regular patch. With \(q(y)=(m-y)_+\),
\[
 -B_y\asymp q^{k-1},\qquad |B_j|\lesssim q^{k-1}.
\]
Extend by zero at and beyond \(m\). Each nonempty positive superlevel is a material disk and on the radial slice the initial contours surround the fixed origin.

Here is a construction of (1) giving the regularity needed below. For radial trial wells \(Q\) close to the star in \(C^{1,1}\), with the common tail outside a large ball, iterate \(Q\mapsto O[B(I_Q(E_Q,j),j)]\). The derivative of the lift along a segment of direction \(Z\) is
\[
  \frac{B_y}{\omega_Q}(I_Q,j)(Z-\Pi_Q Z).
\]
This is action differentiation under the area integral, valid a.e. on regular labels, and integrated along segments by the uniform period and supremum bounds. Circular points are null at each segment parameter. Equivalently, bounded action differences under constant potential shifts give absolute continuity first. The weight \(-B_y/\omega_Q\) tends uniformly to \(p\) at the same phase point as wells and launches tend to the star. This follows by action comparison, the turn integral with uniformly close curvature, and continuity of the stellar period through the endpoints. The support of each lift stays on a fixed negative band. The field derivative is a positive variance form of norm at most \(3/4+o(1)\) by the gap and [24A's two-flight bound](../frontier_c_qualitative_cpos_mourre_dichotomy/paper/main.tex#L1033) replacing \(\Pi_Q\) by \(\Pi_*\) on the test. Thus on a sufficiently small fixed \(C^{1,1}\) neighborhood this is a strict contraction in field norm. At the star its displacement is \(O(\delta)\). For invariance take field radius \(C_0\delta\), then use small uniform potential distance by interpolation and
\[
 \|B(I_Q,j)-f_*\|_\infty\le C(\delta+\|Q-U_*\|_\infty)
\]
from the two constant shifts. Poisson gives the required force Lipschitz bound. The closed class is complete by compactness in \(C^1\). At the fixed point the same interpolation as in 24A Lemma 9 gives \(C^{1,1}\) distance \(O(\delta)\). These estimates also hold uniformly on the iterates starting at the star, by the recurrence \(B_{n+1}\le C(\delta+B_n^{1/5}\delta^{4/5})\) for that distance.

Write \(s=r^2\), \(\mathcal P_Q(s)=2sQ(\sqrt s)\). We need
\[
 \|\mathcal P_V-\mathcal P_*\|_{C^3}=o(1),\quad
 \|V-U_*\|_{C^3(J)}=O_J(\delta),\quad
 \|V\|_{C^{3,1/2}(J)}\le C_J                                      \tag{4}
\]
on the larger squared-radius range in the first assertion and each compact positive annulus \(J\) in the last two. The first can be read in \(W^{3,\infty}\) with a continuous second derivative.

For the details let \(a_-,c_+\) be squared turns, \(Q_2(s)=\mathcal P_Q[a_-,c_+,s]\) the second divided difference. In addition to \(I_E=T/(2\pi)\), use [the subtracted apsidal integral](../square/stellar_twist/paper/main.tex#L579)
\[
 \frac{d_Q^a-1/2}{j}
 =\frac1{2\pi}\int_{a_-}^{c_+}
 \frac{Q_2(s)^{-1/2}-Q_2(0)^{-1/2}}{s}
 \frac{ds}{\sqrt{(s-a_-)(c_+-s)}} .
\]
In the energy and \(\ell=j^2\) law \(F_Q(E,\ell)=B(I_Q(E,j),j)\) the singular terms in \(\partial_\ell\) cancel. Off the patch its derivative is
\(\varphi'(H_*)\omega_*[d_*^a(H_*,j)-d_Q^a(E,j)]/(2j)\), with \(H_*=H_*(I_Q,j)\). On the patch the extra terms are \(O(\delta)\). Also \(\partial_E F_Q=\varphi'(E)+o(1)\) uniformly, where \(T_Q-T_*\) at common action is \(O(\delta)\) and the power derivative is uniformly continuous on the bounded range.

The **uniform** error at \(3/2\) can be \(O(\sqrt\delta)\) at the cutoff. In the density integral the bound is \(O(\delta)\). Indeed away from the \(C\delta\) energy strip the divided difference costs \(C\delta (e_c-E)^{-1/2}\) inside, and the strip has velocity volume \(O(\delta)\) by the bounded velocity cap in three dimensions. To compare periods at common action one can instead compare at common phase point. The turn displacement is \(O(\delta)\) there because at the fixed squared radius \(s_0\) of that point a perturbation of \(2Es-\mathcal P_Q(s)-j^2\) is \(O(\delta |s-s_0|)\). Alternatively at common action the derivative of a turn along a segment of wells is bounded by \(C\delta\) since the energy derivative is the orbit mean and the oscillation of the potential difference is \(O(\delta(c_+-a_-))\). The turn slopes are comparable with the gap. The bounds extend to circles by continuity.

For \(c_+\ge b_0>0\), the displayed apsidal quotient differs from the stellar one at common action by \(O_{b_0}(\delta)\). Where \(s\) is bounded below use the \(C^2\) bound on \(\mathcal P_Q-\mathcal P_*\). Near zero the outer node is separated and \(a_-\le s\). Differencing the two secant slopes with that outer node uses just two derivatives at the remaining nodes, also for the difference quotient in \(s\). The stellar integrand is Lipschitz in the nodes by \(C^4\). For \(c_+<b_0\) the same comparison costs \(C(\delta+\|\mathcal P_Q'''-\mathcal P_*'''\|_\infty)\) by the simplex formula. Differentiate the velocity integral for density at fixed velocity components in squared radius. Its two terms use \(\partial_E F_Q\,\partial_s Q(\sqrt s)\) and \(\partial_\ell F_Q |v_\perp|^2\). The second term on \(c_+<b_0\) has velocity volume \(O(b_0^{3/2})\) and \(|v|^2\lesssim b_0\). By \(2\mathcal P''=4\pi\rho+m_Q(r)/r^3\) and the ball average, the iteration satisfies
\[
 D_{n+1}\le o_{b_0}(1)+C b_0^{5/2}D_n,\qquad
 D_n=\|\mathcal P_{Q_n}'''-\mathcal P_*'''\|_\infty .
\]
The first summand tends to zero at fixed \(b_0\). Choose \(b_0\) small, iterate and pass the derivative bound weakly. On positive annuli only \(c_+\ge b_0\) is needed for suitably small \(b_0\), giving the linear estimate there. For the last assertion in (4) use the Abel formula of [MODULUS](../work_complexity_observability/MODULUS.md#L12). Extend \(F_V\) constantly below the circular energy for each \(\ell\) on a buffered interval and cut off farther below. One radial derivative of the density at fixed \(\ell\) uses the same Abel kernel against the bounded energy derivative of this extension, plus smooth prefactors. Its \(1/2\)-Hölder bound follows by the \(L^1\) translation estimate for the kernel. Poisson proves (4). These arguments apply first to the iterates or by a.e. differentiation, with bounded first label derivatives. No second launch derivatives are assumed.

For a confined time let \(D_f=\int E_V(f-b)\,dz\). The exact identity is
\[
 D_f=d^2+\tfrac12\|U-V\|^2,\qquad
 \|f-b\|_2^2\lesssim D_f,\qquad D_f\asymp d^2.                 \tag{5}
\]
Here is a justification including the support issue. On any fixed-box prefix the first-level proof in 24A Lemma 1 gives \(\|f-f_*\|_2+\|U-U_*\|=o(1)\) as \(\delta\to0\) even for nonzero mean. At a first convex defect level with square root much larger than \(\delta\), the initial Casimir errors divided by that root tend to zero, which is all the mean-free step needs. The initial convex defect is \(O(\delta^2)\) on the patch. The weak energy inequality and gap contradict such a level. The [finite escape argument](../frontier_c_qualitative_cpos_mourre_dichotomy/paper/main.tex#L595) then provides a common larger negative band in both wells at times with fixed forward slack, including launch on long prefixes. Shorter prefixes need only the launch assertion.

At fixed \(j\) take the convex height primitive whose derivative at \(B(y,j)>0\) is \(-H_V(y,j)\), continuing its slope at height zero and using the one-sided value at the top. For \(j\) outside the launch range both laws vanish. The primitive integrals agree by equimeasurability. Its second derivative is \(\omega_V/(-B_y)\ge c\) on positive levels, and the vacuum excess contributes a nonnegative linear term. This proves the flat bound. For the uniform comparison, along any sequence with \(D_f>0\), divide \(f-b\) by \(\sqrt{D_f}\) and pass weakly to \(u\). We have \(D_f\to0\) from the box and the first-level result. The fields converge strongly by compactness. Smooth height tests at the two equimeasurable laws give \(\Pi_*u=0\) in the occupied interior by Taylor expansion about \(b\). Exterior mass at fixed positive distance in energy from the cutoff is \(O(D_f)\). Convex lower semicontinuity gives \(\int |u|^2/p\le2\), first on compact occupied label rectangles. Test the supporting inequality at \(b+\sqrt{D_f}\psi\) there, using uniform convergence of the inverse slope derivative to \(1/p\), and exhaust. Thus \(\limsup\|U-V\|^2/D_f\le3/2\) by the gap. Energy expansion now proves (5), also at launch. If \(d=0\), \(f_0=b\). Conversely a stationary launch in this class is sorted in its own well since the disk superlevels must be nested circles there. It gives the same fixed point by uniqueness. For raw data the 24A launch sorting estimate gives the lower bound \(d^2\gtrsim\eta^2\) by minimizing the fixed-profile functional \(\|Q\|^2/2+\int H_Q B\,16\pi^3j\,dy\,dj\) at \(V\). Its derivative is \(Q-O[B(I_Q,j)]\) in the field pairing, so the contraction gives the minimum on the segment to the star. The upper bound follows by (5) at launch with the static displacement \(O(\delta\eta)\) in field norm from the contraction and 24A's raw sorted error, or by the same functional comparison.

A fact special to the patch hypothesis is needed only near the outer cutoff circle. On a fixed small annulus about its stellar radius,
\[
 \inf_{\lambda\in\mathbb R}\|V-U_*-\lambda\|_{L^2(dr)}\le C d .           \tag{6}
\]
Choose a small rectangle of positive low angular momenta untouched by the patch and interior energies such that both radial legs traverse the annulus at speeds bounded below. It exists since the cutoff circle is strictly inside the surface. At fixed \(E_V,j\) there \(b\) is constant and \(f_0=\varphi(E_V-(V-U_*))\) has inverse slope bounded on that interior height range. The \(dr\,dE_V\,dj\) density of phase volume is bounded below. Integrating the least constant error, or the double differences over the annulus, proves (6) from (5).


### 4. The commutator and the stronger weight

Use action-angle coordinates of \(V\), with pericenter convention, and \(d\mu=dr\,dw/(2\pi)=dI\,d\theta/(2\pi)\). On the support of either law let \(Y\) be the transported launch area rank, equal to \(m\) in vacuum, and set
\[
 Q_h=\max(q(I),q(Y)),\quad p_1=|I-Y|,\quad
 N_1^2=\int [Q_h^a p_1^2+jm\, Q_h^{a-1}p_1\min(p_1,Q_h)]\,d\mu\,dj . \tag{7}
\]
Terms with \(Q_h=0\) are zero. The \(jm\) is important. The same definition and proof work in the stellar chart for the separate raw argument below.

The chart bounds of C3 (6) persist. Indeed the partial turn derivatives of the period are positive and bounded by (4) and the simplex formula. The derivative in \(j\) at fixed action moves both turns forward with sum comparable to one by C3 §1. Thus \(v_1\asymp1,\ v_1-v_{1*}=o(1)\) uniformly. For the latter assertion, on separated turns compare the two derivatives of the turns directly. At coalescence use equality of the two limiting partial derivatives of the symmetric period and the sum of the turn derivatives from \(2H=\mathcal P_V[a_-,c_+]\). The apsidal fractions converge by the subtracted integral. One also has \(|x b_1(x)|\lesssim1\), since the fixed-\(j\) turn derivatives in action are \(O(c_+/(c_+-a_-))\) and \(c_+-a_-\asymp\sqrt{x c_+}\). The size of the period derivative in action times the size \(O(\sqrt{c_+})\) of the Cartesian velocity along the phase flow is \(O(x^{-1/2})\) on the box. The same pericenter initialization as in C3 gives
\[
 |\partial_I z|\lesssim I^{-1/2},\qquad
 |\partial_j z|\lesssim (I+j)^{-1/2}                          \tag{8}
\]
for representatives modulo rotations. On the radial slice \(b_1\asymp1\) by variation of the outer turn alone.

Here are details of the calculation to specify the dependence on regularity. In the material coordinates \(y,\alpha\) of [24A §3](../frontier_c_qualitative_cpos_mourre_dichotomy/paper/main.tex#L372), take centered periodic primitives \(S_\alpha=I\theta_\alpha-y,\ T_\alpha=Y_j\) at fixed \(I,\theta\) in the latter derivative. The first form is regular at the action origin. Area preservation and differentiation of disk area at fixed rank give zero means. Equivalently, for a contour \(z(y,\alpha,j)\) in canonical plane coordinates with area form \(\sigma=dI\wedge d\theta\),
\(Y_j=-\sigma(z_j,z_\alpha)\) when the parameter derivative is taken in that plane. Tangential relabelings do not affect the determinant, so the original launch angle may be held fixed to compute it. With \(\mathsf H=H+A\), \(A=U-V\), and \(L_{\mathsf H}=I\mathsf H_I-\mathsf H\),
\[
 S_t=L_{\mathsf H},\qquad T_t=\mathsf H_j
 \quad\text{modulo angle constants}.
\]
The first follows from the Lie derivative of \(I\,d\theta\). In the second the parameter derivative of the vector field gives \(\partial_\alpha\mathsf H_j\) after differentiation of the determinant. One may work away from the pole first. For each fixed interior \(j\) the potential on an annulus is \(C^{3,1/2}\). The polar construction of [the earlier bridge §5.1](../work_c3_24a_infinite_time_bridge/PROOF.md#L369) requires only a \(C^1\) chart here. In the Morse coordinate \(\operatorname{sgn}(r-r_c)\sqrt{2(V_{\rm eff}-V_{\min})}\) the area density is \(C^1\) with continuous parameter derivative near the minimum. This follows by factoring the squared distance using the integral of \(V_{\rm eff}''\), or Taylor expansion through degree three for the second derivative of the square root. Normalize its angular integral and rescale the radius by the positive square root of mean disk density. Angular correction is \(O(\sqrt I)\) with bounded radial derivative. The resulting Cartesian chart and inverse are \(C^1\) through zero, including the parameter. For the identities one can smooth the reference potential on compact positive annuli and pass the integrated identities for the **same physical material disks** by this \(C^1\) convergence. Only first derivatives of the charts remain. The actual Hamiltonian in each approximate chart is the full physical one.

Set \(\chi=q^a,\ C=-q^{a+1}/(a+1)\), so \(C_y=\chi,\ C_j=d_c\chi\). Define
\[
 \mathcal Q_1=-\int\chi(y)\langle T S_\alpha\rangle\,dy\,dj .
\]
As in C3 (9), its derivative is
\[
 \int[F_{\mathsf H}(Y)-F_{\mathsf H}(I)]\,d\mu\,dj
 -\int_{j=0}(C(Y)-C(I))L_{\mathsf H}\,d\mu,\qquad
 F_{\mathsf H}(y)=(2C+y\chi)\mathsf H_j-d_c\chi L_{\mathsf H}. \tag{9}
\]
Indeed before integration by parts it is \(-\chi \mathsf H_j(IY_I-Y)+\chi Y_j L_{\mathsf H}\). The mixed derivatives cancel by \(\partial_I(I\mathsf H_j)-\partial_j L_{\mathsf H}=2\mathsf H_j\). Subtract the identity labeling. At \(I=0\) the boundary multiplier is \(I\mathsf H_j\). At \(j_*\) the weight vanishes. Vacuum composites of \(C\) have vanishing first derivatives at the edge away from the coordinate singularities, since \(a>k-1\). Truncate first to interior \(j\) and positive ranks away from the ends when differentiating in time. After removing the rank truncations use (8) and the bounds below for integrability. At \(j=0\) the Cartesian representatives and their action derivatives converge at fixed positive action by the pericenter flow formula, and the inverse profile converges at positive heights. Dominated convergence gives the stated trace.

For the free bulk subtract the equimeasurable primitive with derivative \(\partial_y F_H(y)\) evaluated at action \(y\) and zero above \(m\). The cost is the oriented integral
\[
 \int_I^Y\int_I^y
 [3\chi(y)v_1(x)+\chi_y(y)(y v_1(x)-d_c x b_1(x))]\,dx\,dy . \tag{10}
\]
In the stellar case this pays \(cN_1^2\) after integration. For \(I\le m\) split \(yv_1=(y-x)v_1+xv_1\). Integrating the first piece by parts leaves \(2\int_I^Y\chi(y)\int_I^y v_1+\chi(Y)\int_I^Y(Y-x)v_1(x)dx\), paying \(c Q_h^a|I-Y|^2\). The other piece pays \(cj\int_{[I,Y]}q(y)^{a-1}|\int_I^y x\,dx|dy\) by (3). When \(Q_h<m/2\) all \(x\ge m/2\), yielding the second weight in (7), and otherwise the first suffices. If \(I>m\), split the inner integral at \(m\). The interior part works with \(m\) in place of \(I\). For the exterior part use \(y\le m\) and (3), paying \(c Q_h^a[(I-m)^2+jm(I-m)]\). The resulting exterior weight in (7) is
\[
  Q_h^a p_1^2+jm\,Q_h^a p_1 \qquad (I>m).                    \tag{11}
\]
This is paid since \(m-Y=Q_h\). This distinction also enters the energy estimate below.

For the boundary put \(l(y)=yq(y,0)^a\),
\[
 \mathcal Q_0=\int_{j=0}l(y)\langle S(\theta_\alpha-1)\rangle\,dy,\qquad
 N_0^2=\int_{j=0}\left[l(Y)|I-Y|^2+\int_{[I,Y]}|I-y|l(y)\,dy\right]d\mu .
\]
The origin is fixed on the signed radial plane, so all positive contours continue to surround it on the reflected quotient. [24A's winding calculation](../frontier_c_qualitative_cpos_mourre_dichotomy/paper/main.tex#L431) gives free derivative at least \(cN_0^2\). This pays the adverse free trace in (9), whose magnitude is at most \(C\int_{j=0}\int_{[I,Y]}|I-y|(I+y)q(y)^a\,dy\,d\mu\). Indeed \(N_0^2\) dominates \(\int_{j=0}(I+Y)Q_h^a|I-Y|^2 d\mu\) by the same subintervals as [C3 (12)](../work_c3_global_filamentation_and_history/PROOF.md#L149).

Set \(N^2=N_1^2+N_0^2,\ \mathcal Q=\mathcal Q_1+M_0\mathcal Q_0\) for a sufficiently large fixed \(M_0\), and \(\mathcal A=\|A'\|_\infty+\|A'\|_{L^2(dr/r)}\). We have
\[
 |\mathcal Q|\le C K^2,\qquad |\mathcal Q'_{\rm field}|\le C N\mathcal A . \tag{12}
\]
For the first bound \(|S_\alpha|+|S|\lesssim K q^{1-k}\), and \(|Y_j|\lesssim K q^{1-k}(1+(I+j)^{-1/2})\). Bound the centered primitive of \(Y_j\) by its angular \(L^1\) cost. On the radial slice the other factor costs \(1+Kq^{1-k}I^{-1/2}\). After disintegration the only extra weight is \(q(Y)^{a-2(k-1)}\), with exponent strictly larger than \(-1/2\). Hölder with an exponent slightly above 2 for that weight and the conjugate below 2 for the coordinate singularity suffices by rank preservation.

In (9) the two coefficient differences are \(O(Q_h^{a-1}|I-Y|)\). Divide by the square root of the first weight in (7),(11). The remaining square \(Q_h^{a-2}\) on \(Q_h>0\) is integrable by the two marginals since \(a>1\). The additional \(1/(I+j)\) from (8) occurs where \(q(I)\) is bounded below or \(I+j\) is bounded below. The radial trace uses \(I A_I-A+A(0)=O(\sqrt I\mathcal A)\). For \(\mathcal Q_0\), Stokes as in [C3 §3](../work_c3_global_filamentation_and_history/PROOF.md#L155) leaves \(l(Y)-l(I)\) against \(A-A(0)\) and a coefficient of size at most \(l(Y)|I-Y|+\int_{[I,Y]}l\) against \(A_I\). The former uses the same \(Q_h^{a-2}\) test, the latter has \(L^2\) norm \(O(N_0)\) by boundedness of \(l\) and \((\int_{[I,Y]}l)^2\lesssim\int_{[I,Y]}|I-y|l\). Use \(\|A_I\|_{2,j=0}\lesssim\|A'\|_{L^2(dr/r)}\) from \(I\asymp r^2+w^2\). Spatial constants cancel.


### 5. Moving the free comparison to \(V\)

Away from the endpoint \(j_*,I=0\), (10) still pays (7),(11). We give details as pointwise stability of \(T_E\) at every circle would require more smoothness.

For \(m\ge m_0>0\), near the cutoff \(x=m\) the turns are separated. There \(T_E\) stays positive and \(-T_{j^2}\) stays strictly positive on a uniform strip by (4) and the fixed-turn formula. The difference between \(d_V^a(H_V(m,j),j)\) and \(d_c(j)\) is \(o(1)j\) by the subtracted integral. Consequently \(d_c b_1-v_1\ge c j\) on this strip, using monotonicity of \(d_V^a\) on the inside and the bound \(C j |x-m|\) for its change on the outside. This also proves the exterior lower bound there, since \(d_c x b_1-mv_1=(x-m)d_c b_1+m(d_c b_1-v_1)\). Farther out use compactness and the stellar exterior bound. In the interior away from the strip, \(x(b_1-b_{1*})=o(1)\) uniformly. For separated turns this follows from (4), and as \(x\to0\) use \(x|b_1|\lesssim\sqrt{x c_+}\). Errors supported at \(x\) a fixed distance below \(m\) are absorbed by the first weight since on the interior triangle reaching those \(x\), \(Q_h\) is bounded below. The same argument works if \(m\) is small but \(I\) stays a fixed distance above \(m\), using the exterior integral and the interior cost estimate below or bounding the entire inner part by \(C q(Y)^a o(1)\) in error.

It remains to control the corner \(m,I\) both small, where \(j\asymp1\) and both turns are close to the stellar cutoff circle. Write \(D=\sqrt{\mathscr E(f_0)-\mathscr E(b)}=d\). Near index 2, (4),(6) give, after a constant shift of the well, on a slightly smaller annulus
\[
 \|\partial_r^i(V-U_*)\|_\infty\lesssim D^{(7-2i)/8},
 \qquad i=0,1,2 .
\]
Use Taylor expansion to order three with a \(C^{3,1/2}\) remainder on length \(D^{1/4}\), bounding the coefficients by the rescaled \(L^2\) norm and that remainder. The constant shift only changes the inverse energy by a constant.

The needed estimates, at common action \(x\), are
\[
 |x(b_1-b_{1*})|\le C D^{3/8},\qquad
 |L-L_*|\le C(D^{7/8}+D^{3/4} x^{1/4}) .                    \tag{13}
\]
For verification put \(h=c_+-a_-\asymp\sqrt{x}\). Along the interpolation between the wells the two turns move by \(O(\min(D^{5/8},D^{7/8}/h))\), by the oscillation formula in §3. The relative change of the gap is \(O(D^{3/8})\) because in the two turn velocities the terms from a linear potential difference in squared radius agree to leading order. Here are the details. The orbit mean of squared radius differs from the midpoint by \(O(h^2)\) by the arcsine average with weight \(Q_2^{-1/2}\) of bounded first derivative. In the two numerators \(\langle V-U_*\rangle-(V-U_*)(s_\pm)\) the leading terms are \(\mp h\,\partial_s(V-U_*)/2\) at the midpoint, with errors \(O(D^{3/8}h^2)\). The derivatives of the effective potential at the turns in squared radius are \(\pm h\) times a common positive factor up to \(O(h^2)\). This proves the assertion.

At fixed turns the difference of \(Q_2\)'s is \(O(D^{3/8})\) and the difference of their turn derivatives at fixed normalized position is \(O(D^{3/8}/h)\) by integration by parts against the triangular kernel of [24A §5](../frontier_c_qualitative_cpos_mourre_dichotomy/paper/main.tex#L651). For either endpoint the differentiated kernel has bounded integral after multiplication by \(h\), uniformly in the normalized position. The stellar function is smooth here. Changing turns costs \(O(D^{5/8})\) in the stellar period and its turn derivatives. The two derivatives of the turns in action are \(\pm 2s_\pm\omega/(h Q_2(s_\pm))\), with the lower one negative. Their relative changes are \(O(D^{3/8})\) by the preceding estimates. The chain rule gives the first estimate of (13). For the second, at fixed turns the secant defect of the difference profile at normalized position \(u\) gives
\[
 |\Delta Q_2|\lesssim
 \min(D^{5/8}/h,\ D^{7/8}/(h^2 u(1-u))).
\]
Integrating the minimum against the arcsine density costs \(C D^{3/4}h^{-3/2}\), by splitting at \(D^{1/4}/h\) near either end, or using the first bound if that split is large. Changing turns costs at most \(C D^{7/8}/h\) in the stellar period. Multiply by \(x\) and use the inverse-energy supremum comparison to obtain (13).

To apply (13), compare (10) to its stellar value. The \(v_1\) error costs \(o(1)\) times (7),(11) since \(y\le m,\ j\asymp1\). In the \(b_1\) error the inner integral is a difference of \(L-L_*\). Put \(p_1=|I-Y|\). On \(I\le m\) the error is bounded by
\(C Q_h^{a-1}p_1^2 D^{3/8}\), absorbed for \(m\ge C_1 D^{3/8}\). On \(I>m\) it is bounded by \(C Q_h^a p_1 D^{3/8}\), absorbed if \(m+p_1\ge C_1 D^{3/8}\). Take \(C_1\) sufficiently large. In the remaining rectangle \(I,m\lesssim z=D^{3/8}\) use the primitive bound \(C D^{27/32}\) from (13). The error is at most \(C Q_h^{a-1} p_1 D^{27/32}\) on either side. Pay part of \(Q_h^a p_1^2\). The integrated remainder is at most
\[
 C D^{27/16}\int_{I,m\lesssim z,\ Q_h>0} Q_h^{a-2}\,d\mu\,dj
 \le C D^{27/16} z^a=C D^{75/32}=o(D^\nu).                  \tag{14}
\]
The integral uses the two marginals and \(dm\asymp-dj\) in absolute value. Here \(\nu\le (23/2)/4.95<75/32\). This is why control in a norm weaker than four potential derivatives suffices.

**Patches whose turns miss the cutoff-circle radius.** At \(3/2\) there is a way to avoid a size restriction even for arbitrary means. Suppose that on the compact stellar label patch neither turn equals the radius of the cutoff circle. Crossing its annulus is allowed. The property holds with a buffer on a slightly larger patch. In this case \(V-U_*\) tends to zero in \(C^4\) on a small annulus about the circle. Hence \(b_1\to b_{1*}\) uniformly even at these circles, by the symmetric period formula. More explicitly, the two endpoint partial derivatives of the period have difference equal to the turn gap times a continuous expression in the second derivatives of the simplex average. This cancels the singularity in the opposite turn velocities in §5. Now \(d_c b_1-v_1\) has a fixed positive lower bound throughout this corner by (3) and \(j\asymp1\). The proof applies without (14).

To prove the regularity, split the density into the contribution of \(B-B_*\) and that of \(B_*\), both lifted in \(V\). In the first change variables to \(E,j\). The radial dependence in the integral lies only in \(r^{-2}\) and the Abel kernel of \(E-V(r)-j^2/(2r^2)\), with support separated from its singularity by the turn hypothesis and uniform convergence of the turns. Thus the first contribution is \(O(\delta)\) in \(C^2\).

For the second use fixed \(w,j\) and factor \(r^{-2}\). Set \(E=w^2/2+V(r)+j^2/(2r^2),\ x=I_V(E,j)\). The second radial derivative of the integrand apart from the prefactor is
\[
 B_{*yy}(x,j)(I_E E_r)^2+
 B_{*y}(x,j)(I_{EE} E_r^2+I_E E_{rr}).
\]
On this annulus \(|I_{EE}|\lesssim 1+x^{-1/2}\) by the turn bounds, and \(|E_r|\lesssim\sqrt x\) near the bottom by uniform positive curvature. The last two terms are bounded. The possible singularity of the first is at worst \(C(m-x)^{-1/2}\) inside the cutoff. For each \(j\) its \(w\) integral is uniformly bounded by comparison with \((H_V(m,j)-V(r)-j^2/(2r^2)-w^2/2)^{-1/2}\) on the positive part. The derivatives hold weakly as well, by integrating on the positive intervals and using \(B_{*y}=0\) at the edge. For continuity and uniform convergence take any converging sequence of radii and wells tending to the stellar well. For almost every \(j\) the limiting velocity cap is strictly positive or the orbit range misses that radius strictly. Indeed at the star the cutoff energy is constant. For a fixed nearby well the same null-set fact holds since \(j\mapsto H_V(m,j)-V(r)-j^2/(2r^2)\) has derivative \(\omega_V(d_V^a-d_c)-j/r^2<0\) for \(j>0\) by §3 at \(m\) (there the outer turn is bounded below). Scale \(w\) by its cap and use the integrable arcsine majorant, then integrate in \(j\). At simple turns convergence of \(I_{EE}\) follows from (4), and the bottom points are null. This proves uniform convergence of the density through two derivatives and the claimed result by Poisson.

At \(3/2\) for the remaining nonraw assertion, use instead \(|x(b_1-b_{1*})|\lesssim \delta\sqrt{x}\) on that annulus. To see this, in the differentiated simplex formula at fixed turns use the \(C^3\) bound \(O(\delta)\) from (4). The relative turn-gap change and the turn changes are \(O(\delta)\) by the same midpoint argument. The period turn derivatives are bounded, their changes \(O(\delta)\), proving the assertion. The error can now be absorbed outside \(m,I\lesssim C_1\delta^2\) by the same comparison, since \(m+p_1\gtrsim\max(m,I)\) in the exterior. Inside, use the derivative bound directly. Integrating costs \(O((\delta^2)^{a+4})=o(d^\nu)\) for \(d\ge\delta^4\). More generally it suffices that \(\|V-U_*-\lambda\|_{C^3(J)}\le C d^{1/4}\) for some constant shift on a fixed annulus about the cutoff circle, with any prescribed \(C\). In particular this allows arbitrarily large stationary components relative to \(d\) when their field there vanishes.

For **raw** \(3/2\) use the original stellar chart throughout (7)–(12), with \(b^\circ=B(I_*,j)\) in place of \(b\) and \(A=U-U_*\). There is no change-of-period error. [C3 (14)](../work_c3_global_filamentation_and_history/PROOF.md#L183) gives \(\|O b^\circ-U_*\|_{\mathcal A}\lesssim\eta^{3/2}\), where the norm means the two force terms of (12). Its proof uses only the simple-turn patch, the zero launch mean and the regular slope there. The energy lower bound is \(\int E_*(f-b^\circ)\gtrsim\eta^2\) by 24A's launch gap. We retain the notation \(b,V\) for the chart lift and reference well in the next section, using this replacement only for that raw argument.


### 6. Absorption on every translate

First \(N^2\gtrsim d^\nu\). In the order cost \(\int E_V(f-b)\), subtract the equimeasurable primitive with derivative \(H_V(y)B_y(y)\). The remaining integrand is bounded by \(C Q_h^{k-1}p_1^2\) inside and \(C Q_h^k p_1\) outside. Physically integrate with \(j\,dj\). For \(m\ge z\), either cost with its \(j\) is bounded by \(C z^{k-a-1}\) times (7),(11), using \(a\le k<a+1\). For \(m<z\), Cauchy–Schwarz against \(Q_h^{a/2}p_1\) costs \(C N z^{k+1-a/2}\). Indeed \(p_1\le Q_h\) inside and positive \(Q_h\) there requires \(I\le m\), while outside \(Y<m\). These pieces have combined measure \(O(z^2)\) by the two marginals. Thus
\[
 d^2\lesssim z^{k-a-1}N^2+N z^{k+1-a/2},\qquad z=d^{2/(k+3)} .          \tag{15}
\]
Each term gives the asserted power. In particular (14) is absorbable and for the raw replacement the static field error is \(o(N)\) uniformly. We have
\[
 |\mathcal Q|\le CK^2,\qquad \mathcal Q'\ge cN^2-C\mathcal A^2.           \tag{16}
\]

Set \(\beta=0\) near 2 and \(\beta=1/8\) at \(3/2\), \(W_j=(jm)^\beta\). With \(g=f-b\), \(X=L^2(W_j\,dr\,dw\,dj)\) on \(0<j<j_*\), we have \(\|g\|_X\le CN\). Near 2 use \(a\le2k-2\). At \(3/2\) use \(Q_h^\beta(Q_h+jm)\ge (jm)^\beta Q_h\), and for \(I>m\) minimize (11) at \(p_1=Q_h\) to pay \(W_j Q_h^3\). The field is compact from the bounded-box \(X\) ball to \(\mathcal H\) and to continuous forces away from zero. Indeed the enclosed mass tests have bounded dual norms and uniform continuity in the radius because \(j^2/W_j\) is integrable. Near zero
\[
 |(Og)'(r)|\le C r^{-\beta/2}\|{\bf1}_{r'<r}g\|_X ,                  \tag{17}
\]
by integrating \(j^2/W_j\) up to \(C r'\) in the ball formula. This suffices for compactness in \(\mathcal H\). The stronger central norm in (16) requires time integration.

On a unit interval \(J\) the source in
\[
 (\partial_t+D_U)g=A'\partial_w b
\]
has \(X\) norm bounded by \(CN\) at each time. Indeed \(\partial_w b\) is bounded, the small-\(r\) velocity fiber has \(W_j\) integral \(O(r^{1+\beta})\), and (17) applies, with the negligible static error in the raw case. The actual flow preserves the weighted volume. Starting at a time of at most mean square and integrating in both directions shows that the integral in starting volume of \(\sup_J |g|^2\) along these trajectories is at most \(C\int_J N^2\).

For a shell \(r\in[l/2,l]\) with \(l\) small, split the enclosed source at speed \(\sigma=l^{1/4}\). The squared **supremum on the shell** from the slow part costs \(C l^{-\beta}\sigma^{4-\beta}N^2\) by (17) with the shorter velocity fiber. For the fast part the time integral of the squared supremum costs \(C l^{-\beta}l\sigma^{-2}\int_J N^2\). A particle spends \(O(l/\sigma^2)\) in \(r<l,\ |v|>\sigma\) on a unit. To see this, divide the unit into \(O(1/\sigma)\) pieces and on a piece with a visit use the projection on the visiting velocity direction and the bounded acceleration. Both powers of \(l\) are positive. Summing dyadically makes the central contribution to the time integral of \(\mathcal A^2\) an arbitrarily small multiple of \(\int_J N^2\), up to the negligible static error. On \(r\ge l\) compactness gives a bound \(\epsilon\|g\|_X^2+C_{\epsilon,l}\|Og\|^2\) for the squared strong force norms, by contradiction on the unit ball.

For completeness we give the spectral and limiting details with this weight. On the occupied mean-free subspace of \(X\) put \(\mathcal L=-D_*-pD_*O\). The perturbation is bounded by (17). At eigenfrequency zero the equation implies \(u=-p(1-\Pi_*)Ou\) by averaging, so the gap applies. At nonzero frequency \(\xi\), set \(Z=Ou\). For each fixed \(j>0\) the nonconstant harmonics satisfy
\[
 |u_n|=p|n\omega_* Z_n|/|n\omega_*-\xi|,\qquad
 |Z_n(I)-Z_n(I')|\le C j^{-\beta/2}|\sqrt I-\sqrt{I'}| .
\]
The second inequality is (8),(17) and \(r\ge c j\) on that slice. At \(I=0\), \(Z_n=0\). Large harmonics have bounded ratios and sum in the energy norm by Parseval. For a remaining harmonic an interior pole \(I_0\) has zero numerator by local square integrability for a.e. such \(j\). The energy integrand in \(dI\) costs \(Cj^{-\beta}/(I+I_0)\) by the stellar twist. The logarithm integrates in \(j^{1-\beta}dj\) since \(-\partial_j\omega_*(0,j)\gtrsim1\). The same log estimate works if the nearest end is the circle, using \(I/(I+|\omega_*(0,j)-\xi/n|)^2\). For the other end put \(s_0=|\omega_*(m,j)-\xi/n|\). The bound after action integration is \(Cj^{-\beta}(1+s_0^{-1/2})\), by integrating \(q^{k-1}/(q+s_0)^2\) with \(k\ge3/2\). The cutoff frequency has strictly positive derivative in \(j^2\) by §2. Even at \(s_0\asymp j^2\) the physical weight \(j\,dj\) suffices. Thus \(u,D_*u\) are in the occupied energy space and (R) excludes the mode.

Compactness now gives, for every \(\epsilon>0\), uniformly in real \(\xi\) on the generator domain,
\[
 \|O u\|^2\le\epsilon\|u\|_X^2+C_\epsilon\|(i\xi-\mathcal L)u\|_X^2.
\]
Otherwise a weak limit of unit approximate eigenvectors with nonvanishing fields would give a mode at bounded frequency or zero vector at unbounded frequency, by testing on the adjoint domain.

Translate hypothetical violating blocks of a fixed length \(L_1\) to \([0,L_1]\) along launches tending to zero. Normalize \(g\) by \(n_1=(L_1^{-1}\int N^2)^{1/2}\gtrsim d^{\nu/2}\). The unit argument on this fixed length gives \(\sup\|g/n_1\|_X\le C_{L_1}\). Smooth tests on compact interior \(j\) ranges are equicontinuous in time by the source bound and integration by parts. They are dense as dual tests, so extract a uniform weak limit \(u\), with strong uniform field convergence \(A/n_1\to Ou\). No comparable bound on a late phase derivative is needed. The limit solves \(u_t=\mathcal L u\) since on each interior \(j\) range the change in the transport force tends uniformly to zero and \(\partial_w b\to-pw\) uniformly. The weak equation determines the free Duhamel equation there and hence on the full weighted space by exhaustion and boundedness of the source.

The limit vanishes outside the occupied band by the exterior mass bound in (5) or 24A for the raw version, since \(d^2/n_1\to0\). For the mean, expand conserved joint height tests about \(b\) with error \(O(\|g\|_2^2)=O(d^2)\) on the physical box. The raw replacement uses 24A stability and its sorted estimate. Divide by \(n_1\) and use convergence of the test derivatives to those at \(f_*\), first on interior \(j\) intervals. The strict height law gives \(\Pi_* u=0\). Also \(\int\|u\|_X^2\le C L_1\) with \(C\) independent of length. Multiply by a smooth cutoff supported inside the block equal to one on its middle half, with derivative bounded by \(C/L_1\). Apply the last frequency estimate to the time transform. The residual is the transform of the cutoff derivative times \(u\), also by testing on the adjoint domain. Plancherel bounds the mean field square on the middle half by \(C\epsilon+C_\epsilon'/L_1^2\).

It follows by the central and exterior estimates, first choosing their tolerances, then \(\epsilon,L_1\) and then the launch threshold, that **every** such block has \(\int_{\rm middle}\mathcal A^2\le\gamma\int_{\rm block}N^2\) for prescribed small \(\gamma\). Tile the interior of any \([s,t]\) by these middle halves. The full blocks overlap at most twice a.e. Bounded density pays \(O(L_1)\) for the two end pieces. Integrate (16) and use (15) to obtain (2). On a box prefix lacking final slack, end the argument a fixed escape time earlier. Over that final fragment the equation for \(\nabla f\) in Cartesian coordinates and the radial bounded-density Hessian give \(K(t-\tau)\le e^{C\tau} K(t)\) for fixed \(\tau\). Short intervals are absorbed by the constant. Thus, fixed box first, either there is a finite exit or the full-future estimate holds. This gives no proof of confinement.

### 7. A whole-star class and limits of the proof

Let \(f_0=f_*\circ\Phi^{-1}\) in the box, small in Cartesian phase \(C^1\) about the star, where \(\Phi\) is a \(C^1\) symplectic diffeomorphism commuting with rotations and preserving angular momentum. This includes the maps of smooth spherical Hamiltonians. No patch hypothesis is needed. At fixed \(j>0\) the map descends to a diffeomorphism of the radial half-plane preserving \(dr\,dw\) by the phase volume formula, rotation equivariance and preservation of \(j\). Equivalently take representatives \(x=r e_1,\ v=w e_1+(j/r)e_2\) and disintegrate. The descended maps are \(C^1\) in \(j>0\). On the signed radial plane rotation equivariance preserves the plane and gives odd symmetry, and restriction of the symplectic form gives area preservation. Thus the origin is fixed there. The transported stellar superlevels are disks and the winding used in §4 is preserved. The material coordinates are supplied simply by transporting the stellar ones, including on the radial quotient. At positive \(j\) the integrals use area coordinates with no assumption that the transported circles are graphs.

Consequently \(B=B_*\) exactly and we may take \(b=f_*, V=U_*\). The convex defect at launch equals \(\int E_*(f_0-f_*)\) by equality of all height integrals and tends to zero in the box. The first-level argument for (5) uses exact Casimir equality here. Equivalently, at any sequence of vanishing positive defects the weak limit and gap proof in §3 gives \(d^2\ge cD_f\). A first crossing of a small fixed level is therefore impossible for sufficiently small launches by energy conservation and continuity. This gives (5) and \(d>0\) unless \(f_0=f_*\). Use §§2,4,6 directly with no changed-period error. A stationary small launch in this class equals the star by the sorted fixed-point argument or (2). No derivative bound for the generating map enters the constants in (2).

For example \(f_0(x,v)=f_*(x,v-\epsilon x)\) has \(d^2=\epsilon^2\int |x|^2 f_*\,dz/2>0\) and current \(\epsilon x\rho_*\). The stellar orbital mean of the perturbation cannot vanish since the integral against \(E_*\) is strictly positive. The data have a connected positivity set with compact closure. No future box is asserted for this example.

The same argument also permits composing any of the turn-separated patch launches of §5 with such a deformation, provided the resulting launch and the original one are sufficiently small. The sorted law is unchanged. Use the \(C^4\) argument there at either benchmark (at 2 the second height derivative is merely bounded at the edge). Neither (6) nor any relation of \(d\) to the sizes is used. For (5) the initial joint Casimir errors are those of the undeformed patch data, and the initial stellar defect tends to zero. Choose a first defect level tending to zero sufficiently slowly to dominate both. For a stationary member the disk argument in §3 identifies the same equilibrium.

A relative ball of arbitrary means on a fixed patch is smaller than the full phase \(C^1\) ball. The latter need not have disk superlevels. For example on an interior range of \(j\)'s perturb the circular maximum on each plane by \(-C\epsilon^2\zeta(I_*/\epsilon^2)\) times a smooth \(j\) cutoff equal to one on a subinterval. Take \(\zeta(0)=1\), zero from 1 onwards, nonnegative and smooth, and \(C\) larger than the maximum local drop per unit action. The action is smooth and quadratic in distance to the circular minimum, so the Cartesian \(C^1\) change is \(O(\epsilon)\). A disjoint smooth bump of mass \(O(\epsilon^4)\) restores mass. All changes are interior. The original positivity set persists, but at intermediate heights a full ring surrounds an excluded center. If desired add a smaller odd bump away from this construction with nonzero ordinary current to ensure nonstationarity. Changing the reference well cannot turn an annulus into a disk by a diffeomorphism.

For \(k\ge5/2\) [stellar twist Theorem 2](../square/stellar_twist/paper/main.tex#L178) gives \(T_{j^2}>0\) near the outer circle. At fixed \(j<j_*\) there with \(m>0\), \(v_{1*}-d_c b_{1*}>0\) at the edge. The diagonal coefficient in (10) for any pure power \(a>0\) is then negative sufficiently close to \(m\) since the adverse term of order \(m q^{a-1}\) beats \(q^a\). More generally for an arbitrary smooth weight vanishing at the cutoff, the diagonal sign needed for a pointwise proof is
\[
 (3\chi+x\chi_x)v_{1*}-x\chi_j b_{1*}\ge0
 \quad\Longleftrightarrow\quad
 \left.\frac{d}{dj}(x^3\chi(x,j))\right|_{\omega_*}\le0 .
\]
Here use a primitive \(C_y=\chi\) in (9), with \(C_j\) replacing \(d_c\chi\), and \(dx/dj=-v_{1*}/b_{1*}\). A constant-frequency arc entering the occupied region through that edge starts at zero weight. It cannot acquire positive weight there. This obstructs a much larger class of pointwise arguments even with (R). It is no counterexample to filamentation.


