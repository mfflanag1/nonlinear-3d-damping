# A resolved nonlinear echo beyond inverse amplitude

This is a sharpness test of the causal operator in HALO.md, and a launch construction for the full self-consistent equation. The signal size tends to zero across launches. No recurrence of a fixed datum follows.

## Statement

In a sufficiently small eccentric exterior patch of HALO.md there are two spherical launches, depending on \(\epsilon\), with the following properties. Set
\[
 S=a\epsilon^{-1}\log^2(1/\epsilon),\qquad T=3S,\qquad \delta=\epsilon^M
\]
for a sufficiently small fixed \(a>0\) and a sufficiently large fixed integer \(M\). The launches have identical masses, phase sup distance \(O(\delta)\) and phase \(C^1\) distance \(O(\delta S)\). Both are nonnegative, close to the primary in phase \(C^1\), and stay in a common phase box through \(T\). Their exact force difference satisfies on this interval
\[
 \frac{F_+(t)-F_-(t)}{\delta}
 =\Psi_\epsilon(t-S)+\epsilon S\,\Xi_\epsilon(t-2S)+o(1)
                 \quad\text{in } L^2(dt\,dr). \tag{1}
\]
Here the radial functions are supported in a fixed annulus, so the norm is equivalent to the physical space-time norm. The profiles have uniform rapid time decay to any fixed required finite order, and converge on bounded intervals to profiles \(\Psi,\Xi\), both nonzero. Thus the second pulse is amplified by a factor comparable to \(\log^2(1/\epsilon)\) relative to the first. This test concerns a difference of actual unforced motions. The construction uses a common prescribed-field computation to define the initial packet, with no late-time assumption on either actual motion.

The unbridged solutions have the separated supports of HALO.md. Adding the same sufficiently small positive bridge makes the phase-positive sets connected; (1) then holds in the physical space-time norm, with a negligible remainder allowed outside the displayed annulus.

## Preparation

Use the notation and Fourier convention in HALO.md. In the Kepler chart choose a smooth launch
\[
                h=h_0(\omega,L)+h_1(\omega,L)(e^{i\theta}+e^{-i\theta})
\]
with real nonnegative coefficients, \(h_0\ge3h_1\), and with a strictly positive margin on a smaller patch. Choose a real nonnegative \(q(\omega,L)\) compactly supported in this smaller patch, where \(h_1>0\). Shrink the support of all coefficients so \(\omega\) stays close to one fixed positive \(\omega_0\); in particular \(k\operatorname{supp}_\omega h\) is disjoint from \(j\operatorname{supp}_\omega q\) for integers \(k\ne j\), \(j=1,2\), and the same separation holds for the small chart enlargements used below. The patch is centered on one regular orbit with eccentricity bounded away from zero and one.

Build the finite prescribed-field iteration of HALO.md using \(\epsilon h\), with \(N\) sufficiently large compared with \(M\). Denote the resulting static chart by \((\theta,\omega,L)\), now for Kepler plus \(P_{N,\infty}\), and let \(q_s\) be the signed passive transport in Kepler plus \(P_N\) with prescribed value
\[
             q_S=q(\omega,L)(e^{2i\theta}+e^{-2i\theta}).
\]
Equivalently \(q_0\) is this fixed function composed with the known prescribed-field flow from zero to \(S\). It has integral zero, by radial area preservation. The two launches are \(f_*+\epsilon h\) and \(f_*+\epsilon h+\delta q_0\). Their positivity follows from the fixed margin: static energy changes by \(O(\epsilon)\) under the prescribed decaying remainder, and the Kepler chart differs by \(O(\epsilon)\) in actions. The support of \(q_s\) remains on the enlarged orbital patch.

Write \(\Psi_\epsilon(u)\) for the force of the signed static transport of \(q_S\) by elapsed time \(u\). It has temporal frequencies in the two bands \(\pm2\operatorname{supp}_\omega q\), with inverse Fourier convention \(e^{-i\nu u}\). The Fourier density is smooth in frequency and radius with as many bounded derivatives as needed, by the velocity substitution of HALO.md at fixed \(r,w\). The same applies to the static profile coefficient operations below. One can impose all finite regularity requirements by fixing sufficiently many input bounds in the finite iteration.

