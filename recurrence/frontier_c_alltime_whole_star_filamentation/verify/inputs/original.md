# C3 · Angular momentum, the radial trace and the history of a prediction

Scratch proof for [contract line 3](../angle_time/notes/CONTRACT.md#L3). The positive implication sought is from an open launch class to a common future box and actual selection of one equilibrium force on each fixed launch. The negative alternative needs arbitrarily small launches with the common box and two unbounded time sequences on each orbit separated by a positive absolute fitted gap. [24A Corollary 8](../frontier_c_qualitative_cpos_mourre_dichotomy/paper/main.tex#L933) would give the gap from bounded late gradients of nonzero confined raw orbits. Part I attacks existence of those orbits. Part II gives a signed test on a single nonlinear history.

## I. A whole-star first-derivative estimate

**Claim, subject to the stated project inputs and proof review.** Fix the pure star at \(k=2\), a raw launch patch and a common compact future phase box as in [24A §1](../frontier_c_qualitative_cpos_mourre_dichotomy/paper/main.tex#L87). There are \(c,C>0\) and a Cartesian launch \(C^1\) threshold depending only on these choices and the linear estimates below. Every confined nonzero raw solution below that threshold satisfies
\[
 (1+\|\nabla f(t)\|_\infty)^2+(1+\|\nabla f(s)\|_\infty)^2
 \ \ge\ c\eta^{5/2}\,(t-s-C)_+,\qquad 0\le s<t.                 \tag{1}
\]
In particular the gradient goes to infinity on the full future. No retention, evolved height, modulus, quietness or gradient bound enters the threshold. Fixing \(s=0\) and then sending \(t\) to infinity keeps the data fixed. This rules out the bounded-gradient route to C-NEG in this class. It permits both force convergence and force recurrence with filamentation.

Use \(E=|v|^2/2+U_*(r)\), \(p=-\varphi'(E)\), \(f_*=\varphi(E)=a_*(e_c-E)_+^2\), \(h_0=f(0)-f_*\), \(\Pi h_0=0\), \(\eta^2=\int h_0^2/p\,dz\), \(A=U_f-U_*\), \(D=v\cdot\nabla_x-\nabla U_*\cdot\nabla_v\) and \(\|Z\|_{\mathcal H}=\|rZ'\|_{L^2(dr)}\). Here \(dz=dx\,dv\), \(\Delta U_f=4\pi\int f\,dv\) with zero potential at infinity. The initial perturbation has compact support on regular occupied stellar labels. Primes on spatial potentials denote radial derivatives. The raw hypotheses give the prescribed positivity, mass and centering.

**Inputs.** I use [24A Lemma 1](../frontier_c_qualitative_cpos_mourre_dichotomy/paper/main.tex#L168) including the static \(3/4\) gap, its [negative band argument](../frontier_c_qualitative_cpos_mourre_dichotomy/paper/main.tex#L595) and its [material parametrization](../frontier_c_qualitative_cpos_mourre_dichotomy/paper/main.tex#L372). For Part I the only dynamic spectral premise is [(R)](../frontier_c_infinite_echo_train_cneg/paper/main.tex#L86), absence of nonzero real spherical eigenfrequencies in the occupied generator domain in \(L^2(p^{-1}dz)\). The end of §4 proves (1) under this spectral premise. A shorter version and the history argument use the stronger flat observation estimate on the occupied band
\[
 \int_{\mathbb R}\|U_{L(t)v}\|_{\mathcal H}^2\,dt\le C\|v\|_{L^2(dz)}^2,
 \qquad \Pi v=0,\quad L(t)=\exp(t[-D-pDU_{(\cdot)}]).           \tag{2}
\]
This is the indicated part of [17A Lemma 3](../frontier_c_infinite_echo_train_cneg/paper/transfer.tex#L72) under (R) and the stated stellar estimates. Take the observation radius beyond the support. The perturbation mass is zero. The [radial exclusion manuscript](../radial_embedded_exclusion/paper/main.tex#L65) supplies the proposed (R) input at index two. I also use the period signs and profile inputs specified in §§1 and 5 below. These are provisional project inputs. No undressed long-time approximation or late phase derivative estimate is imported.

### 1. Two transverse frequency derivatives

Use \(j=|x\times v|=\sqrt\ell\), **integrate in \(dj\)**, and keep the actual \(2j\) factor in Poisson's equation. Write \(I,\theta\) for stellar radial action and angle, \(d\mu=dI\,d\theta/(2\pi)=dr\,dw/(2\pi)\) at fixed \(j>0\), \(w=x\cdot v/r\). Thus \(dz=8\pi^2j\,dr\,dw\,dj\) for spherical integrands. Use the continuous reflected radial limit at zero. Define
\[
 E=H_0(I,j),\quad \omega=H_{0,I},\quad
 b=-\omega_I,\quad v_1=-\omega_j,\quad
 L_0=I\omega-H_0,\quad d^a(E,j)=\Delta(E,j)/(2\pi).
\]
Here \(\Delta\) is the angle swept in a radial period \(T\). Let \(m(j)=I(e_c,j)\) on \(0\le j\le j_*\), the occupied range, and \(d(j)=d^a(e_c,j)=-m'(j)\). Work up to a fixed larger negative stellar ceiling, with slack. The box and smallness allow this by 24A. The required signs are
\[
 b,\ v_1\asymp1,\qquad
 v_1(x,j)\le d(j)b(x,j)\quad(0\le x\le m(j)),                 \tag{3}
\]
\[
 \int_{m(j)}^I [d(j)x b(x,j)-m(j)v_1(x,j)]\,dx
       \ \ge c(I-m(j))^2\quad(I>m(j)).                         \tag{4}
\]
The exterior **integrated** inequality matters even for arbitrarily small launches. The entire material support may enter the larger band.

Here are the geometric details. Use the [stellar period formula](../square/stellar_twist/paper/main.tex#L352) and [action derivatives](../square/stellar_twist/paper/main.tex#L621). In squared radius \(s\), the sign \((s\,2sU_*(\sqrt s))^{(4)}<0\) continues in the Newton exterior, by direct differentiation, and across the surface by regularity. Thus \(T_E\asymp1\) on the compact band by the positive integral formula, so \(b\asymp1\). For squared turns \(a<c\), the period has each turn derivative positive with a uniform margin by the divided difference formula of [24A §5](../frontier_c_qualitative_cpos_mourre_dichotomy/paper/main.tex#L615). At fixed \(I\), \(H_{0,j}=\omega d^a\) is the time mean of \(j/r^2\), between \(j/c\) and \(j/a\). Hence both turns increase with \(j\). Their derivatives have sum bounded above and below since \(2H_0\) is the first divided difference, with both partial derivatives bounded above and below, and \(1/2\le d^a\le1\). The lower angle bound follows from the [subtracted integral](../square/stellar_twist/paper/main.tex#L579) since the second difference decreases in its last node. For the upper bound, in azimuth the inverse radius satisfies \(u''+u=M_*(1/u)/j^2\) with enclosed mass \(M_*\). Its difference from the circular solution at the same \(j\) solves a scalar oscillator with coefficient at least one by monotonicity. Consecutive zeros are at distance at most \(\pi\) by the sine comparison, and there are two crossings per oscillation. Limits give the endpoint bounds. This proves the assertion on \(v_1\).

At fixed energy on the occupied band \(T_j\le0\) by the index-two [radial edge comparison](../radial_embedded_exclusion/paper/main.tex#L229). Mixed derivatives of action give \(\Delta_E=-T_j\). Thus \(d^a(E,j)\le d(j)\) inside and \(v_1=b d^a+\omega^2 T_j/(2\pi)\), proving (3).

For (4) use the Lane–Emden normalization of [the profile certificate](../radial_embedded_exclusion/paper/main.tex#L48) in which the central enthalpy is one. A change of length and velocity units scales \(I,j\) equally and all signs transfer. Section 5 proves, also beyond the occupied surface,
\[
 T_j(E,j)\le (2/9)j(E-e_c)T_E(E,j),\qquad e_c<E<0.           \tag{5}
\]
For \(E=H_0(I,j)\), the left side of (4) equals
\[
 \begin{aligned}
 &d(E-e_c)-[dI-m d^a(E,j)]\omega(I,j)\\
 &=\frac{\omega(I,j)}{2\pi}\int_{e_c}^E
       [d(u-e_c)T_E(u,j)-m T_j(u,j)]\,du .
 \end{aligned}
\]
This follows by integrating \(b=-\omega_I,\ v_1=-\partial_I H_{0,j}\). Since \(m\le j_*-j,\ d\ge1/2,\ j_*^2<9\) by the profile check, \(d-2mj/9\) has a strictly positive uniform margin. This proves (4).

We will use the representative bounds
\[
 |\partial_j (x,v)|\lesssim (I+j)^{-1/2},\qquad
 |\partial_I (x,v)|\lesssim I^{-1/2}                           \tag{6}
\]
at fixed angle modulo rotations. Indeed \(c\asymp I+j,\ c-a\asymp\sqrt{Ic}\). For these comparisons, \(j^2=acQ(0)\) with the second difference \(Q\asymp1\), and the largest squared radial speed is comparable to \((c-a)^2/c\) by evaluation at the midpoint and the factorization \((s-a)(c-s)Q(s)/s\). It equals twice the energy excess above the minimum, comparable to \(I\). At fixed \(j\), \(|a_I|\lesssim a/(c-a)\), \(|c_I|\lesssim c/(c-a)\) by the turn equations. At fixed \(I\) the two \(j\) derivatives are bounded as shown above. Start at pericenter using radius \(j/\sqrt{cQ(0)}\) and speed \(\sqrt{cQ(0)}\). Differentiate and flow for a bounded time with bounded period derivatives in \(I,j\). This gives (6), including the radial limit for \(\partial_I\).

### 2. A second material primitive

Use the sorted launch \(b_*=B(I,j)=R_{U_*}f(0)\). On \(0<y<m\) one has \(-B_y\asymp m-y,\ |B_j|\lesssim m-y\) by the unaltered quadratic profile off the enlarged launch patch and the graph construction on it. Set \(Y\) equal to the advected rank, \(Y=m\) in vacuum. Write \(H=H_0+A(t,r)\) in stellar coordinates. With material angle \(\alpha\) as in 24A, brackets denote probability averages over it. At fixed \(y,j\) use two centered primitives
\[
 S_\alpha=I\theta_\alpha-y,\qquad T_{1,\alpha}=Y_j,\qquad
 \langle S\rangle=\langle T_1\rangle=0,                       \tag{7}
\]
where \(Y_j\) is taken at fixed **stellar** \(I,\theta\). The first uses the regular area primitive \(\lambda=I\,d\theta\). For the second, differentiate the area of \(\{Y<y\}\) in the fixed stellar plane. It is always \(y\), so the coarea formula gives \(\langle Y_j\rangle=0\). Equivalently the initial graph has mean \(y\) independent of \(j\), and the evolution below preserves this zero. Pointwise on material labels, modulo angle constants,
\[
 S_t=I H_I-H,\qquad T_{1,t}=H_j .                             \tag{8}
\]
In fact \(\theta_\alpha=Y_I,\ I_\alpha=-Y_\theta\). Differentiating transport in \(j\) gives the material derivative of \(Y_j\) equal to \(H_{\theta j}Y_I-H_{Ij}Y_\theta=\partial_\alpha H_j\). This can also be obtained by differentiating the flow in a parameter, needing only initial first derivatives. The first identity is the area primitive calculation. On compact interior \(j\) ranges use canonical Cartesian polar coordinates \(\sqrt{2I}(\cos\theta,\sin\theta)\) near the bottom, as in [the preceding bridge §5.1](../work_c3_24a_infinite_time_bridge/PROOF.md#L369). The minimum for occupied \(j\) is inside the star. The regular coordinate construction depends smoothly on \(j>0\) and keeps the same pericenter convention. Both (7) and (8) extend across the center. No winding restriction is imposed on any \(j>0\) contour.

Put \(q(y)=(m-y)_+\), \(\chi=q^2,\ C(y,j)=-q^3/3\), so \(C_y=\chi,\ C_j=d\chi\) with the latter derivative holding \(y\) fixed. Define
\[
 Q_1=-\int_0^{j_*}\int_0^{m(j)}
          \chi(y,j)\langle T_1 S_\alpha\rangle\,dy\,dj .
\]
With \(K=1+\|\nabla f(t)\|_\infty\), (6) gives
\[
 |S_\alpha|\lesssim K/q(y),\qquad
 |Y_j|\lesssim K(1+(I+j)^{-1/2})/q(y).
\]
Indeed \(I|\theta_\alpha|=I|Y_I|\lesssim K\sqrt I/q(y)\) off the center, and the regular area form extends the product across it. The centered primitive has supremum bounded by \(2\pi\) times the mean absolute derivative. Thus \(|Q_1|\lesssim K^2\) by disintegration and integrability of \((I+j)^{-1/2}\) in \(d\mu\,dj\).

Here is the full derivative. Write \(L_H=I H_I-H\), and
\[
 F_H(I,\theta,y,j)=(2C(y,j)+y\chi(y,j))H_j-C_j(y,j)L_H .
\]
Then
\[
 Q_1'=\int [F_H(I,\theta,Y,j)-F_H(I,\theta,I,j)]\,d\mu\,dj
       -\left.\int[C(Y,j)-C(I,j)]L_H\,d\mu\right|_{j=0}.      \tag{9}
\]
Indeed (8) and integration in \(\alpha\) give the integrand
\(-\chi H_j(IY_I-Y)+\chi Y_j L_H\). Integrate the \(I\) derivative of \(C(Y,j)\) and its total \(j\) derivative by parts. The coefficient of \(C\) is
\(\partial_I(IH_j)-\partial_j L_H=2H_j\). Subtract the identical calculation with \(Y=I\), for which the undifferentiated expression is zero. The trace at \(j_*\) vanishes. This computation explains the use of \(dj\).

For justification, first work between two positive interior \(j\)'s. The zero extensions of the composites \(C(Y,j),\chi(Y,j)\) on vacuum are continuous, and \(C(Y,j)\) has vanishing first derivatives at the vacuum edge by the rank bounds. At \(I=0\) the factor \(I H_j\) kills the boundary term. One can truncate in \(I\) before integration by parts, after which the mixed derivatives cancel exactly. All undifferentiated terms are integrable by (6) and the bounds above, locally uniformly in time. To differentiate (7) one may first truncate material ranks away from their ends and use (8) before removing the truncations. For \(j\downarrow0\) the phase representatives converge to the reflected radial ones at \(I>0\), including their \(I\) derivative in the Cartesian representation at regular angles. The composite \(C\) converges by continuity of \(f,B\) and the inverse on positive levels. Dominated convergence gives the displayed trace, integrating in time first if needed. There is no assertion of a bounded \(Y_j\) at the vertex.

### 3. Positivity and the radial trace

Suppress \(j\). In (9) with \(H=H_0\), subtract from the bulk difference the integral from \(I\) to \(Y\) of \(\partial_y F_{H_0}(y,\theta,y,j)\), where the partial derivative is in the rank slot. This integrates to zero by equimeasurability of \(Y,I\) below \(m\), with constant continuation above \(m\). In particular vacuum holes are included. The resulting pointwise cost is
\[
 \int_I^Y\!\int_I^y
 \{3\chi(y)v_1(x)+\chi_y(y)[y v_1(x)-d x b(x)]\}\,dx\,dy .   \tag{10}
\]
Both integrals are oriented. For \(I\le m\) split the bracket as
\((y-x)v_1(x)+x(v_1(x)-db(x))\). The second part contributes nonnegatively by (3) and \(\chi_y\le0\). Integrating the first part by parts in \(y\) leaves
\[
 2\int_I^Y \chi(y)\!\int_I^y v_1(x)\,dx\,dy
      +\chi(Y)\!\int_I^Y (Y-x)v_1(x)\,dx .
\]
This is bounded below by \(c\,q_{\rm hi}^2(I-Y)^2\) with \(q_{\rm hi}=\max(q(I),q(Y))\), using the first half of the interval adjacent to \(I\) for \(Y>I\). For \(I>m\) the part \(x\le m\) gives the same estimate with \(I\) replaced by \(m\). For \(x>m\), reverse both integrals. The \(3\chi\) term is positive and the other term is at least
\(\int_Y^m(-\chi_y)\,dy\int_m^I(dxb-mv_1)\,dx\ge c\chi(Y)(I-m)^2\)
by (4). Write
\[
 N_1^2=\int q_{\rm hi}^2(I-Y)^2\,d\mu\,dj .
\]
The field part of the bulk difference costs at most \(CN_1\mathcal A\), where
\[
 \mathcal A=\|A'\|_\infty+\left(\int_0^\infty |A'(r)|^2\,dr/r\right)^{1/2}.
\]
Indeed both coefficient differences in \(F_H\) are at most \(Cq_{\rm hi}|I-Y|\). Use (6), square integrability of \((I+j)^{-1/2}\), and the common mass tail.

The radial trace in (9) has the adverse sign. Its free absolute value is
\[
 \int \int_I^Y \chi(y)[L_0(I)-L_0(y)]\,dy\,d\mu
 \ \lesssim \int \int_{[I,Y]} |I-y|(I+y)\chi(y)\,dy\,d\mu
 \quad (j=0).                                                  \tag{11}
\]
Here and below \([I,Y]\) without oriented limits denotes the unordered interval. The equality to the signed trace uses the same equimeasurability subtraction, and \(L_0'=-I b\).

On \(j=0\) use a second functional. The radial plane is the signed line phase plane modulo \((x_1,v_1)\mapsto(-x_1,-v_1)\). It has the reflected period and the reflected area action, half the action in the full signed plane. The origin is fixed by the actual spherical force. At launch all contours there are unperturbed. Consequently every positive contour with \(0<y<m(0)\) surrounds the origin once on the quotient at every finite time. Use
\[
 l(y)=y\chi(y,0),\quad Q_0=\int_0^{m(0)}
             l(y)\langle S(\theta_\alpha-1)\rangle\,dy,\quad
 N_0^2=\int_{j=0}\left[l(Y)(I-Y)^2+
                  \int_{[I,Y]} |I-y|l(y)\,dy\right]d\mu .
\]
The notation \(\int_{j=0}\) denotes the single trace. We have \(|Q_0|\lesssim K^2\) since \(|S|\lesssim K/q(y)\), \(|\theta_\alpha|\lesssim K/(q(y)\sqrt I)\), and \(I^{-1/2}\) is integrable in area. By [24A (3.7)–(3.8)](../frontier_c_qualitative_cpos_mourre_dichotomy/paper/main.tex#L431) the free derivative is at least \(cN_0^2\). These formulas apply rank by rank by winding and Stokes on the difference of disks. Both contain the center. Truncation in rank, followed by disintegration, justifies the endpoint limits as above.

In fact \(N_0^2\) controls
\[
 \int_{j=0}(I+Y)q_{\rm hi}^2(I-Y)^2\,d\mu .                   \tag{12}
\]
For \(I<Y\) use the subinterval from one quarter to one half of the way from \(I\) to \(Y\). For \(Y<I\) use \(l(Y)\) when \(Y\ge I/2\). If \(Y<I/2\) and \(Y\ge m/4\) this still works with the fixed upper bound on \(I\). Otherwise take \([Y+c_0 I,Y+2c_0 I]\) for a fixed small \(c_0\) with \(2c_0 I_{\max}\le m/4\). This proves (12), hence pays (11).

The field part of the trace costs \(CN_0\mathcal A\) by (12) and
\(|I A_I-A+A(0)|\lesssim\sqrt I\,\|A'\|_\infty\). The spatial constant cancels by equimeasurability. The \(Q_0\) field terms after Stokes have coefficients \(l(Y)-l(I)\) against \(A-A(0)\), and \(-l(Y)(I-Y)-\int_Y^I l\) against \(A_I\), as in [24A Theorem 3](../frontier_c_qualitative_cpos_mourre_dichotomy/paper/main.tex#L465). The first costs \(CN_0\mathcal A\) by (12), since \(|A-A(0)|\lesssim\sqrt I\,\|A'\|_\infty\) and \(|l(Y)-l(I)|\lesssim q_{\rm hi}|I-Y|\). The second coefficient is bounded in \(L^2(d\mu)\) by \(CN_0\), since \((\int_{[I,Y]}l)^2\le C\int_{[I,Y]}|I-y|l(y)\,dy\) for a bounded density. On the radial slice \(I\asymp r^2+w^2\) on the fixed compact band, so by (6)
\[
 \int_{j=0}|A_I|^2\,d\mu\le C\int |A'(r)|^2\,\frac{dr}{r}.
\]
All field errors thus have constants independent of any gradient.

Choose one sufficiently large fixed \(M_0\). With \(Q=Q_1+M_0 Q_0,\ N^2=N_1^2+N_0^2\) we have proved
\[
 |Q|\le CK^2,\qquad Q'\ge cN^2-C\mathcal A^2 .              \tag{13}
\]
In particular the longitudinal derivative in \(j\) has replaced the vanishing \(I^2\) weight of [the previous §5](../work_c3_24a_infinite_time_bridge/PROOF.md#L355). Its boundary term is paid on the actual radial slice. The stronger field norm in (13) requires a separate argument.

### 4. Absorption relative to the actual defect

Using the launch scale in place of \(N\) on the error side of (13) would leave an uncontrolled term. Write \(g=f-b_*\), \(B_0=U_{b_*}-U_*\), \(X=L^2(dr\,dw\,dj)\) on the band. Uniformly in time we have
\[
 \|g\|_X\le CN,\qquad N\ge c\eta^{5/4},\qquad
 \|B_0'\|_\infty+\|B_0'\|_{L^2(dr/r)}\le C\eta^{3/2}.          \tag{14}
\]
The first is immediate from the upper slope bound and \(N_1\). For the second, energy conservation, [24A (2.1)–(2.3)](../frontier_c_qualitative_cpos_mourre_dichotomy/paper/main.tex#L168) and the launch gap give
\[
 \int E(f-b_*)\,dz
 =\int E(f(0)-b_*)\,dz-\tfrac12\|U_{h_0}\|_{\mathcal H}^2
                           +\tfrac12\|A\|_{\mathcal H}^2\ge c\eta^2 .
\]
Subtract the zero integral of \(\int_I^Y H_0(y,j)B_y(y,j)\,dy\). The remainder costs at most a constant times the integral of \(\int_{[I,Y]} |I-y|q(y)\,dy\). On \(q_{\rm hi}\ge z\) this is paid by \(CN_1^2/z\). The same bound holds for \(I>m\), \(|I-Y|\ge z\), by integrating \(q\) only up to \(m\). Elsewhere with nonzero cost and \(q_{\rm hi}<z\) one has \(|I-m|\le z,\ |I-Y|\le z\), of volume \(O(z)\) with cost \(O(z^3)\) per point. Set \(z=c_0\sqrt\eta\) with \(c_0\) small to obtain the second bound.

For the last bound compute the mass inside each radius using the stellar orbit average \(k_r(I,j)=\Pi{\bf1}_{|x|\le r}\). It is uniformly \(1/2\)-Hölder in action on the enlarged regular launch patch. The orbit radius is Lipschitz there in action and the time spent in a strip of width \(a\) is \(O(\sqrt a)\) by simple turns. Compare \(b_*\) to \(f(0)\) against \(k_r\), which gives exactly the desired difference by \(\Pi h_0=0\). Integrate positive levels. For a level with launch boundary \(x+\Delta(\theta)\), the sorted boundary is \(x+\langle\Delta\rangle\). The constant \(k_r(x,j)\) cancels, leaving \(C\langle|\Delta|^{3/2}\rangle\). Integrate using \(|\Delta|\lesssim|h_0(x,\theta,j)|\) and bounded level Jacobian as in 24A Lemma 1. This gives \(O(\eta^{3/2})\). The field vanishes at small and large radii by the launch patch and mass, proving (14).

For any spherical input \(u\) on the box, radial Poisson gives
\[
 \|U_u'\|_{\infty,(0,a)}+\|U_u'\|_{L^2((0,a),dr/r)}
                  \le C\|{\bf1}_{r<a}u\|_X.                  \tag{15}
\]
Indeed
\(
 |U_u'(r)|\le Cr^{-2}\int_0^r s^{3/2} \|u(s,\cdot,\cdot)\|_{L^2(dw\,dj)}\,ds
\)
by Cauchy–Schwarz with \(j\le Cs\). The sup follows immediately. In \(dr/r\) this is convolution in log radius of \(s^{1/2}\|u(s)\|_2\) with \(e^{-2t}{\bf1}_{t\ge0}\). In particular \(\mathcal A\lesssim N\) at each time. For every fixed \(a>0\) the derivative map on \(r\ge a\) into continuous functions on the common radial ball is compact on the flat physical \(L^2(dz)\) ball by the enclosed mass formula. This gives, for each \(\epsilon>0\),
\[
 \|U_u'\|_{\infty,r\ge a}^2+\|U_u'\|^2_{L^2((a,\infty),dr/r)}
 \le \epsilon\|u\|_{L^2(dz)}^2+C_{\epsilon,a}\|U_u\|_{\mathcal H}^2 . \tag{16}
\]
Use compactness and contradiction on the unit ball, with the exterior tail determined by the enclosed mass.

**Central concentration on a unit.** On each full unit \(J\) and for any \(\epsilon>0\), for sufficiently small fixed \(a>0\) one has
\[
 \int_J \left(\|U_g'\|_{\infty,(0,a)}^2+
           \|U_g'\|^2_{L^2((0,a),dr/r)}\right)dt
                   \le\epsilon\int_J N^2\,dt .               \tag{17}
\]
For the part with \(|v|\le\sigma\), (15) has an extra factor \(\sigma^2\) in norm, by the velocity length \(2\sigma\) and \(j\le s\sigma\). For the other part use
\[
 (\partial_t+D_U)g=A'\partial_w b_*,\qquad
 D_U=w\partial_r+(j^2/r^3-U_f')\partial_w .
\]
The source has \(X\) norm at most \(CN\) by bounded \(\partial_w b_*\) and (14)–(15). The true flow preserves \(dr\,dw\,dj\). From a time of at most mean phase square on the unit, integrate both ways and square using Cauchy–Schwarz. The integral of the supremum of \(|g|^2\) along these unit trajectories against starting volume is at most \(C\int_J N^2\). Each trajectory spends at most \(C_\sigma a\) time in \(r<a,\ |v|>\sigma\). Partition the unit into \(O_\sigma(1)\) short pieces by the uniform acceleration bound. If a piece has such a visit, the velocity projected on its direction at the visit exceeds \(\sigma/2\) on that piece. The spatial projection traverses an interval of length \(2a\) at most once. Apply (15), first choosing \(\sigma\) small and then \(a\) small. This proves (17) uniformly over all units. No compactness of the pointwise central observation is needed.

**Moving normalization on long blocks.** For each \(\gamma>0\) there is a fixed integer \(L\), then a launch threshold, such that every block \(J\) of length \(L\) satisfies
\[
                 \int_J\mathcal A^2\,dt\le\gamma\int_J N^2\,dt .       \tag{18}
\]
By (14)–(17) it suffices to make the corresponding ratio for \(\|U_g\|_{\mathcal H}^2\) arbitrarily small. Fix \(L\) and translate any sequence of test blocks with launch errors tending to zero to \([0,L]\). Normalize by \(n=(L^{-1}\int_J N^2)^{1/2}>0\). For \(u=g/n\) the time mean \(X\) square is bounded. The preceding source and transport argument on length \(L\) gives \(\sup_J\|u\|_X\le C_L\). By (14) \(B_0/n\) is negligible in both field norms. Also \(\sup\|A\|_{\mathcal H}\lesssim\eta\) by stability.

Testing transport against smooth compact phase functions gives uniform equicontinuity of the flat pairings on this fixed block, since \(\|A'\|_\infty/n\le C_L\) by (14)–(15) and the phase derivative can be moved to the test. Thus pass to \(u\rightharpoonup v\) uniformly in time in the weak topology of physical \(L^2\). Compactness of the field map on the box gives strong uniform convergence \(A/n\to U_v\) in \(\mathcal H\). In the stellar equation for \(g/n\), the transport perturbation paired against a smooth test is \(O_L(\|A\|_{\mathcal H})\) after integration by parts. Also \(\partial_w b_*\to -p w\) uniformly by the raw graph construction. Hence \(v_t=-Dv-pD U_v\).

The limit is supported in the closed occupied band. On any fixed exterior energy margin the mass of \(g=f\) is \(O(\eta^2)\) by the convex defect of 24A Lemma 1, and \(\eta^2/n\to0\). For interior labels use conservation of joint integrals of height and \(j\) and the identical such integrals for \(b_*\). For any smooth function \(\Phi(f,j)\) vanishing at height zero with bounded second height derivative,
\[
 \left|\int \Phi_f(f_*,j) g\,dz\right|
       \lesssim_\Phi \|f-f_*\|_2^2+\|b_*-f_*\|_2^2=O(\eta^2).
\]
Interior label tests are obtained by the strictly monotone height law, so \(\Pi v=0\). Uniqueness of the flat linear equation follows by Duhamel with the bounded field perturbation. For the shorter proof using (2), by lower semicontinuity choose a time in this block with \(\|v\|_{L^2(dz)}\le C\) independent of \(L\). Apply (2) in both time directions from there. It follows that the limsup of the original field-square ratio is at most \(C/L\), with \(C\) independent of \(L\). This proves (18) by first choosing the tolerances in (16)–(17), then \(L\), and finally the launch threshold. The normalization works even if \(n/\eta\to0\).

Take \(\gamma\) small enough in (13). On each such full block \(Q(t+L)-Q(t)\ge c\int_t^{t+L}N^2\ge cL\eta^{5/2}\). The last fragment costs at most a fixed constant by bounded densities, fixed box and (13). Equivalently the bound valid for **every** pair is
\[
 K(s)^2+K(t)^2\ \ge\ c\eta^{5/2}(t-s)-C_L.                  \tag{19}
\]
Since \(K^2\ge1\), adjustment of \(c\) gives (1) even without a time subtraction. This is an indefinitely iterable inequality with a single launch threshold. In particular repeated bounded endpoint gradients are impossible, regardless of their intervening sizes.

**A qualitative argument using only (R) for the spectral step.** It suffices in (18) to integrate on the middle half of \(J\) on the left, keeping all of \(J\) on the right. Take \(L\) a multiple of four. Here is a proof independent of (2). This also identifies precisely the hypothesis needed to rule out normalized responses concentrated at the edge.

On the mean-free occupied subspace of \(X\) let \(\mathcal L=-D-pDU_{(\cdot)}\). The field term is bounded there by (15). There is no real-frequency eigenvector in this space. At zero, averaging gives \(u=-p(1-\Pi)U_u\), so the static gap gives zero. For a nonzero frequency it suffices to show membership in the energy domain in (R). One could use [7 v2 Theorem 32](../frontier_c_delayed_echo_closure_v2/paper/main.tex#L3288). Here is a direct verification with the stronger velocity measure used here.

Write \(Z=U_u\) and let \(n\ne0\) now be the harmonic index. By (6), (15) and the constant value of the spatial test at the circular point,
\[
 |Z_n(I,j)|\lesssim\sqrt I,\qquad
 |Z_n(I,j)-Z_n(I',j)|\lesssim |\sqrt I-\sqrt{I'}|.
\]
The equation gives \(|u_n|=p|n\omega Z_n|/|n\omega-\xi|\) a.e. Large harmonics have bounded ratios \(|n\omega/(n\omega-\xi)|\) so their energy norms sum by Parseval. For each remaining harmonic, consider the pole at \(\omega=\xi/n\). At an interior pole \(I_0\) the numerator vanishes for a.e. such \(j\) by flat integrability. By (3) the resulting energy integrand in \(dI\) is at most \(C/(I+I_0)\). Since \(I_0\gtrsim|\omega(0,j)-\xi/n|\) and \(-\omega_j(0,j)\gtrsim1\), the integrated logarithm is integrable in \(dj\). On the circular side without an interior pole, the bound \(CI/(I+|\omega(0,j)-\xi/n|)^2\) works. On the cutoff side it is \(Cq(I)/(q(I)+|\omega(m(j),j)-\xi/n|)^2\). Here the logarithm is integrable in \(j\,dj\), since the frequency at cutoff has strictly positive derivative with respect to \(j^2\) on the closed edge. Indeed the strict paired comparison at \(e=0\) in §5 gives strict negativity of \(T_{j^2}\) also at the radial endpoint by the paired formula. At the circular endpoint \(S(c)>0\) gives \(G'(c)>0\) by the integrating factor formula there (integrate \(2VtS/(3H^{8/3})\) to fourth order). Continuity follows from the same integral after removing the quotient at the double turn. This proves the energy norm assertion. The eigen-equation puts \(Du\) in the same space, so (R) applies.

Consequently for each \(\epsilon>0\), uniformly in real \(\xi\) and on the generator domain,
\[
 \|U_u\|_{\mathcal H}^2\le\epsilon\|u\|_X^2+
                C_\epsilon\|(i\xi-\mathcal L)u\|_X^2 .
\]
Otherwise take a sequence of unit vectors with residual tending to zero and fields bounded away from zero. For bounded frequencies a weak limit solves the eigen-equation by testing on the adjoint domain. For unbounded frequencies testing and dividing by frequency gives weak limit zero. Compactness of the field map from \(X\) through physical \(L^2\) contradicts either case.

The same normalized block limit \(v\) above has \(\int_J\|v\|_X^2\le CL\) by weak compactness in this stronger space and identification in physical phase space. It solves the equation in \(X\), by free Duhamel there and uniqueness in physical \(L^2\). Multiply by a smooth time cutoff supported inside \(J\), equal to one on its middle half, with derivative bounded by \(C/L\). Apply the last inequality to its time transform and use Plancherel. The residual is the transform of the cutoff derivative times \(v\). The Fourier-domain claim follows also by testing the weak equation on the adjoint domain, since the residual is in \(L^2_t X\). The resulting bound for the mean field square on the middle half is \(C\epsilon+C_\epsilon'/L^2\). Taking \(\epsilon\) small then \(L\) large yields the middle-half version of (18) by the same compactness argument, (16) and (17).

Tile the interior of \([s,t]\) by adjacent middle halves with their enlarged intervals still in \([s,t]\), leaving total uncovered length \(O(L)\). The enlarged intervals overlap at most twice a.e. Thus \(\int_s^t\mathcal A^2\le2\gamma\int_s^t N^2+C_L\), which gives (19) again. This proof of (1) uses the qualitative mode exclusion and stellar geometry. It requires no rate of linear decay.


### 5. Checking the exterior period inequality (5)

This section is specific to \(k=2\). Use \(s=r^2,\ e=E-e_c,\ Y_*(s)=e_c-U_*(\sqrt s),\ W=-2sY_*\), \(H=W''=(A_*+\rho)/2\), where \(A_*=U_*'(r)/r,\ \rho=(Y_*)_+^{7/2}\) in the units of the [profile code](../radial_embedded_exclusion/verify/profile_arb.py). Here \(H\) denotes curvature and primes differentiate in \(s\). In vacuum \(Y_*=M(1/r-1/R)\), \(R\) the surface and \(M\) the mass in these units. Use the provisional profile inputs \(H>0,\ H'<0\) and
\[
 S=5H'^2-3HH''
\]
positive through \(r=5.55\), then changing sign once to negative before \(5.8\), remaining negative to \(R\) and zero thereafter. These are the [index-two shape checks](../radial_embedded_exclusion/verify/profile_arb.py#L185). The following extra interval comparisons are in [check.py](check.py), using that same profile enclosure.

Let \(c\) be the squared radius at \(W'(c)=2e\), \(V=W(s)-W(c)-2e(s-c)\), \(t=V'(s)\), \(\xi=\operatorname{sgn}(t)\sqrt V\), \(s=z(\xi)\). Put
\[
 G=\frac{t^2-2VH}{t^3},\qquad
 G_\lambda=(1+\lambda s)G+2\lambda V/t^2,\qquad
 G(c)=-H'(c)/(3H(c)^2).
\]
Thus \(2G_\lambda=((1+\lambda z)z')'\) in \(\xi\), with removable center values. The radial period integrates \(z'(D u)\) against \(du/\sqrt{1-u^2}\), where \(D^2=2ec-W(c)-j^2\). Let \(B_T\) be the same integral with \(zz'\). Differentiating the integral of \(\sqrt{2es-W-j^2}\) between turns gives \(T_E=-2\partial_{j^2}B_T\). The turns can first be taken simple, using the sine substitution for subsequent derivatives. Hence \(T_j-j\lambda T_E=2j\partial_{j^2}(T+\lambda B_T)\) with \(\lambda\) held fixed. It suffices that \(G_\lambda\) at the right root of each paired \(V\) be at least its value at the left, by differentiating \(D\) and pairing \(u,-u\). We take \(\lambda=2e/9\), or zero if the unweighted comparison already works. This normalization of (5) is used only inside the unit-invariant sign test (4).

**Very small exterior excess.** Write \(e(r)=W'(r^2)/2\), \(C\) for the radius of the cutoff circle. For \(0\le e\le .004\), \(C\le\sqrt c\le4.97\). The identity
\[
 Z=t^4G'=6VH^2-2VtH'-3t^2H,\qquad
 (Z/H^{5/3})'=2VtS/(3H^{8/3})
\]
shows that \(G\) increases up to \(c\) and on the right has at most one turn from increasing to decreasing. The furthest possible right radius is \(R_e=M/(M/R-e)\). With arguments in squared radius, the interval checks give
\[
 G(6.25^2)>G(c),\qquad G(R_e^2)>G(4.1^2).
\]
For the latter, \(t=M/R_e,\ V=2c(Y_*(c)+e)\) at \(R_e^2\). A right radius at least \(6.25\) has paired left radius at most \(4.1\), since \(s(Y_*(s)+e)\) at \(4.1^2\) exceeds its value at \(6.25^2\) even for \(e=.004\). Comparing endpoints on the right proves the pairing for \(\lambda=0\). Thus \(T_j\le0\) here.

**Right branch for \(e\ge .004\).** We prove \(G_\lambda'\ge0\). With \(Z_\lambda=t^4G_\lambda'=(1+\lambda s)Z+3\lambda t(t^2-2VH)\),
\[
 Z_\lambda'-\frac{5H'}{3H}Z_\lambda=
 \frac{2Vt}{3H}\left[(1+\lambda s)S+
             \frac{3\lambda H'}{2V}(2VH-5t^2)\right].
\]
For \(t>0\), \(t^2-2VH\ge0\) by differentiation. The bracket is at least \((1+\lambda s)S-9\lambda HH'\), positive by the shape sign or the interval check at \(\lambda=1/1125\). Where \(S<0\), positivity at this value implies positivity for every larger \(\lambda\) by affinity. The integrating factor and \(Z_\lambda(c)=0\) give the claim.

**Left branch.** For \(e\le .026\), \(\sqrt c<5.55\), so \(G'\ge0\) on the left. Also \(G>0\) by \( (t^2-2VH)'=-2VH'\), so \(G_\lambda'=(1+\lambda s)G'+3\lambda G>0\). For larger \(e\) we give details to handle all centers, including those far out in vacuum.

Take \(p_0=W'(s)\) and \(g(p_0)=H(s)^{1/3}\) as a function of slope. Then
\[
 g'<0,\quad g'=\frac{H'}{3H^{5/3}},\quad
 \frac{g''}{-g'}=\frac{S}{3H^2H'} .
\]
For \(0\le u\le h=2e-p_0\) the estimate needed is
\[
 g(p_0+u)\le g(p_0)+g'(p_0)\frac{u}{1+B u},
 \qquad B=\frac{\lambda}{H(s)(1+\lambda s)} .                 \tag{20}
\]
For \(r\le4\) the stronger tangent estimate holds. Indeed \(-g'\) first increases and then decreases to its vacuum constant \((2/M)^{2/3}/2\), larger than \(-g'\) at \(4^2\) by the check. For \(r\ge4\), \(h<1/2\) by the joint bound \(2(M/R-e(4))<1/2\). The function \(H(s)(1+\lambda s)\) is decreasing there. In the interior, with \(z_1=\rho/A_*,\ z_2=7sA_*/(2Y_*)\), \(2sH'/H=(z_1-3-z_1z_2)/(1+z_1)\le-2\). Indeed \(z_2>7/2\) at \(r=4\), and its log derivative in log radius is \(z_1-1+2z_2/7>0\) while above that value. In vacuum use \(H=M/(2s^{3/2})\).

Use the following verified upper bounds \(L\) for \(g''/(-g')\) along this slope segment and lower bounds \(B_*\) for \(B\). Here \(e_0\) denotes the left endpoint of the row and \(\lambda_0=2e_0/9\).

| range of \(e\) | upper bound for \(\sqrt c\) | \(L\) | \(B_*\) |
|---|---|---|---|
| \([.026,.04]\) | \(6.1\) | .35 | \(\lambda_0/(H(16)(1+16\lambda_0))\) |
| \([.04,.05]\) | \(6.5\) | .56 | same formula |
| \([.05,M/R)\) | unrestricted | .84 | same formula |

Each row has \(1+B_*/2>\exp(L/4)\). Thus \(-g'(p_0+u)\ge -g'(p_0)e^{-Lu}\), and Jensen gives the mean of the exponential on \([0,u]\) at least \(e^{-Lu/2}\ge1/(1+B u)\) by convexity on \([0,1/2]\). This proves (20).

Now \(t=-h\) and \(V=\int_0^h(h-u)g(p_0+u)^{-3}\,du\) by the slope change of variables. Put \(a=-H'/(3H^2)\) at \(s\). Replace \(1+Bu\) on the right of (20) by \(1+Bh\), which enlarges that positive upper bound. Integrating the inverse cube of the resulting line gives
\[
 2V\ \ge\ \frac{h^2}{H(1-a h/(1+Bh))}.
\]
Consequently
\[
 \frac{G'}G=\frac{3H}{h}+\frac{H'}{H-h^2/(2V)}
               \ge -\frac{3\lambda}{1+\lambda s} .
\]
This is exactly the remaining sign for \(G_\lambda'\). The paired derivative argument proves (5). The interval checks only concern the one-variable profile inequalities, never a claim inferred from a time integration.


