# A signed-area test for the next correction

**16 December 2026 · Working note, pending review.** This is a proposed strengthening of the [fixed-angle test, Proposition 8](../fixed_angle/paper/main.tex#L993) for a restricted class of competing solutions. The previous review packet is unchanged. [Scope](notes/CONTRACT.md) · [Two-circle repair](notes/LEMMA6.md) · [Computations](verify/area.log) · [Tuning](verify/tune.log)

## Decision

Keep one fixed detuning. Compare several action labels at once. Use the action difference on a strip where the background has twist and a competing exactly reflected population is required to be injective in latitude. Keep Proposition 8 for the other regions. The signed area has a useful feature. It can be nonzero even if both bounding paths close perfectly. The launch correction enters the estimate below through its change to the potential. There is no pointwise difference of launch values at the ends of a nearly closed path.

**Numerical reason.** For the recomputed finite-radius seed at \(k=3/2,\ \eta=1/\sqrt{18},\ \alpha=\pi/3\), the action difference between phases \(0,\pi/2\) is about \(1.02\cdot10^{-4}\). The height residual at either end is below \(2\cdot10^{-14}\) in the main runs. One common sixth harmonic can tune the central gap to the numerical floor. The remaining gaps on the same field have opposite signs at other action labels. These are evidence for the next test, without a certified lower bound at this radius.

## 1. What a competing shot must satisfy

Use the conventions of the [preceding paper](../fixed_angle/paper/main.tex). Fix a compact regular action set \(K\), the scale \(\lambda\), time \(\tau\), second reflection angle \(\alpha\), and the response of the star. Write \(H=A(q)/(j\lambda)\) and \(p=\phi\). On each action sphere the velocity in a canonical chart is \((H_z,-H_p)\). Use \(C_t\) for this flow, \(C=C_\tau\), \(H_\beta(p,z)=(2\beta-p,z)\) for the reflection, \(B=C^{-1}H_\alpha C\), \(M=H_0 B\). The launch is even under \(H_0\). Fix a positive integer \(r\) and use a consistent lift on the paths to write

\[
 (P,Z)=M^r(p,z),\qquad F=P-p+2\pi k_0 .
\]

For the pilot \(r=3,\ k_0=1\). Work on a closed strip \(p_-\le p\le p_+\), within a fixed positive vertical distance \(b\) of a smooth root \(z=u(p)\) of \(F=0\). Assume \(|F_z|\ge\kappa>0\) there. All legs and their small neighborhoods must stay off the poles. They may pass the azimuthal seam. Use lifted angular coordinates throughout. The strip and its neighborhood are compact. The reference need not have a second reflection.

Take a smooth competitor with the same parameters, launch \(q'_0=q_0+h\) also even under \(H_0\), and second reflection at \(\tau\). Assume \(q'_0(p,\cdot)\) injective between the starting and returning heights wherever the competitor's lifted longitude closes in the strip. This is an extra qualitative hypothesis. It is not a consequence of an \(L^2\) distance bound. All smoothness hypotheses in the next argument can be taken to hold on an open neighborhood of the strip. The competitor need not have twist, a unique return graph or any uniform derivative bound.

Put \(z_j,p_j\) for the coordinates of \(x_j=M^jx\), \(y_j=Bx_j\), and
\[
 A_H(x)=\int_0^\tau (z_t\dot p_t-H(t,C_t x))\,dt,\qquad
 S_H(x)=\sum_{j=0}^{r-1}(A_H(x_j)+A_H(y_j)).
\]
Both actions in each pair have **plus** sign. The second is evaluated in forward time from \(y_j\). If integrated backward numerically its oriented integral is subtracted. Hamilton's equations give \(d A_H=C^*(z\,dp)-z\,dp\). The final one-forms cancel in each pair since \(Cy_j=H_\alpha Cx_j\), and the initial one-forms combine since \(x_{j+1}=H_0y_j\). Thus
\[
 dS_H=Z\,dP-z\,dp,\quad
 G_H=S_H-zF,\quad dG_H=(Z-z)dP-F\,dz.
\]
This uses the chart on the actual paths. No assertion about a global primitive on the sphere is needed. In particular,
\[
 D_H=S_H(p_+,u(p_+))-S_H(p_-,u(p_-))
     =\int_{p_-}^{p_+}\big[Z(p,u(p))-u(p)\big]\,dp. \tag{1}
\]
Unlike the sum of the transported population residual, the right side can survive closure of the two boundary paths.

**Crossing argument.** Let primes refer to the competitor. If \(F'\) has strict opposite signs on the two horizontal sides of the strip, some connected subset of \(\{F'=0\}\) meets both vertical sides. To see this, flatten the strip and interpolate \(F'\) on triangular grids of mesh tending to zero, perturbing the vertex values by vanishing amounts to avoid zero vertices while retaining the signs. There are an odd number of edge crossings on each vertical boundary and none on the other two. The polygonal arcs pair their endpoints, so at least one joins the vertical sides. A Hausdorff convergent subsequence of those compact arcs has connected limit meeting both sides, contained in the true zero set by uniform convergence. Compactness here follows by diagonal extraction on successively finer finite nets. A disconnected compact limit would have two separated pieces, contrary to connectedness of the arcs.

On that zero set \(Z'=z\) by invariance of \(q'_0\) under \(M'\), periodicity in \(p\) and injectivity. Thus \(G_{H'}\) has zero differential there. Its critical values have measure zero for a \(C^2\) function in two variables. For completeness, near a critical point with nonzero Hessian one first derivative has regular zero set, so restrict to this curve and use the one-variable critical value estimate. That estimate follows by covering by short equal intervals and using the uniform smallness of the derivative on intervals meeting the critical set. A countable cover suffices. At critical points of zero Hessian, squares of side \(s\) meeting that set contribute image intervals of length \(o(s^2)\) by uniform Taylor remainder, with \(O(s^{-2})\) squares. This proves the claim. Since the image of a connected set is connected, \(G_{H'}\) is constant on the crossing. There are therefore competitor roots on the two ends with **equal** \(S_{H'}\), even if the competitor graph folds.