We will use
\[
 \|\mathcal P q_s-\Psi_\epsilon(s-S)\|_{L^2([0,T]\times I)}
       \le C\epsilon^{1/2},\qquad
 \|\partial_{r,w,L} q_s\|_\infty\le C\langle S\rangle\langle s\rangle.
                                                        \tag{2}
\]
Indeed, write the prescribed-field flow as \(\Phi_s A_s\) with static flow \(\Phi_s\). By the pulled-back flow estimate of HALO.md, \(A_s\) is uniformly \(O(\epsilon)\)-close to identity in any fixed required norm and \(A_S A_s^{-1}-1\) (difference from identity) has norm \(O(\epsilon\langle\min(s,S)\rangle^{-d})\) for arbitrarily large fixed \(d\). Here and below the fixed constants can depend on that choice. In physical variables \(q_s=q_S\circ\Phi_S A_S A_s^{-1}\Phi_{-s}\), giving the gradient estimate. For \(s\ge\epsilon^{-1/10}\), the sup difference from the corresponding static law is at most \(C\langle S\rangle\epsilon\langle\min(s,S)\rangle^{-d}\), sufficient after integration with large \(d\). At earlier times take the velocity integral at fixed \(r,w\). The leading phase is \(\pm2S\) times the static frequency of \(A_S A_s^{-1}\Phi_{-s}\) of the phase point. Its normalized \(L\) derivative is bounded away from zero since the unperturbed derivative is, with error \(O(\epsilon\langle s\rangle)\). Its second derivative is bounded by \(C\langle s\rangle^2\), and the first amplitude derivative by \(C\langle s\rangle\). One integration by parts gives \(C\langle s\rangle^2/S\), sufficient for (2). The unperturbed packet obeys the same or better estimate.

## One causal transfer

Let \(K\) denote the **negative** of the leading operator in HALO.md, using the coefficients \(h_{\pm1}=h_1\) in the last static chart. Thus in kernel (4) the only profile indices are \(l=\pm1\). Include the sign in the amplitude \(A_{ml}\). There are profiles \(\Xi_\epsilon\) as asserted such that
\[
 \begin{split}
 K[\Psi_\epsilon(\cdot-S)]&=\epsilon S\Xi_\epsilon(\cdot-2S)
                                      +O_{L^2}(\epsilon^{1/4}),\\
 K[\Xi_\epsilon(\cdot-2S)]&= O_{L^2}(\epsilon^{1/4}).
 \end{split} \tag{3}
\]
To verify this, take a packet centered at \(s_0=S\) or \(2S\), with the indicated band \(j=2\) or \(1\). The input is the restriction of a rapid profile \(B(s-s_0)\). Before \(t=s_0+S^{1/4}\) the causal result is negligible. First discard input outside \(|s-s_0|\le S^{1/4}\) at arbitrarily small fixed polynomial cost using rapid decay and the crude norm \(C\epsilon T^2\) from the phase estimate. The terms \(|m|>S^{1/4}\) have norm \(O(\epsilon T S^{-1/2}\log(2+T))\) by the unweighted logarithmic estimate after (5) in HALO.md. For the others, \(|m(t-s)+ls|\ge c S\) throughout the remaining causal region. Estimate (6) there gives a bound \(C\epsilon S\, S^{-2} S^{3/4}\) on the summed kernel by summing \(\langle m\rangle^2\). The square time lengths contribute at most a further \(C S^{1/4}\). These errors are \(O(\epsilon^{1/4})\).

For \(t>s_0+S^{1/4}\) one may replace the causal integral by the entire real-line integral at negligible polynomial cost by the same tail argument (the static angular formula defines the operator for negative times too). Fourier transformation of \(s B(s-s_0)\) and the narrow bands leave only \(|n|=j\), \(n=m-l\), at the matching frequencies. The output for each surviving mode has phase \(-\omega(mt-ns_0)\), with leading amplitude \(\epsilon s_0 A_{ml}(\omega)\widehat B(n\omega)\) and a bounded lower term with coefficient \(\epsilon\) involving the frequency derivative. Here \(\widehat B(\nu)=\int e^{i\nu s}B(s)ds\). The integrated amplitudes have uniformly many frequency derivatives as radial functions: the input factors are smooth angular integrals and at the output one may integrate in \(L\) at fixed \(\omega\), or change \(L\) to \(w\) at fixed \(\omega,r\) by transversality. With \(j=2\) the modes \(|m|=3\) peak earlier and are negligible here, whereas \(|m|=1\) give the first line of (3) with
\[
 \Xi_\epsilon(u)=
       2\operatorname{Re}\int e^{-i\omega u} A_{1,-1}(\omega)
                                 \widehat\Psi_\epsilon(2\omega)\,d\omega.
\]
With \(j=1\) the modes \(|m|=2\) peak earlier and the zero output has phase \(\pm\omega s_0\), also negligible. This proves (3).

