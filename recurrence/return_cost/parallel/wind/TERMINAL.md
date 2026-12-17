# Terminal folds force phase defects of fixed height

Local research note. I use the initial graphs, compact twist rectangles, uniform step estimates and fold theorem in **A stellar force minimum that never recurs**, §§1–3 (the file `../../../single_orbit/folds/main.tex` relative to this note). The argument replaces the terminal winding-area estimate by an angular order test on a bounded backward interval. All constants can depend on the fixed launch, even through a very long finite observation window.

## Claim

Take the assumptions of its fold theorem in §1, with $g_0=g(0)$, and decrease the smallness threshold as needed. Write $d(T)=\|g(T)-g_0\|_{L^2_{x,v}}$ and $h_T=g(T)-g_0$. There are a compact box union $D$ in regular interior comparison coordinates $(\theta,i,\ell)$ and $N,c,\eta>0$ such that for every $|T|\ge N+1$ with $d(T)\le\eta$,
$$
 \int_{D\cap\{|h_T|\ge c\}}(\pm\partial_i g(T))_+\,d\theta\,di\,d\ell\ge c. \tag{1}
$$
Both signs hold. A set of $(\theta,\ell)$ of measure at least $c$ has both one-dimensional integrals at least $c$. Thus the discrepancy on those rays is bounded below in supremum independently of $T$. The criterion $d(T)\le\eta$ can be omitted for the conclusion $\sup_{\mathrm{supp}\,g_0}|h_T|\ge c$ since
$d(T)^2=-2\int g_0 h_T\,dx\,dv$
and $D$ is strictly occupied at launch.

Consequently, for $1<p\le\infty$,
$$
 d(T)^{2(1-1/p)}\|(\pm\partial_i g(T))_+\|_{L^p(D)}\ge c_p
$$
at these visits, by Chebyshev and Hölder. For sorted data one may replace $d^2$ by $\Delta$ and the visit criterion by $\Delta\le\eta'$ by the energy estimate in §1. Here $\Delta$ is the excess of the squared stellar force distance over its launch value.

## A backward inversion

Use $T>0$. Take an integer $m\ge C/\lambda$ for the fold theorem at $-m$ and let $N=m+1$. Cover its compact observation set by finitely many twist rectangles with room on both sides as in §8. For each take a slightly larger label range with collar. On unit steps in $[-N,0]$ use the extended generating functions of §3 in **forward** time, with $p=\sigma i$, $\sigma=\operatorname{sgn}u_i$ on the patch. The extension is common for labels $J$ on the rectangle. Write $p_J=\sigma J$ and let $S_J$ be the periodic primitive with $S'_J=\sigma(j_0(\theta,J,\ell)-J)$, where $i=j_0$ is the launch oval of height $\Psi(J,\ell)$.

Backward minimization from that graph fixes the left endpoint $x_{-N}$ and minimizes
$$
 -S_J(x_0)+\sum_{k=-N}^{-1}
   [G_k(x_k,x_{k+1})-p_J(x_{k+1}-x_k)].
$$
The terminal derivative condition imposes exactly the launch graph at time zero. The estimates in §3 apply in this direction too. Shift a suffix by whole turns keeping the left endpoint fixed, and interpolate on the intervening block. The free endpoint term does not change. The convex block estimate and nested-block comparison give the same $O(\sqrt\lambda\log(2/\lambda))$ bound on action distance from $J$. Thus minimizers are genuine, with margins. Choose collars before decreasing smallness thresholds.

Let $X_j(y,J,\ell)$ be the angle lift at time $-j$ obtained by iterating the **inverse extended maps** from $(y,\sigma j_0(y,J,\ell))$. For some rectangle, some interior label and momentum, some $1\le j\le N$ and some $y$,
$$
 \partial_y X_j<0. \tag{2}
$$
Otherwise all derivatives are nonnegative. At interior nodes a zero angular derivative forces both neighboring derivatives to vanish by the differentiated stationarity equation and strictly negative mixed derivatives. This contradicts $\partial_y X_0=1$. Therefore the angular derivative is positive through node $m$ inclusive. To obtain genuine paths through $m$, use the same backward minimization on just $m$ steps. Every prescribed left endpoint lift has a minimizer and every terminal lift $y$ is the unique preimage of its own $X_m$ by strict monotonicity and degree one. Hence every path on every launch graph minimizes through $m$. All are genuine, and the ovals at $-m$ are graphs covering the observation set by the fixed margins. At fixed resulting angle their action derivative in $J$ is $(j_0)_J/\partial_y X_m>0$ by area preservation. Since $\Psi_J<0$, this contradicts the fold theorem. No range bound for arbitrary physical trajectories is needed.

Fix two disjoint ordered compact angle intervals $A<B$ on the line, in a common period, a label interval $K$ and a momentum interval $L$, all of positive length, where for this one $j$
$$
 X_j(a,J,\ell)>X_j(b,J,\ell)+\gamma,
 \qquad a\in A,\ b\in B,\ (J,\ell)\in K\times L
 \tag{3}
$$
for some $\gamma>0$. Use (2) and continuity with the common extension.

## Transfer to the terminal window

