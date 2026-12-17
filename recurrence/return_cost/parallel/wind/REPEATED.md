# A cost per visit, including excursions out of the twist chart

**Earlier reduction.** The current [manuscript](main.pdf), §§4–8, removes the nonescape alternative below and treats observations after the last visit. Use Theorems 2–4 and Corollary 5 there for the strongest statements. This note uses its own equation numbering.

Local draft, conditional on the stated earlier manuscript inputs. The argument uses the moving reference particle in ERRATUM and the finite inversion in TERMINAL. Here the final comparison and the accumulated estimate are global in radial phase space. No common upper bound on the radii is imposed. Time is forward.

## Result

Take the fold hypotheses and notation of TERMINAL, with the launch sufficiently small. Suppose either that every occupied orbit is forward bounded in radius (bounds may differ), or that $d(t_n)\to0$ along $t_n\to\infty$. There are constants $D,\eta,c>0$ for the fixed launch such that if
$$
 0=t_0<t_1<\cdots<t_n=T,\qquad
 t_k-t_{k-1}\ge D,\qquad d(t_k)\le\eta ,
$$
then, with $\nabla_2=(\partial_r,\partial_w)$,
$$
 d(T)\ \|\nabla_2 g(T)\|_{L^2(dr\,dw\,d\ell;\ \ell\in L)}
 \ \ge\ c n . \tag{1}
$$
Here $L$ is a fixed compact interval of positive squared angular momenta. One may take $\eta<1/2$. For sorted launches replace $d$ by $\sqrt{\Delta}$ up to constants, decreasing the visit threshold. In particular this applies to subsequences approaching the force minimum. The growth is in the number of separated visits, however sparse. It still permits thin terminal filaments. The gradient norm here includes points outside the original stellar support.

We give details because costs on arbitrary physical paths need not agree with those of the convex extension beyond its true domain. Write $H_*(i,\ell)$ for the stellar energy, $u_*=H_{*,i}$. In physical variables $H_t(z)=w^2/2+\ell/(2r^2)+U(t,r)$ with potential zero at infinity. The comparison $H(i,\ell)$ uses $U^0$ as in the folds draft, adjusted by a constant to vanish at infinity. Normalize step costs accordingly. On $r\ge r_0>0$ the true potentials converge uniformly to the stellar one as the launch tends to zero, by the force bound of folds §2 and Cauchy–Schwarz on $[r,\infty)$. Force convergence on compact positive radii follows from the enclosed mass formula and velocity and phase bounds. All angle lifts increase clockwise on the comparison ovals.

## Outside the chart

The stellar radial frequency strictly decreases with action on the entire negative-energy well, including orbits extending into vacuum. For this input use the period proof in recurrence/square/stellar_twist/paper/main.tex §3, in particular the fourth derivative and divided-difference formulas there. The fourth derivative inequality extends to the exterior since $sB=-2M s^{3/2}$ there has strictly negative fourth derivative, with the quoted regularity across the surface. Also $B=2sU_*(\sqrt s)$ remains strictly convex there. The separated-turn formula for $T_E$ is local at each pair of finite simple turns and gives $T_E>0$ for $E<0$ above circularity, without the occupied cutoff. Thus $\sigma=-1$ throughout. Only this period sign from that manuscript is needed.

On $L$, radii are bounded away from zero by the speed bound and positive $\ell$. At large radius $|v|^2\le 2M/r$ on occupied trajectories. Indeed any strictly positive comparison energy $|v|^2/2-M/r$ on an outward leg stays positive until a turn and prevents a turn by the Kepler effective potential test of single_orbit/notes/RETURN_TEST.md. This contradicts boundedness, or under the visit assumption it gives an open escaping occupied set, contradicting $d(t_n)\to0$ by conservation of its transported squared density. On an inward leg beyond the launch box the comparison energy is nonincreasing from the preceding outer turn, where it is nonpositive at sufficiently large radius. Turning points obey the same bound directly. Thus one can compactify radius at infinity with limiting $w=0$.

On the compact family of rectangles used for (2) in TERMINAL fix a small action margin $\rho>0$ around each $J$ well within the true domain, using smaller subrectangles as needed. Choose a **fixed** sufficiently small inner label $b>0$ with its own regular collar at the same momenta. For any prescribed terminal comparison angle, the usual free-start minimization supplies an actual trajectory $c(t)$ staying $o(1)$ from action $b$, uniformly on the interval as the launch size goes to zero. This follows from folds §3, using the period sign also at this interior patch. It has a different starting height from all our $J$-ovals and never meets their particles.

