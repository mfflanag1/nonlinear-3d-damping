# Uniform phase separation without phase gradient control

This strengthens [the inclination obstruction](symplectic.md). Keep its notation, tori, precursor, level, parameter order and choices of axes. The two neighborhoods separated under **classical Vlasov relabeling** can be taken in the phase **supremum** norm, with radii $c_\eta\epsilon$. The maps here include smooth symplectomorphisms and the time maps of classical Vlasov–Poisson solutions. The argument below needs only a finite-dimensional action, sublevel homology and the central section in the preceding proof. It does not assert separation from $L^p$ phase data at finite $p$ or from a force observation.

## An energy filter

Use $s$ for a variable mechanical energy near $E$ and $P(s)$ for the spherical precursor diameter period. Let
\[
 A_b(s)=4\int_0^{r_a(s)}\sqrt{2(s-U_b(r))}\,dr,\qquad A_b'=P .
\]
This is its abbreviated action. The functions are smooth enough for three derivatives of the filter below by splitting the integrals at a fixed radius before the outer turn and using $U_b$ as coordinate near that turn. The turn lies strictly inside the reserve. The potential is at least $C^4$ also across the nuclear density cutoff since $k+3/2>5/2$.

We first record a slightly stronger isolation at the unperturbed energy. For some small fixed $\alpha>0$, every nonconstant mechanical closed loop on the spherical precursor at energies sufficiently close to $E$, with period at most $(1+\alpha)P(s)$ and abbreviated action sufficiently close to $A_b(E)$, is a diameter traversed once. To see this first let $\eta=0$, $s=E$. Choose $\alpha$ small so three radial cycles from the preceding argument, and three Kepler periods, are excluded. The only alternatives are one or two Kepler traversals. A Kepler traversal has action $A_K=2\pi M/\sqrt{2\kappa}$ by the time-average identity $\langle |v|^2\rangle=2\kappa$ from differentiating $x\cdot v$. The diameter has action strictly below $2A_K$ and $2A_K-O(1)$, by the same integral comparison as for the period, now with the integrand $\sqrt{2(E-U_0)}$. Thus its action is distinct from both for small fixed $\kappa$. Compactness then proves the assertion for small $\eta$ and nearby energies. In detail, limits of counterexamples at $\eta\to0$, $s\to E$ and vanishing action errors have a nonzero period by bounded speeds and positive action, and must be single diameters by the limiting argument. The nearby section and invertible twist exclude any nonradial approximants to such diameters. The same reasoning gives an open action gap from the undesired trajectories.

Choose a compactly supported energy function $h$ on a narrow interval in this collar. On one subinterval let
\[
 h'(s)=P(s)\chi((s-E)/\delta)
\]
for a smooth nonnegative bump with maximum $1+\alpha/2$, rising through one at zero, falling through one at $u_2>0$, both crossings transverse and the only ones. On another disjoint subinterval choose a nonpositive derivative of equal opposite integral, of absolute size less than the shortest return time throughout the collar. This is possible by first fixing the second interval and then shrinking $\delta$. There is a positive lower bound on return times by the nonvanishing and bounded derivative of the mechanical vector field on a compact regular collar, uniformly for small perturbations. Take $h=0$ before and after the two subintervals. In particular $\|h\|_\infty=O(\delta)$.

Define the compactly supported autonomous Hamiltonian
\[
 K_X=h(H_X)=\Psi(f_X),\qquad
 \Psi(t)=h(F_b^{-1}(t))
\]
on the value collar and zero elsewhere for the scalar function $\Psi$. The identity is global by the marker cutoff gap. In particular $\Psi$ is Lipschitz for fixed $\eta$. For a one-periodic orbit of $K_X$ its action means $\oint v\cdot dx-\int_0^1 K_X\,dt$. At $\epsilon=0$ the only actions close to
\[
 A_*=A_b(E)-h(E)
\]
arise from the diameters of energies $E$ and $E+\delta u_2$. Indeed constant orbits have small action and the negative derivative bump gives no other orbits. On the positive bump the mechanical period equals $h'(s)$ and the isolation above applies. The actions at the two crossings are distinct by integrating $P-h'$ between the roots. Fix $\delta$ small, then restrict the action interval to contain only the first value.

## One critical circle

At small $\epsilon$ all orbits with action tending to $A_*$ must approach the spherical diameters at $E$ by compactness. Work in the central section at mechanical energy $s$. Let $T$ be the section time near $P(E)$ and $(u',p')$ the return coordinates of the mechanical motion as in the preceding proof. Its one-periodic conditions for $K_X$ are the five equations
\[
 u'-u=0,\qquad (p'-p)/\epsilon=0,\qquad T-h'(s)=0 .
\]
The maps extend in $C^1$ through $\epsilon=0$ by integrating the exact angular momentum derivative divided by $\epsilon$. The direction displacement and the period equation give $p=O(\epsilon)$ and $s-E=O(\epsilon)$ at any such solution by twist and transversality of the crossing. As in the action expansion in the preceding proof, the loop is $O(\epsilon)$ close in $C^1$ to the diameter at $E$ of its initial direction $e$ after rescaling to unit time. Consequently its action is
\[
 A_*-\epsilon J_X(e)+O(\epsilon^2).
\]
In fact the linear change of abbreviated action now has the extra term $P(E)(s-E)$ by the first variation, canceled by the change of $h$.