The limiting profile \(\Xi\) is nonzero. In the Kepler limit, up to nonzero real constants and smooth action weights of fixed sign, its positive-frequency amplitude pairs the radial input against \(\sin(2\vartheta)\) and then outputs \(\sin(\vartheta)/r^2\). The input amplitude itself is the integral of \(q\sin(2\vartheta)/r^2\) against a positive action weight. This follows from the \(P_m,Q_n\) formulas, with the two imaginary factors from \(\partial_w H_s\) and \(Q_2\) giving a nonzero real factor; \(\omega_E\) has fixed sign. At identical actions the radial overlap is the positive integral of \(\sin^2(2\vartheta)/r^2\). By continuity it stays positive on a sufficiently small patch for every pair of actions at common frequency there. The last sine is positive inside the turns. Choose \(q\) nonzero on an open subpatch, with \(h_1\) positive there. This proves nonvanishing of both profiles, and convergence to them follows by static chart convergence and the uniform finite-order estimates.

## Passing through the exact dynamics

Choose \(B\ge1\) large so the norm of \(K\) with weight \(W=\exp(-B\sqrt{\epsilon t})\) is less than \(1/4\) by HALO.md, and then \(a\) small so \(\kappa=B\sqrt{3a}<1/16\). Use a fixed \(M\ge4\), and then take \(N\) as large as needed below. Denote by \(f_+\) only the halo of the perturbed solution in this calculation. Write
\[
 f_a=\epsilon H[P_N],\qquad e=f_+-f_a-\delta q_t,\qquad
 D=\mathcal P f_+-P_N=R_N+\delta\mathcal P q_t+\mathcal P e .
\]
Here \(R_N=P_{N+1}-P_N\) is \(O(\epsilon^{N+1})\) uniformly. Bootstrap the support margins of HALO.md together with the relaxed bound \(\|e\|_\infty\le\epsilon^{5/2}\). Along the actual flow, \(e\) has zero initial value and source \(-D\partial_w(f_a+\delta q_t)\). Its phase \(L^2\) bound (7) there still holds by (2), as \(\delta\langle S\rangle\le\epsilon\).

Use the last static flow for the Duhamel formula as in that proof. With all space-time norms on the interval up to an arbitrary bootstrap time, we obtain
\[
 D=R_N+\delta\mathcal P q_t+KD+\mathcal E,\qquad
       \|W\mathcal E\|_2\le C\epsilon^{1/3}\|WD\|_2. \tag{4}
\]
In fact the static free profile of \(f_a/\epsilon\) differs from \(h\) in the last coordinates by \(O(\epsilon)\) in the required fixed number of derivatives by the finite iteration, so its extra leading response has norm \(O(\epsilon)\) by the weighted bound. The other free terms cost \(C\epsilon(\log(2+T)+\sqrt T)\). The decaying remainder, the term with \(P_{N,d}\partial_w e\), and the term with \(D\partial_w e\) cost respectively \(C\epsilon^2\sqrt T,C\epsilon^2\langle T\rangle^{3/2},C\epsilon^{5/2}\langle T\rangle^2\) by (7)–(8) of HALO.md. The additional source with \(\delta\partial_w q_t\) costs \(C\delta\langle T\rangle^3\) by (2), static volume preservation and time integration. All these costs satisfy (4).

