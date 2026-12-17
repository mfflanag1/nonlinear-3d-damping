# A power beyond the inverse-amplitude time for regular eccentric halos

Draft extension of HALO.md. Take its exterior launch class with the extra hypothesis of a **fixed Gevrey-2 bound** on the halo, \(\|\partial^m h\|_\infty\le C_0^{m+1}(m!)^2\) for all orders. For some \(\alpha>0\), possibly very small, its damping and comparison statements hold through
\[
                        T=\epsilon^{-1-\alpha}.
\]
No assumption on late regularity of the solution is made. A connected extension with stretched exponentially small launch errors is given below. This remains a finite-time theorem.

The new task is to make the finite Picard approximation in HALO.md accurate to \(\exp(-c\epsilon^{-\beta})\) for some fixed \(\beta>0\), despite the derivative losses. We use the angle advance of the comparison orbit as independent time. In particular, differentiation in the frequency of that orbit will never hit a rapidly advancing angle.

## Norms and counting

For a large integer budget \(D\) set
\[
 H=D^{80},\quad J=D^{200},\quad \lambda=D^{-2},\quad
 U_i=H^i(i!)^2,\quad \mu=D^{-12}/H .
\]
Write an input radial acceleration in addition to Kepler as \(P=P_\infty(r)+P_d(t,r)\). The norm \(\|P\|_b\) for \(b\le D\) bounds the radial derivatives of \(P_\infty\) through order \(b\) after division by \(U_i\). For \(P_d\) its defining bounds are
\[
 |\partial_r^a(\lambda t\partial_t)^c P_d|\le
    \|P\|_b U_{a+c} J^p (1+t)^{-p},
                    \qquad a+c+p\le b . \tag{1}
\]
Use the fixed enlarged annulus in HALO.md. Constants independent of \(D,b\) may depend on the margins and fixed launch bound. Write \(\mathscr P\) for a factor bounded by \(C D^C\) with fixed \(C\). Products of such factors are used only a bounded number of times, apart from the explicitly counted Picard iteration.

Derivatives are ordinary coordinate derivatives tested on independent unit vectors in the indicated norm frozen at the point. For (1) the coordinates are \((r,\lambda^{-1}\log t)\) with the sum norm, giving exactly the multilinear version of the mixed bounds. We use the following elementary counting facts.

* Two families bounded by \(A U_i,B U_i\) have product bounded by \(3AB U_i\), since \(\sum_j {i\choose j}^{-1}\le3\). An analytic function on a fixed neighborhood of the range of a map whose positive derivatives are bounded by \(\kappa U_i\), \(D\kappa\ll1\), has positive derivatives bounded by \(C\kappa U_i\). For \(k\) nonempty derivative groups of sizes \(j_1,\dots,j_k\), the ordered partition factor is \(i!/(k!\prod j_l!)\). After division by \(U_i\) the analytic estimate \(C^{k+1}k!\) leaves at most \(C^{k+1}\kappa^k\) per ordered composition. There are at most \(D^{k-1}\) compositions. In particular terms with \(k\ge2\) cost at most \(CD\kappa^2 U_i\).
* For an outer function bounded by \(A U_i\), an inner map with first derivative norm \(\le1+C D^{-2}\) and higher derivatives \(\le D^{-8}H^{-1}U_j\) gives composition bounds \(C A U_i\). Indeed the factorial ratio for each ordered composition is \(k!\prod j_l!/i!\le1\). Each nonsingleton group costs \(D^{-8}\) after the powers of \(H\) cancel. With \(m\) such groups there are at most \(D^{2m}\) choices for their positions and sizes, as the total determines the number of singletons. Singleton costs multiply to at most \((1+C D^{-2})^D\). An extra undifferentiated weight on all outer derivatives can be retained at the image point.
* A fixed extra derivative costs at most \(HD^2\) where available. For a first variation in the input, \((f\circ G)^{\cdot}=\dot f\circ G+(Df\circ G)\dot G\). Only the unvaried inner map needs the near-isometry in the second rule. A fixed number of derivative and weight losses costs a polynomial.

## Kepler geometry

