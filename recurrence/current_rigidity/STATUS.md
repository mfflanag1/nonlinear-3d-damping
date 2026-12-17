# Exterior rigidity and the cost of regular phase returns

14 December 2026 · Manuscript proofs and author diagnostics · Independent review pending

[Manuscript](paper/main.pdf) · [Source](paper/main.tex) · [Review guide](HANDOFF.md) · [Checks](verify/AUDIT.md) · [Inputs](DEPENDENCIES.md)

**Rung 7 remains open.** This package gives a criterion for one confined trajectory to maintain a fixed absolute force gap infinitely often. It also identifies a necessary loss of phase regularity if the force does relax. The two implications leave open which behavior occurs for the proposed small shears.

## Main advance for a single solution

Work with a nonnegative classical 3D gravitational Vlasov–Poisson solution without a point mass, with spherical force, near a compact isotropic Lane–Emden star of fixed \(1<k<7/2\). Assume a common compact position and velocity box for the whole forward evolution. The simultaneous rotation average \(g\) is itself an exact solution. Its initial law must be nonstationary and sufficiently close in uniform norm. At each positive angular momentum its positive superlevels in the radial phase plane must be empty or connected and simply connected, with the same areas as for the star.

For this class Theorem 10, Lemma 11 and Corollaries 12–13 need **no assumption on the limiting frequency, no late smallness and no prescribed rate of convergence**. For example let a regular visit mean
\[
 \int |\nabla_{x,v}g|\log(1+|\nabla_{x,v}g|)\,dx\,dv\le D_1
\]
for a fixed finite bound. Let \(N\) be the measure of such times in an interval of length \(T\). The mean squared spatial force distance from any one target is bounded below by
\[
 c\left(\frac{(N-L_0)_+}{T}\right)^{11},
\]
even with translations and rotations optimized separately at each time. The constants depend on the solution and visit test. The target may depend on the interval. The exponent concerns this inequality, not a damping rate.

* If regular times have positive upper Banach density, there are two sequences of times going to infinity with a fixed positive optimized spatial \(L^2\) gap on the same trajectory. A bounded average of the displayed gradient functional on even one sequence of increasingly long intervals suffices.
* If the gradient functional stays bounded, every sufficiently long interval has such a gap. Compactness of the phase orbit in uniform norm also suffices.
* If the force converges up to rigid motion, regular times have zero upper Banach density for every fixed bound. The same holds with any convex increasing superlinear gradient cost vanishing at zero, including any \(p\)-power with \(p>1\). With finite first time moment of the centered uniform force error, each bounded-cost visit set is bounded in time.
* The simple shear \(f_*(x,v-\varepsilon x)\) meets the initial conditions. Its density, mass, center, momentum and spin match the star at time zero. The optional mass and energy matching dilation in §9 is handled by undoing the scaling. The unscaled shear has higher energy. No assertion of permanent support or regular visits follows from the initial conditions.

## Other results and boundaries

| Result | Scope |
|---|---|
| Theorem 8 and Lemma 9 | For simply connected components of radial superlevels without the stellar area requirement, exclusion of a strong stationary limit. The compact visit alternative retains a possible flat frequency region in the limiting potential. |
| Theorem 1 | Under persistent small phase \(C^1\) error for \(g\) and small \(C^{1,3/4}\) norm above a fixed higher energy, the future exterior current is bounded by the future interior current in the stated time-square norms. A static field on a ball extending past the stellar radius forces a static field everywhere. Interior convergence alone gives convergence to a field of a stationary weak solution. |
| Theorem 7 | Uniformly small phase \(C^1\) error, quiet global field over bounded time lags and no flat frequency region on any limiting potential imply convergence to one stationary pair. With the stronger high-energy bound it suffices to check quietness inside. |
| Corollary 14 | For return of the phase average with bounded period, the persistent bounds in the static-interior result can be supplied by initial estimates. |

The phase law itself need not be symmetric. Spherical force is essential here. There is no proof of damping for an open class, of a nonspherical extension, or of an infinite force-gap example satisfying all the Rung 7 conditions. There is no computer-assisted input to the proofs.