For such a particle $z(t)$ define the raw signed cost on an interval by
$$
 P=\int (H_t(z)-w^2)\,dt+J\,\Delta\alpha(z-c),
$$
where $\alpha$ is clockwise argument. This is additive. The angular speed is bounded even for arbitrarily close pairs by the uniform Lipschitz bound in $(r,w)$ since they experience the same force. We claim there are fixed $\xi>0$ and arbitrarily large fixed block lengths $B$ such that, for all sufficiently small launches (threshold after $B$), on any block of duration $s\in[B,2B]$ with $z$ never in the tube $|i-J|<\rho$,
$$
 P\ge s(H_*(J,\ell)+\xi). \tag{2}
$$

Here is the compactness justification. For fixed durations as launch size tends to zero, extract limiting stellar trajectories for the two particles. Infinity stays infinity on each fixed window. A finite limiting trajectory cannot have positive energy since it would eventually move outward with $|v|^2>2M/r$. Zero energy itself is allowed and yields a parabolic orbit. For this argument convergence is available on every fixed future interval by the uniform field bounds; no constraint beyond the given block is required of the center for this observation. For finite distinct states the relative argument increments converge. For a common state the normalized initial difference has a subsequential unit limit and the difference divided by its initial length converges to a nonzero tangent solution along the stellar $b$-orbit. Indeed on each fixed step the first derivative convergence on this regular patch in folds §2, composed finitely many times and applied on the segment between the starts, gives the assertion uniformly in time. At infinity the relative argument change tends to zero and the integrand tends to zero.

For a uniform long-block conclusion consider the limiting **stellar** dynamics on this compact space of pairs. More precisely take the closure of all finite-window limit initial states with $z$ of nonpositive energy, satisfying the large-radius bound at all future times, outside the open stellar tube throughout the future, $c$ on action $b$, and include all unit directions over coincidence. One can instead take all such states directly. Relative directions evolve by normalized differences, and on the diagonal by normalized tangent flow. At infinity the direction is fixed by $z-c$ tending horizontally right. This defines a continuous forward flow on the indicated compact space (retaining $\ell,J$). On limiting stellar blocks outside the tube, initial stellar action is conserved if the energy is negative, and parabolic energy never enters. The integrand of $P$ is continuous there using the tangent angular speed on the diagonal and zero at infinity. If long-block means violated a uniform lower bound, empirical probabilities for those stellar blocks would have an invariant subsequential limit by shifting any fixed duration. Its mean equals the integral of the pointwise limiting time means by bounded convergence.

For regular stellar action $i$ these time means equal
$$
 H_*(i)-i u_*(i)+J u_*(\max(i,b)). \tag{3}