At $X=A$, $e=e_*$, $p=0$, $s=E$, $\epsilon=0$, the five equations have invertible derivative in $(u,p,s)$. The direction equation determines $p$ to first order since its other derivatives vanish, the period equation then determines $s$ since the spherical period is independent of direction, and the torque equation has invertible $u$ derivative by the negative Hessian. There is thus one nearby orbit by the implicit function theorem. Its opposite central crossing accounts for the root near $-e_*$ by the same uniqueness. At fixed small $\epsilon>0$ its time-one return map in six-dimensional phase space has fixed-vector kernel of dimension exactly one for the derivative minus identity. Indeed in local coordinates consisting of section data and elapsed mechanical time the map acts by section return and addition of $h'(s)-T$ to elapsed time, so the five independent equations leave only elapsed time free.

Denote its exact action by $a_\epsilon$. For some $c>0$ the action band
\[
 [a_\epsilon-c\epsilon,a_\epsilon+c\epsilon]
\]
contains only this one critical circle for $K_A$, and no one-periodic orbit for $K_B$. For $B$ this follows by the strict gap in maxima of $J$. For $A$, any sequence producing other actions differing by $o(\epsilon)$ would have to approach the two maximizing directions by the expansion. These offer only the single orbit by local uniqueness, a contradiction. The same argument gives a uniform $c$ by taking a subsequence with relative differences tending to zero if no such $c$ exists.

## A finite-dimensional action comparison

Here is the elementary stability fact needed for this band. Let $K,L$ be $C^3$ compactly supported Hamiltonians on $\mathbb R^{2d}$, with an action interval $[a-r,a+r]$ avoiding zero. Suppose $K$ has in this interval precisely one circle of one-periodic solutions of action $a$, with derivative of the time-one map minus identity having kernel just the tangent to the circle. Suppose $L$ has no one-periodic solution there. Then $\|K-L\|_\infty\ge r/8$.

For a proof divide a unit time into $N$ equal steps so small that each step map of every Hamiltonian on the segment joining $K,L$ is $C^1$ close to the identity. With start position $q$ and end momentum $P$, the step solution is then unique by contraction in start momentum. Define
\[
 F(q,P)=Q\cdot P-\int_{\rm step}(p\cdot\dot q-H)\,dt,\qquad b(q,P)=F(q,P)-q\cdot P
\]
where $Q$ is end position. Endpoint variation gives $F_q=p_{\rm start}$ and $F_P=Q$. The function $b$ is compactly supported since the maps are the identity outside a compact set and the mixed endpoint problem is unique. At fixed $(q,P)$ the derivative along the segment is the integral of $L-K$ on the step, by the same endpoint cancellation. Thus the cyclic functions on $\mathbb R^{2dN}$
\[
 S_H=\sum_{j=0}^{N-1} [(q_{j+1}-q_j)\cdot p_{j+1}-b_H(q_j,p_{j+1})]
\]
obey $\|S_K-S_L\|_\infty\le\|K-L\|_\infty$. Their critical points are exactly the sampled one-periodic orbits with the same actions, by the endpoint identities. Linearizing these matching conditions identifies the Hessian kernel with the fixed vectors of the time-one derivative.

For either function the gradient is bounded below away from critical neighborhoods in a compact value band avoiding zero. Indeed the quadratic part has kernel the constant sequences, and its gradient is invertible on their orthogonal complement. A sequence with gradient tending to zero has bounded nonconstant part since the correction gradients are bounded. If its constant part diverges, all step corrections vanish eventually, the nonconstant part tends to zero and the value tends to zero. This proves the claim by compactness.

For clarity we give the relative homology step. Write $S^b=\{S\le b\}$ and take coefficients in $\mathbb F_2$. For $0<t<r$, $H_*(S_K^{a+t},S_K^{a-t})$ is nonzero and the maps from increasing either threshold within its own regular side are isomorphisms. The regular-level assertion follows by normalized gradient descent on bands with gradient bounded below, hence by the exact sequence of the pair. The nonzero assertion is the local Morse calculation at the compact critical circle. Here are details. In a normal bundle tube, Taylor's formula expresses $S_K-a$ as a quadratic form in the fiber with matrix depending on the base and fiber. It is reduced by a local fiber change to $-|u|^2+|v|^2$ on the negative and positive normal bundles. For example after normalizing the form on the zero section to the signature operator $J$, for a nearby symmetric matrix $B$ use the square root of $JB$ near the identity, self-adjoint for $J$, to obtain $B=(\sqrt{JB})^T J\sqrt{JB}$. This construction is bundle intrinsic. It gives a $C^1$ change by the inverse function theorem. The local sublevel change attaches the negative disk bundle along its sphere bundle. One direct verification follows.