Write \(x=\log\omega\), \(a=\exp(-2x/3)\), and prescribe starting radius \(a(1-e)\), frequency \(\exp x\). Determine squared angular momentum \(L\) by requiring the first outer turn at angle \(\pi\). This equation is transverse near Kepler since at fixed pericentre the Kepler energy is affine in \(L\) with positive slope, the period derivative in energy is positive, and the outer acceleration is nonzero. Work on compact enlarged strips away from \(e=0,1\). Use the tangent norm
\[
 |(\dot x,\dot e,\dot\theta)|_z
   =|\dot x|/\lambda+a\sqrt{\dot e^2+e^2\dot\theta^2/(1-e^2)}. \tag{2}
\]
Its restriction to the last two variables is the transverse norm. In Kepler with eccentric anomaly \(u\), \(\theta=u-e\sin u\), \(R=a(1-e\cos u)\), the transverse differential is
\[
 dR=a\frac{(e-\cos u)de+e\sin u\,d\theta}{1-e\cos u}.
\]
Its dual norm is exactly one because \((e-\cos u)^2+(1-e^2)\sin^2u=(1-e\cos u)^2\). At an intermediate angle \(v\theta\), \(0\le v\le1\), replace \(d\theta\) by \(v d\theta\); the norm is at most one. Keeping the leading constant here avoids a loss exponential in the differentiation order per Picard step.

Hereafter take inputs satisfying \(\|P\|_b\le\delta_D=D^{-C_*}\), where the fixed exponent \(C_*\) is sufficiently large. Polynomial factors below do not depend on \(C_*\).

## Uniform static charts

For the static orbit map \(G=(R,w,L)\) of Kepler plus \(P_\infty\) we have
\[
 \|D^iG\|\le\mu U_i\quad(2\le i\le b),\qquad
 \|D^i\dot G\|\le\mathscr P\|\dot P\|_b U_i\quad(0\le i\le b-2).
 \tag{3}
\]
The unscaled first derivatives are bounded. The transverse dual norm of the radial evaluation differs from one by \(O(D^{-3})\), with upper bound \(1+O(D^{-3})\) at intermediate radii. These first-order assertions follow from the preceding identities and finite-time flow estimates since the input is polynomially small even after a fixed number of derivatives.

For the higher estimates write the radial ODE on \(0\le v\le1\) with right side
\[
       \theta e^{-x}(w,L/R^3-1/R^2+P_\infty(R)),
\]
starting point \((a(1-e),0)\). First use terminal angle \(\pi\) for shooting, then use the determined \(L\) for any general angle on a bounded lift. Differentiate at order \(i\ge2\), leaving all terms linear in the highest unknown derivatives on the left, including \(D^iL\). The first variation with inhomogeneity and outer condition has a bounded inverse on the bounded interval by variation of constants and division by the nonzero shooting derivative. The bound is independent of order since this linear operator is the same for each list of directions. Analytic remainders divided by \(U_i\) cost \(O(D/H^2)\) by the first rule with \(\kappa=C/H\) on lower jets. The terms from \(P_\infty\) cost \(O(\delta_D)\) by the second rule for intermediate radii, omitting the highest unknown derivative already on the left. The \(x\)-direction costs only \(O(\lambda)\) for a unit vector. Products with the analytic coefficients preserve these bounds. Analytic initial data cost \(O(H^{-2})\) for orders at least two. This closes the induction since \(D/H^2+\delta_D=o(\mu)\). For general angles the already determined derivatives of \(L\) have the same stronger \(O(D/H^2+\delta_D)U_i\) bounds.