By (2) the packet force is uniformly bounded in space-time \(L^2\), so \(\|WD\|_2\le C\delta\), whence \(\|D\|_2\le C\delta\epsilon^{-\kappa}\). In the interpolation of HALO.md use the sharper bound \(\|\partial_r D\|_\infty\le C\epsilon^{5/2}\) from the decomposition of \(D\), the radial mass formula, the sup bootstrap on \(e\), the conserved packet sup and the \(C^1\) bound on \(R_N\). Thus
\[
  \int_0^T\|D(t)\|_\infty dt\le
       C\big(\epsilon^{5/6} T^{2/3}(\delta\epsilon^{-\kappa})^{2/3}
                              +\sqrt T\delta\epsilon^{-\kappa}\big)
\]
on any such subinterval, and the phase sup error is bounded by this times \(C\epsilon\langle T\rangle\). Even for \(\delta=\epsilon^4\) the first term costs \(O(\epsilon^{17/6-2\kappa/3})\) up to logarithms, hence this improves the bootstrap. This proves continuation with the indicated margins.

Let \(X=D/\delta\) and \(X_0=\Psi_\epsilon(t-S)+\epsilon S\Xi_\epsilon(t-2S)\). Equations (2), (4) give
\[
 \|W((1-K)X-\Psi_\epsilon(t-S))\|_2\le C\epsilon^{1/3},
\]
whereas (3) gives the corresponding bound \(C\epsilon^{1/4}(1+\epsilon S)\) for \(X_0\). Inverting the weighted contraction and removing the weight gives \(\|X-X_0\|_2\le C\epsilon^{1/5-\kappa}=o(1)\). The unperturbed force differs from the common \(P_N\) plus primary by \(o(\delta)\) in space-time by HALO.md with \(N\) sufficiently large. This proves (1). Outside the halo interval both unbridged forces agree by their enclosed masses. The initial gradient bound follows from (2) at zero. Sup distance is exactly \(\delta\|q_S\|_\infty\).

For the connected extension take a common bump as in BRIDGE.md of size \(\epsilon^R\) in phase \(C^1\), with \(R\) sufficiently large compared to \(N,M\). The primary force changes by \(O((T\epsilon^R)^{1/2})\) in spatial \(L^2\) by that proof and continues to give precisely unit Kepler attraction on the halo. In (4) include the bump force in \(D\) and add it to \(R_N\), with a cost of \(C\sqrt T\epsilon^R\). The bump support is controlled by the same time-integrated force estimate and negative energy margin there. Outside the annulus the two halo forces agree and the primary and bump changes are negligible in the physical space-time norm. All statements persist with this extension.

## An absolute late pulse

For the plus launch alone the same estimate (1) holds on \([S/2,3S]\) with \(F_-\) replaced by a time-independent equilibrium force. Indeed take both decay and error orders in HALO.md and BRIDGE.md larger than \(M+4\) for the minus launch. There is a fixed bounded interval about each of \(S,2S\) on which the corresponding limiting profile has strictly positive time-integrated squared norm in the translated variable. The other profile is negligible there. In a unit window at \(3S/2\) both profiles are negligible. Thus there exist three observations, one in each window, with force gaps from the middle quiet observation bounded below by \(c\delta\) and \(c\delta\epsilon S\), respectively. These are absolute force differences along a single trajectory for each \(\epsilon\), even after optimizing rigid motions by the radial Fourier argument in RETURN.md. A common mass normalization of the pair by the scaling of HALO.md changes the times by a common factor tending to one and preserves these lower bounds up to constants.

This establishes a finite echo with two distinct scales. Sending \(S\) to infinity here changes the launch, and the size of the signal goes to zero. It does not obstruct asymptotic damping for any fixed launch.

## Arbitrary fixed echo chains and a loss at the endpoint decay rate

The construction extends to every fixed integer \(d\ge2\). Use a sufficiently narrow patch so \(k\operatorname{supp}_\omega h\) is disjoint from \(j\operatorname{supp}_\omega q\) for \(1\le j\le d\), \(k\ne j\), again leaving margins. Put \(T=(d+1)S\), take \(B\sqrt{(d+1)a}<1/16\), prescribe the two angular modes \(\pm d\) at \(S\), and set
\[
 u_j=d S/j,\qquad \lambda_j=\prod_{i=j+1}^d(\epsilon u_i).
\]
There are rapid profiles \(B_j\) depending on \(\epsilon\), each converging on bounded intervals to a nonzero limit, such that
\[
 (F_+-F_-)/\delta
        =\sum_{j=1}^d\lambda_j B_j(t-u_j)+o(1)
                                  \quad\text{in }L^2(dt\,dx). \tag{5}
\]
As above the profiles are interpreted as radial vector fields. The last amplitude is \((\epsilon d S)^{d-1}/d!\).