For $-N\le s\le0$ compare $g(T+s)$ to $g(s)$. Their difference transported by the first field has source equal up to sign to the field difference times $\nabla_v g(s)$. This derivative is bounded on a fixed compact support for the reference window. The velocity bound of §2 gives a density difference bounded in spatial $L^2$ by a constant times the phase $L^2$ difference. On a fixed spatial ball the force difference is bounded in $L^2$ by the same quantity using spherical symmetry (truncate the locally integrable Newton kernel to twice the ball radius and truncate the density to that ball). Gronwall backwards gives a bound $C_N d(T)$ on phase difference over the whole window. On compact positive radii the enclosed mass formula gives the same uniform bound on field difference. All fields are uniformly Lipschitz there by uniform density bounds.

Thus on the last $N$ unit steps the inverse extended maps converge uniformly on compact sets to the reference ones as $d(T)\to0$. Indeed the true short maps converge by the characteristic equations, and their twist inversions converge by a common lower twist bound. The generating functions on the true velocity ranges converge in $C^1$ by the endpoint derivative formulas and the action integral, normalizing each potential at the same radius. Use identical cutoffs and the same comparison extension, depending on $\ell$ but independent of absolute time. Inverting the extended equations again uses the uniform mixed derivative bound. Finite compositions on the compact sets in (3) preserve convergence. No derivative of the returning phase density enters.

## Angular order and the measure of bad rays

For every $T\ge N+1$ minimize the forward tilted problem of §3 from $g_0$ with fixed terminal angle, taking the indicated final $N$ unit steps and lengths in $[1,2]$ earlier. All minimizers are genuine by the same block bounds. For fixed $(J,\ell)$, minimizers to $a<b$ are ordered at every earlier node. Indeed take the pointwise minimum and maximum of the two paths. Their summed initial cost is unchanged and a step with strict reversal of order strictly reduces the sum by $G_{xy}<0$. Thus the sorted paths are also minimizers. At a last contact of the sorted paths subtract their stationary equations. Both neighboring terms have the same weak sign, one strict. At the free initial node the identical initial terms cancel and give the same contradiction.

For sufficiently small fixed $\eta$ and some $\epsilon>0$, a minimizing endpoint within $\epsilon$ in action of $j_0$ at $a$ and another within $\epsilon$ at $b$ would violate this order at node $T-j$ by (3) and the finite composition estimate. Hence for each $(J,\ell)\in K\times L$ all minimizing endpoints on at least one of the two whole intervals are separated from $j_0$ by $\epsilon$. At each such endpoint $g(T)=\Psi(J,\ell)$ and $|h_T|\ge c_0>0$ by strict launch slope on a common compact action interval $I$ containing the endpoints with margins.

For any minimizer, the derivative of its terminal angle in its starting angle along that initial graph is nonnegative. Indeed the Hessian on the free nodes is positive semidefinite. If the step mixed derivatives are $-b_k<0$, the angle derivative is the determinant of this tridiagonal Hessian divided by $\prod b_k$, by the leading-minor recursion (initial variation one, first row includes $S''_J$). The transported phase derivative $g_i(T)$ has that same multiplier times its negative launch value, by the inverse Jacobian at fixed $\ell$. Thus $g_i(T)\le0$ there, including singular projections.

For each $(\theta,\ell)$ consider the compact image under $g(T,\theta,\cdot,\ell)$ of
$$
 \{i\in I: |h_T|\ge c_0,\quad g_i(T)\le0\}.
$$
Its length is bounded above by the integral of $(-g_i(T))_+$ over that set by the one-dimensional area inequality. Its intersection with $\Psi(K,\ell)$ has length bounded by a fixed constant, and integrated in $\theta,\ell$ has positive lower bound by the interval alternative, Fubini and $|\Psi_J|\ge c'>0$. The image relation is measurable by compact projection, so no choice of minimizing branch is needed. A positive measure of rays has a fixed lower bound. On each such ray there is a point with $|h_T|\ge c_0$ in a smaller interval with margins (use that interval in the image argument). Discard rays with $\int_I h_T^2\,di$ above a small constant, losing arbitrarily little measure for sufficiently small $\eta$. In a fixed short interval on each side of the point there are then values with $|h_T|<c_0/4$. Choose the short length so the launch oscillation there is below $c_0/4$. If the discrepancy is positive, approach from the left up to the large value after its last half-height crossing. If negative, move right to its first half-height crossing. In both cases the positive variation of $g(T)$ where $|h_T|\ge c_0/2$ is at least $c_0/4$. This proves the assertions. Negative times follow by reversal, reflecting the angle and taking finite unions.

## Limitation

The proof excludes convergence back to launch in a mixed phase norm, even along a subsequence. It permits collapse to very small radial action thickness. On a fixed action interval take a decreasing affine function plus a smooth bump of fixed height and width $\delta$ at its center, independent of angle and momentum. The squared error is of order $\delta$, both derivative signs have order-one variation on a fixed-height discrepancy set, and their $L^p$ sizes have order $\delta^{1/p-1}$. This tests the functional estimate alone. It is neither an equimeasurable evolution nor a Vlasov–Poisson solution. There is no conclusion of permanent confinement or force separation for arbitrary late pairs.