## 2. An estimate without derivatives of the input correction

Assume the hypotheses above. Set
\[
 T_*=2r\tau,\quad L=\sup\|\nabla^2 H\|,\quad
 \epsilon=\sup|\nabla(H'-H)|,\quad
 J=(e^{LT_*}-1)/L,\quad U=J(1+e^{LT_*}/\kappa)
\]
with \(J=T_*\) if \(L=0\). Use Euclidean norms in the lifted chart and the full tube of forward and reverse legs in these suprema. Take \(J\epsilon<\kappa b\) and \(U\epsilon\) less than the chart buffer. For \(x_\pm=(p_\pm,u(p_\pm))\), define the linear functional of a field difference \(V\) on background paths
\[
 \mathcal B_H V =
 \left[\sum_{j=0}^{r-1}\int_0^\tau
   (V(t,C_t x_j)+V(t,C_t y_j))\,dt\right]_{x_-}^{x_+}.
\]
Then a necessary condition for the competitor is
\[
 \boxed{\quad |D_H-\mathcal B_H(H'-H)|
 \le 2T_*(2U+\tfrac32 L U^2)\epsilon^2 .\quad} \tag{2}
\]

**Proof.** Comparisons starting at the same point differ by at most \(J\epsilon\) on every leg, using the reference Lipschitz constant, reversed time on the inverse legs and isometry at the reflections. A first-exit argument keeps the comparisons in the tube. This gives strict opposite boundary signs for \(F'\) and bounds any new root's vertical distance to the old graph by \(J\epsilon/\kappa\). The two equal-action competitor paths in the crossing argument therefore differ from the corresponding old paths by at most \(U\epsilon\), including their shifted starts.

On a forward leg compare the two actions with coordinate differences \((\delta p,\delta z)\). The first-order terms from the reference Hamiltonian and kinetic term integrate to \([z\delta p]_0^\tau\). The field term is minus the integral of \(V=H'-H\) on the old leg. The remaining integrand is
\[
 \delta z\,\delta\dot p -
 [H(t,X+\delta X)-H(t,X)-\nabla H(t,X)\cdot\delta X]
 -[V(t,X+\delta X)-V(t,X)] .
\]
It is bounded by \((2U+3LU^2/2)\epsilon^2\) because \(|\delta\dot p|\le(LU+1)\epsilon\). Endpoint terms at every join cancel exactly by the affine reflections and equality of the reference heights at each join. At launch and at the final point the longitude changes are zero by the common phase and winding. Subtract the two paths and use equality of the competing actions. This proves (2). The potential difference is the actual nonlinear one, without a Taylor expansion of the solution map.

## 3. The common field and a computable dual norm

Both shots are supported on the same compact regular \(K\), with probability area \(\sigma\), measure \(\mu=\nu\sigma\) and the same time unit. Let \(e=q'-q\), \(a=\|h\|_{L^2(\mu)}\). The stellar map \(H(e)\) is linear. In even degree \(l\ge2\) it has kernel \(-K_l(I,J)/(j(I)\lambda)\), \(K_l=TT_l^*\), and angular means can be dropped. Let \(c_l\) bound the \(L^2(K,d\nu)\) norm of this radial kernel row uniformly in the observed action. One may take \(c_l=O((1+l)^{-5/2})\). Indeed in the radial energy space of [equation (2)](../fixed_angle/paper/main.tex#L99), the form comparison with the bare Green function gives an annular evaluation bound \(O((1+l)^{-1})\). Jensen, phase integration on the bounded star and the angular energy term give \(O((1+l)^{-3/2})\) for the orbit averaging operator into \(L^2(\nu)\). Multiply these two bounds and use the positive lower bound on \(j\). The shell repair is not needed for these multiplier bounds.

By the addition formula \(C_v^2=\sum_l (2l+1)l(l+1)c_l^2<\infty\) suffices for the squared norm from \(L^2(\mu)\) to the supremum of spherical velocity. Advect the difference by the **competitor** velocity. The source is minus the velocity difference applied to the reference population. Area preservation and Gronwall give
\[
 \sup_{0\le t\le\tau}\|e(t)\|_2\le B_* a,\qquad
 B_*=\exp\!\left(C_v\int_0^\tau\|\nabla_n q(t)\|_2\,dt\right),
 \qquad \epsilon\le C_{\rm chart}C_v B_* a .
\]
Here \(C_{\rm chart}\) can be taken to be the maximum of \((1-z^2)^{-1/2}\) on the tube. Thus both the smallness test and the quadratic remainder in (2) require no derivative of the launch correction. These global bounds could be large, especially on narrow patches.

For any finite group of action labels and phase pairs satisfying the geometric assumptions, choose real coefficients \(w_i\) and write the observations in the signed sum \(\sum w_i\mathcal B_i\) as \(b_s\) times evaluation at \((I_s,n_s(t))\). Here \(b_s=+w_i\) or \(-w_i\) according to the end of the phase interval and both reflected legs at that end have the same sign. Set \(k_{ls}(J)=-K_l(I_s,J)/(j(I_s)\lambda)\). Define
\[
 \Gamma(t)^2=\sum_{l=2,4,\ldots}(2l+1)
 \sum_{s,u}b_s b_u P_l(n_s(t)\cdot n_u(t))
       \int_K k_{ls}(J) k_{lu}(J)\,d\nu(J).
\]
This is the exact squared dual norm on arbitrary instantaneous \(L^2\) populations, by expanding in spherical harmonics and applying the addition formula. It is an upper bound when restricted to dynamical increments. The tail in the **norm** after degree \(m\) is at most
\[
 \Big(\sum_s |b_s|\Big)
 \Big(\sum_{l>m}(2l+1)c_l^2\Big)^{1/2}=O(m^{-3/2})\sum_s |b_s|.
\]
Combining before taking norms matters because all observations use the same population increment. A necessary inequality is
\[
 \left|\sum_i w_iD_i\right|
 \le B_*a\int_0^\tau\Gamma(t)\,dt
  + (C_{\rm chart} C_v B_* a)^2
     \sum_i |w_i|\,2T_{*,i}(2U_i+\tfrac32 L_i U_i^2). \tag{3}
\]
Use common chart and smallness bounds or keep the separate ones. A violation excludes all the specified injective corrections within that radius. The direct measurement is a difference of actions, not of the initial population values. The cost is the geometric hypothesis. A small singular value in a projected solver is insufficient to verify (3).

**Mixed actions.** A version with a smooth compact weight \(\chi(I)e^{iN(a_1+d_1)}\) over a rectangle of distinct turning radii \(a_1,d_1\) has instantaneous field norm \(O(N^{-3/2})\), assuming smooth background paths in those coordinates with uniform derivatives through order two. To see this, decompose the orbit average as in [fixed-angle equation (17)](../fixed_angle/paper/main.tex#L965). For each degree the radial column before its final average has supremum norm at most \(C(1+l)^{-5/2}\) times the corresponding input norm on the annulus. The vector of angular evaluations in the \(2l+1\) orders has norm \(\sqrt{2l+1}\). Its first two action derivatives cost at most \(C(1+l)^b\sqrt{2l+1}\) at order \(b\), using the rotation generators and the smooth paths. Near the inner turn integrate by parts in the outer turn at fixed physical radius, and vice versa. This avoids all derivatives of the unknown radial column. In the interior use either turn. The remaining square root is integrable and the cutoffs remove boundary terms in the differentiated variable. Cauchy–Schwarz over the orders gives per degree
\[
 C\min((1+l)^{-2},N^{-2})\|e_l(t)\|_{L^2(\nu;\ell^2_m)} .
\]
Square summation of the multipliers below and above \(N\) gives \(O(N^{-3})\), as claimed after a square root. The background action gap may itself decay faster against such a test. This is a reason to optimize finite weights first.

### A sharper test with one initial correction over the entire interval

The cost in (3) treats the increment at each time as independently adjustable. To keep the same launch at every time, let \(g(t)\) be the real Riesz representative of the combined instantaneous field measurement, so \(\|g(t)\|_2=\Gamma(t)\). In fact \(g\in L^\infty_t L^2_\nu H^1_n\), by the same square sum that bounds \(C_v\). Use \(v(f)=\nabla_n^\perp H(f)\), \(L_t f=v(f)\cdot\nabla_n q(t)\). On the common patch support solve the *one* backward problem
\[
 -\partial_t\psi-v(q)\cdot\nabla_n\psi+L_t^*\psi=g,\qquad \psi(\tau)=0 .
\]
The transported reference is smooth in the angular variables. The backward source and solution are in \(L^2_\nu H^1_n\). Indeed \(v:L^2_\nu H^{-1}_n\to L^2(\mu)\) is bounded by the degree estimate above, including one vector derivative and the factor for the negative input norm. Duality gives the asserted regularity of \(L_t^*\) on \(L^2(\mu)\). Duhamel along the reference flow and iteration give the backward solution. Pair the equation for \(e\) against it, integrating the nonlinear term by parts in angle. The result is exact,
\[
 \int_0^\tau\!\langle g,e\rangle\,dt
 =\langle\psi(0),h\rangle+\int_0^\tau\!\langle e,v(e)\cdot\nabla_n\psi\rangle\,dt .
\]
Thus for a correction in any closed linear subspace \(\mathcal U\) of \(L^2(\mu)\), one can replace the entire first term on the right of (3) by
\[
 a\,\|\Pi_{\mathcal U}\psi(0)\|_2+
 C_v B_*^2 a^2\int_0^\tau\|\nabla_n\psi(t)\|_2\,dt . \tag{4}
\]
Here \(\mathcal U\) can enforce the first reflection, zero means, and any exact linear spin or mode constraints. The linear coefficient is bounded by \(B_*\int\Gamma\) by the forward linear energy estimate, while the quadratic term must still be budgeted. This additional adjoint calculation has not been run. It is the next quantitative test if the instantaneous comparison has promise.

## 4. Pilot and decision rule

The [area script](verify/area.py) uses the frozen stellar discretization but integrates the path actions independently of the graph quadrature. It compares the height integral in (1) with the direct sum of actions for \(r=3\), \(p_-=0\), \(p_+=\pi/2\). On the 440-cell grid at angular cutoff 12 the action gap was \(1.0198041532\cdot10^{-4}\), and the 24-node integral gave \(1.0198041531\cdot10^{-4}\). Subtracting the reflected leg instead gave a value near zero. Two derivative checks were used.

* Scaling the launch by \(1+s\) gives the field \((1+s)H((1+s)t)\) by the quadratic evolution. At the background paths the integral of its parameter derivative reduces to \(\tau H(\tau,C_\tau x)\), because the spatial term in the material derivative of \(H\) vanishes. The sign and both legs are checked against central differences of recomputed actions.
* A real sixth harmonic of order six on the first patch changes no degree-two or spin component. The script compares the response of the graph action with the field increment sampled on **frozen** paths. The derivative near \(-1.09148\) on the finer radial grid agrees within \(3\cdot10^{-9}\) at the smaller step. These first-variation checks use simple observed graph roots. They do not assume exact reflection.

[The tuning script](verify/tune.py) changes the two conjugate sixth coefficients by \(s j |b|\) at the first-patch nodes in the original quadrature convention. Each row solves for \(s\) at the central node, then recomputes the gaps at other nodes of that same shot. The extremes on the five-by-five grid are different actions from those on the three-by-three grid.

| Angular cutoff | Radial cells | Nodes per patch | Central zero \(s\) | First corner gap | Opposite corner gap |
|---|---|---|---|---|---|
| 12 | 220 | 3×3 | 9.45691e−5 | +2.581e−6 | −2.369e−6 |
| 12 | 440 | 3×3 | 9.34266e−5 | +2.488e−6 | −2.363e−6 |
| 16 | 440 | 3×3 | 9.34266e−5 | +2.488e−6 | −2.363e−6 |
| 12 | 440 | 5×5 | 9.34481e−5 | +2.937e−6 | −2.712e−6 |

**Limits.** No certified sampling error, uniform strip twist, launch injectivity, width threshold or continuum response constant has been established for this pilot. The proof of (2)–(3) is an author argument awaiting review. The earlier interval certificate covers a different family. Tuning a single scalar does not test all action-dependent corrections. This work neither proves nor disproves exact detuned reflection in general or all-time recurrence in six dimensions.

**First shared-field calculation.** [The dual script](verify/dual.py) evaluates the instantaneous norm in (3) for opposite-corner weights \(+1,-1\) on the tuned fields. The discrete norm here is \(\sum_i\rho_i\|u_i\|^2_{L^2(\sigma)}\), with unit-sum quadrature weights on each patch and stored coefficients \(q_i=j_i|b_i|u_i\) including the population weight. Thus the radial row used in the discrete Gram formula is multiplied by \(j_i|b_i|/\sqrt{\rho_i}\) at the source node. This is a normalized quadrature experiment, not a bound for the unweighted continuum norm of the preceding propositions. All even degrees through 64 and all orders in those degrees are used for the response. The background remains at cutoff 12 or 16.

| 440 radial cells | Signed contrast of the gaps | Integrated shared norm | Sum of separate norms | Reduction |
|---|---|---|---|---|
| 3×3 | 4.8511e−6 | 0.23703 | 8.7490 | 36.9× |
| 5×5 | 5.6493e−6 | 0.28172 | 8.7296 | 31.0× |

The norms exclude the growth factor and the quadratic terms. Doubling the time rule from 20 to 40 nodes in the 3×3 cutoff-12 case agrees within \(10^{-6}\) relative. The signed norm still rises from 0.23481 to 0.23703 between response cutoffs 40 and 64. A truncated norm is a lower approximation, so these numbers alone cannot be inserted as rigorous upper bounds in (3). The two grids use different extreme actions. See [the full refinement log](verify/dual.log).

**Next decision.** Use the signed combination above as the first test for (4). Compare with a freely varying sixth harmonic across the first patch and add further longitudes. If its cost stays small under refinement and other phases close, pursue the restricted compatible correction. If a positive margin survives arbitrary allowed controls after bounding the tail, quadratic term and background errors, certify that family. Replace the global growth estimate with local strain estimates if it destroys the margin. A scalar zero supplies no existence result.

From this directory run `sh verify/reproduce.sh` to check source pins, apply the small shell repair to a disposable copy and reproduce all three pilot logs. No external model or publication is involved.