Indeed start \(B_d\) at the static force of that packet. The proof of (3), with \(j\) the current frequency band and \(s_0=u_j\), leaves \(n=\pm j\). For \(n=j\), \(m=j+1\) produces an earlier center and \(m=j-1\) produces the next causal center \(u_{j-1}\) when \(j>1\). For \(j=1\) the zero mode again gives negligible output. Negative \(n\) supplies the conjugates. Define
\[
 B_{j-1}(v)=2\operatorname{Re}\int e^{-i(j-1)\omega v}
                 A_{j-1,-1}(\omega)\widehat B_j(j\omega)\,d\omega .
\]
Each positive temporal band is supported in \(j\operatorname{supp}_\omega q\) for the corresponding \(B_j\), and the transformation from the preceding integral to its temporal Fourier density introduces a positive constant. The sine overlap argument applies to all \(2\le j\le d\) on one sufficiently small patch since there are only finitely many integrals of \(\sin^2(j\vartheta)/r^2\) to keep positive. More precisely the output at step \(j\) has a radial sine factor \(\sin(j\vartheta)/r^2\) integrated against coefficients of common sign at each frequency, nonzero on an open subpatch. The pairing against the input sine at the next step preserves this property up to a fixed nonzero real factor. It also proves the field is not identically zero for each \(j>1\), and the final \(j=1\) follows by positivity inside the turns. Thus there is no cancellation of the leading cascade. Each application of \(K\) has \(O_{L^2}(\epsilon^{1/4})\) error for a unit profile. Multiplication by the finitely many \(\lambda_j\) costs at most a fixed power of the logarithm in their sum, absorbed by the same weighted inversion. This proves (5).

It follows that no estimate with a decay power equal to the number of bounded launch derivatives, even allowing any fixed logarithmic loss, holds uniformly in this class. More precisely, fix an integer \(k\ge3\) and a real \(b\). There is a bounded set of smooth halo profiles in \(C^k\) for which no constant \(C\) gives
\[
  \|F(t)-F^\sharp\|_{L^2_x}
       \le C\epsilon (1+t)^{-k}\log^b(2+t)
       \quad\text{for }0\le t\le A\epsilon^{-1}\log^2(1/\epsilon)
                                                        \tag{6}
\]
for any fixed \(A>0\) uniformly in \(\epsilon\), even with an arbitrary launch-dependent constant comparison field \(F^\sharp\).

To see this, choose \(d\) so \(2(d-1)>b+1\). Put
\[
               \delta=\epsilon S^{-k}/\log(1/\epsilon).
\]
All preceding estimates hold for this choice: \(\delta\le\epsilon^4\), \(\delta\ge\epsilon^{k+2}\) for small \(\epsilon\), and \(N\) and the bridge order if used can be increased accordingly. The launch packet has \(C^k\) norm \(O(S^k)\) before multiplying by \(\delta\), by composition with \(\Phi_S A_S\) and bounded derivatives of \(A_S\). Therefore the normalized plus profiles even converge to \(h\) in \(C^k\). Choose \(a\) small enough that \(T\) fits in (6). By (5) the last pulse and a quiet unit interval at \(3dS/4\) give an absolute force difference at two times comparable to \(S\) of size at least
\[
                c\epsilon S^{-k}\log^{2(d-1)-1}(1/\epsilon).
\]
Here \(3dS/4\) lies strictly between \(u_2\) and \(u_1\), and the minus solution can be replaced by a constant by taking the orders in HALO.md sufficiently large. This contradicts (6) by the triangle inequality, even if each reading is aligned independently to a common shape. The same argument allows an extra error \(O(\epsilon^{k+2})\) on the right of (6). The connected version retains the gaps if the added bridge is sufficiently small in \(C^k\). One may use the same bounded family for all smaller \(a\) by including the launches for a sequence of \(a\)'s tending to zero, taking \(\epsilon\) sufficiently small separately in each sequence that the normalized profiles are within \(1/\log^{1/2}(1/\epsilon)\) of \(h\).

This obstruction concerns the endpoint derivative count. It is consistent with the finite-window upper bound in HALO.md, which uses additional derivatives. It gives no failure of convergence to a steady field for any one launch.

