# Calibration review

Conditional on the stated collar confinement and prefix excess bound, the calibration estimate works. Here ε denotes the positive shift magnitude. All rectangles have spare collars as in §§2–3. Fix ℓ and set p=σi, a=σJ and h(t,x,p)=σ(H(σp)+W(t,x,σp)). Write S_a for the periodic initial signed primitive, so a+S_a' is the initial signed momentum. It is strictly increasing in a at each x. Use a single extension for the whole rectangle.

## Value and endpoint tests

For t≥1 let V be the signed tilted minimum of §3. In fact the whole-block comparison can use the straight path with velocity h₀'(a) and free initial lift. Its initial cost differs by at most osc S_a=O(ε). Thus the mean squared velocity deviation on the entire interval is O(ε), even for short prefixes. For long intervals retain the §3 comparison by integer translations on subblocks. Doubling to the whole interval or to order ε^(−1/2) steps, whichever comes first, gives the same uniform O(√ε log(2/ε)) bound on every step. All minimizers are true launch trajectories. Every such minimizer sampled on any other admissible partition is a competitor of identical cost, since the momentum bound holds between nodes too. This gives partition independence in both directions.

For 0≤t≤2 the projected launch is a diffeomorphism by the short map estimate and small initial slope. Use its tilted action, agreeing with V on the overlap. For t>2 choose a final duration strictly between 1 and 2 leaving at least one unit before it, with strict room. Freeze the minimizing prefix through that predecessor and vary the last time and end lift. This gives a smooth first-order upper test for V with derivatives
$$
 (V_t^{test},V_x^{test})=(-h(t,x,p_m),p_m-a)
$$
for **every** minimizing end momentum p_m, by endpoint variation. The tests give local Lipschitz bounds by comparing in both directions with uniform last-step margins. At 2 use the two unit steps and vary only the last one to the right, with the smooth launch formula on the left. Dependence on J is locally Lipschitz for finite times by comparing the same competitors. These arguments give the HJ equation a.e. for the unsigned P=σV (subtract its angular mean for §4), with P_t=−H(J+P_x)−W(t,x,J+P_x) before centering. No viscosity assertion or pointwise convexity of h is required.

## Ordering and selection

For a₁<a₂ and a common final lift, assign the nodewise maximum to label 1 and minimum to label 2. The cost sum cannot increase by G_xy<0, with strict decrease at a strict crossing. At the initial node the difference (S₂+a₂x)−(S₁+a₁x) is strictly increasing, so the first lift for label 1 must be at least that for label 2. The reordered paths are themselves minimizers. They cannot coincide at launch since initial momentum order and twist would give a strictly larger next lift for label 2, contradicting their order. Nor can they have a first interior equality. At such a node G_y gives strictly larger arriving momentum for label 2 by the distinct preceding lifts, so twist again forces its next lift strictly higher. Thus the reordered paths are strictly ordered before the terminal node. The originals have that same order since strict crossings were excluded. The penultimate lifts are strictly ordered, so G_y gives strictly larger final p for label 2. For short times use the graph determinant formula. Hence any minimizing physical momentum j_m=σp_m increases with J, for either sign.

Choose the largest minimizing physical momentum, equal to J+P_x wherever that derivative exists. It is Borel by compactness of initial angles and continuity of action and endpoint on finite intervals (the minimizing set has closed graph locally). This selection needs no density assumption on the angle at fixed J.

## Along a trajectory

The signed tilted action minus V along a true orbit is absolutely continuous. Wherever the restricted V is differentiable in time, its derivative equals that of each touching upper test along the orbit, even at a spatial corner. The excess derivative is therefore
$$
 h(t,x,p_m)-h(t,x,p)-h_p(t,x,p)(p_m-p)
 \ge c|p_m-p|^2-Cε|p_m-p|^{3/2}
 \ge c'|p_m-p|^2-C'ε^4
$$
by §2. Integrating to any U≤min(T−1,S/ε) gives O(ε^(4/3)+Sε³)=o(ε) per orbit, hence also in current phase volume by the given launch measure and area preservation. The conclusion concerns this time integral only.

## Direct estimate without a maximal operator

At fixed t,x,ℓ write L(i) for the true label and E(i)=max(|i−L(i)|,|i−j_m(L(i))|). Take an interior J and s=j_m(J)−J. For i between J+s/4 and J+s/2, monotonicity gives E(i)≥|s|/4 by splitting at L(i)=J. Thus |J−i|≤2E(i). Integrating |s| on that interval and then interchanging integrals yields
$$
 \int |s|^2 dJ \le 16\int E(i)\int_{|J-i|\le2E(i)}dJ\,di
 \le64\int E(i)^2di .
$$
Use the larger collar on the right. Its coverage follows from the two transported boundary circles staying close to their respective actions and enclosing the intervening annulus. This gives the desired integrated bound. The smooth §4 identity involving q_J would require separate justification in the presence of jumps.

## Draft check, §§11–12

The written §11 calibration passes. Its O(√ε) confinement improves the earlier doubling estimate by using stationarity to bound consecutive velocity differences. The added tH(J) changes the HJ derivative by H(J) and cancels in the excess. Integrating the excess lower derivative bound backwards from T costs at most Cε⁴ on the last unit, covering the gap where replacing a prefix would leave too short a suffix. In the uncrossing proof it is the sum over both paths at each step that decreases weakly.

Both §12 corollaries follow with the stated collars and adjustable smallness constants. For bounded slow delays the two endpoint values control the integrated §4 discrepancy through c₀, and §§5 and 9 only need averaging windows inside this interval approaching zero. The §6 blowup test fits since min(1,c₀/4)+c₀/4 ≤ c₀/2, choosing the blowup duration strictly smaller than c₀/4 in slow time. The §7 packet time has slow time tending to zero. For the particle assertion, taking arbitrarily long integer horizons avoids any need for an O(μ) initial primitive in the observable class. Block comparisons use only its periodicity. A convergent subsequence of starts gives a single trajectory on all finite intervals by continuous dependence.