For a first variation solve the linearized shooting and flow equations with forcing involving \(\dot P_\infty(R)\). Its derivatives cost \(O(\|\dot P\|_b U_i)\) by the composition rule. Positive derivatives of the linear coefficients divided by \(U_i\) cost \(O(H^{-1}+\delta_D HD^2)\) by the same rules on \(P_\infty'\). Terms where one or more derivatives hit coefficients are therefore absorbed in the supremum of the normalized lower variation bounds by the product rule. This proves (3).

Fixed angular translations \(\theta=\xi+\tau\) preserve (2). Use bounded local lifts at each evaluation. The measure in \((x,e,\theta)\) has a smooth positive factor \(J_0(x,e)\) independent of angle by static invariance. It and the entries of the inverse differential of \(G\) have bounded low derivatives and positive-order bounds \(C D^{-8} U_i\) through order \(b-1\): a derivative consumed in (3) costs \(\mu HD^2=D^{-10}\), unscaling the single \(x\) column costs \(D^2\), and inversion is analytic on a nonsingular compact range. First variations divided by \(U_i\) cost \(\mathscr P\|\dot P\|_b\) through order \(b-4\).

## Fast time

In the static chart write the transported unit launch as
\[
 H[P](t,G(x,e,\theta))
       =h_P(\tau,x,e,\xi),\qquad \tau=t e^x,\quad \xi=\theta-\tau .
\]
This is the same physical transport as in HALO.md. At fixed \(\tau\) the equation is
\[
 (\partial_\tau+A\cdot\nabla_z)h_P=0,\qquad z=(x,e,\xi),
 \quad
 A=\frac{P_d(\tau e^{-x},R)}{e^x+\tau x_w P_d(\tau e^{-x},R)}
       (x_w,e_w,\theta_w-\tau x_w), \tag{4}
\]
with all static functions evaluated at \((x,e,\xi+\tau)\). This follows by differentiating in physical \(w\) at fixed \(t,r,L\) and using the static streaming derivative. The denominator stays uniformly positive by (1). The initial profile is \(h\circ G\). The compact support stays strictly inside the enlarged chart by integrating the small coefficient; all estimates use fixed margins between that support, its reachable neighborhood and the edges of the chart.

For \(i+p\le b-6\), (4) satisfies
\[
 \|D^i A\|\le \mathscr P\delta_D U_i J^p(1+\tau e^{-x})^{-p},
 \qquad
 \|D^i\dot A\|\le \mathscr P\|\dot P\|_b U_i J^p(1+\tau e^{-x})^{-p}. \tag{5}
\]
Indeed the inner map for (1) is \((R,\lambda^{-1}(\log\tau-x))\). The \(x\) component of a unit direction adds \(1+O(\lambda)\) per unit of scaled length, and the transverse component adds at most \(1+O(D^{-3})\); (2) is a sum. Higher derivatives use (3). The second counting rule therefore applies. Factors \(\tau\) consume one weight each, at polynomial cost. The reciprocal denominator with unweighted bounds for its argument has uniformly bounded normalized derivatives by the first rule. Assign the decay weight to the numerator, including when varying the reciprocal. The time argument itself is independent of the varied input.

Consequently there is a terminal profile \(h_{P,\infty}\) with the following estimates, for \(i+p\le b-12\):
\[
 \begin{split}
 \|D^i h_P\|+\|D^i h_{P,\infty}\|&\le C U_i,\\
 \|D^i(h_P(\tau)-h_{P,\infty})\|
 &\le\mathscr P U_i J^p(1+\tau e^{-x})^{-p}.
 \end{split} \tag{6}
\]
Their first input variations satisfy the same estimates multiplied by \(\mathscr P\|\dot P\|_b\). To verify the uniform constants, the launch composition satisfies \(C U_i\) by the first counting argument with \(\kappa=C/H\), since the extra outer factorial in the Gevrey bound still leaves ratio \(k!\prod j_l!/i!\le1\). Differentiate the transport equation at fixed \(\tau\) along its characteristics. In order \(i\) the differentiated source is a sum with \(j\ge1\) derivatives on \(A\) times \(i-j+1\) on the law. With derivatives normalized by \(U_i\), its size is bounded by
\[
 \mathscr P\delta_D(1+\tau)^{-2}
             \max_{m\le i}\sup_z \|D^m h_P\|/U_m
\]
by (5), the product rule and one derivative cost. The changing norm (2) along a characteristic costs at most \(C i|A|\) times the same quantity, by comparing the norm of fixed vectors on short subintervals. Thus Gronwall is uniform. The variation equation has the extra source \(-\dot A\cdot\nabla h_P\) with a single derivative loss, bounded by the same integrable estimate with \(\delta_D\) replaced by \(\|\dot P\|_b\) times a uniform bound. One may first use the unweighted estimates through orders \(b-8\) and \(b-9\), respectively. Finally integrate \(\partial_\tau h_P=-A\cdot\nabla h_P\) at **fixed** \(z\) with weight \(p+2\) in (5), putting all the weight on the coefficient. This proves the tail estimates including their variations. No comparison of two comparable but different times raised to the power \(p\) is used.

## Differentiation at the projection

Up to a fixed factor and multiplication by \(1/r^2\), the projected density is
\[
 \int dx\,de\,d\xi\;
 \delta(r-R(x,e,\xi+\tau)) J_0(x,e) h_P(\tau,x,e,\xi),
               \qquad \tau=t e^x . \tag{7}
\]
Here \(\delta\) under the integral means a Dirac measure. The velocity projection is bounded in sup norm for bounded amplitudes: the transverse gradient of \(R\) is uniformly nonzero, and the transverse level integrals have uniformly bounded mass by finitely many shifted charts. We integrate only over a fixed compact parameter set.

For derivatives of (7) use \(dx=d\tau/\tau\) at fixed \(t>0\), so \(x=\log(\tau/t)\). Let \(V\) be the transverse metric gradient of \(R\) divided by its squared transverse norm, and put \(L_r f=\operatorname{div}_{e,\xi}(Vf)\). Thus \(V R=1\) and \(|V|_z\le1+C D^{-3}\). Under the delta integral, radial differentiation acts by \(L_r\) and \(\lambda t\partial_t\) by
\[
                  L_t f=-\lambda\partial_x f+\lambda L_r(R_x f).
\]
All parameter differentiations here keep \(\tau\) fixed. These identities follow by integration by parts in the transverse variables; one may regularize the delta or use submersion charts. They iterate with the same operators. Apply them first without the factor \(r^{-2}\), which has ordinary analytic derivative bounds.

For either operator \(W\cdot\nabla+d_0\), the leading vector has norm \(\le1+C D^{-2}\) in (2). For \(j\ge1\), the vector derivatives have norm at most \(C D^{-7}U_j\), and the scalar coefficients through nonnegative orders have bound \(C D^{-7} U_{j+1}\). Indeed \(V\) is an analytic algebraic function of metric parameters and transverse first derivatives on a compact nondegenerate set; use (3) and the first counting rule, with the possible unscaled \(x\) cost for \(R_x\). Taking a divergence uses only unscaled transverse unit vectors of uniformly bounded length. The \(x\)-component of the leading vector in \(L_t\) is constant. These estimates hold while \(j+2\le b\); variations have the corresponding polynomial bounds at a fixed further derivative loss.

For an amplitude with derivatives through order \(m\) bounded by \(K U_j\), any product of \(i\le m\) of these operators has derivatives of orders \(j\le m-i\) bounded by
\[
                     K(1+C D^{-2})^i U_{i+j}. \tag{8}
\]
In the induction the undifferentiated leading vector gives its norm factor. Terms with derivatives on that vector or involving the scalar coefficient give at most \(C D^{-6}\) after division by \(U_{i+j}\): for instance \({j\choose l}U_l U_{i+j-l}/U_{i+j}\le1\), and for the scalar term replace \(l\) by \(l+1\) in the two weights, using \({j\choose l}\le{i+j\choose l+1}\) for \(i\ge1\). This proves (8), including with a fixed extra pointwise weight carried on all the amplitude derivatives. With one varied operator the same induction at that one step costs \(\mathscr P\|\dot P\|_b\); there are at most \(D\) such placements. Differentiating the delta in the input variation uses one extra \(L_r\) applied to a product with \(\dot R\), again at polynomial cost.

## Exchanging moment and derivative orders

For the tail in (6) apply (8) after multiplying by \(J_0\); the weight \(J^p(1+\tau e^{-x})^{-p}\) becomes precisely \(J^p(1+t)^{-p}\) at projection. For the terminal part, the angular mean gives the static density. Apply (8) to its zero-mean complement, then set \(\theta=\xi+\tau\) and return to the \(x\) integral. The delta is now independent of \(\tau\). The resulting amplitude \(Q(x,e,\theta,\tau)\) has zero mean as a periodic function of \(\tau\) at fixed \(x,e,\theta\). Indeed the operator coefficients at fixed \(\theta\) are independent of \(\tau\), and all derivatives of the initial mean-free factor have that same zero mean after translating the angle. Its derivatives at fixed \(\tau\) obey (8), unchanged by the angular translation.

Take the periodic zero-mean primitive \(\mathcal I Q\) in \(\tau\); it costs a fixed constant on every derivative sup norm here. In (7), now with angle \(\theta\) and delta independent of \(\tau\), use
\[
 Q(x,e,\theta,t e^x)=t^{-1}e^{-x}
 \left[\frac{d}{dx}(\mathcal I Q)(x,e,\theta,t e^x)
              -(\partial_x\mathcal I Q)(x,e,\theta,t e^x)\right].
\]
Integrate the total derivative by parts. In particular the derivative of the delta can again be moved onto the amplitude with \(L_r\). Thus the new amplitude is obtained by one operator of the form
\[
 f\longmapsto e^{-x}(-\partial_x f+ f+L_r(R_x f))
\]
on the primitive, times \(t^{-1}\). It still has zero mean. The leading vector now costs \(C D^2\) instead of \(1+C D^{-2}\), including the \(x\) direction, and analytic factors such as \(e^{-x}\) in the first-order coefficients have uniformly bounded low derivatives. The same product induction as (8) costs at most \(C D^4\) per such step, with a single derivative-order increase. This can also be seen by first using \(L_t/\lambda\), then adding the identity and multiplying by \(e^{-x}\). A first variation uses at most one varied factor in the whole product.

After \(i=a+c\) original derivatives and \(p\) integrations by parts we therefore have the bound
\[
 C\mathscr P(C D^4)^p U_{i+p}t^{-p}
 \le \mathscr P U_i J^p(1+t)^{-p},\qquad t\ge1,
\]
since \(U_{i+p}/U_i\le (H D^2)^p\) and \(J=D^{200}\). For shorter times use no integrations by parts, absorbing \(2^p\) into \(J^p\). The same inequality holds with the additional factor \(\|\dot P\|_b\) for the first variation. Multiplication by radial analytic factors and the enclosed mass integral preserve these bounds by the product rule. The integral requires no extra radial derivative for the zero-order part and is over a fixed bounded range. The mean part is estimated by (8) with only radial derivatives. These arguments can first be made at positive times on the smooth iteration, which extends continuously to zero in the scaled time derivatives.

Consequently, with \(\mathcal M(P)=\mathcal P H[P]\) as in HALO.md, there is a fixed constant \(C_1\) such that for \(30\le b\le D\)
\[
 \|\mathcal M(P)\|_{b-20}\le D^{C_1},\qquad
 \|\mathcal M(P)-\mathcal M(Q)\|_{b-20}
              \le D^{C_1}\|P-Q\|_b . \tag{9}
\]
The derivative counts are as follows. Static and inverse charts with first variation are available through \(b-4\). The transport estimates including variations use up to \(i+p+12\) input orders, where two extra moments are for integration. Projection uses at most \(i+p+1\) profile derivatives, including delta variation, and at most two further static chart derivatives in its coefficients. The displayed loss 20 leaves slack. The variation bound is integrated along the segment between the inputs. The split into static and decaying parts is the one defined by angular averaging and the convergent tail. No smallness of the eventual true solution was used to obtain (9).

## Choosing the budget

Choose \(C_*\) large enough for (3)–(6), then take \(\beta>0\) so small that \(\beta(C_*+C_1+100)<1/4\) and \(\beta<1/20\). Put \(D=\lfloor\epsilon^{-\beta}\rfloor\), \(N=\lfloor D/50\rfloor\). Equation (9) implies inductively
\[
 \|P_i\|_{D-20i}\le\epsilon D^{C_1}\le\delta_D,
 \qquad
 \|P_{i+1}-P_i\|_{D-20(i+1)}\le(\epsilon D^{C_1})^{i+1},
 \qquad i\le N,
\]
starting at zero. The last residual is bounded by \(\exp(-c\epsilon^{-\beta}\log(1/\epsilon))\) in every fixed split norm for sufficiently small \(\epsilon\).

For clarity, uniform low-order constants in HALO.md are still available. At any fixed number of derivatives and weights the iterates may be bounded by comparison to a fixed earlier iterate: sum the successive difference bounds starting at a **fixed** index larger than twice the fixed power of \(D\) needed to undo the weights. The tail is then \(O(\epsilon^2)\) or smaller. For the first finitely many iterates use the original finite smooth induction in HALO.md, with constants depending on that index but independent of \(\epsilon\). Thus \(P_{N,d}\) is \(O(\epsilon)\) with any required fixed decay and spatial derivative orders. Applying the ordinary fixed-order profile estimates once more gives (2) of HALO.md with uniform constants for the last profile and remainder.

Take \(\alpha=\beta\). The proof of the weighted response estimate (3) of HALO.md still applies: the large harmonic tail is now \(O(\epsilon^{1/4-\alpha}|\log\epsilon|)\), the low harmonic separated sum is unchanged, and the zero-index losses are \(O(\epsilon\sqrt T)\). The extra stability terms \(\epsilon^2(1+T)^{3/2}\) and \(\epsilon^5(1+T)^2\) still tend to zero. The removal cost \(\exp(B\sqrt{\epsilon T})=\exp(B\epsilon^{-\beta/2})\) is absorbed by the last residual. The rest of the proof of HALO.md, including the static equilibrium contraction, is unchanged. In BRIDGE.md a signed residual bounded by \(\exp(-\epsilon^{-\beta})\) in phase sup is admissible with this same time horizon: removal of the weight still leaves a quantity smaller than every fixed power, and the primary energy estimates are easier. This includes connected positive launches and permits the stated mass and energy adjustment.

The constants have not been optimized. The truncation is essential to this argument. It supplies no fixed-amplitude infinite-time limit.