$$
Indeed the integral of $w^2$ over a turn equals the radial enclosed area. For distinct actions, the relative argument of the outer particle about the inner has the outer angle plus a bounded periodic correction by nestedness. If both actions equal $b$ and the particles are distinct, their phase separation is fixed and nonzero. Their difference winds once clockwise per period by deforming the phase separation to a small positive shift and using the tangent of the regular simple oval (equivalently deform to half a period, when the two opposite legs give exactly one turn). For a tangent solution the action-angle variation is $(a+t u_*'(b)d,d)$ with constant $a,d$; after normalization it approaches the tangent or its negative, or is already tangent. Its mean angular speed is the same. Circular motion of $z$ at the well bottom gives (3) at zero. At parabolic energy the particle tends to infinity and the mean is zero.

For $i\ge b$ the expression in (3) exceeds $H_*(J)$ by strict concavity off $J$. The positive gap is uniform outside the tube by monotonicity on either side of $J$ and compactness at its edges. For $0\le i\le b$ the lower bound $H_*(0)+J u_*(b)$ works by concavity and is strictly above $H_*(J)$ for small enough $b$ uniformly by compactness. At infinity and parabolic energy the gap is positive since $J$ is occupied with margins. This proves the uniform stellar long-block bound, then (2) by the fixed-duration limit with room in the constants.

## Bellman comparison, including bad blocks

At each partition node $q$ let $U_{q,J}(x)$ be the minimum tilted cost from launch to that angle lift, with initial value $S_J$ as in TERMINAL. It is periodic. Use the common cutoff extension on the given label patch. Its oscillation is uniformly bounded: for any last step shift the prefix by a multiple of $2\pi$ to make the last velocity close to the comparison one, which bounds the last velocity of any optimal path by coercivity. Varying just the terminal angle by up to one turn then costs a bounded amount. Also across any block of length $s$,
$$
 U_{\mathrm{end},J}(y)-U_{\mathrm{start},J}(x)
 \le s(H_*(J)+o(1))+C .
$$
Take a comparison path of velocity $u(J)$ backwards from $y$ and use bounded oscillation at the initial node. The comparison cost per time is $-\sigma H(J)=H(J)$ and the step errors are uniformly small. Constants here are independent of $B$.

Along each actual trajectory set
$$
 E_{q,J}=\sigma C_J(z_q,c_q)+U_{q,J}(\theta_q).
$$
The functions $C_J$ are those of ERRATUM. Outside a larger tube assign bounded values to $C_J$ and arbitrary angle to $U$ there. These assignments need no smoothness. Define block excess to be $P-(E_{\rm end}-E_{\rm start})$. Whenever the block visits the inner tube it stays in the true chart with margins for its entire duration, since $B$ is fixed before decreasing the launch threshold. On it the excess is exactly the sum of nonnegative tilted Bellman slacks by the moving-point identity of ERRATUM, with arbitrary subdivision into steps of lengths in $[1,2]$. For the other blocks (2) makes the excess at least one by taking $B$ sufficiently large first, then decreasing smallness. The endpoint gauges have bounded size independently of $B$ by the action gaps. In particular a complete interval has nonnegative excess and each bad block pays at least one.

All choices through this point can be made on the finite rectangular cover **before** selecting the launch-dependent inversion and its time. The fold constants in TERMINAL can be enlarged to have $N\ge B$. For a separated visit choose $D$ sufficiently large to partition the final $N$ units before each visit into integer-length blocks in $[B,2B]$ each made of unit steps, taking $B$ integer. Partition the rest of each gap into blocks in $[B,2B]$ and steps in $[1,2]$. The step extension on the final $N$ units is identical to that used for the inversion. For $c$ the lower-label minimization uses the same partition and its own patch.

## Uncrossing at each visit

Write $p=\sigma J$. The functions $R_{q,p}(x)=U_{q,J}(x)+p x$ have increasing differences in $(p,x)$. At launch their derivatives in $x$ are $\sigma j_0(x,J)$, strictly increasing in $p$. For the induction take minimizing predecessors $a,b$ for $(p_1,x_1),(p_2,x_2)$ with $p_1>p_2$ and $x_1>x_2$. If $a\ge b$ exchange the labels on the predecessor terms, keeping the steps. If $a<b$ exchange the step endpoints using $G_{xy}<0$. Either comparison gives
$$
 R_{q,p_1}(x_1)+R_{q,p_2}(x_2)\ge
 R_{q,p_2}(x_1)+R_{q,p_1}(x_2).
$$
Indeed the recursion for $R$ has common untilted step cost $G$.

Use the intervals in (3) of TERMINAL. In the box of angles $A$ take labels in an interior subinterval of $K$ with strictly larger signed label $p$ than in the box of angles $B$ (here $B$ in the angle notation is unrelated to the block length). For each box take a smaller positive-width subinterval, and at visit $t_k$ consider the actual particles there whose instantaneous comparison actions are within a fixed small tolerance of $j_0(\theta,J,\ell)$ for their **true** starting labels $J$ in the specified interval. Each angular box has radial volume bounded below at every momentum except a set of arbitrarily small measure in $L$ by decreasing $\eta$. Indeed start with all instantaneous points near the launch graph for the smaller subinterval, of fixed positive area on each slice. Where $|g(t_k)-g_0|$ is sufficiently small, strict launch slope and the single global initial oval at those heights give the required true labels and tolerance. Chebyshev and Fubini apply.

Consider any such pair at the same $\ell$. If either trajectory has a bad block in this gap the sum of their gap excesses is at least one. Otherwise both are genuine step paths throughout the last $j$ steps where the strict inversion holds. Their left angles there are in reverse order with a fixed separation, by the finite-window argument of TERMINAL. The right angles are strictly ordered with fixed separation. Take lifts ending in the stated intervals. At the left node sorting the starting angles (assigning the smaller one to the larger $p$) cannot increase the sum of $R$ by increasing differences. Sort the two paths on the remaining nodes. The summed step costs decrease by a uniformly positive amount, allowing also a local adjustment of sorted interior nodes if necessary.

Here is a justification of uniformity for this last assertion. Velocities are bounded and $j$ is fixed, so all lifts lie in a common compact set. If no uniform decrease is available take a converging subsequence of paths and of step costs in $C^1$ there, using uniform second-derivative bounds. The limiting steps have the same strict mixed inequality with uniform margin (including strict monotonicity of each partial derivative in the opposite variable). Sorting decreases cost strictly at any strict crossing. If the sorted paths have a contact, it is interior because of the fixed endpoint gaps. At a last contact their two interior gradients cannot both vanish, by the same neighbor argument as in TERMINAL. Varying just one node decreases the sum strictly at fixed sorted endpoints. Each strict improvement persists under convergence. Since reversal with strict endpoint gaps forces crossing or contact, this proves uniformity. The sorted competitors need only be admissible for the extended recursion.

By comparing the two final Bellman minima with those competitors we obtain a fixed positive lower bound on the sum of the two gap excesses. Thus one whole box at each good momentum pays at least half the bound. Integrate in the preserved radial area and in $\ell$, and sum the separated gaps. Equivalently one can integrate the pair inequality directly over the two boxes. Even if all particles whose **last** endpoints at $T$ are not in a fixed inner chart about their own label are discarded in advance, the conclusion persists. Among the chosen starting labels this discarded volume is $O(d(T)^2)$ by strict separation of launch heights outside the tube. Shrink $\eta$ after the boxes have been chosen. The resulting estimate for total excess $Q$ is
$$
 \int_{\text{retained starts}} Q\,dr_0\,dw_0\,d\ell\ge c n. \tag{4}
$$
It holds for **any** choice of the inner trajectory $c$ as above at each momentum. The retained set consists of all $J\in K,\ell\in L$ starts ending in the stated tube. All bounds before integrating in $\ell$ are uniform in the anchor choice.

## Endpoint bound by the phase discrepancy

For the final comparison use a smooth cutoff extension of $C_J$ and $S_J(\theta)$ supported in the regular annulus, equal to their original values throughout the endpoint tube. For fixed $J,\ell$ consider on the entire transported launch oval $\Gamma_J$ the function
$$
 W=P+\sigma C_J(z_0,c_0)+S_J(\theta_0)
     -\sigma C_J(z_T,c_T)-S_J(\theta_T),
$$
with the stated extensions on the right. Here $P$ is over the whole interval. The derivative along $\Gamma_J$ is the restriction of
$$
 \sigma(w\,dr-Jd_z\alpha(z-c_T))-\sigma d_z C_J-d_z S_J .
$$
This follows from endpoint variation as in ERRATUM, including through chart exits. By disjointness from $c(t)$ the lifted argument increment is a single-valued function of the start. Inside the tube the form equals $\sigma(i-j_0)d\theta$, so its size on the terminal level is at most $C|h_T|$. Elsewhere on that level $|h_T|$ is bounded below by a fixed constant (strict launch slope and compact separation of the unique initial ovals, with zero launch height outside the box). Hence the size throughout is bounded by
$$
 C |h_T(z)| (1+|z-c_T|^{-1}).
$$
Speeds and the derivatives of the cutoff gauges are bounded. For a retained trajectory compare to a minimizing trajectory at the same final angle. The latter is genuine throughout, has total excess zero and ends in the chart tube, by the original block estimates. Consequently the difference of the two $W$ values equals $Q$ for the retained trajectory. Thus $Q$ is bounded above by the integral of the last displayed bound in physical arclength around $\Gamma_J$.

Taking absolute values before averaging at this stage would lose a logarithm. We use the signed integral instead.

## Flattening a set of terminal anchors

Fix $\ell$. At the terminal time the lower-label minimizers have, over a compact angular set $E$ of uniformly positive length in a small fixed sector, a graph $i=v(y)$ with uniformly bounded Lipschitz constant. To see this, the periodic minimum for that label is uniformly semiconcave. At each angle an optimal predecessor provides a touching upper function by changing the last angle alone, with second derivative bounded above by a common constant from the step estimates. Equivalently the minimum minus a fixed quadratic is concave as an infimum of concave functions. Its derivative at differentiability points recovers the terminal signed momentum minus the tilt, so $v$ there has uniformly bounded variation by the slope and semiconcavity bounds. Use the variation measure on the sector and retain differentiability points in its middle third at which every centered interval of radius $r$ has variation at most $A r$. The exceptional set has length $O(1/A)$ by disjoint interval selection and enlargement by a factor five. Taking $A$ fixed large and then a compact subset gives $E$ as claimed. Extend $v$ to a uniformly Lipschitz function of $y$ by interpolation and constant continuation.

Use an angular coordinate patch about the sector, with the whole small-action anchor graph in this sector well inside it. The patch is disjoint from the terminal comparison tubes for $J\in K$. In this patch use the map
$$
 Z(z)=(y,\,i-v(y)),
$$
with an optional reflection in the horizontal axis so that orientation in the physical plane is preserved. It is uniformly bilipschitz and maps $c_T(y)$ to the real coordinate $y$ for $y\in E$. On the patch the clockwise angles about $c_T$ in the old and new coordinates differ by a single-valued bounded function away from $c_T$, with uniformly bounded derivative away from a fixed neighborhood of $c_T$ (derivatives here can be taken along curves almost everywhere). In detail take the patch small, in a fixed smooth angle-action rectangle. The difference of the chart map at two points is its invertible linearization at a reference point applied to their difference plus a relative error less than $1/2$ by shrinking the patch. Orientation-preserving linear distortion gives a bounded periodic angular difference. The subsequent Lipschitz shear has the same first component and moves a difference vertically, so its angular correction has a continuous determination of magnitude at most $\pi$, including vertical differences. The reflection, if needed, can be incorporated in the first map. This proves the assertion uniformly.

In the line integral for $W$ replace $d\alpha$ near the anchors by the differential of clockwise argument in $Z$ coordinates. Precisely, add the differential of this angular correction times a smooth cutoff supported in the patch and identically one on a smaller patch containing all chosen centers with margins (the cutoff multiplies the correction **before** differentiation). Both endpoints of our subarc lie in the comparison tube, so this changes no integral. In the transition zone all new terms are bounded uniformly. On $\Gamma_J$ in this patch the discrepancy $|h_T|$ is bounded below independently of the chosen center by launch height separation.

## A positive average with bounded signed kernel

There is a probability $\nu$ on $E$ such that
$$
 \left|\int_E \frac{d\nu(y)}{y-\zeta}\right|\le \frac{4}{|E|}\qquad(\zeta\notin E).
$$
For a finite union $E'$ of closed intervals use
$$
 f(\zeta)=\tanh\left(\tfrac14\int_{E'}\frac{dy}{y-\zeta}\right).
$$
The imaginary part of the argument of $\tanh$ has magnitude at most $\pi/4$ by the elementary Poisson integral and is positive in the upper half-plane. Thus $|f|\le1$, with nonnegative imaginary part there. The boundary values from above and below are complex conjugate on interval interiors, by the logarithm formula for each interval. Cauchy's formula about the slits gives $f(\zeta)=\int_{E'}(\operatorname{Im}f(y+i0)/\pi)(y-\zeta)^{-1}dy$; the endpoint circles vanish by boundedness and the outer circle by decay. Its mass is $|E'|/4$ by expansion at infinity. Normalize, approximate $E$ from outside by shrinking finite unions of intervals and take a weakly converging subsequence to prove the assertion.

Average the corrected **signed** line integral from the minimizing endpoint to a retained endpoint over these centers. At fixed $\ell$, each terminal center determines a unique initial trajectory by the true flow. The chosen centers are a compact set disjoint from the transported $J$-oval for this finite time. We may therefore interchange integrations. On the smaller patch the averaged argument derivative is bounded in arclength by
$$
 |(Z\circ z)'|\,\left|\int_E\frac{d\nu(y)}{y-Z(z)}\right|\le C ,
$$
using the a.e. derivative of the Lipschitz composition along the arc. Elsewhere the earlier estimates are uniform. In particular the averaged excess of a retained trajectory obeys
$$
 0\le \int Q\,d\nu\le C\int_{\Gamma_J}|h_T|\,ds_{\rm arc}.
$$
This only requires a common minimizing endpoint for each comparison as the anchor varies, which is possible since the original tilted step minimization is independent of the anchor.

At fixed $\ell$ the area of starts per $dJ$ is $2\pi$. Integrate the preceding bound in $J$ by coarea using $|\Psi_J|$ bounded below. The per-slice lower bound in (4) is independent of the anchor, so we can use it before integrating in $\ell$. Explicitly, each visit with both boxes of fixed positive slice area after discarding final outliers gives a fixed positive slice lower bound. The sets of such momenta are measurable by Fubini and have a common positive lower measure. Summing their indicators gives the slice lower bound up to a constant. Thus no joint measurability in $\ell$ of the anchor probabilities is needed. We obtain
$$
 c n\le C\int_{\ell\in L}|h_T(z)|\,|\nabla_2 g(T,z)|\,dz\,d\ell .
$$
This implies (1) by Cauchy–Schwarz. Here $dz$ in the last formula is planar area.

## Scope and checks

The proof uses the **signed** cost. Replacing the moving point by the fixed circular center would allow a particle to pass through the angular singularity. A single prescribed terminal angle gives a kernel with no local planar $L^2$ bound. Taking two arbitrary label boxes without ordering signed labels makes the prefix comparison fail. The period sign is needed outside the occupied region too. If the unperturbed oscillator were isochronous, the gap in (3) could vanish identically and the exterior-block argument would give no cost. The rate in (1) counts widely separated visits, with constants for one launch. The argument does not preclude sparse visits at which gradients grow much faster than that count.