Take a small box $|u|\le2b,\ |v|\le b$ and $0<t\ll b^2$ (absent factors are omitted). Its unstable face is strictly below $a-t$. Descend outside the box using a decreasing vector field pointing inward on the stable face, and stop on entering the box or hitting the lower level. Such a field is obtained near that face from $(u,-v)$ in the normal coordinates, approximated in the original coordinates by smooth fields preserving the strict inequalities there, and joined to negative gradient descent by a partition of unity. The unstable face and its corners are irrelevant above $a-t$. Outside the box in this band the decrease can be bounded below by a positive constant with a bounded vector field by the gradient bound. The stopping time is continuous by transversality, including equal hitting times by taking the minimum. This retracts the pair to the lower sublevel union the upper portion of the box, relative to the lower sublevel. Excision, or collapsing the lower sublevel using its transverse collar, reduces the pair to the two sublevels inside the box. Contract $v$ to zero, preserving both inequalities. The resulting pair is a negative disk bundle relative to the region $|u|\ge\sqrt t$, with the zero-rank case interpreted as the circle relative to the empty set. Its homology is nonzero over $\mathbb F_2$, for example by trivializing over a point and the complementary interval on the circle. The two relative cells have dimensions the negative rank and that rank plus one, and the two endpoint contributions cancel modulo two. This proves the calculation.

If $\|K-L\|_\infty<r/8$, the inclusion of $K$ sublevel pairs with thresholds $(a+r/4,a-r/2)$ into the pairs with thresholds $(a+r/2,a-r/4)$ factors through the $L$ pair $(a+3r/8,a-3r/8)$. The latter has zero relative homology by regular descent. The composite should induce an isomorphism of nonzero groups by the preceding calculation, a contradiction.

## Applying conjugacy

For a smooth symplectic map $\Phi$ use $L=K_B\circ\Phi$. The one-periodic orbits and actions are unchanged by conjugacy and the disk formula. Thus
\[
 c\epsilon/8\le \|K_A-K_B\circ\Phi\|_\infty
     \le \mathrm{Lip}(\Psi)\|f_A-f_B\circ\Phi\|_\infty .
\]
If two distributions within supremum distance $\rho$ of their respective targets are related by $\Phi$, the last norm is at most $2\rho$. This proves the separated neighborhoods. The argument applies also to a classical Vlasov time map, since on any fixed finite time interval smooth spatial mollifications of the Newton potential give smooth symplectic maps converging together with their inverses uniformly on compacts by finite-time ODE estimates. Composition with the compactly supported $K_B$ then converges uniformly on all phase space because the inverse images of its support remain in a common compact. Rigid alignments and mass rescaling work as before. No estimate depends on derivatives of the intervening actual relabeling.

## Small tilts at fixed marker strength

The order of quantifiers can be strengthened for the tilts in [exact.md](exact.md). Fix the first two axes spanning a plane, and rotate the third axis out of the plane as there. For fixed small $\eta$, all sufficiently small $\epsilon>0$ and all sufficiently small nonzero $\theta$, the separation in phase supremum is at least $c_\eta\epsilon\theta^2$. In particular one may choose $\epsilon$ first and then an arbitrarily small tilt.

Indeed the local critical-circle construction above applies with $\theta$ as a smooth parameter at the coplanar root. All five equations extend through $\epsilon=0$ with at least two continuous derivatives in the section variables and parameters. This uses the integrated torque formula, $C^4$ mechanical potential and $C^3$ period, and the marker profiles with exponent 20. Write $a(\epsilon,\theta)$ for the action on this branch. At $\epsilon=0$ it is independent of $\theta$. Along the branch stationarity of the periodic action gives
\[
 \partial_\epsilon a(\epsilon,\theta)
 =-\int_0^1 h'(H_{\epsilon,\theta}) W_\theta(x(t))\,dt .
\]
This derivative is $C^2$ in $\theta$ including at $\epsilon=0$, where it equals $-J_\theta(e_\theta)$ for the unique critical direction near $e_*$. Reflection across the original plane sends $\theta$ to $-\theta$ and preserves the action (it exchanges the two local crossing charts). Thus $a$ and its $\epsilon$ derivative are even in $\theta$. The quadratic term of $-J_\theta(e_\theta)$ at zero tilt is strictly positive. In coordinates $u\in e_*^\perp$ for the direction near $e_*$, the joint quadratic loss from the unperturbed maximum is
\[
 \sum_{i=1}^3 d_i(n_i\cdot u+\delta_{i3}\theta)^2,\qquad d_i>0,
\]
with a possible change of tilt sign. This is positive definite because the first two axes span the plane. Minimization in $u$ leaves a strictly positive coefficient for $\theta^2$. Continuity of the second $\theta$ derivative in the displayed action identity therefore gives $a(\epsilon,\theta)-a(\epsilon,0)\ge c\epsilon\theta^2$. No other critical circle for small tilt can enter a fixed sufficiently small $c_1\epsilon$ neighborhood of the coplanar action. Otherwise taking $\epsilon\to0$, $\theta\to0$ and relative action error tending to zero would force a limiting maximizing direction, contradicting local uniqueness as before. Apply the same sublevel argument with band radius $c_2\epsilon\theta^2$.