## A fixed normalized profile by category

The obstruction to (6) persists even when the constant is allowed to depend on a fixed normalized \(C^k\) profile. Fix \(k,b,d\) as above. In the space \(X\) given by the phase \(C^k\) closure of smooth nonnegative spherical profiles supported on one sufficiently narrow closed orbital patch, there is a nonempty relatively open set \(U\) with the following property. For a residual subset of \(U\), the family \(f_*+\epsilon h\) with that **same** \(h\) violates (6) for every \(A>0\) and every choice of comparisons. This statement concerns the separated launches.

For the argument we verify the echo perturbation around every fixed smooth \(h\) in a sufficiently small neighborhood of the two-mode template. Keep a positive margin on a smaller closed patch around the support of \(q\), and leave room between that smaller patch and the exterior patch boundary. The separation of frequency bands holds on the whole exterior patch by its choice. The leading response now uses all \(l\ne0\). For a pulse with band \(j\) centered at \(u_j\) the full-plane matching still requires \(n=\pm j\). For \(n=j\) every \(1\le m<j\) contributes a later pulse at \(u_m\) with factor \(\epsilon u_j\) and profile
\[
        2\operatorname{Re}\int e^{-im\omega v}
            A_{m,m-j}(\omega)\widehat B_j(j\omega)\,d\omega .
\]
All other modes are negligible, with \(l=0\) absent and the conjugates included in the displayed expression. Here one may use complex \(h_l\) with \(h_{-l}=\overline{h_l}\). This follows by exactly the estimates for (3). The early-time estimates there are summable in \(l\) by (5)–(6) of HALO.md. In the late full-plane expression, modes \(m>j\) or \(m<0\) have \(|mt-ju_j|\ge c_d u_j\). The integrations by parts for these modes require only a fixed number of derivatives. At fixed frequency the output radial integral of \(P_m\) against a smooth action amplitude can be differentiated by writing the corresponding density in smooth \((r,w,\omega)\) variables and integrating in radius. Each differentiation introduces at most polynomial factors in \(m\); the action derivatives of \(h_{m-j}\) decay faster than any polynomial for this fixed smooth \(h\). Hence the errors are summable. The zero mode is treated as before.

Sum packets along all strictly decreasing paths starting at \(d\), multiplying by \(\epsilon u_j\) at each departure from \(j\). This finite sum has the same weighted approximation error as (5), since each transfer error is multiplied by at most a fixed power of the logarithm. At the last pulse only the path \(d,d-1,\ldots,1\) contributes the top power \((\epsilon S)^{d-1}\). Its limiting profile varies continuously with \(h_{-1}\) in the uniform norm on every fixed bounded time interval, by the finite integral formulas with bounded kernels. It remains nonzero by taking \(U\) sufficiently small around the template. Thus for every fixed smooth \(h\in U\) the perturbations above converge to \(h\) in normalized \(C^k\) and achieve the asserted last and quiet force gap. All constants except the choice of the neighborhood may depend on the smooth \(h\).

For each positive integer \(z\), take those \(h\in U\) for which some \(0<\epsilon<1/z\) and some times \(t,t'\) between zero and \(z^{-1}\epsilon^{-1}\log^2(1/\epsilon)\) give ordinary force gap strictly greater than
\[
 z\epsilon\left[(1+t)^{-k}\log^b(2+t)+(1+t')^{-k}\log^b(2+t')\right].
\]
Require classical existence through both times. This is relatively open by finite-time continuous dependence. Indeed on an enlarged phase box compare along the perturbed flow to the given classical solution with bounded gradient on the compact time interval. The sup discrepancy is bounded by its initial value times a finite Gronwall constant by the radial force formula, and characteristic closeness then preserves the enlarged box and continuation. It is dense by the preceding perturbation applied to smooth approximants, taking \(a\) sufficiently small at fixed \(z\) and then \(\epsilon\) small. The normalized perturbation stays inside \(X\) by the support margin and positivity. Intersect these sets by Baire's theorem since \(X\) is complete. The triangle inequality and RETURN.md give the claim even with rigid alignment. This diagonal conclusion fixes only the normalized \(h\). The factor \(\epsilon\) still varies, and the actual phase launch changes along the sequence.
